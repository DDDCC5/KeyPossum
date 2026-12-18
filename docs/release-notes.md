## 本次更新

- Mac 在开始前检查键盘、鼠标移动、点按、拖动和滚动等事件的拦截范围。检测到缺项就停止。四键识别后若受到指针操作干扰，需要重新按下四键。
- Windows 修复了三秒准备倒计时中用于取消的按键可能传给其他窗口的问题。升级、设备变化或重置后，旧的试测确认失效。
- 两个平台都会等输入拦截就绪后再提示按键。四键验证和准备阶段合计最多等待 60 秒。切换到其他应用会结束当前操作。窗口显示完整版本号。

## 安装与试测

- **Apple 芯片 Mac，macOS 26 及以上**。退出旧版，下载 DMG，打开后将 KeyPossum 拖入“应用程序”并替换旧版。此预览版采用临时签名，未经 Apple 公证。更新后系统可能要求重新授予“辅助功能”和“输入监控”权限。
- **Windows 11 x64 非触屏电脑**。将 Windows ZIP 解压到新文件夹，保留其中的所有文件，运行 KeyPossum.exe。暂不支持触控屏、笔和远程会话。

更新后请先做 **15 秒试测**。等倒计时结束并进入试测后，逐一检查按键、移动、点按、滚动及多指手势。任何输入仍然生效或无法确定时，请勿开始清洁。按住指定四键 5 秒可以提前解锁，正常清洁最长 3 分钟。

[安装说明](https://github.com/DDDCC5/KeyPossum/blob/main/docs/installation.md) · [测试清单](https://github.com/DDDCC5/KeyPossum/blob/main/docs/testing.md) · [English](https://github.com/DDDCC5/KeyPossum/blob/main/README.en.md)
