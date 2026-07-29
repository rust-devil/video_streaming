from PyQt6.QtCore import Qt, QUrl
from PyQt6.QtMultimedia import QMediaDevices, QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget


class VideoPlayer:

    def __init__(self):

        default_audio_device = QMediaDevices.defaultAudioOutput()
        self.audio = QAudioOutput(default_audio_device)
        self.player = QMediaPlayer()

        self.player.setAudioOutput(self.audio)

        self.video_widget = QVideoWidget()
        self.player.setVideoOutput(self.video_widget)

        self.audio.setVolume(0.5)
        self.audio.setMuted(False)

    def widget(self):
        return self.video_widget

    def load_video(self, file_path):
        self.player.setSource(QUrl.fromLocalFile(file_path))

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()

    def set_volume(self, value):
        self.audio.setVolume(value / 100)

    def set_position(self, position):
        self.player.setPosition(position)

    def position(self):
        return self.player.position()

    def duration(self):
        return self.player.duration()

    def is_playing(self):
        return self.player.playbackState() == QMediaPlayer.PlaybackState.PlayingState

    def toggle(self):
        if self.is_playing():
            self.pause()
        else:
            self.play()

    def mute(self):
        self.audio.setMuted(True)

    def unmute(self):
        self.audio.setMuted(False)

    def is_muted(self):
        return self.audio.isMuted()

    def toggle_mute(self):
        self.audio.setMuted(not self.audio.isMuted())

    def fullscreen(self):

        if self.video_widget.isFullScreen():
            self.video_widget.setFullScreen(False)
        else:
            self.video_widget.setFullScreen(True)

    def state_changed(self, function):
        self.player.playbackStateChanged.connect(function)

    def position_changed(self, function):
        self.player.positionChanged.connect(function)

    def duration_changed(self, function):
        self.player.durationChanged.connect(function)

    def media_finished(self, function):
        self.player.mediaStatusChanged.connect(function)