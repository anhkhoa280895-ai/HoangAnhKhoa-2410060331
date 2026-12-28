# Quản lý thư viện

Bài thực hành học phần ECMP101 – Công nghệ phần mềm.

- Sinh viên: Hoàng Anh Khoa
- MSSV: 2410060331

## Chức năng

- Thêm sách vào thư viện
- Tìm sách theo tên
- Mượn và trả sách

## Chạy kiểm thử

```bash
pip install pytest
python -m pytest
```

## Quy trình nhánh

- `main`: bản ổn định, dùng để phát hành
- `develop`: nhánh tích hợp
- `feature/*`: nhánh cho từng chức năng, gộp vào `develop` qua pull request
