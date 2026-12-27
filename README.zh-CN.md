<p align="center"><img src="https://raw.githubusercontent.com/JogBridge/.github/main/profile/assets/jogbridge.png?v=2" width="64" alt=""></p>
<h1 align="center">JogBridge 控制器包</h1>
<p align="center"><a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <strong>简体中文</strong> · <a href="README.zh-TW.md">繁體中文</a></p>

[下载 Windows 版](https://jogbridge.riyo.me/?lang=zh-CN#download) · [演示](https://jogbridge.riyo.me/?lang=zh-CN#demo) · [支持机型](https://jogbridge.riyo.me/?lang=zh-CN#controllers) · [更新记录](https://jogbridge.riyo.me/?lang=zh-CN#updates)

Windows 版内置105款布局。请核对具体型号和硬件版本。LED 和电平表的输出支持取决于机型。

本仓库提供以下四个控制器包。S2 MK1 已在实机上检查识别、输入状态及驱动写入，另外三个仅通过模拟测试。

| 型号 | MIDI / HID | 控件数 |
|---|---|---|
| [Traktor Kontrol S2 MK1](packs/s2) | HID | 73 |
| [Traktor Kontrol S4 MK3](packs/s4mk3) | HID | 145 |
| [DDJ-FLX4](packs/flx4) | MIDI | 80 |
| [Mixstream Pro](packs/mixstream) | MIDI | 67 |

![Pack editor](assets/physical-layout.png)

## 安装与制作

解压后，在 **Pack editor → Import** 中选择包含 `manifest.json` 的文件夹。不能重复导入相同 ID。编辑内置包时请使用 **Save copy**，先通过 **Virtual device** 测试。

[MIDI 示例](examples/two-controls)使用通道1的音符36和 CC 19。在 `manifest.json` 中写入唯一 ID 和版本，`layout.json` 使用左上角为原点的中心坐标和毫米尺寸，`inputs.json` 记录输入。仅在 `outputs.json` 中填写已确认的输出，纯输入包请用 `{}`。在 `capabilities.json` 注明验证情况，图片放在 `assets/`。

保持既有 ID 不变，用 **Guides** 检查干涉。使用 Python 3.10 以上运行 `python tools/check_packs.py`。提交 PR 时请附来源和测试范围。请阅读[许可说明](NOTICES.md)。

[下载](https://github.com/JogBridge/releases/blob/main/README.zh-CN.md) · [制作控制器包](https://github.com/JogBridge/controller-packs/blob/main/README.zh-CN.md) · [社区](https://github.com/JogBridge/community/blob/main/README.zh-CN.md) · [参与讨论](https://github.com/JogBridge/community/discussions)
