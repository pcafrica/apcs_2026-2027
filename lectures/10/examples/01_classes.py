"""Demo 1: a class, instance vs. class attributes, class and static methods."""


class AdvProgMember:
    campus = "SISSA"  # Class attribute: shared by all instances.

    def __init__(self, first, last):
        self.first = first  # Instance attributes: one copy per object.
        self.last = last

    def full_name(self):
        return f"{self.first} {self.last}"

    @classmethod
    def from_csv(cls, csv_name):
        first, last = csv_name.split(",")
        return cls(first, last)

    @staticmethod
    def is_exam_date(date):
        return date in ["Jan 16th", "Feb 13th"]


a = AdvProgMember("Ada", "Lovelace")
b = AdvProgMember.from_csv("Alan,Turing")

print(a.full_name())                       # Ada Lovelace
print(AdvProgMember.full_name(a))          # Same call, written explicitly.
print(b.full_name(), type(b).__name__)     # Alan Turing AdvProgMember

AdvProgMember.campus = "UniTS"             # Changes the shared attribute.
print(a.campus, b.campus)                  # UniTS UniTS

a.campus = "ICTP"                          # Creates an instance attribute on a only.
print(a.campus, b.campus)                  # ICTP UniTS
print(a.__dict__)                          # {'first': 'Ada', 'last': 'Lovelace', 'campus': 'ICTP'}

print(AdvProgMember.is_exam_date("Feb 13th"))  # True
