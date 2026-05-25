#transaction.strip() chỉ tạo ra một chuỗi mới đã bỏ khoảng trắng đầu/cuối, nhưng bạn không gán lại nên biến transaction vẫn giữ nguyên giá trị cũ.
#được phân tách bằng dấu:| không phải dấu -

transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)