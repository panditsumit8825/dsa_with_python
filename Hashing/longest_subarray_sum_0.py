def max_len(A, n):
    mpp = {}
    maxi = 0
    total_sum = 0
    
    for i in range(n):
        total_sum += A[i]
        
        if total_sum == 0:
            maxi = i + 1
        else:
            if total_sum in mpp:
                maxi = max(maxi, i - mpp[total_sum])
            else:
                mpp[total_sum] = i
                
    return maxi
A=[15,-2,2,-8,1,7,10,23]
n=len(A)
print(max_len(A,n))