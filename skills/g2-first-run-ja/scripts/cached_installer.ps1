#requires -Version 5.1
# Recovery for users who already reviewed the applicable terms in Unity setup.
# Verify only by default. No license, sign-in, UAC response or retry automation.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$Cache,
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$Work,
    [Parameter(Mandatory)][ValidateSet('Editor','Android')][string]$Component,
    [switch]$Install
)
$ErrorActionPreference = 'Stop'
$version = '2022.3.62f3'
$source = $null
$report = [ordered]@{ component = $Component; version = $version; status = 'blocked' }

function Assert-G2LocalPath([string]$Path) {
    if ($Path -notmatch '^[A-Za-z]:\\' -or $Path.Substring(3) -match '[:\x00-\x1f"]') {
        throw 'Choose a local Windows folder.'
    }
    for ($dir = $Path; $dir; $dir = [IO.Path]::GetDirectoryName($dir)) {
        if ((Test-Path -LiteralPath $dir) -and
            ((Get-Item -Force -LiteralPath $dir).Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            throw "Refusing redirected path: $dir"
        }
    }
}

function Get-G2InstallState {
    $editorReady = (Test-Path -LiteralPath $editor -PathType Leaf) -and
        ((Get-Item -LiteralPath $editor).VersionInfo.ProductVersion -eq '2022.3.62f3_96770f904ca7') -and
        (Test-Path -LiteralPath "$root\Editor\Data\Managed\UnityEditor.dll" -PathType Leaf)
    if ($Component -eq 'Android') {
        if (!$editorReady) { return 'editor_required' }
        if ((Test-Path -LiteralPath "$android\Tools\gradle\lib\gradle-launcher-7.5.1.jar" -PathType Leaf) -and
            (Test-Path -LiteralPath "$android\UnityEditor.Android.Extensions.dll" -PathType Leaf)) { return 'present' }
        $target = $android
    } else {
        if ($editorReady) { return 'present' }
        $target = $root
    }
    if (Test-Path -LiteralPath $target) {
        if (!(Test-Path -LiteralPath $target -PathType Container) -or
            (Get-ChildItem -LiteralPath $target -Force | Select-Object -First 1)) { return 'preserve_existing' }
    }
    return 'ready'
}

try {
    $root = [IO.Path]::Combine($ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Work), 'editors', $version)
    $editor = "$root\Editor\Unity.exe"
    $android = "$root\Editor\Data\PlaybackEngines\AndroidPlayer"
    Assert-G2LocalPath $editor
    Assert-G2LocalPath $android
    $report.root = $root
    if ($Component -eq 'Editor') {
        $stem = "UnitySetup64-$version"
        $expected = '62B891A02C1FBE44E22621E2B7E485D2E324A500A63610E50C601AD6D9A49EE1'
        $mode = '-UI=reduced'
    } else {
        $stem = "UnitySetup-Android-Support-for-Editor-$version"
        $expected = '6F42FB26EC0B55E799A48A110E2EFB9947F7ED0ACF48A3E398E20C84F431ADF9'
        $mode = '/S'
    }
    if (!(Test-Path -LiteralPath $Cache -PathType Container)) { throw 'Cache directory not found.' }
    $pattern = '^' + [regex]::Escape($stem) + '( \([0-9]+\))?\.exe$'
    $choices = Get-ChildItem -LiteralPath $Cache -File -Filter "$stem*.exe" |
        Where-Object { $_.Name -match $pattern } | Sort-Object @{ Expression = { $_.Name.Length } }, Name
    foreach ($file in $choices) {
        Assert-G2LocalPath $file.FullName
        # Prevent replacing the selected installer between verification and launch.
        $guard = [IO.File]::Open($file.FullName, 'Open', 'Read', 'Read')
        try {
            if ((Get-FileHash -InputStream $guard -Algorithm SHA256).Hash -ne $expected) { continue }
            $signature = Get-AuthenticodeSignature -LiteralPath $file.FullName
            if ($signature.Status -ne 'Valid' -or
                $signature.SignerCertificate.Subject -notmatch '(^|,\s*)O=Unity Technologies( SF)?(,|$)') {
                throw 'The pinned Unity installer did not pass publisher verification.'
            }
            $source = $file.FullName
            break
        } finally {
            if (!$source) { $guard.Dispose() }
        }
    }
    if (!$source) { throw 'No matching installer with the pinned SHA-256 in this cache.' }
    $report.installer = $source
    $report.sha256 = $expected
    $report.publisher = $signature.SignerCertificate.GetNameInfo('SimpleName', $false)
    $report.state = Get-G2InstallState
    if (!$Install) {
        $report.status = 'checked'
    } elseif ($report.state -eq 'present') {
        $report.status = 'already_present'
    } elseif ($report.state -ne 'ready') {
        throw 'Inspect the existing installation. Nothing was overwritten.'
    } else {
        [void][IO.Directory]::CreateDirectory($root)
        # Unity's NSIS /D argument must be last and unquoted, including for paths with spaces.
        $job = Start-Process -FilePath $source -ArgumentList $mode,"/D=$root" -Verb RunAs -WindowStyle Normal -Wait -PassThru
        $report.installerExit = $job.ExitCode
        $report.state = Get-G2InstallState
        if ($job.ExitCode -ne 0 -or $report.state -ne 'present') { throw 'Installer did not complete the expected component.' }
        $report.status = 'installed'
    }
    $report | ConvertTo-Json
} catch {
    $reason = $null
    foreach ($code in 1223,1460,258,1602) {
        $message = [ComponentModel.Win32Exception]::new($code).Message
        for ($ex = $_.Exception; $ex; $ex = $ex.InnerException) {
            if (($ex -is [ComponentModel.Win32Exception] -and $ex.NativeErrorCode -eq $code) -or
                ($ex.HResult -band 65535) -eq $code -or $ex.Message.Contains($message) -or
                $report['installerExit'] -eq $code) {
                $reason = switch ($code) {
                    1223 { 'WINDOWS_ELEVATION_CANCELLED_OR_TIMEOUT' }
                    1602 { 'INSTALLER_CANCELLED' }
                    default { 'WINDOWS_ELEVATION_TIMEOUT' }
                }
                break
            }
        }
        if ($reason) { break }
    }
    if ($reason) {
        $report.status = 'needsUser'
        $report.blockedBy = $reason
        $report | ConvertTo-Json
        exit 3
    }
    $report.error = $_.Exception.Message
    $report | ConvertTo-Json
    exit 2
} finally {
    if ($source) { $guard.Dispose() }
}

