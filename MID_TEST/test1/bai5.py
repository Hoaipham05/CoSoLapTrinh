def ma_hoa(a):
    if a=='one':
        return 1
    elif a=='two':
        return 2
    elif a=='three':
        return 3
    elif a=='four':
        return 4
    elif a=='five':
        return 5
    elif a=='six':
        return 6
    elif a=='seven':
        return 7
    elif a=='eight':
        return 8
    elif a=='nine':
        return 9
def nhap(n):
    i=0
    C=0
    while i<n:
        a=input()
        T=ma_hoa(a)
        C=C+T
        i=i+1
    return C
n=int(input())
print(nhap(n))