import sys

class ConfigApp:
    def run(self):
        if len(sys.argv) < 2:
            print("No configuration provided")
        else:
            print("Configuration:", sys.argv[1:])
