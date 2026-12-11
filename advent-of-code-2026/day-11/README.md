# 📦 Day 11: Sprawling Warehouse 🏭

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-11-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** At a massive storage warehouse, the Elves need to locate the official North Pole hard copy of $\pi$ (item **`2026`**). After a coffee spill knocks out the only computer capable of running the warehouse logistics software, you must simulate its single-register (`acc`) assembly program ([`input.txt`](./input.txt)) by hand!

---

## 💻 Instruction Set

The machine has a single integer register **`acc`** and executes instructions top-to-bottom:

| Syntax | Operation | Optional Guard |
| :--- | :--- | :--- |
| `acc = acc + X` | `acc ← acc + X` | `... if acc < Y` or `... if acc > Y` |
| `acc = X - acc` | `acc ← X - acc` | `... if acc < Y` or `... if acc > Y` |

If a guard condition is present and evaluates to `False`, `acc` remains unchanged.

---

## ⭐ Part One: Forward Simulation

### 🎯 Goal
Initialize `acc = 2026`, execute every instruction in [`input.txt`](./input.txt) from top to bottom, and report the final value of `acc`.

### 🧪 Example

<details>
<summary>📌 Sample Program (Result for <code>acc = 2026</code> is <code>3545</code>)</summary>

```text
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
```

</details>

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `114416610143`

---

## 🌟 Part Two: Count All Valid Inputs

### 🎯 Goal
Plot twist! The software actually takes a **location ID** as input and returns the **item number** stored there. Because location IDs can be any integer (even negative!), find **how many distinct integer inputs** produce the final output `acc = 2026`.

### 🧪 Example
For the sample program above, there are exactly **`40`** starting integers (`412, 415, 416, ..., 504, 507`) that end with `acc = 2026`.

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `192157933204408`

---

## 💡 Solution Approach (`main.py`)

Because the valid input space spans trillions of integers, brute-force simulation is impossible. [`main.py`](./main.py) solves Part 2 using **backward interval propagation**:

1. **Part 1 (`part1`):** Parses each line into an `Instruction` object and applies `instruction.apply(acc)` sequentially starting from `acc = 2026`.
2. **Part 2 (`part2` — Reverse Interval Arithmetic):**
   - Start from the target output interval `possible = [(2026, 2026)]` and walk the instructions **in reverse order**.
   - For each closed interval `[lo, hi]`, `Instruction.reverse(out)` computes:
     - **Unconditional inverse:** `[lo - X, hi - X]` for `acc + X`, or `[X - hi, X - lo]` for `X - acc`.
     - **Conditional branch (`split`):** Splits `out` into values where the guard was `False` (pass-through unchanged) and splits `inverse` into values where the guard was `True` (transformed).
   - **Merge (`merge`):** Sorts and merges overlapping or adjacent intervals after each step to prevent exponential blowup.
   - Sum `hi - lo + 1` across all surviving intervals to get the exact count.

---

## 📊 Results Overview

| Part | Description | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Final `acc` starting from `2026` | `114416610143` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Count of inputs producing `2026` | `192157933204408` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
