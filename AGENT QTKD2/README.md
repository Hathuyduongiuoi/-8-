# AI Agent Phân tích Hiệu quả Bán hàng B2B & Thời gian Xử lý Giao dịch (DA301 — Đề 09)

**BỘ KHOA HỌC VÀ CÔNG NGHỆ**  
**HỌC VIỆN CÔNG NGHỆ BƯU CHÍNH VIỄN THÔNG — KHOA QUẢN TRỊ KINH DOANH**  
**Nhóm thực hiện:** Nhóm 7 — Lớp QTKD2 (05 thành viên) • **Hà Nội – 2026**

> **Lưu ý về dữ liệu:** Bộ dữ liệu trong đề bài (`du_lieu_goc/`) là dữ liệu giả lập phục vụ học phần DA301. Toàn bộ kết quả tính toán của Nhóm 7 đều được thực thi bằng mã tất định Python `Decimal (ROUND_HALF_UP)`, đối chiếu độc lập qua cơ sở dữ liệu `SQLite 3 (diff = 0)` và lưu vết kiểm chứng mã băm `SHA-256`.

---

## 1. Hướng dẫn Truy cập URL Agent Đã Triển khai & Tài khoản Thử

- **Chế độ truy cập:** **Công khai trực tuyến 24/7 — KHÔNG yêu cầu đăng nhập, KHÔNG cần tài khoản hay mật khẩu thử.** Giảng viên chỉ cần mở trực tiếp đường dẫn URL đã triển khai là sử dụng toàn bộ chức năng ngay lập tức.
- **Hoạt động trực tuyến thực tế 100% (Giao diện + Dịch vụ xử lý):**
  - Không chỉ hiển thị kết quả làm sẵn: hệ thống kết nối trực tiếp giữa giao diện Web (`index.html`) và dịch vụ xử lý Python Serverless (`api/index.py` / `server_agent_nhom7.py`) cùng động cơ tính toán CSV trực tuyến.
  - Cho phép: **(1)** Chạy trực tiếp trên bộ dữ liệu gốc Đề 09 (`du_lieu_goc/`); **(2)** Tải lên tệp CSV bất kỳ từ máy tính để kiểm tra lược đồ 12 cột, lọc lỗi, dừng chờ duyệt **HITL Gate 2 (> 5,0%)** và tính toán KPI/chẩn đoán mới hoàn toàn; **(3)** Chạy trực tiếp 2 bài kiểm thử sống **T07 (Replay 2 lần)** và **T08 (Ngắt mạch thiếu cột `unit_price`)**; **(4)** Xuất và tải toàn bộ bảng dữ liệu, nhật ký, báo cáo kèm mã `SHA-256`.

---

## 2. Cấu trúc Thư mục Nộp bài (Giữ nguyên Dữ liệu Gốc — Kết quả Nằm Riêng)

