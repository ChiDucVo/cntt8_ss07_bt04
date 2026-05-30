registration_count = int(input("Nhập số lượng phiếu đăng ký: "))

#Bẫy 1 — Số lượng phiếu đăng ký không hợp lệ
if registration_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ!")
else:
    for registrantion_number in range(1,registration_count + 1):
        print(f"\n ------------ Phiếu Đăng Ký Thứ {registrantion_number} ------------ ")
        print("Họ tên học viên | Tên khóa học | Mã học viên | Email   \n")

        registrantion_input = input("Vui lòng nhập đúng dữ liệu: ")
        characters = registrantion_input.split("|")

#Bẫy 2 — Chuỗi nhập không đủ 4 phần dữ liệu
        if len(characters) != 4:
            print("Dữ liệu không hợp lệ!")
            continue

        full_name = characters[0].title().strip()
        course_name = characters[1].title().strip()
        student_id = characters[2].upper().strip()
        email_name = characters[3].upper().strip()
        confirm_id = student_id + "_" + course_name

#Bẫy 3 — Email không chứa ký tự @
        if "@" not in registrantion_input:
            print("Email không hợp lệ. Bỏ qua phiếu này!")
            continue

#Bẫy 4 — Mã học viên quá ngắn
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        print("\n ===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")   
        print(f"Học viên: {full_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email_name}")
        print(f"Mã xác nhận: {confirm_id}")



# import os

# for i in range(4):
#     os.mkdir(f"SS07_baitap0{i+1}")
    
