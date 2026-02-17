import sys

class SecureCLI:
    def validate(self):
        if len(sys.argv) != 2:
            sys.exit("Invalid parameters")
        print("Parameters valid")
