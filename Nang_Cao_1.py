
# ==================== NOTES ====================
# Bài làm của Phần A + B _ Nâng Cao 1 & Tổ chức theo OOP
# Dữ liệu 

# ========== 1. DỮ LIỆU: một học sinh ==========
class Student:
    def __init__(self, id="", name="", age=1, math_score=0, liter_score=0, eng_score=0):
        self.id = id
        self.name = name
        self.age = age
        self.math_score = math_score
        self.liter_score = liter_score
        self.eng_score = eng_score

    #Tính trung bình điểm
    def calc_avg(self):
        return (self.math_score + self.liter_score + self.eng_score) / 3

    #Xếp loại học lực
    def classify(self):
        avg_score = self.calc_avg()

        if avg_score >= 8:
            return "Giỏi"
        elif avg_score >= 6.5:
            return "Khá"
        elif avg_score >= 5:
            return "Trung bình"
        else:
            return "Yếu"

    #Phương thức hiển thị thông tin học sinh
    def display_info(self):
        print("Mã học sinh:", self.id)
        print("Tên học sinh:", self.name)
        print("Tuổi:", self.age)
        print("Điểm Môn Toán:", self.math_score)
        print("Điểm Môn Văn:", self.liter_score)
        print("Điểm Môn Anh:", self.eng_score)
        print("Điểm trung bình:", round(self.calc_avg(), 2))
        print("Học lực:", self.classify())


# ========== 2. XỬ LÝ: quản lý danh sách ==========
class StudentManager:
    def __init__(self):
        self.students = []

    #Tìm theo ID, không có thì trả về None
    def find_by_id(self, target_id):
        clean_id = target_id.strip().casefold()
        for student in self.students:
            if student.id.casefold() == clean_id:
                return student
        return None

    #Tìm theo tên, trả về danh sách kết quả
    def search_student(self, name):
        clean_name = name.strip().casefold()
        result = []
        for student in self.students:
            if student.name.casefold() == clean_name:
                result.append(student)
        return result

    def add_student(self, student):
        self.students.append(student)

    def del_student(self, student):
        self.students.remove(student)


# ========== 3. GIAO DIỆN: nhập, xuất và menu ==========
class StudentApp:
    def __init__(self):
        self.manager = StudentManager()

    #Hàm kiểm tra điểm hợp lệ
    def input_valid_sc(self, sub_name, default):
        while True:
            try:
                sc = input(f"Nhập điểm môn {sub_name}:")
                if not sc:
                    return float(default)
                sc = float(sc)
                if 0 <= sc <= 10:
                    return sc
                print("Điểm không hợp lệ! Vui lòng nhập điểm từ 0 đến 10.")
            except ValueError:
                print("Lỗi: Vui lòng nhập số (ví dụ: 8.5), không nhập chữ!")

    #Hàm kiểm tra số nguyên từ 1 trở lên (dùng cho tuổi và số lượng)
    def check_type_int(self, message, default=None):
        while True:
            value = input(message).strip()
            if not value and default is not None:
                return default
            try:
                number = int(value)
                if number >= 1:
                    return number
                print("Giá trị phải từ 1 trở lên!")
            except ValueError:
                print("Vui lòng nhập số nguyên!")

    #Nhập phần thông tin chung cho cả thêm và cập nhật
    def input_details(self, student):
        student.age = self.check_type_int("Nhập tuổi học sinh:", student.age)
        student.math_score = self.input_valid_sc("Toán", student.math_score)
        student.liter_score = self.input_valid_sc("Văn", student.liter_score)
        student.eng_score = self.input_valid_sc("Tiếng Anh", student.eng_score)

    def input_students(self):
        n = self.check_type_int("Nhập số lượng học sinh: ")
        for i in range(n):
            print(f"\n--- Học sinh thứ {i + 1} ---")
            student = Student()

            while True:
                new_id = input("Nhập mã học sinh:").strip()
                if not new_id:
                    print("Mã học sinh không được để trống!")
                elif self.manager.find_by_id(new_id):
                    print(f"Mã {new_id} đã tồn tại, vui lòng nhập lại mã mới!")
                else:
                    student.id = new_id
                    break

            while not student.name:
                student.name = " ".join(input("Nhập tên học sinh: ").split())
                if not student.name:
                    print("Vui lòng không để trống tên học sinh!")

            self.input_details(student)
            self.manager.add_student(student)

    def display_students(self):
        print("\n--------DANH SÁCH HỌC SINH --------")
        for student in self.manager.students:
            print("\n--- Thông tin học sinh ---")
            student.display_info()

    def search_student(self):
        name = " ".join(input("Nhập tên học sinh cần tìm: ").split())
        result = self.manager.search_student(name)
        for student in result:
            student.display_info()
        if not result:
            print("Không tìm thấy học sinh")

    def update_student(self):
        update_id = input("Nhập ID học sinh cần cập nhật: ")
        student = self.manager.find_by_id(update_id)
        if not student:
            print(f"Không tìm thấy học sinh có ID: {update_id}")
            return
        new_name = " ".join(input(f"Cập nhật tên [{student.name}]:").split())
        if new_name:
            student.name = new_name
        self.input_details(student)
        print("Cập nhật thông tin học sinh thành công!")

    def del_student(self):
        del_id = input("Nhập ID học sinh cần xóa: ")
        student = self.manager.find_by_id(del_id)
        if not student:
            print(f"Không tìm thấy học sinh có ID: {del_id}")
            return
        self.manager.del_student(student)
        print(f"Đã xóa học sinh có ID: {student.id}")

    def run(self):
        actions = {"2": self.display_students, "3": self.search_student,
                   "4": self.update_student, "5": self.del_student}
        while True:
            print("\n-------- QUẢN LÝ HỌC SINH --------")
            print("1. Thêm học sinh")
            print("2. Hiển thị danh sách")
            print("3. Tìm học sinh theo tên")
            print("4. Cập nhật thông tin")
            print("5. Xóa học sinh")
            print("6. Thoát")

            choice = input("Chọn chức năng muốn thực hiện [1-6]:").strip()

            if choice == "1":
                self.input_students()
            elif choice == "6":
                print("Thoát chương trình!")
                break
            elif choice not in actions:
                print("Lựa chọn chưa hợp lệ - Vui lòng chọn lại [1-6]")
            elif not self.manager.students:
                print("\n--------DANH SÁCH HỌC SINH ĐANG TRỐNG --------")
            else:
                actions[choice]()


if __name__ == "__main__":
    StudentApp().run()