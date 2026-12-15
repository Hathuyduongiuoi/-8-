# BÁO CÁO KIỂM TOÁN MÃ NGUỒN THỰC TẾ & KẾ HOẠCH NÂNG CẤP PA2 (BUSINESS-READY) — DATAPILOT AI

- **Ngày kiểm toán thực tế**: 15/12/2026
- **Phạm vi mã nguồn kiểm toán**: `index.html`, `server_agent_nhom7.py`, `universal_orchestrator.py`, `qa_enterprise_engine.py`, `bi_reporting_agent.py`, `admin_platform_engine.py`, `agent_evaluator.py`, `de08_galaxy_pipeline.py`, `de08_agent_assistant.py`.
- **Nguyên tắc kiểm toán**: Đối chiếu trung thực giữa **đã triển khai thực tế trong mã nguồn** và **khoảng trống cần hoàn thiện để đạt chuẩn PA2 (Business-Ready) / PA3 (Enterprise)** — không thổi phồng năng lực, không bịa chỉ số vận hành chưa đo thực tế.

---

## I. TÓM TẮT HIỆN TRẠNG KIẾN TRÚC & CHỈ SỐ ĐO ĐẠC THỰC TẾ

Hệ thống DataPilot AI hiện đã vượt mức Prototype đơn file và được tách theo kiến trúc **Modular Monolith (PA2 nền tảng)**:

| Module / Tệp nguồn | Vai trò thực tế trong hệ thống | Trạng thái kiểm chứng |
|---|---|---|
| `index.html` (`~1.260 KB` gốc / `~332 KB` Gzip) | Giao diện 2 lớp: Public SEO Website (8 nội dung) + BI Workspace 7 bước + Admin Center | **PASS** (2/2 inline JS pass `jsc`; đã tách 8 ảnh Base64 `2,15 MB` ra `/assets/`) |
| `server_agent_nhom7.py` | HTTP/WSGI Server (Localhost + Vercel), Gzip, RAM ETag Cache, Security Headers, API Router | **PASS** (5/5 test hồi quy PASS; Gzip giảm `-90,3%` so với bản 3,42 MB) |
| `universal_orchestrator.py` | Bộ máy tính toán xác định Python/SQLite3, Chẩn đoán BI/BA theo đề bài (`build_adaptive_diagnostics`), lưu Project cách ly | **PASS** (8/8 bài test `agent_evaluator.py` PASS; `diff = 0` giữa Python & SQLite3) |
| `qa_enterprise_engine.py` | Bộ máy Kiểm định 9 Lớp chi tiết + Chỉ số **DQI 6 chiều (`DQI = Σ w_i × S_i`)** + Critical Rules + Scalability Benchmark | **PASS** (đo thực tế 100 dòng `2,0 ms`, 2.000 dòng `36,4 ms`, 10.000 dòng `258,3 ms`) |
| `admin_platform_engine.py` | Xác thực `PBKDF2-HMAC-SHA256` (120k vòng), RBAC 3 vai trò (`ADMIN/ANALYST/VIEWER`), CMS Blog, Liên hệ, Nhật ký lỗi, Web Vitals | **PASS** (Kiểm chứng live: Unauth `401`, Viewer `403`, Admin `200`) |
| `bi_reporting_agent.py` | Đọc đề bài `.docx`, Semantic Mapping, Chặn Prompt Injection, 5-Layer Insights, 3-Tier Dashboards, Monitoring | **PASS** |
| `de08_galaxy_pipeline.py` & `de08_agent_assistant.py` | Case Study thực tế 4.971.600 dòng (Galaxy Cinema), dự báo HGB 7 ngày (`MAE 5,74 đ%`, `+37,35%` vs Baseline), 30 câu test Agent | **PASS** (5/5 KPI SQLite `diff = 0`, 30/30 Agent Test PASS, 5/5 bẫy PII bị chặn) |

---

