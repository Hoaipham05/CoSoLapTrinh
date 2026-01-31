# # # n=int(input('n='))
# # # for i in range(1,n+1):
# # #     print('Dong',i)


# def NhapSN(): #buoc nhap
#     n=int(input('n='))
#     return n
# def InKQ(n): #buoc kiem tra (phan code chinh)
#     for i in range(1,n+1):
#         print('Dong',i)
# n=NhapSN() #buoc gan ket
# InKQ(n)
# def spam(divideby):
#     try:
#         result=42/divideby
#     except:
#         print('Sorry ! You are dividing by zero')
#     else:
#         print('Yeah ! Your answer is:',result)
#     print(spam(1))
#     print(spam(0))
while True:
    try:
        n=int(input(n=''))
    except:
        print('Khong hop le!!!')
    else:
        print('So nguyen n=',n)
    break
