#Viết chương trình nhập vào 1 số kiểm tra xem số đó có phải là số hoàn hảo hay không

n = int(input("Nhập số n: "))
S = 0
for i in range(1, n):
    if (n % i == 0):
        S = S + i
if S == n:
    print(n, "là số hoàn hảo")
else:
    print(n, "không là số hoàn hảo")
