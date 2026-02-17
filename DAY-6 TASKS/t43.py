import os

class FileTool:
    def list_resources(self, path="."):
        return os.listdir(path)

    def process(self, filename):
        print("Processing file:", filename)
