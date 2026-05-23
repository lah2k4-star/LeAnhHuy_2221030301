#ví dụ 3 chương trình cho phép nhập và một ma trận gồm m hàng n cột các số thực gọi ma trận vừa nhập là tên matrix.txt

m = int(input("Nhập số hàng = "))
n = int(input("Nhập số cột = "))
a = []
for i in range(0, m):
    a.append([])
    for j in range(0, n):
        x = float(input("Nhập phần tử thứ a[%d][%d]:" % (i+1, j+1)))
        a[i].append(x)
obj = open("e:\\matrix.txt", "w")
obj.write("Mảng vừa nhập là: \n")
