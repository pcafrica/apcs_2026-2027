<!--
title: Lecture 04
paginate: true

_class: titlepage
-->

# Lecture 04
<br>

## Inheritance and polymorphism in C++.
<br>

#### Advanced Programming for Computational Science<br>SISSA, UniTS, 2026-2027

###### Valentin Nkana Ngan

###### 20 Oct 2026

###### Reference: *Sams Teach Yourself C++ in One Hour a Day*, lessons 11–12.

---

# Outline

1. **Inheritance**
   - Class relationships, aggregation and composition.
   - Access control, constructors and object lifetime.
   - Multiple inheritance and the diamond.
2. **Polymorphism**
   - Base pointers/references, virtual functions and slicing.
   - Abstract classes, virtual destructors and factories.
   - Checked downcasts with `dynamic_cast`.

**Design rule:** a Department **has a** Professor; public inheritance expresses **is-a**.

---

<!--
_class: titlepage
-->

# Inheritance

---

# Relationships between classes

![w:1050 Association, aggregation, composition and inheritance](images/relationships.svg)

**Association** is the general relationship; **aggregation** is a non-owning whole–part association. **Composition** gives the whole ownership of its parts.

---

# Aggregation: `Department` and `Professor`

```cpp
class Department {
public:
    Department(Professor& p) : professor(&p) {}
    void hold_class() const { professor->teach(); }

private:
    Professor* professor;  // Borrowed; not deleted by Department.
};

Professor alice{"Alice"};
{ Department compSci{alice}; compSci.hold_class(); }
std::cout << alice.get_name()
          << " is still alive after the department closed.\n";
```

The professor exists independently and must outlive the department's use.
Complete example: [examples/01_aggregation.cpp](examples/01_aggregation.cpp).

---

# Composition: an apartment owns its rooms

```cpp
class Room {
public:
    void clean() { /* ... */ }
};

class Apartment {
public:
    void clean() { living.clean(); kitchen.clean(); }

private:
    Room living;
    Room kitchen;
};
```

These particular rooms share the apartment's lifetime.
Other `Room` objects can still exist independently.

---

# Public inheritance: a `Dog` is an `Animal`

```cpp
class Animal {
public:
    Animal(int initial_age) : age(initial_age) {}
    int get_age() const { return age; }

private:
    int age;
};

class Dog : public Animal {
public:
    Dog(int age) : Animal(age) {}
};
```

A `Dog` includes an `Animal` base subobject and can use its public interface.

---

# Access control: what is accessible?

| Inheritance | Base public members become | Base protected members become |
|-------------|----------------------------|-------------------------------|
| `public`    | public                     | protected                     |
| `protected` | protected                  | protected                     |
| `private`   | private                    | private                       |

- Base **private** members exist but are not directly accessible to derived code.
- Public inheritance allows a `Dog*` to be used as an `Animal*`, and a `Dog&` as an `Animal&`.
- Omitted inheritance access: private for `class`, public for `struct`.

These conversions give access to the base interface of the same object.

---

# Constructors: initialize the base first

```cpp
class Dog : public Animal {
public:
    Dog(int age) : Animal(age) {
        // Animal has already been constructed here.
    }
};

Dog dog{4};
```

`Animal(age)` initializes the base subobject; it is not an ordinary call in the body.
If it is omitted, `Animal` must have an accessible default constructor.
Here `Animal` has no default constructor, so omitting it is an error.

---

# Derived constructors: choose how to initialize

```cpp
class Dog : public Animal {
public:
    Dog(int age) : Animal(age) {}
    Dog() : Dog(1) {}  // Delegate to another Dog constructor.
};

class Cat : public Animal {
public:
    using Animal::Animal;  // Inherit eligible base constructors.
};

Dog puppy;   // Dog() delegates to Dog(1), then initializes Animal.
Cat cat{2};  // Uses the inherited constructor.
```

**Base initialization**, **delegation**, and **inheriting constructors** are different mechanisms.

---

# Construction and destruction: example

```cpp
class Tag {
public:
    Tag()  { std::cout << "Tag constructed\n"; }
    ~Tag() { std::cout << "Tag destroyed\n"; }
};

class Dog : public Animal {
public:
    Dog(int age) : Animal(age), tag() { /* print Dog body */ }
    ~Dog() { /* print Dog destructor body */ }

private:
    Tag tag;  // This dog's identification tag: a member object.
};
```

Complete tracing program: [examples/02_lifetime.cpp](examples/02_lifetime.cpp).

---

# How a derived object comes to life

![w:1050 Base, member and derived-body construction; reverse destruction](images/lifetime.svg)

Write the initializer list **in the same order as initialization**: base first, then members in declaration order. A mismatch is bad practice; enable `-Wreorder`.

---

# Live demo 1: compile, predict, run

