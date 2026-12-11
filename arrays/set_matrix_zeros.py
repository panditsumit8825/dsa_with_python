# Better Solution
# def matrix_zeros(matrix):
#     n=len(matrix)
#     m=len(matrix[0])
#     col=[0]*m
#     row=[0]*n
#     for i in range(n):
#         for j in range(m):
#             if(matrix[i][j]==0):
#                 row[i]=1
#                 col[j]=1
#     for i in range(n):
#         for j in range(m):
#             if(row[i] or col[j]):
#                 matrix[i][j]=0
#     return matrix
# matrix=[[1,1,1,1],[1,0,0,1],[1,1,0,1],[1,1,1,1]]
# print(matrix)
# print(matrix_zeros(matrix))
# print(n)
# print(m)

# Optimal Solution
def set_matrix_zeros(matrix):
    n = len(matrix)
    m = len(matrix[0])
    col0 = 1
    # Step 1: Mark the first row and first column
    for i in range(n):
        for j in range(m):
            if matrix[i][j] == 0:
                # mark ith row
                matrix[i][0] = 0
                # mark jth column
                if j != 0:
                    matrix[0][j] = 0
                else:
                    col0 = 0
    # Step 2: Zero out inner cells based on markers
    for i in range(1, n):
        for j in range(1, m):
            if matrix[i][j] != 0:
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
    # Step 3: Zero out the first row and first column if needed
    if matrix[0][0] == 0:
        for j in range(m):
            matrix[0][j] = 0
    if col0 == 0:
        for i in range(n):
            matrix[i][0] = 0
    return matrix
matrix=[[1, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 1, 1],[1,1,0,0,0]]
print(matrix)
print(set_matrix_zeros(matrix))