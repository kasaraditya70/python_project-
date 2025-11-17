# Student Performance Analyzer
# Libraries required: numpy, pandas
# Install if missing: pip install numpy pandas

import numpy as np
import pandas as pd

# ------------------------------
#  OOP CLASSES
# ------------------------------

class Student:
    def __init__(self, name, roll_no, age, student_class, marks):
        self.name = name
        self.roll_no = roll_no
        self.age = age
        self.student_class = student_class
        self.marks = marks  # dictionary {subject: marks}

    def display_details(self):
        """Display student details in clean format"""
        print(f"\n--- Student Details ---")
        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Age: {self.age}")
        print(f"Class: {self.student_class}")
        print("Marks:")
        for subject, mark in self.marks.items():
            print(f"  {subject}: {mark}")

    def calculate_average(self):
        return np.mean(list(self.marks.values()))

    def calculate_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"


class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, roll_no):
        self.students = [s for s in self.students if s.roll_no != roll_no]

    def overall_performance(self):
        """Return overall mean, median, std of class marks"""
        try:
            all_marks = [s.calculate_average() for s in self.students]
            return {
                "Mean": np.mean(all_marks),
                "Median": np.median(all_marks),
                "Standard Deviation": np.std(all_marks)
            }
        except ZeroDivisionError:
            print("Error: No students in classroom.")
            return {}

    def to_dataframe(self):
        """Convert student list to pandas DataFrame"""
        data = {
            "Name": [s.name for s in self.students],
            "Roll No": [s.roll_no for s in self.students],
            "Age": [s.age for s in self.students],
            "Class": [s.student_class for s in self.students],
            "Average": [s.calculate_average() for s in self.students],
            "Grade": [s.calculate_grade() for s in self.students]
        }
        # Expand subject marks
        subjects = list(self.students[0].marks.keys())
        for sub in subjects:
            data[sub] = [s.marks[sub] for s in self.students]
        return pd.DataFrame(data)


# ------------------------------
#  MAIN PROGRAM
# ------------------------------

def main():
    classroom = Classroom()

    try:
        n = int(input("Enter number of students: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    # Accept student data
    for i in range(n):
        print(f"\nEnter details for student {i+1}:")
        try:
            name = input("Name: ")
            roll_no = int(input("Roll No: "))
            age = int(input("Age: "))
            student_class = input("Class: ")

            subjects = ["Math", "Science", "English"]
            marks = {}
            for sub in subjects:
                marks[sub] = float(input(f"Enter marks for {sub}: "))

            s = Student(name, roll_no, age, student_class, marks)
            classroom.add_student(s)

        except ValueError:
            print("Invalid input type! Skipping this student.")

    # Display all student details
    for s in classroom.students:
        s.display_details()
        print(f"Average: {s.calculate_average():.2f}, Grade: {s.calculate_grade()}")

    # Class overall performance
    print("\n--- Class Overall Performance ---")
    print(classroom.overall_performance())

    # Convert to DataFrame
    df = classroom.to_dataframe()
    print("\n--- DataFrame ---")
    print(df)

    # Pandas operations
    print("\nTop 5 students:")
    print(df.nlargest(5, "Average")[["Name", "Average", "Grade"]])

    print("\nBottom 5 students:")
    print(df.nsmallest(5, "Average")[["Name", "Average", "Grade"]])

    print("\nGroup by Class and calculate average marks:")
    print(df.groupby("Class")[["Average"]].mean())

    # Save to CSV
    try:
        df.to_csv("student_report.csv", index=False)
        print("\nReport saved to student_report.csv")
    except Exception as e:
        print(f"Error saving file: {e}")


# ------------------------------
# RUN
# ------------------------------
if __name__ == "__main__":
    main()