From `lectures/04/examples`:

```bash
c++ -std=c++17 -Wall -Wextra 02_lifetime.cpp -o /tmp/lifetime
/tmp/lifetime
```

- Predict the first three construction messages.
- Predict whether `~Dog` runs before or after `~Tag`.
- Explain why the derived constructor body runs last.

`-std=c++17` selects the language version; `-Wall -Wextra` enable warnings; `-o` names the output file.

---

# Multiple inheritance: two base classes

```cpp
class Copier : public Printer, public Scanner {
public:
    void copy() const {
        Printer::start();
        Scanner::start();
    }
};
```

A `Copier` contains a base subobject of each type.
If both bases define `start()`, `copier.start()` is ambiguous.
Qualification selects the intended base implementation.

Runnable source: [examples/03_multiple.cpp](examples/03_multiple.cpp).

---

# The diamond: a shared ancestor

![w:1000 Multiple paths to Animal through Horse and Bird](images/diamond.svg)

`class Horse : virtual public Animal` and `class Bird : virtual public Animal`
share one `Animal` base in `Pegasus`. **Pegasus initializes that shared base.**

---

<!--
_class: titlepage
-->

# Polymorphism

---

# What is runtime polymorphism?

**Runtime polymorphism:** one base interface can select different implementations for different object types.

```cpp
void make_speak(const Animal& animal) {
    animal.speak();
}

void compare_sounds() {
    Animal animal;
    Dog dog;

    make_speak(animal);  // Animal sound.
    make_speak(dog);     // Woof: speak is virtual.
}
```

Public inheritance permits the reference binding; virtual dispatch selects the behavior.
Complete example: [examples/04_polymorphic_function.cpp](examples/04_polymorphic_function.cpp).

---

# Pointer or reference: which should I use?

```cpp
Dog dog;
const Animal& reference = dog;
const Animal* pointer = &dog;
reference.speak();
if (pointer != nullptr) pointer->speak();
```

- **Reference:** an existing object is required; cannot be reseated.
- **Pointer:** may be null and can be reassigned to another object.
- `const` prevents modification through that handle; it does not freeze the object globally.
- Both examples **borrow** the dog; neither should delete it.

---

# Non-virtual and virtual calls

```cpp
class Animal {
public:
    virtual ~Animal() = default;  // Explained before factory ownership.
    void label() const { std::cout << "Animal label\n"; }
    virtual void speak() const { std::cout << "Animal sound\n"; }
};

class Dog : public Animal {
public:
    void label() const { std::cout << "Dog label\n"; }
    void speak() const override { std::cout << "Woof\n"; }
};
```

`label()` is selected using the expression's declared type.
Virtual `speak()` can select the derived object's implementation.

---

# See which implementation is selected

![w:1050 Base reference, non-virtual selection and virtual dispatch](images/dispatch.svg)

---

# Live demo 2: predict four calls

```cpp
Dog dog;
const Animal& animal = dog;

dog.label();          // Dog label
animal.label();       // Animal label: non-virtual
animal.speak();       // Woof: virtual
dog.Animal::speak();  // Animal sound: qualified call
```

```bash
c++ -std=c++17 -Wall -Wextra 05_dispatch.cpp -o /tmp/dispatch
/tmp/dispatch
```

Then remove `const` from **Dog::speak only**, keep `override`, and compile again.

---

# Hiding is not virtual dispatch

- `dog.label()` finds `Dog::label`.
- `animal.label()` through `Animal&` uses `Animal::label` because it is **not virtual**.
- Separately, a derived declaration can hide base names during lookup:

```cpp
struct Base { void f(int) {} };

struct Derived : Base {
    void f() {}  // Hides Base::f during lookup in Derived.
};
// Derived d; d.f(1); // Error: Base::f is hidden in this scope.
// d.Base::f(1);      // OK; or add using Base::f inside Derived.
```

**Overloading:** different parameter lists. **Overriding:** replace virtual behavior.

---

# Passing by value copies only the base part

![w:1050 A base reference preserves the original object; a base value copies its base part](images/slicing.svg)

Here `Animal` has a normal `speak()` implementation and can be instantiated.
The original Dog is unchanged. The new Animal copy has Animal behavior.

---

# Live demo 3: reference versus value

```cpp
void by_reference(const Animal& animal) { animal.speak(); }
void by_value(Animal animal) { animal.speak(); }
```

```bash
c++ -std=c++17 -Wall -Wextra 06_slicing.cpp -o /tmp/slicing
/tmp/slicing
```

**Predict:** `reference:`, `value:`, `original:`.
Which function creates a new object?

---

# Keep the objects: store pointers in an array

```cpp
Animal animal;
Dog dog;
Animal* animals[2] = {&animal, &dog};
for (int i = 0; i < 2; ++i)
    animals[i]->speak();  // Animal sound, then Woof.
```

