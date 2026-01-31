n = int(input('n='))
L= []
for i in range(1, n+1):
    a = int(input())
    L= L + [a]
M=[]
for i in L:
    if i not in M:
        M = M+[i]
for x in M:
    print(x, end=' ')