import os

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QListWidget,
    QPushButton,
    QLabel,
    QSlider,
    QLineEdit,
    QFileDialog,
    QHBoxLayout,
    QVBoxLayout,
    QMessageBox
)

from backend import VideoLibrary
from player import VideoPlayer


class VideoPlayerWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.library = VideoLibrary()
        self.player = VideoPlayer()

        self.current_index = -1

        self.setWindowTitle("Video Streaming")
        self.resize(1200, 700)

        self.create_widgets()
        self.create_layout()

        self.load_videos()

        self.connect_signals()

    def create_widgets(self):

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search videos...")

        self.open_button = QPushButton("Open Folder")

        self.playlist = QListWidget()

        self.video_widget = self.player.widget()

        self.play_button = QPushButton("Play")
        self.pause_button = QPushButton("Pause")
        self.stop_button = QPushButton("Stop")

        self.previous_button = QPushButton("Previous")
        self.next_button = QPushButton("Next")

        self.fullscreen_button = QPushButton("Fullscreen")

        self.position_slider = QSlider(Qt.Orientation.Horizontal)
        self.position_slider.setRange(0, 0)

        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(50)

        self.current_time = QLabel("00:00")
        self.total_time = QLabel("00:00")

    def create_layout(self):

        left_layout = QVBoxLayout()

        left_layout.addWidget(self.search_box)
        left_layout.addWidget(self.playlist)
        left_layout.addWidget(self.open_button)

        right_layout = QVBoxLayout()

        right_layout.addWidget(self.video_widget)

        slider_layout = QHBoxLayout()

        slider_layout.addWidget(self.current_time)
        slider_layout.addWidget(self.position_slider)
        slider_layout.addWidget(self.total_time)

        right_layout.addLayout(slider_layout)

        controls = QHBoxLayout()

        controls.addWidget(self.previous_button)
        controls.addWidget(self.play_button)
        controls.addWidget(self.pause_button)
        controls.addWidget(self.stop_button)
        controls.addWidget(self.next_button)
        controls.addWidget(self.fullscreen_button)

        right_layout.addLayout(controls)

        volume_layout = QHBoxLayout()

        volume_layout.addWidget(QLabel("Volume"))
        volume_layout.addWidget(self.volume_slider)

        right_layout.addLayout(volume_layout)

        main_layout = QHBoxLayout()

        main_layout.addLayout(left_layout, 1)
        main_layout.addLayout(right_layout, 3)

        container = QWidget()
        container.setLayout(main_layout)

        self.setCentralWidget(container)

    def load_videos(self):

        self.playlist.clear()

        videos = self.library.load_videos()

        for video in videos:
            self.playlist.addItem(os.path.basename(video))

        if len(videos) == 0:
            QMessageBox.information(
                self,
                "No Videos",
                "Place MP4 files inside the videos folder."
            )

    def connect_signals(self):

        self.play_button.clicked.connect(self.play_selected)
        self.pause_button.clicked.connect(self.player.pause)
        self.stop_button.clicked.connect(self.player.stop)

        self.next_button.clicked.connect(self.play_next)
        self.previous_button.clicked.connect(self.play_previous)

        self.fullscreen_button.clicked.connect(
            self.player.fullscreen
        )

        self.volume_slider.valueChanged.connect(
            self.player.set_volume
        )

        self.position_slider.sliderMoved.connect(
            self.player.set_position
        )

        self.playlist.itemDoubleClicked.connect(
            self.play_selected
        )

        self.search_box.textChanged.connect(
            self.search_video
        )

        self.open_button.clicked.connect(
            self.open_folder
        )

        self.player.position_changed(
            self.update_position
        )

        self.player.duration_changed(
            self.update_duration
        )

        self.player.media_finished(
            self.media_status_changed
        )

    def play_selected(self):

        row = self.playlist.currentRow()

        if row == -1:
            return

        path = self.library.get(row)

        if path is None:
            return

        self.current_index = row

        self.player.load_video(path)
        self.player.play()

        self.setWindowTitle(
            f"Video Streaming - {os.path.basename(path)}"
        )

    def play_next(self):

        if self.library.count() == 0:
            return

        self.current_index += 1

        if self.current_index >= self.library.count():
            self.current_index = 0

        self.playlist.setCurrentRow(self.current_index)

        self.play_selected()

    def play_previous(self):

        if self.library.count() == 0:
            return

        self.current_index -= 1

        if self.current_index < 0:
            self.current_index = self.library.count() - 1

        self.playlist.setCurrentRow(self.current_index)

        self.play_selected()

    def search_video(self):

        text = self.search_box.text().lower()

        self.playlist.clear()

        if text == "":

            videos = self.library.video_list

        else:

            videos = self.library.search(text)

        for video in videos:
            self.playlist.addItem(
                os.path.basename(video)
            )

    def open_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Choose Video Folder"
        )

        if folder == "":
            return

        self.library.folder = folder

        self.load_videos()

    def update_position(self, position):

        self.position_slider.setValue(position)

        self.current_time.setText(
            self.format_time(position)
        )

    def update_duration(self, duration):

        self.position_slider.setRange(0, duration)

        self.total_time.setText(
            self.format_time(duration)
        )
    def format_time(self, milliseconds):

        seconds = milliseconds // 1000

        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        seconds = seconds % 60

        if hours > 0:
            return f"{hours:02}:{minutes:02}:{seconds:02}"

        return f"{minutes:02}:{seconds:02}"

    def media_status_changed(self, status):

        from PyQt6.QtMultimedia import QMediaPlayer

        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self.play_next()

    def keyPressEvent(self, event):

        key = event.key()

        if key == Qt.Key.Key_Space:
            self.player.toggle()

        elif key == Qt.Key.Key_Right:
            self.player.set_position(
                self.player.position() + 10000
            )

        elif key == Qt.Key.Key_Left:
            self.player.set_position(
                max(0, self.player.position() - 10000)
            )

        elif key == Qt.Key.Key_F11:
            self.player.fullscreen()

        else:
            super().keyPressEvent(event)

    def closeEvent(self, event):

        self.player.stop()

        event.accept()