## II. LỖI THỰC TẾ ĐÃ PHÁT HIỆN TRONG ĐỢT KIỂM TOÁN & ĐÃ SỬA NGAY

| Mã lỗi | Mức độ | Mô tả lỗi thực tế phát hiện trong mã nguồn | Nguyên nhân gốc | Hành động đã sửa & Xác minh |
|---|---|---|---|---|
| **AUD-01** | **P0 – Nghiêm trọng** | Biểu đồ Bước 4, Bước 5 bị trống và Bước 6 treo ở *"Đang chuẩn bị chẩn đoán..."* (4 ảnh chụp thực tế) | Khi gọn hóa Topbar, nút `#sysOnlinePill` bị gỡ nhưng `DOMContentLoaded` vẫn gọi `document.getElementById('sysOnlinePill').textContent` gây `TypeError`, làm dừng toàn bộ 6 module JS gắn bên trong `DOMContentLoaded` | Đã bọc null-guard `#sysOnlinePill` và đưa toàn bộ 6 module JS ra **phạm vi Global Top-Level** ngoài `DOMContentLoaded`; kiểm chứng `0` missing DOM IDs & `2/2` `jsc` PASS |
| **AUD-02** | **P0 – Nghiêm trọng** | 6 ảnh biểu đồ Đề 08 trên Dashboard bị vỡ hình (`HTTP 500`) | Route `/de08_ket_qua/` gọi `_send_bytes(..., download_name=...)` sai tham số (chữ ký hàm nhận `extra_headers`) | Đã sửa sang `extra_headers` + `Cache-Control: public, max-age=86400`; kiểm chứng live **6/6 ảnh trả HTTP 200 PNG hợp lệ** |
| **AUD-03** | **P0 – Hiệu suất** | `index.html` phình tới `3,42 MB` gây tải chậm trên mạng thực | Nhúng trực tiếp 8 ảnh Base64 (`2,15 MB`) vào CSS/JS và chưa bật Gzip/ETag | Tách toàn bộ 8 ảnh sang `/assets/` (cache 7 ngày + `304 ETag`) và bật nén Gzip tự động → payload truyền tải còn **`332,6 KB` (`-90,3%`)**, `304 ETag` **`0,6 ms`** |
| **AUD-04** | **P1 – Nghiệp vụ** | Cảnh báo `Standardization (Lớp 2): Key Conflicts = 66` trên tệp `28_lai_lo_cua_hang.csv` thiếu giải thích dễ hiểu & không nhận diện tiếng Việt có dấu (`Tháng`, `Lợi nhuận`, `Cửa hàng`) | Thiếu từ khóa có dấu tiếng Việt trong bộ so khớp cột và nút `Xem` chỉ hiện 3 dòng ngắn | Nâng cấp 9-Layer QA giải thích 5 phần chi tiết (phân biệt rõ **Khóa ghép đa kỳ `Tháng × Cửa hàng`** vs trùng mã đơn) + nhận diện chính xác cột tiếng Việt có dấu |
| **AUD-05** | **P1 – Hiển thị** | Còn sót thẻ biểu đồ trống cũ của Đề 09 (`LNG Q3 vs Q4`) trong `ws-dashboard` và nhãn `undefined%` ở HITL Topbar | Chưa ẩn hoàn toàn khối `ovTrendChart` cũ và không kiểm tra `typeof quarantine_pct === 'number'` | Đã ẩn sạch khối legacy Đề 09 trống và chuẩn hóa nhãn trạng thái Topbar |

---

## III. BẢNG ĐỐI CHIẾU 10 NHÓM VẤN ĐỀ CHIẾN LƯỢC VS MÃ NGUỒN HIỆN TẠI (PA2 GAP MATRIX)

