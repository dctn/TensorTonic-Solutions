def lag_features(series: list, lags: list) -> list:
    """
    Returns the lag feature matrix.
    """
    # Write code here
    lag_matrix = []
    i = lags[-1]
    while i < len(series):
        current_row_lag = []
        for lag in lags:
            current_row_lag.append(series[i-lag])

        lag_matrix.append(current_row_lag)
        i += 1
    print(lag_matrix)
    return lag_matrix