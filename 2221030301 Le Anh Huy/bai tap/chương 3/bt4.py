f1 = open("data.txt", "r")
noidung = f1.read()
print("Nội dung file là:", noidung)
f1.close()

f2 = open("data.txt", "r")
chuoi = f2.read(8)
print("8 ký tự đầu:", chuoi)
f2.close()
