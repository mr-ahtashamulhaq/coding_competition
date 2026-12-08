# 🔐 Day 8: Word Pass 🏔️

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-08-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** At a mountain pass leading to an underground neutrino collector ⚛️, the facility warden requires an anticryptographically generated password. Starting from a short seed string and parameters in [`input.txt`](./input.txt), you must extend the string step by step and extract the password!

---

## 🧬 String Extension Algorithm

Starting from the initial `seed` string, on each step $N = 1, 2, 3, \dots$:
- Take the **$N$ letters** starting at the **$N$-th letter** (1-indexed) of the current string.
- **Reverse** those $N$ letters and append them to the end of the string.

---

## ⭐ Part One: Find the Password

### 🎯 Goal
Extend the seed until it is long enough, then read `Password length` letters starting at the `Password start` position (1-indexed).

### 🧪 Example
`Seed: abcde` | `Password start: 60` | `Password length: 8`

<details>
<summary>📌 Step-by-Step Extension (Steps 1–11)</summary>

| Step $N$ | Copied Slice ($N$ chars from pos $N$) | Reversed Appended | Resulting String |
| :---: | :--- | :--- | :--- |
| `1` | `a` | `a` | `abcdea` |
| `2` | `bc` | `cb` | `abcdeacb` |
| `3` | `cde` | `edc` | `abcdeacbedc` |
| `4` | `deac` | `caed` | `abcdeacbedccaed` |
| `5` | `eacbe` | `ebcae` | `abcdeacbedccaedebcae` |
| `6` | `acbedc` | `cdebca` | `abcdeacbedccaedebcaecdebca` |
| `7` | `cbedcca` | `accdebc` | `abcdeacbedccaedebcaecdebcaaccdebc` |
| `8` | `bedccaed` | `deaccdeb` | `abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb` |
| `9` | `edccaedeb` | `bedeaccde` | `abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde` |
| `10` | `dccaedebca` | `acbedeaccd` | `abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd` |
| `11` | `ccaedebcaec` | `ceacbedeacc` | `abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc` |

</details>

Reading **8 letters** starting at the **60th** position gives **`dceacbed`**.

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `mdjtkvmdqwdjwvmd`

---

## 🌟 Part Two: Massive Offset (`+ 10¹⁴`)

### 🎯 Goal
The security protocol was updated: add **`100000000000000`** ($10^{14}$) to `Password start` and find the new password.

### 🧪 Example
For the same sample (`Seed: abcde`, `Password start: 60`, `Password length: 8`), looking at the 8 letters starting at position `100000000000060` yields **`edebcaac`**.

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `wtkvvwjdqwtkdmvw`

---

## 💡 Solution Approach (`main.py`)

Building a $10^{14}$-character string in memory is impossible, so [`main.py`](./main.py) **backtraces** each target index directly to the original `seed`:

1. **Triangular Step Sizes:** Step $k$ appends $k$ characters, so after $k - 1$ steps the string has grown by $\frac{k(k-1)}{2}$ characters beyond `len(seed)`.
2. **Locate the Step (`backtrace`):** For a 0-based index `idx >= seed_len`, solve for the step $s$ whose appended block contains `idx` using `offset = 2 * (idx - seed_len)` and finding `step` such that `step * (step + 1) > offset`.
3. **Reflect Index:** Map `idx` back to the source position it was reversed from:
   $$\text{idx} \leftarrow (2s - 2) - \left(\text{idx} - \left(\text{seed\_len} + \frac{s(s-1)}{2}\right)\right)$$
4. **Repeat Until in Seed:** Continue jumping backward until `idx < seed_len`, then return `seed[idx]`.

---

## 📊 Results Overview

| Part | Password Start | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Original `start` | `mdjtkvmdqwdjwvmd` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | `start + 100000000000000` | `wtkvvwjdqwtkdmvw` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
