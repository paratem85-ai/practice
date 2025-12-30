from array_operations import analyze_marks

def get_student_marks():
    """Get marks for 10 students from user input."""
    marks = []
    print("Enter marks for 10 students (0-100):")
    for i in range(10):
        while True:
            try:
                mark = float(input(f"Enter marks for student {i+1}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Please enter a value between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    return marks

def display_analysis(results):
    """Display the analysis results."""
    print("\n--- Analysis of Student Marks ---")
    print(f"Highest Mark: {results['highest']}")
    print(f"Lowest Mark: {results['lowest']}")
    print(f"Average Mark: {results['average']:.2f}")

def main():
    print("=== Student Marks Analysis Program ===")
    marks = get_student_marks()
    analysis = analyze_marks(marks)
    display_analysis(analysis)

if __name__ == "__main__":
    main()
