"""Classes, instance and class attributes, class methods and static methods."""


class AdvProgMember:
    campus = "SISSA"  # Class attribute.

    def __init__(self, first, last):
        self.first = first  # Instance attributes belong to this object.
        self.last = last

    def full_name(self):
        return f"{self.first} {self.last}"

    @classmethod
    def from_csv(cls, csv_name):
        first, last = csv_name.split(",")
        return cls(first, last)

    @staticmethod
    def is_exam_date(date):
        return date in ["2027-01-15", "2027-02-12"]


if __name__ == "__main__":
    a = AdvProgMember("Ada", "Lovelace")
    b = AdvProgMember.from_csv("Alan,Turing")

    print(a.full_name())  # Ada Lovelace
    print(AdvProgMember.full_name(a))  # The same method call, written explicitly.
    print(b.full_name(), type(b).__name__)  # Alan Turing AdvProgMember

    AdvProgMember.campus = "UniTS"  # Change the class attribute.
    print(a.campus, b.campus)  # UniTS UniTS

    a.campus = "ICTP"  # Create an instance attribute on a.
    print(a.campus, b.campus)  # ICTP UniTS
    # {'first': 'Ada', 'last': 'Lovelace', 'campus': 'ICTP'}
    print(a.__dict__)

    print(AdvProgMember.is_exam_date("2027-02-12"))  # True
