"""Flask website for the Student Attendance Management System."""

import os
import sys
from datetime import date

from attendance_system import AttendanceSystem


def start_terminal_version(reason):
    """Run main.py when the website cannot start."""
    print(reason)
    print("Starting the terminal version (main.py) instead...")
    print()
    try:
        from main import main as run_terminal_version
    except ImportError:
        print("main.py was not found next to app.py.")
        sys.exit(1)
    run_terminal_version()
    sys.exit(0)


try:
    from flask import Flask, flash, redirect, render_template, request, \
        send_from_directory, session, url_for
except ImportError:
    start_terminal_version("Flask is not installed, so the website "
                           "cannot start here.")

PYTHON_FOLDER = os.path.dirname(os.path.abspath(__file__))
PROJECT_FOLDER = os.path.dirname(PYTHON_FOLDER)

HTML_FOLDER = os.path.join(PROJECT_FOLDER, "HTML Pages")
CSS_FOLDER = os.path.join(PROJECT_FOLDER, "CSS Design")
JAVASCRIPT_FOLDER = os.path.join(PROJECT_FOLDER, "JavaScript")
DATA_FOLDER = os.path.join(PROJECT_FOLDER, "Data Files")

if __name__ == "__main__" and not os.path.isdir(HTML_FOLDER):
    start_terminal_version("The \"HTML Pages\" folder is not here, so the "
                           "website cannot start.")

app = Flask(__name__, template_folder=HTML_FOLDER,
            static_folder=CSS_FOLDER, static_url_path="/css")
app.secret_key = "b100-student-attendance-project"

system = AttendanceSystem(DATA_FOLDER)


def is_teacher_logged_in():
    """Check if the teacher is logged in."""
    return session.get("teacher") is True


def get_course_rows():
    """Return the course rows for the Dashboard."""
    course_rows = []
    for course in system.courses:
        course_rows.append({
            "course": course,
            "student_count": course.count_students(system.students),
        })
    return course_rows


@app.route("/javascript/<filename>")
def javascript_file(filename):
    """Send a JavaScript file."""
    return send_from_directory(JAVASCRIPT_FOLDER, filename)


@app.route("/", methods=["GET", "POST"])
def login():
    """Login page."""
    if is_teacher_logged_in():
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if system.teacher_login(username, password):
            session["teacher"] = True
            return redirect(url_for("dashboard"))

        flash("Wrong User ID or password.")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    """Dashboard with all courses."""
    if not is_teacher_logged_in():
        return redirect(url_for("login"))

    return render_template("dashboard.html", course_rows=get_course_rows())


@app.route("/add_course", methods=["POST"])
def add_course():
    """Add a new course."""
    if not is_teacher_logged_in():
        return redirect(url_for("login"))

    course_name = request.form.get("course_name", "")
    try:
        course = system.create_course(course_name)
        flash(f"The course {course} was added.")
    except ValueError as error:
        flash(str(error))

    return redirect(url_for("dashboard"))


@app.route("/course/<course_code>")
def course_page(course_code):
    """Course page with the students and attendance options."""
    if not is_teacher_logged_in():
        return redirect(url_for("login"))

    course = system.find_course(course_code)
    if course is None:
        flash("That course does not exist.")
        return redirect(url_for("dashboard"))

    try:
        selected_date = system.check_date(request.args.get("date", ""))
    except ValueError:
        selected_date = date.today().isoformat()

    student_rows = []
    for student in system.get_course_students(course):
        student_rows.append({
            "student": student,
            "saved_status": system.get_saved_status(student, course,
                                                    selected_date),
            "summary": system.get_course_summary(student, course),
        })

    return render_template("course.html", course=course,
                           selected_date=selected_date,
                           student_rows=student_rows)


@app.route("/course/<course_code>/attendance", methods=["POST"])
def save_attendance(course_code):
    """Save the attendance of a course."""
    if not is_teacher_logged_in():
        return redirect(url_for("login"))

    course = system.find_course(course_code)
    if course is None:
        return redirect(url_for("dashboard"))

    try:
        class_date = system.check_date(request.form.get("date", ""))
    except ValueError as error:
        flash(str(error))
        return redirect(url_for("course_page", course_code=course_code))

    for student in system.get_course_students(course):
        status = request.form.get("status_" + student.student_id, "")
        if status == "":
            continue
        try:
            system.mark_attendance(student, course_code, class_date, status)
        except ValueError as error:
            flash(str(error))

    flash(f"Attendance saved for {class_date}.")
    return redirect(url_for("course_page", course_code=course_code,
                            date=class_date))


@app.route("/course/<course_code>/add_student", methods=["POST"])
def add_student(course_code):
    """Add a student to a course."""
    if not is_teacher_logged_in():
        return redirect(url_for("login"))

    course = system.find_course(course_code)
    if course is None:
        return redirect(url_for("dashboard"))

    student_id = request.form.get("student_id", "")
    name = request.form.get("name", "")
    try:
        student = system.add_student_to_course(course, student_id, name)
        flash(f"{student.name} was added to {course.course_name}.")
    except ValueError as error:
        flash(str(error))

    return redirect(url_for("course_page", course_code=course_code))


@app.route("/course/<course_code>/remove_student/<student_id>",
           methods=["POST"])
def remove_student(course_code, student_id):
    """Remove a student from a course."""
    if not is_teacher_logged_in():
        return redirect(url_for("login"))

    course = system.find_course(course_code)
    student = system.find_student(student_id)
    if course is None or student is None:
        return redirect(url_for("dashboard"))

    try:
        system.remove_student_from_course(course, student)
        flash(f"{student.name} was removed from {course.course_name}.")
    except ValueError as error:
        flash(str(error))

    return redirect(url_for("course_page", course_code=course_code))


@app.route("/course/<course_code>/student/<student_id>")
def student_page(course_code, student_id):
    """Records of one student in one course."""
    if not is_teacher_logged_in():
        return redirect(url_for("login"))

    course = system.find_course(course_code)
    student = system.find_student(student_id)
    if course is None or student is None:
        flash("That course or student does not exist.")
        return redirect(url_for("dashboard"))

    return render_template(
        "student.html",
        student=student,
        course=course,
        summary=system.get_course_summary(student, course),
        records=system.get_student_course_records(student, course),
    )


@app.route("/logout")
def logout():
    """Log out."""
    session.clear()
    flash("You have logged out.")
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run()
