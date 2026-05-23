# Đề bài:Nhập vào 1 chuỗi số cách nhau bởi dấu phẩy,chuyển các số đó thành kiểu danh sách số nguyên và in ra ma trận 1 chiều của chuỗi đó.

a = input("Nhập chuỗi số cách nhau bởi dấu phẩy:")

a1 = list(a)
mtran = eval("[" + a.replace(",", "],[") + "]")

print("Ma trận nhiều hàng nhiều cột:")
print(mtran)
