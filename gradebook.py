# GradeBook Analyzer
# Your Name
# Date: 25 Nov 2025
# Mini Project – Analysing and Reporting Student Grades

import csv

def calculate_average(marks_dict):
    values = list(marks_dict.values())
    return sum(values) / len(values)

def calculate_median(marks_dict):
    values = sorted(marks_dict.values())
    n = len(values)
    if n % 2 == 1:
        return values[n // 2]
    else:
        return (values[n // 2 - 1] + values[n // 2]) / 2

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())

while True:
    print("Welcome to GradeBook Analyzer!")
    print("Choose an option:")
    print("1. Manual Input")
    print("2. Load from CSV")
    choice = input("Enter 1 for Manual Input or 2 for CSV: ")

    marks = {}

    if choice == "1":
        num = int(input("How many students do you want to enter? "))

        for i in range(num):
            name = input("Enter student name: ")
            mark = int(input(f"Enter marks for {name}: "))
            marks[name] = mark

    elif choice == "2":
        file_path = input("Enter CSV file name (with .csv): ")

        with open(file_path, "r") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header if present

            for row in reader:
                if not row:
                    continue
                name = row[0]
                mark = int(row[1])
                marks[name] = mark
    else:
        print("Invalid choice. Please enter 1 or 2.")
        continue

    if not marks:
        print("No marks available to analyze.")
        continue

    # Grade calculation
    grades = {}
    for name, mark in marks.items():
        if mark >= 90:
            grades[name] = "A"
        elif mark >= 80:
            grades[name] = "B"
        elif mark >= 70:
            grades[name] = "C"
        elif mark >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"

    # Grade distribution
    grade_count = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0
    }

    for g in grades.values():
        grade_count[g] += 1

    # Pass/Fail lists
    passed_students = [name for name, mark in marks.items() if mark >= 40]
    failed_students = [name for name, mark in marks.items() if mark < 40]

    print("\nFinal Results:")
    print("Name\t\tMarks\tGrade")
    print("---------------------------------------")

    for name, mark in marks.items():
        print(f"{name}\t\t{mark}\t{grades[name]}")

    # --- Statistics ---
    print("\nStatistics:")
    print(f"Average Marks: {calculate_average(marks):.2f}")
    print(f"Median Marks: {calculate_median(marks):.2f}")
    print(f"Highest Marks: {find_max_score(marks)}")
    print(f"Lowest Marks: {find_min_score(marks)}")

    # --- Grade Distribution ---
    print("\nGrade Distribution:")
    for grade, count in grade_count.items():
        print(f"{grade}: {count}")

    # --- Pass/Fail Summary ---
    print("\nPass/Fail Summary:")
    print(f"Passed Students ({len(passed_students)}): {passed_students}")
    print(f"Failed Students ({len(failed_students)}): {failed_students}")

    choice2 = input("\nDo you want to run the analysis again? (yes/no): ")
    if choice2.lower() != "yes":
        print("Thank you for using GradeBook Analyzer!")
        break
