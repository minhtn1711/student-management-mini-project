classes = [
    {
        "id": 1,
        "code": "CNTT01",
        "name": "Công nghệ thông tin 01",
        "description": "Lớp Công nghệ thông tin khóa 1"
    },
    {
        "id": 2,
        "code": "CNTT02",
        "name": "Công nghệ thông tin 02",
        "description": "Lớp Công nghệ thông tin khóa 2"
    }
]

students = [
    {
        "id": 1,
        "code": "SV001",
        "fullname": "Nguyen Van A",
        "dob": "2004-05-10",
        "sex": True,
        "homecity": "Ha Noi",
        "address": "Cau Giay, Ha Noi",
        "hobbies": "Reading, Football",
        "hair_color": "black",
        "email": "sva@example.com",
        "facebook": "https://facebook.com/sva",
        "class_id": 1,
        "username": "sva",
        "password": "Password123",
        "description": "Sinh vien lop CNTT01",
        "attachment": "avatar1.png"
    },
    {
        "id": 2,
        "code": "SV002",
        "fullname": "Tran Thi B",
        "dob": "2004-08-20",
        "sex": False,
        "homecity": "Quang Ninh",
        "address": "Ha Long, Quang Ninh",
        "hobbies": "Music, Travel",
        "hair_color": "brown",
        "email": "svb@example.com",
        "facebook": "https://facebook.com/svb",
        "class_id": 1,
        "username": "svb",
        "password": "Password123",
        "description": "Sinh vien lop CNTT01",
        "attachment": "avatar2.png"
    }
]


def get_class_name(class_id):
    for class_item in classes:
        if class_item["id"] == class_id:
            return class_item["name"]
    return "Không xác định"


def show_classes():
    print("\nDANH SÁCH LỚP")
    print("-" * 50)

    for class_item in classes:
        print(f"ID: {class_item['id']}")
        print(f"Mã lớp: {class_item['code']}")
        print(f"Tên lớp: {class_item['name']}")
        print(f"Mô tả: {class_item['description']}")
        print("-" * 50)


def show_students():
    print("\nDANH SÁCH SINH VIÊN")
    print("-" * 50)

    for student in students:
        gender = "Nam" if student["sex"] else "Nữ"
        class_name = get_class_name(student["class_id"])

        print(f"ID: {student['id']}")
        print(f"Mã sinh viên: {student['code']}")
        print(f"Họ và tên: {student['fullname']}")
        print(f"Ngày sinh: {student['dob']}")
        print(f"Giới tính: {gender}")
        print(f"Email: {student['email']}")
        print(f"Lớp quản lý: {class_name}")
        print("-" * 50)


def add_class():
    code = input("Nhập mã lớp: ")
    name = input("Nhập tên lớp: ")
    description = input("Nhập mô tả lớp: ")

    new_class = {
        "id": len(classes) + 1,
        "code": code,
        "name": name,
        "description": description
    }

    classes.append(new_class)
    print("Đã thêm lớp thành công!")


def add_student():
    code = input("Nhập mã sinh viên: ")
    fullname = input("Nhập họ và tên: ")
    dob = input("Nhập ngày sinh yyyy-mm-dd: ")
    sex_input = input("Nhập giới tính Nam/Nữ: ")
    email = input("Nhập email: ")
    class_id = int(input("Nhập ID lớp: "))

    sex = True
    if sex_input.lower() == "nữ" or sex_input.lower() == "nu":
        sex = False

    new_student = {
        "id": len(students) + 1,
        "code": code,
        "fullname": fullname,
        "dob": dob,
        "sex": sex,
        "homecity": "",
        "address": "",
        "hobbies": "",
        "hair_color": "",
        "email": email,
        "facebook": "",
        "class_id": class_id,
        "username": code.lower(),
        "password": "Password123",
        "description": "",
        "attachment": ""
    }

    students.append(new_student)
    print("Đã thêm sinh viên thành công!")


def show_menu():
    while True:
        print("\n===== QUẢN LÝ SINH VIÊN =====")
        print("1. Xem danh sách lớp")
        print("2. Xem danh sách sinh viên")
        print("3. Thêm lớp")
        print("4. Thêm sinh viên")
        print("0. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            show_classes()
        elif choice == "2":
            show_students()
        elif choice == "3":
            add_class()
        elif choice == "4":
            add_student()
        elif choice == "0":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ!")


show_menu()