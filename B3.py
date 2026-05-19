patient_name = input("Mời nhập họ & tên bệnh nhân: ")
patient_age = int(input("Mời nhập tuổi bệnh nhân: "))

if not patient_name and not patient_name.strip():
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
elif patient_age < 0:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
elif patient_age < 6:
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif patient_age >= 80:
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
else:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")

"""
(1) Phân tích và thiết kế giải pháp
a) Phân tích Input / Output
- Input:
    - Họ và tên bệnh nhân (string)
    - Tuổi bệnh nhân (int)
- Output hợp lệ:
  + Phiếu khám bệnh gồm:
    - Tên
    - Tuổi
    - Kết quả phân luồng
- Output lỗi:
    - LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!
b) Đề xuất giải pháp
-Sử dụng if-elif-else kết hợp điều kiện logic để:
    - Kiểm tra tên có rỗng hoặc chỉ chứa khoảng trắng không.
    - Kiểm tra tuổi có nằm ngoài khoảng 0-150 không.
-Nếu dữ liệu hợp lệ thì phân luồng:
    - Tuổi < 6 → ưu tiên bệnh nhi.
    - Tuổi >= 80 → ưu tiên người cao tuổi.
    - Các trường hợp còn lại → khám thường.
"""