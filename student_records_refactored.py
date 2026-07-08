# =============================================================================
# Student Record Management System
# Programming Fundamentals with Python - Week 8 Refactoring Exercise
#
# Author: Ashenna
# Version: Refactored Object-Oriented Program
# Description:
# This program reads student records from a CSV file, lists all records, and
# searches for a student by ID using binary search. It refactors the original
# top-down program into Student and StudentRoster classes.
# =============================================================================

import csv


class Student:
    """Represents one student record."""

    def __init__(self, student_id, student_name, major, gpa, total_credits):
        """Initialize a student with ID, name, major, GPA, and credits."""
        self.student_id = student_id.strip().upper()
        self.student_name = student_name.strip()
        self.major = major.strip()
        self.gpa = gpa.strip()
        self.total_credits = total_credits.strip()

    def __str__(self):
        """Return a formatted string representation of the student."""
        return (
            f"  Student ID    : {self.student_id}\n"
            f"  Student Name  : {self.student_name}\n"
            f"  Major         : {self.major}\n"
            f"  GPA           : {self.gpa}\n"
            f"  Total Credits : {self.total_credits}"
        )


class GraduateStudent(Student):
    """Represents a graduate student with an added thesis topic."""

    def __init__(self, student_id, student_name, major, gpa, total_credits, thesis_topic="Undeclared"):
        """Initialize a graduate student and store a thesis topic."""
        super().__init__(student_id, student_name, major, gpa, total_credits)
        self.thesis_topic = thesis_topic.strip()

    def __str__(self):
        """Return a formatted string representation of the graduate student."""
        return super().__str__() + f"\n  Thesis Topic  : {self.thesis_topic}"


class StudentRoster:
    """Manages a collection of student records and menu actions."""

    def __init__(self):
        """Initialize the roster with no loaded records."""
        self.students = []
        self.csv_loaded = False
        self.filename = ""

    def load_csv(self, filename):
        """Load student records from a CSV file using csv.DictReader."""
        self.filename = filename.strip()

        try:
            loaded_students = []

            with open(self.filename, newline="") as csv_file:
                csv_reader = csv.DictReader(csv_file)

                for row in csv_reader:
                    try:
                        student = Student(
                            row["StudentID"],
                            row["StudentName"],
                            row["Major"],
                            row["GPA"],
                            row["TotalCredits"]
                        )
                        loaded_students.append(student)
                    except KeyError as error:
                        print(f"Error: Missing expected CSV column: {error}")
                        return False
                    except AttributeError:
                        print("Error: Unexpected row format found in the CSV file.")
                        return False

            # Binary search requires sorted data.
            loaded_students.sort(key=lambda student: student.student_id)
            self.students = loaded_students
            self.csv_loaded = True

            print()
            print(f"Success! {len(self.students)} student record(s) loaded from '{self.filename}'.")
            return True

        except FileNotFoundError:
            print()
            print(f"Error: The file '{self.filename}' was not found.")
            return False
        except csv.Error as error:
            print()
            print(f"Error reading CSV file: {error}")
            return False

    def list_students(self):
        """Display all loaded student records in a formatted table."""
        if not self.csv_loaded:
            print()
            print("No data loaded. Please use Option 1 to read a CSV file first.")
            return

        print()
        print("-" * 82)
        print(f"{'#':<5} {'Student ID':<12} {'Student Name':<22} {'Major':<24} {'GPA':<6} {'Credits'}")
        print("-" * 82)

        for row_number, student in enumerate(self.students, start=1):
            print(
                f"{row_number:<5}"
                f"{student.student_id:<12}"
                f"{student.student_name:<22}"
                f"{student.major:<24}"
                f"{student.gpa:<6}"
                f"{student.total_credits}"
            )

        print("-" * 82)
        print(f"Total records: {len(self.students)}")

    def search_by_id(self, search_id):
        """Search for a student by ID using binary search."""
        if not self.csv_loaded:
            print()
            print("No data loaded. Please use Option 1 to read a CSV file first.")
            return None

        target_id = search_id.strip().upper()
        left_index = 0
        right_index = len(self.students) - 1

        while left_index <= right_index:
            middle_index = (left_index + right_index) // 2
            middle_student = self.students[middle_index]

            # Binary search eliminates half of the remaining records each loop.
            if middle_student.student_id == target_id:
                return middle_student
            elif middle_student.student_id < target_id:
                left_index = middle_index + 1
            else:
                right_index = middle_index - 1

        return None

    def display_search_result(self, search_id):
        """Display the result of a student ID search."""
        found_student = self.search_by_id(search_id)
        normalized_id = search_id.strip().upper()

        print()

        if found_student is None:
            print(f"No student found with ID '{normalized_id}'.")
        else:
            print("Student found!")
            print("-" * 40)
            print(found_student)
            print("-" * 40)

    def run(self):
        """Run the menu loop for the Student Record Management System."""
        print("=" * 60)
        print("   Student Record Management System")
        print("=" * 60)

        while True:
            print()
            print("Please select an option:")
            print("  1. Read CSV")
            print("  2. List CSV Contents")
            print("  3. Search for Student by ID")
            print("  4. Exit")
            print()

            menu_choice = input("Enter your choice (1-4): ").strip()

            if menu_choice == "1":
                filename = input("Enter the CSV filename (e.g., students.csv): ").strip()
                self.load_csv(filename)

            elif menu_choice == "2":
                self.list_students()

            elif menu_choice == "3":
                if not self.csv_loaded:
                    print()
                    print("No data loaded. Please use Option 1 to read a CSV file first.")
                else:
                    search_id = input("Enter the Student ID to search for: ").strip()
                    self.display_search_result(search_id)

            elif menu_choice == "4":
                print()
                print("Thank you for using the Student Record Management System. Goodbye!")
                break

            else:
                print()
                print(f"'{menu_choice}' is not a valid option. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    roster = StudentRoster()
    roster.run()