| # | Nhóm vấn đề | Ưu tiên | Đã có trong mã nguồn hiện tại | Khoảng trống thực tế cần làm để chốt PA2 → PA3 | KPI nghiệm thu mục tiêu |
|---|---|---|---|---|---|
| 1 | **Hiệu suất (Performance)** | P0 | Tách ảnh `/assets/`, Gzip (`-90,3%`), RAM ETag Cache, `loading="lazy"`, Global Loader, thu thập Web Vitals (`LCP/INP/CLS`) | Cần tách JS/CSS khỏi `index.html` thành file bundle tĩnh riêng; thêm Async Job Queue (Celery/RQ + Redis) cho file > 100.000 dòng | `LCP ≤ 2,5s`, `INP ≤ 200ms`, `CLS ≤ 0,1`, API P95 `≤ 2s` |
| 2 | **UI / UX & Hai chế độ** | P0 | Quy trình **7 bước độc lập**, khóa bước, nút `Qua bước tiếp theo` lớn, chuyển nhanh **🎓 Assignment Mode vs 🏢 Enterprise Mode**, biểu đồ chuẩn nhãn trục/đơn vị | Cần kiểm thử khả năng sử dụng (Usability Testing) với 5–10 người dùng thật để đo `Task Completion Rate` và `SUS` | `Task Completion ≥ 90%`, `SUS ≥ 80/100` |
| 3 | **Chất lượng Dữ liệu (DQI)** | P0 | **DQI 6 chiều (`Σ w_i × S_i`)** + Ngưỡng 4 mức + **Critical Rules** chặn file 0 dòng / thiếu cột chi phí + Cảnh báo trùng file theo mã băm | Cần bổ sung trình cấu hình quy tắc chất lượng tùy biến theo ngành (Bán lẻ / Tài chính / Nhân sự) và xuất file dữ liệu sạch sau sửa trực tiếp | `100% Critical Rules` thực thi, `0` lỗi bị che bởi điểm DQI |
| 4 | **Quản trị & RBAC** | P1 | `PBKDF2-SHA256`, phiên HMAC `HttpOnly`, RBAC 3 vai trò (`ADMIN/ANALYST/VIEWER`), 7 tab Admin Center (Users, Data, Reports, CMS, Contacts, Logs, Acceptance) | Cần thêm **Data-Level Security** (phân quyền dữ liệu theo phòng ban/chi nhánh) và **MFA / SSO** ở giai đoạn PA3 | `100%` thao tác Admin ghi Audit Log; `0` truy cập trái quyền |
| 5 | **Nội dung Website** | P1 | Đủ 8 trang nội dung (Trang chủ, Giới thiệu, Tính năng, HDSD 7 bước, Bảng giá, Blog CMS, Liên hệ SQLite, Chính sách Bảo mật & Điều khoản) | Bổ sung thư viện Case Study theo 3 ngành (Bán lẻ, Tài chính, Nhân sự) có ảnh chụp Dashboard thật và ROI Calculator tương tác | Organic Engagement, tỷ lệ gửi Form Liên hệ/Demo |
| 6 | **SEO Kỹ thuật** | P2 | `Meta Title/Desc/Keywords`, Open Graph, `H1→H3`, `100% Alt`, `JSON-LD (SoftwareApplication + FAQPage)`, `/robots.txt`, `/sitemap.xml` | Tách URL sạch riêng biệt cho Public Landing vs Private App (chặn index toàn bộ khu vực đăng nhập/dữ liệu riêng bằng `X-Robots-Tag: noindex`) | 100% trang công khai được index; 0 trang dữ liệu riêng bị index |
| 7 | **Bảo mật & Riêng tư** | P0 | PBKDF2-SHA256, Security Headers (`X-Frame-Options`, `nosniff`, `Referrer-Policy`), Tenant Isolation (`X-Tenant-Id`), Anti-PII (5/5 PASS), Anti-Prompt-Injection | Bắt buộc bổ sung **Rate Limiting** chống brute-force đăng nhập, **HTTPS TLS** tại Reverse Proxy/Cloud, mã hóa dữ liệu lúc nghỉ (AES-256) và quy trình Backup/Restore có kiểm thử RPO/RTO | `0` truy cập chéo Tenant; kiểm thử hồi phục đạt RPO/RTO |
| 8 | **Kiến trúc & Mở rộng** | P1 | Backend đã tách thành 7 module Python chuyên biệt (Modular Monolith) | Frontend vẫn tập trung trong 1 tệp `index.html` (`1,26 MB`) — cần tách thành `styles/`, `js/modules/` để nhiều lập trình viên dễ bảo trì; chuyển SQLite → PostgreSQL khi > 50 người dùng đồng thời | Tách Frontend modular + Load Test chịu tải đồng thời |
| 9 | **Độ tin cậy AI & Insight** | P0 | Tính toán 100% Python/SQLite3 (`diff = 0`), Chẩn đoán 6 chế độ theo đề bài, tách bạch `FACT` vs `HYPOTHESIS`, cảnh báo thiếu cột (0% bịa số), `8/8` Evaluator & `30/30` Đề 08 PASS | Mở rộng bộ Golden Dataset kiểm thử tự động lên 30–50 tình huống đa ngành (Bán lẻ, Tài chính, Nhân sự, Học thuật) chạy CI tự động trước mỗi bản phát hành | `Numerical Accuracy = 100%`, `Hallucination Rate = 0%` |
| 10 | **Báo cáo & Lưu trữ** | P1 | Workspace cách ly theo `Project ID` + `project_versions` trong SQLite; xuất Word (`.docx`), Excel công thức (`.xlsx`), Notebook (`.ipynb`), Markdown (`.md`) | Bổ sung chính sách vòng đời lưu trữ (retention policy), nén file tải lên lớn lên Object Storage (S3/GCS) thay vì lưu trong SQLite | Tỷ lệ lưu & truy xuất báo cáo `≥ 99%`, `0` mất dữ liệu |