```text
AGENT QTKD2/
├── index.html                          # Giao diện Web AI Agent 10 bước & bộ máy tính toán CSV trực tuyến
├── server_agent_nhom7.py               # Dịch vụ xử lý Backend Python (Orchestrator + Decimal + SQLite3 + HITL)
├── api/
│   └── index.py                        # Điểm vào Serverless Python tự động trên Vercel (/api & /api/index)
├── agent_config.json                   # Cấu hình kiến trúc AI Agent 5 tầng, 03 chốt HITL & rào chắn 0 dự báo
├── skills/                             # 04 Core Skills độc lập (chạy trực tiếp bằng Python CLI hoặc qua Agent)
│   ├── __init__.py
│   ├── skill_1_data_prep.py            # Skill 1: Chuẩn bị dữ liệu, cách ly lỗi, khử lặp (Δ = 0) & Anti-Fan-out
│   ├── skill_2_eda.py                  # Skill 2: Thống kê mô tả COMPLETED, tương quan Spearman & ngoại lai
│   ├── skill_3_kpi.py                  # Skill 3: Tính 06 KPI chuẩn & đối chiếu độc lập SQLite 3 (diff = 0)
│   └── skill_4_diagnostics.py          # Skill 4: Phân rã Q3–Q4 4 chiều, PVM, H1–H2, 3 Insights & 2 Actions
├── requirements.txt                    # Danh mục thư viện triển khai trực tuyến
├── README.md                           # Hướng dẫn truy cập, chạy Local, triển khai Online & bảng phân công
│
├── du_lieu_goc/                        # [CHỈ ĐỌC] GIỮ NGUYÊN 100% 12 TỆP DỮ LIỆU GỐC CỦA BỘ ĐỀ 09
│   ├── source_A.csv, source_B.csv      # 48.480 dòng giao dịch thô (24.000 + 24.480)
│   ├── units.csv, items.csv, parties.csv, events.csv, targets.csv, context.csv
│   └── replay_batch.csv, schema_mapping.json, manifest.json, DATA_DICTIONARY.md
│
└── ket_qua/                            # [TÁCH RIÊNG] HỒ SƠ DỮ LIỆU, PHÂN TÍCH, KIỂM THỬ, BÁO CÁO & SLIDE
    ├── clean.csv                       # Bảng sạch: 45.120 dòng hợp lệ (93,07%)
    ├── quarantine.csv                  # Bảng cách ly: 2.880 dòng lỗi (5,94% > 5,0% → kích hoạt HITL Gate 2)
    ├── duplicates.csv                  # Bảng bản dư trùng lặp: 480 dòng (0,99%; Δ đối soát = 0)
    ├── data_quality_report.xlsx        # Báo cáo chất lượng dữ liệu Excel 5 sheets
    ├── eda_thong_ke_tuong_quan_ngoai_lai.csv  # Hồ sơ thống kê mô tả, tương quan & ngoại lai (COMPLETED = 39.776)
    ├── bang_kpi_va_doi_chieu_sqlite.csv       # Bảng 06 KPI toàn năm, Q3, Q4, 12 tháng & đối chiếu SQLite (diff = 0)
    ├── bang_dong_gop_q3_q4.csv                # Bảng đóng góp ΔLNG Q3→Q4 theo Kênh, SP, Vùng, Phân khúc & 30 CN
    ├── chart0_agent_architecture.png .. chart6_root_cause_3_shocks.png  # 07 biểu đồ chuẩn 220 DPI
    ├── ho_so_kiem_thu_co_bang_chung.md        # Hồ sơ kiểm thử T01–T08 có bằng chứng SHA-256
    ├── test_verification_matrix.csv           # Ma trận kiểm chứng tự động 8/8 PASS
    ├── execution_run.log                      # Nhật ký thực thi hệ thống chi tiết
    ├── DA301_De09_BaoCao_ThanhCong_Nhom7.docx # Báo cáo học thuật chuẩn A4 (20 trang, Times New Roman 13pt)
    ├── DA301_De09_BaoCao_ThanhCong_Nhom7.pdf  # Bản PDF chuẩn A4 đồng bộ 100%
    ├── DA301_De09_BaoCao_ThanhCong_Nhom7.md   # Bản Markdown nguồn của báo cáo
    └── DA301_De09_Slide_ThuyetTrinh_Nhom7.pptx # Bộ Slide thuyết trình 12 trang (16:9 Soft Earth Minimal)
```

---

## 3. Tóm tắt 03 Insight Có Dẫn Số liệu & 02 Hành động Khuyến nghị (Đủ 4 Trường)

