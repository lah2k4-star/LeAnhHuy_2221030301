n = int(input("Nhập n = "))
kt = 1
for i in range(2, n):
    if n % i == 0:
        kt = 0
        break
if kt == 1 and n > 1:
    print(n, "là số nguyên tố")
else:
    print(n, "không là số nguyên tố")
