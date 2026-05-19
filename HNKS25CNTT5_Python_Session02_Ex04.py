age_patient = int(input('Mời bạn nhập số tuổi: '));
blood_pressure = int(input('Mời bạn nhập số đo huyết áp: '));
blood_sugar = int(input('Mời bạn nhập số đo đường huyết: '));

print("---PHIẾU KHÁM BỆNH---");
print("")

if age_patient < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ");
elif age_patient < 75 and age_patient >= 0 and blood_pressure > 90 and blood_pressure < 140 and blood_sugar < 150 and blood_sugar > 0:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT");
else:
    print("TỪ CHỐI PHẪU THUẬT");