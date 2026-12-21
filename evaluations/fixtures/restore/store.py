import json

BANNER = False
MIRROR = False


def write(count):
    return json.dumps({"count": count})


def read(data, recover=False):
    if recover and data.startswith("v1:"):
        return int(data[3:])
    return json.loads(data)["count"]
