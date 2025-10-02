# grading_system.py

class GradingSystem:
    def __init__(self):
        self.grades = []

    def add_grade(self, grade: int):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print(f"Ignored invalid grade: {grade}")

    def compute_results(self):
        if not self.grades:
            return "No valid grades entered!"

        avg = sum(self.grades) / len(self.grades)
        point = ((100 - avg) + 10) / 10

        # Remarks
        if avg < 50:
            remarks = "Dropped"
        elif avg < 75:
            remarks = "Failed"
        elif 75 <= avg <= 79:
            remarks = "Passed – Satisfactory"
        elif 80 <= avg <= 84:
            remarks = "Passed – Good"
        elif 85 <= avg <= 89:
            remarks = "Passed – Average"
        elif 90 <= avg <= 99:
            remarks = "Passed – Very Good"
        else:  # 100
            remarks = "Passed – Excellent"

        return {
            "Grades": self.grades,
            "Average": round(avg, 2),
            "Point Grade": round(point, 2),
            "Remarks": remarks,
        }


if __name__ == "__main__":
    print("Student Grading System")
    gs = GradingSystem()

    while True:
        try:
            grade = int(input("Enter grade: "))
            if grade == -1:
                break
            gs.add_grade(grade)
        except ValueError:
            print("Invalid input! Please enter a number.")

    print("\n--- Results ---")
    result = gs.compute_results()
    print(result)