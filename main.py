
import datetime

current_year = datetime.date.today().year

name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
temp = float(input("Nhập nhiệt độ cơ thể (°C): "))
fee = float(input("Nhập chi phí khám: "))

if name.strip() == "":
    print("Tên không hợp lệ (không được để trống)")
    exit() 
elif not (1900 <= birth_year <= current_year):
    print("Năm sinh không hợp lệ")
    exit()
elif days_sick < 0:
    print("Số ngày bị bệnh không hợp lệ")
    exit()
elif not (30 <= temp <= 45):
    print("Nhiệt độ không hợp lệ")
    exit()
elif fee <= 0:
    print("Chi phí khám không hợp lệ")
    exit()

age = current_year - birth_year
surcharge = fee * 0.1  
total_fee = fee + surcharge

status = ""
if temp > 38 and days_sick > 3:
    status = "Nguy hiểm"
elif temp > 38:
    status = "Sốt cao"
elif temp > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"

priority = ""
if status == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

fee_level = "Cao" if total_fee > 500000 else "Thấp"

print("\n--- KẾT QUẢ ĐÁNH GIÁ ---")
print(f"Bệnh nhân: {name}")
print(f"Tuổi: {age}")
print(f"Tổng chi phí: {int(total_fee)} VNĐ (Mức: {fee_level})")
print(f"Tình trạng sức khỏe: {status}")
print(f"Mức độ ưu tiên: {priority}")