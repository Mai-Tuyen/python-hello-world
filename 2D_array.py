"""
Ma trận (mảng 2 chiều):
[1,2,3]
[4,5,6]
[7,8,9]
"""
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

# print(matrix[1][1])
for row in matrix:
    for col in row:
        print(col, end=" ")
