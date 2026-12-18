# Nhật ký thay đổi (CHANGELOG)

## [0.1.0-stage0.m01] - 2026-12-18

### Giai đoạn 0 - Mốc 0.1 (Khởi tạo kho và dữ liệu địa bàn)

- Khởi tạo kho mã `huongphieubat/monday-labor-contract-doctor` với phân vai tường lửa: Antigravity triển khai, Claude giám sát và kiểm toán độc lập.
- Đưa vào bản kế hoạch chốt triển khai `docs/Ke_hoach_Plugin_ra_soat_HDLD_v1.0.md`.
- Thiết lập lược đồ Phiếu quy phạm 10 chiều (`rulepacks/vn-2026/legal_rule_cards_hdld.schema.json`) hỗ trợ phân tầng T1/T2, `definitionRef`, `conductTiming`, `dualDateEvaluation` và `reviewLog`.
- Xây dựng script tất định `scripts/tach_dia_ban_luong_toi_thieu.py` tách trực tiếp Phụ lục địa bàn từ bản `.docx` gốc của Nghị định 293/2025/NĐ-CP (34 tỉnh/TP, 1.642 đơn vị tường minh) và Nghị định 399/2026/NĐ-CP (34 tỉnh/TP, 1.609 đơn vị tường minh), đối chiếu chính xác 7/34 tỉnh/TP đổi phân vùng từ 01/01/2027 và ghi nhận minh bạch 04 lỗi đánh máy của tệp gốc.
- Thiết lập hạ tầng QA/CI (`.github/workflows/ci-release.yml`, `defect_ledger.json`, `watchlist_manifest.json`, `scripts/kiem_sha256_manifest.py`, `scripts/tinh_thong_ke_kiem_dinh.py`, `scripts/kiem_cong_6_ui.py`) với cổng SHA-256 `audit_manifest.json` ở chế độ cưỡng chế chặn (blocking).
