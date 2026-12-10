# Student Attendance Management System

This is my project for **B100 Introduction to Computer Programming with
Python**.

**Student:** Emran Azizi

## About the project

A small system for a teacher to take attendance. The teacher can see the
courses, add or remove students and mark each student as Present, Late or
Absent. The system works out each student's attendance percentage.

There are two versions that use the same Python classes:

- a **terminal version** (`main.py`) with a menu
- a **website version** (`app.py`) made with Flask, HTML, CSS and JavaScript

All the data is saved in CSV files, so nothing is lost when the program
closes.

## How to run

**Terminal version** (no install needed):

```
cd "Python Code"
python main.py
```

**Website version** (needs Flask):

```
pip install flask
cd "Python Code"
python app.py
```

Then open http://127.0.0.1:5000 and log in with:

- User ID: `Attendance`
- Password: `12345`

## Features

- See all courses and add a new course
- Add a student to a course or remove them
- Take attendance for a date (Present, Late or Absent)
- See a student's records and attendance percentage
- A student can join maximum 3 courses
- Attendance cannot be saved for a future date

## Project files

| Folder | What is inside |
|--------|----------------|
| `Python Code/` | All the Python files |
| `HTML Pages/` | The website pages |
| `CSS Design/` | The style of the website |
| `JavaScript/` | Small checks on the pages |
| `Data Files/` | `students.csv`, `courses.csv`, `attendance.csv` |

The Python files:

- `main.py` - the terminal menu (start here)
- `app.py` - the website
- `attendance_system.py` - loads, saves and manages all the data
- `student.py` - the Student class
- `course.py` - the Course class
- `attendance_record.py` - the AttendanceRecord class

## What I used from the module

- Classes and objects with their own attributes and methods
- `for` and `while` loops
- `if`, `elif` and `else`
- Reading and writing CSV files
- `try` and `except` to handle errors
- More than one Python module
- PEP 8 style, comments and docstrings
- User input through the terminal menu and the website forms
