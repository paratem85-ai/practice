def find_average(marks):
    """Calculate the average of marks."""
    return sum(marks) / len(marks)

def find_highest(marks):
    """Find the highest mark in the list."""
    return max(marks)

def find_lowest(marks):
    """Find the lowest mark in the list."""
    return min(marks)

def analyze_marks(marks):
    """Return a dictionary with analysis of marks."""
    return {
        'highest': find_highest(marks),
        'lowest': find_lowest(marks),
        'average': find_average(marks)
    }
