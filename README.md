<p align="center">
  <img src="assets/jogbridge.png" alt="" width="72">
</p>
<h1 align="center">JogBridge Controller Packs</h1>
<p align="center"><strong>English</strong> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a></p>
<p align="center">Controller layouts for JogBridge.</p>
<p align="center">
  <a href="#catalog">Catalog</a> ·
  <a href="https://github.com/JogBridge/community/issues/new?template=01-controller.yml">Request a controller</a>
</p>

A pack tells JogBridge where each control sits, which input it sends, and which LEDs the app can drive. Keyboard shortcuts, macros and app-specific bindings belong to the user’s local profile.

## Catalog

JogBridge includes [105 controller layouts](https://jogbridge.riyo.me/en/controllers/). The four definitions below are available in this repository.

| Controller | Protocol | Controls |
| --- | --- | ---: |
| [Traktor Kontrol S2 MK1](packs/s2) | HID | 73 |
| [Traktor Kontrol S4 MK3](packs/s4mk3) | HID | 145 |
| [Pioneer DJ DDJ-FLX4](packs/flx4) | MIDI | 80 |
| [Numark Mixstream Pro](packs/mixstream) | MIDI | 67 |

![Physical layout editor with a controller, dimensions and measurement controls](assets/physical-layout.png)

### Install a pack

The four models above come with JogBridge. To try a new definition, download and extract this repository, open **Pack editor → Import**, then select the folder containing `manifest.json`. Test with **Virtual device** before selecting a physical input. JogBridge rejects duplicate IDs. Choose **Save copy** when editing a bundled pack.

[Download for Windows](https://jogbridge.riyo.me/en/downloads/) · [Help and feedback](https://github.com/JogBridge/community) · [Pack licenses](NOTICES.md)
