class Employee:
    def __init__(self, name, department, productivity, attendance, teamwork):
        self.name = name
        self.department = department
        self.productivity = productivity
        self.attendance = attendance
        self.teamwork = teamwork
        self.weighted_score = 0.0
        self.rating = ""

    def evaluate_performance(self, w_prod, w_att, w_team):
        # Calculate weighted score using user-defined weights
        self.weighted_score = (
            (self.productivity * w_prod) + 
            (self.attendance * w_att) + 
            (self.teamwork * w_team)
        )

        # Assign ratings based on score thresholds
        if self.weighted_score >= 85:
            self.rating = "EXCELLENT"
        elif self.weighted_score >= 70:
            self.rating = "GOOD"
        elif self.weighted_score >= 50:
            self.rating = "AVERAGE"
        else:
            self.rating = "POOR"

def main():
    print("=== EMPLOYEE EVALUATION SYSTEM ===")
    

    print("\nEnter the weight percentages for the criteria (total must be 1.0 or 100):")
    try:
        w_prod = float(input("Enter weight for Productivity (e.g., 0.5): "))
        w_att = float(input("Enter weight for Attendance (e.g., 0.2): "))
        w_team = float(input("Enter weight for Teamwork (e.g., 0.3): "))
    except ValueError:
        print("Invalid input. Please enter valid numbers for weights.")
        return
    try:
        n = int(input("\nEnter the number of employees to evaluate: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    employees = []
    for i in range(n):
        print(f"\n--- Enter details for Employee {i+1} ---")
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        
        try:
            productivity = float(input("Enter Productivity score (0-100): "))
            attendance = float(input("Enter Attendance score (0-100): "))
            teamwork = float(input("Enter Teamwork score (0-100): "))
        except ValueError:
            print("Invalid score input. Setting scores to 0.")
            productivity, attendance, teamwork = 0.0, 0.0, 0.0

        emp = Employee(name, department, productivity, attendance, teamwork)
        emp.evaluate_performance(w_prod, w_att, w_team)
        employees.append(emp)

    if not employees:
        print("No employee data entered.")
        return
    print("\n" + "="*56)
    print("--- EMPLOYEE PERFORMANCE EVALUATION REPORT ---")
    print(f"{'Name':<18} | {'Department':<12} | {'Score':<8} | {'Rating':<10}")
    print("-" * 56)
    for emp in employees:
        print(f"{emp.name:<18} | {emp.department:<12} | {emp.weighted_score:<8.2f} | {emp.rating:<10}")
    sorted_employees = sorted(employees, key=lambda x: x.weighted_score, reverse=True)
    
    print("\n--- TOP THREE EMPLOYEES ---")
    limit = min(3, len(sorted_employees))
    for i in range(limit):
        print(f"{i+1}. {sorted_employees[i].name} ({sorted_employees[i].department}) - Score: {sorted_employees[i].weighted_score:.2f}")
    department_scores = {}
    department_counts = {}
    for emp in employees:
        if emp.department not in department_scores:
            department_scores[emp.department] = 0.0
            department_counts[emp.department] = 0
        department_scores[emp.department] += emp.weighted_score
        department_counts[emp.department] += 1

    print("\n--- DEPARTMENT-WISE AVERAGE SCORE ---")
    print(f"{'Department':<12} | {'Average Score':<15}")
    print("-" * 32)
    for dept in department_scores:
        avg_score = department_scores[dept] / department_counts[dept]
        print(f"{dept:<12} | {avg_score:<15.2f}")

if __name__ == "__main__":
    main()
