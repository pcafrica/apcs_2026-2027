<!--
title: Lecture 10
paginate: true

_class: titlepage
-->

# Lecture 10
<br>

## Object-oriented programming in Python. Modules and packages.
<br>

#### Advanced Programming for Computational Science<br>SISSA, UniTS, 2026-2027

###### Valentin Nkana Ngan

###### 01 Dec 2026

---

# Outline

1. **OOP in Python**: classes, `self`, attributes, class/static methods, magic methods.
2. **Inheritance and polymorphism**: subclasses, `super()`, composition, overriding, MRO, duck typing, ABCs, exceptions.
3. **Decorators and properties**: properties, writing decorators, `@dataclass`.
4. **Modules and packages**: `import`, `__name__`, packages, `pip`, virtual environments.

Four short live demos: **predict → run → explain**. Reference slides for self-study are in the appendix.

---

<!--
_class: titlepage
-->

# Object-oriented programming in Python

---

# Object-oriented programming in Python

Classes define custom types. Like a `dict` or a `list`, an object created from a class is an **instance** of that type.

```python
d = dict()

print(type(d))     # <class 'dict'>
print(type(dict))  # <class 'type'>
```

`d` is an object of type `dict`. The class `dict` is itself an object of type `type`.

---

# The need for custom classes

Start by storing a course member in a dictionary:

```python
advprog1 = {
    'first': 'Ada',
    'last': 'Lovelace',
    'email': 'ada.lovelace@sissa.it',
}
```

To extract a member's full name, we define a function:
```python
def full_name(first, last):
    return f"{first} {last}"

full_name(advprog1['first'], advprog1['last'])
```

The data and `full_name` are separate. A class can group them behind an interface, instead of repeating dictionary keys such as `'first'`.

---

# Defining a class

A class defines a type for course members:

```python
class AdvProgMember:
    pass
```

Add `__init__` to initialize each instance:

```python
class AdvProgMember:
    def __init__(self, first, last):
        self.first = first
        self.last = last
        self.email = first.lower() + "." + last.lower() + "@sissa.it"
```

---

# `self`: the object, made explicit

```python
myobject.method(arg1, arg2)
MyClass.method(myobject, arg1, arg2)  # Equivalent for this instance method.
```

- **What:** the first parameter of an instance method receives the object.
- **Who passes it:** Python, automatically. You never write it in the call.
- **Name:** `self` is a convention, not a keyword, but always use it.
- **No arguments?** Still one parameter: `def method(self):`.
- **C++:** `self` ≈ `this`, but explicit. Use `self.first` to access an instance attribute.

Forget it and the call fails:
> TypeError: AdvProgMember.full_name() takes 0 positional arguments but 1 was given

---

# The `__init__` method

- **When:** runs automatically right after a new object is created.
- **What for:** *initialization*, i.e. giving the object its starting attributes.
- **Normal use:** calling the class, `AdvProgMember(...)`, invokes it automatically.
- **Name:** double underscores on both sides, like every special ("dunder") method.

```python
advprog1 = AdvProgMember('Ada', 'Lovelace')
print(advprog1.first)
print(advprog1.last)
print(advprog1.email)
```

---

# Methods

Define `full_name` as an instance method:

```python
class AdvProgMember:
    def __init__(self, first, last):
        self.first = first
        self.last = last
        self.email = first.lower() + "." + last.lower() + "@sissa.it"

    def full_name(self):  # Notice 'self' as an input argument.
        return f"{self.first} {self.last}"

advprog1 = AdvProgMember('Ada', 'Lovelace')
print(advprog1.full_name())
```

---

# Class vs. object (or instance) attributes

Instance attributes belong to each object. Class attributes, such as `campus`, are defined in the class body and shared through the class.

```python
class AdvProgMember:
    role = "Advanced Programming member"
    campus = "SISSA"  # Shared by all instances!

    def __init__(self, first, last):
        self.first = first
        self.last = last
        self.email = first.lower() + "." + last.lower() + "@sissa.it"

AdvProgMember.campus = "UniTS"  # Update the class attribute.
advprog1 = AdvProgMember('Ada', 'Lovelace')
print(advprog1.campus, AdvProgMember.campus)  # UniTS UniTS
```

Assigning `advprog1.campus = ...` creates an instance attribute that hides the class attribute.

---

# Class methods

A **class method** receives the class as `cls`. It can provide an alternative constructor.

`@classmethod` is a *decorator*: its syntax is explained later.

