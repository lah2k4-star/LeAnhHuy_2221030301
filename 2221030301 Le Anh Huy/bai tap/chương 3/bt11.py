# Đề bài: Viết chương trình nhập vào và in ra dãy số

a = []
n = int(input("Nhập n: "))

for i in range(1, n + 1):
    k = int(input("Mời nhập phần tử thứ " + str(i) + ": "))
    a.append(k)

print("Dãy số vừa nhập là:")
for i in a:
    print(i, end=' ')
