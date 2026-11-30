# Lab 04 - Exercise 2: Student Marks Investigator
# Topics: Functions, Lists, Aggregation, Performance Classification, and Validation

def calculate_average(marks):
    """
    Calculate and return average of assessment marks.
    Validates marks to ensure they are within [0, 100].
    Returns None if marks are empty or contain invalid values.
    """
    if not marks:
        return None
    for m in marks:
        if not (0 <= m <= 100):
            return None
    return sum(marks) / len(marks)


def classify_performance(average):
    """
    Classify student performance based on the university rubric:
    - Average >= 80: Excellent
    - Average >= 70: Good
    - Average >= 60: Satisfactory
    - Average < 60:  Needs Improvement
    """
    if average is None:
        return "Invalid / Incomplete"
    if average >= 80:
        return "Excellent"
    elif average >= 70:
        return "Good"
    elif average >= 60:
        return "Satisfactory"
    else:
        return "Needs Improvement"


def display_report(students):
    """Display student ID, name, marks, average, and performance category."""
    print(f"{'ID':<6} {'Name':<12} {'Marks':<18} {'Average':<10} {'Performance':<18}")
    print("-" * 68)
    for student in students:
        s_id, name, marks = student
        avg = calculate_average(marks)
        category = classify_performance(avg)
        avg_str = f"{avg:.2f}" if avg is not None else "N/A"
        print(f"{s_id:<6} {name:<12} {str(marks):<18} {avg_str:<10} {category:<18}")
    print()


# Sample data from Lab Manual
students = [
    [201, "Amina", [78, 85, 90]],
    [202, "Rahim", [65, 70, 68]],
    [203, "Nadia", [92, 88, 95]],
    [204, "Hasan", [55, 60, 65]],
    [205, "Tania", [80, 80, 80]]
]

# Additional test cases for validation & edge-case debugging
test_cases = [
    [206, "Farhan", [105, 80, 75]],  # Invalid mark (>100)
    [207, "Sadia", []],               # No marks recorded
    [208, "Kamal", [70, 70, 70]],     # Equal marks; average exactly on the 70 boundary
    [209, "Joy", [60, 70, 80]]        # Tied average with Kamal (both 70.00), same category
]

if __name__ == "__main__":
    print("=== Student Assessment Report ===")
    display_report(students)

    print("=== Testing Debugging Cases (Invalid & Edge Cases) ===")
    display_report(test_cases)
