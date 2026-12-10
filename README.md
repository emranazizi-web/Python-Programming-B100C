<h1 align="center">Student Attendance Management System</h1>

<p align="center">
  B100 Introduction to Computer Programming with Python<br>
  <b>Emran Azizi</b>
</p>

<p align="center">
  <b>Website:</b>
  <a href="https://emranwebsite7.pythonanywhere.com">emranwebsite7.pythonanywhere.com</a>
</p>

---

## About the project

A small system for a teacher to take attendance. The teacher can see the
courses, add or remove students and mark each student as **Present**,
**Late** or **Absent**. The system works out each student's attendance
percentage.

There are two versions that use the same Python classes:

| Version | File | Made with |
|---------|------|-----------|
| Terminal | `main.py` | Python only |
| Website | `app.py` | Python (Flask), HTML, CSS, JavaScript |

All the data is saved in CSV files, so nothing is lost when the program
closes.

---

## How to run

Download the project, open a terminal in the `Python Code` folder and run:

```
python main.py
```

Nothing needs to be installed. It only uses normal Python.

This is the menu you will see:

```
==================================================
   STUDENT ATTENDANCE MANAGEMENT SYSTEM
==================================================

----------- MENU -----------
1. Show all courses
2. Add a course
3. Show the students in a course
4. Add a student to a course
5. Remove a student from a course
6. Take attendance
7. Show a student's records
0. Exit
Choose an option (0-7):
```

The website version is online at
https://emranwebsite7.pythonanywhere.com, so it does not need to be run
on your computer. Website login:

| User ID | Password |
|---------|----------|
| `Attendance` | `12345` |

---

## Features

- See all courses and add a new course
- Add a student to a course or remove them
- Take attendance for a date (Present, Late or Absent)
- See a student's records and attendance percentage
- A student can join maximum 3 courses
- Attendance cannot be saved for a future date

---

## Project files

```
Student_Attendance_System/
├── Python Code/
│   ├── main.py                 terminal menu (start here)
│   ├── app.py                  website
│   ├── attendance_system.py    loads, saves and manages the data
│   ├── student.py              Student class
│   ├── course.py               Course class
│   └── attendance_record.py    AttendanceRecord class
├── HTML Pages/                 website pages
├── CSS Design/                 website style
├── JavaScript/                 small checks on the pages
└── Data Files/                 students.csv, courses.csv, attendance.csv
```

---

## What I used from the module

- Classes and objects with their own attributes and methods
- `for` and `while` loops
- `if`, `elif` and `else`
- Reading and writing CSV files
- `try` and `except` to handle errors
- More than one Python module
- PEP 8 style, comments and docstrings
- User input through the terminal menu and the website forms
