from abc import ABC, abstractmethod

class VideoDownloader(ABC):
    @abstractmethod
    def download_video(self, url: str):
        pass

class RealVideoDownloader(VideoDownloader):
    def download_video(self, url: str):
        print(f"Downloaded the video at {url}")

class ProxyVideoDownloader(VideoDownloader):
    def __init__(self):
        self.real_video_downloader = RealVideoDownloader()
        self.cache = {}

    def download_video(self, url: str):
        if url in self.cache:
            print(f"Downloaded the video")
        else:
            self.real_video_downloader.download_video(url=url)

