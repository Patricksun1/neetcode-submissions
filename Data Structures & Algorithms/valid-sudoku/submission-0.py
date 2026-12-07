class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowSeen = defaultdict(list)
        colSeen = defaultdict(list)
        squareSeen = [[[] for _ in range(3)] for _ in range(3)]

        

        for r,row in enumerate(board):
            for c, cell in enumerate(row):
                if cell == ".":
                    continue
                
                box = squareSeen[r // 3][c // 3]
                if cell in rowSeen[r] or cell in colSeen[c] or cell in box:
                    return False

                rowSeen[r].append(cell)
                colSeen[c].append(cell)
                box.append(cell)
            
        return True


