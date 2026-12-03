def matrix_rotate(matrix):
    n=len(matrix)
    for i in range(n-1):
        for j in range(i+1,n):
            # Transpose of matrix
            matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
    for i in range(n):
        # Reverse of row
        matrix[i].reverse()
    return matrix
matrix=[[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
print("Before Rotation")
print(matrix)
print("After Rotation")
print(matrix_rotate(matrix))