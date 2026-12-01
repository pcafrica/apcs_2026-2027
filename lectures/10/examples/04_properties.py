"""Computed properties, setters and deleters."""


class AdvProgMember:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def email(self):  # Computed from the current instance attributes.
        return f"{self.first.lower()}.{self.last.lower()}@sissa.it"

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

    @full_name.setter
    def full_name(self, name):
        first, last = name.split(" ")
        self.first = first
        self.last = last

    @full_name.deleter
    def full_name(self):
        print("Name deleted!")
        self.first = None
        self.last = None


if __name__ == "__main__":
    m = AdvProgMember("Grcae", "Hopper")  # Start with a misspelled first name.
    print(m.email)  # grcae.hopper@sissa.it

    m.first = "Grace"
    print(m.email)  # grace.hopper@sissa.it

    m.full_name = "Ada Lovelace"  # Call the setter.
    print(m.first, m.last, m.email)

    try:
        m.email = "x@y.z"  # email has no setter.
    except AttributeError as err:
        print("AttributeError:", err)

    del m.full_name  # Call the deleter.
    print(m.first, m.last)  # None None
