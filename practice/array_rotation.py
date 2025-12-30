def rotate_array(arr, k):
    """Rotate the array to the right by k positions."""
    if not arr:
        return []
    k = k % len(arr)  # Handle cases where k > len(arr)
    return arr[-k:] + arr[:-k]

# Example usage
if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7]
    rotation = 3
    rotated = rotate_array(numbers, rotation)
    print(f"Original array: {numbers}")
    print(f"Array after rotating right by {rotation} positions: {rotated}")
