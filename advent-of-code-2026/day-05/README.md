# 🏭 Day 5: Rhythmic Factory 🎛️

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Day](https://img.shields.io/badge/Day-05-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐⭐_2%2F2-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Story Context:** Beyond the mountain pass lies a bustling manufacturing facility where the Elves are loading tanks of magic smoke 💨 onto the train. Nearby, a group of Elves is baffled by a **"fancy microwave"** ⏱️ whose screen starts at `0` and features bizarre ergonomic buttons. They need to know every cook-time number they can reach!

---

## 🎛️ Fancy Microwave Buttons

| Button | Effect on Displayed Value `x` | Example |
| :---: | :--- | :--- |
| `[A]` | Append digits `A` (replaces `0` with `A`) | `0` ➔ `3` ➔ `33` (with `[3]`) |
| `[*A]` | Multiply `x` by `A` | `123` ➔ `1353` (with `[*11]`) |
| `[/A]` | Integer divide `x` by `A` (round down) | `118` ➔ `16` ➔ `2` (with `[/7]`) |
| `[A->B]` | Replace all occurrences of `A` with `B` | `101` ➔ `808` (with `[1->8]`) |
| `[oct]` | Convert `x` to its **octal** digits | `123` ➔ `173` ➔ `255` |
| `[bksp]` | Remove the rightmost digit (`0` if 1 digit) | `26` ➔ `2` ➔ `0` |

---

## ⭐ Part One: At Most Three Presses

### 🎯 Goal
Starting from `0`, find the **sum of all distinct numbers** reachable using **at most 3 button presses** from the buttons in [`input.txt`](./input.txt).

### 🧪 Example
With buttons `[9] [*9] [/2] [1->9] [oct] [bksp]`:

<details>
<summary>📌 22 Reachable Numbers in ≤ 3 Presses (Sum = 4268)</summary>

| Value | Example Sequence | Value | Example Sequence |
| :---: | :--- | :---: | :--- |
| `0` | *(none)* | `49` | `[9][9][/2]` |
| `1` | `[9][oct][bksp]` | `81` | `[9][*9]` |
| `2` | `[9][/2][/2]` | `89` | `[9][*9][1->9]` |
| `4` | `[9][/2]` | `99` | `[9][9]` |
| `5` | `[9][oct][/2]` | `119` | `[9][oct][9]` |
| `8` | `[9][*9][bksp]` | `121` | `[9][*9][oct]` |
| `9` | `[9]` | `143` | `[9][9][oct]` |
| `11` | `[9][oct]` | `729` | `[9][*9][*9]` |
| `13` | `[9][oct][oct]` | `819` | `[9][*9][9]` |
| `36` | `[9][/2][*9]` | `891` | `[9][9][*9]` |
| `40` | `[9][*9][/2]` | `999` | `[9][9][9]` |

</details>

### ✅ Answer
> [!TIP]
> **Part 1 Answer:** `17661`

---

## 🌟 Part Two: Any Number of Presses (4-Digit Limit)

### 🎯 Goal
The microwave screen can display **at most 4 digits** (`0` to `9999`). Any button press that would exceed `9999` does nothing. Find the **sum of every distinct number** reachable in **any number of button presses**.

### 🧪 Example
For the same sample buttons `[9] [*9] [/2] [1->9] [oct] [bksp]`, the sum of all reachable numbers up to 4 digits is **`35332647`**.

### ✅ Answer
> [!TIP]
> **Part 2 Answer:** `42533537`

---

## 💡 Solution Approach (`main.py`)

1. **Button Factory (`create_button`):** Uses Python `match`/`case` to compile each button label into a callable `lambda current: ...` transformation.
2. **Breadth-First Search (BFS):**
   - Tracks `results` (all visited values) and `next` (a list of sets, where `next[i]` holds numbers first reached in exactly `i` presses).
   - Expands each layer by applying every button to every value in `next[i]`, filtering to `<= 9999` and subtracting `results`, until no new numbers are discovered.
3. **Summing Layers:**
   - **Part 1:** Sums `next[1:4]` (presses `1`, `2`, `3`; `0` contributes `0` to the sum).
   - **Part 2:** Sums all layers in `next`.

---

## 📊 Results Overview

| Part | Description | Answer | Status |
| :---: | :--- | :---: | :---: |
| ⭐ **Part 1** | Sum of distinct numbers in ≤ 3 presses | `17661` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |
| 🌟 **Part 2** | Sum of all reachable numbers (≤ 9999) | `42533537` | ![Solved](https://img.shields.io/badge/Solved-2ea44f?style=flat-square) |

---

## 🚀 Running the Code

```bash
python main.py
```
