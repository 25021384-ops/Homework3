n = int(input("nhap n: "))
so_tam = n
dem_nguyen_to = 0
while so_tam > 0:
    chu_so = so_tam % 10
    if chu_so > 1:
        dem_uoc = 0
        for i in range(1, chu_so + 1):
            if chu_so % i == 0:
                dem_uoc = dem_uoc + 1
        if dem_uoc == 2:
            dem_nguyen_to = dem_nguyen_to + 1
    so_tam = so_tam // 10
print(f"{n} co {dem_nguyen_to} chu so nguyen to")
