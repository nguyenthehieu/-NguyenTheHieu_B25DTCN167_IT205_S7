#Chuỗi trong Python là kiểu dữ liệu immutable (không thể thay đổi).
#Vì không lưu kết quả
#Phải gán lại kết quả cho biến

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()

student_code = student_code.strip().upper()

email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)