---

## IV. KẾ HOẠCH HÀNH ĐỘNG GIAO VIỆC NGAY (4 SPRINT ĐẠT CHUẨN PA2 — BUSINESS-READY)

1. **Sprint 1 (Tuần 1–2) — Củng cố P0 & Kiểm thử tải**:
   - Chạy kiểm thử tự động toàn bộ 12 tình huống bắt buộc (file rỗng, file 100k–1M dòng, sai định dạng, thiếu cột, mất kết nối, quay lại bước trước, tranh chấp quyền).
   - Bổ sung Rate Limiting trên `/api/auth/login` và `/api/universal/execute`, bật `X-Robots-Tag: noindex` cho mọi route `/api/*`.
2. **Sprint 2 (Tuần 3–5) — Tách Modular Frontend & Cá nhân hóa 2 Chế độ**:
   - Tách `index.html` thành `static/css/design-system.css` + `static/js/{workflow,charts,diagnostic,admin}.js` để bảo trì sạch và giảm kích thước HTML chính xuống `< 80 KB`.
   - Hoàn thiện trải nghiệm riêng cho **Assignment Mode** (bài tập/kiểm định) và **Enterprise Mode** (KPI/phòng ban/báo cáo lãnh đạo).
3. **Sprint 3 (Tuần 6–8) — Chuyển Database & Lưu trữ Sản xuất**:
   - Chuyển lớp lưu trữ từ SQLite cục bộ sang **PostgreSQL** (kèm Row-Level Tenant Isolation) + **Object Storage** (S3/R2) + lịch Backup hàng ngày có kiểm thử khôi phục (RPO/RTO).
4. **Sprint 4 (Tuần 9–12) — Pilot Doanh nghiệp & Nghiệm thu ROI**:
   - Triển khai thử nghiệm có kiểm soát (Pilot 30 ngày) tại 1 doanh nghiệp thực tế (Bán lẻ hoặc Tài chính), đo thời gian lập báo cáo trước/sau, tỷ lệ sai lệch số liệu, điểm SUS và đánh giá ROI thực tế trước khi quyết định đầu tư lên PA3.
