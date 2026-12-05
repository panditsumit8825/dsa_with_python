# Brute Force Approach
def two_sum(arr,target):
    n=len(arr)
    for i in range(n):
        for j in range(1,n):
            if(arr[i]+arr[j]==target):
                return (i,j)
            # else:
            #     print("Element not Exist")
arr=[1,3,5,-7,6,-3]
target=0
print(two_sum(arr,target))