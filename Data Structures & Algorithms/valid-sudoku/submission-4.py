class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = set()
        rows = set()
        boxes = set()
        
        for i in range(9):
            for j in range(9):
                num = board[i][j]
                if num == '.':
                    continue


                box = (i//3) * 3 + j//3

                if (num, i) in rows:
                    return False
                if (num, j) in cols:
                    return False
                if (num, box) in boxes:
                    return False
                
                rows.add((num, i))
                cols.add((num, j))
                boxes.add((num, box))
        
        return True

