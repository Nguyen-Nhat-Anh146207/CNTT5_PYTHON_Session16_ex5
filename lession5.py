
er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def find_patient_index(patients, er_id):
    er_id = er_id.strip().upper()

    for index, patient in enumerate(patients):
        if patient.startswith(er_id + "|"):
            return index
    return -1

def is_valid_hr(value):
    value = value.strip()
    if not value.isdigit():
        return False
    return int(value) > 0

def is_valid_temp(value):
    value = value.strip()

    if not value.replace(".", "", 1).isdigit():
        return False
    return float(value) >= 36.5

def display_dashboard(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print(" BẢNG THEO DÕI CA CẤP CỨU ")

    for i, patient in enumerate(patients, start=1):
        er_id, name, hr, temp = patient.split("|")

        print(
            f"{i}. [{er_id}] {name:<18} | "
            f"Nhịp tim: {hr[3:]} bpm | "
            f"Nhiệt độ: {temp[5:]} °C"
        )

def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    er_id = input("Nhập mã ER: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return
    if find_patient_index(patients, er_id) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return
    name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        hr = input("Nhập nhịp tim HR: ")
        if is_valid_hr(hr):
            break

        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

    while True:
        temp = input("Nhập nhiệt độ TEMP: ")
        if is_valid_temp(temp):
            break
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
    record = "|".join([
        er_id,
        name,
        f"HR:{hr}",
        f"TEMP:{temp}"
    ])

    patients.append(record)
    print("Tiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(record)


def update_vitals(patients):
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")

    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    parts = patients[index].split("|")

    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Sinh hiệu hiện tại: {parts[2]} | {parts[3]}")

    print("Bạn muốn cập nhật:")
    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    match choice:
        case "1":
            value = input("Nhập nhịp tim mới: ")
            if not is_valid_hr(value):
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
                return

            parts[2] = f"HR:{value}"

            patients[index] = "|".join(parts)
            print("Cập nhật nhịp tim thành công!")

        case "2":
            value = input("Nhập nhiệt độ mới: ")
            if not is_valid_temp(value):
                print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
                return
            parts[3] = f"TEMP:{value}"
            patients[index] = "|".join(parts)

            print("Cập nhật nhiệt độ thành công!")

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")


def trigger_red_alert(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return
    critical_patients = []
    for patient in patients:
        er_id, name, hr, temp = patient.split("|")
        hr_value = int(hr.split(":")[1])
        temp_value = float(temp.split(":")[1])

        if hr_value > 100 or temp_value >= 39.0:
            critical_patients.append(patient)
    if len(critical_patients) == 0:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    for i, patient in enumerate(critical_patients, start=1):
        er_id, name, hr, temp = patient.split("|")
        print(
            f"{i}. [{er_id}] {name:<18} | "
            f"HR: {hr.split(':')[1]} bpm | "
            f"TEMP: {temp.split(':')[1]} °C | "
            f"CẦN XỬ LÝ KHẨN CẤP")

    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(critical_patients)}")

def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input( "Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    patient_name = patients[index].split("|")[1]
    patients.pop(index)
    print( f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")

while True:
    print("===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
    print("1. Bảng theo dõi bệnh nhân")
    print("2. Tiếp nhận ca cấp cứu mới")
    print("3. Cập nhật lại sinh hiệu")
    print("4. BÁO ĐỘNG ĐỎ - Lọc bệnh nhân nguy kịch")
    print("5. Xuất viện / Chuyển khoa")
    print("6. Thoát chương trình")

    choice = input("Chọn chức năng (1-6): ").strip()

    match choice:
        case "1":
            display_dashboard(er_patients)

        case "2":
            admit_patient(er_patients)

        case "3":
            update_vitals(er_patients)

        case "4":
            trigger_red_alert(er_patients)

        case "5":
            discharge_patient(er_patients)

        case "6":
            print("Kết thúc ca trực. Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ")