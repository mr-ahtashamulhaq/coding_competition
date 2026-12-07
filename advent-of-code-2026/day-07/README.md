# 🌋 Day 7: Lava Flows 🪨

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-07-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** The train stops at the base of a large volcano 🌋 where a barrel of quantum uncertainty is buried under ash and volcanic rock. Since the Elf responsible for the shovel forgot to bring it, you must follow the **emergency backup shovel location instructions** ([`input.txt`](./input.txt))—a system of 2D coordinate rules—to locate the `SHOVEL`!

---

## 🧭 Instruction Rules

Each line defines a 2D location in one of three ways:

| Pattern | Meaning | Example |
| :--- | :--- | :--- |
| `X is at x,y` | Fixed 2D coordinates | `A is at 10606,13707` |
| `Y is dx,dy from X` | Offset `(dx, dy)` relative to `X` | `B is +17,-161 from A` |
| `Z is between X and Y` | Exact midpoint $\left(\frac{x_1+x_2}{2}, \frac{y_1+y_2}{2}\right)$ | `D is between E and B` |

---

## ⭐ Part One: Find the `SHOVEL`

### 🎯 Goal
Resolve the dependency chain of coordinate rules (ignoring unrelated instructions) to find the `(x, y)` coordinates of **`SHOVEL`**.

### 🧪 Example

<details>
<summary>📌 Sample Instructions &amp; Step-by-Step Resolution</summary>

```text
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
```

1. `A` = `(10606, 13707)`
2. `B` = `A + (+17, -161)` = `(10623, 13546)`
3. `D` = midpoint of `E (10379, 13888)` and `B (10623, 13546)` = `(10501, 13717)`
4. `C` = `D + (-91, +60)` = `(10410, 13777)`
5. `SHOVEL` = midpoint of `F (9960, 13817)` and `C (10410, 13777)` = **`10185,13797`**

</details>

### ✅ Answer
> [!TIP]
> **Part 1 Answer (`SHOVEL`):** `13156,13841`

---

## 🌟 Part Two: Find `X`

### 🎯 Goal
Solve the coordinate constraints for the target location **`X`**.

### ✅ Answer
> [!TIP]
> **Part 2 Answer (`X`):** `18726,13976`

---

## 💡 Solution Approach (`main.py`)

Instead of manually building a dependency graph or topological sort, [`main.py`](./main.py) models the entire puzzle as a **system of linear equations** using the **Z3 SMT Solver** (`z3.Solver` and `FreshReal`):

1. **Symbolic Variables:** Lazily assign a pair of Z3 real variables `(px, py)` to every named location via `defaultdict`.
2. **Parse & Constrain:** Use `match line.split()` to handle all three rule formats and add `px == x, py == y` constraints to `solver`.
3. **Solve & Query:** Call `solver.check()`, extract `solver.model()`, and print the solved coordinates for `"SHOVEL"` and `"X"`.

---

## 📊 Results Overview

| Part | Target | Coordinates | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | `SHOVEL` | `13156,13841` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | `X` | `18726,13976` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
