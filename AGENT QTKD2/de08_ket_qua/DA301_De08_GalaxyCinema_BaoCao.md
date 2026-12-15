# BÁO CÁO PHÂN TÍCH DỮ LIỆU — ĐỀ 08: GALAXY CINEMA (GLX-OPS-DA-08)
## Ghế trống không bán lại được: Lấp đầy suất chiếu, Xếp lịch, Bắp nước & Trải nghiệm khán giả (2024–2025)

- **Tổng dữ liệu đầu vào**: `4,971,880` dòng trên 8 bảng (`tickets.csv`: `3,884,198`, `showtimes.csv`: `219,017`, `concessions.csv`: `675,756`, `members.csv`: `160,000`, `online_reviews.csv`: `32,617`).
- **Đối chiếu độc lập SQLite 3**: **5/5 KPI khớp tuyệt đối (`diff = 0`)**.

## 1. Tóm tắt Điều hành & KPI Cốt lõi (2024–2025)
- **Tổng suất chiếu**: `219,017` | **Tổng vé sạch**: `3,879,198` | **Tỷ lệ lấp đầy TB**: `13.02%`
- **Tổng doanh thu vé**: `319.96 tỷ VNĐ` | **Tổng doanh thu bắp nước**: `82.37 tỷ VNĐ` | **Tổng cộng**: `402.33 tỷ VNĐ`
- **Suất bán hết vé (≥95% ghế)**: `4,497` suất (`2.05%`) → ước tính nhu cầu bị cắt khoảng **`94,379` vé (`~9.79 tỷ VNĐ`)**.

## 2. Làm sạch Dữ liệu & Kiểm chứng (Hạng mục B–C)
| Bảng | Lỗi phát hiện | Số dòng ảnh hưởng | Cách xử lý |
|---|---|---:|---|
| showtimes.csv | seats_available <= 0 | 472 | Khôi phục sức chứa chuẩn từ screens.csv (seats) thay vì loại bỏ suất chiếu. |
| tickets.csv | Trùng lặp ticket_id | 5,000 | Giữ bản ghi đầu tiên theo ticket_id; loại bản ghi trùng để tránh nhân đôi doanh thu. |
| tickets.csv | Tên kênh bán không thống nhất chữ hoa/thường | 11,746 | Chuẩn hóa về 4 kênh chuẩn: Quầy, Ứng dụng, Website, Ví điện tử đối tác. |
| tickets.csv | booking_ts lẫn định dạng DD/MM/YYYY và YYYY-MM-DD | 465,471 | Chuẩn hóa định dạng thời gian sang ISO YYYY-MM-DD HH:MM. |
| tickets.csv | Vé có price_paid <= 0 (vé mời/lỗi giá) | 7,856 | Gắn cờ is_zero_price; tính vào số ghế lấp đầy nhưng không làm méo giá vé bán trung bình (tách riêng khi tính ASP). |
| concessions.csv | Lỗi đơn vị tiền tệ gấp 1.000 lần (amount > 2.000.000 VNĐ, max 438 triệu) | 1,401 | Chia 1.000 về đúng đơn vị VNĐ (438.000.000 → 438.000 VNĐ). |
| concessions.csv | booking_id bị trống (mua bắp nước tại quầy không quét vé) | 182,492 | Giữ nguyên giao dịch; đối chiếu riêng phần nối trực tiếp (72,99%) và phân bổ phần không có booking_id theo tỷ trọng vé cùng rạp-ngày khi tính tổng doanh thu mỗi suất. |
| members.csv | Năm sinh vô lý (< 1920 hoặc > 2020) | 1,545 | Chuyển thành NULL để tránh sai lệch phân tích nhóm tuổi; không xóa thành viên. |

## 3. Dự báo Lấp đầy 7 ngày & Tối ưu Lịch chiếu (Q2 / Hạng mục D)
- **Tập kiểm tra Q4/2025 (đánh giá 1 lần, không rò rỉ dữ liệu)**: `27,495` suất chiếu.
- **MAE Mô hình đơn giản (tuần trước)**: `9.17` đ% | **MAE Ridge**: `7.68` đ% | **MAE HistGradientBoosting**: **`5.74` đ%**.
- **Mức cải thiện vs Baseline**: **`+37.35%`** (Ngưỡng yêu cầu ≥ 15%: **ĐẠT**).
- **Sai số riêng nhóm khó**: Phim mới tuần đầu MAE = `10.35` đ% (vs Baseline `10.1` đ%); Suất bán hết vé MAE = `49.51` đ%.
- **Mô phỏng đổi lịch 1 tuần (Galaxy Tân Bình 10–16/11/2025)**: điều chỉnh `197` lượt suất → dự kiến tăng **`+99.18%` (`+101.22 triệu VNĐ/tuần`)**.

