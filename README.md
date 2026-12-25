# ADM 2026 - B26CHHT043

Bài thực hành học phần Khai phá dữ liệu nâng cao, PTIT. Học viên: Đỗ Tiến Hưng.
Dự án: dự báo nhu cầu thuê xe đạp theo giờ bằng Apache Spark chạy local, gồm 4 Lab.

## Môi trường đã chạy
- CentOS Stream 8, 12 CPU, 15 GiB RAM
- Amazon Corretto JDK 17.0.21.1, Python 3.11.18, PySpark 3.5.10, matplotlib 3.11.2

## Cài đặt và chạy Lab 1
Cần có sẵn JDK 17 (đặt JAVA_HOME) và Python 3.11. Chạy tại thư mục gốc:

    python3.11 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python -m pip install matplotlib==3.11.2
    .venv/bin/python scripts/lab1_smoke.py
    .venv/bin/python scripts/lab1_explore.py
    .venv/bin/python scripts/lab1_e1.py 1
    .venv/bin/python scripts/lab1_e1.py 2
    .venv/bin/python scripts/lab1_charts.py
    .venv/bin/python scripts/lab1_e2.py

## Dữ liệu
data/raw/hour.csv là dữ liệu synthetic (seed 2026), không phải dữ liệu quan sát thật.
Schema mô phỏng UCI Bike Sharing (CC BY 4.0, DOI 10.24432/C5W894). Xem data/PROVENANCE.md.

## Kết quả Lab 1
- Smoke test: local[2], 10.000 dòng, 2 partition, 5 nhóm x 2.000
- Thay đổi cá nhân: 10 nhóm x 1.000
- Khảo sát: 17.544 dòng, 17 cột, cnt trung bình 143,09
- E1: median 3,772 giây (local[1]) và 1,987 giây (local[2]), nhanh hơn 1,90 lần
- E2: ngày làm việc, nhu cầu cao nhất lúc 18, 17, 7 và 8 giờ (257-259 lượt/giờ)

Minh chứng nằm trong reports/lab1/.

## Hạn chế
Dữ liệu mô phỏng nên không suy rộng cho người dùng thật. E1 chỉ đo trên một máy có dịch vụ khác cùng chạy.

## Nguồn mã và đóng góp
- Có sẵn trong Starter: common.py, generate_data.py, lab1_smoke.py và các tệp lab2_*, lab3_*, lab4_*
- Theo mã trong đề Lab 1: lab1_explore.py
- AI (Claude) hỗ trợ viết: lab1_e1.py, lab1_e2.py, lab1_charts.py, README này
- Học viên thực hiện: cài đặt, chạy, đổi số nhóm, đo E1, chụp minh chứng, xử lý lỗi
