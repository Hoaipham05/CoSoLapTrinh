while True:
    n=int(input())
    if n<0:
        break
    if len(str(n))<2:
        print(n)
    if len(str(n))>2:
        dem=0
        while dem<2:
            dem+=1
            n=n//10
        print(dem)


# n=int(input())
# s=0
# if len(str(n))<2:
#     s=0
# else:
#     dem=0
#     while dem<2:
#         k=n%10
#         s=s+k
#         dem=dem+1
#         n=n//10
# print(s)
