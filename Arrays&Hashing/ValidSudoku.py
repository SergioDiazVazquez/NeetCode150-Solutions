from collections import defaultdict
from typing import List
'''
1.Each row must contain the digits 1-9 without duplicates.
2.Each column must contain the digits 1-9 without duplicates.
3.Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without duplicates.
'''
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(list)
        columns = defaultdict(list)
        squares = defaultdict(list)
        i = 0
        while i < len(board):
            j = 0
            while j < len(board[i]):
                if board[i][j] != ".":
                    rows[i].append(board[i][j])
                    squares[(i // 3) * 3 + (j // 3)].append(board[i][j])
                if board[j][i] != ".":
                    columns[i].append(board[j][i])
                j += 1
            i += 1
        
        i = 0
        isValid = True
        while i < 9:
            # Check rows
            if len(rows[i]) == len(set(rows[i])):
                for n in rows[i]:
                    if int(n) > 9:
                        isValid = False
            else:
                isValid = False
            # Check columns
            if len(columns[i]) == len(set(columns[i])):
                for n in columns[i]:
                    if int(n) > 9:
                        isValid = False
            else:
                isValid = False
            # Check squares
            if len(squares[i]) == len(set(squares[i])):
                for n in squares[i]:
                    if int(n) > 9:
                        isValid = False
            else:
                isValid = False
            i += 1
        return isValid


        
