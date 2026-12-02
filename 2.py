class Student:
    def __init__(self, name, student_id, grades=None):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

s1 = Student(name="Alice", student_id="S001")
s1.add_grade(85)
s1.add_grade(90)
print(f"Average Grade: {s1.average_grade()}")