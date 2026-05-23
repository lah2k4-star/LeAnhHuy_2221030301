f = open("matrix.txt", "r")
matran = [dong.split() for dong in f]
print("Ma trận đọc được:", matran)

tong = 0
for hang in matran:
    for phan_tu in hang:
        tong += float(phan_tu)
print("Tổng các phần tử là:", tong)
