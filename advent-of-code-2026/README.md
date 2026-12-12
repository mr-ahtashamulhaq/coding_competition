# 🎄 Advent of Code 2026 🚂

![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc00)
![Days](https://img.shields.io/badge/Days-12%2F12-d42426?style=for-the-badge)
![Stars](https://img.shields.io/badge/Stars-⭐_24%2F24-ffcc00?style=for-the-badge)
![Language](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> [!NOTE]
> **Expedition Summary:** With North Pole planes grounded by severe weather, the Elves fire up a giant **Christmas train** 🚂 to gather critical supplies—thunder, petrichor, neutrinos, magic smoke, pixie dust, quantum uncertainty, parabolas, $\pi$, and time crystals—and deliver them to Santa's workshop by **December 12th**. All **24/24 stars** ⭐⭐ collected!

---

## 📅 Puzzle Index & Solutions

| Day | Puzzle | Key Technique | Part 1 | Part 2 | Code | Stars |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| **01** | 🚂 [Dusty Shed](./day-01/README.md) | Frequency counting & sorting | `183804900` | `205555632` | [`main.py`](./day-01/main.py) | ⭐⭐ |
| **02** | ⚡ [Fulminating Farmland](./day-02/README.md) | Modular cycle & greedy ordering | `3604` | `5965` | [`main.py`](./day-02/main.py) | ⭐⭐ |
| **03** | 🌲 [Foggy Forest](./day-03/README.md) | Complex-plane 90° rotation geometry | `411` | `2730` | [`main.py`](./day-03/main.py) | ⭐⭐ |
| **04** | ⚓ [Perilous Pier](./day-04/README.md) | Modulo conflict period search | `7862` | `1749` | [`main.py`](./day-04/main.py) | ⭐⭐ |
| **05** | 🏭 [Rhythmic Factory](./day-05/README.md) | Layered BFS & `match`/`case` | `17661` | `42533537` | [`main.py`](./day-05/main.py) | ⭐⭐ |
| **06** | 🛫 [Obscured Airfield](./day-06/README.md) | Corner-distance BFS & dihedral transforms | `596` | `46,58` | [`main.py`](./day-06/main.py) | ⭐⭐ |
| **07** | 🌋 [Lava Flows](./day-07/README.md) | Z3 SMT linear constraint solver | `13156,13841` | `18726,13976` | [`main.py`](./day-07/main.py) | ⭐⭐ |
| **08** | 🔐 [Word Pass](./day-08/README.md) | Triangular-number index backtracing | `mdjtkvmdqwdjwvmd` | `wtkvvwjdqwtkdmvw` | [`main.py`](./day-08/main.py) | ⭐⭐ |
| **09** | 🍦 [Peaceful Parlor](./day-09/README.md) | Degree-2 propagation & Hamiltonian cycle | `8008943636` | `8781517763` | [`main.py`](./day-09/main.py) | ⭐⭐ |
| **10** | ❄️ [Icy Expanse](./day-10/README.md) | BFS & joint-state A\* with pairwise heuristic | `36480204800` | `725529600` | [`main.py`](./day-10/main.py) | ⭐⭐ |
| **11** | 📦 [Sprawling Warehouse](./day-11/README.md) | Forward sim & backward interval arithmetic | `114416610143` | `192157933204408` | [`main.py`](./day-11/main.py) | ⭐⭐ |
| **12** | 🎅 [Unfathomable Workshop](./day-12/README.md) | Memoized hierarchical graph contraction | `960252079582618` | 🎄 Complete | [`main.py`](./day-12/main.py) | ⭐⭐ |

---

## 📁 Repository Structure

```text
advent-of-code-2026/
├── README.md
├── day-01/
│   ├── input.txt
│   ├── main.py
│   └── README.md
├── day-02/
│   ├── input.txt
│   ├── main.py
│   └── README.md
...
└── day-12/
    ├── input.txt
    ├── main.py
    └── README.md
```

Each `day-XX/` folder contains:
- [`main.py`](./day-01/main.py) — Python solution for both parts
- [`input.txt`](./day-01/input.txt) — Puzzle input
- [`README.md`](./day-01/README.md) — Problem summary, examples, approach, and verified answers

---

## 🚀 Running a Solution

Navigate into any day's directory and run `main.py`:

```bash
cd day-01
python main.py
```

> [!TIP]
> **Dependency Note:** All days use the Python standard library except **Day 7**, which uses `z3-solver` (`pip install z3-solver`).
