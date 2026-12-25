"""Argument passing, defaults, *args and **kwargs."""


def add_item_trap(item, bucket=[]):
    """Broken on purpose: the default list is shared between calls."""
    bucket.append(item)
    return bucket


def add_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


def with_item(items, item):
    """Return a new list and leave the original alone."""
    return items + [item]


def total(*numbers, start=0):
    for n in numbers:
        start += n
    return start


def describe(**details):
    return ", ".join(f"{key}={value}" for key, value in details.items())


if __name__ == "__main__":
    print("Trap :", add_item_trap(1), add_item_trap(2))
    print("Fixed:", add_item(1), add_item(2))
    print(total(1, 2, 3, start=10))
    print(describe(name="Pune", code=411))
