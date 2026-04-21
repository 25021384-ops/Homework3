a = int(input("nhap a: "))
print(f"cac uoc duong cua {a} la: ")
for i in range (1, a + 1):
    if a % i == 0:
        print(i)