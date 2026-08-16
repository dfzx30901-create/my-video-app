# サーバー側の疑似コード
from flask import Flask, request
import yt_dlp

app = Flask(__name__)

@app.route('/get_video')
def get_video():
    video_url = request.args.get('url')
    ydl_opts = {'format': 'best'}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=False)
        return {"download_url": info['url']}