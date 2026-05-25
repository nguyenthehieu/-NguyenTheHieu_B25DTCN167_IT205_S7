raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\nMenu")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print(raw_input)

    elif choice == "2":
        data = raw_input.split(";")
        full_name = data[0].strip().title()
        year = data[1].strip()
        age = 2026 - int(year)

        print(f"Họ tên: {full_name}")
        print(f"Năm sinh: {year}")
        print(f"Tuổi: {age}")

    elif choice == "3":
        data = raw_input.split(";")

        full_name = data[0].strip().title()
        year = data[1].strip()

        name_parts = full_name.split()

        first_name = name_parts[-1]
        last_name = name_parts[0]

        middle_initial = ""
        if len(name_parts) > 2:
            middle_initial = name_parts[1][0]

        email = (last_name[0] + middle_initial +first_name).lower() + "@company.com"

        member_id = first_name.upper() + year[-2:]

        print(f"{'THẺ THÀNH VIÊN'}")
        print(f"{'Họ tên:'}{full_name}")
        print(f"{'Email:'}{email}")
        print(f"{'Mã ID:'}{member_id}")

    elif choice == "4":
        print("Chương trình kết thúc")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")