### A. Ba Insight định lượng cốt lõi
1. **Lạm dụng chiết khấu kênh `PARTNER` làm sụt biên lợi nhuận mà không rút ngắn thời gian xử lý giao dịch:** Chiết khấu bình quân kênh `PARTNER` tăng vọt từ `6,92%` (Q3) lên `18,92%` (Q4) (`p = 7,49 × 10^-255`), kéo Biên LNG kênh này rơi từ `20,46%` xuống `6,71%` và gây mất `-95,07 tỷ VNĐ` (`75,44%` tổng sụt giảm LNG toàn công ty `-126,02 tỷ VNĐ`), trong khi `cycle_days` không giảm (`p = 0,7406`; tương quan Spearman `ρ = -0,0066`).
2. **Sụt giảm cộng hưởng theo 3 trục `PARTNER` – `PRINTER` – Vùng `NAM`:** Ba tâm điểm đóng góp âm lớn nhất ở từng chiều là kênh `PARTNER (-95,07 tỷ; 75,44%)`, nhóm `PRINTER (-47,19 tỷ; 37,45%)` và miền `NAM (-52,50 tỷ; 41,66%)`; cấp chi nhánh có `29/30` đơn vị giảm LNG (5 chi nhánh `U002, U005, U028, U023, U022` chiếm `30,11%` ΔLNG), riêng `U014 (+0,52 tỷ VNĐ)` là điểm sáng duy nhất tăng trưởng dương.
3. **Thiếu sự phân hóa tốc độ phục vụ (SLA) cho phân khúc chủ lực `PRIORITY`:** Dù mang lại lợi nhuận gộp cao nhất (`458,93 tỷ VNĐ` trên `13.395` đơn hoàn tất), khách hàng `PRIORITY` vẫn chịu thời gian xử lý trung bình `20,36 ngày`, không khác biệt có ý nghĩa thống kê so với nhóm `REGULAR (20,60 ngày)` và `NEW (20,52 ngày)` (`Kruskal-Wallis p = 0,2404`).

### B. Hai hành động khuyến nghị (Không dự báo tương lai)

| Trường bắt buộc | Hành động 1: Điều chỉnh chính sách chiết khấu | Hành động 2: Hỗ trợ xử lý giao dịch (Fast-Track SLA) |
| :--- | :--- | :--- |
| **1. Đối tượng** | Kênh đối tác `PARTNER` toàn mạng lưới, trọng tâm tại 05 chi nhánh giảm sâu nhất (`U002, U005, U028, U023, U022`) và nhóm `PRINTER` khu vực miền `NAM`. | Phân khúc khách hàng ưu tiên `PRIORITY` (`13.395` đơn; `458,93 tỷ` LNG) và các hợp đồng dự án lớn (`doanh thu > 458,40 triệu VNĐ`, chiếm `14,19%` tổng doanh thu). |
| **2. Cách thực hiện** | Áp trần chiết khấu tự động `≤ 10,0%`; mọi đơn đề xuất `> 10,0%` phải qua Trưởng phòng Tài chính phê duyệt kèm sàn Biên LNG `≥ 15,0%`; rà soát giá vốn nhóm `PRINTER` vùng `NAM` và nhân rộng chuẩn kiểm soát đơn hủy của chi nhánh `U014`. | Ngừng dùng chiết khấu để thúc tiến độ chốt đơn; tách luồng phê duyệt tín dụng – kho vận ưu tiên (Fast-Track SLA) cho nhóm `PRIORITY` & đơn dự án lớn; bật cảnh báo tự động khi giao dịch vượt trung vị `20 ngày`. |
| **3. KPI theo dõi** | Tỷ lệ chiết khấu bình quân kênh `PARTNER ≤ 9,0%`; Biên LNG đạt `17,0% – 19,5%`; `Completion Rate ≥ 88,5%`. | `cycle_days` trung bình & trung vị của nhóm `PRIORITY`/đơn lớn; Tỷ lệ đơn hoàn tất đúng SLA `≤ 18 ngày`; `AOV` & `% Đạt chỉ tiêu (Target Achievement)`. |
| **4. Giới hạn** | Có thể phát sinh chững đơn ngắn hạn 2–4 tuần từ đại lý nhạy giá; bộ dữ liệu chưa có mã lý do hủy đơn chi tiết (`cancel_reason`). | Dữ liệu giả lập chỉ mới ghi nhận tổng `cycle_days` đầu–cuối, chưa bóc tách thời gian chờ từng khâu nội bộ (duyệt công nợ, xuất kho, giao nhận). |

---

## 4. Bảng Phân công Phần việc, Chỉ số & Phép Kiểm tra của 05 Thành viên (Nhóm 7 — Lớp QTKD2)

