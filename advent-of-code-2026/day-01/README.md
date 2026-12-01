# 🎄 Day 1: Dusty Shed 🚂

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-01-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** Bad weather has grounded the North Pole planes, leaving the Elves low on supplies for Christmas. Inside a dusty old shed, you discover a giant **Christmas train** 🚂 that can reach nearby supply facilities by **December 12th**. Before departing, the Elves need to locate six missing item types from crates labeled only by numeric IDs.

---

## 📦 Puzzle Summary

You are given a list of container ID numbers (`input.txt`). Since the inventory records are lost, you must identify the target item IDs based on **how frequently they appear** in the list.

---

## ⭐ Part One: Most Common IDs

### 🎯 Goal
Find the **three most common IDs** (for *contraptions, gizmos, and apparatuses*) and **multiply them together**.

### 🧪 Example
Given the sample list:
```text
57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76
```

| Rank | ID | Frequency | Selected? |
| :---: | :---: | :---: | :---: |
| 🥇 1 | `57` | 6 | ✅ |
| 🥈 2 | `43` | 5 | ✅ |
| 🥉 3 | `76` | 4 | ✅ |
| 4 | `78` | 3 | — |
| 5 | `45` | 2 | — |
| 6 | `55` | 1 | — |

$$\text{Result} = 76 \times 57 \times 43 = \mathbf{186276}$$

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `183804900`

---

## 🌟 Part Two: Least Common IDs

### 🎯 Goal
Find the **three least common IDs** (for *thingamabobs, thingamajigs, and screws*) and **multiply them together**.

### 🧪 Example
Using the same frequency table from Part One:

| Rank | ID | Frequency | Selected? |
| :---: | :---: | :---: | :---: |
| 1 | `55` | 1 | ✅ |
| 2 | `45` | 2 | ✅ |
| 3 | `78` | 3 | ✅ |

$$\text{Result} = 45 \times 78 \times 55 = \mathbf{193050}$$

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `205555632`

---

## 💡 Solution Approach (`main.py`)

1. **Parse Input:** Read all integer IDs line-by-line from [`input.txt`](./input.txt).
2. **Count Frequencies:** Build `(count, id)` pairs for every unique ID in the input.
3. **Sort & Multiply:**
   - **Part 1:** Sort in descending order (`reverse=True`), take the top 3 IDs, and multiply them.
   - **Part 2:** Sort in ascending order (`reverse=False`), take the bottom 3 IDs, and multiply them.

---

## 📊 Results Overview

| Part | Target | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Product of 3 **most** common IDs | `183804900` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Product of 3 **least** common IDs | `205555632` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