A regular array of pointers preserves the existing objects.
An array of `Animal` **values** would copy only base objects.

For runtime behavior through the base interface, use pointers/references.
In any program, restricting base copying can also prevent accidental slicing.

---

# Abstract and concrete classes: definitions

```cpp
class Shape {
public:
    virtual ~Shape() = default;
    virtual double area() const = 0;
    virtual void draw() const = 0;
};
```

- A **pure virtual** function is declared with `= 0`.
- An **abstract** class still has a pure virtual operation: no objects of that class can be created.
- A **concrete** class provides/inherits implementations for all such operations and can be instantiated.

`Shape shape;` is an error; `Shape* pointer = nullptr;` is legal.

---

# A derived class can remain abstract

```cpp
class Polygon : public Shape {
public:
    void draw() const override {
        std::cout << "Drawing a polygon\n";
    }
};
```

`Polygon` implements `draw()` but leaves `area()` pure: it is **still abstract**.
`Polygon polygon;` is therefore illegal.

A further-derived class can implement `area()` and become concrete.
A subclass may implement only part of the interface and remain abstract.

---

# Partial implementation: one hierarchy

![w:1000 Shape and Polygon are abstract; Square and Triangle implement the remaining operation](images/shape-interface.svg)

---

# A concrete shape: constructor and override

```cpp
class Square : public Polygon {
public:
    Square(double s) : side(s) {}
    double area() const override { return side * side; }
    double get_side() const { return side; }

private:
    double side;
};
```

`Square` inherits `draw()` and supplies `area()`: it can be instantiated.
`Triangle(base, height)` similarly implements its own area formula.
The factory demo supplies fixed positive dimensions.

---

# Virtual destructors: safe deletion is essential

```cpp
Shape* shape = new Square{3.0};
// Use shape through the base interface.
delete shape;
```

For this deletion to be valid, `Shape` must have a **virtual destructor**.
Then destruction runs `~Square`, `~Polygon`, and `~Shape`.

Without a virtual base destructor, deletion has **undefined behavior**, even if the derived class adds no fields.

Once a base destructor is virtual, derived destructors are virtual automatically.

---

# Build a polymorphic factory

```cpp
Shape* make_shape(int choice) {
    if (choice == 1) return new Square{3.0};
    if (choice == 2) return new Triangle{4.0, 2.0};
    return nullptr;
}
```

```cpp
Shape* shape = make_shape(choice);
if (shape != nullptr) {
    std::cout << shape->area() << '\n';
    delete shape;
}
```

The factory selects and constructs a type; the client uses `Shape`.
**Ownership contract:** the caller deletes the returned object exactly once.
`nullptr` means the choice was unsupported.

---

# `dynamic_cast`: a checked downcast

```cpp
Square* square = dynamic_cast<Square*>(shape);
if (square != nullptr)
    std::cout << square->get_side() << '\n';
```

- `shape` is a `Shape*`; is its object actually a `Square`?
- A failed **pointer** downcast returns `nullptr`.
- Runtime-checked downcasts require a polymorphic base (a virtual function).
- A failed **reference** downcast throws `std::bad_cast`.

Use this for operations specific to a derived type. For shared behavior, prefer the virtual interface. `square` is only an alias: do not delete it separately.

---

# Live demo 4: choose, call, inspect, delete

```bash
c++ -std=c++17 -Wall -Wextra 07_shapes.cpp -o /tmp/shapes
/tmp/shapes
```

Run with input **1**, then **2**, then **9**, then non-numeric input.

1. Which object does the factory create?
2. Which `area()` runs through the `Shape*`?
3. Does the cast succeed? Who owns the returned alias?
4. Which destructors print after `delete shape`?

Open `07_shapes.cpp`: trace the single owning pointer from factory to deletion.

---

# Setters, invariants and substitutability

A setter can validate input and reject changes that break an invariant.
For a square, rejecting unequal width and height can protect equal sides.

But consider a base `Rectangle` contract that promises **independent** valid updates:

```cpp
r.set_width(4);
r.set_height(3);  // Contract: both calls succeed, width=4 and height=3.
```

A Square cannot keep equal sides and satisfy that particular contract.
Validation is useful; public inheritance must also preserve the base promises.
Our shapes share a smaller contract: `area()` and `draw()`.

---

# Review questions

**Inheritance**
1. How does aggregation differ from composition?
2. What runs before the derived constructor body?
3. Why can two base classes make a name ambiguous?

**Polymorphism**
4. Why does a copied Animal fail to preserve Dog behavior?
5. Why does a polymorphic owning base need a virtual destructor?
6. What happens when a pointer `dynamic_cast` fails?

**Key points:** model relationships, preserve objects through pointers/references,
and make ownership and destruction explicit.
