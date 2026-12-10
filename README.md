# 🎓 Student Attendance Management System

A simple web application that helps a teacher **take attendance** for each
course and **view every student's records**.

Created by **Emran Azizi** for the module
**B100 – Introduction to Computer Programming with Python**.

---

## 🌐 Live Website

**👉 https://emranwebsite7.pythonanywhere.com**

| User ID      | Password |
|--------------|----------|
| `Attendance` | `12345`  |

---

## 🖥️ Terminal Version – `main.py`

`main.py` runs the system in the terminal. It uses the same classes as the
website and only needs normal Python, so **nothing has to be installed**.
Download the project (Code → Download ZIP), open a terminal in the
`Python Code` folder and run:

```bash
python main.py
```

The menu lets you do everything the website does: show courses, add a
course, add or remove students, take attendance (P / L / A) and see a
student's records. If there is no data yet, the 3 courses and 3 students
are created automatically.

---

## 🛠️ Built With

| Language / Tool | Used for |
|-----------------|----------|
| **Python**      | All program logic: classes, rules and file handling |
| **Flask**       | Connects the web pages to the Python code |
| **HTML**        | The structure of the pages |
| **CSS**         | The design and layout |
| **JavaScript**  | Small checks, such as empty fields and confirming removals |
| **CSV files**   | Saving students, courses and attendance |

---

## ✨ Features

- **Teacher login** with a User ID and password
- **Dashboard** showing all courses, with a form to **add a new course**
- **Course page** where the teacher can:
  - choose a date and mark each student **Present**, **Late** or **Absent**
  - **add** a student to the course or **remove** one
  - open **View Records** for any student
- **Student records page** showing total, present, late and absent classes,
  the attendance percentage, and every record for that course
- **Input checks**: no future dates, no duplicate courses, and a maximum of
  three courses per student
- **All changes are saved** in CSV files

---

## 🐍 Python Requirements Covered

| Requirement | Where |
|-------------|-------|
| 4 classes | `Student`, `Course`, `AttendanceRecord`, `AttendanceSystem` (+ `TerminalMenu` in main.py) |
| 4+ methods per class | 5, 6, 8 and 26 methods (`TerminalMenu`: 12) |
| Objects and attributes | e.g. `student.name`, `course.course_code`, `record.status` |
| Loops | `for` loops to load and search data, a `while` loop in `make_course_code()` |
| Conditional statements | `if` / `elif` / `else` for login, dates, statuses and limits |
| File reading and writing | `read_csv_file()` and `write_csv_file()` with the `csv` module |
| Exception handling | `try` / `except` for missing files, bad data and invalid input |
| Multiple modules | 6 Python files; `main.py` and `app.py` both use `attendance_system.py`, which uses the other 3 |
| PEP 8 | All Python files pass `pycodestyle` |
| Comments and docstrings | Every module, class and method is documented |
| Interactive functionality | Web forms on the website, and a terminal menu with `input()` in main.py |

---

## 📁 Project Structure

```
Student_Attendance_System/
├── Python Code/
│   ├── main.py                 # Terminal version (start here)
│   ├── app.py                  # Website version: Flask routes
│   ├── attendance_system.py    # AttendanceSystem class – main logic
│   ├── student.py              # Student class
│   ├── course.py               # Course class
│   └── attendance_record.py    # AttendanceRecord class
├── HTML Pages/                 # login, dashboard, course, student pages
├── CSS Design/                 # style.css
├── JavaScript/                 # script.js
└── Data Files/                 # students.csv, courses.csv, attendance.csv
```

---

## 💻 Run the Website on Your Computer

The website is already online (link above). To run it locally you need
**Python 3.10 or newer** and Flask.

**1. Install Flask** (only once):

```bash
pip install flask
```

**2. Start the website.** The program is in the `Python Code` folder.
Either open `Python Code/app.py` in your Python editor and press **Run**,
or type this in a terminal opened in the project folder:

```bash
python "Python Code/app.py"
```

**3. Open http://127.0.0.1:5000** in your browser and log in with
`Attendance` / `12345`. Press `Ctrl + C` in the terminal to stop.

---

## ⚙️ How It Works

1. The teacher clicks a button or submits a form on a web page.
2. Flask (`app.py`) receives it and calls a method of the
   `AttendanceSystem` class.
3. `AttendanceSystem` uses the `Student`, `Course` and `AttendanceRecord`
   objects to apply the rules.
4. The changes are saved to the CSV files in `Data Files`.
5. The updated page is shown with a message such as *"Attendance saved."*
