"""
Student Attendance Management System - terminal version.

B100 Introduction to Computer Programming with Python
Author: Emran Azizi

Run:  python main.py
"""

import os
import sys
from datetime import date

try:
    from attendance_system import AttendanceSystem
except ImportError:
    print("main.py needs these files in the same folder:")
    print("  attendance_system.py, student.py, course.py, "
          "attendance_record.py")
    print("Please download the whole \"Python Code\" folder.")
    sys.exit(1)


class TerminalMenu:
    """The menu the teacher uses in the terminal."""

    STATUS_LETTERS = {"P": "Present", "L": "Late", "A": "Absent"}

    def __init__(self, system):
        """Create the menu."""
        self.system = system

    def run(self):
        """Keep showing the menu until the teacher exits."""
        print("=" * 50)
        print("   STUDENT ATTENDANCE MANAGEMENT SYSTEM")
        print("=" * 50)

        try:
            while True:
                self.show_menu()
                choice = input("Choose an option (0-7): ").strip()

                if choice == "1":
                    self.show_courses()
                elif choice == "2":
                    self.add_course()
                elif choice == "3":
                    self.show_course_students()
                elif choice == "4":
                    self.add_student()
                elif choice == "5":
                    self.remove_student()
                elif choice == "6":
                    self.take_attendance()
                elif choice == "7":
                    self.show_student_records()
                elif choice == "0":
                    print("Goodbye!")
                    break
                else:
                    print("Please type a number from 0 to 7.")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")

    def show_menu(self):
        """Print the menu."""
        print()
        print("----------- MENU -----------")
        print("1. Show all courses")
        print("2. Add a course")
        print("3. Show the students in a course")
        print("4. Add a student to a course")
        print("5. Remove a student from a course")
        print("6. Take attendance")
        print("7. Show a student's records")
        print("0. Exit")

    def show_courses(self):
        """Print all courses."""
        print("\nCOURSES")
        if not self.system.courses:
            print("  No courses yet.")
        for course in self.system.courses:
            count = course.count_students(self.system.students)
            if count == 1:
                print(f"  {course} - 1 student")
            else:
                print(f"  {course} - {count} students")

    def choose_course(self):
        """Ask the teacher to pick a course."""
        if not self.system.courses:
            print("No courses yet. Add a course first.")
            return None

        print("\nCourses:")
        number = 1
        for course in self.system.courses:
            print(f"  {number}. {course}")
            number = number + 1

        answer = input("Course number: ").strip()
        if not answer.isdigit():
            print("Please type one of the numbers.")
            return None

        index = int(answer) - 1
        if index < 0 or index >= len(self.system.courses):
            print("There is no course with that number.")
            return None
        return self.system.courses[index]

    def choose_student(self, course):
        """Ask the teacher to pick a student from a course."""
        students = self.system.get_course_students(course)
        if not students:
            print("No students are in this course.")
            return None

        print(f"\nStudents in {course.course_name}:")
        number = 1
        for student in students:
            print(f"  {number}. {student.name} ({student.student_id})")
            number = number + 1

        answer = input("Student number: ").strip()
        if not answer.isdigit():
            print("Please type one of the numbers.")
            return None

        index = int(answer) - 1
        if index < 0 or index >= len(students):
            print("There is no student with that number.")
            return None
        return students[index]

    def add_course(self):
        """Add a new course."""
        name = input("\nName of the new course: ")
        try:
            course = self.system.create_course(name)
            print(f"The course {course} was added.")
        except ValueError as error:
            print(error)

    def show_course_students(self):
        """Print the students of a course."""
        course = self.choose_course()
        if course is None:
            return

        students = self.system.get_course_students(course)
        print(f"\nSTUDENTS IN {course.course_name.upper()}")
        if not students:
            print("  No students yet.")
        for student in students:
            summary = self.system.get_course_summary(student, course)
            print(f"  {student.name} ({student.student_id}) - "
                  f"attendance {summary['percentage']}%")

    def add_student(self):
        """Add a student to a course."""
        course = self.choose_course()
        if course is None:
            return

        student_id = input("Student ID: ")
        name = input("Name (press Enter if the student already exists): ")
        try:
            student = self.system.add_student_to_course(course, student_id,
                                                        name)
            print(f"{student.name} was added to {course.course_name}.")
        except ValueError as error:
            print(error)

    def remove_student(self):
        """Remove a student from a course."""
        course = self.choose_course()
        if course is None:
            return

        student = self.choose_student(course)
        if student is None:
            return

        sure = input(f"Remove {student.name}? (y/n): ").strip().lower()
        if sure not in ["y", "yes"]:
            print("Nothing was removed.")
            return

        try:
            self.system.remove_student_from_course(course, student)
            print(f"{student.name} was removed from {course.course_name}.")
        except ValueError as error:
            print(error)

    def take_attendance(self):
        """Take attendance for a course."""
        course = self.choose_course()
        if course is None:
            return

        students = self.system.get_course_students(course)
        if not students:
            print("No students are in this course.")
            return

        date_text = input("Date (YYYY-MM-DD, press Enter for today): ")
        if date_text.strip() == "":
            date_text = date.today().isoformat()

        try:
            date_text = self.system.check_date(date_text.strip())
        except ValueError as error:
            print(error)
            return

        print(f"\nAttendance for {course.course_name} on {date_text}")
        print("Type P = Present, L = Late, A = Absent (Enter = Present)")

        for student in students:
            status = self.ask_status(student)
            try:
                self.system.mark_attendance(student, course.course_code,
                                            date_text, status)
            except ValueError as error:
                print(error)

        print("Attendance saved.")

    def ask_status(self, student):
        """Ask for P, L or A until the answer is valid."""
        while True:
            letter = input(f"  {student.name}: ").strip().upper()
            if letter == "":
                return "Present"
            if letter in TerminalMenu.STATUS_LETTERS:
                return TerminalMenu.STATUS_LETTERS[letter]
            print("  Please type P, L or A.")

    def show_student_records(self):
        """Print a student's records for a course."""
        course = self.choose_course()
        if course is None:
            return

        student = self.choose_student(course)
        if student is None:
            return

        summary = self.system.get_course_summary(student, course)
        print(f"\nRECORDS OF {student.name.upper()} ({student.student_id})")
        print(f"Course: {course}")
        print(f"Total classes: {summary['total']}  |  "
              f"Present: {summary['present']}  |  "
              f"Late: {summary['late']}  |  "
              f"Absent: {summary['absent']}")
        print(f"Attendance: {summary['percentage']}% "
              f"(Late counts as attended)")

        records = self.system.get_student_course_records(student, course)
        if not records:
            print("No attendance has been recorded yet.")
        for record in records:
            print(f"  {record.date}  {record.status}")


def get_data_folder():
    """Return the folder for the CSV files."""
    this_folder = os.path.dirname(os.path.abspath(__file__))

    project_data = os.path.join(os.path.dirname(this_folder), "Data Files")
    if os.path.isdir(project_data):
        return project_data

    data_folder = os.path.join(this_folder, "Data Files")
    os.makedirs(data_folder, exist_ok=True)
    return data_folder


def main():
    """Start the program."""
    try:
        system = AttendanceSystem(get_data_folder())
    except (OSError, ValueError) as error:
        print(f"The program could not start: {error}")
        return

    menu = TerminalMenu(system)
    menu.run()


if __name__ == "__main__":
    main()
