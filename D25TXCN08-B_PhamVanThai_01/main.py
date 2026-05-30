import json
import os

DATA_FILE = "data.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_data(student_list):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(student_list, file, ensure_ascii=False, indent=4)


def get_rank(diem_tb):
    if diem_tb < 5:
        return "Yếu"
    elif diem_tb < 7:
        return "Trung Bình"
    elif diem_tb < 8:
        return "Khá"
    else:
        return "Giỏi"


def print_table(student_list):
    print("\n" + "=" * 100)
    print(
        f"{'STT':<5}"
        f"{'Mã SV':<10}"
        f"{'Tên':<25}"
        f"{'Toán':<10}"
        f"{'Lý':<10}"
        f"{'Hóa':<10}"
        f"{'TB':<10}"
        f"{'Xếp loại'}"
    )
    print("=" * 100)

    for i, student in enumerate(student_list):
        print(
            f"{i+1:<5}"
            f"{student['id']:<10}"
            f"{student['ten']:<25}"
            f"{student['diem_toan']:<10}"
            f"{student['diem_ly']:<10}"
            f"{student['diem_hoa']:<10}"
            f"{student['diem_tb']:<10}"
            f"{student['xep_loai']}"
        )

    print("=" * 100)


student_list = load_data()

while True:

    choice = input("""
===== QUẢN LÝ SINH VIÊN =====
1. Hiển thị danh sách sinh viên
2. Thêm mới sinh viên
3. Cập nhật thông tin sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Sắp xếp danh sách sinh viên
7. Thống kê điểm TB
8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất
9. Phân loại học lực
10. Thoát

Nhập lựa chọn: """)

    match choice:

        case "1":

            student_list = load_data()

            if student_list == []:
                print("Danh sách sinh viên đang trống.")
                continue

            print_table(student_list)

        case "2":

            while True:

                student_id = input("Nhập mã sinh viên: ").strip().upper()

                if student_id == "":
                    print("Mã sinh viên không được để trống.")
                    continue

                found = False

                for student in student_list:
                    if student["id"] == student_id:
                        found = True
                        break

                if found:
                    print("Mã sinh viên đã tồn tại.")
                    continue

                student_name = input("Nhập tên sinh viên: ").strip()

                if student_name == "":
                    print("Tên sinh viên không được để trống.")
                    continue

                try:
                    math = float(input("Nhập điểm Toán: "))
                    physics = float(input("Nhập điểm Lý: "))
                    chemistry = float(input("Nhập điểm Hóa: "))
                except:
                    print("Điểm phải là số.")
                    continue

                if (
                    math < 0 or math > 10 or
                    physics < 0 or physics > 10 or
                    chemistry < 0 or chemistry > 10
                ):
                    print("Điểm phải từ 0 đến 10.")
                    continue

                diem_tb = round((math + physics + chemistry) / 3, 2)

                student = {
                    "id": student_id,
                    "ten": student_name,
                    "diem_toan": math,
                    "diem_ly": physics,
                    "diem_hoa": chemistry,
                    "diem_tb": diem_tb,
                    "xep_loai": get_rank(diem_tb)
                }

                student_list.append(student)
                save_data(student_list)

                print("Thêm sinh viên thành công.")
                break

        case "3":

            student_id = input(
                "Nhập mã sinh viên cần cập nhật: "
            ).strip().upper()

            found = False

            for student in student_list:

                if student["id"] == student_id:

                    found = True

                    while True:

                        try:
                            math = float(input("Nhập điểm Toán mới: "))
                            physics = float(input("Nhập điểm Lý mới: "))
                            chemistry = float(input("Nhập điểm Hóa mới: "))
                        except:
                            print("Điểm không hợp lệ.")
                            continue

                        if (
                            math < 0 or math > 10 or
                            physics < 0 or physics > 10 or
                            chemistry < 0 or chemistry > 10
                        ):
                            print("Điểm phải từ 0 đến 10.")
                            continue

                        diem_tb = round(
                            (math + physics + chemistry) / 3,
                            2
                        )

                        student["diem_toan"] = math
                        student["diem_ly"] = physics
                        student["diem_hoa"] = chemistry
                        student["diem_tb"] = diem_tb
                        student["xep_loai"] = get_rank(diem_tb)

                        save_data(student_list)

                        print("Cập nhật thành công.")
                        break

                    break

            if not found:
                print("Không tìm thấy sinh viên.")

        case "4":

            student_id = input(
                "Nhập mã sinh viên cần xóa: "
            ).strip().upper()

            found = False

            for student in student_list:

                if student["id"] == student_id:

                    found = True

                    confirm = input(
                        "Bạn có chắc muốn xóa? (Y/N): "
                    ).strip().upper()

                    if confirm == "Y":

                        student_list.remove(student)
                        save_data(student_list)

                        print("Xóa thành công.")

                    break

            if not found:
                print("Không tìm thấy sinh viên.")

        case "5":

            keyword = input(
                "Nhập mã hoặc tên cần tìm: "
            ).strip().lower()

            result = []

            for student in student_list:

                if (
                    keyword == student["id"].lower()
                    or
                    keyword in student["ten"].lower()
                ):
                    result.append(student)

            if result == []:
                print("Không tìm thấy sinh viên.")
            else:
                print_table(result)

        case "6":

            sort_choice = input("""
1. Sắp xếp theo điểm TB giảm dần
2. Sắp xếp theo tên A-Z

Nhập lựa chọn: """)

            if sort_choice == "1":

                student_list.sort(
                    key=lambda x: x["diem_tb"],
                    reverse=True
                )

                save_data(student_list)

                print("Đã sắp xếp theo điểm TB giảm dần.")

            elif sort_choice == "2":

                student_list.sort(
                    key=lambda x: x["ten"]
                )

                save_data(student_list)

                print("Đã sắp xếp theo tên A-Z.")

            else:
                print("Lựa chọn không hợp lệ.")

        case "7":

            gioi = 0
            kha = 0
            trung_binh = 0
            yeu = 0

            for student in student_list:

                if student["xep_loai"] == "Giỏi":
                    gioi += 1

                elif student["xep_loai"] == "Khá":
                    kha += 1

                elif student["xep_loai"] == "Trung Bình":
                    trung_binh += 1

                else:
                    yeu += 1

            print("\n===== THỐNG KÊ =====")
            print(f"Giỏi: {gioi}")
            print(f"Khá: {kha}")
            print(f"Trung Bình: {trung_binh}")
            print(f"Yếu: {yeu}")

        case "8":

            if student_list == []:
                print("Danh sách sinh viên đang trống.")
                continue

            max_tb = max(student["diem_tb"] for student in student_list)
            min_tb = min(student["diem_tb"] for student in student_list)

            print("\nSinh viên có điểm TB cao nhất:")

            for student in student_list:
                if student["diem_tb"] == max_tb:
                    print(
                        f"{student['id']} - "
                        f"{student['ten']} - "
                        f"{student['diem_tb']}"
                    )

            print("\nSinh viên có điểm TB thấp nhất:")

            for student in student_list:
                if student["diem_tb"] == min_tb:
                    print(
                        f"{student['id']} - "
                        f"{student['ten']} - "
                        f"{student['diem_tb']}"
                    )

        case "9":

            print("\n===== PHÂN LOẠI HỌC LỰC =====")

            for student in student_list:
                print(
                    f"{student['id']} | "
                    f"{student['ten']} | "
                    f"{student['xep_loai']}"
                )

        case "10":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ.")