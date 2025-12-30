def initialize_weekly_expenses():
    """Initialize a dictionary to store daily expenses for a week."""
    return {
        'Monday': 0,
        'Tuesday': 0,
        'Wednesday': 0,
        'Thursday': 0,
        'Friday': 0,
        'Saturday': 0,
        'Sunday': 0
    }

def add_daily_expense(expenses, day, amount):
    """Add or update an expense for a specific day."""
    if day in expenses:
        expenses[day] += amount
        print(f"Added {amount} to {day}'s expenses")
    else:
        print(f"Invalid day. Please enter a valid day of the week.")

def calculate_total_expenses(expenses):
    """Calculate the total weekly expenses."""
    return sum(expenses.values())

def find_highest_spending_day(expenses):
    """Find the day with the highest spending."""
    if not any(expenses.values()):
        return "No expenses recorded yet"
    max_day = max(expenses, key=expenses.get)
    return max_day, expenses[max_day]

def print_weekly_summary(expenses):
    """Print a summary of weekly expenses."""
    print("\n--- Weekly Expense Summary ---")
    for day, amount in expenses.items():
        print(f"{day}: ${amount:.2f}")
    
    total = calculate_total_expenses(expenses)
    print(f"\nTotal weekly expenses: ${total:.2f}")
    
    if total > 0:
        day, amount = find_highest_spending_day(expenses)
        print(f"Highest spending day: {day} (${amount:.2f})")

def main():
    """Main function to run the expense tracker."""
    print("Welcome to Weekly Expense Tracker!")
    print("Available days: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday\n")
    
    expenses = initialize_weekly_expenses()
    
    while True:
        print("\nOptions:")
        print("1. Add daily expense")
        print("2. View weekly summary")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ")
        
        if choice == '1':
            day = input("Enter the day of the week: ").capitalize()
            try:
                amount = float(input("Enter the expense amount: "))
                if amount < 0:
                    print("Please enter a positive amount.")
                    continue
                add_daily_expense(expenses, day, amount)
            except ValueError:
                print("Invalid amount. Please enter a valid number.")
                
        elif choice == '2':
            print_weekly_summary(expenses)
            
        elif choice == '3':
            print("Thank you for using the Weekly Expense Tracker!")
            break
            
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()
