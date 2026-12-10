"""Course class for the attendance system."""


class Course:
    """A course that students can join."""

    def __init__(self, course_code, course_name):
        """Create a course."""
        self.course_code = course_code
        self.course_name = course_name

    def matches(self, course_code):
        """Check if the course has this code."""
        return self.course_code == course_code

    def has_name(self, course_name):
        """Check if the course has this name (ignores capitals)."""
        return self.course_name.lower() == course_name.lower()

    def is_taken_by(self, student):
        """Check if a student is in this course."""
        return student.is_registered(self.course_code)

    def count_students(self, students):
        """Count the students in this course."""
        count = 0
        for student in students:
            if self.is_taken_by(student):
                count = count + 1
        return count

    def to_csv_row(self):
        """Return the course as a CSV row."""
        return [self.course_code, self.course_name]

    def __str__(self):
        """Return the course as text."""
        return f"{self.course_name} ({self.course_code})"


# Quick test
if __name__ == "__main__":
    from student import Student

    print("Testing the Course class")
    course = Course("C001", "Python Programming")
    print("Course:", course)
    print("Has the code C001?", course.matches("C001"))
    print("Is it called 'python programming'?",
          course.has_name("python programming"))

    students = [
        Student("GH1030615", "Emran Azizi", ["C001"]),
        Student("GH2000000", "Student 2", ["C001"]),
        Student("GH3000000", "Student 3", []),
    ]
    print("Students in this course:", course.count_students(students))
    print("Row for the CSV file:", course.to_csv_row())
    print()
    print("To use the full program, run:  python main.py")
