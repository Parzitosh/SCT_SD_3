# 🎲 SCT_SD_3 — Task 03: Sudoku Solver (GUI)

A GUI-based Sudoku solver built with **Python** and **Tkinter**.  
This project was completed as **Task 03** for my **Software Development Internship** at **SkillCraft Technologies**.

---

## 🔎 Project Overview
This application accepts a 9×9 Sudoku grid (user-entered or loaded example), validates the input for obvious conflicts, and solves the puzzle automatically using a **recursive backtracking** algorithm. The GUI highlights cells filled by the solver and provides convenient controls for loading examples, clearing the grid, and copying the solution.

---

## ✅ Features
- User-friendly **Tkinter GUI** (dark-themed styling using `ttk.Style`).
- Accepts digits `1–9` or blank cells for empty positions.
- Validates input so only single digits `1–9` are allowed in each cell.
- **Backtracking solver** to find a correct solution (if one exists).
- Highlights solver-filled cells with a distinct style.
- Buttons for:
  - **Solve Puzzle** — attempt to solve the current grid
  - **Load Example** — populate a sample puzzle
  - **Clear** — reset the grid
  - **Copy** — copy the current grid/solution to clipboard
- Status messages and popups to guide the user.

---

## 🧠 Algorithm (Short)
The solver uses a classic **backtracking** approach:
1. Find an empty cell (scanned row-wise).
2. Try numbers `1` through `9` in that cell.
3. For each candidate, check row, column, and 3×3 box validity.
4. If valid, place the number and recursively try to solve the rest of the board.
5. If the recursion fails, reset the cell (backtrack) and try the next number.
6. If no candidate works, return `False` (unsolvable with current partial assignment).

This method is straightforward and effective for standard Sudoku puzzles.

---

## 🛠️ Installation & Usage

**Prerequisites**
- Python 3.x (Tkinter is included with standard Python distributions on Windows/macOS/Linux).

**Clone the repo**
```bash
git clone https://github.com/YourUsername/SCT_SD_3.git
cd SCT_SD_3
