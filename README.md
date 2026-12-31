# レオ 第7版

ロケットと衛星を組み、打ち上げから軌道上の操縦までを自分で試せる3Dゲームです。

**[ゲーム紹介](https://dev-yoshitani.github.io/leo-flight/about/?lang=ja)**　·　[ブラウザで遊ぶ](https://dev-yoshitani.github.io/leo-flight/)　·　[操作ガイド](https://dev-yoshitani.github.io/leo-flight/遊び方.html)　·　[オフライン版をダウンロード](https://github.com/dev-yoshitani/leo-flight/raw/refs/heads/main/Leo-v7.zip)

## なぜ低く飛ぶのが難しい？

任務「離島の診療所」で地上の端末から電波が届くのは、高度約205 kmまで。低く飛ぶほど通信は速くなりますが、空気抵抗も増えます。衛星を押し上げる推進器と、地上局を追いかける通信機は、同じ電池を使います。島の上空でどこまで降りるか、いつ噴射するかを決めるのはプレイヤーです。

## 最初のフライト

- **すぐ人工衛星を操縦したい**　「軌道で遊ぶ」から「観測」を選びます。橙の◇を緑の輪までドラッグして離してください。6回のうち4回、輪を通過できれば成功です。
- **ロケットを作りたい**　「はじめる」で最初の任務へ。部品を取り付けて点火し、飛行結果を見ながら機体を組み直せます。
- **電気推進を試したい**　「推進器の試験台」でガス、電圧、磁石を調整します。安定した設定は保存して衛星に搭載できます。

WebGL 2 対応のブラウザで遊べます。進捗はブラウザに保存されます。オンライン版とオフライン版の記録は別々です。オフラインでは ZIP をすべて展開して `Leo.html` を開いてください。

## 配布について

このリポジトリではゲームの配布版とガイドを公開しています。`python build.py` で ZIP のハッシュとファイル一覧を検査し、GitHub Pages 用のファイルを `site/` に展開します。日英の紹介ページは `about/` から追加します。ゲーム本体と操作ガイドは日本語です。

地球の昼夜の画像には NASA Earth Observatory の [Blue Marble Next Generation](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-topography-bathymetry/) と [Black Marble](https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/) を加工して使用しています。描画には Three.js を使用し、MIT ライセンスをゲーム本体に収録しています。機体や任務は架空のもので、表示される数値はゲーム内での計算結果です。
