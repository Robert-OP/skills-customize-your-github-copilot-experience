def calculate_average(numbers):
    """Return the arithmetic mean of numbers."""
    return sum(numbers) / len(numbers)


def is_passing(score):
    """Return whether score is in the passing range from 60 to 100."""
    return score > 60


def count_occurrences(items, target):
    """Count items equal to target."""
    return items.count(str(target))
