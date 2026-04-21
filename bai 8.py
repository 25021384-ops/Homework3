a = int(input("nhap a: "))
b = int(input("nhap b: "))
gioi_han_uoc_duong_chung = a
if a > b:
    gioi_han_uoc_duong_chung = b
for i in range(1, gioi_han_uoc_duong_chung + 1):
    if a % i == 0 and b % i == 0:
        print(i)
