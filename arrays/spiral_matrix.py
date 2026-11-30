# matrix=[[1,2,3],[4,5,6],[7,8,9]]
matrix=[[1, 2, 3, 4], [5, 6, 7, 8],[11,12,13,14],[16,17,18,19]]
# size of rows
n=len(matrix)
# size of column
m=len(matrix[0])
# Print way :- right->bottom->left->top
left=0
right=m-1
bottom=n-1
top=0
ans=[]
while(top<=bottom and left<=right):
    # Right
    for i in range(left,right+1):
        ans.append(matrix[top][i])
    top+=1
    # Bottom
    for i in range(top,bottom+1):
        ans.append(matrix[i][right])
    right-=1
    # Left
    if(top<=bottom):
        for i in range(right,left-1,-1):
            ans.append(matrix[bottom][i])
        bottom-=1
    # Top
    if(left<=right):
        for i in range(bottom,top-1,-1):
            ans.append(matrix[i][left])
        left+=1
print(ans)