def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    # Write code here
    r = []
    
    for start in range(0,len(values)-window_size+1):
        current = sum(values[start:window_size+start])
        r.append(current/window_size)
    return r