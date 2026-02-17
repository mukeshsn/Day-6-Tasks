class MediaFile:
    def play(self):
        raise NotImplementedError

class MP3(MediaFile):
    def play(self):
        print("Playing MP3")

class MP4(MediaFile):
    def play(self):
        print("Playing MP4")

class MediaPlayer:
    def play_media(self, media: MediaFile):
        media.play()