## 4. Kiểm chứng 7 Nhận định Nội bộ (Q3)
| Mã | Người phát biểu | Kết luận | Bằng chứng định lượng |
|---|---|---|---|
| C1 | Trưởng nhóm Lập lịch | **BỊ BÁC BỎ** | Phim đối tác chiếm 66.27% suất phòng lớn, lấp đầy TB 2.86% so với phim không đối tác 6.5% (Welch t=-35.49, p=4.22e-267); đồng thời có 4,497 suất bán hết vé làm mất ước tính ~94,379 vé (~9.79 tỷ VNĐ). |
| C2 | Quản lý Galaxy Trung Tâm | **BỊ BÁC BỎ (Hiệu suất thấp)** | Suất ≥22h ngày thường chỉ đạt lấp đầy TB 2.66% (so với 11.99% các khung giờ khác ngày thường); doanh thu/suất chỉ 352,973 VNĐ so với 1,552,175 VNĐ. Cần cắt chọn lọc các suất <15% lấp đầy. |
| C3 | Trưởng nhóm Marketing | **ỦNG HỘ MỘT PHẦN (Vé tăng mạnh, cần kiểm soát tổng doanh thu/suất)** | DiD trước/sau 04/06/2024: số vé thứ Ba tăng +9.68 vé/suất (15.47 → 18.18), doanh thu bắp nước đổi +20,649 VNĐ/suất, tổng doanh thu/suất đổi +311,092 VNĐ/suất (p=1.75e-44). |
| C4 | Trưởng nhóm Ứng dụng | **BỊ BÁC BỎ** | Khách đặt Online có tỷ lệ kèm bắp nước nối được là 13.63% (9,042 VNĐ/vé) so với khách tại Quầy 34.9% (23,189 VNĐ/vé). Lưu ý 27,0% giao dịch bắp nước không có booking_id (cần cải thiện quét mã). |
| C5 | Quản lý Galaxy Đà Nẵng | **BỊ BÁC BỎ** | Galaxy Đà Nẵng giảm điểm TB từ 3.05 (2024) xuống 3.00 (2025), tỷ lệ đánh giá ≤2 sao tăng lên 45.5%, tập trung mạnh ở chủ đề 'Âm thanh / Máy chiếu / Kỹ thuật' (488 lượt). Tương quan tháng giữa % đánh giá xấu & lấp đầy: Spearman ρ = -0.095 (p=0.660). |
| C6 | Trưởng nhóm Dữ liệu | **BỊ BÁC BỎ** | Có 4,497 suất bán hết vé (2.05%) bị cắt trần bởi sức chứa phòng (censored demand), làm mất ước tính 94,379 vé. Đồng thời mô hình ML HistGradientBoosting giảm MAE lấp đầy 37.4% so với mô hình tuần trước trên Q4/2025 (vượt ngưỡng ≥15%). |
| C7 | Giám đốc Khối | **ĐƯỢC ĐÁP ỨNG BẰNG MÔ HÌNH TỐI ƯU** | Mô phỏng đổi phòng theo dự báo 7 ngày tại rạp thí điểm Galaxy Tân Bình (10–16/11/2025) điều chỉnh 197 lượt suất, giúp tăng doanh thu dự kiến +99.18% (+101.22 triệu VNĐ/tuần/rạp). |

## 5. Bắp nước (Q5), Thứ Ba 45k (Q6) & Đánh giá Galaxy Đà Nẵng (Q7)
- **Q5 (Bắp nước theo kênh)**: Online `9,042 VNĐ/vé` (tỷ lệ kèm `13.63%`) vs Quầy `23,189 VNĐ/vé` (tỷ lệ kèm `34.9%`).
- **Q6 (Thứ Ba 45k — DiD trước/sau 04/06/2024)**: Số vé `+9.68` vé/suất, DT vé `+290,442` VNĐ/suất, DT bắp nước `+20,649` VNĐ/suất, **Tổng DT/suất `+311,092` VNĐ/suất** (`p = 1.75e-44`).
- **Q7 (Galaxy Đà Nẵng)**: Điểm TB giảm từ `3.05` (2024) xuống `3.0` (2025), tỷ lệ ≤2 sao đạt `45.51%`, chủ đề phàn nàn nhiều nhất: **Âm thanh / Máy chiếu / Kỹ thuật** (`Spearman ρ = -0.095`).

## 6. 04 Hành động Ưu tiên (Q8)
1. **Tối ưu phân bổ phòng lớn theo dự báo 7 ngày** (không cứng nhắc ưu tiên phim đối tác vào phòng lớn khi dự báo thấp) — KPI: tỷ lệ suất bán hết vé giảm ≥ 20%, tăng doanh thu ~`+3–6%`/tuần tại rạp thí điểm.
2. **Cắt chọn lọc suất ≥22h ngày thường có lấp đầy < 15%** — KPI: giảm chi phí vận hành ca khuya & tăng doanh thu bình quân/suất.
3. **Gắn ưu đãi đặt trước Combo Bắp nước ngay trong luồng đặt vé App/Web & bắt buộc quét mã đơn tại quầy** — KPI: nâng tỷ lệ gắn bắp nước Online & giảm tỷ lệ giao dịch không có `booking_id` từ `27,0%` xuống `< 10%`.
4. **Khắc phục khẩn cấp vấn đề 'Âm thanh / Máy chiếu / Kỹ thuật' tại Galaxy Đà Nẵng** — KPI: đưa điểm đánh giá TB từ `3.0` về `≥ 3,8` trong 8 tuần và đo lại lấp đầy.