def get_student_details():
    name = input("Enter student name: ")
    mark1 = float(input("Enter marks for Subject 1: "))
    mark2 = float(input("Enter marks for Subject 2: "))
    mark3 = float(input("Enter marks for Subject 3: "))
    return name, mark1, mark2, mark3


def calculate_results(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    average = total / 3
    return total, average


def assign_grade(average):
    if average >= 90:
        return "A Grade"
    elif average >= 75:
        return "B Grade"
    elif average >= 50:
        return "C Grade"
    else:
        return "Fail"


def display_result(name, total, average, grade):
    print("\n--- Student Result ---")
    print("Name:", name)
    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Grade:", grade)


name, m1, m2, m3 = get_student_details()
total, average = calculate_results(m1, m2, m3)
grade = assign_grade(average)
display_result(name, total, average, grade)
