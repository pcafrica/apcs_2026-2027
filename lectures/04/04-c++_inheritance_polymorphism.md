<!--
title: Lecture 04
paginate: true

_class: titlepage
-->

# Lecture 04
<br>

## Inheritance and polymorphism in C++.
<br>

#### Advanced Programming for Computational Science - SISSA, UniTS, 2026-2027

###### Valentin Nkana Ngan

###### 20 Oct 2026

###### Reference: *Sams Teach Yourself C++ in One Hour a Day*, lessons 11–12.

<!--
Timing: 00–02.
Prerequisites: classes, constructors, const methods, references, pointers, arrays, new/delete. No templates, STL containers, smart pointers, or explicit constructor keyword are required. Reading: attached oop.pdf, lessons 11–12.

Suggested speech:
Good morning. Today we will study inheritance and polymorphism in C++. In the previous lecture, we used classes to group data and operations. Now we will connect classes and decide which operations should vary between different kinds of objects.

The lecture has two parts. First, we will see how a derived object is built: what belongs to its base class, how constructors initialize the parts, and how destruction takes them apart. Then we will use the same object through a base pointer or reference and ask which function actually runs. We will finish by creating different shapes through one interface and deleting them safely.

I will regularly ask you to predict the output before we run a program. A wrong prediction is useful: it tells us exactly which rule needs another look.

Delivery cues:
Welcome students and identify the prerequisites: classes, constructors, references and basic pointers. Keep the source editor and a terminal ready, but leave the slides visible for the opening. The academic year is 2026–2027; the lecture date remains 20 October 2026.
-->

---

# Outline

1. **Part I: Inheritance (00–40)**
   - Class relationships, aggregation and composition.
   - Access control, constructors and object lifetime.
   - Multiple inheritance and the diamond.
2. **Part II: Polymorphism (40–90)**
   - Base pointers/references, virtual functions and slicing.
   - Abstract classes, virtual destructors and factories.
   - Checked downcasts with `dynamic_cast`.

**Design rule:** a Department **has a** Professor; public inheritance expresses **is-a**.

<!--
Timing: 02–04.
State the design rule: a Department has a Professor; it is not a Professor. The whole lecture, including multiple inheritance, factories and dynamic_cast, fits in the stated 90 minutes.

Suggested speech:
Here is our route. The first forty minutes concern inheritance: relationships between objects, access to members, initialization, and multiple bases. The remaining fifty minutes concern polymorphism: common interfaces, virtual functions, slicing, abstract classes, destruction, and checked casts.

The design rule is straightforward: a department has a professor; it is not a professor. Public inheritance expresses an is-a relationship. We will therefore model Department and Professor using aggregation, not inheritance.

That distinction is our starting point. Reusing another class does not automatically mean inheriting from it. We need to choose the relationship that describes both behavior and ownership.

Delivery cues:
State the has-a versus is-a distinction directly. Point to the aggregation example as the appropriate model for the independently managed professor. Then identify the four demos on the route without explaining their outcomes yet.
-->

---

<!--
_class: titlepage
-->

# Part I<br>Inheritance

<!--
Timing: 04–05.
Introduce the first part: relationships, class structure, construction and lifetime. Section divider follows the existing course titlepage convention.

Suggested speech:
We begin with inheritance, but first we need to separate it from the other ways classes can collaborate. During this part, keep two questions in mind: what relationship are we expressing, and who is responsible for the lifetime of each object?

Once those questions are clear, constructor order and access control become much easier to understand.

Delivery cues:
Use this as a short transition, not a new explanation of polymorphism. At this point, students only need the idea that a derived class includes a base-class part.
-->

---

# Relationships between classes

![w:1050 Association, aggregation, composition and inheritance](images/relationships.svg)

**Association** is the general relationship; **aggregation** is a non-owning whole–part association. **Composition** gives the whole ownership of its parts.

<!--
Timing: 05–07.
Explain arrows as relationship labels, not a formal UML notation. Public inheritance promises substitutability. Aggregation and composition express different ownership contracts. A department can refer to professors whose lifetimes are managed independently.

Suggested speech:
Look at the four pairs in this picture. Student and Course are associated: they are related in the model. Aggregation is a more specific association. A whole refers to a part, but that part is managed independently. In our example, the department refers to an existing professor without owning that person’s lifetime.

Composition means the whole owns its parts. These particular Room objects are members of the Apartment, and their lifetime follows the apartment. Inheritance expresses something different: a Dog is an Animal and includes an Animal base subobject.

The arrows describe relationships, not actions to perform in memory. The important questions are whether one object can substitute for another and whether one object owns the other.

Delivery cues:
Trace the four columns from left to right. Read the composition arrow upward: a Room is Part-of an Apartment; the Apartment owns its rooms. Ask: “After the department is destroyed, can the professor still exist?” Expected: yes in this aggregation design. Ask the same about the apartment’s member rooms: those particular member objects are destroyed with the apartment. Keep the distinction between referring to a professor and controlling that professor’s lifetime clear.
-->

---

# Aggregation · Department and Professor

```cpp
class Department {
public:
    Department(Professor& p) : professor(&p) {}
    void hold_class() const { professor->teach(); }
private:
    Professor* professor; // Borrowed; not deleted by Department.
};
Professor alice{"Alice"};
{ Department compSci{alice}; compSci.hold_class(); }
std::cout << alice.get_name()
          << " is still alive after the department closed.\n";
```

The professor exists independently and must outlive the department's use.
Complete example: `examples/01_aggregation.cpp`.

<!--
Timing: 07–10.
Professor is defined in the complete source, with a name and teach() operation. Department receives an existing professor by reference and borrows its address. This is a special whole–part association without ownership transfer.

Suggested speech:
Professor Alice exists before the department is created. We pass her by reference to the Department constructor, which stores her address. The department uses that pointer to call teach on the same Professor object. It does not create or own another professor.

