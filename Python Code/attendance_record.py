"""AttendanceRecord class for the attendance system."""


class AttendanceRecord:
    """One attendance entry for a student."""

    VALID_STATUSES = ["Present", "Late", "Absent"]

    def __init__(self, student_id, course_code, date, status):
        """Create a record."""
        self.student_id = student_id
        self.course_code = course_code
        self.date = date
        self.status = ""
        self.set_status(status)

    def set_status(self, status):
        """Change the status."""
        if status not in AttendanceRecord.VALID_STATUSES:
            raise ValueError("Status must be Present, Late or Absent.")
        self.status = status

    def is_present(self):
        """Check if the student was present."""
        return self.status == "Present"

    def is_late(self):
        """Check if the student was late."""
        return self.status == "Late"

    def belongs_to(self, student_id):
        """Check if the record is for this student."""
        return self.student_id == student_id

    def is_for_course(self, course_code):
        """Check if the record is for this course."""
        return self.course_code == course_code

    def is_same_class(self, student_id, course_code, date):
        """Check if the record is for this student, course and date."""
        return (
            self.belongs_to(student_id)
            and self.is_for_course(course_code)
            and self.date == date
        )

    def get_date(self):
        """Return the date."""
        return self.date

    def to_csv_row(self):
        """Return the record as a CSV row."""
        return [self.student_id, self.course_code, self.date, self.status]


# Quick test
if __name__ == "__main__":
    print("Testing the AttendanceRecord class")
    record = AttendanceRecord("GH1030615", "C001", "2026-12-01", "Present")
    print("Record:", record.to_csv_row())
    print("Present?", record.is_present(), " Late?", record.is_late())

    record.set_status("Late")
    print("After changing it to Late:", record.status)

    try:
        AttendanceRecord("GH1030615", "C001", "2026-12-01", "Sick")
    except ValueError as error:
        print("A wrong status is refused:", error)
    print()
    print("To use the full program, run:  python main.py")
