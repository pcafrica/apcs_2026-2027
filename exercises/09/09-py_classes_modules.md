<!--
title: Exercise session 09
paginate: true

_class: titlepage
-->

# Exercise session 09
<br>

## Object-oriented programming in Python. Modules and packages.
<br>

#### Advanced Programming for Computational Science<br>SISSA, UniTS, 2026-2027

###### Pasquale Claudio Africa

---

# Exercise 1: decorators and generators for the solution of ODEs

The file [hints/ex1.py](hints/ex1.py) contains a generator function that solves the ODE $u' = -\sin(u)$ using explicit Euler method:

$$
u_{n+1} = u_n - h \sin\left(u_n\right).
$$

1. Write `step_counter`: print a step number for each yielded value, starting at 1 independently for each generator. Preserve metadata with `functools.wraps`.
2. Apply the decorator to the `explicit_euler` function.
3. Create a generator with $u_0 = 1$ and $h = 0.1$.
4. Consume exactly 10 values: the first is $u_1$, not $u_0$. Expect steps 1–10 and $u_{10}\approx0.3811047009$.

**Hint:** iterate over the wrapped generator with `for`; the decorator then also handles finite generators.

---

# Exercise 2: `Polynomial` class (1/2)

Starting from [hints/ex2.py](hints/ex2.py), implement a `Polynomial` class with the following features:

1. **Constructor and string representation**:
   - Store coefficients in increasing degree order: `(1, 2, 3)` represents $1 + 2x + 3x^2$.
   - Implement `__repr__` to print: `"1 + 2x + 3x^2"`.
2. **Operator overloading**:
   - Implement `__add__` for polynomial addition.
   - Test two `StandardPolynomialEvaluator` objects with coefficients `(1, 2)` and `(3, 4)`: expect `"4 + 6x"`.
3. **Inheritance and polymorphism**:
   - Make `Polynomial` abstract: `evaluate(self, x)` evaluates one scalar point.
   - Subclass `StandardPolynomialEvaluator`: implements standard evaluation.
   - Subclass `HornerPolynomialEvaluator`: implements Horner's rule.

---

# Exercise 2: `Polynomial` class (2/2)

4. **Batch evaluation and timing**:
   - Complete `evaluate_polynomial(poly, points)` from the hint: evaluate each point and return a list.
   - Decorate this helper with `@measure_time`, using `functools.wraps`. Measure three calls with `perf_counter`, print the median, and return the last result.
   - Prepare the same **10,000 points in $[0,10]$** outside the timer. Verify agreement at every point before measuring, using `math.isclose` with `rel_tol=1e-12` and `abs_tol=1e-12` for these data.

**Checks:** instantiate the concrete evaluators; `(1,2,3)` at `x=2` gives **17**. A batch produces one result per point.

- Standard: $P(x) = \sum_{i=0}^{n} a_i x^i$.
- Horner: $P(x) = a_0 + x(a_1 + x(a_2 + \cdots + xa_n))$.

---

# Exercise 3: modular data processing package (1/2)

Refactor [hints/ex3.py](hints/ex3.py). With your virtual environment active:

```bash
python3 -m pip install pandas
```

A pandas **DataFrame** is a table. `df["A"]` selects a column; column arithmetic is element by element. `.mean()` and `.max()` compute its mean and maximum.

```text
ex3/
├── main.py
└── dataprocessor/
    ├── __init__.py
    ├── operations.py
    └── data_analysis.py
```

Export `process_data`, `additional_operation` and `DataAnalyzer` in `__init__.py` and `__all__`. In `main.py`, import these names explicitly and use `import pandas as pd`.

---

# Exercise 3: modular data processing package (2/2)

- **`operations.py`**: `process_data(df, column1, column2, result_column)` adds two columns; `additional_operation(df, column1, column2, additional_column1, additional_column2)` computes their product and quotient.
- Both functions modify and return the **same DataFrame**.
- **`data_analysis.py`**: `DataAnalyzer(result_column).analyze_data(df)` returns the selected column's mean and maximum.

| Column | Expected values |
|---|---|
| `Result` | `6, 8, 10, 12` — mean **9**, maximum **12** |
| `Additional1` | `5, 12, 21, 32` |

From `ex3/`, run `python3 main.py`. Display the analysis and all columns, including `Additional2`.
