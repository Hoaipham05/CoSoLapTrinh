#CAU1: BMI

n=float(input())
c=float(input())
BMI = n/(c*c)
if 0 < BMI <= 18.5:
    print('Gay')
elif BMI <= 24.9:
    print('Binh thuong')
elif BMI <= 29.9:
    print('Hoi thua can')
elif BMI >= 30:
    print('Beo phi')