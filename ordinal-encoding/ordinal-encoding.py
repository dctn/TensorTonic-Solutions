def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    encoding_values = {}
    for order in range(len(ordering)):
        encoding_values[ordering[order]] = order

    r = []
    for val in values:
        r.append(encoding_values[val])

    return r