try:
    num_forms = int(input("Nhập số lượng phiếu đăng ký cần xử lý: "))
except ValueError:
    num_forms = 0
if num_forms <= 0:
    print("\nSố lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(num_forms):
        print(f"\n--- Nhập thông tin phiếu thứ {i + 1} ---")
        raw_data = input("Nhập chuỗi dữ liệu: ")
        parts = raw_data.split('|')
        if len(parts) != 4:
            print("\nDữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue 
        raw_name = parts[0].strip()
        raw_course = parts[1].strip()
        raw_code = parts[2].strip()
        raw_email = parts[3].strip()
        if "@" not in raw_email:
            print("\nEmail không hợp lệ. Bỏ qua phiếu này")
            continue 
        clean_code = raw_code.upper()
        if len(clean_code) < 5:
            print("\nMã học viên không hợp lệ. Bỏ qua phiếu này")
            continue 
        clean_name = " ".join(raw_name.split()).title()
        clean_course = " ".join(raw_course.split()).title()
        clean_email = raw_email.lower()
        formatted_course_for_id = "-".join(raw_course.split()).upper()
        confirmation_code = f"{clean_code}_{formatted_course_for_id}"
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {clean_name}")
        print(f"Khóa học: {clean_course}")
        print(f"Mã học viên: {clean_code}")
        print(f"Email: {clean_email}")
        print(f"Mã xác nhận: {confirmation_code}")