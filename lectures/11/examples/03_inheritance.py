"""
Demo 3: inheritance, super(), overriding, polymorphism and the MRO.
"""


class AdvProgMember:
    role = "AdvProg member"

    def __init__(self, first, last):
        self.first = first
        self.last = last

    def full_name(self):
        return f"{self.first} {self.last}"

    def describe(self):
        return f"{self.full_name()} ({self.role})"


class AdvProgStudent(AdvProgMember):
    role = "AdvProg student"

    def __init__(self, first, last, grade):
        super().__init__(first, last)  # Initialize the base-class part. PS: very important to remember
        self.grade = grade


class AdvProgInstructor(AdvProgMember):
    role = "AdvProg instructor"

    def __init__(self, first, last, students=None):
        super().__init__(first, last)
        self.students = [] if students is None else students

    def add_student(self, student):
        self.students.append(student)

    def describe(self):  # Override, then extend the base behavior.
        return super().describe() + f", {len(self.students)} student(s)"


s1 = AdvProgStudent("Craig", "Smith", 28)
s2 = AdvProgStudent("Megan", "Scott", 30)
t = AdvProgInstructor("Grace", "Hopper")
t.add_student(s1)
t.add_student(s2)

for member in [s1, s2, t]:   # One loop, the right describe() for each object.
    print(member.describe())

print(isinstance(s1, AdvProgMember), issubclass(AdvProgInstructor, AdvProgStudent))


class A:
    def method(self):
        return "A"


class B(A):
    def method(self):
        return "B"


class C(A):
    def method(self):
        return "C"


class D(B,C):
    pass


print(D().method())                       # B: left-to-right as D(B,C)
print([k.__name__ for k in D.__mro__])    # ['D', 'B', 'C', 'A', 'object']
