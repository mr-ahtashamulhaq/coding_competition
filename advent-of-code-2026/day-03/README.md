# 🌲 Day 3: Foggy Forest 🌫️

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-03-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** The train stops in a misty forest where the Elves are collecting high-quality petrichor 💧. Because artificial tree plantations follow regular spacing protocols, you can tell whether the forest is natural or planted by counting how many **squares** are formed by four trees (`#`) on the forest map.

---

## 🗺️ Map Legend

| Symbol | Meaning |
| :---: | :--- |
| `#` | 🌲 Tree |
| `.` | 🟫 Empty Ground |

---

## ⭐ Part One: Grid-Aligned Squares

### 🎯 Goal
Count the number of **axis-aligned (grid-aligned) squares** whose four corners are all trees (`#`).

### 🧪 Examples

<details>
<summary>📌 Sample Grids &amp; Expected Counts</summary>

- **5 squares** (4 small + 1 large):
  ```text
  #.#.#
  .....
  #.#.#
  .....
  #.#.#
  ```
- **30 squares** (a full $5 \times 5$ grid of trees):
  ```text
  #####
  #####
  #####
  #####
  #####
  ```

</details>

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `411`

---

## 🌟 Part Two: Rotated Squares

### 🎯 Goal
Trees don't have to be planted parallel to the grid axes! Count **all squares at any rotation** whose four corners are trees (`#`).

### 🧪 Examples

<details>
<summary>📌 Sample Rotated Grids &amp; Expected Counts</summary>

- **1 rotated square** (4 trees at tilted corners):
  ```text
  .#..
  ...#
  #...
  ..#.
  ```
- **5 squares** in a $5 \times 5$ pattern:
  ```text
  #.###
  .##.#
  ##.##
  .#.#.
  .##.#
  ```
- **196 squares** in a full $7 \times 7$ grid of trees:
  ```text
  #######
  #######
  #######
  #######
  #######
  #######
  #######
  ```

</details>

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `2730`

---

## 💡 Solution Approach (`main.py`)

The solution uses **complex numbers** in Python to represent 2D grid coordinates cleanly:

1. **Parse Trees into a Set:** Store every `#` position as $x + yj$ in a `set` for $O(1)$ lookups.
2. **Pick a Unique Directed Edge:** For every pair of trees $(a, b)$, compute the edge vector $d = b - a$. Restricting to $\operatorname{Re}(d) > 0$ and $\operatorname{Im}(d) \ge 0$ guarantees each square is visited **exactly once** (via one unique side orientation).
3. **Rotate $90^\circ$ & Check Corners:** Multiply $d$ by $j$ ($v = d \cdot 1j$) to get the perpendicular side vector. If both $a + v$ and $b + v$ are in `trees`, a valid square is found:
   - **Part 1:** Increment when `d.imag == 0` (horizontal/vertical grid-aligned square).
   - **Part 2:** Increment for every valid square regardless of rotation.

---

## 📊 Results Overview

| Part | Description | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Grid-aligned squares of 4 trees | `411` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Squares of 4 trees at any rotation | `2730` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
