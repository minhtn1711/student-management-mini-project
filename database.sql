CREATE DATABASE student_class_management;

USE student_class_management;

CREATE TABLE tra_class (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    code VARCHAR(50) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE tra_student (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    code VARCHAR(50) NOT NULL UNIQUE,
    fullname VARCHAR(30) NOT NULL,
    dob DATE NOT NULL DEFAULT '2000-02-04',
    sex BOOLEAN,
    homecity VARCHAR(100),
    address VARCHAR(100),
    hobbies TEXT,
    hair_color VARCHAR(7),
    email VARCHAR(256) NOT NULL UNIQUE,
    facebook VARCHAR(256),
    class_id BIGINT NOT NULL,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(256) NOT NULL,
    description TEXT,
    attachment VARCHAR(255),

    CONSTRAINT fk_student_class
        FOREIGN KEY (class_id)
        REFERENCES tra_class(id)
);

INSERT INTO tra_class (code, name, description) VALUES
('CNTT01', 'Công nghệ thông tin 01', 'Lớp Công nghệ thông tin khóa 1'),
('CNTT02', 'Công nghệ thông tin 02', 'Lớp Công nghệ thông tin khóa 2');

INSERT INTO tra_student (
    code, fullname, dob, sex, homecity, address, hobbies,
    hair_color, email, facebook, class_id, username, password,
    description, attachment
) VALUES
(
    'SV001', 'Nguyen Van A', '2004-05-10', TRUE,
    'Ha Noi', 'Cau Giay, Ha Noi', 'Reading, Football',
    'black', 'sva@example.com', 'https://facebook.com/sva',
    1, 'sva', 'Password123', 'Sinh vien lop CNTT01', 'avatar1.png'
),
(
    'SV002', 'Tran Thi B', '2004-08-20', FALSE,
    'Quang Ninh', 'Ha Long, Quang Ninh', 'Music, Travel',
    'brown', 'svb@example.com', 'https://facebook.com/svb',
    1, 'svb', 'Password123', 'Sinh vien lop CNTT01', 'avatar2.png'
),
(
    'SV003', 'Le Van C', '2005-01-15', TRUE,
    'Hai Phong', 'Le Chan, Hai Phong', 'Coding, Game',
    'black', 'svc@example.com', 'https://facebook.com/svc',
    2, 'svc', 'Password123', 'Sinh vien lop CNTT02', 'avatar3.png'
);