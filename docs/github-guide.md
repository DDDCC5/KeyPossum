# KeyPossum 发布指南

[项目仓库](https://github.com/DDDCC5/KeyPossum) 已经公开。下载应用请打开 [Releases](https://github.com/DDDCC5/KeyPossum/releases)，选择对应系统的 DMG 或 Windows ZIP。页面底部的 Source code 供开发者阅读和编译。

## 更新已有仓库

1. 用 GitHub Desktop 打开本地 KeyPossum 仓库，点击 **Fetch origin**。如果有远端更新，先 **Pull origin**。
2. 修改代码，按 [测试清单](testing.md) 检查实际设备。准备发版时，把仓库根目录的 `VERSION` 改成未用过的版本号，例如 `0.1.3-alpha.1`。不要加前缀 v。
3. 更新 `docs/release-notes.md`、中英文 README 及安装说明中的下载链接。确认 Changes 中没有账号信息、本机日志和构建产物。
4. 提交改动并推送到 main。打开 [Build](https://github.com/DDDCC5/KeyPossum/actions/workflows/build.yml)，确认对应提交的 macOS 和 Windows 两项都通过。自动构建只生成测试包。

## 发布给普通用户下载

1. 打开 [Publish release](https://github.com/DDDCC5/KeyPossum/actions/workflows/release.yml)，点击 **Run workflow**，选择 **main** 并运行。
2. 工作流会重新测试两个平台，按 `VERSION` 创建带 v 前缀的标签和预览版，附上 Mac DMG、Mac ZIP、Windows ZIP 与 SHA256SUMS.txt。只需运行一次。
3. 在 [Releases](https://github.com/DDDCC5/KeyPossum/releases) 核对版本、说明、文件名和下载链接。若失败，打开红色步骤查看日志，先确认是否已创建版本，避免覆盖已经发布的下载包。

发布前后都要区分自动化测试和实机试测。任何按键、点击或手势仍然生效时，请停止清洁并记录系统、设备型号和复现步骤。
