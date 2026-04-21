A = int(input("nhap A: "))
f1 = 1
f2 = 1
while f1 + f2 <= A:
    f_next = f2 + f1
    f1 = f2
    f2 = f_next
print(f"so trong day fibonaci lon nhat nhung khong vuot qua{A} la: {f2}")