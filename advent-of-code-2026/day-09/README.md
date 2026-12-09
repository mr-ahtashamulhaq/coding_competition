# 🍦 Day 9: Peaceful Parlor 🔧

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-09-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** The Elves stop at an ice cream parlor 🍦, only to find the soft-serve machine is broken! Inside, the mainboard's PCB traces are heavily damaged. Using a sketch of the grid ([`input.txt`](./input.txt))—where every non-obstruction tile connects in **exactly two directions**—you need to deduce the missing traces and compute the PCB print time in microseconds.

---

## 🔌 Tile Legend & Print Times

| Tile | Description | Connections | Base Print Time |
| :---: | :--- | :---: | :---: |
| `#` | 🧱 Obstruction (no traces) | — | — |
| `.` | ❓ Damaged trace (unknown) | 2 | — |
| `\|` | Vertical trace | Up, Down | `2 µs` |
| `-` | Horizontal trace | Left, Right | `3 µs` |
| `F` | Corner trace | Down, Right | `5 µs` |
| `7` | Corner trace | Down, Left | `7 µs` |
| `L` | Corner trace | Up, Right | `11 µs` |
| `J` | Corner trace | Up, Left | `13 µs` |

Each known trace's actual print time is:

$$\text{Tile Print Time} = \text{Base Time} \times (1 + \text{row} + 1000 \times \text{col})$$

*(using 0-based `row` from top and `col` from left).*

---

## ⭐ Part One: Partial Mainboard Deduction

### 🎯 Goal
Use local degree-2 constraints (every trace connects to **exactly 2** orthogonal neighbors and cannot connect to `#` or out-of-bounds) to deduce as many damaged traces (`.`) as possible. Sum the print times of all known and deduced traces.

### 🧪 Examples

<details>
<summary>📌 Sample Mainboards &amp; Partial Print Times</summary>

1. **6×6 Example** (`290521 µs`):
   ```text
   ...#..    ➔    F-7#F7
   ......         L.....
   F...F.         F..JF.
   L..7..         L..7..
   ......         F.....
   ...#..    ➔    L-J#LJ
   ```
2. **Tiny 3×3 Example** (`50104 µs`):
   ```text
   F-7
   |#|
   L-J
   ```
3. **10×10 Example** (`1853455 µs`): Deduces most traces, leaving only ambiguous interior cells as `.`.

</details>

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `8008943636`

---

## 🌟 Part Two: Single Closed Circuit

### 🎯 Goal
Every trace on the mainboard must form a **single giant closed loop** (a Hamiltonian cycle over all non-`#` tiles). Deduce **every** remaining damaged trace and compute the total print time.

### 🧪 Examples

<details>
<summary>📌 Fully Repaired Sample Mainboards</summary>

- **6×6 Example** (`662985 µs`):
  ```text
  F-7#F7
  L7|FJ|
  FJLJFJ
  L7F7L7
  FJ|L7|
  L-J#LJ
  ```
- **10×10 Example** (`2663193 µs`):
  ```text
  F7F-7F7F-7
  |||FJ||L7|
  ||||FJL-J|
  |LJLJF---J
  L--7#L---7
  F--JF-7F7|
  |F7#L7||||
  |||F7|LJLJ
  |||||L---7
  LJLJL----J
  ```

</details>

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `8781517763`

---

## 💡 Solution Approach (`main.py`)

[`main.py`](./main.py) models the non-`#` cells as an undirected grid graph and solves for a **Hamiltonian cycle** via constraint propagation:

1. **Initial Givens:** Existing trace tiles (`|`, `-`, `F`, `7`, `L`, `J`) fix their incident edges (`True`/`False`), and any `.` cell with only 2 valid neighbors is forced to use both edges.
2. **Degree-2 Propagation (`deduce_from`):**
   - If a cell already has `2` used edges, all remaining undecided edges are forced `False`.
   - If `used + available == 2`, all remaining undecided edges are forced `True`.
3. **No Premature Loops (Part 2):** Maintains `H_jump` mapping each partial path's endpoint to its opposite endpoint. When `part2 = True`, any edge connecting the two ends of the same partial path (before `H_size + 1 == len(board)`) is forbidden (`False`), which triggers further propagation until every edge is determined.
4. **Cost Calculation (`cost`):** For every cell whose incident edges are all decided, looks up the 2-direction `frozenset` in `TRACE_SHAPE_COSTS` and sums `(1 + r + 1000 * c) * base_cost`.

---

## 📊 Results Overview

| Part | Description | Print Time (`µs`) | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Partially repaired mainboard (local deduction) | `8008943636` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Fully repaired single-loop mainboard | `8781517763` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
