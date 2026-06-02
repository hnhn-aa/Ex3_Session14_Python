students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên trống!")
        return
    print("--- DANH SÁCH HỌC VIÊN ---")
    for index, student in enumerate(student_list):
        print(f"{index+1}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def find_student_by_id(student_list, student_id):
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
        else:
            return None

def validate_score(score_input):
    if score_input < 0 or score_input > 10:
        return False
    else:
        return True

def add_student(student_list):
    input_id = input("Nhập vào mã học sinh: ").strip().upper()

    if find_student_by_id(students, input_id) != None:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return
    
    input_name = input("Nhập vào tên học sinh: ").strip().title()
    input_math_score = input("Nhập vào điểm Toán: ")
    input_english_score = input("Nhập điểm Anh: ")

    if not validate_score(int(input_math_score)) or not validate_score(int(input_english_score)):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10 và yêu cầu nhập lại.")
        return
    
    new_student = {
        "student_id": input_id,
        "name": input_name,
        "math_score": input_math_score,
        "english_score": input_english_score
    }

    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    input_id = input("Nhập vào mã học sinh: ").strip().upper()

    if find_student_by_id(students, input_id) == None:
        print(f"Không tìm thấy học viên mang mã {input_id}!")
        return
    
    input_math_score = input("Nhập vào điểm Toán: ")
    input_english_score = input("Nhập điểm Anh: ")

    if not validate_score(int(input_math_score)) or not validate_score(int(input_english_score)):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10 và yêu cầu nhập lại.")
        return
    
    student_list[find_student_by_id(students, input_id)]["math_score"] = input_math_score
    student_list[find_student_by_id(students, input_id)]["english_score"] = input_english_score

    print("Cập nhật điểm thành công")

def evaluate_students(student_list):
    for student in student_list:
        average = (student["math_score"] + student["math_score"]) / 2
        if float(average) >= 8:
            evaluate = "Giỏi"
        elif float(average) >= 6.5:
            evaluate = "Khá"
        elif float(average) >= 5:
            evaluate = "Trung bình"
        else:
            evaluate = "Yếu"
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {average} | Xếp loại: {evaluate}")

choice = ""
while True:
    choice = input("""===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
Lựa chọn chức năng: """)
    
    match choice:
        case "1":
            display_students(students)
        case "2":
            add_student(students)
        case "3":
            update_score(students)
        case "4":
            evaluate_students(students)
        case "5":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")