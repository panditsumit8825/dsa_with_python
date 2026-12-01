# TYPE-1
# FIND A NUMBER IF GIVEN ROWS AND COLUMN
def NcR(n,r):
    res=1
    for i in range(r):
        res=res*(n-i)
        res=res//(i+1)
    return res
n=int(input("Enter a number n:"))
r=int(input("Enter a number r:"))
print(NcR(n-1,r-1))