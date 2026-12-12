# 🎅 Day 12: Unfathomable Workshop 🌀

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-12-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** The train finally arrives at Santa's workshop 🎅! To deliver all the collected supplies to the receiving department in the back, you must navigate a **space-warped, recursively expanded labyrinth** built from room templates ([`input.txt`](./input.txt)) starting from a single recursive deployment of **Room `T`**.

---

## 🧩 Room Deployment Modes

Each room type (case-sensitive single character) has two $5 \times 5$ grids:

| Mode | Contents | Purpose |
| :--- | :--- | :--- |
| **Recursive** | Room IDs (e.g., `T`, `t`, `9`, `2`) | Replaces each cell with an entire copy of that room |
| **Mundane** | Walls (`#`) & empty floor (`.`) | Final physical layout with **1 doorway** on each of its 4 outer walls (`N`, `W`, `S`, `E`) |

---

## ⭐ Part One: Shortest Path Across the Workshop

### 🎯 Goal
Start with a recursive deployment of **Room `T`**, perform **8 recursive expansions**, then deploy every resulting room in **mundane mode**. Find the **fewest orthogonal steps** from any empty space in the **leftmost column** (`W` entrance) to any empty space in the **rightmost column** (`E` exit).

### 📈 Expansion Scale (Example)

| Recursive Expansions | Room Grid | Final Tile Grid (`× 5`) | Shortest Path |
| :---: | :---: | :---: | :---: |
| `0` | $5 \times 5$ | $25 \times 25$ | `40` steps |
| `1` | $25 \times 25$ | $125 \times 125$ | — |
| `8` | $5^9 \times 5^9$ | $9{,}765{,}625 \times 9{,}765{,}625$ | `19472200` steps |

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `960252079582618`

---

## 🌟 Part Two: Delivering Christmas Magic

### 🎯 Goal
With every supply delivered—thunder, petrichor, neutrinos, magic smoke, pixie dust, quantum uncertainty, parabolas, $\pi$, and time crystals—all that's left is to reach the receiving department and celebrate! 🎄✨

### ✅ Status
> [!TIP]
> **Part 2:** Complete! *(Automatically unlocked upon solving Part 1 — 24/24 ⭐)*

---

## 💡 Solution Approach (`main.py`)

Materializing a $9{,}765{,}625 \times 9{,}765{,}625$ grid is impossible, so [`main.py`](./main.py) uses **memoized hierarchical graph contraction** (`summarize`):

1. **Base Case (`level = 0` — `Room.connects`):** Runs BFS inside each room's mundane grid to compute exact shortest-path distances between its 4 outer doorways (`N`, `W`, `S`, `E`).
2. **Recursive Contraction (`summarize(room_id, level)`):**
   - Recursively summarizes each child cell at `level - 1` (memoized by `(room_id, level)`).
   - Connects adjacent child boundaries (`E` ↔ `W` and `S` ↔ `N`) with edge weight `1`.
   - Runs **Dijkstra's algorithm** from each outer boundary opening (`to_outer`) to all other outer boundary openings of the current room, producing a compressed boundary-to-boundary distance table.
3. **Final Query (`part1`):** Evaluates `summarize("T", 9, rooms_by_id, {})` (initial `T` + 8 recursive expansions + mundane base) and returns the minimum distance between any `"W"` opening and any `"E"` opening.

---

## 📊 Results Overview

| Part | Description | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Fewest steps from `W` column to `E` column (8 expansions) | `960252079582618` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Final Christmas delivery complete | 🎄✨ | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
