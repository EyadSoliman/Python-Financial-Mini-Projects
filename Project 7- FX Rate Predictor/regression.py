def predict_next_rate(data_points):
    
    """
    Predict the next FX rate using basic linear regression.

    Args:
        data_points (list): List of (x, y) tuples where x = day number, y = rate

    Returns:
        float: Predicted next rate
    """
    
    if len(data_points) < 2:
        raise ValueError("Not enough data to make a prediction.")

    n = len(data_points)
    sum_x = sum(point[0] for point in data_points)
    sum_y = sum(point[1] for point in data_points)
    sum_xy = sum(point[0] * point[1] for point in data_points)
    sum_xx = sum(point[0] ** 2 for point in data_points)

    # Linear regression formula: y = (a * x) + b
    denominator = (n * sum_xx) - (sum_x ** 2)
    if denominator == 0:
        raise ZeroDivisionError("Cannot compute slope. Try with more varied data.")

    a = ((n * sum_xy) - (sum_x * sum_y)) / denominator
    b = ((sum_y * sum_xx) - (sum_x * sum_xy)) / denominator

    next_day = data_points[-1][0] + 1
    prediction = (a * next_day) + b

    return round(prediction, 4)