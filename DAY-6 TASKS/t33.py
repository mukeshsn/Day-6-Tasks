import os

class DataPipeline:
    def create_output_folder(self, folder):
        os.makedirs(folder, exist_ok=True)
        print("Folder ready:", folder)
