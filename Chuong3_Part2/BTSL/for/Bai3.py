n=int(input('n='))
c=n
s=0
if n==0:
    s=1
else:
    while 0<n:
        s +=1
        n//=10
print(c,'co',s,'chu so')