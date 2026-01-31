def ma_hoa(n):
    chu_cai={
        '0':'A',
        '1':'B',
        '2':'C',
        '3':'D',
        '4':'E',
        '5':'F',
        '6':'G',
        '7':'H',
        '8':'K',
        '9':'L',
    }
    so=str(n)
    kq=''
    for chu_so in so:
         so_thanh_chu=chu_cai[chu_so]
         kq+=so_thanh_chu
    return kq
n=int(input())
if 0<=n<=9999:
    print(ma_hoa(n))
# def ma_hoa(n):
#     chu_cai={
#         '0':'A',
#         '1':'B',
#         '2':'C',
#         '3':'D',
#         '4':'E',
#         '5':'F',
#         '6':'G',
#         '7':'H',
#         '8':'K',
#         '9':'L'
#     }
#     so=str(n) #chuyen_so_thanh_ky_tu_chu
#     kq=''
#     for chu_so in so:
#         so_thanh_chu=chu_cai[chu_so]
#         kq+=so_thanh_chu
#     return kq
# n=int(input())
# if 0<=n<=9999:
#     print(ma_hoa(n))