import os
from pathlib import Path


def emit(result):
    message = "Checks finished"
    print(message)
    if "GITHUB_STEP_SUMMARY" in os.environ:
        with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as output:
            output.write(message + "\n")
