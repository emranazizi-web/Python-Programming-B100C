"""AttendanceSystem class: manages students, courses and attendance."""

import csv
import os
from datetime import date, datetime

from attendance_record import AttendanceRecord
from course import Course
from student import Student


class AttendanceSystem:
    """Loads, changes and saves all the data."""

    STUDENT_HEADER = ["student_id", "name", "courses"]
    COURSE_HEADER = ["course_code", "course_name"]
    ATTENDANCE_HEADER = ["student_id", "course_code", "date", "status"]

    TEACHER_USERNAME = "Attendance"
    TEACHER_PASSWORD = "12345"

    def __init__(self, data_folder):
        """Create the system and load the CSV files."""
        self.students_file = os.path.join(data_folder, "students.csv")
        self.courses_file = os.path.join(data_folder, "courses.csv")
        self.attendance_file = os.path.join(data_folder, "attendance.csv")

        self.students = []
        self.courses = []
        self.records = []

        if self.is_first_run():
            self.add_sample_data()

        self.load_students()
        self.load_courses()
        self.load_attendance()

    # ----- Files -----

    def read_csv_file(self, file_path):
        """Read a CSV file and return its rows without the header."""
        rows = []
        try:
            with open(file_path, "r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader, None)
                for row in reader:
                    if row:
                        rows.append(row)
        except FileNotFoundError:
            print(f"Note: {os.path.basename(file_path)} was not found.")
        return rows

    def write_csv_file(self, file_path, header, rows):
        """Write a header and rows to a CSV file."""
        try:
            with open(file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(rows)
        except OSError:
            raise ValueError("Sorry, the data could not be saved.")

    def is_first_run(self):
        """Check if none of the CSV files exist yet."""
        for file_path in [self.students_file, self.courses_file,
                          self.attendance_file]:
            if os.path.exists(file_path):
                return False
        return True

    def add_sample_data(self):
        """Save the sample courses and students."""
        self.courses = [
            Course("C001", "Python Programming"),
            Course("C002", "Data Structures and Algorithms"),
            Course("C003", "Database and Big Data"),
        ]
        all_courses = ["C001", "C002", "C003"]
        self.students = [
            Student("GH1030615", "Emran Azizi", list(all_courses)),
            Student("GH2000000", "Student 2", list(all_courses)),
            Student("GH3000000", "Student 3", list(all_courses)),
        ]
        self.save_courses()
        self.save_students()
        self.save_attendance()

        self.courses = []
        self.students = []

    def load_students(self):
        """Load the students from students.csv."""
        for row in self.read_csv_file(self.students_file):
            try:
                student_id, name, courses_text = row
            except ValueError:
                print(f"Skipping a broken student row: {row}")
                continue

            if courses_text == "":
                course_codes = []
            else:
                course_codes = courses_text.split(";")

            self.students.append(Student(student_id, name, course_codes))

    def load_courses(self):
        """Load the courses from courses.csv."""
        for row in self.read_csv_file(self.courses_file):
            if len(row) != 2:
                print(f"Skipping a broken course row: {row}")
                continue
            self.courses.append(Course(row[0], row[1]))

    def load_attendance(self):
        """Load the records from attendance.csv."""
        for row in self.read_csv_file(self.attendance_file):
            try:
                student_id, course_code, class_date, status = row
                record = AttendanceRecord(student_id, course_code,
                                          class_date, status)
            except ValueError:
                print(f"Skipping a broken attendance row: {row}")
                continue
            self.records.append(record)

    def save_students(self):
        """Save the students to students.csv."""
        rows = []
        for student in self.students:
            rows.append(student.to_csv_row())
        self.write_csv_file(self.students_file,
                            AttendanceSystem.STUDENT_HEADER, rows)

    def save_courses(self):
        """Save the courses to courses.csv."""
        rows = []
        for course in self.courses:
            rows.append(course.to_csv_row())
        self.write_csv_file(self.courses_file,
                            AttendanceSystem.COURSE_HEADER, rows)

    def save_attendance(self):
        """Save the records to attendance.csv."""
        rows = []
        for record in self.records:
            rows.append(record.to_csv_row())
        self.write_csv_file(self.attendance_file,
                            AttendanceSystem.ATTENDANCE_HEADER, rows)

    # ----- Login and search -----

    def teacher_login(self, username, password):
        """Check the teacher's login details."""
        correct_username = AttendanceSystem.TEACHER_USERNAME.lower()
        if username.lower() == correct_username and \
                password == AttendanceSystem.TEACHER_PASSWORD:
            return True
        return False

    def find_student(self, student_id):
        """Find a student by ID."""
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def find_course(self, course_code):
        """Find a course by code."""
        for course in self.courses:
            if course.matches(course_code):
                return course
        return None

    def get_course_students(self, course):
        """Return the students in a course."""
        course_students = []
        for student in self.students:
            if course.is_taken_by(student):
                course_students.append(student)
        return course_students

    # ----- Courses and students -----

    def make_course_code(self):
        """Return the next free course code."""
        number = len(self.courses) + 1
        code = "C" + str(number).zfill(3)

        while self.find_course(code) is not None:
            number = number + 1
            code = "C" + str(number).zfill(3)

        return code

    def create_course(self, course_name):
        """Add a new course."""
        course_name = course_name.strip()
        if course_name == "":
            raise ValueError("Please enter a course name.")

        for course in self.courses:
            if course.has_name(course_name):
                raise ValueError(f"The course {course_name} already exists.")

        new_course = Course(self.make_course_code(), course_name)
        self.courses.append(new_course)
        self.save_courses()
        return new_course

    def add_student_to_course(self, course, student_id, name):
        """Add a new or existing student to a course."""
        student_id = student_id.strip().upper()
        name = name.strip()

        if student_id == "":
            raise ValueError("Please enter the student ID.")

        if not student_id.isalnum():
            raise ValueError("The student ID can only have letters "
                             "and numbers.")

        student = self.find_student(student_id)

        if student is None:
            if name == "":
                raise ValueError("Please enter the name of the new student.")
            student = Student(student_id, name, [])
            student.add_course(course.course_code)
            self.students.append(student)
        else:
            student.add_course(course.course_code)

        self.save_students()
        return student

    def remove_student_from_course(self, course, student):
        """Remove a student from a course."""
        student.remove_course(course.course_code)
        self.save_students()

    # ----- Attendance -----

    def check_date(self, date_text):
        """Check a date and return it as YYYY-MM-DD."""
        try:
            class_date = datetime.strptime(date_text, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Please enter a valid date.")

        if class_date > date.today():
            raise ValueError("You cannot mark attendance for a future date.")

        return class_date.isoformat()

    def find_record(self, student_id, course_code, date_text):
        """Find the record for a student, course and date."""
        for record in self.records:
            if record.is_same_class(student_id, course_code, date_text):
                return record
        return None

    def mark_attendance(self, student, course_code, date_text, status):
        """Save or update a student's attendance."""
        if not student.is_registered(course_code):
            raise ValueError(f"{student.name} is not in this course.")

        class_date = self.check_date(date_text)

        record = self.find_record(student.student_id, course_code, class_date)
        if record is None:
            record = AttendanceRecord(student.student_id, course_code,
                                      class_date, status)
            self.records.append(record)
        else:
            record.set_status(status)

        self.save_attendance()

    def get_saved_status(self, student, course, date_text):
        """Return the saved status for a date, or an empty string."""
        record = self.find_record(student.student_id, course.course_code,
                                  date_text)
        if record is None:
            return ""
        return record.status

    def get_student_records(self, student):
        """Return all records of a student."""
        student_records = []
        for record in self.records:
            if record.belongs_to(student.student_id):
                student_records.append(record)
        return student_records

    def get_student_course_records(self, student, course):
        """Return a student's records in one course, sorted by date."""
        course_records = []
        for record in self.get_student_records(student):
            if record.is_for_course(course.course_code):
                course_records.append(record)

        course_records.sort(key=AttendanceRecord.get_date)
        return course_records

    def count_records(self, records):
        """Count Present, Late and Absent and work out the percentage."""
        present = 0
        late = 0
        absent = 0

        for record in records:
            if record.is_present():
                present = present + 1
            elif record.is_late():
                late = late + 1
            else:
                absent = absent + 1

        total = present + late + absent

        if total == 0:
            percentage = 0.0
        else:
            percentage = round((present + late) / total * 100, 1)

        return {
            "total": total,
            "present": present,
            "late": late,
            "absent": absent,
            "percentage": percentage,
        }

    def get_course_summary(self, student, course):
        """Return a student's attendance summary for a course."""
        course_records = self.get_student_course_records(student, course)
        return self.count_records(course_records)


# Quick test (uses a temporary folder)
if __name__ == "__main__":
    import tempfile

    print("Testing the AttendanceSystem class")
    with tempfile.TemporaryDirectory() as test_folder:
        for file_name in ["students.csv", "courses.csv", "attendance.csv"]:
            open(os.path.join(test_folder, file_name), "w").close()

        test_system = AttendanceSystem(test_folder)

        python_course = test_system.create_course("Python Programming")
        print("Course added:", python_course)

        emran = test_system.add_student_to_course(python_course,
                                                  "GH1030615", "Emran Azizi")
        print("Student added:", emran.name)

        test_system.mark_attendance(emran, "C001", "2026-12-01", "Present")
        test_system.mark_attendance(emran, "C001", "2026-12-02", "Late")
        test_system.mark_attendance(emran, "C001", "2026-12-03", "Absent")
        summary = test_system.get_course_summary(emran, python_course)
        print("Summary for Emran:", summary)

        try:
            test_system.check_date("2999-01-01")
        except ValueError as error:
            print("A future date is refused:", error)

        print("Saved files:", sorted(os.listdir(test_folder)))
    print()
    print("To use the full program, run:  python main.py")
