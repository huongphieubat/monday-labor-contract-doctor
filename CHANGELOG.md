# Nhật ký thay đổi (CHANGELOG)

## [0.1.0-stage0.m03] - 2026-12-18

### Giai đoạn 0 - Mốc 0.3 (Bộ 12 Phiếu quy phạm lõi 10 chiều, trình kiểm định tất định và gói đọc luật mù)

- Rà soát trọn chuỗi sửa đổi Bộ luật Lao động số 45/2019/QH14 và Nghị định số 145/2020/NĐ-CP giai đoạn 2021 - 2026 (gồm Luật số 71/2025/QH15, Luật số 113/2025/QH15, Luật số 124/2025/QH15, Luật số 52/2026/QH16, Nghị định số 35/2022/NĐ-CP, Nghị định số 129/2025/NĐ-CP, Nghị định số 283/2026/NĐ-CP, Văn bản hợp nhất số 02/2026/VBHN-NĐ-BTP hợp nhất Nghị định số 311/2026/NĐ-CP, Nghị định số 293/2025/NĐ-CP và Nghị định số 399/2026/NĐ-CP), xác nhận hiệu lực nguyên văn cho toàn bộ các điều khoản dùng trong 12 quy tắc lõi.
- Lập đủ 12 Phiếu quy phạm tầng T2 theo 03 lô (`FORM-01`, `FORM-03A`, `FORM-03B`, `FORM-04`; `BAN-01`, `BAN-02`, `TV-01`, `TV-02`; `TV-03`, `TV-04`, `LG-01`, `LG-02`) tại `rulepacks/vn-2026/legal_rule_cards_core12.json` khớp 100% lược đồ 10 chiều `legal_rule_cards_hdld.schema.json` với 53 đoạn trích khớp nguyên văn bản `.docx` gốc và 48 phản ví dụ hợp pháp (`04` phản ví dụ/Phiếu).
- Trích xuất kho 85 Điều nguyên văn có khóa SHA-256 từ 09 tệp `.docx` gốc (`rulepacks/vn-2026/data/legal_source_articles_core12.json`) và xây dựng bộ kiểm định không phụ thuộc thư viện ngoài `scripts/kiem_quy_pham_10_chieu.py` (kiểm schema 10 chiều, khóa trích dẫn `DOC_CODE:CITATION`, đối chiếu nguyên văn theo đúng Điều nguồn, kiểm `amountSubject` và quy tắc nhân đôi mức phạt tổ chức, kiểm tối thiểu 03 phản ví dụ/Phiếu T2, cấm cơ quan đã giải thể Bộ/Sở LĐ-TB&XH, tự kiểm 20/20 ca tiêm lỗi đạt 100%) nối trực tiếp vào `.github/workflows/ci-release.yml`.
- Xuất 02 gói bàn giao tách biệt ranh giới tường lửa: Gói đọc luật mù độc lập cho Claude (`docs/Goi_Doc_Luat_Mu_12_Quy_Tac_Loi_Cho_Claude.md`, không chứa bất kỳ Phiếu hay kết luận nào của Antigravity) và Gói Phiếu đối chiếu sau đọc luật mù (`rulepacks/vn-2026/legal_rule_cards_core12.json` kèm `docs/Bao_cao_Moc_0.3_12_Phieu_Quy_Pham_Loi_Antigravity.md`), đồng thời tải lên thư mục Google Drive của dự án.

## [0.1.0-stage0.m02] - 2026-12-18

### Giai đoạn 0 - Mốc 0.2 (Bản thử dọc Chrome MV3 dưới CSP chặt)

- Khởi tạo tiện ích Chrome Manifest V3 (`manifest.json`, `background/service-worker.js`) với `"permissions": []`, không có `host_permissions` và CSP chặt (`script-src 'self'; worker-src 'self'; connect-src 'self'; object-src 'none'`).
- Đóng gói nội bộ `pdfjs-dist@4.10.38` (`vendor/pdfjs/`: `pdf.min.mjs`, `pdf.worker.min.mjs`, `cmaps/`, `standard_fonts/`) với cấu hình bắt buộc `isEvalSupported: false`.
- Xây dựng lõi xử lý tách biệt hoàn toàn khỏi API `chrome.*`:
  - `core/docx-parser.js`: giải nén ZIP bằng `DecompressionStream('deflate-raw')`, dựng văn bản ở trạng thái đã chấp nhận thay đổi (bỏ `<w:del>`, giữ `<w:ins>`), đếm `<w:ins>`/`<w:del>`/`comments.xml`, hỗ trợ bảng lồng và chuẩn hóa NFC.
  - `core/pdf-parser.js`: dựng dòng theo tọa độ `(x, y)`, phát hiện PDF hai cột bằng quét khe dọc (vertical gutter sweep), chặn 100% PDF quét (`BLOCKED_SCANNED_PDF`) và PDF lỗi bảng mã TCVN3/VNI (`BLOCKED_ENCODING_ERROR`).
  - `core/text-quality.js` và `core/document-loader.js`: chuẩn hóa NFC và nhận diện chỗ trống `PLACEHOLDER_BLANK`.
- Kiểm chứng thực tế trên Google Chrome headless dưới tiêu đề CSP chặt: 5/5 tệp định dạng khó xử lý đúng kỳ vọng với 0 lỗi console và 0 lỗi CSP; ghi nhận điều chỉnh kỹ thuật `connect-src 'self'` để `pdf.js` nạp được `cmaps` và `standard_fonts` nội bộ trong khi vẫn chặn 100% kết nối mạng ngoài.
- Bổ sung cổng kiểm tra kỹ thuật `scripts/kiem_e2_hdld_mv3.py` (8/8 tiêu chí E2) và bộ kiểm thử tự động `tests/run_tests.mjs` (6/6 ca đạt) vào pipeline CI.

## [0.1.0-stage0.m01] - 2026-12-18

### Giai đoạn 0 - Mốc 0.1 (Khởi tạo kho và dữ liệu địa bàn)

- Khởi tạo kho mã `huongphieubat/monday-labor-contract-doctor` với phân vai tường lửa: Antigravity triển khai, Claude giám sát và kiểm toán độc lập.
- Đưa vào bản kế hoạch chốt triển khai `docs/Ke_hoach_Plugin_ra_soat_HDLD_v1.0.md`.
- Thiết lập lược đồ Phiếu quy phạm 10 chiều (`rulepacks/vn-2026/legal_rule_cards_hdld.schema.json`) hỗ trợ phân tầng T1/T2, `definitionRef`, `conductTiming`, `dualDateEvaluation` và `reviewLog`.
- Xây dựng script tất định `scripts/tach_dia_ban_luong_toi_thieu.py` tách trực tiếp Phụ lục địa bàn từ bản `.docx` gốc của Nghị định 293/2025/NĐ-CP (34 tỉnh/TP, 1.642 đơn vị tường minh) và Nghị định 399/2026/NĐ-CP (34 tỉnh/TP, 1.609 đơn vị tường minh), đối chiếu chính xác 7/34 tỉnh/TP đổi phân vùng từ 01/01/2027 và ghi nhận minh bạch 04 lỗi đánh máy của tệp gốc.
- Thiết lập hạ tầng QA/CI (`.github/workflows/ci-release.yml`, `defect_ledger.json`, `watchlist_manifest.json`, `scripts/kiem_sha256_manifest.py`, `scripts/tinh_thong_ke_kiem_dinh.py`, `scripts/kiem_cong_6_ui.py`) với cổng SHA-256 `audit_manifest.json` ở chế độ cưỡng chế chặn (blocking).
