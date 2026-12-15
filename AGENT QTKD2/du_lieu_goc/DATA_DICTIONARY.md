# Từ điển Dữ liệu & Quy tắc Nghiệp vụ — Đề 09 (Công ty Phân phối Thiết bị Thành Công)

> **Nguyên tắc bảo toàn:** Toàn bộ tệp dữ liệu thô trong `du_lieu_goc/` được giữ nguyên vẹn 100% ở chế độ chỉ đọc (Read-only). Mọi tệp kết quả sau xử lý đều được xuất tách biệt sang thư mục `ket_qua/`.

## 1. Bảng giao dịch thô (`source_A.csv`: 24.000 dòng; `source_B.csv`: 24.480 dòng — tiền tố `src_`)
- `record_id`: Mã định danh giao dịch duy nhất toàn cục.
- `record_date`: Ngày phát sinh giao dịch (chuẩn hóa về `YYYY-MM-DD`).
- `branch_id`: Mã chi nhánh bán hàng (`U001`–`U030`, đối chiếu `units.csv`).
- `product_id`: Mã sản phẩm (`P001`–`P120`, đối chiếu `items.csv`).
- `account_id`: Mã khách hàng doanh nghiệp (`C00001`–`C06000`, đối chiếu `parties.csv`).
- `channel`: Kênh bán hàng (`DIRECT`, `DEALER`, `PARTNER`).
- `quantity`: Số lượng thiết bị (`> 0`).
- `unit_price`: Đơn giá niêm yết VNĐ (`> 0`).
- `unit_cost`: Giá vốn đơn vị VNĐ (`≥ 0`).
- `discount_rate`: Tỷ lệ chiết khấu nằm trong `[0; 0,5]`.
- `status`: Trạng thái giao dịch (`COMPLETED`, `CANCELLED`, `RETURNED`). Doanh thu & Lợi nhuận gộp chỉ ghi nhận trên đơn `COMPLETED`.
- `cycle_days`: Thời gian xử lý giao dịch (ngày).

## 2. Bảng danh mục & kiểm thử
- `units.csv` (30 chi nhánh), `items.csv` (120 sản phẩm), `parties.csv` (6.000 khách hàng B2B: `NEW`, `REGULAR`, `PRIORITY`), `events.csv` (72.076 dòng tương tác — bắt buộc tổng hợp theo `record_id` trước khi nối), `targets.csv` (360 dòng chỉ tiêu tháng–chi nhánh), `context.csv` (ngữ cảnh tháng–chi nhánh), `replay_batch.csv` (1.050 dòng kiểm thử nạp lặp — không cộng vào lịch sử năm 2025).
