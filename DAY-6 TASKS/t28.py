import sys

class CLIValidator:
    def validate(self):
        if len(sys.argv) < 2:
            sys.exit("Invalid Inputs")
        print("Inputs Valid")
