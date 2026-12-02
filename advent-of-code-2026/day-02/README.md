# ⚡ Day 2: Fulminating Farmland 🌈

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-02-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** Your train arrives at its first stop: a storm-harvesting farm ⚡ surrounded by fields. While the Elves load rumbly crates of thunder onto the train, you find a group of Elves tinkering with a farm robot 🤖 that follows a repeating trail of colorful waypoints. They need your help figuring out how far its program will take it!

---

## 🌈 Waypoint Pattern

The waypoints repeat in a cycle of **6 colors**, starting at **red (`r`)**:

| Color | Code | Emoji | Index |
| :--- | :---: | :---: | :---: |
| **Red** | `r` | 🔴 | `0` |
| **Orange** | `o` | 🟠 | `1` |
| **Yellow** | `y` | 🟡 | `2` |
| **Green** | `g` | 🟢 | `3` |
| **Blue** | `b` | 🔵 | `4` |
| **Violet** | `v` | 🟣 | `5` |

```text
🔴 ➔ 🟠 ➔ 🟡 ➔ 🟢 ➔ 🔵 ➔ 🟣 ➔ 🔴 ➔ 🟠 ➔ 🟡 ➔ 🟢 ➔ 🔵 ➔ 🟣 ➔ ...
r    o    y    g    b    v    r    o    y    g    b    v
```

- Moving from a color to **the same color** (e.g., `r` ➔ `r`) travels a full cycle of **6**.
- Moving to any **other color** travels `(target_index - current_index) % 6`.

---

## ⭐ Part One: Following the Program

### 🎯 Goal
Starting at a **red (`r`)** waypoint, execute the program in [`input.txt`](./input.txt) in order and compute the **total distance** traveled.

### 🧪 Example (`obbvb`)

| Step | Current | Next | Distance | Cumulative |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 🔴 `r` | 🟠 `o` | `1` | `1` |
| 2 | 🟠 `o` | 🔵 `b` | `3` | `4` |
| 3 | 🔵 `b` | 🔵 `b` | `6` | `10` |
| 4 | 🔵 `b` | 🟣 `v` | `1` | `11` |
| 5 | 🟣 `v` | 🔵 `b` | `5` | **`16`** |

<details>
<summary>📌 More Part 1 Examples</summary>

| Program | Total Distance |
| :--- | :---: |
| `roygbv` | `11` |
| `vbgyor` | `30` |
| `vvvvvv` | `35` |

</details>

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `3604`

---

## 🌟 Part Two: Maximizing the Distance

### 🎯 Goal
Some keyboard keys are broken, so you can only **rearrange** the existing instructions. At every step, greedily choose the remaining instruction that moves the robot the **furthest** (distance `6` first, then `5`, `4`, ...). Find the maximum possible distance starting from **red (`r`)**.

### 🧪 Example (`rybryb` ➔ `rrbbyy`)

1. Start at 🔴 `r`. Available: `r` (dist 6), `y` (dist 2), `b` (dist 4) ➔ pick **`r`** (`+6`)
2. At 🔴 `r`. Available: `r` (dist 6), `y` (dist 2), `b` (dist 4) ➔ pick **`r`** (`+6`)
3. At 🔴 `r`. Available: `y` (dist 2), `b` (dist 4) ➔ pick **`b`** (`+4`)
4. At 🔵 `b`. Available: `b` (dist 6), `y` (dist 4) ➔ pick **`b`** (`+6`)
5. At 🔵 `b`. Available: `y` (dist 4) ➔ pick **`y`** (`+4`)
6. At 🟡 `y`. Available: `y` (dist 6) ➔ pick **`y`** (`+6`)

$$\text{Total Distance} = 6 + 6 + 4 + 6 + 4 + 6 = \mathbf{32}$$

<details>
<summary>📌 More Part 2 Examples</summary>

| Original Program | Rearranged | Total Distance |
| :--- | :--- | :---: |
| `vrvbvg` | `rvvvbg` | `33` |
| `groovyyoyo` | — | `55` |
| `roygbvroygbvroygbv` | — | `103` |

</details>

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `5965`

---

## 💡 Solution Approach (`main.py`)

- **`distance(s)` (Part 1):** Prepends `'r'` (`COLORS[0]`) to the input and iterates over adjacent pairs with `itertools.pairwise`, summing `6` when `a == b` or `(LOOKUP[b] - LOOKUP[a]) % 6` otherwise.
- **`max_distance(s)` (Part 2):** Counts instruction frequencies with `collections.Counter`. Since moving to the same color always yields the maximum step (`6`), it consumes all `'r'` instructions first (`f['r'] * 6`), then visits remaining colors in reverse cycle order (`v` ➔ `b` ➔ `g` ➔ `y` ➔ `o`), adding the step to enter that color plus `(count - 1) * 6` for its remaining repeats.

---

## 📊 Results Overview

| Part | Description | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Total distance of original program | `3604` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Max distance after greedy rearrangement | `5965` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
