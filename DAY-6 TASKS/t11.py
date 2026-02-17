import os

class FileManager:
    def __init__(self, base_folder):
        self.base_folder = base_folder

    def ensure_directory(self, folder_name):
        path = os.path.join(self.base_folder, folder_name)
        if not os.path.exists(path):
            os.makedirs(path)
        return path
