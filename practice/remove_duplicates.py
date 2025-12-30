def remove_duplicates(arr):
    """Remove duplicates from the array while preserving order."""
    seen = set()
    result = []
    for item in arr:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

# Example usage
if __name__ == "__main__":
    numbers = [1, 2, 2, 3, 4, 4, 4, 5, 5]
    unique_numbers = remove_duplicates(numbers)
    print(f"Original array: {numbers}")
    print(f"Array after removing duplicates: {unique_numbers}")
