# Code ban đầu
student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email = " Student01@GMAIL.COM "

student_name.strip()
student_name.title()

student_code.strip()
student_code.upper()

email.strip()
email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# Phân tích lỗi
# student_name.strip() không làm thay đổi trực tiếp biến student_name vì chưa nhập địa chỉ lưu trữ vào student_name nên student_name.strip() không tìm được địa chỉ.
# Cả student_name.title(), student_code.upper(), email.lower() đều gặp lỗi như trên khiến cho code không thể lưu thay đổi mới vào chuỗi gốc
# Muốn các phương thức xử lý chuỗi có hiệu lực, cần khai báo đầy đủ địa chỉ lưu chữ chuỗi để giúp phương thức xử lí có thể hoạt động.

# Code sau khi sửa lại
student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email = " Student01@GMAIL.COM "

student_name = student_name.strip()
student_name = student_name.title()

student_code = student_code.strip()
student_code = student_code.upper()

email = email.strip()
email = email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)