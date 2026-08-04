import yt_dlp


class VideoDownloader:

    def __init__(self):
        pass

    def download(self, url, folder, quality):

        quality_map = {
            "Best": "bestvideo+bestaudio/best",
            "1080p": "bestvideo[height<=1080]+bestaudio/best",
            "720p": "bestvideo[height<=720]+bestaudio/best",
            "480p": "bestvideo[height<=480]+bestaudio/best",
            "MP3 Audio": "bestaudio"
        }

        ydl_opts = {
            "format": quality_map.get(quality),
            "outtmpl": f"{folder}/%(title)s.%(ext)s",
            "merge_output_format": "mp4",
            "noplaylist": True,
        }

        if quality == "MP3 Audio":

            ydl_opts["postprocessors"] = [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ]

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])