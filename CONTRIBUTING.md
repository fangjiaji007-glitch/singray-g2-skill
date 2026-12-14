# Maintaining the three editions · 3 言語版の保守 · 维护三语版本

[English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

## Release check

- Keep the three skill names distinct. Each folder includes its own instructions, launcher text, 14 Hub entries and 82 numbered cards. Use [Agent Skills](https://agentskills.io/specification) conventions. For examples see [OpenAI](https://github.com/openai/skills) and [Anthropic](https://github.com/anthropics/skills).
- Edit shared source in `skills/g2-first-run-zh` and the variant builder in `tools/customize.py`. Translate each `SKILL.md`, its five references and `scripts/language.json`. Review the generated diff. Treat a sample or lock change as a new baseline requiring new qualification and a matching reference APK.
- Keep SDK repositories, credentials, signing keys, user logs and APKs out of Git. Upload the three ZIPs and their checksums as [release assets](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases). Each Full ZIP exceeds the [individual Git file limit](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github). Confirm access, redistribution rights and the intended audience before sharing.
- Run the commands below from the repository root. The last command needs the exact approved APK whose SHA-256 appears in `scripts/reference.json`. Use a fresh release directory. Rehearse each Full ZIP in a separate profile by building the default and then the requested change. Keep the headset acceptance record separate.

## 维护要点

公共脚本和样例以中文目录为源，改版工具以 `tools/customize.py` 为源。三套入口、五份参考文档和语言配置分别维护。更新样例或版本锁后重新编译和核准参考包。在仓库根目录执行下列命令，最后一条需要与清单匹配的参考 APK。三份 ZIP 分别在独立目录复测默认版与改版，真机单独验收。使用 GitHub Releases 分发 ZIP 和校验清单，核准分发范围。请勿提交内部仓库、密钥、APK 或用户日志。

## 保守の要点

共通のスクリプトとサンプルは中国語版のディレクトリで、変更版のビルド処理は `tools/customize.py` で管理します。各言語の入口、5 つの資料、言語設定を個別に更新してください。サンプルやバージョン固定情報を変更したら比較用 APK を再ビルドし、検証し直します。次のコマンドはリポジトリのルートで実行します。最後のコマンドには検証済みの APK が必要です。言語ごとに作業先を分けて標準版と変更版を検証し、実機確認は別途行います。配布先を確認し、ZIP とチェックサムを GitHub Releases に登録します。社内コード、鍵、APK、利用者のログは Git に含めません。

## Public Lite ZIPs · 公開用 Lite 版 · 公开轻量包

Use `--lite` for the public downloads. Publish only the three Lite ZIPs and `SHA256SUMS.txt` from a fresh output folder.

一般公開用には `--lite` を指定し、新しい出力先の Lite 版 ZIP 3 個と `SHA256SUMS.txt` だけを配布します。

公开版本使用 `--lite`，从新建的输出目录中仅发布三份轻量版 ZIP 和 `SHA256SUMS.txt`。

```powershell
py -3 -B tools/release.py --sync
py -3 -B tools/release.py
py -3 -B -m unittest discover -s tools -p "test_*.py"
py -3 -B tools/release.py --lite --out "D:\Release\v0.4.1-lite"
```

## Full ZIPs for approved tests · 承認済みテスト用 Full 版 · 已获准测试的完整版

```powershell
py -3 -B tools/release.py --apk "D:\Approved\G2StarterFireworks.apk" --out "D:\Release\v0.4.1-full"
```
