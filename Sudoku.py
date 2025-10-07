# My Sudoku Solver Project!
# It was kinda tricky to get the backtracking part right, but the GUI was fun to build.
# - The Intern

import tkinter as tk
from tkinter import ttk, messagebox
import copy

# ----- Sudoku solver (backtracking) -----
# I found this backtracking algorithm online, it's pretty cool.

def find_empty(grid):
    # this function finds the next empty spot on the grid (marked with a 0)
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c # row, col
    return None

def is_valid(grid, row, col, num):
    # checks if a number is valid to be placed in a certain spot
    # 1. Check the row
    for c in range(9):
        if grid[row][c] == num:
            return False

    # 2. Check the column
    for r in range(9):
        if grid[r][col] == num:
            return False

    # 3. Check the 3x3 box
    # This part was tricky to figure out the math for the box start
    box_start_row = (row // 3) * 3
    box_start_col = (col // 3) * 3
    for r in range(box_start_row, box_start_row + 3):
        for c in range(box_start_col, box_start_col + 3):
            if grid[r][c] == num:
                return False
    
    # if we get here, the number is valid!
    return True

def solve_sudoku(grid):
    """
    This is the main recursive solver function.
    It modifies the grid in-place.
    """
    find = find_empty(grid)
    if not find:
        return True  # board is full, so we solved it!
    else:
        row, col = find

    # try numbers 1 through 9
    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num # place the number

            if solve_sudoku(grid):
                return True # move on to the next empty spot

            # if the rest of the puzzle can't be solved with this number,
            # we have to backtrack and reset it to 0.
            grid[row][col] = 0
            
    return False

# ----- GUI app -----
class SudokuApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sudoku Solver")
        self.resizable(False, False)

        # store the original puzzle to style it differently
        self.initial_grid = None

        self._setup_styles()
        self._create_widgets()

    def _setup_styles(self):
        # I learned how to use ttk.Style to make the app look much better!
        self.style = ttk.Style(self)
        self.style.theme_use('clam')

        # Colors
        BG_COLOR = "#1F2937"
        FRAME_COLOR = "#111827"
        TEXT_COLOR = "#FFFFFF"
        GIVEN_FG_COLOR = "#9CA3AF" # for original puzzle numbers
        SOLVED_FG_COLOR = "#60A5FA" # for solver's numbers
        ACCENT_COLOR = "#3B82F6"
        
        self.configure(background=BG_COLOR)
        
        # Style for the Entry widgets (the cells)
        self.style.configure("TEntry",
            fieldbackground=FRAME_COLOR,
            foreground=TEXT_COLOR,
            insertcolor=TEXT_COLOR, # this is the cursor
            font=("Segoe UI", 16, "bold"),
            borderwidth=0,
            justify="center"
        )
        # Special style for "given" numbers
        self.style.configure("Given.TEntry", foreground=GIVEN_FG_COLOR)
        # Special style for numbers the solver found
        self.style.configure("Solved.TEntry", foreground=SOLVED_FG_COLOR)
        
        # Style for buttons and labels
        self.style.configure("TLabel", background=BG_COLOR, foreground=TEXT_COLOR)
        self.style.configure("TButton", font=("Segoe UI", 10), background=ACCENT_COLOR, foreground=TEXT_COLOR)
        self.style.map("TButton", background=[("active", "#2563EB")])

    def _create_widgets(self):
        # A frame for the main 9x9 grid
        grid_frame = ttk.Frame(self, padding=5)
        grid_frame.grid(row=0, column=0, padx=10, pady=10)

        # Create 9x9 entry boxes
        self.entries = []
        # had to look up how to validate entry boxes, this vcmd thing is cool
        vcmd = (self.register(self._validate_entry), "%P")

        for r in range(9):
            row_entries = []
            for c in range(9):
                # Add extra padding to create the 3x3 box effect
                padx = (0, 5) if (c + 1) % 3 == 0 else (0, 0)
                pady = (0, 5) if (r + 1) % 3 == 0 else (0, 0)
                
                entry_box = ttk.Entry(grid_frame, width=3, validate="key", validatecommand=vcmd)
                entry_box.grid(row=r, column=c, padx=padx, pady=pady, ipady=8)
                row_entries.append(entry_box)
            self.entries.append(row_entries)

        # A frame to hold all the control buttons
        button_frame = ttk.Frame(self)
        button_frame.grid(row=1, column=0, pady=(0, 10), sticky="ew")
        button_frame.columnconfigure((0, 1, 2, 3), weight=1) # make buttons space out evenly

        # Create all the buttons
        ttk.Button(button_frame, text="Solve Puzzle", command=self.solve_handler).grid(row=0, column=0, padx=5, sticky="ew")
        ttk.Button(button_frame, text="Load Example", command=self.load_example).grid(row=0, column=1, padx=5, sticky="ew")
        ttk.Button(button_frame, text="Clear", command=self.clear_grid).grid(row=0, column=2, padx=5, sticky="ew")
        ttk.Button(button_frame, text="Copy", command=self.copy_solution).grid(row=0, column=3, padx=5, sticky="ew")

        # Status label at the bottom
        self.status_var = tk.StringVar(value="Enter a puzzle and click Solve!")
        status_label = ttk.Label(self, textvariable=self.status_var, font=("Segoe UI", 10))
        status_label.grid(row=2, column=0, pady=(0, 5))

    def _validate_entry(self, P):
        # This function makes sure users can only type a single digit from 1-9
        if P == "" or (len(P) == 1 and P in "123456789"):
            return True
        return False

    def read_grid(self):
        # reads the numbers from the GUI and puts them into a 2D list
        grid = []
        for r in range(9):
            row = []
            for c in range(9):
                val = self.entries[r][c].get().strip()
                if val == "":
                    row.append(0)
                else:
                    try:
                        row.append(int(val))
                    except ValueError:
                        # this should not happen because of the validator, but just in case
                        return None
            grid.append(row)
        return grid

    def write_grid(self, grid):
        # writes the numbers from a 2D list back into the GUI
        for r in range(9):
            for c in range(9):
                entry_box = self.entries[r][c]
                entry_box.delete(0, tk.END)
                val = grid[r][c]
                
                if val != 0:
                    entry_box.insert(0, str(val))
                    # Check if this number was part of the original puzzle
                    if self.initial_grid and self.initial_grid[r][c] != 0:
                        entry_box.config(style="Given.TEntry")
                    else:
                        entry_box.config(style="Solved.TEntry")
                else:
                    # Make sure empty cells have the default style
                    entry_box.config(style="TEntry")

    def solve_handler(self):
        # This is what happens when you click the "Solve" button
        grid = self.read_grid()
        if grid is None:
            messagebox.showerror("Invalid Input", "Please enter digits 1–9 only.")
            return

        # using a deepcopy so I don't mess up the original grid while solving
        self.initial_grid = copy.deepcopy(grid)
        
        # run the solver!
        if solve_sudoku(grid):
            self.write_grid(grid)
            self.status_var.set("Solved! ✅")
            messagebox.showinfo("Success", "The Sudoku puzzle has been solved!")
        else:
            self.status_var.set("This puzzle has no solution. ❌")
            messagebox.showerror("No Solution", "A solution could not be found for this puzzle.")

    def clear_grid(self):
        # clears all the entry boxes
        self.initial_grid = None
        for r in range(9):
            for c in range(9):
                self.entries[r][c].delete(0, tk.END)
                self.entries[r][c].config(style="TEntry") # reset style
        self.status_var.set("Grid cleared. Ready for a new puzzle.")

    def load_example(self):
        # loads a sample puzzle into the grid
        self.clear_grid() # clear first
        example_puzzle = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0], [6, 0, 0, 1, 9, 5, 0, 0, 0], [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3], [4, 0, 0, 8, 0, 3, 0, 0, 1], [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0], [0, 0, 0, 4, 1, 9, 0, 0, 5], [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        self.initial_grid = copy.deepcopy(example_puzzle)
        self.write_grid(example_puzzle)
        self.status_var.set("Example puzzle loaded.")

    def copy_solution(self):
        # A little utility to copy the solution as text
        grid = self.read_grid()
        if grid is None: return

        # Format with '.' for empty cells
        text_solution = "\n".join(" ".join(str(n) if n != 0 else "." for n in row) for row in grid)
        self.clipboard_clear()
        self.clipboard_append(text_solution)
        self.status_var.set("Solution copied to clipboard!")
        messagebox.showinfo("Copied", "The current grid has been copied to your clipboard.")

# this is how you run the app
if __name__ == "__main__":
    app = SudokuApp()
    app.mainloop()