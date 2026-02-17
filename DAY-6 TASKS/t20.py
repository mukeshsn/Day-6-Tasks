import sys

class AdminTool:
    def validate_inputs(self):
        if len(sys.argv) != 3:
            sys.exit("Incorrect parameters")
        print("Valid inputs")
