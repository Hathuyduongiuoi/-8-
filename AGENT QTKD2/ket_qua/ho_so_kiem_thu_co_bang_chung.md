# HỒ SƠ KIỂM THỬ VÀ BẰNG CHỨNG XÁC THỰC — NHÓM 7 (LỚP QTKD2 | ĐỀ 09)

## 1. Bằng chứng toàn vẹn tệp đầu ra (`ket_qua/`)
- `clean.csv`: **45.120 dòng** (`SHA-256: 4355ad56975e6c552b6dcba59c1b538e41add7a734790970a2bc0dc61880b7f8`)
- `quarantine.csv`: **2.880 dòng** (`SHA-256: d5c301d36b98bae6ed3da0137b83236ca657438b36e84a6dd894d1ce13cdfa93`) — lưu vết đủ `source_file`, `source_row`, `reason`
- `duplicates.csv`: **480 dòng** (`SHA-256: adbc0e1ed8016e8ac75feac4580830b627fc8f94924b321883d8d4c6bb26fe5c`) — lưu vết đủ `source_file`, `source_row`, `reason`
- Đối soát số dòng: `24.000 + 24.480 = 48.480 = 45.120 + 2.880 + 480` (**Sai lệch Δ = 0**)

## 2. Bằng chứng Ma trận 08 Kịch bản Kiểm thử (`T01–T08`)
| Mã | Hạng mục kiểm thử | Đầu vào | Kỳ vọng | Kết quả thực tế | Trạng thái |
| :-: | :--- | :--- | :--- | :--- | :-: |
| T01 | Chuẩn hóa lược đồ 12 cột nguồn A/B | 2 tệp CSV (48,480 dòng) | Đọc sạch UTF-8 BOM, chuẩn 12 cột & ngày ISO | 48,480 dòng chuẩn 12/12 cột | **PASS** |
| T02 | Tách bản ghi trùng lặp & kiểm tra xung đột | Trường record_id toàn cục | Tách bản lặp vào duplicates.csv, 0 xung đột | 480 lặp | 0 xung đột | **PASS** |
| T03 | Cách ly lỗi, HITL Gate 5% & Đối soát Δ = 0 | 6 quy tắc chất lượng DA301 | Δ = 0; tỷ lệ > 5% dừng duyệt HITL Gate 2 | 2,880 lỗi (5.94%) | Δ = 0 | HITL: ĐÃ PHÊ DUYỆT (APPROVED) | **PASS** |
| T04 | Bảo toàn ngoại lai B2B hợp lệ | Tập COMPLETED (n = 39,776) | Không mặc định xóa ngoại lai Tukey | Giữ nguyên 1,329 đơn lớn (14.19% DT) | **PASS** |
| T05 | Chống nhân bản (Anti-Fan-out) nối events & targets | events (72,076 dòng) & targets (360) | Số dòng clean trước = sau khi nối | Clean 45,120 → 45,120 dòng (0 fan-out) | **PASS** |
| T06 | 06 KPI Decimal ROUND_HALF_UP & Đối chiếu SQLite | clean.csv + targets.csv trong SQLite3 độc lập | 6/6 KPI khớp tuyệt đối (diff = 0) | 6/6 KPI khớp (diff = 0) | **PASS** |
| T07 | Kiểm thử nạp lại Replay Batch 2 lần (Chống nạp trùng & Idempotent) | replay_batch.csv (Đề 09) trên tập nền 45,120 bản ghi sạch | Lần 1 nạp mới bản ghi hợp lệ & bỏ trùng; Lần 2 nạp +0 mới (100% idempotent); tháng thiếu target = NA | Lần 1: +1,000 mới / 50 trùng; Lần 2: +0 mới / 1,050 trùng; 2026-01 target = NA (không có chỉ tiêu 2026-01) | **PASS** |
| T08 | Kiểm thử thiếu cột bắt buộc (Schema Check + Circuit Breaker + Bảo toàn SHA-256) | broken_missing_unit_price.csv (thiếu cột unit_price) | Bắt lỗi MISSING_REQUIRED_COLUMNS, ngắt mạch không ghi đè clean.csv, SHA-256 trước = sau | Bắt lỗi: MISSING_REQUIRED_COLUMNS trong 'broken_missing_unit_price.csv': thiếu ['unit_price']. Kích hoạt... | SHA-256 bảo toàn 100% | **PASS** |

## 3. Bằng chứng Đối chiếu Độc lập 06 KPI bằng SQLite 3 (`diff = 0`)
| Chỉ số KPI toàn năm 2025 | Python (`Decimal ROUND_HALF_UP`) | SQLite 3 (SQL độc lập) | Sai lệch (`diff`) | Kết luận |
| :--- | :---: | :---: | :---: | :---: |
| Tổng Doanh thu (VNĐ) | 6941690344032 | 6941690344032 | 0.0 | **PASS** |
| Tổng Lợi nhuận gộp (VNĐ) | 1352095339872 | 1352095339872 | 0.0 | **PASS** |
| Biên Lợi nhuận gộp (%) | 19.4779 | 19.4779 | 0.0 | **PASS** |
| Giá trị GD hoàn tất TB — AOV (VNĐ) | 174519568.18 | 174519568.18 | 0.0 | **PASS** |
| Tỷ lệ hoàn thành chỉ tiêu (%) | 96.0294 | 96.0294 | 0.0 | **PASS** |
| Tỷ lệ hoàn tất — Completion Rate (%) | 88.156 | 88.156 | 0.0 | **PASS** |

## 4. Bằng chứng Kiểm thử T08 — Ngắt mạch bảo toàn `clean.csv` khi thiếu cột `unit_price`
- Thông báo lỗi bắt được: `MISSING_REQUIRED_COLUMNS trong 'broken_missing_unit_price.csv': thiếu ['unit_price']. Kích hoạt Circuit Breaker — bảo toàn 100% dữ liệu đầu ra cũ.`
- SHA-256 `clean.csv` trước khi nạp tệp lỗi: `4355ad56975e6c552b6dcba59c1b538e41add7a734790970a2bc0dc61880b7f8`
- SHA-256 `clean.csv` sau khi ngắt mạch: `4355ad56975e6c552b6dcba59c1b538e41add7a734790970a2bc0dc61880b7f8` → **Khớp 100% (`clean_preserved = True`)**
