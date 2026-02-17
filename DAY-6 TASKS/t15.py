import sys

class EnvironmentChecker:
    def validate(self):
        if sys.version_info < (3, 8):
            sys.exit("Unsupported Python Version")
        print("Environment Supported")
