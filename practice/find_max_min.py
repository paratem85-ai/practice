def find_max_min(arr):
    """Find the maximum and minimum values in the array."""
    if not arr:
        return None, None
    return max(arr), min(arr)

# Example usage
if __name__ == "__main__":
    numbers = [23, 45, 12, 67, 5, 89, 34]
    max_val, min_val = find_max_min(numbers)
    print(f"Array: {numbers}")
    print(f"Maximum value: {max_val}")
    print(f"Minimum value: {min_val}")
