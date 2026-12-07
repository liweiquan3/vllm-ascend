def append_item(items=None):
    items = [] if items is None else items
    items.append("x")
    return items


def divide(a, b):
    if b == 0:
        raise ValueError("divisor must not be zero")
    return a / b
