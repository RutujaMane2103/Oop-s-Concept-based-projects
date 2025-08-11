
# Student Result Management System - Complete in One File

import csv

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks  # dict: {'Math': 90, 'English': 85}
        self.total = sum(marks.values())
        self.percentage = self.total / len(marks)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.percentage >= 90:
            return 'A+'
        elif self.percentage >= 75:
            return 'A'
        elif self.percentage >= 60:
            return 'B'
        elif self.percentage >= 50:
            return 'C'
        else:
            return 'Fail'

    def to_dict(self):
        return {
            'Name': self.name,
            'Roll': self.roll,
            **self.marks,
            'Total': self.total,
            'Percentage': round(self.percentage, 2),
            'Grade': self.grade
        }


class ResultManager:
    def __init__(self, filename='students.csv'):
        self.filename = filename

    def save_student(self, student):
        with open(self.filename, 'a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=student.to_dict().keys())
            if file.tell() == 0:
                writer.writeheader()
            writer.writerow(student.to_dict())

    def display_all(self):
        try:
            with open(self.filename, 'r') as file:
                print("--- All Student Records ---")
                print(file.read())
        except FileNotFoundError:
            print("❌ No student records found.")

    def search_by_roll(self, roll):
        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                found = False
                for row in reader:
                    if row['Roll'] == str(roll):
                        print("--- Student Found ---")
                        for key, value in row.items():
                            print(f"{key}: {value}")
                        found = True
                        break
                if not found:
                    print("❌ Student not found.")
        except FileNotFoundError:
            print("❌ No student records found.")


def main():
    manager = ResultManager()

    while True:
        print("\n--- Student Result Management System ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by Roll No")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter name: ")
            roll = input("Enter roll no: ")
            marks = {}
            for subject in ['Math', 'English', 'Science']:
                try:
                    marks[subject] = int(input(f"Enter marks for {subject}: "))
                except ValueError:
                    print("❌ Invalid input. Please enter a number.")
                    marks[subject] = 0
            student = Student(name, roll, marks)
            manager.save_student(student)
            print("✅ Student record added.")

        elif choice == '2':
            manager.display_all()

        elif choice == '3':
            roll = input("Enter roll number: ")
            manager.search_by_roll(roll)

        elif choice == '4':
            print("Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please select again.")


if __name__ == "__main__":
    main()
