#Đề bài:Viết chương trình nhập vào một số tự nhiên n và tính các giá trị: ước số, số nguyên tố, tổng ước, đồng thời tìm ước chung và bội.

n = int(input("Nhập n: "))


uoc = []
for i in range(1, n+1):
    if n % i == 0:
        uoc.append(i)

print("Các ước số của", n, "là:", uoc)

if len(uoc) == 2:
    print(n, "là số nguyên tố")
else:
    print(n, "không phải số nguyên tố")

tong_uoc = sum(uoc)
print("Tổng các ước số của", n, "là:", tong_uoc)

m = int(input("Nhập m: "))

def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def bcnn(a, b):
    return a * b // ucln(a, b)

print("UCLN của", n, "và", m, "là:", ucln(n, m))
print("BCNN của", n, "và", m, "là:", bcnn(n, m))
