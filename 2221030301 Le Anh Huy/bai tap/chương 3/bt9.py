# Đề bài: Nhận vào 3 điểm Toán, Lý, Hóa và tính điểm trung bình. Kiểm tra kết quả: Nếu < 5  → "Yếu" , Nếu < 7  → "Trung bình" , Nếu < 9  → "Khá" , Còn lại  → "Giỏi"

dToan = float(input("Mời bạn nhập điểm Toán: "))
dLy = float(input("Mời bạn nhập điểm Lý: "))
dHoa = float(input("Mời bạn nhập điểm Hóa: "))

DTB = (dToan + dLy + dHoa) / 3

if (DTB < 5):
    print("Yếu")
elif (DTB < 7):
    print("Trung bình")
elif (DTB < 9):
    print("Khá")
else:
    print("Giỏi")
