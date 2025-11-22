from flask import Flask, render_template, request, send_file, after_this_request
import qrcode
import os
import time

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    # 入力されたテキスト（URLなど）
    text = request.form['video_url'] 
    # ※HTMLのname="video_url"をそのまま流用します（修正不要！）

    # ファイル名を生成（現在時刻を使う）
    filename = f"qrcode_{int(time.time())}.png"

    try:
        # QRコードを作成
        img = qrcode.make(text)
        img.save(filename)

        # お掃除予約（送信後に削除）
        @after_this_request
        def remove_file(response):
            try:
                os.remove(filename)
            except:
                pass
            return response

        # 画像を送信
        return send_file(filename, mimetype='image/png', as_attachment=True)

    except Exception as e:
        return render_template('index.html', message=f"ERROR: {e}")

if __name__ == '__main__':
    app.run(debug=True)