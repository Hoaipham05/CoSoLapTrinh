i=7
while i>=1:
    print(i*"$")
    i=i-1

i=1
while i<=9:
   j=9-i
   t=i*2-1 #vi la so le
   while j>0:
       print(' ',end='')
       j=j-1
   while t>0:
       print('*',end='')
       t=t-1
   print('')
   i=i+1
   # for i in range(1,10,1):
#     for j in range(9-i):
#         print(' ', end='')
#     for j in range(2*i - 1):
#         print('*', end='')
#     print()