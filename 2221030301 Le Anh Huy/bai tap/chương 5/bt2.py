#viết chương trình đọc tệp input.txt gồm n dòng,mỗi dòng là 1 số tự nhiên. Kết quả chương trình là output gồm n dòng

f = open("input.txt", "r")
s = f.readlines()

for l in s:
    num = int(l)
    print("Các số nguyên tố của", num, "là:")
    for j in range(2, num + 1):
        kt = True
        for k in range(2, int(j ** 0.5) + 1):
            if j % k == 0:
                kt = False
                break
        if kt:
            print(j, end=" ")
    print()  # Xuống dòng sau mỗi số

f.close()
