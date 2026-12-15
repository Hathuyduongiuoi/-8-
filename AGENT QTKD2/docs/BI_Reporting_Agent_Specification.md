# ĐẶC TẢ KỸ THUẬT WEB AI AGENT — ADVANCED BI REPORTING (DATAPILOT AI)

Tài liệu trả lời đầy đủ **5 vấn đề cốt lõi** và ánh xạ trực tiếp vào mã nguồn thực tế đang chạy trong dự án.

---

## 1. Agent được xây dựng để giải quyết bài toán gì?
- Giải quyết bài toán tách rời giữa **đọc đề bài/yêu cầu quản trị**, **kiểm tra dữ liệu nguồn**, **tính KPI**, **phát hiện Insight 5 lớp**, **dựng báo cáo 3 cấp độ** và **kiểm chứng độ chính xác** cho cả **sinh viên học BI/DA301** lẫn **doanh nghiệp**.
- Khắc phục triệt để 4 lỗi phổ biến của chatbot AI thông thường: (1) đọc sai đề hoặc bỏ sót bối cảnh nhiều file, (2) tự bịa số liệu/công thức không có trong dataset, (3) gộp chung Fact/Hypothesis/Prediction, (4) không truy xuất được nguồn gốc (`Data Lineage`).

## 2. Người dùng cung cấp dữ liệu đầu vào như thế nào?
- **Hai khu vực nhập độc lập** trong `BI Reporting Agent` (`ws-bi-agent`) và trang chủ `DataPilot AI`:
  1. **Tài liệu đề bài & hướng dẫn**: hỗ trợ `DOCX` (đọc đoạn văn + bảng bằng `python-docx`), `TXT`, `MD` và nhập yêu cầu trực tiếp (có bộ lọc chống Prompt-Injection xem tài liệu upload là dữ liệu không đáng tin cậy).
  2. **Bộ dữ liệu gốc (`Dataset`)**: hỗ trợ tải nhiều file `CSV`, `TSV`, `JSON`, `XLSX/XLS` (đọc nhị phân) hoặc dán link Google Drive / Sheets / Docs (tự động đọc hiểu & hỏi xác nhận trước khi chạy).
- **Bảo toàn dữ liệu gốc (Read-only)**: tuyệt đối không ghi đè file gốc; mọi phiên bản và dự án được cách ly bằng `project_id` và `tenant_id` trong SQLite (`datapilot_projects.db`).

## 3. Agent xử lý, kiểm tra và phân tích dữ liệu theo quy trình nào?
Vận hành tuần tự **8 bước bắt buộc** (không nhảy cóc) trong [bi_reporting_agent.py](file:///Users/hathuyduong/AGENT%20QTKD2/bi_reporting_agent.py) và [universal_orchestrator.py](file:///Users/hathuyduong/AGENT%20QTKD2/universal_orchestrator.py):
1. **Tiếp nhận tài liệu & Dataset** (`POST /api/bi/analyze-context`).
2. **Đọc hiểu đề bài & Trích xuất Requirement Specification** (`business_objective`, `business_questions`, `required_kpis`).
3. **Kiểm tra 6 chiều chất lượng dữ liệu & Semantic Mapping** (ánh xạ khái niệm trong đề với tên cột thật + **Conflict Detection**: cảnh báo ngay nếu đề hỏi Lợi nhuận nhưng Dataset không có cột chi phí/giá vốn).
4. **Xây dựng & Xác nhận Phương án phân tích (HITL)** trước khi chạy.
5. **Tính toán KPI & Thống kê xác định** bằng Python (`Decimal`, `Statistics`) và đối chiếu độc lập **SQLite3** (`diff = 0`), kết hợp **Quản lý công thức KPI tùy chỉnh** (`GET/POST /api/bi/kpis`).
6. **Sinh Insight 5 lớp & Dự báo có điều kiện** (chỉ dự báo khi đủ số quan sát & có sai số `MAE / RMSE / WAPE / Bias`; tuân thủ No-Forecast Guardrail khi đề cấm).
7. **Tạo Dashboard 3 cấp độ & Báo cáo đa định dạng** (`DOCX`, `PDF/A4`, `XLSX` có công thức, `IPYNB`, `MD`).
8. **Kiểm định 9 lớp, Data Lineage & Ghi log Giám sát**.

## 4. Kết quả Báo cáo, Dashboard và Insight được tạo ra như thế nào?
- **3 Cấp độ Báo cáo Quản trị**:
  - **Operational Dashboard** *(Quản lý cơ sở)*: số bản ghi, ô thiếu, dòng trùng/xung đột khóa, ngoại lai cần xử lý ngay và bảng chi tiết theo đơn vị.
  - **Tactical Dashboard** *(Quản lý cấp trung)*: so sánh nhóm dẫn đầu/thấp nhất, hệ số biến thiên `CV (%)`, tương quan Spearman/Pearson, kiểm định **One-Way ANOVA** và cảnh báo mâu thuẫn đề–dữ liệu.
  - **Strategic Dashboard** *(Ban Giám đốc)*: kết luận tổng thể Minto, KPI cốt lõi, dự báo 3 kịch bản, điểm kiểm định 3D và khuyến nghị ưu tiên.
- **Insight 5 Lớp (`What` · `Where` · `Why` · `What if` · `What to do`)**: phân tách nhãn **`Fact`** / **`Hypothesis`** / **`Prediction`**, kèm nút **`🔍 Data Lineage`** hiển thị chính xác tệp nguồn, cột, công thức, số dòng và trạng thái kiểm chứng.

## 5. Làm sao kiểm thử, giám sát và đảm bảo kết quả chính xác, ổn định, tiết kiệm chi phí?
- **Kiểm thử tự động**:
  - [agent_evaluator.py](file:///Users/hathuyduong/AGENT%20QTKD2/agent_evaluator.py): **8/8 Test chuẩn (`E01–E08`)** kiểm tra CV%, OLS, ANOVA, Dự báo, Dữ liệu bẩn/Key Conflict, Excel `.xlsx`, Cách ly Tenant và Chống bịa số + **Custom Expectation Checker**.
  - [qa_enterprise_engine.py](file:///Users/hathuyduong/AGENT%20QTKD2/qa_enterprise_engine.py): **Quality Center 9 Lớp** (trọng số 100%, cổng chặn lỗi nghiêm trọng, nhật ký phê duyệt HITL) & **Enterprise Readiness Center** (10 nhóm tiêu chí + Benchmark thực tế `100 / 2.000 / 10.000` dòng).
  - [de08_agent_assistant.py](file:///Users/hathuyduong/AGENT%20QTKD2/de08_agent_assistant.py): Bộ **30/30 câu kiểm thử** cho Đề 08 Galaxy Cinema (từ chối `5/5` câu bẫy bảo mật, `0` bịa số).
- **Giám sát & Tối ưu chi phí (`GET /api/bi/monitoring` — `ws-monitoring`)**:
  - Ghi nhận thực tế vào SQLite (`bi_monitoring_logs`): **Execution Time (ms)**, **Success/Error Rate**, **Data Processing Speed (dòng/s)**, **Test Pass Rate**, **Token Usage** và **API Cost (`$0.00000` nhờ động cơ Python/SQLite xác định cục bộ — không tốn chi phí LLM cho phép tính số liệu)**.
