#Đề bài: Nhập vào một dãy số và tính tổng các số chẵn có mặt trong dãy đó 
#Ví dụ: 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8

n = int(input("Mời nhập n: "))
i = 1
tong = 0

while (i <= n):
    if (i % 2 == 0):
        tong += i
    i += 1

print("Tổng các số chẵn từ 1 đến", n, "là:", tong)
