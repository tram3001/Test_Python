import os
import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

# ==================== NOTES ====================
# Nâng cao 2 : Giao diện Tkinter (GUI)
# Nâng cao 3 (HP6): Lưu dữ liệu bằng SQLite

# ==================== COLORS ====================
BUTTON_COLOR = "#2563EB"    # Xanh nút
SUCCESS_COLOR = "#198754"   # Xanh thêm
DANGER_COLOR = "#dc3545"    # Đỏ xóa
UPDATE_COLOR = "#FCB22A"    # Cam cập nhật
TEXT_COLOR = "#1E293B"      # Màu chữ
WHITE_COLOR = "#FFFFFF"

#File dữ liệu nằm cùng thư mục với file code
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")


#Hàm kiểm tra tuổi hợp lệ
def check_type_int(age, default):
    if not age.strip():
        return int(default)
    try:
        age = int(age)
    except ValueError:
        raise ValueError("Vui lòng nhập đúng tuổi là số nguyên!")
    if age >= 1:
        return age
    raise ValueError("Tuổi không hợp lệ vui lòng nhập lại!")


#Hàm kiểm tra điểm hợp lệ
def input_valid_sc(sub_name, sc, default):
    if not sc.strip():
        return float(default)
    try:
        sc = float(sc)
    except ValueError:
        raise ValueError(f"Điểm môn {sub_name} phải là số (ví dụ: 8.5)!")
    if 0 <= sc <= 10:
        return sc
    raise ValueError(f"Điểm môn {sub_name} phải từ 0 đến 10!")


# ==================== 1. DỮ LIỆU ====================
class Student:
    def __init__(self):
        self.id = ""
        self.name = ""
        self.age = 1
        self.math_score = 0
        self.liter_score = 0
        self.eng_score = 0

    #values là 6 chuỗi lấy từ các ô nhập, ô trống thì giữ giá trị cũ
    def input_info(self, values):
        self.id = values[0].strip()
        if not self.id:
            raise ValueError("Mã học sinh không được để trống!")
        self.name = " ".join(values[1].split()) or self.name
        if not self.name:
            raise ValueError("Tên học sinh không được để trống!")
        self.age = check_type_int(values[2], self.age)
        self.math_score = input_valid_sc("Toán", values[3], self.math_score)
        self.liter_score = input_valid_sc("Văn", values[4], self.liter_score)
        self.eng_score = input_valid_sc("Tiếng Anh", values[5], self.eng_score)

    #6 thông tin của học sinh
    def get_values(self):
        return [self.id, self.name, self.age,
                self.math_score, self.liter_score, self.eng_score]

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


# ==================== 2. LƯU TRỮ (chỉ class này biết SQLite) ====================
class StudentRepository:
    #Mở database, chưa có bảng thì tạo
    def __init__(self, db_file=DB_FILE):
        self.conn = sqlite3.connect(db_file)
        with self.conn:
            self.conn.execute("""CREATE TABLE IF NOT EXISTS students (
                id TEXT PRIMARY KEY, name TEXT, age INTEGER,
                math_score REAL, liter_score REAL, eng_score REAL)""")

    #Đọc: lấy toàn bộ học sinh đưa vào list
    def load_students(self):
        students = []
        rows = self.conn.execute("""SELECT id, name, age, math_score,
                   liter_score, eng_score FROM students ORDER BY rowid""")
        for row in rows:
            student = Student()
            (student.id, student.name, student.age, student.math_score,
             student.liter_score, student.eng_score) = row
            students.append(student)
        return students

    #Thêm
    def insert_db(self, student):
        with self.conn:
            self.conn.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)",
                              student.get_values())

    #Sửa (old_id là mã đang lưu trong database)
    def update_db(self, old_id, student):
        with self.conn:
            self.conn.execute("""UPDATE students SET id=?, name=?, age=?,
                math_score=?, liter_score=?, eng_score=? WHERE id=?""",
                              student.get_values() + [old_id])

    #Xóa
    def delete_db(self, student_id):
        with self.conn:
            self.conn.execute("DELETE FROM students WHERE id=?", (student_id,))

    def close(self):
        self.conn.close()


# ==================== 3. XỬ LÝ (không dùng tkinter) ====================
class StudentManager:
    def __init__(self, repository):
        self.repository = repository
        self.students = repository.load_students()

    #Tìm vị trí học sinh theo ID, không có thì trả về -1
    def find_index(self, target_id):
        clean_id = target_id.strip().casefold()
        for i in range(len(self.students)):
            if self.students[i].id.casefold() == clean_id:
                return i
        return -1

    #Trả về vị trí, không tìm thấy thì báo lỗi
    def require_index(self, target_id):
        i = self.find_index(target_id)
        if i == -1:
            raise ValueError("Không tìm thấy học sinh có ID này")
        return i

    def add_student(self, values):
        student = Student()
        student.input_info(values)
        if self.find_index(student.id) != -1:
            raise ValueError(f"Mã {student.id} đã tồn tại!")
        self.repository.insert_db(student)
        self.students.append(student)

    def update_student(self, values):
        i = self.require_index(values[0])
        #Sửa trên bản sao, nhập sai thì dữ liệu cũ vẫn còn nguyên
        student = Student()
        student.__dict__.update(self.students[i].__dict__)
        student.input_info(values)
        self.repository.update_db(self.students[i].id, student)
        self.students[i] = student

    def del_student(self, target_id):
        i = self.require_index(target_id)
        self.repository.delete_db(self.students[i].id)
        self.students.pop(i)

    #Trả về vị trí các học sinh trùng tên
    def search_student(self, name):
        name = " ".join(name.split()).casefold()
        result = []
        for i in range(len(self.students)):
            if self.students[i].name.casefold() == name:
                result.append(i)
        return result


