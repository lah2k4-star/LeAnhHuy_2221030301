def can_bac_ba(x):
    k = 1
    while k*k*k <= x:
        if k*k*k == x:
            return k
        k += 1
    return None

def luy_thua_ba(x):
    return x * x * x

def dien_tich_hcn(a, b):
    return a * b

print("Căn bậc ba của 27:", can_bac_ba(27))
print("Lũy thừa bậc ba của 4:", luy_thua_ba(4))
print("Diện tích hình chữ nhật:", dien_tich_hcn(3, 7))
