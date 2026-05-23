chuoi1 = "Lap trinh Python co ban"
chuoi2 = "P"

vt = -1
for i in range(len(chuoi1)):
    if chuoi1[i] == chuoi2:
        vt = i
        break
print(vt)

vt2 = -1
for i in range(5, len(chuoi1)):
    if chuoi1[i] == chuoi2:
        vt2 = i
        break
print(vt2)
