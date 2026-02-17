import sys

class CommandTool:
    def run(self):
        if len(sys.argv) < 2:
            print("No arguments provided")
            return
        if sys.argv[1] == "start":
            print("Starting process")
        elif sys.argv[1] == "stop":
            print("Stopping process")
        else:
            print("Unknown command")