```python
class AdvProgMember:
    # ... __init__ and full_name as before.

    @classmethod
    def from_csv(cls, csv_name):
        first, last = csv_name.split(',')
        return cls(first, last)  # Create a new instance of the class and return it.

advprog1 = AdvProgMember.from_csv('Ada,Lovelace')
advprog1.full_name()
```

---

# Static methods

**Static methods**, marked with `@staticmethod` (another decorator), operate independently of instances and classes but are relevant to the class.

```python
class AdvProgMember:
    @staticmethod
    def is_exam_date(date):
        return date in ["2027-01-15", "2027-02-12"]

print(AdvProgMember.is_exam_date("2026-12-02"))  # False
print(AdvProgMember.is_exam_date("2027-02-12"))  # True
```

---

# Magic methods (1/3)

**Special methods**, also called *magic* or *dunder* methods, let objects respond to operators and built-in functions. Their names start and end with double underscores.

**Example:** `__add__`, `__str__`, and `__repr__`.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other_point):
        return Point(self.x + other_point.x, self.y + other_point.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

point1 = Point(1, 2)
point2 = Point(3, 4)
result = point1 + point2  # Call point1.__add__(point2).
print(point1)             # Call point1.__str__(): (1, 2).
print(repr(point2))       # Call point2.__repr__(): Point(3, 4).
```

---

# Magic methods (2/3)

**Example:** `__eq__` and `__call__`.

```python
class CustomObject:
    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        if not isinstance(other, CustomObject):
            return NotImplemented  # Let Python try other.__eq__ or fall back.
        return self.value == other.value

    def __call__(self, *args, **kwargs):
        """Make the object callable, like C++ operator()."""
        return f"Called with args: {args}, kwargs: {kwargs}."

obj1 = CustomObject(42)
obj2 = CustomObject(42)
print(obj1 == obj2)  # Output: True
print(obj1 is obj2)  # Output: False (two distinct objects).

result = obj1(1, 2, key="value")
print(result)  # Output: Called with args: (1, 2), kwargs: {'key': 'value'}.
```

---

# Magic methods (3/3)

**Example:** `__getitem__` and `__setitem__`.

```python
class MyContainer:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        self.data[index] = value

container = MyContainer([1, 2, 3, 4, 5])
print(container[2])  # Output: 3

container[2] = 10
print(container[2])  # Output: 10
```

---

# Live demo 1: classes and magic methods

```bash
cd lectures/10/examples
python3 01_classes.py
python3 02_point.py
```

**Predict before running:**
1. After `AdvProgMember.campus = "UniTS"` and then `a.campus = "ICTP"`, what are `a.campus` and `b.campus`?
2. What does `a.__dict__` contain?
3. What does `print([p, q])` show: `__str__` or `__repr__`?
4. Is `p == Point(1, 2)` true? Is `p is Point(1, 2)`?

---

<!--
_class: titlepage
-->

# Inheritance and polymorphism

---

# Inheritance and subclasses (1/4)

A subclass inherits the interface of a base class. Start from `AdvProgMember` and specialize it for students and instructors.

```python
class AdvProgMember:
    ...  # As before.
```

Now, to create an `AdvProgStudent` class inheriting from `AdvProgMember`:

```python
class AdvProgStudent(AdvProgMember):
    pass
```

---

# Inheritance and subclasses (2/4)

Creating instances of `AdvProgStudent` and accessing inherited methods:

```python
student1 = AdvProgStudent('Craig', 'Smith')
student2 = AdvProgStudent('Megan', 'Scott')
print(student1.full_name())
print(student2.full_name())
```

Here, `AdvProgStudent` **inherits** methods like `full_name()` from `AdvProgMember`.

To fine-tune the `AdvProgStudent` class, we adjust attributes:

```python
class AdvProgStudent(AdvProgMember):
    role = "AdvProg student"
```

---

# Where does Python find an attribute?

![w:1160 Attribute lookup: instance, then class, then base classes, then object](images/attribute-lookup.svg)

---

# Inheritance and subclasses (3/4)

Now, creating a student instance reflects the updated role:

```python
student1 = AdvProgStudent('John', 'Smith')
print(student1.role)
```

**Adding** an *instance attribute* like `grade` using `super()`, or the base class name:

```python
class AdvProgStudent(AdvProgMember):
    role = "AdvProg student"

    def __init__(self, first, last, grade):
        super().__init__(first, last)  # Preferred. Or the following:
        # AdvProgMember.__init__(self, first, last)
        self.grade = grade

student1 = AdvProgStudent('John', 'Smith', 28)
```

---

# Inheritance and subclasses (4/4)

Creating another subclass, `AdvProgInstructor`, with additional methods:

```python
class AdvProgInstructor(AdvProgMember):
    role = "AdvProg instructor"

    def __init__(self, first, last, students=None):
        super().__init__(first, last)
        self.students = ([] if students is None else students)

    def add_student(self, student):
        self.students.append(student)

instructor1 = AdvProgInstructor('Grace', 'Hopper')
instructor1.add_student(student1)
instructor1.add_student(student2)
```

`students=None`, **not** `students=[]`: a default value is created once, so a default list would be shared by every instructor.

---

# How inheritance works

- **Syntax:** base classes go in parentheses: `class AdvProgStudent(AdvProgMember):`.
- **Subclass without `__init__`:** the base `__init__` is inherited and runs automatically.
- **Subclass with its own `__init__`:** it *replaces* the base one, so the base part is **not** initialized unless you call it.

| C++                                               | Python                                                   |
| ------------------------------------------------- | -------------------------------------------------------- |
| Base constructor always runs first, automatically | `__init__` is an ordinary method, found by normal lookup |

Define `__init__` in a subclass → call `super().__init__(...)`.

---

# Inheritance or composition?

|         | Inheritance: **is-a**                  | Composition: **has-a**                                |
| ------- | -------------------------------------- | ----------------------------------------------------- |
| Example | `AdvProgStudent(AdvProgMember)`        | `AdvProgInstructor` *has* a list of students          |
| Code    | `class B(A):`                          | store an object as an attribute: `self.part = A(...)` |
| You get | all of `A`'s interface, like it or not | only what you choose to delegate                      |

```python
class Simulation:
    def __init__(self, mesh, solver):
        self.mesh = mesh
        self.solver = solver

    def run(self):
        return self.solver.solve(self.mesh)  # Delegate the work.
```

Same rule as Lecture 04: inherit only for a true *is-a*; otherwise compose.

---

# Overriding and polymorphism through inheritance

A subclass can **override** a method; `super()` lets it **extend** the base version:

```python
class AdvProgMember:
    # ...
    def describe(self):
        return f"{self.full_name()} ({self.role})"

class AdvProgInstructor(AdvProgMember):
    # ...
    def describe(self):  # Override.
        return super().describe() + f", {len(self.students)} student(s)"

for member in [student1, student2, instructor1]:
    print(member.describe())  # The right method for each object's actual type.
```

```python
isinstance(student1, AdvProgMember)            # True: a student *is a* member.
issubclass(AdvProgInstructor, AdvProgStudent)  # False.
```

---

# Method Resolution Order (MRO)

**MRO** determines the order in which Python searches for methods and attributes in a class hierarchy, critical for multiple inheritance, such as in the *diamond problem*:

```python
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

d = D()
print(d.method())  # Multiple inheritance: which method() is called?
```

---

# The diamond, step by step

![w:1160 MRO of the diamond: D, B, C, A, object; the search stops at B](images/mro-diamond.svg)

---

# Viewing the MRO

```python
print(D.mro())
# [<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>]
# D searches: itself → B → C → A → object

print(D.__mro__)  # Alternative syntax (a tuple).
```

Python (since v2.3) uses the [**C3 linearization** algorithm](https://www.geeksforgeeks.org/python/c3-linearization-algorithm-in-python/) to compute MRO, ensuring:
1. **Children before parents**: A subclass is always checked before its parent classes.
2. **Left-to-right order preserved**: `class D(B, C)` checks B before C.
3. **Monotonicity**: If A comes before B in a parent's MRO, A comes before B in all subclasses.
4. **Consistency**: Python raises `TypeError` if no valid ordering exists.

`super()` follows the MRO too: in `B`, `super().method()` called on a `D` object goes to `C`, not `A`.

---

# Polymorphism without inheritance: duck typing

Python checks the required methods at runtime; the classes need no common base:

```python
def make_it_speak(animal):
    print(animal.speak())

class Dog:
    def speak(self):
        return "Woof!"

class Robot:
    def speak(self):
        return "Beep boop!"

# Both work, even though they're unrelated classes.
make_it_speak(Dog())
make_it_speak(Robot())
```

*"If it walks like a duck and quacks like a duck, it's a duck."*

---

# Abstract Base Classes (ABC)

For more formal **polymorphism**, Python provides **Abstract Base Classes**:

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        """Must be implemented by subclasses."""
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

shape = Shape()  # TypeError: Can't instantiate abstract class Shape...

# In order to be instantiable, a class must implement all abstract methods.
rect = Rectangle(5, 3)
```

---

# Inheritance in everyday code: your own exceptions

```python
class SolverError(Exception):  # Base class for this library's errors.
    pass

class ConvergenceError(SolverError):  # A more specific error.
    def __init__(self, iterations):
        super().__init__(f"no convergence after {iterations} iterations")
        self.iterations = iterations

try:
    raise ConvergenceError(100)
except SolverError as err:  # Also catches ConvergenceError.
    print(type(err).__name__, "-", err, "-", err.iterations)
```
> ConvergenceError - no convergence after 100 iterations - 100

- Derive application errors from `Exception` or a suitable subclass.
- Catch `SolverError` for this hierarchy, or `ConvergenceError` specifically.

---

# Live demo 2: inheritance and polymorphism

```bash
python3 03_inheritance.py
```

**Predict before running:**
1. What does the `for member in [s1, s2, t]` loop print for the instructor?
2. `isinstance(s1, AdvProgMember)`? `issubclass(AdvProgInstructor, AdvProgStudent)`?
3. `D().method()` and the names in `D.__mro__`?

**Then try:** comment out `super().__init__(first, last)` in `AdvProgStudent`. What fails, and where?

---

# OOP: C++ vs. Python

| Aspect           | C++                                                   | Python                                                |
| ---------------- | ----------------------------------------------------- | ----------------------------------------------------- |
| **The object**   | implicit `this`; `int` is primitive                   | explicit `self`; even `int` is an object              |
| **Access**       | enforced keywords                                     | conventions: `_x`; `__x` → `_Cls__x`                  |
| **Constructors** | overloading                                           | one `__init__` + `@classmethod`                       |
| **Destructors**  | `~C()`, deterministic (RAII)                          | `__del__` unreliable: use `with`                      |
| **Operators**    | `operator+`, `operator<<`                             | `__add__`, `__str__`, ...                             |
| **Polymorphism** | `virtual` + base pointer/ref; checked at compile time | every method "virtual" (MRO); duck typing at run time |

**Key philosophical difference:** C++ enforces encapsulation and type safety at **compile time**; Python trusts developers to follow conventions (*"we're all consenting adults here"*).

---

<!--
_class: titlepage
-->

# Decorators and properties

---

# Decorators

- A decorator **wraps** a function to add behavior before/after it, without editing its body.
- It is just a function that takes a function and returns a (new) function.
- Functions are objects in Python, so they can be passed around and replaced.

```python
@classmethod
def from_csv(cls, csv_name): ...

# is exactly the same as:
def from_csv(cls, csv_name): ...
from_csv = classmethod(from_csv)
```

`@d` above `def f` means `f = d(f)`.

---

# Getters and setters: the problem

Recall `AdvProgMember`, where `email` is computed **once**, in `__init__`:

```python
class AdvProgMember:
    def __init__(self, first, last):
        # ...
        self.email = first.lower() + "." + last.lower() + "@sissa.it"
```

Instances of `AdvProgMember` can be created and accessed:

```python
advprog1 = AdvProgMember('Grcae', 'Hopper')  # Typo!
print(advprog1.first)
print(advprog1.last)
print(advprog1.email)
print(advprog1.full_name())
```

---

# Getters: the `@property` decorator (1/2)

Correct the first name: the stored email still contains the original spelling.

```python
advprog1.first = 'Grace'
print(advprog1.first)
print(advprog1.last)
print(advprog1.email)  # Still prints grcae.hopper@sissa.it!
print(advprog1.full_name())
```

Define `email` as a computed attribute with `@property`:

```python
class AdvProgMember:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def email(self):
        return self.first.lower() + "." + self.last.lower() + "@sissa.it"
```

---

# Getters: the `@property` decorator (2/2)

The property recomputes `email` from the current attributes:

```python
advprog1 = AdvProgMember('Grcae', 'Hopper')
advprog1.first = 'Grace'
print(advprog1.first)
print(advprog1.last)
print(advprog1.email)  # grace.hopper@sissa.it; no parentheses.
print(advprog1.full_name())
```

We could do the same with the `full_name()` method:

```python
class AdvProgMember:
    # ...

    @property
    def full_name(self):
        return f"{self.first} {self.last}"
```

---

# Setter methods (1/2)

But what happens if we instead want to make a change to the full name now?

```python
advprog1.full_name = 'Ada Lovelace'
```
> AttributeError: property 'full_name' of 'AdvProgMember' object has no setter

We get an error: class instance doesn't know what to do with the value it was passed. Ideally, we'd like our class instance to use this full name information to update `self.first` and `self.last`.

---

# Setter methods (2/2)

To handle this action, we need a `setter`, defined using the decorator `@<attribute>.setter`:

```python
class AdvProgMember:
    # ...

    @full_name.setter
    def full_name(self, name):
        # We could add validation here!
        first, last = name.split(' ')
        self.first = first
        self.last = last
```

Setting the `full_name` now updates the attributes:

```python
advprog1 = AdvProgMember('X', 'Y')
advprog1.full_name = 'Ada Lovelace'
```

---

# Defining decorators

This decorator returns a wrapper that prints before and after the original call.
`__name__` holds the function name as a string.

```python
def my_decorator(original_func):
    def wrapper():
        print(f"A decoration before {original_func.__name__}.")
        result = original_func()
        print(f"A decoration after {original_func.__name__}.")
        return result

    return wrapper

def original_func():
    print("I'm the original function!")

my_decorator(original_func)()

# Or, re-assigning the original symbol:
original_func = my_decorator(original_func)
original_func()
```

---

# Improved syntax using `@`

The `@` syntax applies the same decorator when the function is defined:

```python
@my_decorator
def original_func():
    print("I'm the original function!")

original_func()
```
> A decoration before original_func.
> I'm the original function!
> A decoration after original_func.

---

# Practical example: timer decorator (1/2)

Use `time.perf_counter()` to measure elapsed time and `functools.wraps` to preserve the original name and docstring:

```python
import functools
import time

def timer(my_function):
    @functools.wraps(my_function)
    def wrapper(*args, **kwargs):
        t1 = time.perf_counter()
        result = my_function(*args, **kwargs)
        t2 = time.perf_counter()

        print(f"{my_function.__name__} ran in {t2 - t1:.3f} sec")
        return result

    return wrapper
```

(More details about `import` will follow).

---

# Practical example: timer decorator (2/2)

Applying this decorator to a function allows us to measure its execution time:

```python
@timer
def silly_function(n):
    for i in range(n):
        if i % 1_000_000 == 0:  # Underscores separate digits.
            print(i)

silly_function(10_000_000)
```
```text
0
1000000
...
9000000
silly_function ran in 0.601 sec
```

The elapsed time varies. `range` needs integers: use `10_000_000`, not the float `1e7`.

---

# Live demo 3: properties and decorators

```bash
python3 04_properties.py
python3 05_decorators.py
```

**Predict before running:**
1. After `m.first = "Grace"`, what is `m.email`?
2. What happens on `m.email = "x@y.z"`?
3. What do `slow_sum.__name__` and `slow_sum.__doc__` print, with and without `@functools.wraps`?
4. `@functools.cache` on a recursive `fib`: how long does `fib(100)` take?

---

# A class decorator you will use: `@dataclass`

```python
from dataclasses import dataclass, field

@dataclass
class Particle:
    x: float
    y: float
    mass: float = 1.0                            # Default value.
    history: list = field(default_factory=list)  # Safe mutable default.

    def kinetic_energy(self, vx, vy):
        return 0.5 * self.mass * (vx**2 + vy**2)

p = Particle(1.0, 2.0)
print(p)
# Particle(x=1.0, y=2.0, mass=1.0, history=[])
print(p == Particle(1.0, 2.0))  # True
```

Generated: `__init__`, `__repr__`, `__eq__`. Options: `frozen=True` prevents field assignment; `order=True` adds comparisons. Field annotations are not checked at runtime.

---

# Built-in decorators

| Where            | Decorators                                                                                                      |
| ---------------- | --------------------------------------------------------------------------------------------------------------- |
| Built-in         | `@classmethod`, `@staticmethod`, `@property`                                                                    |
| Standard library | `@functools.cache`, `@functools.lru_cache`, `@functools.wraps`, `@dataclasses.dataclass`, `@abc.abstractmethod` |
| Third-party      | e.g. `@numba.jit` (compile to machine code), `@pytest.fixture` (testing)                                        |

**Typical uses:** logging, timing/profiling, input validation, output cleanup, caching (store results for inputs already seen).

You will *use* decorators far more often than you *write* them, but knowing that `@d` means `f = d(f)` lets you read all of them.

---

<!--
_class: titlepage
-->

# Modules and packages

---

# Modules: reusable code in Python

- **A module is a file:** `mymodule.py` holds functions, classes and variables. (Compiled C/C++ modules exist too: end of this lecture.)
- **Importing runs it:** top to bottom; its names become attributes, e.g. `mymodule.say_hi`.
- **Only once:** later imports reuse the module object cached in `sys.modules`.
- **Bytecode cache:** Python stores compiled bytecode in `__pycache__/mymodule.cpython-312.pyc` to skip recompiling next time. Safe to delete; keep it out of git.

| C++                                              | Python                                          |
| ------------------------------------------------ | ----------------------------------------------- |
| `#include` header + link a library at build time | `import` at **runtime**, no separate build step |

---

# Using Standard Library modules

The [standard library](https://docs.python.org/3.14/library/index.html) provides modules such as `sys`:

```python
# Example: module_using_sys.py
import sys

print("Command line arguments:", sys.argv)
```

When executed, this program prints the command line arguments provided to it. The `sys.argv` variable holds these arguments as a list.
For instance, running `python3 module_using_sys.py we are arguments` results in:
- `sys.argv[0]`: `'module_using_sys.py'`
- `sys.argv[1]`: `'we'`
- `sys.argv[2]`: `'are'`
- `sys.argv[3]`: `'arguments'`

---

# The `from ... import ...` statement

Use `from ... import ...` to import selected names, or an alias to keep a module name short:

```python
from math import sqrt
import numpy as np  # Import with an alias.

print("Square root of 16 is", sqrt(16))
```

A special case is `from math import *`, where all public symbols exported by the `math` module are imported. **Avoid it**: you can no longer tell where a name comes from, and it may silently overwrite your own names.

---

# A module's `__name__`

Every module has a `__name__` attribute that indicates whether the module is being run standalone or imported. If `__name__` is `'__main__'`, the module is being run independently.

```python
# mymodule.py
def helper_function():
    return "I'm a helper"

def main():
    print("Running as main program")
    print(helper_function())

if __name__ == '__main__':
    # This runs only when executed directly, not when imported.
    main()
```

---

# Creating your own modules

Save reusable definitions in a `.py` file:

```python
# Example: mymodule.py
def say_hi():
    print("Hello, this is mymodule speaking.")

__version__ = '1.0'
```

Now, you can use this module in another program:

```python
# Example: mymodule_demo.py
import mymodule

mymodule.say_hi()
print("Version:", mymodule.__version__)
```

---

# A good module structure

```python
"""Module docstring: describe the purpose of mymodule.py."""

import sys

DEFAULT_VALUE = 42

def _internal_helper():
    """Private helper: leading underscore by convention."""
    pass

def public_function(values: list[float]) -> float:
    """Describe the public operation."""
    pass

if __name__ == '__main__':
    print(sys.argv)
```

Order: docstring, imports, constants, helpers, public interface, script entry point.

---

<!--
_class: titlepage
-->

# Packages

---

# Packages: organizing modules hierarchically

A **package** is a folder of modules with an `__init__.py`; its top folder must be on `sys.path`.

![w:1180 Package folders and the matching import statements](images/package-imports.svg)

---

# The `__init__.py` files (1/2)

The `__init__.py` file is executed when the package is first imported. It can contain initialization code, set package-level variables, or define what should be accessible when the package is imported using `from package import *`.

## 1. Initialization code

```python
# __init__.py in a package.

# Initialization code to be executed when the package is imported.
print("Initializing my_package...")

# Define package-level variables and configurations.
package_variable = 42

# Import specific modules when the package is imported.
from . import module1  # '.' means from the same folder as __init__.py.
from . import module2
```

---

# The `__init__.py` files (2/2)

## 2. Controlling `from package import *`

```python
# __init__.py in a package.

# Define what should be accessible when a user writes 'from package import *'.
__all__ = ['module1']

# Import modules within the package.
from . import module1
from . import module2
```

By specifying `__all__`, you explicitly control what is imported when using `from package import *`. It's considered good practice to avoid using `*` imports, but if you need to, this can help manage what gets imported.

---

# Live demo 4: a small package

```text
06_package/
├── main.py
└── geometry/
    ├── __init__.py   # Initialization and public interface.
    ├── vectors.py    # norm(), _helper(), script entry point.
    └── shapes/
        ├── __init__.py
        └── circle.py  # from ..vectors import norm
```

```bash
cd 06_package
python3 main.py
python3 geometry/vectors.py
```

**Predict:** how many times is `Initializing package geometry` printed? What is `Circle.__module__`?

---

# How Python finds modules

For a normal import, Python checks cached modules (`sys.modules`) and built-in modules, then searches `sys.path` in order:

1. The script directory, or the current directory in an interactive session.
2. Directories supplied through `PYTHONPATH`.
3. Standard library directories.
4. Installed packages in `site-packages`.

```python
import sys
print(sys.path)
```

The first match wins: a local `random.py` hides the standard `random` module!

---

# Installing and managing packages with pip

`pip` is Python's package installer, used to download and manage packages from the [Python Package Index (PyPI)](https://pypi.org/).

**Basic commands:**

```bash
python3 -m pip install numpy                # Install a package.
python3 -m pip install pandas==2.1.0        # Select a version.
python3 -m pip install "matplotlib>=3.7.0"  # Set a minimum version.

python3 -m pip install --upgrade scipy  # Upgrade.
python3 -m pip uninstall requests       # Uninstall.
python3 -m pip show numpy               # Package information.
python3 -m pip list                     # Installed packages.
```

`python3 -m pip` uses the selected Python interpreter. Quote version constraints: the shell treats an unquoted `>` as redirection.

---

# Virtual environments

```bash
python3 -m venv myenv      # Create an environment.
source myenv/bin/activate  # Activate it.
python3 -m pip install numpy

python3 -m pip freeze > requirements.txt  # Record installed versions.
deactivate                                # Leave the environment.
```

A requirements file can also contain version constraints:

```text
numpy==1.24.3
pandas>=2.0.0,<3.0.0
scikit-learn~=1.3.0  # >= 1.3.0, < 1.4.0.
```

Install it with `python3 -m pip install -r requirements.txt`.

Use a separate environment for each project to isolate dependencies.

---

# Modules as scripts vs. compiled extensions

| Type          | Extension      | What                           | Use                     |
| ------------- | -------------- | ------------------------------ | ----------------------- |
| **Script**    | `.py`          | readable source                | development, teaching   |
| **Bytecode**  | `.pyc`         | cached in `__pycache__/`       | faster *loading* only   |
| **Extension** | `.so` / `.pyd` | machine code from C/C++/Cython | speed; hides the source |
| **Wheel**     | `.whl`         | zip archive for distribution   | `pip install` from PyPI |

- `.py` and `.so` modules are imported with the **same** `import` statement.
- Build extensions with `Cython` or `pybind11` (Lecture 11); `PyInstaller` / `cx_Freeze` bundle standalone executables.

---

# Example: NumPy's hybrid structure

```text
numpy/           # Simplified layout for NumPy >= 2.0.
├── __init__.py  # Python code.
├── _core/
│   ├── _multiarray_umath.<abi>.so  # Compiled extension.
│   └── multiarray.py               # Python wrapper.
└── linalg/
    ├── __init__.py
    ├── _linalg.py              # Python interface.
    └── _umath_linalg.<abi>.so  # Compiled extension.
```

`<abi>` stands for the Python/platform suffix in the compiled filename.

Most scientific Python packages (NumPy, SciPy, pandas) combine Python scripts for **ease** of use with C extensions for **performance**. The `.so`/`.pyd` files contain optimized C/C++ code that Python can call directly.

---

# Summary

- Classes bundle data and behavior: `__init__` initializes, `self` is the instance.
- Inherit for *is-a*, compose for *has-a*; `@dataclass` writes the boilerplate for data classes.
- **Magic methods** (`__add__`, `__str__`, `__eq__`) enable operator overloading.
- `@classmethod`: alternative constructors; `@staticmethod`: utilities; `@property`: computed attributes.
- **Inheritance**: call `super().__init__()`; all methods are "virtual"; MRO resolves lookups.
- **Polymorphism**: overriding, duck typing, ABCs, and `except Base` catching subclasses.
- Decorators: `@d` means `f = d(f)`.
- Modules (`.py` files) and packages (folders with `__init__.py`) organize code.
- Virtual environments + `requirements.txt` make dependencies **reproducible**.
- **Fast libraries** combine Python interfaces with compiled extensions.

---

# Further references

#### Reading

- [The Python Tutorial](https://docs.python.org/3/tutorial/), ch. 6 [Modules](https://docs.python.org/3/tutorial/modules.html) and ch. 9 [Classes](https://docs.python.org/3/tutorial/classes.html).
- Real Python: [OOP in Python](https://realpython.com/python3-object-oriented-programming/), [Modules and Packages](https://realpython.com/python-modules-packages/), [learning path](https://realpython.com/learning-paths/modules-and-packages/).

#### Practice

- [Exercism, Python track](https://exercism.org/tracks/python): exercises checked by unit tests.
- [LearnPython.org](https://www.learnpython.org/): in-browser lessons, e.g. [Classes and Objects](https://www.learnpython.org/en/Classes_and_Objects), [Modules and Packages](https://www.learnpython.org/en/Modules_and_Packages).

#### Video

- [Corey Schafer](https://www.youtube.com/@coreyms): *Python OOP Tutorials* playlist on YouTube.

---

<!--
_class: titlepage
-->

# Integrating C++ and Python codes.

---

<!--
_class: titlepage
-->

# Appendix: reference slides

---

# Summary of common magic methods (1/2)

| Purpose              | Methods                                                                | Triggered by                                        |
| -------------------- | ---------------------------------------------------------------------- | --------------------------------------------------- |
| **Lifecycle**        | `__init__`, `__del__`                                                  | `Cls(...)`, garbage collection                      |
| **Representation**   | `__str__`, `__repr__`, `__format__`                                    | `str()`/`print()`, `repr()`, `format()`/f-strings   |
| **Attribute access** | `__getattr__`, `__setattr__`, `__delattr__`                            | failed lookup, `obj.x = v`, `del obj.x`             |
| **Containers**       | `__len__`, `__getitem__`, `__setitem__`, `__delitem__`, `__contains__` | `len()`, `obj[k]`, `obj[k] = v`, `del obj[k]`, `in` |
| **Iteration**        | `__iter__`, `__next__`                                                 | `for`, `iter()`, `next()`                           |

---

# Summary of common magic methods (2/2)

| Purpose        | Methods                                                                              | Triggered by                        |
| -------------- | ------------------------------------------------------------------------------------ | ----------------------------------- |
| **Comparison** | `__eq__`, `__ne__`, `__lt__`, `__le__`, `__gt__`, `__ge__`                           | `==`, `!=`, `<`, `<=`, `>`, `>=`    |
| **Truthiness** | `__bool__`                                                                           | `bool()`, `if obj:`                 |
| **Arithmetic** | `__add__`, `__sub__`, `__mul__`, `__truediv__`, `__floordiv__`, `__mod__`, `__pow__` | `+`, `-`, `*`, `/`, `//`, `%`, `**` |
| **Callable**   | `__call__`                                                                           | `obj(...)`                          |
| **Context**    | `__enter__`, `__exit__`                                                              | `with` statement                    |

```python
with open("example.txt", "r") as file:  # file.__enter__()
    content = file.read()
# file.__exit__(...) closes the file, even if an exception was raised.
```

---

# Deleters

Use `@<attribute>.deleter` to define what happens when an attribute is deleted.

```python
class AdvProgMember:
    # ...

    @full_name.deleter
    def full_name(self):
        print('Name deleted!')
        self.first = None
        self.last = None
```

Deleting the `full_name` attribute results in a cleanup:

```python
advprog1 = AdvProgMember('Ada', 'Lovelace')
del advprog1.full_name  # Equivalent to: delattr(advprog1, "full_name")
```

---

# Decorators and classes (1/2)

A decorator can be applied to classes as well:

```python
def add_method(cls):
    def new_method(self):
        return f"Hello from the new method of {cls.__name__}!"

    cls.new_method = new_method

    return cls

@add_method
class MyClass:
    def existing_method(self):
        return "Hello from the existing method!"

obj = MyClass()
obj.existing_method()  # Output: 'Hello from the existing method!'
obj.new_method()       # Output: 'Hello from the new method of MyClass!'
```

---

# Decorators and classes (2/2)

... or be a class itself:

```python
class CustomDecorator:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print(f"Decorating function {self.func.__name__}")
        result = self.func(*args, **kwargs)
        print(f"Function {self.func.__name__} finished execution")
        return result

@CustomDecorator
def my_function():
    print("Executing my_function")

my_function()
```

---

# The `dir` function

The built-in `dir()` function lists all symbols defined in an object. For a module, it includes functions, classes, and variables. It can also be used without arguments to list all names in the current module.

For instance:

```python
import sys

# Names in sys module.
print("Attributes in sys module:", dir(sys))

# Names in the current module.
print("Attributes in current module:", dir())
```

---

# The `__init__.py` files: lazy loading

## Lazy loading

```python
# __init__.py in a package.

# Initialization code.
print("Initializing my_lazy_package...")

# Import modules only when they are explicitly used.
def lazy_function():
    from . import lazy_module
    lazy_module.do_something()
```

In this example, the module is imported only when `lazy_function` is called. This can be useful for performance optimization, especially if some modules are rarely used or slow to import.
