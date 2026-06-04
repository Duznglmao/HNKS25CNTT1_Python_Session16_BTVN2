"""
Tại sao append("Oresol") làm thay đổi cả yesterday_prescription?
Vì câu lệnh: new_prescription = old_prescription không tạo ra một list mới.
Hai biến cùng tham chiếu tới một đối tượng list trong bộ nhớ.
Do đó khi append() vào new_prescription thì old_prescription cũng bị thay đổi.

Có thể tạo bản sao độc lập của list bằng những cách nào?
Dùng copy(): new_prescription = old_prescription.copy()
Dùng slicing: new_prescription = old_prescription[:]
-Dùng hàm list(): new_prescription = list(old_prescription)

Tại sao replace() không có tác dụng?
String trong Python là immutable.
replace() không sửa trực tiếp chuỗi cũ mà trả về một chuỗi mới.
Vì kết quả trả về không được gán lại nên phần tử trong list không thay đổi.

Cần sửa như thế nào? new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
"""

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription[:]

    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)