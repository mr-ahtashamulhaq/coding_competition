# 🛫 Day 6: Obscured Airfield 💡

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-06-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** Through thick storm fog 🌫️, you reach the airfield control tower where the Elves are loading pixie dust ✨ onto the train. Meanwhile, the airfield staff are installing a brand-new **square grid of lights** 💡, but all the wires are tangled up. You have an instruction manual ([`input.txt`](./input.txt)) listing undirected wire connections between orthogonally adjacent lights.

---

## ⭐ Part One: Find the Middle Light

### 🎯 Goal
Untangle the square $n \times n$ grid of wired lights and determine the **ID of the light in the exact center** of the grid.

### 🧪 Example
Given the connections:
```text
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```
They unfold into a $3 \times 3$ grid:
```text
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
```
The light in the exact middle is **`6`**.

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `596`

---

## 🌟 Part Two: Orient the Grid & Locate Light `2026`

### 🎯 Goal
The grid can be flipped and rotated in 8 ways (all dihedral symmetries of a square). Using three known anchor lights:

| Light ID | Target Coordinates `(x, y)` |
| :---: | :---: |
| `1` | `(47, 30)` |
| `2` | `(29, 59)` |
| `3` | `(56, 35)` |

Orient and translate the grid to match those anchors, then find the coordinates of light **`2026`**.

### 🧪 Example
In the $3 \times 3$ example above, placing `1` at `(11, 20)`, `2` at `(10, 22)`, and `3` at `(12, 20)` puts light `7` at **`12,22`**.

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `46,58`

---

## 💡 Solution Approach (`main.py`)

1. **Build Undirected Graph (`parse`):** Parse each `a-b,c,...` line into an adjacency dictionary.
2. **Identify Corners (`corners`):** In an $n \times n$ grid, the 4 corners are the only nodes with **degree 2** (`len(ns) == 2`).
3. **Part 1 (`part1`):** Run `bfs_dist` from all 4 corners. The center light is the unique node at distance $n - 1$ from **every** corner.
4. **Part 2 (`assign_coords` & `world_coords`):**
   - Pick one corner as local `(0, 0)` and the two adjacent corners at distance $n - 1$ as `(n - 1, 0)` and `(0, n - 1)`.
   - Compute every light's local `(x, y)` coordinate from its BFS distances to those three corners:
     $$x = \frac{\text{dist}(\text{origin}) - \text{dist}(x\text{-axis}) + n - 1}{2}, \quad y = \frac{\text{dist}(\text{origin}) - \text{dist}(y\text{-axis}) + n - 1}{2}$$
   - Try all **8 rotations/reflections** in `TRANSFORMS`, translate so light `1` lands on its target, and check which transform aligns lights `2` and `3`. Read off light `2026`'s world coordinates.

---

## 📊 Results Overview

| Part | Description | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | ID of the center light in the grid | `596` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Coordinates of light `2026` after alignment | `46,58` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
