# Brute Force Approach
# def two_sum(arr,target):
#     n=len(arr)
#     for i in range(n):
#         for j in range(1,n):
#             if(arr[i]+arr[j]==target):
#                 return (i,j)
# arr=[1,3,5,-7,6,-3]
# target=0
# print(two_sum(arr,target))

# Optimal solution for variety two by using Hashing
# variety->1 is print only YES or NO if element sum == target
# variety ->2 is print index if element sum == target
# def two_sum1(arr,taregt):
#     n =len(arr)
#     mpp={} #hashmap function to store element
#     for i in range(n):  
#         a=arr[i]
#         more=target-a
#         # check if the element exist in hashmap
#         if more in mpp:
#             return [mpp[more],i]
#         mpp[a]=i
#     return "No"
# arr=[2,6,5,8,11]
# target=14
# print(two_sum1(arr,target))

# Better Solution for variety 1 by using two pointer
def two_sum2(arr,target):
    n=len(arr)
    left,right=0,n-1
    arr.sort()
    while(left<right):
        current_sum=arr[left]+arr[right]
        if(current_sum==target):
            return "YES"
        elif(current_sum<target):
            left+=1
        else:
            right-=1
    return "NO"
arr=[2,6,5,8,11,15,98,16,91,13,25,37]
target=14
print(two_sum2(arr,target))