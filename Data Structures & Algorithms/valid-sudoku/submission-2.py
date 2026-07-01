from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_counts = defaultdict(int)
        square_count_1 = defaultdict(int)
        square_count_2 = defaultdict(int)
        square_count_3 = defaultdict(int)
        col_counts_lst = [defaultdict(int) for x in range(9)]
        dv = dh = 0

        been_three_rows = 0

        for row in board:
            for i in row:
                if i == '.':
                    dh += 1
                    continue

                row_counts[i] += 1
                col_counts_lst[dh][i] += 1
                
                if dh < 3:
                    square_count_1[i] += 1
                elif dh < 6:
                    square_count_2[i] += 1
                else:
                    square_count_3[i] += 1

                dh += 1

            for x in range(1,10):
                if row_counts[str(x)] > 1:
                    return False
                    
            row_counts.clear()

            dh = 0
            dv += 1
            been_three_rows += 1

            if been_three_rows == 3:
                print("square_count_1:", dict(square_count_1))
                print("square_count_2:", dict(square_count_2))
                print("square_count_3:", dict(square_count_3))
                for x in range(1,10):
                    if square_count_1[str(x)] > 1:
                        return False
                    if square_count_2[str(x)] > 1:
                        return False
                    if square_count_3[str(x)] > 1:
                        return False
                square_count_1.clear()
                square_count_2.clear()
                square_count_3.clear()
                been_three_rows = 0
           
        for col in col_counts_lst:
            for x in range(1,10):
                if col[str(x)] > 1:
                    return False

        for lst in col_counts_lst:
            print(dict(lst))
        return True