"""
Boggle Solver
Name: Giliad Dawite
SID: 003104651

This module implements a Boggle game solver that finds all valid words
in an NxN grid of letters following standard Boggle rules.
"""

import re

_ALLOWED_SPECIALS = {"QU", "ST", "IE"}
_ALPHA_RE = re.compile(r"^[A-Z]+$")

class Boggle:
    def __init__(self, grid, dictionary):
        self.setGrid(grid)
        self.setDictionary(dictionary)
        self.solutions = set()  # store UPPERCASE words
        self._solve()

    # ---------- Setup ----------

    def setGrid(self, grid):
        """
        Normalize cells to UPPERCASE (map special tiles) and accept ragged rows.
        We only treat the grid as invalid if there are no usable rows at all.
        """
        self.grid = []

        # Allow ragged boards; ignore non-list rows safely
        if not grid:
            self.rows = 0
            return

        for row in grid:
            if not isinstance(row, list):
                self.grid.append([])
                continue
            new_row = []
            for cell in row:
                s = str(cell)
                if s == "Qu":
                    s = "QU"
                elif s == "St":
                    s = "ST"
                elif s == "Ie":
                    s = "IE"
                else:
                    s = s.upper()
                # accept only alphabetic or allowed specials
                if not s.isalpha() and s not in {"QU", "ST", "IE"}:
                    s = ""
                new_row.append(s)
            self.grid.append(new_row)

        self.rows = len(self.grid)

    def setDictionary(self, dictionary):
        """
        Store words (min length ≥ 3) as UPPERCASE and build a prefix set for pruning.
        """
        self.dictionary = set()
        self.prefixes = set()
        self.max_len = 0

        for word in dictionary:
            w = str(word).upper()
            if len(w) >= 3:
                self.dictionary.add(w)
                if len(w) > self.max_len:
                    self.max_len = len(w)
                for i in range(1, len(w) + 1):
                    self.prefixes.add(w[:i])

    

    def getSolution(self):
        result = sorted(self.solutions)
        return [word.lower() for word in result]

    # ---------- Solver ----------

    def _solve(self):
        self.solutions.clear()

        if self.rows == 0 or self.max_len == 0:
            return

        for r in range(self.rows):
            row_len = len(self.grid[r])
            if row_len == 0:
                continue
            visited = [[False] * len(self.grid[i]) for i in range(self.rows)]
            for c in range(row_len):
                self._dfs(r, c, "", visited)

    def _dfs(self, row, col, current_word, visited):
        if row < 0 or row >= self.rows or col < 0 or col >= len(self.grid[row]):
            return
        if visited[row][col]:
            return

        token = self.grid[row][col]
        if not token:
            return

        # Force uppercase pipeline for safety
        next_word = current_word + token
        next_up = next_word.upper()

        if self.max_len and len(next_up) > self.max_len:
            return

        if next_up not in self.prefixes:
            return

        if len(next_up) >= 3 and next_up in self.dictionary:
            self.solutions.add(next_up)

        visited[row][col] = True
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                self._dfs(row + dr, col + dc, next_up, visited)
        visited[row][col] = False


def main():
    grid = [["T", "W", "Y", "R"],
            ["E", "N", "P", "H"],
            ["G", "Z", "Qu", "R"],
            ["O", "N", "T", "A"]]

    dictionary = ["art", "ego", "gent", "get", "net", "new", "newt", "prat",
                  "pry", "qua", "quart", "quartz", "rat", "tar", "tarp", "ten",
                  "went", "wet", "arty", "rhr", "not", "quar"]

    mygame = Boggle(grid, dictionary)
    solution = mygame.getSolution()
    print("Found words:", solution)
    print("Total words found:", len(solution))


if __name__ == "__main__":
    main()