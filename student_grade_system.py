"""
Student Grade Management System
A beginner-friendly, menu-driven Python program using basic Python concepts.
"""

# List of subjects for every student (each subject is out of 100 marks)
SUBJECTS = ["Math", "Science", "English"]


def display_menu():
    """Print the main menu options."""
    print("\n" + "=" * 40)
    print("   STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add a student")
    print("2. View all students")
    print("3. Search for a student by name")
    print("4. Calculate total marks and percentage")
    print("5. Calculate grade (A, B, C, D, or Fail)")
    print("6. Exit the program")
    print("=" * 40)


def find_student(students, name):
    """Search for a student by name (case-insensitive) and return the dictionary or None."""
    target_name = name.strip().lower()
    for student in students:
        if student["name"].lower() == target_name:
            return student
    return None


def get_valid_mark(subject):
    """Ask for a subject mark and ensure it is a valid number between 0 and 100."""
    while True:
        raw_input = input(f"Enter marks for {subject} (0-100): ").strip()
        try:
            mark = float(raw_input)
            if 0 <= mark <= 100:
                return mark
            else:
                print("Invalid marks! Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")


def calculate_total_and_percentage(marks):
    """Calculate total marks, maximum possible marks, and percentage."""
    total = 0.0
    for mark in marks.values():
        total += mark

    max_marks = len(marks) * 100
    if max_marks == 0:
        return 0.0, 0, 0.0

    percentage = (total / max_marks) * 100
    return total, max_marks, percentage


def calculate_grade(percentage):
    """Return the letter grade based on the percentage score."""
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


def add_student(students):
    """Prompt the user for a student's name and marks, then store the record."""
    print("\n--- Add a Student ---")

    # Ensure the student name is not blank
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Student name cannot be empty. Please try again.")

    # Prevent duplicate names so lookups stay unambiguous
    if find_student(students, name) is not None:
        print(f"A student named '{name}' already exists.")
        return

    # Collect validated marks for each subject in a dictionary
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_valid_mark(subject)

    # Store the student's data as a dictionary inside the students list
    student = {
        "name": name,
        "marks": marks,
    }
    students.append(student)
    print(f"Student '{name}' added successfully!")


def view_all_students(students):
    """Display all stored students and their subject marks."""
    print("\n--- All Students ---")
    if not students:
        print("No students found. Please add a student first.")
        return

    for index, student in enumerate(students, start=1):
        print(f"\n{index}. Name: {student['name']}")
        for subject, mark in student["marks"].items():
            print(f"   - {subject}: {mark:.2f}")


def search_student(students):
    """Search for a student by name and display their details."""
    print("\n--- Search for a Student ---")
    if not students:
        print("No students found. Please add a student first.")
        return

    name = input("Enter student name to search: ").strip()
    if not name:
        print("Please enter a valid student name.")
        return

    student = find_student(students, name)
    if student is None:
        print(f"No student found with the name '{name}'.")
        return

    print(f"\nStudent Found: {student['name']}")
    for subject, mark in student["marks"].items():
        print(f"  - {subject}: {mark:.2f}")


def show_total_and_percentage(students):
    """Calculate and display total marks and percentage for a chosen student."""
    print("\n--- Calculate Total Marks and Percentage ---")
    if not students:
        print("No students found. Please add a student first.")
        return

    name = input("Enter student name: ").strip()
    student = find_student(students, name)
    if student is None:
        print(f"No student found with the name '{name}'.")
        return

    total, max_marks, percentage = calculate_total_and_percentage(student["marks"])
    print(f"\nStudent: {student['name']}")
    print(f"Total Marks: {total:.2f} / {max_marks}")
    print(f"Percentage: {percentage:.2f}%")


def show_grade(students):
    """Calculate and display the grade for a chosen student."""
    print("\n--- Calculate Grade ---")
    if not students:
        print("No students found. Please add a student first.")
        return

    name = input("Enter student name: ").strip()
    student = find_student(students, name)
    if student is None:
        print(f"No student found with the name '{name}'.")
        return

    _, _, percentage = calculate_total_and_percentage(student["marks"])
    grade = calculate_grade(percentage)
    print(f"\nStudent: {student['name']}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")


def main():
    """Run the main menu loop for the Student Grade Management System."""
    # List to store all student dictionaries in memory
    students = []

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            show_total_and_percentage(students)
        elif choice == "5":
            show_grade(students)
        elif choice == "6":
            print("\nExiting Student Grade Management System. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
