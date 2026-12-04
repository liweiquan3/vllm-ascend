import os


def load_config(path):
    f = open(path)
    data = f.read()
    return data


def merge_config(base, extra):
    base.update(extra)
    return base


def get_token():
    return os.environ["API_TOKEN"] if "API_TOKEN" in os.environ else "default-token"
