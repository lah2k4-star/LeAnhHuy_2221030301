chuoi = "Xin chao Python, hoc Python"
tu = "hoc"

dem = 0
for i in range(len(chuoi) - len(tu) + 1):
    if chuoi[i:i+len(tu)] == tu:
        dem += 1
print("Số lần xuất hiện:", dem)

dem2 = 0
for i in range(5, 20):
    if chuoi[i:i+len(tu)] == tu:
        dem2 += 1
print("Số lần xuất hiện trong đoạn:", dem2)
