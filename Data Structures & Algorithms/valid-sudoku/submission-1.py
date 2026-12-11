class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowSeen = defaultdict(set)
        colSeen = defaultdict(set)
        squareSeen = [[[] for _ in range(3)] for _ in range(3)] 

        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                if cell == '.':
                    continue
                if cell in rowSeen[i] or cell in colSeen[j] or cell in squareSeen[i // 3][j // 3]:
                    return False
                rowSeen[i].add(cell)
                colSeen[j].add(cell)
                squareSeen[i // 3][j // 3].append(cell)

        
        return True

                



