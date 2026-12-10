"""Student class for the attendance system."""


class Student:
    """A student and the courses they are in."""

    MAX_COURSES = 3

    def __init__(self, student_id, name, course_codes):
        """Create a student."""
        self.student_id = student_id
        self.name = name
        self.course_codes = course_codes

    def is_registered(self, course_code):
        """Check if the student is in a course."""
        return course_code in self.course_codes

    def can_add_course(self):
        """Check if the student can join another course."""
        return len(self.course_codes) < Student.MAX_COURSES

    def add_course(self, course_code):
        """Add a course to the student."""
        if self.is_registered(course_code):
            raise ValueError(f"{self.name} is already in this course.")

        if not self.can_add_course():
            raise ValueError(
                f"{self.name} cannot join more than "
                f"{Student.MAX_COURSES} courses."
            )

        self.course_codes.append(course_code)

    def remove_course(self, course_code):
        """Remove a course from the student."""
        if not self.is_registered(course_code):
            raise ValueError(f"{self.name} is not in this course.")

        self.course_codes.remove(course_code)

    def to_csv_row(self):
        """Return the student as a CSV row."""
        courses_text = ";".join(self.course_codes)
        return [self.student_id, self.name, courses_text]


# Quick test
if __name__ == "__main__":
    print("Testing the Student class")
    student = Student("GH1030615", "Emran Azizi", [])

    student.add_course("C001")
    student.add_course("C002")
    student.add_course("C003")
    print("Courses after adding 3:", student.course_codes)

    try:
        student.add_course("C004")
    except ValueError as error:
        print("Adding a 4th course is refused:", error)

    student.remove_course("C002")
    print("Courses after removing C002:", student.course_codes)
    print("Row for the CSV file:", student.to_csv_row())
    print()
    print("To use the full program, run:  python main.py")
