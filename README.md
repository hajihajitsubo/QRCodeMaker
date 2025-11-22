# 🔳 NEO QR Code Generator

未来的なデザインのQRコード生成Webアプリケーションです。
テキストやURLを入力するだけで、瞬時にQRコードを作成・ダウンロードできます。

**🔗 デモアプリはこちら: [https://qrcodemaker-ms73.onrender.com](https://qrcodemaker-ms73.onrender.com)**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.0+-000000?style=for-the-badge&logo=flask&logoColor=white)
![Render](https://img.shields.io/badge/Deployed%20on-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)

## ⚡️ 特徴

- **Cyberpunk & Glassmorphism Design**: ネオン発光とすりガラス効果を取り入れた先進的なUI。
- **Instant Generation**: サーバーサイド（Flask）での高速処理。
- **Auto Cleanup**: 生成された画像ファイルは、ダウンロード完了直後にサーバーから自動削除されるプライバシー設計。
- **Responsive**: PC、スマホどちらでも快適に動作します。

## 🛠 使用技術

- **Backend**: Python 3, Flask, Gunicorn
- **Library**: qrcode[pil]
- **Frontend**: HTML5, CSS3 (CSS Grid, Animations, Glassmorphism)
- **Deployment**: Render

## 🚀 ローカルでの実行方法

自分のPCで動かす場合は以下の手順で行ってください。

```bash
# リポジトリのクローン
git clone [https://github.com/hajihajitsubo/QRCodeMaker.git](https://github.com/hajihajitsubo/QRCodeMaker.git)
cd QRCodeMaker

# 仮想環境の作成と有効化
python3 -m venv venv
source venv/bin/activate

# ライブラリのインストール
pip install -r requirements.txt

# アプリの起動
python app.py