When the inner scope ends, compSci is destroyed. Alice is still alive because she belongs to the surrounding scope, not to the department. The next output statement reads her name and confirms that she remains available after the department has closed.

This is aggregation: the department has a professor, but the professor has an independent lifetime. We keep one borrowed pointer to make the ownership rule visible. A collection of staff is unnecessary for demonstrating that rule.

Delivery cues:
Point at `professor(&p)` and connect `&p` to the independently declared Alice. Explain that `hold_class()` calls `teach()` through a pointer. Open `01_aggregation.cpp` to show Professor's name and teach method. Ask who destroys Alice: the surrounding scope, after main returns. Department must not delete the borrowed pointer. No vector, templates, heap allocation or manual delete are needed.
-->

---

# Composition · an apartment owns its rooms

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

<!--
Timing: 10–12.
The public clean() fixes the original access error. Contrast a value member with the borrowed professor. The ownership relationship concerns these objects, not whether their class can be used elsewhere.

Suggested speech:
Composition makes the lifetime relationship visible directly in the class definition. The apartment contains two Room objects as members. Creating an apartment creates those member objects; destroying it destroys them automatically.

The clean operation delegates work to the two rooms. Room::clean must be public for Apartment to call it. Being a member object does not give Apartment special access to Room’s private members.

Also, composition does not mean the Room class cannot be used independently. We can create another Room elsewhere. It means that these two particular Room objects belong to this apartment and share its lifetime.

Delivery cues:
Contrast `Room living;` with the previous borrowed `Professor*`. Ask: “Does having a Room member bypass Room’s access control?” Expected: no. Keep attention on ownership rather than describing object memory layout.
-->

---

# Public inheritance · a Dog is an Animal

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

<!--
Timing: 12–15.
Explain the colon after class Dog as inheritance and the colon in Dog(int age) as the initializer list. No dynamic dispatch yet. Public inheritance represents the behavioral is-a promise.

Suggested speech:
Now we introduce public inheritance. Animal stores an age and exposes an operation to read it. Dog publicly derives from Animal. Every Dog object therefore includes an Animal base subobject.

The Dog constructor sends its age argument to the Animal constructor. Animal initializes its own private data. Dog does not directly write the private age member, but it can use get_age through the public interface.

Read public inheritance as a promise: code that works with the Animal interface should also work with a Dog. It is not just a shortcut for copying declarations. A derived class extends a type while keeping the base class’s public contract meaningful.

Delivery cues:
Point out the two different colons: `class Dog : public Animal` declares inheritance; `Dog(int age) : Animal(age)` is a constructor initializer list. Ask whether private age disappears from Dog: no, it exists inside the Animal subobject but is not directly accessible to Dog code.
-->

---

# Access control · what is accessible?

| Inheritance | Base public members become | Base protected members become |
|---|---|---|
| `public` | public | protected |
| `protected` | protected | protected |
| `private` | private | private |

- Base **private** members exist but are not directly accessible to derived code.
- Public inheritance allows a `Dog*` to be used as an `Animal*`, and a `Dog&` as an `Animal&`.
- Omitted inheritance access: private for `class`, public for `struct`.

These conversions give access to the base interface of the same object.

<!--
Timing: 15–18.
Differentiate access to members from access to the derived-to-base conversion. Protected/private inheritance restricts conversions in client code; virtual functions can still be overridden within the hierarchy. Use public inheritance for the remaining examples.

Suggested speech:
This table answers how inheritance access changes the visibility of inherited public and protected members. With public inheritance, public stays public and protected stays protected. Protected and private inheritance restrict what clients can access through the derived type.

Base private members are different. They remain part of the base subobject, but derived code cannot access them directly. Use the base’s operations when that access is needed.

There is a second access question: can client code use a derived pointer or reference as a base pointer or reference? Public inheritance permits these conversions when the base is unambiguous. They do not require virtual functions. Runtime polymorphism adds a separate rule for selecting virtual behavior, which we will study later. For now, we use public inheritance and keep the data private.

Delivery cues:
Read one row carefully rather than reciting all nine cells. Remind students that omitted inheritance access is private for class and public for struct. Do not equate “private data exists” with “private data can be directly named.”
-->

---

# Constructors · initialize the base first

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

<!--
Timing: 18–21.
Required material, not a reference topic. Link to the previously defined Animal(int). The Animal constructor initializes its own private age; Dog does not directly assign Animal::age.

Suggested speech:
A derived constructor does not begin by running its body. Before the body can start, the base subobject must already exist. Here, Animal(age) tells the compiler which Animal constructor to use.

If we omit that initializer, C++ tries to default-initialize the base. But this Animal only declares a constructor taking an integer; it has no default constructor. The program therefore fails to compile if the required initializer is omitted.

This is initialization, not an ordinary function call inside the body. We cannot wait until the Dog body begins and then decide to construct the Animal part. The base is already needed to make a valid Dog object.

Delivery cues:
Trace `Dog dog{4}` → Dog(int) → Animal(int) → Dog body. Ask what happens if Animal construction fails: the Dog body is never reached. Keep exception details brief unless students ask.
-->

---

# Derived constructors · choose how to initialize

```cpp
class Dog : public Animal {
public:
    Dog(int age) : Animal(age) {}
    Dog() : Dog(1) {} // Delegate to another Dog constructor.
};
class Cat : public Animal {
public:
    using Animal::Animal; // Inherit eligible base constructors.
};
Dog puppy;  // Dog() delegates to Dog(1), then initializes Animal.
Cat cat{2}; // Uses the inherited constructor.
```

**Base initialization**, **delegation**, and **inheriting constructors** are different mechanisms.

<!--
Timing: 21–24.
Derived constructors are taught in the core. using Animal::Animal does not mean that every kind of constructor is inherited unchanged. Inherited constructors still initialize derived members using their default member initialization/default initialization. Keep the example free of additional members here.

