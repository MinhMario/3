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

def displayMenu():
    print('''===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình''')
    
def displayStudent(students):
    if not students:
        print('Chưa có học sinh')
        return None
    for i in range(len(students)):
        print(f"{students[i]['student_id']} | Tên:{students[i]['name']} | Toán:{students[i]['math_score']} | Tiếng Anh:{students[i]['english_score']}")
        
def validate_score(score):
    try:
        score_input = float(score)
        return 0 <= score_input <= 10  # Sửa lỗi: 0<=score_input<=0 -> 0<=score_input<=10
    except ValueError:
        return False

def add_student(student_list):
    student_id = input("Mã Học Viên: ").strip().upper()
    name = input("Tên Học Viên: ").strip().title()

    while True:
        math_input = input("Nhập Điểm Toán: ")
        if validate_score(math_input):
            math_score = float(math_input)
            break
        print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")
        
    while True:
        english_input = input("Nhập Điểm Anh: ")
        if validate_score(english_input):
            english_score = float(english_input)
            break
        print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")

    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    })

    print("Thêm học viên thành công!")
    
def find_student_by_id(student_list, student_id):
    for i, student in enumerate(student_list):
        if student['student_id'] == student_id:
            return i
    return None
    
def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    
    index = find_student_by_id(student_list, student_id)
    
    if index is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return
    
    while True:
        math_input = input("Nhập điểm Toán mới: ")
        if validate_score(math_input):
            student_list[index]['math_score'] = float(math_input)
            break
        print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")
    
    while True:
        english_input = input("Nhập điểm Anh mới: ")
        if validate_score(english_input):
            student_list[index]['english_score'] = float(english_input)
            break
        print("Điểm không hợp lệ! Vui lòng nhập số từ 0 đến 10.")
    
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students(student_list):
    if not student_list:
        print("Chưa có học viên!")
        return
    for student in student_list:
        average = (student['math_score'] + student['english_score']) / 2
        rank = get_rank(average)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {average:.2f} | Xếp loại: {rank}")

# PHẦN CHÍNH - VÒNG LẶP WHILE VỚI CHOICE
while True:
    displayMenu()
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == '1':
        print("\n--- DANH SÁCH HỌC VIÊN ---")
        displayStudent(students)
        print()
        
    elif choice == '2':
        print("\n--- THÊM HỌC VIÊN MỚI ---")
        add_student(students)
        print()
        
    elif choice == '3':
        print("\n--- CẬP NHẬT ĐIỂM ---")
        update_score(students)
        print()
        
    elif choice == '4':
        print("\n--- ĐÁNH GIÁ HỌC LỰC ---")
        evaluate_students(students)
        print()
        
    elif choice == '5':
        print("Thoát chương trình. Tạm biệt!")
        break
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.\n")