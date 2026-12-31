<p align="center">
  <img src="assets/jogbridge.png" alt="" width="72">
</p>
<h1 align="center">JogBridge コントローラーパック</h1>
<p align="center"><a href="README.md">English</a> · <strong>日本語</strong> · <a href="README.ko.md">한국어</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a></p>
<p align="center">
  <a href="https://jogbridge.riyo.me/ja/controllers/">同梱の105機種を検索</a> ·
  <a href="https://github.com/JogBridge/community/issues/new?template=01-controller-ja.yml">機種をリクエスト</a>
</p>

コントローラーパックには、部品の位置や大きさ、各部品が送る入力信号、制御できるLEDなどを定義します。ショートカットやマクロ、アプリごとの割り当ては、各自のPCのプロファイルに保存されます。

## 公開パック一覧

Windows版には[105機種のレイアウト](https://jogbridge.riyo.me/ja/controllers/)を同梱しています。このリポジトリで定義ファイルを公開しているのは次の4機種です。

| 機種 | 入力方式 | 部品数 |
| --- | --- | ---: |
| [Traktor Kontrol S2 MK1](packs/s2) | HID | 73 |
| [Traktor Kontrol S4 MK3](packs/s4mk3) | HID | 145 |
| [Pioneer DJ DDJ-FLX4](packs/flx4) | MIDI | 80 |
| [Numark Mixstream Pro](packs/mixstream) | MIDI | 67 |

![筐体の寸法や部品間隔を確認できるパック編集画面](assets/physical-layout.png)

## パックの読み込み

上の4機種はインストール後すぐに選べます。新しい定義を試すときは、ダウンロードしたZIPを展開し、「パック編集 → 読込」で `manifest.json` があるフォルダーを選びます。まず「仮想デバイス」で動作を確認してください。

同じIDのパックは重複して読み込めません。同梱パックを編集するときは「別名で保存」を使います。

[Windows版を入手](https://jogbridge.riyo.me/ja/downloads/) · [サポート](https://github.com/JogBridge/community/blob/main/README.ja.md) · [パックの利用条件](NOTICES.md)
