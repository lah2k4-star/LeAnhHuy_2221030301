# Đề bài: Nhận vào dãy số khác 0 và tính tổng các số chẵn

tong = 0
n = int(input("Mời nhập n = "))

while (n != 0):
    if (n % 2 == 0):
        tong += n
    n = int(input("Mời nhập n = "))

print("Tổng các số chẵn là:", tong)
