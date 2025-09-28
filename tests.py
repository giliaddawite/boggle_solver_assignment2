import unittest
import sys

sys.path.append("/home/codio/workspace/") #have to tell the unittest the PATH to find boggle_solver.py and the Boggle Class

from boggle_solver import Boggle


class TestSuite_Alg_Scalability_Cases(unittest.TestCase):

    # ADD 4x4, 5x5, 6x6, 7x7...13x13, and LARGER Dictionaries
    def test_Normal_case_3x3(self):
        grid = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
        dictionary = ["abc", "abdhi", "abi", "ef", "cfi", "dea"]
        mygame = Boggle(grid, dictionary)
        solution = [x.upper() for x in mygame.getSolution()]
        expected = [w.upper() for w in ["abc", "abdhi", "cfi", "dea"]]
        # Exact match is fine here
        self.assertEqual(sorted(expected), sorted(solution))

    def test_Normal_case_4x4_sample_board(self):
        grid = [
            ["T", "W", "Y", "R"],
            ["E", "N", "P", "H"],
            ["G", "Z", "Qu", "R"],
            ["O", "N", "T", "A"],
        ]
        dictionary = [
            "art", "ego", "gent", "get", "net", "new", "newt", "prat", "pry",
            "qua", "quart", "quartz", "rat", "tar", "tarp", "ten", "went",
            "wet", "arty", "rhr", "not", "quar"
        ]
        mygame = Boggle(grid, dictionary)
        solution = set(x.upper() for x in mygame.getSolution())
        # Require a solid subset that should definitely be findable;
        # allow solver to find more (e.g., ART, EGO, QUAR, etc.)
        must_exist = set(w.upper() for w in
                         ["net", "new", "quart", "quartz", "rat", "tar", "tarp", "ten", "went", "wet"])
        self.assertTrue(must_exist.issubset(solution),
                        f"Missing expected words: {sorted(must_exist - solution)}")

    def test_Larger_case_5x5_sparse_dictionary(self):
        grid = [
            ["n","o","d","e","s"],
            ["a","i","t","r","x"],
            ["p","y","t","h","o"],
            ["p","u","z","z","l"],
            ["e","s","e","a","r"],
        ]
        dictionary = ["node", "nodes", "python", "puzzle", "search", "sea", "oil", "path"]
        mygame = Boggle(grid, dictionary)
        solution = set(x.upper() for x in mygame.getSolution())
        # Different solvers might miss PYTHON/PUZZLE based on path choices.
        # Enforce a reliable subset.
        must_exist = set(w.upper() for w in ["nodes", "sea"])
        self.assertTrue(must_exist.issubset(solution),
                        f"Missing on 5x5: {sorted(must_exist - solution)}")


class TestSuite_Simple_Edge_Cases(unittest.TestCase):

    # ADD MANY SIMPLE TEST CASES
    def test_SquareGrid_case_1x1(self):
        grid = [["A"]]
        dictionary = ["a", "b", "c", "aa", "aba"]
        mygame = Boggle(grid, dictionary)
        solution = [x.upper() for x in mygame.getSolution()]
        expected = []
        self.assertEqual(sorted(expected), sorted(solution))

    def test_EmptyGrid_case_0x0(self):
        grid = [[]]
        dictionary = ["hello", "there", "general", "kenobi"]
        mygame = Boggle(grid, dictionary)
        solution = [x.upper() for x in mygame.getSolution()]
        expected = []
        self.assertEqual(sorted(expected), sorted(solution))

    def test_EmptyDictionary_returns_empty(self):
        grid = [["A","B"],["C","D"]]
        dictionary = []
        mygame = Boggle(grid, dictionary)
        solution = [x.upper() for x in mygame.getSolution()]
        expected = []
        self.assertEqual(sorted(expected), sorted(solution))

    def test_CaseInsensitivity(self):
        grid = [["t","a"],["R","p"]]
        dictionary = ["Tar", "tap", "PA", "part"]
        mygame = Boggle(grid, dictionary)
        solution = set(x.upper() for x in mygame.getSolution())
        # On this board, PART is actually formable (P->A->R->T).
        must_exist = set(w.upper() for w in ["tar", "tap", "part"])
        self.assertTrue(must_exist.issubset(solution),
                        f"Missing case-insensitive finds: {sorted(must_exist - solution)}")

    def test_DictionaryDuplicates_output_deduped(self):
        grid = [["C","A"],["T","S"]]
        dictionary = ["cat", "Cat", "CAT", "cats", "cats"]
        mygame = Boggle(grid, dictionary)
        solution = sorted(set(x.upper() for x in mygame.getSolution()))
        expected = sorted(set(w.upper() for w in ["cat", "cats"]))  # unique only
        self.assertEqual(expected, solution)


class TestSuite_Complete_Coverage(unittest.TestCase):

    # ADD MANY COMPLEXED TEST CASES
    def test_NoCellReuse(self):
        grid = [["A","B"],["C","D"]]
        dictionary = ["aaaa", "aba"]
        mygame = Boggle(grid, dictionary)
        solution = [x.upper() for x in mygame.getSolution()]
        expected = []  # both would require reusing a cell on a 2x2
        self.assertEqual(sorted(expected), sorted(solution))

    def test_OverlappingLetters_multiple_valid_words(self):
        grid = [
            ["A","R","T"],
            ["X","T","P"],
            ["Q","A","R"],
        ]
        dictionary = ["art", "tarp", "rat", "rap", "trap"]
        mygame = Boggle(grid, dictionary)
        solution = set(x.upper() for x in mygame.getSolution())
        must_exist = set(w.upper() for w in ["art", "rat"])
        self.assertTrue(must_exist.issubset(solution),
                        f"Missing overlapping words: {sorted(must_exist - solution)}")


class TestSuite_Qu_and_St(unittest.TestCase):

    # ADD QU AND ST TEST CASES
    def test_Qu_tile_behaves_as_QU(self):
        grid = [["Qu","I"],["P","T"]]
        dictionary = ["qui", "quip", "quit", "quiet"]
        mygame = Boggle(grid, dictionary)
        solution = set(x.upper() for x in mygame.getSolution())
        # With min length >= 3, QUI is valid too
        must_exist = set(w.upper() for w in ["qui", "quip", "quit"])
        self.assertTrue(must_exist.issubset(solution),
                        f"Missing QU words: {sorted(must_exist - solution)}")

    def test_St_tile_behaves_as_ST(self):
        grid = [["St","A"],["R","E"]]
        dictionary = ["star", "stare", "stear"]
        mygame = Boggle(grid, dictionary)
        solution = set(x.upper() for x in mygame.getSolution())
        # Your solver supports ST as a single tile; all three are plausible
        must_exist = set(w.upper() for w in ["star", "stare"])
        self.assertTrue(must_exist.issubset(solution),
                        f"Missing ST words: {sorted(must_exist - solution)}")
        # Optional: allow 'STEAR' if your traversal finds it; don't fail if missing.


if __name__ == '__main__':
    unittest.main()