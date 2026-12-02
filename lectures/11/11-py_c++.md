<!--
title: Lecture 11
paginate: true

_class: titlepage
-->

# Lecture 11
<br>

## Integrating C++ and Python codes.
<br>

#### Advanced Programming for Computational Science<br>SISSA, UniTS, 2026-2027

###### Pasquale Claudio Africa

###### 02 Dec 2026

---

# Outline

1. Binding functions, arguments and conversions
2. A numerical benchmark: manual and CMake builds
3. Classes, ownership and inheritance
4. Exceptions
5. A complete C++ project and Python package

**Appendix:** alternative tools, additional binding syntax, dynamic attributes, enums and detailed build/packaging recipes.

Part of these lecture notes is adapted from [the official pybind11 documentation](https://github.com/pybind/pybind11/tree/master/docs) ([license](LICENSE_pybind11.md)).

---

<!--
_class: titlepage
-->

# Integrating C++ and Python

---

# Why integrate C++ and Python code?

**Complementary strengths:**
- **C++**: Performance, memory control, system-level programming.
- **Python**: Rapid development, rich ecosystem, readability.

**Use cases:**
- **Performance-critical sections**: Implement bottlenecks in C++, interface in Python.
- **Legacy code integration**: Wrap existing C++ libraries for Python users.
- **Scientific computing**: Combine NumPy/SciPy with optimized C++ kernels.
- **Machine learning**: Write custom operators/layers in C++ for frameworks like PyTorch.

**Example scenario**: A data science pipeline where Python handles data loading and visualization, while C++ processes millions of records efficiently.

---

# Ways to connect C++ and Python

| Tool         | Interface                  | Typical use                             |
|--------------|----------------------------|-----------------------------------------|
| pybind11     | C++ binding code           | Expose C++ functions and classes        |
| Cython       | Typed Python-like wrappers | Compile numerical code; wrap C/C++ APIs |
| ctypes       | C-compatible ABI           | Call exported C functions               |
| SWIG         | Generated wrappers         | Expose APIs to several languages        |
| Boost.Python | C++ and Boost              | Bind C++ in Boost-based projects        |

Performance depends on the work done, conversions and frequency of calls across the boundary.

---

<!--
_class: titlepage
-->

# pybind11: installation

---

# pybind11 overview

[pybind11](https://pybind11.readthedocs.io/en/stable/index.html) is a header-only library connecting C++ types and functions to Python.

**Key features:**
- **Header-only**: No separate compilation needed for pybind11 itself.
- **Modern C++**: Leverages C++11/14/17 features for cleaner syntax.
- **Automatic conversions**: STL containers, smart pointers, exceptions.
- **NumPy integration**: Array interfaces with explicit dtype, layout and lifetime requirements (`pybind11/numpy.h`).
- **Minimal boilerplate**: Compared to Boost.Python or SWIG.

The examples use C++17 and pybind11 3.1, which requires Python 3.9 or newer.


---

# Install in the selected Python environment

There are multiple methods to acquire the pybind11 source, available on [GitHub](https://github.com/pybind/pybind11). The recommended approaches include via PyPI, through Conda, building from source, or importing it as a Git submodule.

## Include with PyPI

pybind11 can be installed as a Python package from PyPI using pip:

```bash
python3 -m pip install pybind11
```

## Include with conda-forge

Conda users can obtain pybind11 via conda-forge:

```bash
conda install -c conda-forge pybind11
```

---

<!--
_class: titlepage
-->

# pybind11: basics

---

# Header and namespace conventions

Code fragments use these common includes and namespace alias:

```cpp
#include <pybind11/pybind11.h>

namespace py = pybind11;
```

Some features may require additional headers, but those will be specified as needed.

---

# Creating bindings for a simple function

Let's start by creating Python bindings for an extremely simple function, which adds two numbers and returns their result. For simplicity, we'll put both this function and the binding code into a file named `example.cpp` with the following contents:

```cpp
int add(int i, int j) {
    return i + j;
}

PYBIND11_MODULE(example, m) {
    m.doc() = "pybind11 example plugin";  // Optional module docstring.

    m.def("add", &add, "A function that adds two numbers");
}
```

It's good practice to keep implementation and binding code in separate files.

---

# The `PYBIND11_MODULE` macro

The `PYBIND11_MODULE` macro creates a function that will be called when an `import` statement is issued from within Python.

The module name (`example`) is given as the first macro argument (it should not be in quotes).

The second argument (`m`) defines a variable of type `py::module_` which is the main interface for creating bindings.

The method `module_::def` generates binding code that exposes the `add()` function to Python.

---

# How to import a C++ bound module

Building the above C++ code will produce a binary module file that can be imported to Python. Assuming that the compiled module is located in the current directory, the following interactive Python session shows how to load and execute the example:

```python
import example
example.add(1, 2)  # Output: 3
```

---

# Keyword arguments

With a simple code modification, it is possible to inform Python about the names of the arguments (`i` and `j` in this case).

```cpp
m.def("add", &add, "A function which adds two numbers",
      py::arg("i"), py::arg("j"));
```

`arg` is one of several special tag classes which can be used to pass metadata into `module_::def`. With this modified binding code, we can now call the function using keyword arguments, which is a more readable alternative particularly for functions taking many parameters:

```python
import example
example.add(i=1, j=2)  # Output: 3
```

---

# Documentation

The keyword names also appear in the function signatures within the documentation.

```python
help(example)
```
>    ```
>    ...
>    FUNCTIONS
>        add(...)
>            Signature : (i: int, j: int) -> int
>
>            A function which adds two numbers
>    ```

---

# Default arguments

C++ defaults are not part of the function type. Specify Python defaults with `py::arg`:

```cpp
int add(int i = 1, int j = 2) {
    return i + j;
}

PYBIND11_MODULE(example, m) {
    m.def("add", &add,
          py::arg("i") = 1, py::arg("j") = 2);
}
```

```python
example.add()     # 3
example.add(j=5)  # 6
```

---

# Data crossing the language boundary

| C++ type                            | Python representation | Header                |
|-------------------------------------|-----------------------|-----------------------|
| `int`, `double`                     | `int`, `float`        | `pybind11/pybind11.h` |
| `std::string`                       | `str`                 | `pybind11/pybind11.h` |
| `std::vector<T>`, `std::array<T,N>` | `list`                | `pybind11/stl.h`      |
| `std::map<K,V>`                     | `dict`                | `pybind11/stl.h`      |
| `py::array_t<T>`                    | NumPy array           | `pybind11/numpy.h`    |
| `Eigen::MatrixXd`                   | NumPy array           | `pybind11/eigen.h`    |

STL containers are copied during conversion. NumPy interfaces can also require copies.

---

# Conversions copy STL containers

```cpp
#include <vector>
#include <pybind11/stl.h>

void append_one(std::vector<int> &values) {
    values.push_back(1);
}

PYBIND11_MODULE(example, m) {
    m.def("append_one", &append_one);
}
```

```python
import example
values = [5, 6]
example.append_one(values)
print(values)  # [5, 6]
```

The binding converts the list to a temporary C++ vector. Return a result explicitly when Python needs the updated values.

---

# Matrix multiplication benchmark (1/4)

[cpp_vs_py_benchmark](cpp_vs_py_benchmark/) compares the same matrix product through three interfaces:

- **C++ call:** Python lists converted to C++ vectors, multiplication, and result conversion back to a list.
- **Python loops:** multiplication of the same nested lists.
- **NumPy `@`:** multiplication of arrays containing the same values.

The script validates both loop implementations against NumPy before timing. Each reported time is the median of three runs measured with `perf_counter`.

Inputs must be non-empty, rectangular and compatible; invalid shapes raise `ValueError`.

---

# Matrix multiplication benchmark (2/4)

**Manual compilation.** From the repository root, with the Python environment active:

```bash
cd lectures/11/cpp_vs_py_benchmark
python3 -m pip install pybind11 numpy
c++ -O3 -Wall -shared -std=c++17 -fPIC \
    $(python3 -m pybind11 --includes) \
    matrix_multiplication.cpp -o matrix_ops$(python3-config --extension-suffix)
python3 main.py
```

The extension is placed beside `main.py` and imported as `matrix_ops`.
Use `python3-config` from the same Python installation as `python3`.

---

# Matrix multiplication benchmark (3/4)

**CMake alternative.** From the same benchmark directory, use the supplied `CMakeLists.txt`:

```bash
cmake -S . -B build -DCMAKE_CXX_COMPILER=c++ \
    -DCMAKE_BUILD_TYPE=Release \
    -Dpybind11_DIR="$(python3 -m pybind11 --cmakedir)" \
    -DPython_EXECUTABLE="$(python3 -c 'import sys; print(sys.executable)')"
cmake --build build --parallel 4
PYTHONPATH=build python3 main.py
```

`Release` enables optimization. `PYTHONPATH=build` adds the directory containing the CMake-built extension to Python's import search path for this command.

---

# Matrix multiplication benchmark (4/4)

- Times include the complete C++ call and its list/vector conversions.
- Results depend on matrix size, data representation, compiler options and hardware.
- NumPy can use optimized BLAS kernels and multiple threads; a handwritten C++ loop has no guaranteed advantage.
- Frequent calls on small inputs can spend more time on conversion and dispatch than on computation.

Use the measurements to identify where time is spent. The three variants do not compare equally optimized implementations.

---

# NumPy: conversion and shared data

NumPy arrays have a dtype, shape and strides. They may be non-contiguous.

```cpp
py::array_t<double, py::array::c_style | py::array::forcecast>
```

This requests contiguous C-order `double` data. A different dtype or layout may require a copy. The `forcecast` option allows conversion to satisfy these requirements.

- Check dimensions and sizes before indexing data.
- An owned output array manages its own memory.
- A view over C++ memory must retain an owner that outlives every use.

See the [array examples](examples/README.md) for copies and Eigen conversions.

---

<!--
_class: titlepage
-->

# pybind11: binding object-oriented code

---

# Creating bindings for a custom type

Let's now look at a more complex example where we'll create bindings for a custom C++ data structure named `Pet`.

```cpp
struct Pet {
    Pet(const std::string &name) : name(name) { }
    void set_name(const std::string &name_) { name = name_; }
    const std::string &get_name() const { return name; }

    std::string name;
};

PYBIND11_MODULE(example, m) {
    py::class_<Pet>(m, "Pet")
        .def(py::init<const std::string &>())
        .def("set_name", &Pet::set_name)
        .def("get_name", &Pet::get_name);
}
```

---

# `class_`

`class_` creates bindings for a C++ *class* or *struct*-style data structure. `init` is a convenience function that takes the types of a **constructor**'s parameters as template arguments and wraps the corresponding constructor. An interactive Python session demonstrating this example is shown below:

```python
import example
p = example.Pet("Molly")
print(p)      # Output: <example.Pet object at 0x10cd98060>
p.get_name()  # Output: 'Molly'
p.set_name("Charlie")
p.get_name()  # Output: 'Charlie'
```

**Note**: It is possible to specify keyword and default arguments using the syntax discussed in the previous section.

---

# A readable representation with a lambda

Bind `__repr__` to a lambda when the C++ class has no suitable formatting method:

```cpp
py::class_<Pet>(m, "Pet")
    .def(py::init<const std::string &>())
    .def("set_name", &Pet::set_name)
    .def("get_name", &Pet::get_name)
    .def("__repr__",
         [](const Pet &a) {
             return "<example.Pet named '" + a.name + "'>";
         }
    );
```

With the above change, the same Python code now produces the following output:

```python
p = example.Pet("Molly")
print(p)  # Output: <example.Pet named 'Molly'>
```

---

# Instance and static fields

Bind `name` with `def_readwrite`; use `def_readonly` for read-only access from Python. Static methods use `def_static`.

```cpp
py::class_<Pet>(m, "Pet")
    .def(py::init<const std::string &>())
    .def_readwrite("name", &Pet::name)
    // ...
```

This makes it possible to write

```python
p = example.Pet("Molly")
p.name  # Output: 'Molly'
p.name = "Charlie"
p.name  # Output: 'Charlie'
```


---

# Private fields (1/2)

Now suppose that `Pet::name` was a private internal variable that can only be accessed via setters and getters.

```cpp
class Pet {
public:
    Pet(const std::string &name) : name(name) { }
    void set_name(const std::string &name_) { name = name_; }
    const std::string &get_name() const { return name; }
    
private:
    std::string name;
};
```

---

# Private fields (2/2)

In this case, the method `class_::def_property` (`class_::def_property_readonly` for read-only data) can be used to provide a field-like interface within Python that will transparently call the setter and getter functions:

```cpp
py::class_<Pet>(m, "Pet")
    .def(py::init<const std::string &>())
    .def_property("name", &Pet::get_name, &Pet::set_name)
    // ...
```

Write only properties can be defined by passing `nullptr` as the input for the read function.

**Note**: Similar functions `class_::def_readwrite_static`, `class_::def_readonly_static` `class_::def_property_static`, and `class_::def_property_readonly_static` are provided for binding static variables and properties.

---

# Ownership and object lifetime

A returned value is a simple choice for an independently owned result:

```cpp
#include <vector>
#include <pybind11/stl.h>

std::vector<int> get_values() {
    return std::vector<int>(100, 0);
}

PYBIND11_MODULE(example, m) {
    m.def("get_values", &get_values);
}
```

Python receives a new list; both languages manage their own objects.

For a **borrowed pointer**, use an explicit policy such as `py::return_value_policy::reference`: C++ owns the object and must keep it alive while Python uses it.

---

# Inheritance, downcasting and polymorphism (1/5)

Suppose now that the example consists of two data structures with an inheritance relationship:

```cpp
struct Pet {
    Pet(const std::string &name) : name(name) { }
    std::string name;
};

struct Dog : public Pet {
    Dog(const std::string &name) : Pet(name) { }
    std::string bark() const { return "woof!"; }
};
```

---

# Inheritance, downcasting and polymorphism (2/5)

There are two different ways of indicating a hierarchical relationship to pybind11: the first specifies the C++ base class as an extra template parameter of the `class_`:

```cpp
py::class_<Pet>(m, "Pet")
    .def(py::init<const std::string &>())
    .def_readwrite("name", &Pet::name);

// Method 1: template parameter.
py::class_<Dog, Pet /* C++ parent type. */>(m, "Dog")
    .def(py::init<const std::string &>())
    .def("bark", &Dog::bark);
```

---

# Inheritance, downcasting and polymorphism (3/5)

```python
p = example.Dog("Molly")
p.name    # Output: 'Molly'
p.bark()  # Output: 'woof!'
```

Here C++ owns a static `Dog`, which remains alive while Python borrows a base pointer.

```cpp
// Return a base pointer to a derived instance.
m.def("pet_store", []() -> Pet* {
    static Dog pet("Molly");
    return &pet;
}, py::return_value_policy::reference);
```

```python
p = example.pet_store()
type(p)   # Output: Pet
# No pointer downcasting for regular non-polymorphic types.
p.bark()  # Output: AttributeError: 'Pet' object has no attribute 'bark'
```

---

# Inheritance, downcasting and polymorphism (4/5)

The function returned a `Dog` instance, but because it's a non-polymorphic type behind a base pointer, Python only sees a `Pet`. In C++, a type is only considered polymorphic if it has at least one virtual function and pybind11 will automatically recognize this:

```cpp
struct PolymorphicPet {
    virtual ~PolymorphicPet() = default;
};

struct PolymorphicDog : public PolymorphicPet {
    std::string bark() const { return "woof!"; }
};

py::class_<PolymorphicPet>(m, "PolymorphicPet");
py::class_<PolymorphicDog, PolymorphicPet>(m, "PolymorphicDog")
    .def(py::init<>())
    .def("bark", &PolymorphicDog::bark);

// Again, return a base pointer to a derived instance.
m.def("pet_store2", []() { return std::unique_ptr<PolymorphicPet>(new PolymorphicDog); });
```

---

# Inheritance, downcasting and polymorphism (5/5)

```python
p = example.pet_store2()
type(p)   # Output: PolymorphicDog
p.bark()  # Output: 'woof!'
```

Given a pointer to a polymorphic base, pybind11 performs automatic downcasting to the actual derived type. Note that this goes beyond the usual situation in C++: we don't just get access to the virtual functions of the base, we get the concrete derived type including functions and attributes that the base type may not even be aware of.

---

# Overloaded methods (1/2)

Sometimes there are several overloaded C++ methods with the same name taking different kinds of input arguments:

```cpp
struct Pet {
    Pet(const std::string &name, int age) : name(name), age(age) { }

    void set(int age_) { age = age_; }
    void set(const std::string &name_) { name = name_; }

    std::string name;
    int age;
};
```

Attempting to bind `Pet::set` will cause an error since the compiler does not know which method the user intended to select.

---

# Overloaded methods (2/2)

Select each C++ overload with `py::overload_cast`, then bind both to the same Python name:

```cpp
py::class_<Pet>(m, "Pet")
    .def(py::init<const std::string &, int>())
    .def("set", py::overload_cast<int>(&Pet::set))
    .def("set", py::overload_cast<const std::string &>(&Pet::set));
```

pybind11 first tries overloads **without conversions**. If none matches, it tries again **allowing conversions**.

Registration order breaks ties among overloads accepted in the same pass. The return type and class are deduced from the selected C++ method.

---

# Overloaded `const` methods

If a function is overloaded based on constness, the `py::const_` tag should be used:

```cpp
struct Widget {
    int foo(int x, float y);
    int foo(int x, float y) const;
};

py::class_<Widget>(m, "Widget")
    .def("foo_mutable", py::overload_cast<int, float>(&Widget::foo))
    .def("foo_const",   py::overload_cast<int, float>(&Widget::foo, py::const_));
```

Constructor overloads use separate `py::init<...>()` registrations, each matching an actual constructor.

---

# Exceptions cross the boundary

pybind11 translates standard C++ exceptions into Python exceptions:

```cpp
#include <stdexcept>

void risky_function() {
    throw std::runtime_error("Calculation failed");
}

PYBIND11_MODULE(example, m) {
    m.def("risky_function", &risky_function);
}
```

```python
import example
try:
    example.risky_function()
except RuntimeError as error:
    print(error)  # Calculation failed
```


---

<!--
_class: titlepage
-->

# Examples

---

# Other examples

The examples provided in the `examples/` folder are adapted and extended versions from [this GitHub repository](https://github.com/tdegeus/pybind11_examples). They demonstrate the use of pybind11 in various scenarios.

# Further readings

- [pybind11 documentation](https://pybind11.readthedocs.io/en/stable/)
- [pybind11 testsuite](https://github.com/pybind/pybind11/tree/master/tests)
- [Using pybind11](https://people.duke.edu/~ccc14/sta-663-2016/18G_C++_Python_pybind11.html)

---

# A complete project (1/5)

[projects/example_pybind11](../../projects/example_pybind11/) separates the C++ library, bindings and Python package:

```text
include/signal_model/signals.hpp  # Classes and template definition.
src/signals.cpp                   # C++ implementation.
src/main.cpp                      # Native C++ demonstration.
bindings/module.cpp               # pybind11 interface.
python/signal_model/__init__.py   # Python package interface.
CMakeLists.txt                    # C++ library, demo and Python module.
pyproject.toml                    # CMake/scikit-build-core packaging.
setup.py                          # Alternative setuptools configuration.
demo.py                           # Python usage.
tests/test_signal_model.py        # Python interface tests.
```

A **module** can be a Python file or a compiled extension. A **package** groups modules; `signal_model` contains `_core`.

---

# A complete project (2/5)

From the repository root, create an environment and install the example:

```bash
cd projects/example_pybind11
python3 -m venv .venv
source .venv/bin/activate
CXX=c++ python3 -m pip install ".[test]"
python3 demo.py
python3 -m pytest tests
```

`pip` calls scikit-build-core, which runs CMake and the C++ compiler. It installs the compiled module together with the Python package.

After changing C++ code, repeat the install command.

---

# A complete project (3/5)

Construct the bound C++ classes and pass them to the same function:

```python
from signal_model import (
    ConstantSignal, ExponentialDecay, Signal,
    sample, scale_int, scale_double,
)

times = [0.0, 1.0, 2.0]
for signal in [ConstantSignal(2.0), ExponentialDecay(4.0, 0.5)]:
    print(isinstance(signal, Signal))  # True for both.
    print(sample(signal, times))

print(scale_int([1, 2, 3], 2))         # [2, 4, 6]
print(scale_double([1, 2, 3], 0.5))    # [0.5, 1.0, 1.5]
```

`sample` uses C++ virtual dispatch. Python calls concrete template instantiations, exposed here with two distinct names. Lists are copied into and out of C++ vectors by `pybind11/stl.h`.

---

# A complete project (4/5)

To inspect a direct CMake build, from the same example directory and environment:

```bash
python3 -m pip install pybind11
cmake -S . -B build -DCMAKE_CXX_COMPILER=c++ \
    -Dpybind11_DIR="$(python3 -m pybind11 --cmakedir)" \
    -DPython_EXECUTABLE="$(python3 -c 'import sys; print(sys.executable)')"
cmake --build build --parallel 4
./build/signal_demo
(cd build && python3 -c 'import _core; print(_core.scale_int([1, 2], 3))')
```

`signal_demo` runs the C++ library directly. The `_core` target matches `PYBIND11_MODULE(_core, m)`; packaging installs it inside `signal_model`.

---

# A complete project (5/5)

**Alternative:** setuptools compiles the same sources directly. On a copy of the example directory, with the environment active:

```bash
cp pyproject.setuptools.toml pyproject.toml
CXX=c++ python3 -m pip install --force-reinstall ".[test]"
python3 demo.py
python3 -m pytest tests
```

`setup.py` lists `bindings/module.cpp` and `src/signals.cpp` in a `Pybind11Extension`. `pyproject.setuptools.toml` selects setuptools as the build backend.

Both routes expose the same `signal_model` interface. Use the default CMake/scikit-build-core route when continuing a CMake project.

---

<!--
_class: titlepage
-->

# Appendix<br>Optional details

---

# Note (1/2)

The compiler deduces the function's parameter and return types from its C++ declaration using templates.

pybind11 itself is header-only. Compile the binding code into a Python extension with:

```bash
c++ -O3 -Wall -shared -std=c++17 -fPIC \
    $(python3 -m pybind11 --includes) \
    example.cpp -o example$(python3-config --extension-suffix)
```

If you included pybind11 as a Git submodule, then use `$(python3-config --includes) -Iextern/pybind11/include` instead of `$(python3 -m pybind11 --includes)` in the above compilation.

---

# Note (2/2)

The `python3 -m pybind11 --includes` command fetches the include paths for both pybind11 and Python headers. This assumes that pybind11 has been installed using `pip` or `conda`. If it hasn't, you can also manually specify `-I <path-to-pybind11>/include` together with the Python includes path `python3-config --includes`.

On macOS: the build command is almost the same but it also requires passing the `-undefined dynamic_lookup` flag so as to ignore missing symbols when building the module.

---

# Exporting variables

To expose a value from C++, use the `attr` function to register it in a module as shown below. Built-in types and general objects (more on that later) are automatically converted when assigned as attributes, and can be explicitly converted using the function `py::cast<type>`.

```cpp
PYBIND11_MODULE(example, m) {
    m.attr("the_answer") = 42;
    py::object world = py::cast("World");
    m.attr("what") = world;
}
```

These are then accessible from Python:

```python
import example
example.the_answer  # Output: 42
example.what        # Output: 'World'
```

---

# Common libraries for C++ and Python integration (1/5)

Several libraries are available for integrating C++ and Python codes, each with its own set of advantages and drawbacks. Here are some of the most commonly used libraries:

1. [**Boost.Python**](https://www.boost.org/doc/libs/1_84_0/libs/python/doc/html/index.html)
   - Pros:
     - Well-documented, widely used.
     - Seamless interoperability between C++ and Python.
     - Exposes C++ classes to Python and vice versa.
   - Cons:
     - Complex setup for beginners.
     - Larger binary size.
     - Slower compile times.

---

# Common libraries for C++ and Python integration (2/5)

2. [**SWIG**](https://www.swig.org/) (Simplified Wrapper and Interface Generator)
   - Pros:
     - Generates bindings for multiple languages.
     - Relatively easy for simple tasks.
     - Useful for multi-language projects.
   - Cons:
     - Less efficient, less *Pythonic* interface code.
     - Difficult to debug.
     - Complex for advanced use cases.

---

# Common libraries for C++ and Python integration (3/5)

3. [**Cython**](https://cython.org/)
   - Pros:
     - C extensions in Python-like syntax.
     - Significant performance improvements.
     - Good integration with Python ecosystem.
   - Cons:
     - Requires learning new syntax.
     - Requires declarations and wrapper code for existing C++ interfaces.
     - Variable performance gains.

---

# Common libraries for C++ and Python integration (4/5)

4. [**ctypes**](https://docs.python.org/3/library/ctypes.html)
   - Pros:
     - Part of Python standard library.
     - Simple for basic tasks.
     - Good for calling C functions from Python.
   - Cons:
     - Limited to C functions, not C++.
     - Manual type conversions.
     - Complex error handling.

---

# Common libraries for C++ and Python integration (5/5)

5. [**pybind11**](https://pybind11.readthedocs.io/)
   - Pros:
     - Modern, lightweight, easy to use.
     - Header-only library.
     - More *Pythonic* bindings.
     - Good documentation, community support.
   - Cons:
     - Complex ownership and lifetime relationships need explicit bindings.
     - More manual work for complex bindings.

---

# PyPy and Numba overview

**[PyPy](https://www.pypy.org/)**
- Alternative Python implementation with a JIT compiler.
- Performance and memory use depend on workload and JIT warm-up.
- C-extension compatibility and performance depend on the extension.

**[Numba](https://numba.pydata.org/)**
- JIT compilation of supported Python and NumPy operations.
- Useful for numerical kernels that fit its supported types and operations.
- Parallel and GPU execution require appropriate code and configuration.

These tools offer different ways to execute Python workloads. pybind11 exposes an existing C++ implementation.

---

# Alternative installation methods (1/2)

1. For macOS and Linux users, the brew package manager offers pybind11. Install it using:

```bash
brew install pybind11
```

2. If you prefer to build from source, use the following commands:

```bash
wget https://github.com/pybind/pybind11/archive/refs/tags/v3.1.0.tar.gz
tar xzvf v3.1.0.tar.gz

cd pybind11-3.1.0/
mkdir build && cd build

cmake .. -DCMAKE_INSTALL_PREFIX=/opt/pybind11
[sudo] make -j<N> install
```

---

# Alternative installation methods (2/2)

3. For Git-based projects, pybind11 can be incorporated as a submodule. In your Git repository, execute the following commands:

```bash
git submodule add -b stable https://github.com/pybind/pybind11 extern/pybind11
git submodule update --init
```

This method assumes dependency placement in `extern/`. Remember, some servers might require the `.git` extension.

After setup, include `extern/pybind11/include` in your project, or employ pybind11's integration tools.

---

# Shorthand for keyword arguments

A shorter notation for named arguments is also available:

```cpp
// Regular notation.
m.def("add1", &add, py::arg("i"), py::arg("j"));

// Shorthand.
using namespace py::literals;
m.def("add2", &add, "i"_a, "j"_a);
```

The `_a` suffix forms a C++11 literal which is equivalent to `py::arg`. Note that the literal operator must first be made visible with the directive `using namespace py::literals`. This does not bring in anything else from the `pybind11` namespace except for literals.

---

# Dynamic attributes (1/3)

Native Python classes can pick up new attributes dynamically:

```python
class Pet:
    name = "Molly"

p = Pet()
p.name = "Charlie"  # Overwrite existing.
p.age = 2           # Dynamically add a new attribute.
```

---

# Dynamic attributes (2/3)

Use the public-field `Pet` definition. Bound classes accept attributes registered in the binding:

```cpp
py::class_<Pet>(m, "Pet")
    .def(py::init<const std::string &>())
    .def_readwrite("name", &Pet::name);
```

```python
p = example.Pet("Molly")
p.name = "Charlie"  # Ok: attribute defined in C++.
p.age = 2
```
> AttributeError: 'Pet' object has no attribute 'age'

---

# Dynamic attributes (3/3)

The `py::dynamic_attr` tag enables dynamic attributes for C++ classes:

```cpp
py::class_<Pet>(m, "Pet", py::dynamic_attr())
    .def(py::init<const std::string &>())
    .def_readwrite("name", &Pet::name);
```

```python
p = example.Pet("Molly")
p.name = "Charlie"  # Ok: overwrite value in C++.
p.age = 2           # Ok: dynamically add a new attribute.
p.__dict__          # Output: {'age': 2}
```

Dynamic attributes add a `__dict__` and garbage-collection tracking, both with a runtime cost.

---

# Alternative syntax for registering a base class

Alternatively, we can also assign a name to the previously bound `Pet`
`class_` object and reference it when binding the `Dog` class:

```cpp
py::class_<Pet> pet(m, "Pet");
pet.def(py::init<const std::string &>())
   .def_readwrite("name", &Pet::name);

// Method 2: pass parent class_ object.
py::class_<Dog>(m, "Dog", pet /* <- Specify Python parent instance. */)
    .def(py::init<const std::string &>())
    .def("bark", &Dog::bark);
```

---

# Enumerations and internal types (1/2)

Let's now suppose that the example class contains internal types like enumerations, e.g.:

```cpp
struct Pet {
    enum Kind {
        Dog = 0,
        Cat
    };

    struct Attributes {
        float age = 0;
    };

    Pet(const std::string &name, Kind type) : name(name), type(type) { }

    std::string name;
    Kind type;
    Attributes attr;
};
```

---

# Enumerations and internal types (2/2)

The binding code for this example looks as follows:

```cpp
py::class_<Pet> pet(m, "Pet");

pet.def(py::init<const std::string &, Pet::Kind>())
    .def_readwrite("name", &Pet::name)
    .def_readwrite("type", &Pet::type)
    .def_readwrite("attr", &Pet::attr);

py::enum_<Pet::Kind>(pet, "Kind")
    .value("Dog", Pet::Kind::Dog)
    .value("Cat", Pet::Kind::Cat)
    .export_values();

py::class_<Pet::Attributes>(pet, "Attributes")
    .def(py::init<>())
    .def_readwrite("age", &Pet::Attributes::age);
```

---

# Nesting and scoping

Passing `pet` as the scope places `Kind` and `Attributes` inside `Pet`.
`export_values()` also exposes the enum members directly as `Pet.Dog` and `Pet.Cat`.

```python
from example import Pet

p = Pet("Lucy", Pet.Cat)
p.type.name                 # 'Cat'
int(p.type)                 # 1
list(Pet.Kind.__members__)  # ['Dog', 'Cat']
p.type == Pet.Kind.Cat      # True
```

Use `==` to compare enum values. To access members only through `Pet.Kind`, omit `export_values()` when defining the binding.

---

# How to build and import pybind11 modules

The [Python example](https://github.com/pybind/python_example) and [CMake example](https://github.com/pybind/cmake_example) repositories good places to start to understand how to build and import pybind11 modules. There are three main ways to do it:

1. Manual compilation.
2. Compilation using `CMake`.
3. Compilation using Python packaging.

For a direct CMake build, run Python from the module directory or add that directory to `PYTHONPATH`. A package installed with `python3 -m pip install .` is importable in the selected environment without this adjustment.

---

# Manual compilation

To manually compile C++ code with pybind11, use one of the following commands:
```bash
# pybind11 installed via pip or conda.
c++ -O3 -Wall -shared -std=c++17 -fPIC \
    $(python3 -m pybind11 --includes) \
    example.cpp -o example$(python3-config --extension-suffix)

# pybind11 built from source.
c++ -std=c++17 -O3 -shared -fPIC \
    -I/path/to/pybind11/include $(python3-config --includes) \
    example.cpp -o example$(python3-config --extension-suffix)

# pybind11 included as a Git submodule.
c++ -std=c++17 -O3 -shared -fPIC \
    -Iextern/pybind11/include $(python3-config --includes) \
    example.cpp -o example$(python3-config --extension-suffix)
```

On macOS: add the `-undefined dynamic_lookup` flag so as to ignore missing symbols when building the module.

---

# How to compile using CMake (1/3)

To compile and run your pybind11 code with CMake, create a `CMakeLists.txt` script:

```cmake
cmake_minimum_required(VERSION 3.15)
project(example LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(example example.cpp)
target_compile_features(example PRIVATE cxx_std_17)
```

---

# How to compile using CMake (2/3)

Or, if pybind11 is included as a subfolder:

```cmake
cmake_minimum_required(VERSION 3.15)
project(example LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
add_subdirectory(extern/pybind11)

pybind11_add_module(example example.cpp)
target_compile_features(example PRIVATE cxx_std_17)
```

---

# How to compile using CMake (3/3)

Then:

```bash
cmake -S . -B build -DCMAKE_CXX_COMPILER=c++ \
    -Dpybind11_DIR="$(python3 -m pybind11 --cmakedir)" \
    -DPython_EXECUTABLE="$(python3 -c 'import sys; print(sys.executable)')"
cmake --build build --parallel 4
(cd build && python3 -c 'import example; print(example.add(1, 2))')
```

`pybind11_DIR` identifies the directory containing `pybind11Config.cmake`; the command above locates the pip/conda installation. `Python_EXECUTABLE` selects the interpreter that will import the module.

With `extern/pybind11`, omit `-Dpybind11_DIR`. See the [CMake example](https://github.com/pybind/cmake_example) for further details.

---

# How to compile using CMake: recommended project structure

```text
my_project/
├── CMakeLists.txt
├── pyproject.toml
├── include/example_package/
│   └── example.hpp      # Declares add(int, int).
├── src/
│   └── example.cpp      # Implements add(int, int).
├── bindings/
│   └── module.cpp       # Includes the public C++ header.
├── python/example_package/
│   └── __init__.py      # from ._core import add
└── tests/
    └── test_python.py
```

`bindings/module.cpp` uses `PYBIND11_MODULE(_core, m)`; `__init__.py` exposes `example_package.add`.

---

# How to build using modern Python packaging (1/4)

`pyproject.toml` declares the build dependencies and backend:

```toml
[build-system]
requires = ["scikit-build-core>=0.8", "pybind11"]
build-backend = "scikit_build_core.build"

[project]
name = "example_package"
version = "0.1.0"
requires-python = ">=3.8"
dependencies = []

[project.optional-dependencies]
test = ["pytest>=7.0"]

[tool.scikit-build]
cmake.version = ">=3.15"
cmake.build-type = "Release"
wheel.packages = ["python/example_package"]
```

---

# How to build using modern Python packaging (2/4)

`CMakeLists.txt` (compatible with scikit-build-core):
```cmake
cmake_minimum_required(VERSION 3.15)
project(example_package LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(_core bindings/module.cpp src/example.cpp)
target_include_directories(_core PRIVATE include)
target_compile_features(_core PRIVATE cxx_std_17)
install(TARGETS _core DESTINATION example_package)
```

```bash
python3 -m pip install .             # Build and install the package.
python3 -m pip install -e ".[test]"  # Editable install with test dependencies.
```

After changing C++ code, repeat the install command to rebuild the extension. Editable installation alone does not enable automatic C++ rebuilding.

---

# How to build using modern Python packaging (3/4)

**Alternative**: setuptools compiles the same C++ files directly, using `pyproject.toml` and `setup.py`:

```toml
[build-system]
requires = ["setuptools>=64", "pybind11>=2.11"]
build-backend = "setuptools.build_meta"

[project]
name = "example_package"
version = "0.1.0"
requires-python = ">=3.8"
dependencies = []

[tool.setuptools.packages.find]
where = ["python"]
```

---

# How to build using modern Python packaging (4/4)

`setup.py` selects the extension sources and binding helper:

```python
from setuptools import setup
from pybind11.setup_helpers import Pybind11Extension, build_ext

setup(
    ext_modules=[Pybind11Extension(
        "example_package._core",
        ["bindings/module.cpp", "src/example.cpp"],
        include_dirs=["include"], cxx_std=17,
    )],
    cmdclass={"build_ext": build_ext},
)
```

`setup.py` is a valid configuration file. Build with `python3 -m pip install .`; setuptools includes the compiled extension automatically.

[Packaging guide](https://packaging.python.org/), [scikit-build-core docs](https://scikit-build-core.readthedocs.io/).

---

# Registering a custom exception

Define a C++ type when Python callers need to distinguish a specific failure:

```cpp
#include <stdexcept>

class SolverError : public std::runtime_error {
public:
    using std::runtime_error::runtime_error;
};

void solve() { throw SolverError("Solver failed"); }

PYBIND11_MODULE(example, m) {
    py::register_exception<SolverError>(m, "SolverError");
    m.def("solve", &solve);
}
```

Python can catch `example.SolverError`. Standard mappings also include `std::invalid_argument` to `ValueError` and `std::out_of_range` to `IndexError`.

---

<!--
_class: titlepage
-->

# :arrow_right: Optimization, debugging, profiling and testing.
