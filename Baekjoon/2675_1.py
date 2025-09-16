T= int(input())
for _ in range(T):
    s=''
    A = list(input().split())
    for i in A[1]: s+=i*int(A[0])
    
print(s)