| STT | Thành viên | Phần việc phụ trách | Chỉ số giải thích chính | Phép kiểm tra & Đối chứng |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Hoàng Hiền Anh** | Kiến trúc AI Agent 5 tầng, 03 chốt HITL, điều phối & biên tập Slide 12 trang | Ngưỡng cách ly Gate 2 (`5,0%`), luồng 5 chặng B2A | Kiểm tra khớp lược đồ `12/12` cột chuẩn (Gate 1) & đồng bộ Báo cáo – Slide – Web |
| 2 | **Lê Thị Quỳnh Anh** | Phụ trách `Skill 1` — Chuẩn bị dữ liệu, làm sạch, cách ly, khử lặp & chống nhân bản | Sạch `93,07%` (`45.120`), cách ly `5,94%` (`2.880`), lặp `0,99%` (`480`) | Đối soát `Raw = Clean + Quarantine + Duplicates (Δ = 0)` & Anti-Fan-out (`45.120 = 45.120`) |
| 3 | **Trần Gia Bảo** | Phụ trách `Skill 2` — Thống kê mô tả `COMPLETED`, 04 biểu đồ EDA, tương quan & ngoại lai | `Mean 174,52 tr`, `Median 135,52 tr`, `Std 260,13 tr`, `IQR`, Spearman `ρ = -0,0066` | Kiểm tra lệch phải (`Skew = +29,71` → dùng Spearman) & giữ nguyên `1.329` đơn dự án hợp lệ (`T04`) |
| 4 | **Hà Thuỳ Dương (`B25DTQT115`)** | Phụ trách `Skill 3` & Task 5 — 06 KPI, đối chiếu SQLite, kiểm thử `T01–T08` & triển khai Web URL | Doanh thu `6.941,69 tỷ`, LNG `1.352,10 tỷ`, Biên LNG `19,48%`, `AOV`, `% Target`, `Completion Rate` | Đối chiếu độc lập Python `Decimal` vs SQLite 3 (`6/6 diff = 0`), nạp lặp `replay_batch` 2× (`T07`) & ngắt mạch (`T08`) |
| 5 | **Hoàng Kim Huệ** | Phụ trách `Skill 4` — Phân rã Q3–Q4, PVM, kiểm định H1–H2, 03 Insights & 02 Hành động | `ΔLNG Q4−Q3 (-126,02 tỷ / -34,23%)`, `PARTNER (75,44%)`, `PRINTER (37,45%)`, `NAM (41,66%)`, `U014 (+0,52 tỷ)` | Kiểm chứng cộng tính 4 chiều `= 100% ΔLNG` (lệch `0` đồng), Mann-Whitney/Kruskal & rào chắn `0` dự báo |

---

## 5. Hướng dẫn Chạy Local & Triển khai Lên Vercel

### A. Chạy trực tiếp trên máy cá nhân (Localhost)
```bash
# 1. Khởi chạy máy chủ Web AI Agent trực tiếp (Python 3.9+ có sẵn, không cần cài thêm gói ngoài)
python3 server_agent_nhom7.py --host 127.0.0.1 --port 8090
# -> Mở trình duyệt tại: http://127.0.0.1:8090

# 2. Chạy bộ kiểm thử tự động toàn diện (T01–T08 + SQLite diff=0)
python3 server_agent_nhom7.py --test

# 3. Chạy độc lập từng Skill trong 04 Core Skills
python3 skills/skill_1_data_prep.py
python3 skills/skill_2_eda.py
python3 skills/skill_3_kpi.py
python3 skills/skill_4_diagnostics.py
```

### B. Triển khai trực tuyến lên Vercel (Zero-Config — Không lỗi Build)
1. Tải toàn bộ các tệp và thư mục con **bên trong** thư mục `AGENT QTKD2` lên kho GitHub (lưu ý: chọn các tệp bên trong để `index.html`, `api/`, `skills/`, `du_lieu_goc/`, `ket_qua/` nằm ngay ở gốc kho GitHub).
2. Đăng nhập [vercel.com](https://vercel.com) → **Add New... → Project** → **Import** kho GitHub vừa tạo.
3. Giữ nguyên cấu hình mặc định (**Framework Preset: Other**) và bấm **Deploy** — Vercel tự động phục vụ giao diện `index.html`, hồ sơ `ket_qua/` và kích hoạt dịch vụ xử lý Python Serverless `api/index.py` trực tuyến.
