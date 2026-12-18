# MONDAY Labor Contract Doctor

Tiện ích trình duyệt (Chrome Manifest V3) chạy hoàn toàn cục bộ trên máy người dùng để sàng lọc hợp đồng lao động, hợp đồng thử việc và phụ lục hợp đồng lao động theo pháp luật Việt Nam (mốc cập nhật 2026 đến 2027).

## Nguyên tắc thiết kế cốt lõi

- **Không dùng AI, không kết nối mạng ngoài:** toàn bộ quy tắc đánh giá là tất định; tiện ích khai báo `"permissions": []`, không xin `host_permissions` và khóa CSP `default-src 'self'; script-src 'self'; worker-src 'self'; connect-src 'self'; object-src 'none'` (chỉ cho phép `pdf.js` đọc bảng mã `cmaps` và phông nội bộ trong gói tiện ích, chặn 100% kết nối ra ngoài).
- **Bảo vệ dữ liệu cá nhân:** tệp hợp đồng chỉ đọc trong bộ nhớ tạm của trang rà soát; ẩn danh dữ liệu cá nhân bật mặc định khi xuất báo cáo.
- **Tách lõi khỏi API của Chrome:** phần lõi xử lý (`core/`) và giao diện (`app/`) không gọi `chrome.*`, sẵn sàng đóng gói thêm phiên bản HTML chạy cục bộ nếu cần.
- **Kiểm soát chất lượng theo chuẩn RCA:** Phiếu quy phạm 10 chiều (phân tầng T1/T2), đối chiếu nguyên văn 100% với bản gốc pháp luật, đọc luật mù độc lập hai tác tử (Antigravity triển khai, Claude giám sát), sổ lỗi `defect_ledger.json`, theo dõi văn bản `watchlist_manifest.json`, và quy trình CI cưỡng chế kiểm SHA-256 (`audit_manifest.json` ở chế độ blocking).

## Tài liệu, bản thử dọc và dữ liệu nền (Giai đoạn 0 - Mốc 0.1, 0.2 & 0.3)

- Bản thử dọc MV3 (đọc `.docx` + `pdf.js` không eval): `manifest.json`, `background/service-worker.js`, `core/`, `app/`, `vendor/pdfjs/`, `tests/run_tests.mjs`, `scripts/kiem_e2_hdld_mv3.py`
- Bộ 12 Phiếu quy phạm lõi 10 chiều (T2), kho Điều nguồn có khóa SHA-256 và bộ kiểm định tất định:
  - `rulepacks/vn-2026/legal_rule_cards_hdld.schema.json`
  - `rulepacks/vn-2026/legal_rule_cards_core12.json`
  - `rulepacks/vn-2026/data/legal_source_articles_core12.json`
  - `scripts/kiem_quy_pham_10_chieu.py`
  - `docs/Goi_Doc_Luat_Mu_12_Quy_Tac_Loi_Cho_Claude.md`
  - `docs/Bao_cao_Moc_0.3_12_Phieu_Quy_Pham_Loi_Antigravity.md`
- Kế hoạch chốt triển khai v1.0: `docs/Ke_hoach_Plugin_ra_soat_HDLD_v1.0.md`
- Đối chiếu Phụ lục địa bàn lương tối thiểu 2026 và 2027: `docs/Doi_chieu_Phu_luc_dia_ban_ND293_va_ND399.md`
- Dữ liệu địa bàn lương tối thiểu có phiên bản:
  - `rulepacks/vn-2026/data/regions_nd_293_2025.json` (áp dụng 01/01/2026 đến 31/12/2026)
  - `rulepacks/vn-2026/data/regions_nd_399_2026.json` (áp dụng từ 01/01/2027)
- Sổ theo dõi lỗi (E3): `defect_ledger.json`
- Danh mục văn bản theo dõi (E6): `watchlist_manifest.json`

## Miễn trừ trách nhiệm

Công cụ chỉ hỗ trợ sàng lọc tự động theo bộ quy tắc có phiên bản và không thay thế ý kiến tư vấn của luật sư hoặc thẩm quyền tuyên bố hợp đồng vô hiệu của Tòa án nhân dân theo Điều 50 Bộ luật Lao động số 45/2019/QH14.
