def classify_numbers():
    print("Even and Odd Number Classifier")
    print("----------------------------")
    
    # Get user input for numbers
    numbers = []
    while True:
        try:
            num = input("Enter a number (or 'done' to finish): ").strip()
            if num.lower() == 'done':
                break
            numbers.append(int(num))
        except ValueError:
            print("Please enter a valid number or 'done' to finish.")
    
    # Classify numbers
    even_numbers = [num for num in numbers if num % 2 == 0]
    odd_numbers = [num for num in numbers if num % 2 != 0]
    
    # Display results
    print("\nClassification Results:")
    print("----------------------")
    print(f"All numbers: {numbers}")
    print(f"Even numbers: {even_numbers}")
    print(f"Odd numbers: {odd_numbers}")

if __name__ == "__main__":
    classify_numbers()
