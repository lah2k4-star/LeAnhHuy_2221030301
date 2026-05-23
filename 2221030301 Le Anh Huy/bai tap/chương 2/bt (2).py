n = int(input("Nhập n = "))
dem = 0
for i in range(2, n):
    if n % i == 0 and i % 2 == 0:
        dem += 1
print("Số ước chẵn là:", dem)
