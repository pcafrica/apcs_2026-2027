"""
Demo 4: computed attributes with @property, setters and deleters.
"""


class AdvProgMember:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def email(self):  # Computed on every access: never out of date.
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


m = AdvProgMember("Grcae", "Hopper")  # Typo!
print(m.email)              # grcae.hopper@sissa.it
m.first = "Grace"
print(m.email)              # grace.hopper@sissa.it  (no parentheses)

m.full_name = "Ada Lovelace"   # Calls the setter.
print(m.first, m.last, m.email)

try:
    m.email = "x@y.z"       # No setter defined for email.
except AttributeError as err:
    print("AttributeError:", err)

del m.full_name             # Calls the deleter.
print(m.first, m.last)      # None None
