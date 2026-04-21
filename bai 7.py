a = int(input("nhap a: "))
dem = 0
for i in range (1, a + 1):
    if a % i == 0:
       dem = dem + 1
print(f"so luong uoc duong cua {a} là: {dem}")