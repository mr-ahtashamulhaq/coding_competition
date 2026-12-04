# ⚓ Day 4: Perilous Pier 🚢

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-04-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** The train rolls into the top-secret North Pole container port 🚢, where the Elves are hunting for a shipment of parabolas. Storm damage has made the shipping container barcodes partially illegible (`?`), and the barcode printer charges **per instruction**—repeating whatever short color sequence you give it until the barcode's length is reached.

---

## 🎨 Barcode Legend

| Symbol | Meaning |
| :---: | :--- |
| 🔴 `r` 🟠 `o` 🟡 `y` 🟢 `g` 🔵 `b` 🟣 `v` | Known barcode colors |
| ❓ `?` | Damaged / illegible position (can be matched by any color) |

---

## ⭐ Part One: Individual Barcodes

### 🎯 Goal
For each barcode line in [`input.txt`](./input.txt), find the **minimum number of repeating instructions** needed to reproduce all known colors at their exact positions, and sum the totals across all barcodes.

### 🧪 Example

| Barcode | Shortest Instruction | Length |
| :--- | :--- | :---: |
| `rgbrgbrgbr` | `rgb` | `3` |
| `?rv` | `vr` | `2` |
| `o??v???y` | `ovyvo` | `5` |
| `??bg?v??` | `bvbg` | `4` |
| `??b?????` | `b` | `1` |
| `???` | `r` *(any 1 color)* | `1` |

$$\text{Total Instructions} = 3 + 2 + 5 + 4 + 1 + 1 = \mathbf{16}$$

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `7862`

---

## 🌟 Part Two: One Giant Barcode

### 🎯 Goal
Plot twist! The input wasn't a list of separate barcodes—it was **one single giant barcode** split by accidental newlines. Concatenate all lines into a single string (removing newlines) and find the **fewest instructions** needed to reprint it.

### 🧪 Example

Concatenating the sample lines produces:
```text
rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
```
This requires a minimum of **`16`** instructions (such as `rrovbrgogryybvro`).

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `1749`

---

## 💡 Solution Approach (`main.py`)

A repeating pattern of length $L$ can generate a barcode if and only if **no two different known colors appear at the same position modulo $L$**:

1. **Index Known Positions:** Store `{idx: color}` for every non-`?` character.
2. **Test Candidate Periods ($L = 1, 2, 3, \dots$):**
   - For each distinct color, collect the set of `idx % L` remainders where it appears.
   - If any two color sets overlap (`holder_set & colr_sets[i]`), there is a conflict—increment `L` and retry.
   - The first `L` with zero conflicts is the minimum instruction length.
3. **Part 1 vs. Part 2:** Part 1 sums `L` for each line in `bars`; Part 2 joins all lines with `''.join(bars)` and finds `L` once.

---

## 📊 Results Overview

| Part | Description | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Sum of min instructions per barcode | `7862` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Min instructions for concatenated barcode | `1749` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
