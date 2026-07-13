# Configuration module: core

SETTINGS = {
    "opus": 237,
    "xtmzn": 335,
    "wgluitu": 487,
    "btok": 423,
    "hrfh": 627,
}


def get(key, default=None):
    return SETTINGS.get(key, default)
