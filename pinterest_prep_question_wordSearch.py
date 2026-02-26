from typing import List, Set, Tuple

def wordSearch(word: str, board: List[List[str]]) -> bool:
    m, n = len(board), len(board[0])

    def dfs(r, c, target, visit: Set[Tuple[int,int]]):
        if target == len(word):
            return True

        if r < 0 or r >= m or c < 0 or c >= n or board[r][c] != word[target] or (r,c) in visit:
            return False
        
        visit.add((r,c))

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for dr, dc in directions:
            nr = dr + r
            nc = dc + c
            if dfs(nr, nc, target+1, visit):
                return True
        visit.remove((r, c)) # back-tracking
            
        return False

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0, set()):
                return True
    return False


tests = [
    # ===== BASIC =====
    ("ABCCED",
     [["A","B","C","E"],
      ["S","F","C","S"],
      ["A","D","E","E"]],
     True),

    ("SEE",
     [["A","B","C","E"],
      ["S","F","C","S"],
      ["A","D","E","E"]],
     True),

    ("ABCB",
     [["A","B","C","E"],
      ["S","F","C","S"],
      ["A","D","E","E"]],
     False),

    # ===== SINGLE CELL =====
    ("A", [["A"]], True),
    ("B", [["A"]], False),

    # ===== WORD LONGER THAN CELLS =====
    ("ABCDE", [["A","B"],["C","D"]], False),

    # ===== REUSE CELL NOT ALLOWED =====
    ("AAA", [["A","A"]], False),
    ("ABA", [["A","B"]], False),

    # ===== MULTIPLE PATH OPTIONS =====
    ("AAB",
     [["C","A","A"],
      ["A","A","A"],
      ["B","C","D"]],
     True),

    # ===== BACKTRACKING REQUIRED =====
    ("ABCESEEEFS",
     [["A","B","C","E"],
      ["S","F","E","S"],
      ["A","D","E","E"]],
     True),

    # ===== REPEATED LETTER TRAP =====
    ("AAAAAAAA",
     [["A","A","A"],
      ["A","A","A"],
      ["A","A","A"]],
     True),

    ("AAAAAAAAAAB",
     [["A","A","A"],
      ["A","A","A"],
      ["A","A","A"]],
     False),

    # ===== PATH BLOCKED BY WRONG ORDER =====
    ("ABCD",
     [["A","B"],
      ["D","C"]],
     True),

    # ===== BORDER WALK =====
    ("ABCDE",
     [["A","B","C","D","E"]],
     True),

    ("EDCBA",
     [["A","B","C","D","E"]],
     True),

    # ===== LARGE GRID PATH =====
    ("CATDOG",
     [["C","A","T","D"],
      ["X","X","O","G"],
      ["Y","Z","O","O"]],
     False),

    # ===== DIAGONAL NOT ALLOWED =====
    ("AC",
     [["A","X"],
      ["X","C"]],
     False),

    # ===== MANY STARTING POINTS =====
    ("CAR",
     [["C","A","R"],
      ["C","A","R"],
      ["C","A","R"]],
     True),

    # ===== COMPLEX BACKTRACK =====
    ("BAAAAB",
     [["B","A","A"],
      ["A","A","A"],
      ["A","A","B"]],
     False),
]

for word, board, expected in tests:
    result = wordSearch(word, [row[:] for row in board])
    print(f"{word:12} -> {result}   {'✓' if result == expected else '✗'}")
