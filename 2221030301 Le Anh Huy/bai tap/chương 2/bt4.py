ds1 = ['abc', 'def', 'ghi']
ds2 = [45, 12, 78, 23]

nho_nhat = ds2[0]
for x in ds2:
    if x < nho_nhat:
        nho_nhat = x
print("Giá trị nhỏ nhất:", nho_nhat)
