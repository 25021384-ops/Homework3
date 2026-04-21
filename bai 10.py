a = int(input("nhap vao so nguyen duong a: "))
tong_uoc = 0
for i in range(1, a):
    if a % i == 0:
        tong_uoc = tong_uoc + i
if tong_uoc == a: 
    print(f"{a} la so hoan hao")
else:
    print(f"{a} khong la so hoan hao")
