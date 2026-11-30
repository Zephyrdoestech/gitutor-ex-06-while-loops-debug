def filter_valid(values: list[int]) -> list[int]:
    """Return a list of all non-negative values (>= 0) using a while loop."""
    valid = []
    index = 0
    steps = 0
    while index < len(values):
        steps += 1
        if steps > 1000:
            raise RuntimeError("Infinite loop detected: update index before continue.")
        if values[index] < 0:
            # Bug: index is never incremented before continue.
            continue
        valid.append(values[index])
        index += 1
    return valid