Suggested speech:
These examples show three related but different constructor mechanisms. Dog(int) initializes the Animal base. Dog() delegates to another constructor of the same class, Dog(int). Cat uses a using declaration to make eligible Animal constructors available as Cat constructors.

For puppy, we first select Dog(), which delegates to Dog(1). That constructor initializes Animal with age one. We do not construct two Dog objects. For cat, the inherited constructor accepts the integer and initializes its base.

If the derived class has additional members, those members still need appropriate initialization. Inheriting a constructor does not remove the derived class’s responsibilities. Choose the mechanism that makes those responsibilities clear.

Delivery cues:
Point to the class name after each initializer colon. Same class means delegation; a base-class name means base initialization. Ask “How many puppies are created?” Expected: one. Do not introduce the explicit keyword or discuss advanced inherited-constructor exceptions.
-->

---

# Lifetime example · code before the picture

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
    Tag tag; // This dog's identification tag: a member object.
};
```

Complete tracing program: `examples/02_lifetime.cpp`.

<!--
Timing: 24–27.
Introduce Tag and the member named tag before drawing them. This source uses ordinary member names, not the unexplained collar_ convention. Animal constructor/destructor also print in the complete demo.

Suggested speech:
Before drawing a lifetime diagram, let us identify every part in the program. Tag is a small class representing the dog’s identification tag. Its constructor and destructor print messages. The Dog class contains one member object named tag, whose type is Tag.

The Dog constructor first specifies Animal(age), then tag(). By the time its body prints a message, both the Animal base and the Tag member have been constructed. On destruction, the Dog destructor body prints while those parts still exist.

The print statements do not create the ordering rules. They simply let us observe the rules that C++ already applies. We will now predict the messages before compiling and running.

Delivery cues:
Open `02_lifetime.cpp` briefly so students see the complete Animal constructor/destructor and Dog bodies. Distinguish the type `Tag` from the member name `tag`. There is no unexplained collar member or naming suffix to interpret.
-->

---

# How a derived object comes to life

![w:1050 Base, member and derived-body construction; reverse destruction](images/lifetime.svg)

Write the initializer list **in the same order as initialization**: base first, then members in declaration order. A mismatch is bad practice; enable `-Wreorder`.

<!--
Timing: 27–29.
The picture identifies the Animal base, the Tag member and their construction/destruction order. Actual initialization order is fixed even if a list is written differently. With GCC -Wall includes -Wreorder; a mismatch warning can be shown with two member initializers if asked.

Suggested speech:
This picture summarizes the code we just read. On construction, Animal comes first, then the Tag member, then the Dog constructor body. On destruction, the Dog destructor body runs first, followed by the Tag destructor and finally the Animal destructor.

Write initializer lists in that same order. C++ determines the actual order from the base declarations and member declarations, not from a rearranged initializer list. Writing a different order is misleading and can produce a compiler warning. The correct response is to make the list match the actual order.

Read the picture as a sequence of events: construct the base and members before the derived body, then destroy in reverse order. Each label refers to the classes and member just introduced in the code.

Delivery cues:
Follow the construction column downward, then the destruction column downward. Mention `-Wreorder`; GCC’s `-Wall` includes it. Reinforce the previous lecture’s advice: do not treat a mismatched initializer list as an acceptable style choice.
-->

---

# Live demo 1 · compile, predict, run

From `lectures/04/examples`:

```bash
g++ -std=c++17 -Wall -Wextra 02_lifetime.cpp -o /tmp/lifetime
/tmp/lifetime
```

- Predict the first three construction messages.
- Predict whether `~Dog` runs before or after `~Tag`.
- Explain why the derived constructor body runs last.

`-std=c++17`: language version · `-Wall -Wextra`: warnings · `-o`: output file.

<!--
Timing: 29–33.
Expected: Animal constructed, age=4; Tag constructed; Dog constructor body; Dog age=4; Dog destructor body; Tag destroyed; Animal destroyed. Allocate 1 minute for command explanation, 1 for prediction/run and 2 for explanation. No run.sh, Python script or -D flag.

Suggested speech:
We will compile directly. g++ is the compiler driver. The standard option selects C++17, the warning options help us catch mistakes, and the output option names the executable. Then we run that executable from the terminal.

Before I run it, write down the first three messages. Is Dog constructed before its Animal base? Is the tag ready before the Dog body? Now predict destruction: does the tag disappear before the Dog destructor body or afterward?

Let us compare your answers with the trace. The useful lesson is the ordering, not the particular text. The same rules apply when constructors acquire resources and destructors release them.

Delivery cues:
Use the exact compile/run commands below. Spend about one minute explaining the command, one on prediction and execution, and two on the trace. Pause before pointing at the destruction messages. If compilation fails, read the diagnostic; do not replace the command with a wrapper script.

Demo reference:
**Live command and expected trace**

```bash
g++ -std=c++17 -Wall -Wextra 02_lifetime.cpp -o /tmp/lifetime
/tmp/lifetime
```

```text
Animal constructed, age=4
Tag constructed
Dog constructor body
Dog age=4
Dog destructor body
Tag destroyed
Animal destroyed
```
-->

---

# Multiple inheritance · two base classes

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

Runnable source: `examples/03_multiple.cpp`.

<!--
Timing: 33–37.
Show Printer and Scanner definitions from the source before discussing the derived class. Their start methods print different messages. Base classes are constructed in base-list order, and destroyed in reverse. This is core material, not postponed because of timing.

Suggested speech:
A derived class can have more than one base. Copier derives from Printer and Scanner, so a Copier includes both base subobjects. In this example, each base provides a method named start.

If we write copier.start(), which start do we mean? The compiler cannot choose from the name alone. Inside copy, the qualified names Printer::start and Scanner::start select the intended operations explicitly.

The same construction discipline still applies: the base classes are constructed in the order written in the base-class list, before the derived constructor body. Destruction reverses that order. Multiple inheritance can be useful when separate capabilities belong together, but we must understand ambiguity and avoid assuming that identical names mean identical responsibilities.

Delivery cues:
Show Printer and Scanner in `03_multiple.cpp` before discussing Copier. Ask students which call is ambiguous and why. If running the supporting example, keep it under a minute. Do not turn it into an extra extended demo; reserve time for the diamond.
-->

---

# The diamond · a shared ancestor

![w:1000 Multiple paths to Animal through Horse and Bird](images/diamond.svg)

`class Horse : virtual public Animal` and `class Bird : virtual public Animal`
share one `Animal` base in `Pegasus`. **Pegasus initializes that shared base.**

<!--
Timing: 37–40.
Without virtual inheritance there are two Animal base subobjects; qualification alone does not merge them. With virtual on both branches, one is shared. This use of virtual concerns base subobjects, not virtual function dispatch. Show the complete diamond code in the instructor guide if the constructor rule is queried.

Suggested speech:
This is the diamond problem. Pegasus inherits from Horse and Bird, and both of those inherit from Animal. With ordinary inheritance along both paths, a Pegasus contains two Animal base subobjects. Qualifying a name can select one path, but does not make the two subobjects become one.

If both intermediate classes virtually inherit Animal, the most-derived object shares one Animal base. When constructing Pegasus, Pegasus initializes that shared base. A standalone Horse initializes its own virtual Animal base when Horse is the most-derived object.

Be careful with the word virtual here. Virtual inheritance controls the sharing of a base subobject. Virtual member functions, which we will study next, control which implementation a call selects. They solve different problems.

Delivery cues:
Trace both paths to Animal with a pointer. Ask how many Animal subobjects exist before and after virtual inheritance: two, then one. The complete constructor example is in the instructor guide; use it to answer questions without starting a lengthy live rewrite.
-->

---

<!--
_class: titlepage
-->

# Part II<br>Polymorphism

<!--
Timing: 40–41.
Bridge from class structure to runtime behavior through a common base interface. The following slide defines polymorphism before demonstrating it.

Suggested speech:
We now move from how an object is built to how we use it. We know that a Dog contains an Animal base subobject. What happens when another function works with that Dog through an Animal reference?

That question leads to runtime polymorphism. Keep the original Dog in mind: in the next examples, changing the way we refer to it does not create a new object.

Delivery cues:
Use the divider for a brief reset at minute 40. Check that the audience distinguishes an object from a pointer/reference referring to it. No additional break is scheduled.
-->

---

# What is runtime polymorphism?

**Runtime polymorphism:** one base interface can select different implementations for different object types.

```cpp
void make_speak(const Animal& animal) {
    animal.speak();
}
// In main():
Animal animal;
Dog dog;
make_speak(animal); // Animal sound
make_speak(dog);    // Woof (speak is virtual)
```

Public inheritance permits the reference binding; virtual dispatch selects the behavior.
Complete example: `examples/04_polymorphic_function.cpp`.

<!--
Timing: 41–42.
Preview a reusable client function; distinguish implicit derived-to-base conversion from virtual dispatch. The full source provides the class definitions introduced in the following slides.

Suggested speech:
A useful reason for polymorphism is to write one function that works with several object types. Here make_speak takes an Animal reference and calls speak through the Animal interface. We can pass it an Animal or a Dog without changing the function.

There are two steps to distinguish. Public inheritance permits the Dog argument to bind to the base reference. Then the virtual speak call selects Dog::speak because the original object is a Dog. The conversion comes from inheritance; the type-specific behavior comes from virtual dispatch.

No Dog is copied into an Animal value here. The function borrows the existing object. The complete program in 04_polymorphic_function.cpp prints Animal sound for the first call and Woof for the second.

Delivery cues:
Trace each argument into the same function parameter, then trace the virtual call back to the actual object. Point to both calls: the client function is unchanged. The complete runnable example provides the Animal and Dog definitions; the following slides explain virtual and override in detail. Keep this as a short use-case preview, not another extended live demo.
-->

---

# Pointer or reference · which should I use?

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

<!--
Timing: 42–45.
A stack object needs no delete. For owning pointers, state ownership separately. A reference must not outlive its object; a pointer must be valid before dereference. Polymorphism is independent of allocating on the heap.

Suggested speech:
Use a reference when a valid existing object is required for the operation. The reference cannot later be reseated to refer to a different object. Use a pointer when absence or reassignment is part of the design. A pointer may be null, so check it when that is possible.

Both handles here refer to the same automatic Dog object. Neither owns it, and neither should delete it. The Dog will be destroyed when its scope ends. Its lifetime must cover every use of the handles.

Const restricts what can be done through this particular reference or pointer. It does not mean the object is globally frozen. These are choices about access and lifetime, separate from the choice to make an operation virtual.

Delivery cues:
Point out dot access for a reference and arrow access for a pointer. Ask “Does polymorphism require new?” Expected: no; this Dog is on automatic storage. Ask which handle can be reassigned: the pointer. Ownership is an additional contract, not implied by pointer syntax.
-->

---

# Non-virtual and virtual calls

```cpp
class Animal {
public:
    virtual ~Animal() = default; // Explained before factory ownership.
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

<!--
Timing: 45–47.
Avoid saying the derived label is hidden only when allocated polymorphically. A base expression does not acquire the derived non-virtual method. Explain the destructor declaration as safe setup, then teach its purpose in depth before new/delete.

Suggested speech:
Compare label and speak. Animal::label is not virtual. Dog declares another label, but calls through an Animal expression still use Animal::label. The program chooses that non-virtual operation using the expression’s declared type.

Speak is different. Animal declares it virtual, and Dog supplies an override. When the Animal reference refers to a Dog, the virtual call selects Dog::speak. The override specifier asks the compiler to verify that our derived declaration really overrides a virtual base operation.

The const qualifier is part of what must match. Omitting it from the derived declaration changes the function and makes override reject the declaration. We will use that as a small compiler experiment.

Delivery cues:
Point at virtual in Animal and override in Dog. The virtual destructor declaration is present so the example is safely extensible to base-pointer deletion; its purpose is taught explicitly before the factory. Do not make this a discussion of vtable internals.
-->

---

# See which implementation is selected

![w:1050 Base reference, non-virtual selection and virtual dispatch](images/dispatch.svg)

<!--
Timing: 47–48.
A base reference is a different way to access the same Dog, not a new object. Trace the non-virtual and virtual calls, then open the complete source.

Suggested speech:
Follow the arrow from the reference to the Dog. There is one object here, accessed through a base-class reference. The two calls use the same reference but follow different selection rules.

For label, which is non-virtual, we select Animal::label. For speak, which is virtual, the actual Dog supplies the implementation. Now we can predict the program without guessing from the variable name.

Delivery cues:
Trace one arrow at a time. Ask “How many Dog objects are in this picture?” Expected: one. Reinforce that the reference has not copied or transformed the object.
-->

---

# Live demo 2 · predict four calls

```cpp
Dog dog;
const Animal& animal = dog;
dog.label();           // Dog label
animal.label();        // Animal label: non-virtual
animal.speak();        // Woof: virtual
dog.Animal::speak();   // Animal sound: qualified call
```

```bash
g++ -std=c++17 -Wall -Wextra 05_dispatch.cpp -o /tmp/dispatch
/tmp/dispatch
```

Then remove `const` from **Dog::speak only**, keep `override`, and compile again.

<!--
Timing: 48–53.
Five minutes: predict, run, make the one-word edit, read the compile error, restore const, recompile and run the original command. Use a temporary copy for the edit, or undo it immediately. No preprocessor flags. Expected diagnostic: marked override but does not override. This is what the earlier phrase “return to the normal demo” meant; the slide now gives exact actions.

Suggested speech:
Let us predict these four calls. First, dog.label uses Dog::label. Second, animal.label uses Animal::label because label is not virtual. Third, animal.speak dispatches to Dog::speak. Finally, the explicitly qualified call requests Animal::speak directly.

Now compile and run. Compare the four output lines with your predictions. Next, in a temporary copy of the source, remove const only from Dog::speak and leave override in place. Compile again and read the diagnostic.

The compiler is telling us that our intended override is not an override. Put const back, compile again, and run the repaired program. Override is useful precisely because it turns this misunderstanding into a visible compilation error.

Delivery cues:
Use the exact commands below, including a temporary copy for the edit. Keep the original source unchanged. Do not run an old executable after a failed compilation and mistake it for the newly edited program. The failed compile is expected; restoration and a successful rebuild complete the experiment.

Demo reference:
**Live commands**

```bash
g++ -std=c++17 -Wall -Wextra 05_dispatch.cpp -o /tmp/dispatch
/tmp/dispatch
cp 05_dispatch.cpp /tmp/05_dispatch_edit.cpp
```

In the temporary copy, remove `const` only from `Dog::speak()`; leave `override` and the base method unchanged. Compile to observe the expected rejection:

```bash
g++ -std=c++17 -Wall -Wextra /tmp/05_dispatch_edit.cpp -o /tmp/dispatch_edit
```

Restore `const`, rerun that compilation, and then run `/tmp/dispatch_edit`. The repaired output is:

```text
Dog label
Animal label
Woof
Animal sound
```
-->

---

# Hiding is not virtual dispatch

- `dog.label()` finds `Dog::label`.
- `animal.label()` through `Animal&` uses `Animal::label` because it is **not virtual**.
- Separately, a derived declaration can hide base names during lookup:

```cpp
struct Base { void f(int) {} };
struct Derived : Base {
    void f() {}      // Hides Base::f during lookup in Derived.
};
// Derived d; d.f(1); // Error: Base::f is hidden in this scope.
// d.Base::f(1);      // OK; or add using Base::f inside Derived.
```

**Overloading:** different parameter lists. **Overriding:** replace virtual behavior.

<!--
Timing: 53–56.
Name hiding means base declarations are not found by unqualified lookup in the derived scope; it is not conditional on allocating or accessing the object polymorphically. The base method still exists and remains accessible by qualification. Avoid “hidden pointers”: vtable layout is not needed here. override checks const as well as parameters; it is optional syntax, strongly recommended.

Suggested speech:
There are two distinct mechanisms to separate. A non-virtual call through an Animal reference uses the Animal function. Name hiding is a separate lookup rule: a declaration in a derived scope can prevent unqualified lookup from finding base declarations of the same name.

In this small example, Derived declares f with no parameter. When we try d.f(1), lookup finds the derived name; it does not automatically search the base overload and choose Base::f(int). We can qualify the base call, or expose the base overload with a using declaration.

Overloading means different parameter lists under a shared name. Overriding means providing a derived implementation of a virtual function. Keeping these separate makes compiler diagnostics much easier to interpret.

Delivery cues:
Point to the three mechanisms rather than saying simply “the derived method is hidden.” The base declaration is hidden during lookup in the derived scope, independent of allocation. If time is tight, explain the qualified call and mention using without opening another program.
-->

---

# Passing by value copies only the base part

![w:1050 A base reference preserves the original object; a base value copies its base part](images/slicing.svg)

Here `Animal` has a normal `speak()` implementation and can be instantiated.
The original Dog is unchanged. The new Animal copy has Animal behavior.

<!--
Timing: 56–58.
Do not use abstract/concrete terminology before defining it. Passing a derived object to a by-value base parameter is legal here; slicing occurs. Calls remain virtual, but the copied object is an Animal. No assertion that virtual functions only ever work with pointer/ref syntax.

Suggested speech:
Now consider a different operation: copying. A reference can keep referring to our Dog, but an Animal value parameter creates a separate Animal object. Only the base part is copied into that new object. The Dog-specific part is not part of the parameter.

That is object slicing. It does not change the original Dog. It changes what object the function receives. If the new Animal object speaks, Animal behavior is appropriate because that new object is an Animal.

The definition of Animal used here has a normal speak implementation and can be instantiated. We do not need another category of class to understand this experiment; we only need to distinguish an alias from a copy.

Delivery cues:
Point to the two resulting objects in the diagram. Avoid introducing abstract/concrete before slide 26. Ask whether the original Dog is damaged: no. The next demo confirms that with an original-object call after the value call.
-->

---

# Live demo 3 · reference versus value

```cpp
void by_reference(const Animal& animal) { animal.speak(); }
void by_value(Animal animal) { animal.speak(); }
```

```bash
g++ -std=c++17 -Wall -Wextra 06_slicing.cpp -o /tmp/slicing
/tmp/slicing
```

**Predict:** `reference:`, `value:`, `original:`.
Which function creates a new object?

<!--
Timing: 58–61.
Output: reference: Woof; value: Animal sound; original: Woof. Explain copying before virtual dispatch, not a disabled virtual mechanism. Three minutes: brief prediction, run, compare the two parameters.

Suggested speech:
These function bodies are identical. Only the parameter type differs. By reference, we work with the original object. By value, we create the Animal copy before entering the function.

Predict the three output labels: reference, value, and original. Now compile and run. We get Dog behavior through the reference, Animal behavior from the value copy, and Dog behavior again from the unchanged original.

The fix is not to add another virtual keyword to the copied object. The fix is to choose the parameter type that preserves the existing derived object when that is what the operation needs.

Delivery cues:
Allow about 30 seconds for prediction, 30 for compilation/execution, and two minutes for explanation. Stress that this is legal C++, not a compilation error. No heap allocation is needed to demonstrate slicing.

Demo reference:
**Live command and expected output**

```bash
g++ -std=c++17 -Wall -Wextra 06_slicing.cpp -o /tmp/slicing
/tmp/slicing
```

```text
reference: Woof
value: Animal sound
original: Woof
```
-->

---

# Keep the objects · store pointers in an array

```cpp
Animal animal;
Dog dog;
Animal* animals[2] = {&animal, &dog};
for (int i = 0; i < 2; ++i)
    animals[i]->speak(); // Animal sound, then Woof.
```

A regular array of pointers preserves the existing objects.
An array of `Animal` **values** would copy only base objects.

For runtime behavior through the base interface, use pointers/references.
In any program, restricting base copying can also prevent accidental slicing.

<!--
Timing: 61–63.
No STL container or template. Both objects are automatic, so none of these pointers is deleted. Base copying can be controlled with protected/deleted operations, but that syntax is not needed in this lecture. Do not imply this is solely a library technique.

Suggested speech:
We can preserve the same objects in a collection using an ordinary array of pointers. One pointer refers to an Animal and the other to a Dog. Iterating over the array and calling virtual speak preserves each object’s behavior.

An array of Animal values would instead store Animal objects and copy only base parts from derived inputs. The container choice does not repair slicing; the element type matters.

These pointers borrow automatic objects, so we do not delete them. In any program, we can also restrict base copying when copying a polymorphic base would be a mistake. That is a broader design choice; the immediate rule here is to preserve the object with a pointer or reference.

Delivery cues:
Trace the two addresses in the initializer. Ask who destroys animal and dog: their surrounding scope. Do not introduce STL containers or templates. Keep the final copying restriction as a design observation rather than teaching new syntax now.
-->

---

# Abstract and concrete classes · definitions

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

<!--
Timing: 63–66.
Introduce terminology here, before using it elsewhere. Pure virtual functions can have out-of-class definitions; pure virtual destructors need a definition. Use ordinary implementation language rather than advanced override-selection terminology.

Suggested speech:
Sometimes there is no meaningful default implementation of an operation. What is the area of a Shape without knowing which shape it is? We can require derived classes to supply an implementation by declaring the function pure virtual, using equals zero.

A class with a remaining pure virtual operation is abstract: we cannot create an object of that class. We can still declare pointers or references to it and use its interface with derived objects. A concrete class has implementations for all required operations and can be instantiated.

Here, Shape requires both area and draw. These declarations describe what clients may request. They do not choose the formulas or drawing behavior for every derived object.

Delivery cues:
Introduce “pure virtual,” “abstract,” and “concrete” in that order. Contrast `Shape shape;` with `Shape* pointer = nullptr;`. If asked, a pure virtual function can have a separate definition; that does not by itself make the class concrete. Avoid bringing the final keyword into the explanation.
-->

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

<!--
Timing: 66–67.
This is the actual intermediate class in 07_shapes.cpp. It demonstrates partial implementation, not a claim that every immediate subclass must implement all pure virtual functions.

Suggested speech:
A derived class does not have to implement the whole interface immediately. Polygon implements draw, providing behavior that can be shared by several polygon types. But it does not implement area, so Polygon remains abstract.

A further-derived class can inherit this drawing behavior and supply the missing area implementation. We can therefore build a hierarchy in stages: share the operation that has a meaningful common implementation, while leaving the shape-specific formula to a later class.

Delivery cues:
Point at the missing area override, then the inherited pure virtual declaration. Ask “Can we create Polygon polygon?” Expected: no. There is no requirement to reimplement an already inherited non-pure override in every leaf class.
-->

---

# Partial implementation · one hierarchy

![w:1000 Shape and Polygon are abstract; Square and Triangle implement the remaining operation](images/shape-interface.svg)

<!--
Timing: 67–68.
Inheritance arrows point toward the base. No extra class specifier is needed. Polygon supplies drawing; each leaf supplies its area formula. Trace both operations in the same hierarchy used by the demo.

Suggested speech:
Read the hierarchy from the top down. Shape requires two operations. Polygon supplies drawing but still lacks an area formula. Square and Triangle each supply an area formula and inherit the drawing implementation.

That is why the two bottom classes can be instantiated while the two upper classes cannot. The deciding question is which required operations still lack an implementation, not how far down the inheritance tree a class sits.

Delivery cues:
Trace draw and area separately through the diagram. Keep this to a minute. Do not equate the word “concrete” with a language keyword.
-->

---

# A concrete shape · constructor and override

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

<!--
Timing: 68–70.
The complete demo also prints from destructors. Derived construction remains central. No new constructor or class specifier is introduced. The inherited draw implementation satisfies Shape::draw without being redefined in Square.

Suggested speech:
Square stores one side length and initializes it in the constructor. Its area override returns side times side. It inherits draw from Polygon, so the two required operations are now available.

The getter provides access to a Square-specific property. Shape does not promise that every shape has a side length, so get_side is not part of the shared Shape interface. That distinction will motivate our checked cast later.

Triangle follows the same pattern, with base and height and a different formula. Our demo uses fixed positive dimensions so that we can concentrate on inheritance, dispatch, and ownership rather than input validation.

Delivery cues:
Point out that constructor initialization is still needed in the concrete class. The complete source also prints from destructors. Ask why get_side is not declared in Shape: it is not meaningful for every shape in the hierarchy.
-->

---

# Virtual destructors · safe deletion is essential

```cpp
Shape* shape = new Square{3.0};
// Use shape through the base interface.
delete shape;
```

For this deletion to be valid, `Shape` must have a **virtual destructor**.
Then destruction runs `~Square`, the `Polygon` destructor, and `~Shape`.

Without a virtual base destructor, deletion has **undefined behavior**, even if the derived class adds no fields.

Once a base destructor is virtual, derived destructors are virtual automatically.

<!--
Timing: 70–73.
In demo 4, only Square and Shape print messages; the implicitly generated Polygon destructor still runs in between. Do not demonstrate undefined behavior as if output were predictable. -Wnon-virtual-dtor and -Wdelete-non-virtual-dtor are useful compiler checks. Deleting through Shape* remains valid with the intermediate Polygon.

Suggested speech:
We are about to allocate different shapes and store their addresses in Shape pointers. Before doing that, we must understand deletion through the base interface.

When shape points to a Square created with new, delete shape must destroy that Square correctly. A virtual Shape destructor makes destruction follow the actual object type: the Square destructor runs, then Polygon, then Shape. The derived destructors are virtual automatically once the base destructor is virtual.

Without a virtual base destructor, this ordinary base-pointer deletion has undefined behavior. It is not a reliable demonstration of only the base destructor running. The requirement does not disappear when the derived class has no extra data members. We will observe a safe destruction trace in the factory demo.

Delivery cues:
Emphasize the difference between a borrowed pointer to an automatic object and an owning pointer returned by new. Do not execute an unsafe deletion variant. The implicit Polygon destructor runs even though it prints nothing. The compiler options in the instructor guide can help detect an unsafe base design.
-->

---

# Build a polymorphic factory

```cpp
Shape* make_shape(int choice) {
    if (choice == 1) return new Square{3.0};
    if (choice == 2) return new Triangle{4.0, 2.0};
    return nullptr;
}
Shape* shape = make_shape(choice);
if (shape != nullptr) {
    std::cout << shape->area() << '\n';
    delete shape;
}
```

The factory selects and constructs a type; the client uses `Shape`.
**Ownership contract:** the caller deletes the returned object exactly once.
`nullptr` means the choice was unsupported.

<!--
Timing: 73–75.
Raw pointers are deliberate for this audience. The complete main checks input before calling the factory and checks nullptr before use. New can throw if allocation fails; handling that exceptional resource failure is not part of this example. Do not describe raw pointers as automatically safe ownership handles.

Suggested speech:
The factory centralizes a choice. Given one, it constructs a Square. Given two, it constructs a Triangle. In both cases, the result is returned through the same Shape pointer interface. An unsupported choice returns null.

The caller checks that result before dereferencing it. Once the pointer is valid, it can call area without writing another type-selection branch. Virtual dispatch selects the formula.

A raw pointer does not automatically tell us who owns the object, so we must state the contract: the factory allocates it, and the caller must delete the returned object exactly once. The factory’s type-selection logic and the caller’s common-interface logic have different responsibilities.

Delivery cues:
Follow the pointer from new to return to the client. Ask what the unsupported-choice branch returns: nullptr, so no object exists to delete. Keep allocation-failure exception handling out of this short example.
-->

---

# dynamic_cast · a checked downcast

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

<!--
Timing: 75–78.
The factory demo uses exactly this check. static_cast would not check the runtime type. RTTI must be enabled (default here). Ordinary upcasts do not require a polymorphic class. dynamic_cast does not allocate or change ownership.

Suggested speech:
Sometimes we need an operation that does not belong in the common interface. We can compute area through Shape, but reading a Square’s side length is specific to Square. Dynamic_cast asks whether the object referred to by our base pointer is compatible with that derived type.

If the pointer cast succeeds, we can use the resulting Square pointer. If it fails, the result is null, and we must not dereference it. A runtime-checked downcast requires a polymorphic source type; our base already has virtual operations. A failed reference downcast behaves differently: it throws bad_cast.

The cast does not create a new object. The returned pointer is an alias, not another owner. We will still delete the original owning Shape pointer only once. For operations common to the hierarchy, prefer the virtual interface rather than repeatedly asking which type we have.

Delivery cues:
Show a success case and a failure case in the upcoming demo. Contrast a checked cast with static_cast, which does not perform this runtime test. Do not introduce exception-handling code for the reference form; naming its behavior is sufficient here.
-->

---

# Live demo 4 · choose, call, inspect, delete

```bash
g++ -std=c++17 -Wall -Wextra 07_shapes.cpp -o /tmp/shapes
/tmp/shapes
```

Run with input **1**, then **2**, then **9**, then non-numeric input.

1. Which object does the factory create?
2. Which `area()` runs through the `Shape*`?
3. Does the cast succeed? Who owns the returned alias?
4. Which destructors print after `delete shape`?

Open `07_shapes.cpp`: trace the single owning pointer from factory to deletion.

<!--
Timing: 78–84.
Six minutes: trace source, predict square, run square/triangle, test bad input, explain ownership. Both valid choices first print Drawing a polygon. Square then prints area=9; side=3; ~Square; ~Shape. Triangle: area=4; Not a square; ~Triangle; ~Shape. 9 exits 1 with Choose 1 or 2; text input exits 1 with Invalid input. Polygon destructor runs but prints nothing. No exceptions are added for input parsing.

Suggested speech:
This program connects the rules we have learned. Read the choice, ask the factory for a shape, check the pointer, use the shared interface, try the Square-specific query, and delete the object.

For input one, predict the area, whether the cast succeeds, and the destructor messages. For input two, predict the different formula and the failed Square cast. Then try an unsupported number and non-numeric input: neither should reach a dereference of an invalid pointer.

While we run it, track which pointer owns the object. The cast result is only another way to refer to that same allocation. After delete, neither pointer may be used. The safe destruction trace is the practical reason we gave Shape a virtual destructor.

Delivery cues:
Use the commands and expected outputs below. Suggested six-minute allocation: one minute tracing source, one predicting square, two running valid/invalid inputs, two explaining ownership/cast/destruction. Mention that Polygon’s destructor runs silently between the printed derived and Shape messages.

Demo reference:
**Live command**

```bash
g++ -std=c++17 -Wall -Wextra 07_shapes.cpp -o /tmp/shapes
/tmp/shapes
```

Enter `1`, `2`, `9`, and `x` in four separate runs. Each run first prints `1: square, 2: triangle`.

| Input | Output after the menu | Exit status |
|---|---|---|
| `1` | `Drawing a polygon`, `area=9`, `side=3`, `~Square`, `~Shape` | 0 |
| `2` | `Drawing a polygon`, `area=4`, `Not a square`, `~Triangle`, `~Shape` | 0 |
| `9` | `Choose 1 or 2` on stderr | 1 |
| `x` | `Invalid input` on stderr | 1 |

The cast result is borrowed: delete only `shape`. Polygon’s implicit destructor runs without printing.
-->

---

# Setters, invariants and substitutability

A setter can validate input and reject changes that break an invariant.
For a square, rejecting unequal width and height can protect equal sides.

But consider a base `Rectangle` contract that promises **independent** valid updates:

```cpp
r.set_width(4);
r.set_height(3); // Contract: both calls succeed, width=4 and height=3.
```

A Square cannot keep equal sides and satisfy that particular contract.
Validation is useful; public inheritance must also preserve the base promises.
Our shapes share a smaller contract: `area()` and `draw()`.

<!--
Timing: 84–87.
Acknowledge the value of setters explicitly. If rejection is allowed by the base contract, or dimensions are immutable, this design discussion changes. Neither always forbidding Square/Rectangle inheritance nor claiming setters are pointless is correct. The issue is the stated independent-update guarantee.

Suggested speech:
Setters can and should validate values to protect invariants. A square setter can reject an update that would make its sides unequal. That protects the square’s state.

But inheritance introduces another question: what did the base interface promise? Suppose Rectangle promises that any valid width and height can be updated independently, and that both calls succeed. A Square cannot both keep equal sides and honor that particular promise when the requested values differ. Rejecting the second update protects the square invariant but changes the promised behavior.

If the base contract allows rejection, or if the interface is designed differently, the conclusion can change. So this is not a ban on every possible Square/Rectangle hierarchy. It is a reminder to design inheritance around behavior and contracts, not just mathematical categories or similar fields.

Delivery cues:
Explicitly acknowledge the usefulness of validation. Ask students which promise creates the conflict: independent successful updates. Keep the discussion to this stated contract rather than debating all possible geometry designs. The Shape interface in the demo avoids independent width/height setters.
-->

---

# Two parts · exit questions

**Inheritance**
1. How does aggregation differ from composition?
2. What runs before the derived constructor body?
3. Why can two base classes make a name ambiguous?

**Polymorphism**
4. Why does a copied Animal fail to preserve Dog behavior?
5. Why does a polymorphic owning base need a virtual destructor?
6. What happens when a pointer `dynamic_cast` fails?

**Take away:** model relationships, preserve objects through pointers/references,
and make ownership and destruction explicit.

<!--
Timing: 87–90.
Answers: non-owning independent part versus owned lifetime; base and members; same-name members in both bases; it is a separate base object; deletion through the base pointer must destroy the derived object safely; nullptr. Finish with questions. Reading connections and exact demo outputs are in docs/lecture04-instructor.md. No required topic is relegated outside the scheduled lecture.

Suggested speech:
Let us finish with the two parts. For inheritance: aggregation borrows an independently managed part, while composition owns its parts. A derived constructor body runs after the base and members have been initialized. Multiple bases can introduce ambiguous names that need qualification.

For polymorphism: a base value copy does not preserve the complete derived object. A pointer or reference can preserve that object through the common interface. Virtual functions select derived behavior, and a virtual base destructor makes owning base-pointer deletion safe. A failed pointer dynamic_cast gives null.

When you design your next class hierarchy, ask three questions: is the base contract appropriate, are we preserving the intended object, and who owns its lifetime? If those answers are clear, the code is much easier to reason about. Which of today’s predictions would you now answer differently?

Delivery cues:
Ask students to answer selected exit questions before showing or speaking the synthesis. Reserve the last minute for questions. If time is short, take one inheritance answer and one polymorphism answer and finish with the three design questions. Do not begin an extra topic at minute 90.
-->
