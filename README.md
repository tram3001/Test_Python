
## Sản phẩm lập trình kéo thả (Codekitten)
* **Tên bài:** Mini_Test
* **Link sản phẩm trực tuyến:** [Mở dự án trên Codekitten]([https://codekitten.vn](https://codekitten.vn/projects/0aea6f27-59be-4df3-b364-9cfd3c3295be))

# Quản lý học sinh & xếp loại

Công cụ Python hỗ trợ giáo viên nhập thông tin học sinh, tính điểm trung bình, xếp loại học lực, tìm kiếm và thao tác CRUD (Thêm, Xem, Sửa, Xóa).

## Trạng thái hoàn thiện

### Đã đưa vào bản nộp
- [x] **Phần A (Core) + Nâng cao 1 (`Nang_Cao_1.py`) + OOP:** Gộp chung luồng Core và menu lặp (thêm, hiển thị, tìm kiếm, sửa, xóa, thoát).
- [x] **GUI Tkinter + SQLite (`Nang_Cao_2_3.py` & `students.db`) + OOP:** Giao diện thao tác trực quan kết hợp lưu trữ bền vững bằng SQLite (CRUD, giữ dữ liệu sau khi mở lại).
- [x] **Đóng gói PyInstaller (`QuanLyHocSinh.spec`, `build/`, `dist/`):** Đã cấu hình và xuất bản tệp thực thi độc lập.

## Cấu trúc dự án

```text
├── build/              # Thư mục tạm sinh ra khi build PyInstaller
├── dist/               # Thư mục chứa bản đóng gói đầu ra QuanLyHocSinh.exe
├── Nang_Cao_1.py       # Phần A (Core) + Menu thao tác lặp (CLI)
├── Nang_Cao_2_3.py     # Giao diện Tkinter + CRUD SQLite (GUI)
├── QuanLyHocSinh.spec  # File cấu hình đóng gói PyInstaller
├── README.md           # Tài liệu mô tả dự án
└── students.db         # Cơ sở dữ liệu SQLite
```

## Yêu cầu & Cách chạy

### 1. Chạy từ mã nguồn (Python 3.x)
Dự án sử dụng các thư viện chuẩn của Python (`tkinter`, `sqlite3`) nên không cần cài đặt thêm gói ngoài.

* **Chạy bản Console (CLI):**
  ```bash
  python Nang_Cao_1.py
  ```
* **Chạy bản Giao diện (GUI + SQLite):**
  ```bash
  python Nang_Cao_2_3.py
  ```

### 2. Chạy bản đóng gói sẵn
Mở thư mục `dist/` và chạy QuanLyHocSinh.exe