# ==================== 4. GIAO DIỆN ====================
class StudentApp:
    def __init__(self, root, manager):
        self.root = root
        self.manager = manager
        self.root.title("QUẢN LÝ HỌC SINH")
        self.create_widgets()
        self.display_students()  #hiện dữ liệu đã lưu từ lần trước

    #Tạo ô nhập theo một kiểu chung
    def create_entry(self):
        return tk.Entry(self.root, width=30, font=("Arial", 10),
                        bg=WHITE_COLOR, fg=TEXT_COLOR, relief="flat",
                        highlightthickness=1, highlightbackground="#CBD5E1",
                        highlightcolor=BUTTON_COLOR)

    #Tạo nút theo một kiểu chung
    def create_button(self, text, command, color, row, column):
        button = tk.Button(self.root, text=text, command=command, bg=color,
                           fg=WHITE_COLOR, font=("Arial", 10, "bold"),
                           relief="flat", padx=10, pady=5, cursor="hand2")
        button.grid(row=row, column=column)

    def create_widgets(self):
        labels = ["Mã học sinh", "Tên", "Tuổi", "Điểm Toán", "Điểm Văn", "Điểm Anh"]
        self.entries = []
        for i in range(len(labels)):
            tk.Label(self.root, text=labels[i], fg=TEXT_COLOR,
                     font=("Arial", 10, "bold")).grid(row=i, column=0, sticky="w",
                                                      padx=10, pady=5)
            entry = self.create_entry()
            entry.grid(row=i, column=1, columnspan=2, sticky="w")
            self.entries.append(entry)

        self.create_button("Thêm học sinh", self.add_student, SUCCESS_COLOR, 6, 0)
        self.create_button("Cập nhật", self.update_student, UPDATE_COLOR, 6, 1)
        self.create_button("Xóa học sinh", self.del_student, DANGER_COLOR, 6, 2)

        self.search_entry = self.create_entry()
        self.search_entry.grid(row=7, column=0, columnspan=2, padx=10, pady=5)
        self.create_button("Tìm theo tên", self.search_student, BUTTON_COLOR, 7, 2)

        columns = ["Mã", "Tên", "Tuổi", "Toán", "Văn", "Anh", "ĐTB", "Học lực"]
        self.table = ttk.Treeview(self.root, columns=columns, show="headings")
        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(column, width=80)
        self.table.grid(row=8, column=0, columnspan=3)
        self.table.bind("<<TreeviewSelect>>", self.select_student)

    #Lấy chữ trong 6 ô nhập
    def read_entries(self):
        return [entry.get() for entry in self.entries]

    #Hiển thị danh sách
    def display_students(self):
        self.table.delete(*self.table.get_children())
        for s in self.manager.students:
            self.table.insert("", "end", values=(
                *s.get_values(), round(s.calc_avg(), 2), s.classify()))

    #Kiểm tra danh sách
    def is_empty(self):
        if not self.manager.students:
            messagebox.showinfo("Thông báo", "Danh sách học sinh đang trống")
            return True
        return False

    #Thêm học sinh
    def add_student(self):
        try:
            self.manager.add_student(self.read_entries())
        except ValueError as error:
            messagebox.showerror("Lỗi", str(error))
            return
        self.display_students()
        for entry in self.entries:
            entry.delete(0, "end")

    #Sửa thông tin
    def update_student(self):
        if self.is_empty():
            return
        try:
            self.manager.update_student(self.read_entries())
        except ValueError as error:
            messagebox.showerror("Lỗi", str(error))
            return
        self.display_students()
        messagebox.showinfo("Thông báo", "Cập nhật thông tin học sinh thành công!")

    #Xóa học sinh theo ID
    def del_student(self):
        if self.is_empty():
            return
        try:
            target_id = self.entries[0].get()
            student = self.manager.students[self.manager.require_index(target_id)]
            if not messagebox.askyesno("Xác nhận", f"Xóa học sinh {student.name}?"):
                return
            self.manager.del_student(target_id)
        except ValueError as error:
            messagebox.showerror("Lỗi", str(error))
            return
        self.display_students()

    #Tìm theo tên
    def search_student(self):
        if self.is_empty():
            return
        found = self.manager.search_student(self.search_entry.get())
        rows = self.table.get_children()
        self.table.selection_set([rows[i] for i in found])
        if not found:
            messagebox.showinfo("Tìm kiếm", "Không tìm thấy học sinh")

    #Bấm vào một dòng thì đưa thông tin lên các ô nhập
    def select_student(self, event):
        rows = self.table.selection()
        if not rows:
            return
        student = self.manager.students[self.table.index(rows[0])]
        for entry, value in zip(self.entries, student.get_values()):
            entry.delete(0, "end")
            entry.insert(0, value)


def main():
    repository = StudentRepository()
    root = tk.Tk()
    StudentApp(root, StudentManager(repository))
    root.mainloop()
    repository.close()


if __name__ == "__main__":
    main()