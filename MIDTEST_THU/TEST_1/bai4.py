n=int(input())
s=0
if len(str(n))<2:
    s=0
else:
    dem=0
    while dem<2:
        k=n%10
        s=s+k
        dem=dem+1
        n=n//10
print(s)
