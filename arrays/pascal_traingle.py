# TYPE-1
# FIND A NUMBER IF GIVEN ROWS AND COLUMN
# def NcR(n,r):
#     res=1
#     for i in range(r):
#         res=res*(n-i)
#         res=res//(i+1)
#     return res
# n=int(input("Enter a number n:"))
# r=int(input("Enter a number r:"))
# print(NcR(n-1,r-1))

# TYPE 2 
# PRINT THE ENTIRE ROW IF GIVEN N
# def NcR(n,r):
#     for i in range(r):
#         print(NcR(n-1,r-1))
# n=int(input("Enter a number n:"))
# r=int(input("Enter a number r:"))
# print(NcR(n-1,r-1))
# def NcR(n):
#     ans=1
#     print(ans,end=" ") # first element is always 1 (0-index)
#     for i in range(1,n):
#         ans=ans*(n-i) //i
#         # ans=ans//i
#         print(ans,end=" ")

# n=int(input("Enter a number n:"))
# NcR(n)

# TYPE-3
# PRINT ENTIRE PASCAL TRAINGLE
def pascalTriangleIII(n):
        ans = []
        for row in range(1, n + 1):
            val = 1
            ans_row = [1]
            for col in range(1, row):
                val = val * (row - col) // col
                ans_row.append(val)
            ans.append(ans_row)
        return ans
n=int(input("Enter a number :"))
print(pascalTriangleIII(n))