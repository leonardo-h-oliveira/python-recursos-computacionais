"""Report card for a fictional class, including each student's average and result."""

MINIMUM_AVERAGE = 6.0
MINIMUM_ATTENDANCE = 75
SAMPLE_CLASS = [
    {"name": "Anna", "grades": [8.0, 7.5], "attendance": 92},
    {"name": "Ben", "grades": [9.0, 8.0], "attendance": 70},
    {"name": "Maya", "grades": [4.0, 6.0], "attendance": 88},
]


def evaluate_student(name, grades, attendance):
    """Check attendance before checking the grade average."""
    name = name.strip()
    if not name:
        raise ValueError("Enter the student's name.")
    if not grades or any(not 0 <= grade <= 10 for grade in grades):
        raise ValueError("Provide at least one grade, with each grade between 0 and 10.")
    if not 0 <= attendance <= 100:
        raise ValueError("Attendance must be between 0 and 100.")

    average = sum(grades) / len(grades)
    if attendance < MINIMUM_ATTENDANCE:
        status = "Failed: attendance"
    elif average < MINIMUM_AVERAGE:
        status = "Failed: grade average"
    else:
        status = "Passed"

    return {"name": name, "average": average, "status": status}


def generate_report(students):
    results = [evaluate_student(**student) for student in students]
    passing_count = sum(student["status"] == "Passed" for student in results)
    return results, passing_count


def main():
    results, passing_count = generate_report(SAMPLE_CLASS)
    print("Report card for a fictional class")
    for student in results:
        print(f'{student["name"]}: {student["average"]:.2f} | {student["status"]}')
    print(f"Passed: {passing_count}/{len(results)}")


if __name__ == "__main__":
    main()
