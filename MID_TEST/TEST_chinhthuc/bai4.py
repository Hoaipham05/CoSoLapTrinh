n=int(input())
a=[0]*1000
a[0]=1
a[0]=2
i=2
while i<n:
    a=a[0]+a[0]
    i+=1
dem=3
if n==1:
    print(0)
elif n==2:
    print('0',end=',')
    print('1',end=',')
    print('1',end=',')
while dem<n:
    print(a,(dem-2))
def hangchuc(n):
    a=str(n)
    l=len(a)
    if l==1:
        return n
    return hangchuc(n)
l=[]
while True:
    n=int(input())
    if n==0:
        break
    l=l+[n]
for i in range(len([l])):
    print()