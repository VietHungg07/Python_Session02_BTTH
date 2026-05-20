from datetime import datetime

print("----- ĐÁNH GIÁ TÌNH TRẠNG BỆNH NHÂN -----")

# Nhập thông tin
name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_fee = float(input("Nhập chi phí khám: "))

# Lấy năm hiện tại
current_year = datetime.now().year

# Kiểm tra dữ liệu hợp lệ
if name == "":
    print("Tên bệnh nhân không hợp lệ")
elif birth_year < 1900 or birth_year > current_year:
    print("Năm sinh không hợp lệ")
elif days_sick < 0:
    print("Số ngày bị bệnh không hợp lệ")
elif temperature < 30 or temperature > 45:
    print("Nhiệt độ không hợp lệ")
elif medical_fee <= 0:
    print("Chi phí khám không hợp lệ")
else:
    # Tính tuổi
    age = current_year - birth_year

    # Phân loại tình trạng sức khỏe
    if temperature >= 39:
        health_status = "Sốt cao"
    elif temperature >= 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"

    # Đánh giá ưu tiên khám
    priority = "Ưu tiên cao" if temperature >= 39 or days_sick >= 7 else "Ưu tiên thường"

    # Hiển thị kết quả
    print("----- KẾT QUẢ -----")
    print("Tên bệnh nhân:", name)
    print("Tuổi:", age)
    print("Số ngày bị bệnh:", days_sick)
    print("Nhiệt độ:", temperature, "°C")
    print("Chi phí khám:", medical_fee)
    print("Tình trạng sức khỏe:", health_status)
    print("Mức độ ưu tiên:", priority)