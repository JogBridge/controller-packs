<p align="center">
  <img src="assets/jogbridge.png" alt="" width="72">
</p>
<h1 align="center">JogBridge コントローラーパック</h1>
<p align="center"><a href="README.md">English</a> · <strong>日本語</strong> · <a href="README.ko.md">한국어</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a></p>
<p align="center">
  <a href="https://jogbridge.riyo.me/?lang=ja#controllers">同梱の105機種を検索</a> ·
  <a href="https://github.com/JogBridge/community/issues/new?template=01-controller-ja.yml">機種をリクエスト</a> ·
  <a href="https://github.com/JogBridge/community/issues/new?template=03-hardware-test-ja.yml">実機テストの結果を送る</a>
</p>

コントローラーパックには、部品の位置や大きさ、各部品が送る入力信号、制御できるLEDなどを定義します。ショートカットやマクロ、アプリごとの割り当ては、各自のPCのプロファイルに保存されます。

## 公開パック一覧

Windows版には[105機種のレイアウト](https://jogbridge.riyo.me/?lang=ja#controllers)を同梱しています。このリポジトリで定義ファイルを公開しているのは次の4機種です。

| 機種 | 入力方式 | 部品数 | 確認状況 |
| --- | --- | ---: | --- |
| [Traktor Kontrol S2 MK1](packs/s2) | HID | 73 | 実機で一部確認 |
| [Traktor Kontrol S4 MK3](packs/s4mk3) | HID | 145 | 入出力をシミュレーションで確認 |
| [Pioneer DJ DDJ-FLX4](packs/flx4) | MIDI | 80 | 入出力をシミュレーションで確認 |
| [Numark Mixstream Pro](packs/mixstream) | MIDI | 67 | 入出力をシミュレーションで確認 |

S2 MK1では、Windowsでの機器検出、入力データの取得、ドライバーが出力データを受け付けたことを確認しました。実際に操作したときの反応や点灯の目視確認については、[実機での報告](https://github.com/JogBridge/community/issues/new?template=03-hardware-test-ja.yml)を募集しています。確認状況は各パックの `capabilities.json` に記録しています。

![筐体の寸法や部品間隔を確認できるパック編集画面](assets/physical-layout.png)

## パックの読み込み

上の4機種はインストール後すぐに選べます。新しい定義を試すときは、ダウンロードしたZIPを展開し、「パック編集 → 読込」で `manifest.json` があるフォルダーを選びます。まず「仮想デバイス」で動作を確認してください。

同じIDのパックは重複して読み込めません。同梱パックを編集するときは「別名で保存」を使います。

## パックの作成

[2部品のMIDIサンプル](examples/two-controls)を出発点にするか、機器を選び「自動配置」でレイアウトを作ります。サンプルはチャンネル1のノート36をパッド、CC 19をノブに使う入力専用の定義です。

| ファイル | 定義する内容 |
| --- | --- |
| `manifest.json` | パックID、バージョン、ライセンス、通信方式、機器の識別条件 |
| `layout.json` | 筐体や部品の寸法、可動範囲、操作領域、画像のパス |
| `inputs.json` | MIDIの別名、相対入力、CCのペア、HIDレポートの各項目 |
| `outputs.json` | 確認済みのLED・メーターのアドレス。入力専用の場合は `{}` |
| `capabilities.json` | 機器の機能と確認状況 |
| `assets/` | 機種ごとの画像。アプリ内の共通素材も利用可能 |

寸法と座標はmm単位です。左上を原点として、中心位置を `x, y`、幅と高さを `w, h`、時計回りの回転角を度数で指定します。最上位の `height` は奥行き、`chassis.height` は筐体の高さです。推定した寸法と参照資料は `provenance` に記録してください。

## 変更を提案するには

1. [既存のIssue](https://github.com/JogBridge/community/issues)を検索し、該当する型番や世代のリクエストがあればリンクします。
2. `packs/` の下に固有のIDでフォルダーを作ります。既存の割り当てを引き継げるよう、同じ部品には同じIDを使います。
3. 「パック編集 → ガイド」で配置を確認します。回転や移動は両方向を試し、出力ごとに確認方法を記録します。
4. Python 3.10以降で `python tools/check_packs.py` を実行し、フォルダー構成と画像参照を検査します。JogBridgeに読み込んで、機器定義や部品配置も検査してください。
5. 機種名、根拠資料、確認方法、既知の制限を記入してプルリクエストを作成します。日本語で提出できます。

共有する権利のあるファイルだけを含め、各マニフェストのライセンス識別子を保持してください。定義ファイルの利用条件は[パックの注意事項](NOTICES.md)に記載しています。
