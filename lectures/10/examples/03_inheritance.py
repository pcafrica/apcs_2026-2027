"""Inheritance, overriding, polymorphism and method resolution order."""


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
        super().__init__(first, last)  # Initialize the base-class attributes.
        self.grade = grade


class AdvProgInstructor(AdvProgMember):
    role = "AdvProg instructor"

    def __init__(self, first, last, students=None):
        super().__init__(first, last)
        self.students = [] if students is None else students

    def add_student(self, student):
        self.students.append(student)

    def describe(self):  # Override and extend the base behavior.
        return super().describe() + f", {len(self.students)} student(s)"


class A:
    def method(self):
        return "A"


class B(A):
    def method(self):
        return "B"


class C(A):
    def method(self):
        return "C"


class D(B, C):
    pass


if __name__ == "__main__":
    s1 = AdvProgStudent("Craig", "Smith", 28)
    s2 = AdvProgStudent("Megan", "Scott", 30)
    t = AdvProgInstructor("Grace", "Hopper")
    t.add_student(s1)
    t.add_student(s2)

    for member in [s1, s2, t]:  # Dispatch to each object's describe method.
        print(member.describe())

    print(isinstance(s1, AdvProgMember), issubclass(AdvProgInstructor, AdvProgStudent))

    print(D().method())  # B: found before C in D.__mro__.
    print([k.__name__ for k in D.__mro__])  # ['D', 'B', 'C', 'A', 'object']
