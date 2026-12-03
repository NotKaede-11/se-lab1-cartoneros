def average(grades):
    """Return the average of a list of numbers, or 0 if the list is empty."""
    if not grades:
        return 0
    return sum(grades) / len(grades)
