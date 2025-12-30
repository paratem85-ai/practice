def reverse_array(arr):
    """Reverse the elements of the array."""
    return arr[::-1]

# Example usage
if __name__ == "__main__":
    numbers = [10, 20, 30, 40, 50]
    reversed_numbers = reverse_array(numbers)
    print(f"Original array: {numbers}")
    print(f"Reversed array: {reversed_numbers}")
