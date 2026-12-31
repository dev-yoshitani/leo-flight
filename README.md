# レオ 第7版

ロケットと衛星を組み、打ち上げから軌道上の操縦までを自分で試せる3Dゲームです。

**[ブラウザで遊ぶ](https://dev-yoshitani.github.io/leo-flight/)**　·　[画面写真付きの遊び方](https://dev-yoshitani.github.io/leo-flight/遊び方.html)　·　[オフライン版をダウンロード](https://github.com/dev-yoshitani/leo-flight/raw/refs/heads/main/Leo-v7.zip)

## 最初のフライト

- **すぐ人工衛星を操縦したい**　「軌道で遊ぶ」から「観測」を選びます。橙の◇を緑の輪までドラッグして離してください。6回のうち4回、輪を通過できれば成功です。
- **ロケットを作りたい**　「はじめる」で最初の任務へ。部品を取り付けて点火し、飛行結果を見ながら機体を組み直せます。
- **電気推進を試したい**　「推進器の試験台」でガス、電圧、磁石を調整します。安定した設定は保存して衛星に搭載できます。

WebGL 2 対応のブラウザで遊べます。進捗はブラウザに保存されます。オンライン版とオフライン版の記録は別々です。オフラインでは ZIP をすべて展開して `Leo.html` を開いてください。

## 配布について

このリポジトリではゲームの配布版とガイドを公開しています。`python build.py` で ZIP のハッシュとファイル一覧を検査し、GitHub Pages 用のファイルを `site/` に展開します。

地球の昼夜の画像には NASA Earth Observatory の [Blue Marble Next Generation](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-topography-bathymetry/) と [Black Marble](https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/) を加工して使用しています。描画には Three.js を使用し、MIT ライセンスをゲーム本体に収録しています。機体や任務は架空のもので、表示される数値はゲーム内での計算結果です。
