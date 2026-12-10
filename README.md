# Student Attendance Management System

My project for B100 Introduction to Computer Programming with Python.
Emran Azizi

It is a small system where a teacher can take attendance for courses and
check each student's records. It has a terminal version and a website
version (Flask). Both use the same Python classes and save the data in
CSV files.

## How to run

Terminal version (no install needed):

```
cd "Python Code"
python main.py
```

Website version (needs Flask):

```
pip install flask
cd "Python Code"
python app.py
```

Then open http://127.0.0.1:5000 and log in with `Attendance` / `12345`.

## What it can do

- show the courses and add a new course
- add a student to a course or remove them
- take attendance (Present, Late or Absent) for a date
- show a student's records and attendance percentage
- a student can be in maximum 3 courses
- dates in the future are not allowed

## Files

- `Python Code/` - main.py (terminal menu), app.py (website),
  attendance_system.py, student.py, course.py, attendance_record.py
- `HTML Pages/`, `CSS Design/`, `JavaScript/` - the website pages
- `Data Files/` - students.csv, courses.csv, attendance.csv

## Python topics I used

Classes and objects, methods, loops, if/else, reading and writing CSV
files, try/except, more than one module, PEP 8 and docstrings.
