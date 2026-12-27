<p align="center"><img src="https://raw.githubusercontent.com/JogBridge/.github/main/profile/assets/jogbridge.png?v=2" width="64" alt=""></p>
<h1 align="center">JogBridge 控制器套件</h1>
<p align="center"><a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.zh-CN.md">简体中文</a> · <strong>繁體中文</strong></p>

[下載 Windows 版](https://jogbridge.riyo.me/?lang=zh-TW#download) · [示範](https://jogbridge.riyo.me/?lang=zh-TW#demo) · [支援機型](https://jogbridge.riyo.me/?lang=zh-TW#controllers) · [更新記錄](https://jogbridge.riyo.me/?lang=zh-TW#updates)

Windows 版內建105款佈局。請核對具體型號和硬體版本。LED 和電平表的輸出支援取決於機型。

本倉庫提供以下四個控制器套件。S2 MK1 已在實機上檢查識別、輸入狀態及驅動寫入，另外三個僅透過模擬測試。

| 型號 | MIDI / HID | 控制項數 |
|---|---|---|
| [Traktor Kontrol S2 MK1](packs/s2) | HID | 73 |
| [Traktor Kontrol S4 MK3](packs/s4mk3) | HID | 145 |
| [DDJ-FLX4](packs/flx4) | MIDI | 80 |
| [Mixstream Pro](packs/mixstream) | MIDI | 67 |

![Pack editor](assets/physical-layout.png)

## 安裝與製作

解壓後，在 **Pack editor → Import** 中選擇包含 `manifest.json` 的資料夾。不能重複匯入相同 ID。編輯內建包時請使用 **Save copy**，先透過 **Virtual device** 測試。

[MIDI 示例](examples/two-controls)使用通道1的音符36和 CC 19。在 `manifest.json` 中寫入唯一 ID 和版本，`layout.json` 使用左上角為原點的中心座標和毫米尺寸，`inputs.json` 記錄輸入。僅在 `outputs.json` 中填寫已確認的輸出，純輸入包請用 `{}`。在 `capabilities.json` 註明驗證情況，圖片放在 `assets/`。

保持既有 ID 不變，用 **Guides** 檢查干涉。使用 Python 3.10 以上執行 `python tools/check_packs.py`。提交 PR 時請附來源和測試範圍。請閱讀[許可說明](NOTICES.md)。

[下載](https://github.com/JogBridge/releases/blob/main/README.zh-TW.md) · [製作控制器套件](https://github.com/JogBridge/controller-packs/blob/main/README.zh-TW.md) · [社群](https://github.com/JogBridge/community/blob/main/README.zh-TW.md) · [參與討論](https://github.com/JogBridge/community/discussions)
