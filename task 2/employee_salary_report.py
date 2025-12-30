def create_salary_report():
    # Sample employee data: [employee_id, name, salary]
    employees = [
        [101, "Kisan Raj", 50000],
        [102, "Ravi Smith", 65000],
        [103, "Alia Bhatt", 72000],
        [104, "Sunder Kand", 48000],
        [105, "Sushma Swaraj", 90000]
    ]
    
    # Function to calculate total salary payout
    def calculate_total_salary(emp_list):
        return sum(emp[2] for emp in emp_list)
    
    # Function to calculate average salary
    def calculate_average_salary(emp_list):
        return calculate_total_salary(emp_list) / len(emp_list) if emp_list else 0
    
    # Function to find employees earning above average salary
    def find_above_average_earners(emp_list):
        avg_salary = calculate_average_salary(emp_list)
        return [emp for emp in emp_list if emp[2] > avg_salary]
    
    # Generate the report
    total_payout = calculate_total_salary(employees)
    average_salary = calculate_average_salary(employees)
    above_avg_employees = find_above_average_earners(employees)
    
    # Display the report
    print("=== Employee Salary Report ===\n")
    print(f"Total number of employees: {len(employees)}")
    print(f"Total salary payout: ${total_payout:,.2f}")
    print(f"Average employee salary: ${average_salary:,.2f}\n")
    
    print("Employees earning above average salary:")
    print("-" * 40)
    print(f"{'ID':<8} {'Name':<20} {'Salary':>10}")
    print("-" * 40)
    for emp in above_avg_employees:
        print(f"{emp[0]:<8} {emp[1]:<20} ${emp[2]:>9,.2f}")
    
    # Additional statistics
    max_salary = max(emp[2] for emp in employees)
    min_salary = min(emp[2] for emp in employees)
    print(f"\nSalary Range: ${min_salary:,.2f} - ${max_salary:,.2f}")

# Run the salary report
if __name__ == "__main__":
    create_salary_report()
