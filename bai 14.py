so = int(input("nhap mot so bat ki: "))
if so == -1:
    print("ban chua nhap day so nao de tim min ca")
else:
    so_lon_nhat = so
    so_be_nhat = so
    while so != -1:
        if so > so_lon_nhat:
            so_lon_nhat = so
        if so < so_be_nhat:
            so_be_nhat = so
        so = int(input("nhap tiep so nguyen(nhap -1 de dung): "))
    print(f"so lon nhat trong day la: {so_lon_nhat}")
    print(f"so be nhat trong day la: {so_be_nhat}")

