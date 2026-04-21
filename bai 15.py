n = int(input("nhap n: "))
so_tam = n
dem = 0
while so_tam > 0:
    so_tam = so_tam // 10
    dem = dem + 1
print(f"{n} co {dem} chu so")
