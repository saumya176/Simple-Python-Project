# Student Grade Management System

A beginner-friendly, menu-driven Python command-line application for managing student records, subject marks, percentages, and letter grades using only core Python.

## Features

1. **Add a student** — Enter a student's name and marks for `Math`, `Science`, and `English`, with validation to ensure marks are numbers between `0` and `100`.
2. **View all students** — Display a numbered list of all added students and their marks in each subject.
3. **Search for a student by name** — Look up a student (case-insensitive) and view their subject marks.
4. **Calculate total marks and percentage** — Compute total marks out of `300` and overall percentage for a chosen student.
5. **Calculate grade (`A`, `B`, `C`, `D`, or `Fail`)** — Assign a letter grade based on the student's percentage.
6. **Exit the program** — Cleanly exit the menu loop.

### Grading Scale

| Percentage | Grade |
| --- | --- |
| 90% and above | A |
| 75% to 89.99% | B |
| 60% to 74.99% | C |
| 40% to 59.99% | D |
| Below 40% | Fail |

## Python Concepts Used

- **Variables and Data Types**: Strings (`name`), floats (`mark`, `total`, `percentage`), integers (`max_marks`, `index`), and `None`.
- **Lists and Dictionaries**:
  - `SUBJECTS` list to store subject names.
  - `students` list to hold student records.
  - Each student record is a dictionary with `"name"` and a nested `"marks"` dictionary.
- **Functions**: Small, single-purpose functions (`display_menu`, `find_student`, `get_valid_mark`, `calculate_total_and_percentage`, `calculate_grade`, `add_student`, `view_all_students`, `search_student`, `show_total_and_percentage`, `show_grade`, and `main`).
- **Loops and Conditionals**: `while True` loops for the main menu and input validation, `for` loops to iterate through students and subjects, and `if`/`elif`/`else` statements for menu choices, validation, and grade calculation.
- **User Input and Output**: `input()`, `print()`, f-strings, and `try`/`except ValueError` for safe numeric input.

## Project Structure

- `student_grade_system.py` — Main Python program containing all menu logic and helper functions.
- `README.md` — Project documentation and sample output.

## How to Run

1. Make sure Python 3 is installed on your system:
   ```bash
   python --version
   ```
2. Navigate to the project folder and run the program:
   ```bash
   python student_grade_system.py
   ```

## Sample Program Output

```text
========================================
   STUDENT GRADE MANAGEMENT SYSTEM
========================================
1. Add a student
2. View all students
3. Search for a student by name
4. Calculate total marks and percentage
5. Calculate grade (A, B, C, D, or Fail)
6. Exit the program
========================================
Enter your choice (1-6): 1

--- Add a Student ---
Enter student name: Alice
Enter marks for Math (0-100): 105
Invalid marks! Marks must be between 0 and 100.
Enter marks for Math (0-100): abc
Invalid input! Please enter a numeric value.
Enter marks for Math (0-100): 92
Enter marks for Science (0-100): 88
Enter marks for English (0-100): 95
Student 'Alice' added successfully!

========================================
   STUDENT GRADE MANAGEMENT SYSTEM
========================================
1. Add a student
2. View all students
3. Search for a student by name
4. Calculate total marks and percentage
5. Calculate grade (A, B, C, D, or Fail)
6. Exit the program
========================================
Enter your choice (1-6): 2

--- All Students ---

1. Name: Alice
   - Math: 92.00
   - Science: 88.00
   - English: 95.00

========================================
   STUDENT GRADE MANAGEMENT SYSTEM
========================================
1. Add a student
2. View all students
3. Search for a student by name
4. Calculate total marks and percentage
5. Calculate grade (A, B, C, D, or Fail)
6. Exit the program
========================================
Enter your choice (1-6): 3

--- Search for a Student ---
Enter student name to search: alice

Student Found: Alice
  - Math: 92.00
  - Science: 88.00
  - English: 95.00

========================================
   STUDENT GRADE MANAGEMENT SYSTEM
========================================
1. Add a student
2. View all students
3. Search for a student by name
4. Calculate total marks and percentage
5. Calculate grade (A, B, C, D, or Fail)
6. Exit the program
========================================
Enter your choice (1-6): 4

--- Calculate Total Marks and Percentage ---
Enter student name: Alice

Student: Alice
Total Marks: 275.00 / 300
Percentage: 91.67%

========================================
   STUDENT GRADE MANAGEMENT SYSTEM
========================================
1. Add a student
2. View all students
3. Search for a student by name
4. Calculate total marks and percentage
5. Calculate grade (A, B, C, D, or Fail)
6. Exit the program
========================================
Enter your choice (1-6): 5

--- Calculate Grade ---
Enter student name: Alice

Student: Alice
Percentage: 91.67%
Grade: A

========================================
   STUDENT GRADE MANAGEMENT SYSTEM
========================================
1. Add a student
2. View all students
3. Search for a student by name
4. Calculate total marks and percentage
5. Calculate grade (A, B, C, D, or Fail)
6. Exit the program
========================================
Enter your choice (1-6): 6

Exiting Student Grade Management System. Goodbye!
```
