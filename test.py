import random
from datetime import datetime


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old."


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average_mark(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

    def display_info(self):
        print(self.introduce())
        print(f"Course: {self.course}")
        print(f"Average Mark: {self.average_mark():.2f}")


def generate_students():
    names = ["John", "Alice", "Bob", "Emma", "David"]
    courses = ["Python", "JavaScript", "C++", "Data Science"]

    students = []

    for _ in range(5):
        name = random.choice(names)
        age = random.randint(18, 25)
        course = random.choice(courses)

        student = Student(name, age, course)

        for _ in range(5):
            student.add_mark(random.randint(50, 100))

        students.append(student)

    return students


def save_report(students, filename):
    with open(filename, "w") as file:
        file.write("STUDENT REPORT\n")
        file.write(f"Generated: {datetime.now()}\n\n")

        for student in students:
            file.write(f"Name: {student.name}\n")
            file.write(f"Age: {student.age}\n")
            file.write(f"Course: {student.course}\n")
            file.write(f"Marks: {student.marks}\n")
            file.write(
                f"Average: {student.average_mark():.2f}\n"
            )
            file.write("-" * 30 + "\n")


def main():
    print("Generating students...\n")

    students = generate_students()

    for student in students:
        student.display_info()
        print()

    top_student = max(
        students,
        key=lambda s: s.average_mark()
    )

    print("Top Student:")
    print(top_student.name)
    print(
        f"Average: {top_student.average_mark():.2f}"
    )

    save_report(students, "report.txt")
    print("\nReport saved to report.txt")


if __name__ == "__main__":
    main()  self.name = name 