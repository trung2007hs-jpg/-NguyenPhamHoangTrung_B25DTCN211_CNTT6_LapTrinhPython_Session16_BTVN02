# 1. Lỗi:
#    - Lỗi Tham Chiếu: Phép gán '=' chỉ tạo ra bí danh trỏ cùng vào một 
#      vùng nhớ RAM. Khi gọi .append() trên đơn mới, đơn thuốc cũ cũng bị sửa theo.
#    - Quên Gán Lại Giá Trị: Hàm .replace() sinh ra chuỗi mới nhưng không được gán 
#      ghi đè vào phần tử tại vị trí index 0, khiến tên thuốc giữ nguyên.

# 2. Sửa:
#    - Sử dụng phương thức '.copy()' để nhân bản một List hoàn toàn mới độc lập 
#      trong bộ nhớ, bảo toàn nguyên vẹn lịch sử đơn thuốc ngày hôm qua.
#    - Sửa lại cú pháp cập nhật chuỗi: gán đè trực tiếp kết quả của .replace() 
#      vào chỉ mục cụ thể 'new_prescription[0] = ...'.

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)