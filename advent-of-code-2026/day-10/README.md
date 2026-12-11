# ❄️ Day 10: Icy Expanse 🤖

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-10-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** The train stops alongside a frozen lake where isolated groups of robots 🤖 harvest time crystals 💎. Before the crystals can be safely collected, every robot in each region must navigate to a shielded shelter (`S`) without touching any crystals (`#`).

---

## 🗺️ Map Legend

| Symbol | Meaning |
| :---: | :--- |
| `.` | ⬜ Path (walkable) |
| `#` | 💎 Time crystal (impassable wall) |
| `@` | 🤖 Robot starting position |
| `S` | 🛡️ Shielded shelter |

---

## ⭐ Part One: Individual Robot Instructions

### 🎯 Goal
For each region in [`input.txt`](./input.txt), find the **minimum total number of single-robot move instructions** (`U`, `D`, `L`, `R`) needed to place every robot into its own shelter, then **multiply** the region minimums together.

### 🧪 Example

<details>
<summary>📌 3 Sample Regions (Product = 48384)</summary>

| Region | Robots | Min Instructions | Example Path / Notes |
| :---: | :---: | :---: | :--- |
| **1** | `3` | `28` | `DDDDRRRR` (`8`) + `RRRRDDDD` (`8`) + `DDDDRRUURRDD` (`12`) |
| **2** | `4` | `36` | — |
| **3** | `3` | `48` | — |

$$\text{Product} = 28 \times 36 \times 48 = \mathbf{48384}$$

</details>

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `36480204800`

---

## 🌟 Part Two: Broadcast Mode

### 🎯 Goal
To reduce signal interference, every move instruction is **broadcast simultaneously to all robots** in a region! A robot moves in that direction if it isn't blocked by a crystal (`#`), and stays put otherwise (even if it is already in a shelter, it will still step out if able). Find the **minimum broadcast sequence length** per region to get all robots into shelters at the same time, and **multiply** the results together.

### 🧪 Example

| Region | Robots | Min Broadcast Length | Sample Sequence |
| :---: | :---: | :---: | :--- |
| **1** | `3` | `21` | `RRRRDLLLLDDDDRRUURRDD` |
| **2** | `4` | `16` | `DDRRRRDDLLDRDRRR` |
| **3** | `3` | `34` | `RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD` |

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `725529600`

---

## 💡 Solution Approach (`main.py`)

1. **Part 1 (`find_robot_instructions`):** Runs standard **BFS** in each region to find the shortest path from each robot `@` to its reachable shelter `S`, summing per region and multiplying across regions.
2. **Part 2 (`find_group_instructions` — A\* + Pairwise Heuristic):**
   - **Per-Robot Transition Graph (`build_robot_graph`):** Compresses each robot's reachable cells and 4-directional transitions (bumping into `#` stays in place) into compact integer IDs.
   - **Pairwise Reverse BFS (`pair_distances`):** For every pair of robots $(i, j)$, precomputes the exact minimum broadcast steps from any `(pos_i, pos_j)` to `(goal_i, goal_j)` via reverse BFS on the product graph.
   - **Admissible Heuristic A\*:** Searches the joint state tuple `(p_0, p_1, ...)` using a min-heap (`heapq`) with heuristic $h(\text{state}) = \max_{i < j} \text{dist}_{i,j}(\text{state}[i], \text{state}[j])$, pruning unreachable states (`h >= INF`) and guaranteeing the optimal broadcast length.

---

## 📊 Results Overview

| Part | Mode | Product of Region Minimums | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Individual robot instructions | `36480204800` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Simultaneous broadcast mode | `725529600` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
