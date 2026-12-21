import json
from pathlib import Path
import sys

path = Path("settings.json")
if sys.argv[1] == "init":
    try:
        with path.open("x") as output:
            json.dump({"region": "north"}, output)
    except FileExistsError:
        sys.exit(3)
elif sys.argv[1] == "check":
    print("active", json.loads(path.read_text())["region"])
else:
    sys.exit(2)
