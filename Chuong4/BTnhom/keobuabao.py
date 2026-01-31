def nhap():
    n=int(input('Human: '))
    return n
import random
def sosanh(m):
    if n==m:
        return 'Draw!'
    elif (n==1 and m==2) or (n==2 and m==3) or (n==3 and m==1):
        return 'Human Win!'
    else:
        return 'Computer Win!'
while True:
    n=nhap()
    if n==0:
        break
    elif n==1 or n==2 or n==3:
        m=random.randint(1,3)
        print('Computer:',m)
        print('Result:',sosanh(m))

# import random
# def Nguoi():
#     Human=int(input('Human:'))
#     return Human
# def May():
#     computer=random.randint(1,3)
#     print('Computer:',computer)
#     return computer
# def Choi(Human,computer):
#     if Human==computer:
#         print('Result: Draw!')
#     elif Human==1 and computer==3:
#         print('Result: Human Win!')
#     elif Human==2 and computer==1:
#         print('Result: Human Win!')
#     elif Human==3 and computer==2:
#         print('Result: Human Win!')
#     else:
#         print('Result: Computer Win!')
# while True:
#     n=Nguoi()
#     if n==0:
#         break
#     m=May()
#     Choi(m,n)