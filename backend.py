import os


class VideoLibrary:

    def __init__(self, folder="videos"):
        self.folder = folder
        self.video_list = []

    def load_videos(self):
        self.video_list.clear()

        if not os.path.exists(self.folder):
            os.makedirs(self.folder)
            return self.video_list

        extensions = (
            ".mp4",
            ".avi",
            ".mkv",
            ".mov",
            ".wmv",
            ".flv",
            ".mpeg",
            ".webm"
        )

        for file_name in os.listdir(self.folder):
            full_path = os.path.join(self.folder, file_name)

            if os.path.isfile(full_path):
                if file_name.lower().endswith(extensions):
                    self.video_list.append(full_path)

        self.video_list.sort()

        return self.video_list

    def search(self, text):
        text = text.lower()

        result = []

        for video in self.video_list:
            name = os.path.basename(video).lower()

            if text in name:
                result.append(video)

        return result

    def get_name(self, path):
        return os.path.basename(path)

    def count(self):
        return len(self.video_list)

    def get(self, index):
        if 0 <= index < len(self.video_list):
            return self.video_list[index]

        return None

    def next_video(self, current_index):
        if self.count() == 0:
            return None

        current_index += 1

        if current_index >= self.count():
            current_index = 0

        return self.video_list[current_index]

    def previous_video(self, current_index):
        if self.count() == 0:
            return None

        current_index -= 1

        if current_index < 0:
            current_index = self.count() - 1

        return self.video_list[current_index]