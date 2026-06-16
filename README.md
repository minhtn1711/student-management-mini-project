# Student Class Management

## 1. Mô tả project

Mini project quản lý sinh viên gồm 2 bảng chính:

- `tra_class`: quản lý thông tin lớp
- `tra_student`: quản lý thông tin sinh viên

Project thể hiện mối quan hệ 1-n:

- Một lớp có nhiều sinh viên
- Một sinh viên thuộc một lớp

## 2. Thiết kế database

### Bảng tra_class

| Trường | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| id | Long | Mã định danh |
| code | Varchar | Mã lớp |
| name | Varchar | Tên lớp |
| description | Text | Mô tả |

### Bảng tra_student

| Trường | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| id | Long | Mã định danh |
| code | Varchar | Mã học sinh |
| fullname | Varchar | Họ và tên |
| dob | Date | Ngày sinh |
| sex | Boolean | Giới tính |
| homecity | Varchar | Quê quán |
| address | Varchar | Địa chỉ |
| hobbies | Text | Sở thích |
| hair_color | Varchar | Màu tóc |
| email | Varchar | Hòm thư |
| facebook | Varchar | Facebook |
| class_id | Long | Lớp quản lý |
| username | Varchar | Tài khoản |
| password | Varchar | Mật khẩu |
| description | Text | Mô tả |
| attachment | File | Ảnh thẻ |

## 3. Chức năng

- Xem danh sách lớp
- Xem danh sách sinh viên
- Thêm lớp
- Thêm sinh viên
- Hiển thị sinh viên kèm thông tin lớp

## 4. Công nghệ sử dụng

- Python
- SQL
- Git
- GitHub

## 5. Cách chạy project

```bash
python3 src/main.py