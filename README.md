# Math From Scratch

Pure Python implementations of fundamental algebraic structures and mathematical objects built from the ground up, with minimal reliance on external libraries.

The goal of this repository is to explore how algebraic concepts behave under the hood by implementing their arithmetic, operator overloading, and edge-case validation directly using Python's data model.

## Implemented Structures

- **`Fraction` (`src/math_from_scratch/fraction.py`)**
  - Exact rational number arithmetic (`+`, `-`, `*`, `/`) with automatic reduction via Euclidean GCD and LCM.
  - Seamless interoperability with `int` and `float` types.
  - Full set of comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`) and integer floor conversion.

- **`Polynomial` (`src/math_from_scratch/polynomial.py`)**
  - Inherits from `list`, storing coefficients in ascending order of degree with automatic trimming of trailing zeros.
  - Supports initialization from either a coefficient sequence or a leading coefficient and a list of roots.
  - Polynomial addition, subtraction, multiplication, exponentiation, Euclidean division (`//`), and remainder (`%`).
  - Fast evaluation at a point using Horner's method via call syntax (`p(x)`).

- **`Permutation` (`src/math_from_scratch/permutation.py`)**
  - Bijections on $\{0, 1, \dots, n-1\}$ validated upon initialization.
  - Function composition (`*`), exponentiation (`**`) supporting positive, zero, and negative exponents, and $O(n)$ inversion (`-p`).
  - Direct action on sequences (`list`, `tuple`, `str`) via call syntax (`p(seq)`).

- **`Quaternion` (`src/math_from_scratch/quaternion.py`)**
  - Encapsulated, immutable 4D hypercomplex numbers ($a + bi + cj + dk$) satisfying $i^2 = j^2 = k^2 = ijk = -1$.
  - Flexible initialization from a single real number, a `complex` number, or four real components.
  - Left- and right-hand arithmetic operations (`+`, `-`, `*`, `/`), including non-commutative multiplication and multiplicative inverse division.

## Project Structure

````text
math-from-scratch/
├── src/
│   └── math_from_scratch/
│       ├── __init__.py
│       ├── fraction.py
│       ├── polynomial.py
│       ├── permutation.py
│       └── quaternion.py
├── .gitignore
├── LICENSE
└── README.md

## Quick Start

Clone the repository and run Python with `src` on your module search path:

```bash
git clone https://github.com/<oskarbozek>/math-from-scratch.git
cd math-from-scratch
````

### Example Usage

```python
from math_from_scratch.fraction import Fraction
from math_from_scratch.polynomial import Polynomial
from math_from_scratch.permutation import Permutation
from math_from_scratch.quaternion import Quaternion

# Exact rational arithmetic
a = Fraction(1, 3)
b = Fraction(1, 6)
print(a + b)          # 1/2
print(a * 0.75)       # 1/4

# Polynomials from roots: P(x) = 2(x - 1)(x - 3) = 2x^2 - 8x + 6
p = Polynomial(2, [1, 3])
print(p(2))           # -2
print(p // Polynomial([-1, 1]))  # 2x - 6

# Permutations
sigma = Permutation([2, 0, 1])
inv_sigma = -sigma
print((sigma * inv_sigma)("abc"))  # ['a', 'b', 'c']

# Quaternions
q = Quaternion(2, 3, 1, -4)
print(q * (2 + 3j))   # -5.0 + 12.0i - 10.0j - 11.0k
print(q / 2.0)        # 1.0 + 1.5i + 0.5j - 2.0k
```

## License

This project is open-source and available under the MIT License.
