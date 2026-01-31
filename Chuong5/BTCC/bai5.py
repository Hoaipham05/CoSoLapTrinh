n=int(input('n='))
if n>0:
    A=[]
    for i in range(1,n+1):
        a=int(input())
        A=A+[a]
sum=0
for x in range(len(A)):
    if x%2:
        sum=sum+A[x]
print('Tong=',sum,sep='')