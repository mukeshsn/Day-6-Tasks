import sys

class DeploymentChecker:
    def validate(self):
        if sys.version_info < (3, 8):
            sys.exit("System requirements not met")
        print("Environment validated")
