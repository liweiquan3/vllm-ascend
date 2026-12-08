def add(a, b):
    return a + b


def append_item(items=None):
    items = [] if items is None else items
    items.append("x")
    return items
