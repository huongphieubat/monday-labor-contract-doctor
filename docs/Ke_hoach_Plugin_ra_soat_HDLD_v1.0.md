# Kế hoạch nghiên cứu và xây dựng tiện ích trình duyệt rà soát hợp đồng lao động (bản 1.0, bản chốt triển khai)

Ngày lập bản đầu: 14/12/2026. Ngày chốt bản 1.0: 18/12/2026. Trạng thái: **đã chốt để triển khai Giai đoạn 0**, sau hai vòng phản biện chéo (bản 0.3 ngày 16/12/2026 và bản 0.4 ngày 18/12/2026), đối chiếu toàn diện với `Danh_gia_bao_cao_RCA_va_ke_hoach_phong_ngua.md` và đối chiếu nguyên văn toàn bộ văn bản trong kho Drive "Văn bản pháp luật" (`16_Lao động và việc làm`).

Tài liệu đi theo thứ tự đã thống nhất: đánh giá khả thi (Mục 1 đến Mục 3), khung pháp lý hiện hành đến ngày 18/12/2026 (Mục 4), thiết kế chuyên môn pháp lý (Mục 5), thiết kế kỹ thuật và kiểm soát chất lượng (Mục 6), phương pháp kiểm định độ chính xác (Mục 7), lộ trình triển khai kèm chủ sở hữu (Mục 8), Phụ lục A nguyên văn căn cứ đã đối chiếu (Mục 9) và trạng thái chốt các câu hỏi mở (Mục 10). Mọi viện dẫn pháp lý trong tài liệu đều lấy từ nguyên văn bản gốc trong kho Drive; không dùng nguồn thứ cấp làm căn cứ.

Tài liệu tham chiếu từ dự án plugin website: `PRD_Web_Legal_Doctor_V1.4.md`, `Bao_Cao_Kiem_Dinh_Thuc_Dia_Va_Quyet_Dinh_GA_Pha3.md`, `Danh_gia_phan_bien_Plugin_ra_soat_phap_ly.md`, `Danh_gia_bao_cao_RCA_va_ke_hoach_phong_ngua.md`, `Danh_gia_plugin_thanh_pham_v1.4.0.md`, `Danh_gia_plugin_thanh_pham_v1.4.1.md`, `Bao_Cao_AI_Cham_Phieu_Buoc_BC.md` và kho mã nguồn `monday-web-legal-doctor`.

---

## 0. Các quyết định đã chốt và lịch sử hoàn thiện

### 0.1. Các quyết định sản phẩm của người dùng (Q1 đến Q11)

| # | Quyết định đã chốt (14/12/2026) | Áp dụng trong kế hoạch |
|---|---|---|
| Q1 | Người dùng là doanh nghiệp: chủ doanh nghiệp, người phụ trách nhân sự | Mục 2.1; ngôn ngữ báo cáo viết cho người không chuyên luật nhưng vẫn giữ căn cứ nguyên văn cho đơn vị tư vấn (Mục 5.6) |
| Q2 | Sản phẩm là tiện ích trình duyệt người dùng tự tải và cài; mở trang riêng của tiện ích, đưa từng file hợp đồng vào, rà soát, xuất báo cáo để tự sửa hoặc gửi đơn vị tư vấn | Kiến trúc tiện ích Chrome Manifest V3 không có quyền mạng (Mục 6) |
| Q3 | Công cụ rà từng file một, không rà hàng loạt ở bản đầu | Bộ hợp đồng mẫu ở Mục 7 chỉ dùng cho nhóm dự án kiểm thử độ chính xác trước phát hành |
| Q4 | Kết quả rà gồm bốn phần: điều khoản có dấu hiệu trái quy định, căn cứ, rủi ro bị phạt, gợi ý sửa | Mỗi phát hiện hiển thị thành một khối gồm đủ bốn phần; phần rủi ro bị phạt nêu rõ hành vi bị phạt xảy ra khi giao kết hay khi thực hiện (Mục 5.3) |
| Q5 | Danh sách quy tắc lõi qua phản biện chéo trước khi chốt | Đã hoàn tất hai vòng phản biện (v0.3, v0.4) và chốt 12 quy tắc lõi Giai đoạn 0 cùng danh mục đầy đủ tại Mục 5.4 |
| Q6 | Không có người ký xác nhận, vì đây là công cụ sàng lọc tự động, không phải ý kiến pháp lý của cá nhân cụ thể | Thay `verifiedBy` bằng `reviewLog` (đối chiếu nguyên văn tự động, đọc luật mù độc lập hai tác tử, sổ phản ví dụ) và nêu rõ giới hạn ở RR7 |
| Q7 | Không dùng AI, không truy xuất nguồn ngoài | Toàn bộ kiểm tra là quy tắc tất định; `"permissions": []`; CSP chặn mọi kết nối mạng (Mục 6). Vùng xám chuyển thành danh mục tự kiểm |
| Q8 | Có mô-đun hợp đồng lao động điện tử nếu đủ văn bản | Kho Drive đã có đủ bộ ba văn bản (`NĐ 337/2025/NĐ-CP`, `TT 08/2026/TT-BNV`, `NQ 44/2026/NQ-CP`); chốt mô-đun ĐT ở Giai đoạn 1 dạng danh mục tự kiểm phân mốc thời gian (Mục 6.5) |
| Q9 | Cài tiện ích vào Chrome và dùng trang rà soát riêng của tiện ích | Không chèn vào website khác, không xin quyền đọc tab hay trang web |
| Q10 | Bản đầu không đọc ảnh chụp và PDF quét | Không tích hợp OCR; nhận diện và từ chối rõ tệp PDF không có lớp chữ hoặc lỗi bảng mã (Mục 6.2) |
| Q11 | Không có hợp đồng thật và không có chuyên gia lao động; kiểm thử bằng mẫu công khai, hợp đồng cài lỗi, ca đối kháng và hai tác tử chấm độc lập | Thiết kế kiểm thử tách tập phát triển (Dev) và tập giữ kín (Holdout), có tường lửa vai trò và giới hạn minh bạch (Mục 7) |

### 0.2. Tổng hợp hoàn thiện từ bản 0.3 đến bản chốt 1.0

1. **Vòng 1 (v0.3 lên v0.4, ngày 16 đến 17/12/2026):** bổ sung ba trường hồ sơ (`documentType`, `workScheduleBasis`, `socialInsuranceContext`); điền toàn bộ khung chế tài từ nguyên văn NĐ 283/2026/NĐ-CP và NĐ 330/2026/NĐ-CP; siết mức Đỏ chỉ dành cho nhóm A khi đã xác nhận số; thêm đọc luật mù độc lập, sổ phản ví dụ, tường lửa vai trò; thêm bản dựng thử dọc dưới CSP chặt, xử lý thay đổi được theo dõi (track changes), PDF nhiều cột/lỗi bảng mã, trạng thái `PLACEHOLDER_BLANK`, tách lõi khỏi API Chrome; bịt ba lỗ hổng dữ liệu cá nhân (kể cả kênh góp ý khử nhận dạng khóa cứng).
2. **Vòng 2 chốt bản 1.0 (ngày 18/12/2026, đối chiếu với `Danh_gia_bao_cao_RCA_va_ke_hoach_phong_ngua.md` và kho Drive mới nhất):**
   - Nâng Phiếu quy phạm lên **10 chiều** (bổ sung Chiều 10 `conductTiming`: hành vi đang diễn ra hay đã kết thúc, và tách trường `definitionRef` ở Chiều 2); phân tầng **T1 (4 đến 5 chiều)** cho nhóm D mức Xám và **T2 (đủ 10 chiều)** cho nhóm Đỏ/Vàng để tránh lạm phát quy trình.
   - Chuẩn hóa toàn bộ bảng quy tắc Mục 5.4 theo **05 giá trị `penaltyStatus`** loại trừ lẫn nhau; tách các quy tắc còn vi phạm nguyên tắc một hành vi một khung chế tài (`TG-03` thành `TG-03A` và `TG-03B`; `CD-04` thành `CD-04A` và `CD-04B`); tách đủ 03 khung phạt của `DL-01`.
   - Giải đáp dứt điểm 03 câu hỏi mở của bản 0.4: chốt `FORM-03B` là `no-provision-found`; chốt quy tắc đồng bộ BHXH, BHYT, BHTN khi ký nhiều hợp đồng lao động kèm nghĩa vụ đóng BHTNLĐ-BNN theo từng hợp đồng và tách nhánh `BH-01B`; hiệu đính chính xác danh mục tệp tái dùng từ kho mã `monday-web-legal-doctor`.
   - Cập nhật kho Drive thực tế: đã nạp đầy đủ `Luật số 52/2026/QH16`, `NĐ 337/2025/NĐ-CP`, `TT 08/2026/TT-BNV`, `NQ 44/2026/NQ-CP`, `05/VBHN-BNV`; đã đối chiếu điều khoản thi hành của `NĐ 129/2025/NĐ-CP` (Điều 80) và `NĐ 424/2026/NĐ-CP` (Điều 8); rút gọn Luồng B Giai đoạn 0 của người dùng.
   - Chốt lại phương pháp thống kê ở Mục 7.3 (tính cận dưới Clopper-Pearson 95% trên số cảnh báo Đỏ độc lập cho Precision thay vì chỉ tính trên Recall M2; tách tập M1 thành 60% Dev và 40% Holdout; thống nhất ngưỡng trích xuất `.docx >= 97%`, `.pdf >= 90%` xuyên suốt tài liệu).
   - Khóa cứng Lớp 2 và hạ tầng quản trị theo báo cáo RCA: chuyển Gate kiểm SHA-256 `audit_manifest.json` trong CI thành **cưỡng chế chặn (blocking)**, bổ sung sổ lỗi `defect_ledger.json` (E3), `watchlist_manifest.json` (E6), checklist kỹ thuật `kiem_e2_hdld_mv3.py` (E2 riêng cho HĐLĐ), tập lỗi giữ kín cho script validator, và phân định rõ chủ sở hữu cùng mốc kiểm soát cho từng giai đoạn (E4).

---

## 1. Kết luận khả thi

**Khuyến nghị: triển khai ngay Giai đoạn 0, trong phạm vi đã khóa và tuân thủ điều kiện dừng.** Sản phẩm là tiện ích trình duyệt chạy hoàn toàn cục bộ trên máy người dùng, không dùng AI, không gọi mạng. Doanh nghiệp đưa từng file hợp đồng lao động, hợp đồng thử việc hoặc phụ lục vào, khai thông tin bối cảnh, xác nhận số liệu đã trích và nhận báo cáo liệt kê điều khoản có dấu hiệu không phù hợp quy định kèm căn cứ nguyên văn, rủi ro bị phạt và gợi ý sửa.

Năm cơ sở khẳng định tính khả thi:

1. **Chứng cứ nằm trực tiếp trong văn bản hợp đồng.** Khác với plugin website phải suy đoán từ DOM và thường vướng yếu tố ngoài trình duyệt (dẫn tới 6/7 quy tắc Đỏ MVP ở Pha 3 website có cận dưới precision dưới 90%), ở hợp đồng lao động nhiều vi phạm đọc được trực tiếp từ con số và thời hạn (thời hạn vượt 36 tháng, lương thử việc dưới 85%, mức lương thấp hơn tối thiểu vùng, số ngày nghỉ lễ thấp hơn luật).
2. **Kiến trúc không dùng AI khả thi cho phần lõi, có ranh giới minh bạch.** Các kiểm tra số học, ngày tháng, nội dung chủ yếu và mẫu câu cấm chạy bằng quy tắc tất định có kiểm thử. Phần vùng xám (thỏa thuận không cạnh tranh, bồi hoàn đào tạo, hợp đồng dịch vụ che giấu quan hệ lao động) không suy đoán nghĩa mà chuyển thành danh mục câu hỏi tự kiểm mức Xám (Mục 2.5).
3. **Bối cảnh ngoài văn bản được chuẩn hóa bằng biểu mẫu khai báo.** Các biến số không đọc chắc chắn được từ hợp đồng (vùng lương tối thiểu, trình độ yêu cầu của chức danh, lần ký hợp đồng xác định thời hạn, chế độ giờ làm việc theo ngày hay theo tuần, tình trạng tham gia bảo hiểm xã hội) do người dùng khai ở Mục 5.2; bỏ trống thì quy tắc phụ thuộc tự hạ xuống mức Xám.
4. **Kho nguồn pháp luật đã đầy đủ cho cả chu kỳ chuyển giao 2026 đến 2027.** Kho Drive đã có đầy đủ bản gốc các văn bản thay đổi dày đặc: `NĐ 283/2026/NĐ-CP` (hiệu lực 10/9/2026), `NĐ 393/2026/NĐ-CP` (hiệu lực 05/12/2026), `NĐ 399/2026/NĐ-CP` và mốc bắt buộc `NQ 44/2026/NQ-CP` / `NĐ 337/2025/NĐ-CP` (hiệu lực 01/01/2027), `NĐ 424/2026/NĐ-CP` (hiệu lực 01/02/2027), và `Luật số 52/2026/QH16` (hiệu lực 01/03/2027). Do tiện ích không gọi mạng, mỗi báo cáo in ngày cập nhật căn cứ và tự cảnh báo khi rule pack quá 90 ngày chưa có bản rà mới (Mục 6.4).
5. **Kiểm soát rủi ro trách nhiệm phù hợp với người dùng không chuyên luật.** Điều 50 Bộ luật Lao động số 45/2019/QH14 quy định: *"Tòa án nhân dân có quyền tuyên bố hợp đồng lao động vô hiệu"*. Do đó công cụ không kết luận "hợp đồng vô hiệu" hay "trái pháp luật", chỉ nêu "có dấu hiệu không phù hợp với [căn cứ]" kèm nguyên văn, phân tách rõ hành vi bị phạt khi giao kết với khi thực hiện, và công bố rõ đây là kết quả sàng lọc tự động.

**Điều kiện dừng hoặc thu hẹp (kill criteria) đã chốt:**

| Mốc kiểm soát | Điều kiện dừng hoặc thu hẹp phạm vi |
|---|---|
| Hết Giai đoạn 0 | Không hoàn tất Phiếu quy phạm 10 chiều (có nguyên văn đối chiếu, đọc luật mù độc lập và sổ phản ví dụ) cho ít nhất 10 trên 12 quy tắc lõi; hoặc bản dựng thử dọc MV3 thất bại khi đọc `.docx` / `.pdf` dưới `"permissions": []` và CSP chặt. |
| Hết Giai đoạn 1 | Bộ đọc trích đúng trường số (lương, thời hạn, thời gian thử việc) dưới **97%** với `.docx` hoặc dưới **90%** với `.pdf` có lớp chữ trên tập kiểm thử; hoặc không phát hiện đủ **100%** tệp PDF quét và PDF lỗi bảng mã; hoặc không gom đủ tối thiểu 30 mẫu hợp đồng công khai khác nhau cho nguồn M1 (Mục 7.1). |
| Hết Giai đoạn 2 | Quy tắc nào không đạt đồng thời mọi ngưỡng ở Mục 7.3 (Precision cận dưới 95% từ 90% trên tối thiểu 29 cảnh báo Đỏ độc lập, 0 báo nhầm Đỏ trên tập âm tính đủ cỡ mẫu, Recall đạt chuẩn, kappa từ 0,6 trở lên) thì giữ ở mức Vàng hoặc gỡ khỏi bản phát hành; không hạ tiêu chuẩn để mở Đỏ. |

---

## 2. Đánh giá khả thi chi tiết

### 2.1. Bài toán và đối tượng người dùng

| Nhóm người dùng | Nhu cầu thực tế | Phạm vi phục vụ ở bản 1.0 |
|---|---|---|
| Chủ doanh nghiệp, người phụ trách nhân sự | Rà mẫu hợp đồng, phụ lục, hợp đồng thử việc trước khi ký hoặc ban hành; rà lại khi chính sách đổi (lương tối thiểu từ 01/01/2027, ngày nghỉ lễ từ 01/03/2027); chuẩn bị hồ sơ gửi đơn vị tư vấn | **Nhóm mục tiêu chính.** Ngôn ngữ dễ hiểu, nêu rõ việc gì công cụ chưa kiểm được |
| Đơn vị tư vấn pháp lý nhận báo cáo | Kiểm nhanh các điều khoản doanh nghiệp gửi sang | **Người đọc thứ cấp.** Báo cáo giữ nguyên văn căn cứ, vị trí điều khoản, phiên bản rule pack và ô ghi chú của bên tư vấn |
| Người lao động | Tự kiểm hợp đồng cá nhân trước khi ký | Chưa tối ưu riêng ở bản đầu |

Cách dùng: rà **từng file một**, không rà hàng loạt. Ngoài phạm vi bản đầu: thỏa ước lao động tập thể, nội quy lao động, hợp đồng đưa người lao động Việt Nam đi làm việc ở nước ngoài, hợp đồng làm việc của viên chức và chế độ cán bộ, công chức.

### 2.2. Nhu cầu và giá trị

Các căn cứ pháp lý tạo ra nhu cầu thực tế lặp lại:

- **Chế tài gắn trực tiếp với lỗi soạn hợp đồng:** Khoản 1 Điều 15 Nghị định số 283/2026/NĐ-CP phạt người sử dụng lao động khi *"giao kết không đúng loại hợp đồng lao động với người lao động; giao kết hợp đồng lao động không đầy đủ các nội dung chủ yếu của hợp đồng lao động theo quy định của pháp luật"*, với khung phạt tăng dần theo số người lao động bị vi phạm.
- **Nghĩa vụ rà soát định kỳ khi mức lương tối thiểu thay đổi:** Khoản 3 Điều 5 Nghị định số 399/2026/NĐ-CP quy định *"Người sử dụng lao động có trách nhiệm tổ chức rà soát lại các thoả thuận trong hợp đồng lao động, thoả ước lao động tập thể và các quy chế, quy định của người sử dụng lao động để điều chỉnh, bổ sung cho phù hợp"*.
- **Lộ trình bắt buộc đối với hợp đồng lao động điện tử:** Theo khoản 1 Điều 1 Nghị quyết số 44/2026/NQ-CP, từ ngày **01/01/2027**, việc giao kết hợp đồng lao động điện tử phải đáp ứng đầy đủ điều kiện, phương thức quy định tại Điều 6 Nghị định số 337/2025/NĐ-CP.
- **Thay đổi số ngày nghỉ lễ có hưởng lương:** Theo khoản 8 Điều 1 Luật số 52/2026/QH16 (hiệu lực từ **01/03/2027**), Điều 112 Bộ luật Lao động bổ sung thêm 02 ngày nghỉ lễ, buộc doanh nghiệp rà lại điều khoản nghỉ lễ trong các mẫu hợp đồng liệt kê cố định số ngày.

Khoảng trống cần kiểm chứng thêm bằng khảo sát nhanh: trong Giai đoạn 0 (Luồng B), hỏi nhanh tối thiểu 05 chủ doanh nghiệp hoặc nhân sự để xác nhận định dạng tệp hay dùng (`.docx` hay `.pdf`), chính sách IT có chặn cài tiện ích Chrome không, và 05 nhóm lỗi hay gặp nhất trong thực tế thanh tra hoặc tranh chấp.

### 2.3. So sánh với plugin rà soát pháp lý website

| Khía cạnh | Plugin website (`monday-web-legal-doctor`) | Plugin hợp đồng lao động | Hệ quả thiết kế |
|---|---|---|---|
| Đối tượng kiểm tra | DOM, cookie, tài nguyên mạng của website | Tệp `.docx`, `.pdf` có lớp chữ | Cần bộ đọc OOXML và `pdf.js`, bộ phân đoạn điều khoản; không hỗ trợ ảnh chụp và PDF quét (Q10) |
| Tính quan sát được | Nhiều yếu tố ngoài trình duyệt (hồ sơ online.gov.vn, backend) | Nội dung điều khoản quan sát trực tiếp; bối cảnh (vùng, trình độ, lần ký, bảo hiểm) nằm ngoài văn bản | Bắt buộc có biểu mẫu Hồ sơ hợp đồng (Mục 5.2) và bước người dùng xác nhận số liệu đã trích |
| Kiểu lỗi chính | Thiếu thành phần bắt buộc trên trang | Thỏa thuận trái mức sàn/trần hoặc chứa điều khoản cấm | Không dùng AI (Q7): quy tắc số học/ngày có độ chính xác cao; mẫu câu cấm chỉ đạt tối đa Vàng; vùng xám ở mức Xám |
| Dữ liệu kiểm định | Website công khai, thu thập dễ | Hợp đồng chứa dữ liệu cá nhân nhạy cảm | Kiểm thử bằng mẫu công khai M1 (tách Dev/Holdout), hợp đồng cài lỗi M2 và ca đối kháng M3 (Mục 7) |
| Thời điểm áp dụng luật | Ngày quét website | Ngày hợp đồng có hiệu lực, ngày ký và ngày rà soát | Mã hóa mốc thời gian kép và phân biệt hành vi đã kết thúc (`completed`) với đang diễn ra (`ongoing`) |
| Quan hệ hành vi và chế tài | Hành vi trên trang thường trùng hành vi bị phạt | Điều khoản viết trong hợp đồng khác hành vi bị phạt khi thực hiện | Phần rủi ro bị phạt luôn ghi rõ "bị phạt ngay khi giao kết" hay "nguy cơ bị phạt khi thực hiện" (Mục 5.3) |

### 2.4. Tình trạng kho dữ liệu pháp luật (cập nhật 18/12/2026)

Toàn bộ văn bản lõi cho chu kỳ 2026 đến 2027 (bao gồm `Luật số 52/2026/QH16`, `NĐ 337/2025/NĐ-CP`, `TT 08/2026/TT-BNV`, `NQ 44/2026/NQ-CP`, `05/VBHN-BNV`, `NĐ 424/2026/NĐ-CP`, `NĐ 129/2025/NĐ-CP`) **đều đã có bản gốc trong thư mục Drive `16_Lao động và việc làm`**. Chỉ còn hai việc rà soát bổ trợ trong Giai đoạn 0:

1. **Rà chuỗi sửa đổi của Bộ luật Lao động 2019 và NĐ 145/2020/NĐ-CP:** kho hiện lưu bản gốc năm 2019 (BLLĐ) và năm 2020 (NĐ 145) cùng các luật sửa đổi trực tiếp (`Luật số 52/2026/QH16`). Trước khi khóa trích dẫn 12 Phiếu lõi, kiểm tra đối chiếu xem từ năm 2021 đến 2026 còn luật hay nghị định nào khác sửa điều khoản liên quan tới hợp đồng lao động trong BLLĐ hoặc NĐ 145 hay không (và nạp văn bản hợp nhất nếu cơ quan nhà nước ban hành).
2. **Theo dõi dự thảo nghị định sửa đổi NĐ 145/2020/NĐ-CP:** đưa vào `watchlist_manifest.json` để mở việc cập nhật ngay khi ban hành chính thức.

### 2.5. Phân nhóm năng lực kỹ thuật khi không dùng AI

| Nhóm | Ví dụ điển hình | Phương pháp tất định (không dùng AI) | Mức cảnh báo tối đa bản đầu |
|---|---|---|---|
| A. Số, tỷ lệ và thời hạn | Thời hạn hợp đồng (36 tháng), thời gian thử việc (6/30/60/180 ngày), lương thử việc (85%), lương tối thiểu vùng, giờ làm việc, số ngày nghỉ lễ/năm | Biểu thức chính quy có kiểm thử (kể cả số viết bằng chữ, dấu phân tách, đơn vị ngày và ngày làm việc); so tham số theo mốc ngày trong rule pack | **Đỏ** (chỉ khi người dùng khai đủ hồ sơ, xác nhận số đã trích và quy tắc vượt ngưỡng Mục 7.3) |
| B. Có hay không nội dung bắt buộc | 10 nội dung chủ yếu HĐLĐ (Điều 21 BLLĐ); 06 nội dung chủ yếu HĐ thử việc (khoản 2 Điều 24 BLLĐ) | Phân đoạn theo tiêu đề điều khoản; từ điển tiêu đề và từ khóa; nhận diện chỗ trống `PLACEHOLDER_BLANK` | **Vàng** (dễ gặp trường hợp dẫn chiếu sang nội quy, thỏa ước) |
| C. Điều khoản cấm | Giữ bản chính giấy tờ, đặt cọc/ký quỹ, phạt tiền thay kỷ luật, thỏa thuận không đóng bảo hiểm, buộc làm thêm không cần đồng ý | Danh sách mẫu câu (cụm động từ kết hợp đối tượng) kèm kiểm thử đối kháng và bộ lọc câu phủ định ("không giữ", "không yêu cầu") | **Vàng** (câu phủ định và ngoại lệ tiếng Việt không liệt kê hết được; không bao giờ trả "đạt", chỉ trả "không thấy") |
| D. Vùng xám và yếu tố ngoài văn bản | Bảo vệ bí mật kinh doanh/không cạnh tranh, bồi hoàn đào tạo, bồi thường chấm dứt, dữ liệu cá nhân, HĐLĐ điện tử, hợp đồng dịch vụ có dấu hiệu HĐLĐ | Nhận diện sự xuất hiện chủ đề bằng từ khóa và hiển thị danh mục câu hỏi tự kiểm kèm căn cứ | **Xám** (không kết luận trong mọi trường hợp) |

Mọi phát hiện thuộc nhóm A, B, C đều bắt buộc gắn vị trí đoạn trích gốc (điều, khoản, số trang hoặc khoảng ký tự) để người dùng đối chiếu trực tiếp.

### 2.6. Quản trị rủi ro

| Mã | Rủi ro | Mức | Biện pháp khóa rủi ro |
|---|---|---|---|
| RR1 | Doanh nghiệp hiểu nhầm kết quả là ý kiến pháp lý, sửa theo cảnh báo sai hoặc chủ quan vì công cụ "không thấy lỗi" | Cao | Câu miễn trừ cố định trên mọi báo cáo; nêu rõ giả định đã dùng và mục cố định "Những điều công cụ không kiểm"; không dùng các từ khẳng định "vô hiệu", "trái pháp luật" |
| RR2 | Rò rỉ dữ liệu cá nhân của người lao động (CCCD, lương, tài khoản) | Thấp nếu giữ đúng kiến trúc | `"permissions": []`, CSP `connect-src 'none'`; tệp chỉ nằm trên RAM của trang rà soát; ẩn danh bật mặc định khi xuất báo cáo; nút xuất góp ý kỹ thuật khóa cứng khử nhận dạng (Mục 6.4) |
| RR3 | Luật đổi sau phát hành làm rule pack lạc hậu | Cao | Mỗi quy tắc có `conductValidFrom`, `penaltyValidFrom`, `validTo`, `watchList`; nối `watchlist_manifest.json` với luồng cập nhật kho (E6); tiện ích tự cảnh báo khi rule pack quá 90 ngày chưa rà |
| RR4 | Trích xuất sai số liệu từ bảng hoặc tệp PDF | Trung bình | Bước 4 bắt buộc hiển thị giá trị đã trích cạnh đoạn trích gốc để người dùng xác nhận hoặc sửa tay trước khi tính mức Đỏ; chặn PDF quét và PDF lỗi bảng mã |
| RR5 | Gán nhầm khung phạt giữa hành vi khi giao kết và hành vi khi thực hiện, hoặc nhầm mức cá nhân/tổ chức | Trung bình | Khóa `penaltyTiming` (`khi_giao_ket` / `khi_thuc_hien`), `conductTiming` (`completed` / `ongoing`) và `amountSubject` (`individual` / `org`) trong Phiếu 10 chiều và `rulepack.json` |
| RR6 | Quy tắc không dùng AI bỏ sót điều khoản viết lách | Trung bình | Kiểm thử đối kháng (M3) do tác tử độc lập viết; nhóm C và D không bao giờ trả trạng thái "đạt", chỉ ghi "không phát hiện mẫu câu rủi ro" |
| RR7 | Không có người có chuyên môn pháp lý ký xác nhận quy tắc (quyết định Q6) | Cao | Bù bằng bốn lớp kiểm soát: (1) script đối chiếu nguyên văn bắt buộc cho mọi trích dẫn; (2) Phiếu quy phạm 10 chiều (T2) qua quy trình **đọc luật mù độc lập** giữa hai tác tử khác nhau (Claude và Antigravity) kèm tối thiểu 03 phản ví dụ hợp pháp/quy tắc; (3) tập lỗi giữ kín kiểm chính script validator; (4) báo cáo ghi rõ quy tắc chưa qua luật sư ký duyệt. Vẫn khuyến nghị thuê một lượt rà độc lập trước khi phát hành công khai rộng rãi (không phải điều kiện chặn nội bộ) |

### 2.7. Giới hạn không vượt được

- Công cụ không quan sát được việc thực hiện hợp đồng trên thực tế (lương thực trả, đóng bảo hiểm thực tế, giờ làm thêm thực tế); mọi chế tài thuộc nhóm thực hiện chỉ nêu ở dạng nguy cơ.
- Công cụ không xác minh được thẩm quyền ký của đại diện doanh nghiệp, tính hợp lệ của chữ ký số, tình trạng cấp ID trên Nền tảng hợp đồng lao động điện tử hay tình trạng giấy phép lao động.
- Công cụ không thay thế thẩm quyền tuyên bố hợp đồng vô hiệu của Tòa án nhân dân (Điều 50 BLLĐ).
- Các điều khoản vùng xám (nhóm D) phụ thuộc bối cảnh thực tế và thực tiễn xét xử nên chỉ dừng ở danh mục tự kiểm.

### 2.8. Nguồn lực và thời lượng ước tính

Giai đoạn 0: 2 đến 3 tuần (hai luồng song song, đã rút ngắn vì kho văn bản đã đủ). Giai đoạn 1: 6 đến 8 tuần (phần lớn công sức nằm ở bộ đọc `.docx`/`.pdf`, phân đoạn điều khoản, bộ trích xuất tiếng Việt và bộ đánh giá 2 mốc ngày). Giai đoạn 2: 3 đến 4 tuần (kiểm thử Dev/Holdout, chấm mù độc lập hai tác tử, chốt phát hành). Không phát sinh chi phí thuê chuyên gia bắt buộc theo Q6 và Q11; chi phí chính là công sức dựng bộ mẫu kiểm thử sạch/cài lỗi và chạy hai lượt chấm độc lập.

---

## 3. Áp dụng bài học từ dự án plugin website và Báo cáo đánh giá RCA

| # | Bài học từ dự án website và `Danh_gia_bao_cao_RCA...` | Cách khóa cứng trong dự án hợp đồng lao động |
|---|---|---|
| BH1 | 12/38 lỗi ở website xảy ra khi đọc văn bản **đã có sẵn trong kho** (sai chủ thể, bỏ ngoại lệ, sai dẫn chiếu) | Mọi quy tắc T2 lập Phiếu 10 chiều kèm trường `definitionRef`, chạy **đọc luật mù độc lập** giữa hai tác tử và lập tối thiểu 03 phản ví dụ hợp pháp trước khi viết mã |
| BH2 | Kiến thức nền lạc hậu làm xuất hiện tên cơ quan đã giải thể (nguyên nhân R1) | Mọi tên cơ quan, mức phạt, ngày hiệu lực đều phải trỏ vào bản gốc trong kho: dùng "Bộ Nội vụ", "Giám đốc Sở Nội vụ" theo NĐ 283/2026/NĐ-CP, NĐ 129/2025/NĐ-CP và khoản 16 Điều 1 Luật 52/2026/QH16; cấm ghi Bộ/Sở LĐ-TB&XH như cơ quan hiện hành |
| BH3 | Một quy tắc gộp nhiều hành vi và nhiều khung chế tài (nguyên nhân R2) | Khóa nguyên tắc 1 quy tắc ứng với 1 hành vi và 1 khung chế tài: đã tách `TV-01`/`TV-02`, `TG-02A`/`TG-02B`, `BH-01A`/`BH-01B`, `TG-03A`/`TG-03B`, `CD-04A`/`CD-04B` |
| BH4 | Đặt mức "Auto" và Đỏ trước khi có chuẩn chứng cứ (nguyên nhân R3) | Mọi quy tắc khởi đầu ở mức Vàng; chuẩn chứng cứ viết trước (Mục 5.3); chỉ nhóm A mới được phép xét lên Đỏ sau khi vượt toàn bộ ngưỡng Mục 7.3 |
| BH5 | Nhầm mức phạt cá nhân và tổ chức (`amountSubject`) | Khóa bắt buộc `amountSubject` cho từng quy tắc: NĐ 283/2026/NĐ-CP mặc định mức cá nhân (tổ chức nhân đôi theo khoản 1 Điều 7, trừ danh sách ngoại lệ), còn Mục 6 Chương II NĐ 330/2026/NĐ-CP (gồm Điều 61) mặc định mức tổ chức (cá nhân bằng một nửa theo khoản 1 Điều 7) |
| BH6 | Áp nhầm văn bản mới nhất thay vì chọn theo ngày áp dụng và tình trạng hành vi | Khóa Chiều 9 (mốc thời gian kép `effectiveDate` / `reviewDate`) và Chiều 10 (`conductTiming`: `ongoing` / `completed`), ví dụ lương tối thiểu đổi 01/01/2027, BHTNLĐ-BNN đổi 01/02/2027, ngày nghỉ lễ đổi 01/03/2027 |
| BH7 | Cùng một AI chấm cả hai phiếu A và B khiến hệ số kappa vô giá trị | Bắt buộc hai tác tử khác nhau (Claude và Antigravity) chấm độc lập và lập **tường lửa vai trò**: bên viết mã/regex không được viết mẫu M2, M3; công bố rõ số đo là tham khảo nội bộ |
| BH8 | Tính cỡ mẫu theo số tài liệu thay vì số cảnh báo, hoặc nhầm Recall với Precision (Mục 4.4 RCA) | Tính cận dưới Clopper-Pearson một phía 95% trên **tối thiểu 29 cảnh báo Đỏ độc lập cho Precision** và tập âm tính đủ cỡ mẫu cho FPR; tách tập M1 thành 60% Dev và 40% Holdout |
| BH9 | Quy trình phát hành nằm trong tay chính tác tử nên lách được; Gate SHA-256 ở website còn là optional (Mục 4.2 RCA) | Bản phát hành ZIP chỉ do CI tạo; chuyển Gate kiểm `audit_manifest.json` (chứa SHA-256 từng tệp do tác tử kiểm toán ký) thành **blocking (cưỡng chế fail)** trên nhánh `main` và tag `v*` |
| BH10 | Thiếu danh mục kiểm tra kỹ thuật đặc thù (nhóm N5: 7 lỗi) | Xây dựng script cổng CI riêng `kiem_e2_hdld_mv3.py` kiểm `permissions: []`, CSP `connect-src 'none'`, cấm API mạng, `isEvalSupported: false` cho `pdf.js`, chuẩn hóa NFC, cấm `\b` cạnh chữ tiếng Việt, đồng bộ DOM IDs và đối khớp `PRIVACY.md` |
| BH11 | Ẩn danh khi xuất báo cáo tắt mặc định | Đảo mặc định **ẩn danh = BẬT**; mở rộng danh sách che PII lao động; nút xuất góp ý kỹ thuật khóa cứng chế độ khử nhận dạng |
| BH12 | Lạm phát quy trình và thiếu công cụ theo dõi lỗi/nguồn luật sau phát hành (Mục 4.3 & E3, E4, E6 RCA) | Áp phân tầng T1 (4 đến 5 chiều cho nhóm D Xám) và T2 (10 chiều cho Đỏ/Vàng); duy trì `defect_ledger.json` (E3), `watchlist_manifest.json` (E6), tập lỗi giữ kín cho validator (15 đến 20 lỗi) và bảng chủ sở hữu theo từng giai đoạn (E4) |

---

## 4. Khung pháp lý hiện hành đến ngày 18/12/2026

### 4.1. Nguyên tắc chọn văn bản và đánh giá thời điểm

1. Mọi đánh giá thực hiện theo hai mốc: ngày hợp đồng có hiệu lực (`effectiveDate`) và ngày rà soát (`reviewDate`). Nếu có văn bản mới có hiệu lực giữa hai mốc này (hoặc trong vòng 90 ngày tới kể từ ngày rà soát), công cụ báo rõ cả trạng thái hiện tại lẫn nghĩa vụ điều chỉnh sắp áp dụng.
2. Phân biệt tình trạng hành vi (`conductTiming`): hành vi đã kết thúc trước ngày nghị định xử phạt mới có hiệu lực (`completed`, ví dụ giao kết hợp đồng thiếu nội dung từ năm 2024) không áp khung phạt của NĐ 283/2026/NĐ-CP; hành vi đang diễn ra (`ongoing`, ví dụ tiếp tục trả lương dưới mức tối thiểu hoặc đang giữ bản chính giấy tờ) áp nghị định đang có hiệu lực tại thời điểm phát hiện.
3. Chỉ dùng bản gốc đã có trong kho Drive làm căn cứ; văn bản dự thảo hoặc chưa nạp chỉ ghi trong `watchList` và `watchlist_manifest.json`.
4. Với văn bản hướng dẫn cũ còn hiệu lực (NĐ 145/2020/NĐ-CP, TT 10/2020/TT-BLĐTBXH), tên cơ quan trong báo cáo phải cập nhật theo NĐ 129/2025/NĐ-CP (đến hết 28/02/2027) và Luật số 52/2026/QH16 (từ 01/03/2027).

### 4.2. Danh mục văn bản gốc đã có trong kho Drive và vai trò (đã đối chiếu ngày 18/12/2026)

| Văn bản gốc trong kho `16_Lao động và việc làm` | Hiệu lực (đã đối chiếu điều khoản thi hành) | Vai trò trong tiện ích |
|---|---|---|
| Bộ luật Lao động số 45/2019/QH14 (bản gốc) | Từ 01/01/2021 | Nguồn chính cho toàn bộ quy tắc nội dung |
| Luật số 52/2026/QH16 sửa đổi, bổ sung một số điều của Bộ luật Lao động, Luật Việc làm và một số luật | Từ **01/03/2027** (khoản 1 Điều 6) | Sửa Điều 112 (thêm 02 ngày nghỉ lễ 27/7 và 24/11 cho `TG-03A`), sửa điểm b, d khoản 1 Điều 151 (`NN-01`), thay tên cơ quan thành Bộ Nội vụ tại BLLĐ (khoản 16 Điều 1) |
| Nghị định số 145/2020/NĐ-CP (bản gốc) | Từ 01/02/2021 | Thời hạn báo trước ngành đặc thù và người quản lý doanh nghiệp (Điều 7 cho `CD-01`), hợp đồng vô hiệu từng phần, trợ cấp thôi việc |
| Thông tư số 10/2020/TT-BLĐTBXH | Từ 01/01/2021 | Chi tiết 10 nội dung chủ yếu HĐLĐ (Điều 3 cho `FORM-03A`), thỏa thuận bảo vệ bí mật kinh doanh (Điều 4 cho `BM-01`) |
| Nghị định số 283/2026/NĐ-CP | Từ **10/09/2026** (khoản 1 Điều 66) | Nguồn khung xử phạt chính về lao động và BHXH; khoản 1 Điều 7 quy định mức phạt mặc định là cá nhân, tổ chức gấp 02 lần |
| Nghị định số 293/2025/NĐ-CP | Từ 01/01/2026 đến hết **31/12/2026** | Mức lương tối thiểu vùng và Phụ lục địa bàn năm 2026 (`LG-01`) |
| Nghị định số 399/2026/NĐ-CP | Từ **01/01/2027** (khoản 1 Điều 5) | Mức lương tối thiểu vùng và Phụ lục địa bàn từ 2027 (`LG-01`) |
| Nghị định số 337/2025/NĐ-CP về hợp đồng lao động điện tử | Từ **01/01/2026**; áp dụng giao kết từ 01/07/2026 (khoản 1 Điều 28), điều chỉnh lộ trình bởi NQ 44/2026/NQ-CP | Mô-đun hợp đồng lao động điện tử (`ĐT-01` đến `ĐT-03`): điều kiện Điều 6, thời điểm hiệu lực Điều 7, chuyển đổi hình thức Điều 8 |
| Thông tư số 08/2026/TT-BNV hướng dẫn NĐ 337/2025/NĐ-CP | Từ **01/07/2026** (khoản 1 Điều 23) | Cấp mã định danh (ID) HĐLĐ điện tử, danh mục dữ liệu và báo cáo kết nối Nền tảng (`ĐT-01` đến `ĐT-03`) |
| Nghị quyết số 44/2026/NQ-CP về tháo gỡ khó khăn triển khai HĐLĐ điện tử | Ký 30/10/2026; khoản 1 Điều 1 áp dụng từ **01/07/2026** | Gia hạn chuyển tiếp eContract đến hết **31/12/2026**; bắt buộc đủ điều kiện Điều 6 NĐ 337/2025 từ **01/01/2027** (điểm d khoản 1 Điều 1) |
| Luật Bảo hiểm xã hội (`19/VBHN-VPQH`) và NĐ 158/2025/NĐ-CP | Đang hiệu lực | Đối tượng tham gia BHXH bắt buộc, quy tắc ký nhiều HĐLĐ theo HĐ giao kết đầu tiên (điểm a khoản 5 Điều 2) |
| Luật Bảo hiểm y tế (`40/VBHN-VPQH`) và NĐ 188/2025/NĐ-CP | Đang hiệu lực | Quy tắc ký nhiều HĐLĐ đóng BHYT theo HĐLĐ làm căn cứ tham gia BHXH bắt buộc (điểm b khoản 5 Điều 13) |
| Luật Việc làm số 74/2025/QH15 và NĐ 374/2025/NĐ-CP | Đang hiệu lực | Đối tượng BHTN (Điều 31, không gồm lao động nước ngoài); đồng bộ BHTN với BHXH bắt buộc khi ký nhiều HĐ (đoạn cuối khoản 1 Điều 31, khoản 1 Điều 32; khoản 4 Điều 30 NĐ 374/2025) |
| Luật An toàn, vệ sinh lao động (`14/VBHN-VPQH`), `05/VBHN-BNV` (hợp nhất NĐ 58/2020) và NĐ 424/2026/NĐ-CP | `05/VBHN-BNV` đến hết **31/01/2027**; NĐ 424/2026 từ **01/02/2027** (Điều 8) | Nghĩa vụ đóng Quỹ BHTNLĐ-BNN theo **từng HĐLĐ** khi ký nhiều hợp đồng (khoản 2 Điều 43 Luật ATVSLĐ) và mức đóng theo từng giai đoạn (`BH-01A`, `BH-01B`) |
| Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, NĐ 356/2025/NĐ-CP và NĐ 330/2026/NĐ-CP | Đang hiệu lực | Điều khoản dữ liệu cá nhân người lao động (Điều 25 Luật 91/2025; Điều 61 NĐ 330/2026 với mức phạt tổ chức theo khoản 1 Điều 7) và nghĩa vụ quyền riêng tư của chính công cụ |
| Nghị định số 393/2026/NĐ-CP | Từ **05/12/2026** (khoản 1 Điều 36); thay NĐ 219/2025/NĐ-CP | Người lao động nước ngoài (`NN-01`). Ghi nhận Điều 13 NĐ 283/2026 vẫn dẫn chiếu NĐ 219/2025 |
| Nghị định số 129/2025/NĐ-CP | Từ **01/07/2025** đến **01/03/2027** (Điều 80) | Phân định thẩm quyền quản lý nhà nước 2 cấp ngành Nội vụ trong giai đoạn chuyển tiếp trước khi Luật 52/2026 có hiệu lực |
| Luật Công đoàn (`90/VBHN-VPQH`), Luật số 57/2026/QH16 (sửa Luật ATVSLĐ), Bộ luật Dân sự 91/2015/QH13, Luật Giao dịch điện tử (VBHN 2026) | Luật 57/2026 từ **01/03/2027**; các luật khác đang hiệu lực | Bổ trợ vùng xám (`CD-02`, `BM-01`), hợp đồng điện tử và mô-đun mở rộng Giai đoạn 3 |

### 4.3. Văn bản cần theo dõi trong `watchlist_manifest.json`

| Văn bản / nhóm theo dõi | Tình trạng hiện tại | Ảnh hưởng tới quy tắc |
|---|---|---|
| Văn bản hợp nhất Bộ luật Lao động (sau Luật 52/2026/QH16) và Văn bản hợp nhất NĐ 145/2020/NĐ-CP | Chưa có bản hợp nhất mới | Khóa lại chuỗi trích dẫn khi cơ quan thẩm quyền ban hành |
| Dự thảo nghị định sửa đổi, bổ sung NĐ 145/2020/NĐ-CP (Bộ Nội vụ thẩm định tháng 12/2026) | Dự thảo | Cho thuê lại lao động, điều kiện lao động và báo cáo sử dụng lao động |
| Nghị định sửa đổi Điều 13 NĐ 283/2026/NĐ-CP để cập nhật dẫn chiếu sang NĐ 393/2026/NĐ-CP | Chưa ban hành | Gỡ trạng thái `legacy-pending-replacement` của `NN-01` |

### 4.4. Ba chuỗi hiệu lực bắt buộc phải mã hóa theo mốc ngày

1. **Lương tối thiểu vùng (`LG-01`):** Mức lương tối thiểu tháng vùng I là 5.310.000 đồng theo khoản 1 Điều 3 NĐ 293/2025/NĐ-CP (hết hạn 31/12/2026) và tăng lên 5.700.000 đồng theo khoản 1 Điều 3 NĐ 399/2026/NĐ-CP (từ 01/01/2027). Điểm c khoản 3 Điều 3 NĐ 399/2026 bổ sung thêm *"khu kinh tế đặc biệt, khu thương mại tự do, khu nông nghiệp ứng dụng công nghệ cao"* và thay đổi Phụ lục địa bàn. Bảng địa bàn phải là dữ liệu JSON có phiên bản theo từng nghị định, không viết cứng trong mã.
2. **Số ngày nghỉ lễ có hưởng lương (`TG-03A`):** Đến hết 28/02/2027 áp dụng Điều 112 BLLĐ 2019 (11 ngày/năm). Từ **01/03/2027** áp dụng khoản 8 Điều 1 Luật số 52/2026/QH16 bổ sung ngày 27/7 và 24/11 (13 ngày/năm). Hợp đồng ký trước 01/03/2027 mà liệt kê cố định "11 ngày nghỉ lễ" phải được cảnh báo cần điều chỉnh từ 01/03/2027.
3. **Hợp đồng lao động điện tử (`ĐT-01` đến `ĐT-03`):** Theo điểm b và điểm d khoản 1 Điều 1 NQ 44/2026/NQ-CP, hợp đồng ký từ 01/07/2026 đến hết 31/12/2026 trên nhà cung cấp eContract hoạt động trước 01/07/2026 vẫn có giá trị như văn bản giấy; từ **01/01/2027** bắt buộc đáp ứng đầy đủ Điều 6 NĐ 337/2025/NĐ-CP.

---

## 5. Thiết kế chuyên môn pháp lý

### 5.1. Phạm vi văn bản được rà

Hợp đồng lao động, phụ lục hợp đồng lao động và hợp đồng thử việc. Với văn bản mang tên gọi khác (hợp đồng dịch vụ, hợp đồng cộng tác viên, hợp đồng khoán), tiện ích chỉ chạy một câu hỏi tự kiểm mức Xám theo đoạn hai khoản 1 Điều 13 BLLĐ (*"có nội dung thể hiện về việc làm có trả công, tiền lương và sự quản lý, điều hành, giám sát của một bên"*).

### 5.2. Hồ sơ hợp đồng (Contract Profile)

Người dùng khai các biến số không đọc chắc chắn được từ văn bản. Bỏ trống trường nào thì quy tắc phụ thuộc trường đó tự động hạ xuống mức Xám.

| Trường | Tập giá trị | Dùng cho quy tắc |
|---|---|---|
| `documentType` | Hợp đồng lao động / Hợp đồng thử việc / Phụ lục HĐLĐ / Hợp đồng lao động điện tử / Văn bản tên gọi khác | Phân tuyến `FORM-03A`, `FORM-03B`, `FORM-04`, mô-đun `ĐT-01..03`, kiểm tra khoản 1 Điều 13 BLLĐ |
| `employerRegion` | Tỉnh, xã/phường nơi người sử dụng lao động hoặc chi nhánh hoạt động; có thuộc khu công nghiệp, khu chế xuất, khu kinh tế đặc biệt, khu thương mại tự do, khu công nghệ cao, khu nông nghiệp ứng dụng công nghệ cao | Tra vùng lương tối thiểu theo Phụ lục JSON của NĐ 293/2025 hoặc NĐ 399/2026 (`LG-01`) |
| `jobQualification` | Người quản lý doanh nghiệp / Từ cao đẳng trở lên / Trung cấp, công nhân kỹ thuật, nhân viên nghiệp vụ / Công việc khác | Giới hạn thời gian thử việc (`TV-02`) và thời hạn báo trước 120 ngày (`CD-01`) |
| `contractSequence` | Lần đầu / Lần thứ hai / Từ lần thứ ba trở lên (đối với HĐ xác định thời hạn) | `FORM-02` (điểm c khoản 2 Điều 20 BLLĐ) |
| `employeeStatus` | Người Việt Nam bình thường / Người nước ngoài / Chưa thành niên (15 đến dưới 18 tuổi) / Người cao tuổi / Người khuyết tật / Nghề nặng nhọc, độc hại, nguy hiểm | Ngoại lệ `FORM-02`, ngày nghỉ năm `TG-03B`, `NN-01`, `CTN-01`, `BH-01A` |
| `employerType` | Doanh nghiệp / Doanh nghiệp có vốn nhà nước / Hộ kinh doanh / Cá nhân | Ngoại lệ giám đốc doanh nghiệp vốn nhà nước (`FORM-02`); tính mức phạt `amountSubject` |
| `payForm` | Theo tháng / Theo tuần / Theo ngày / Theo giờ / Theo sản phẩm / Khoán | Quy đổi so với lương tối thiểu tháng hoặc giờ (`LG-01`) |
| `workScheduleBasis` | Theo ngày / Theo tuần | `TG-01` (khoản 2 Điều 105 BLLĐ cho phép tối đa 10 giờ/ngày khi tính theo tuần) |
| `socialInsuranceContext` | Thuộc diện bắt buộc (HĐ chính/đầu tiên) / Đã đóng BHXH, BHYT, BHTN ở HĐLĐ giao kết đầu tiên / Đang hưởng lương hưu, trợ cấp BHXH hằng tháng / Không trọn thời gian lương dưới mức đóng thấp nhất / Người giúp việc gia đình / Lao động nước ngoài thuộc diện loại trừ / Chưa rõ | Phân tách rạch ròi `BH-01A` (BHXH, BHYT, BHTN và BHTNLĐ-BNN) với `BH-01B` (khoản 3 Điều 168 BLLĐ) |
| `effectiveDate`, `reviewDate`, `signedDate` | Ngày ký, ngày hợp đồng có hiệu lực, ngày rà soát | Chuỗi hiệu lực kép (Chiều 9) và tình trạng hành vi `conductTiming` (Chiều 10) |
| `affectedHeadcount` | 1 đến 10 / 11 đến 50 / 51 đến 100 / 101 đến 300 / Từ 301 người trở lên | Chọn đúng bậc phạt theo số người lao động trong NĐ 283/2026/NĐ-CP |

### 5.3. Cấu trúc một phát hiện và chuẩn chứng cứ

Mỗi phát hiện hiển thị thành một khối gồm bốn phần cố định (Q4):

1. **Điều khoản:** trích nguyên văn đoạn trong hợp đồng kèm vị trí (điều, khoản, trang hoặc vị trí ký tự).
2. **Căn cứ:** điều, khoản kèm nguyên văn pháp luật tại ngày hợp đồng có hiệu lực và ngày rà soát; nếu có nguy cơ vô hiệu từng phần theo khoản 2 Điều 49 BLLĐ thì nêu một câu ngắn.
3. **Rủi ro bị phạt:** khung phạt ghi rõ mức cá nhân và mức tổ chức (tính theo `amountSubject` và bậc `affectedHeadcount`), luôn mở đầu bằng đúng một trong ba mẫu:
   - `"Hành vi này có rủi ro bị phạt ngay khi giao kết: ..."` (kèm lưu ý nếu hợp đồng đã ký trước 10/09/2026 thì áp nghị định xử phạt tại thời điểm giao kết và thời hiệu xử phạt).
   - `"Nếu doanh nghiệp thực hiện đúng điều khoản này thì có nguy cơ bị phạt về hành vi: ..."`
   - `"Nghĩa vụ pháp lý chưa thấy khung xử phạt hành chính trực tiếp; rủi ro chính là tranh chấp hoặc điều khoản bị tuyên vô hiệu từng phần."`
4. **Gợi ý sửa:** đoạn văn gợi ý thay thế hoặc danh sách câu hỏi tự kiểm (không tự sửa tệp của người dùng).

**Chuẩn chứng cứ cho ba mức cảnh báo:**

| Mức hiển thị | Điều kiện bắt buộc | Ghi chú |
|---|---|---|
| **Đỏ:** "Rủi ro cao, cần kiểm tra ngay (sàng lọc tự động)" | Chỉ áp dụng cho **nhóm A**; người dùng đã khai đủ biến hồ sơ liên quan và **đã xác nhận giá trị số đã trích** ở bước 4 Mục 6.2; Phiếu 10 chiều đã qua đọc luật mù độc lập không còn lỗi Nghiêm trọng; quy tắc đạt đủ toàn bộ ngưỡng Mục 7.3 | Mọi quy tắc khởi đầu ở Vàng; không tự động mở Đỏ khi chưa qua kiểm định |
| **Vàng:** "Cần xem xét" | Có đoạn trích cụ thể nhưng thuộc nhóm B/C, hoặc còn phụ thuộc ngoại lệ/dẫn chiếu nội quy, hoặc quy tắc nhóm A chưa đạt ngưỡng Mục 7.3 | Nhóm C tối đa Vàng ở bản 1.0 dù vượt kiểm thử |
| **Xám:** "Tự kiểm" | Thiếu trường hồ sơ bắt buộc, gặp chỗ trống `PLACEHOLDER_BLANK`, hoặc thuộc nhóm D (vùng xám, mô-đun ĐT) | Không kết luận vi phạm |

Mỗi thẻ phát hiện luôn in một dòng tóm tắt giả định đã dùng (ví dụ: *"Giả định áp dụng: Doanh nghiệp (tổ chức), Vùng I, trả lương theo tháng, hiệu lực 01/02/2027, ngày rà 18/12/2026"*).

### 5.4. Danh mục quy tắc đã chốt (bản 1.0)

**Quy ước cột bảng:**
- Mức phạt trong NĐ 283/2026/NĐ-CP ghi theo mức **cá nhân** (`individual`; tổ chức nhân đôi theo khoản 1 Điều 7), trừ `DL-01` ghi mức **tổ chức** (`org` theo khoản 1 Điều 7 NĐ 330/2026/NĐ-CP).
- `GK`: hành vi bị phạt xảy ra khi giao kết; `TH`: hành vi bị phạt xảy ra khi thực hiện.
- Trạng thái chế tài (`penaltyStatus`) dùng đúng **05 giá trị chuẩn loại trừ lẫn nhau**: `verified`, `legacy-pending-replacement`, `source-not-loaded`, `no-provision-found`, `no-penalty-decree`.
- **12 quy tắc lõi Giai đoạn 0 (Luồng A, lập Phiếu T2 trước tiên):** `FORM-01`, `FORM-03A`, `FORM-03B`, `FORM-04`, `BAN-01`, `BAN-02`, `TV-01`, `TV-02`, `TV-03`, `TV-04`, `LG-01`, `LG-02`.

| Mã | Kiểm tra | Căn cứ nội dung | Chế tài (cá nhân trừ DL-01) | `penaltyStatus` | GK/TH | Ngoại lệ và yếu tố ngoài văn bản | Nhóm / Tầng Phiếu | Mức tối đa bản đầu |
|---|---|---|---|---|---|---|---|---|
| `FORM-01` | HĐ xác định thời hạn quá 36 tháng (tính theo lịch tháng, không chia 30 ngày) | Điểm b khoản 1 Điều 20 BLLĐ | Khoản 1 Điều 15 NĐ 283 (2 đến 25 triệu theo số NLĐ) | `verified` | GK | Không | A / T2 | Đỏ |
| `FORM-02` | Ký HĐ xác định thời hạn lần thứ ba trở lên | Điểm c khoản 2 Điều 20 BLLĐ | Khoản 1 Điều 15 NĐ 283 | `verified` | GK | `contractSequence`; ngoại lệ giám đốc DN vốn nhà nước, khoản 1 Điều 149, khoản 2 Điều 151, khoản 4 Điều 177 BLLĐ | A / T2 | Vàng |
| `FORM-03A` | HĐLĐ thiếu nội dung chủ yếu | Khoản 1 Điều 21 BLLĐ; Điều 3 TT 10/2020; ngoại lệ khoản 3 Điều 21 (nông, lâm, ngư, diêm nghiệp) | Khoản 1 Điều 15 NĐ 283 | `verified` | GK | Chỉ chạy khi `documentType` = HĐLĐ; dẫn chiếu nội quy; `PLACEHOLDER_BLANK` | B / T2 | Vàng |
| `FORM-03B` | Hợp đồng thử việc thiếu 06 nội dung chủ yếu | Khoản 2 Điều 24 BLLĐ (thời gian thử việc và điểm a, b, c, đ, g, h khoản 1 Điều 21) | Đã rà trọn Điều 15, Điều 16 NĐ 283: không có khung phạt hành chính riêng cho HĐ thử việc thiếu nội dung | `no-provision-found` | GK | Chỉ chạy khi `documentType` = HĐ thử việc | B / T2 | Vàng |
| `FORM-04` | Phụ lục sửa đổi thời hạn HĐLĐ | Khoản 2 Điều 22 BLLĐ | Khoản 2 Điều 18 NĐ 283 (1 đến 20 triệu theo số NLĐ) | `verified` | GK | `documentType` = phụ lục | A/C / T2 | Vàng |
| `FORM-06` | Dùng loại HĐ đã bãi bỏ ("hợp đồng mùa vụ") | Điều 20 BLLĐ | Không gắn chế tài hành chính riêng; nhắc cập nhật đúng loại HĐ | `no-provision-found` | GK | Thời hạn thực tế của hợp đồng | C / T1 | Vàng |
| `BAN-01` | Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ | Khoản 1 Điều 17 BLLĐ | Điểm a khoản 2 Điều 15 NĐ 283 (20 đến 25 triệu) | `verified` | GK/TH | Câu phủ định, ngoại lệ đối chiếu trả ngay | C / T2 | Vàng |
| `BAN-02` | Yêu cầu đặt cọc, ký quỹ, biện pháp bảo đảm bằng tiền hoặc tài sản | Khoản 2 Điều 17 BLLĐ | Điểm b khoản 2 Điều 15 NĐ 283 (20 đến 25 triệu) | `verified` | GK | Phân biệt với biên bản bàn giao công cụ lao động | C / T2 | Vàng |
| `BAN-03` | Buộc làm việc để trả nợ cho NSDLĐ | Khoản 3 Điều 17 BLLĐ | Điểm b khoản 4 Điều 17 NĐ 283 (50 đến 75 triệu) | `verified` | TH | Hiếm gặp nguyên văn; ưu tiên thấp | C / T2 | Vàng |
| `TV-01` | Thử việc với HĐLĐ có thời hạn dưới 01 tháng | Khoản 3 Điều 24 BLLĐ | Điểm a khoản 1 Điều 16 NĐ 283 (0,5 đến 1 triệu) | `verified` | GK | Không | A / T2 | Đỏ |
| `TV-02` | Thời gian thử việc vượt giới hạn (phân biệt "ngày" và "ngày làm việc" ở khoản 4 Điều 25) | Điều 25 BLLĐ | Điểm b khoản 2 Điều 16 NĐ 283 (2 đến 5 triệu) | `verified` | TH | `jobQualification` | A / T2 | Đỏ khi đã khai |
| `TV-03` | Lương thử việc dưới 85% mức lương của công việc | Điều 26 BLLĐ | Điểm c khoản 2 Điều 16 NĐ 283 (2 đến 5 triệu) | `verified` | TH | Không | A / T2 | Đỏ |
| `TV-04` | Thử việc quá 01 lần cho một công việc hoặc gia hạn thử việc | Điều 25 BLLĐ | Điểm a khoản 2 Điều 16 NĐ 283 (2 đến 5 triệu) | `verified` | TH | Công việc khác nhau | C / T2 | Vàng |
| `LG-01` | Lương chính thức thấp hơn mức tối thiểu vùng (tháng hoặc giờ) theo ngày hiệu lực và ngày rà | Điều 3, Điều 4 NĐ 293/2025 (đến 31/12/2026) và NĐ 399/2026 (từ 01/01/2027) | Khoản 3 Điều 23 NĐ 283 (20 đến 75 triệu theo số NLĐ) | `verified` | TH | `employerRegion`, `payForm`; tách riêng lương chính thức khỏi lương thử việc và phụ cấp | A / T2 | Đỏ khi đã khai và xác nhận số |
| `LG-02` | Phạt tiền, cắt lương thay xử lý kỷ luật lao động | Khoản 2 Điều 127 BLLĐ | Điểm c khoản 3 Điều 25 NĐ 283 (20 đến 40 triệu) | `verified` | TH | Phân biệt với bồi thường thiệt hại theo Điều 129 BLLĐ | C / T2 | Vàng |
| `LG-03` | Khấu trừ lương ngoài Điều 102 hoặc quá 30% lương thực trả sau thuế và bảo hiểm | Điều 102 BLLĐ | Khoản 2 Điều 23 NĐ 283 (khung theo số NLĐ) | `verified` | TH | Ranh giới với `LG-02` | C / T2 | Vàng |
| `LG-04` | Tỷ lệ lương làm thêm giờ (150/200/300%), làm đêm (+30%), làm thêm ban đêm (+20%) thấp hơn luật | Khoản 1, 2, 3 Điều 98 BLLĐ | Khoản 2 Điều 23 NĐ 283 (khung theo số NLĐ) | `verified` | TH | Không | A / T2 | Vàng |
| `TG-01` | Thời giờ làm việc bình thường vượt giới hạn | Điều 105 BLLĐ | Điểm a khoản 3 Điều 24 NĐ 283 (20 đến 25 triệu) | `verified` | TH | `workScheduleBasis` (theo tuần được tối đa 10 giờ/ngày và 48 giờ/tuần) | A / T2 | Vàng |
| `TG-02A` | Huy động làm thêm giờ không cần sự đồng ý của NLĐ | Khoản 2 Điều 107 BLLĐ | Điểm b khoản 3 Điều 24 NĐ 283 (20 đến 25 triệu), trừ Điều 108 BLLĐ | `verified` | TH | Trường hợp đặc biệt Điều 108 BLLĐ | C / T2 | Vàng |
| `TG-02B` | Số giờ làm thêm tối đa vượt giới hạn | Khoản 2, 3 Điều 107 BLLĐ | Khoản 4 Điều 24 NĐ 283 (khung theo số NLĐ) | `verified` | TH | Ngành nghề được làm tối đa 300 giờ/năm | A / T2 | Vàng |
| `TG-03A` | Số ngày nghỉ lễ, tết có hưởng lương ít hơn luật (11 ngày đến 28/02/2027; 13 ngày từ 01/03/2027) | Điều 112 BLLĐ; khoản 8 Điều 1 Luật 52/2026/QH16 (từ 01/03/2027) | Khoản 2 Điều 24 NĐ 283 (10 đến 20 triệu) | `verified` | TH | Mốc chuyển tiếp 01/03/2027 (thêm 27/7 và 24/11) | A / T2 | Vàng |
| `TG-03B` | Số ngày nghỉ hằng năm ít hơn luật (12/14/16 ngày làm việc) | Điều 113 BLLĐ | Khoản 2 Điều 24 NĐ 283 (10 đến 20 triệu) | `verified` | TH | `employeeStatus` (nghề nặng nhọc/độc hại, chưa thành niên, khuyết tật) | A / T2 | Vàng |
| `CD-01` | Thời hạn báo trước khi NLĐ đơn phương chấm dứt dài hơn luật | Khoản 1 Điều 35 BLLĐ; Điều 7 NĐ 145/2020 | Không có khung phạt trực tiếp; rủi ro vô hiệu từng phần | `no-provision-found` | TH | Ngành đặc thù, người quản lý doanh nghiệp (120 ngày hoặc 1/4 thời hạn) | A / T2 | Vàng |
| `CD-02` | Buộc NLĐ bồi thường vượt Điều 40 BLLĐ khi nghỉ việc | Điều 40 BLLĐ | Không có khung phạt trực tiếp | `no-provision-found` | TH | Vùng xám với thỏa thuận dân sự/đào tạo | D / T1 | Xám |
| `CD-03` | Loại bỏ quyền nghỉ không cần báo trước của NLĐ | Khoản 2 Điều 35 BLLĐ | Không có khung phạt trực tiếp; rủi ro vô hiệu từng phần | `no-provision-found` | TH | Không | C / T2 | Vàng |
| `CD-04A` | Cho phép NSDLĐ đơn phương chấm dứt HĐLĐ không cần căn cứ hoặc không báo trước | Điều 36, Điều 41 BLLĐ | Khoản 2 Điều 18 NĐ 283 (1 đến 20 triệu theo số NLĐ đối với hành vi không trả/trả không đủ tiền khi đơn phương chấm dứt trái luật) | `verified` | TH | Trường hợp chấm dứt không cần báo trước tại khoản 3 Điều 36 BLLĐ | C / T2 | Vàng |
| `CD-04B` | Cho phép sa thải ngoài căn cứ Điều 125 BLLĐ hoặc bỏ qua trình tự xử lý kỷ luật | Điều 122, Điều 125 BLLĐ | Điểm d khoản 3 Điều 25 NĐ 283 (20 đến 40 triệu: kỷ luật hành vi không có trong nội quy/HĐ/luật); điểm đ khoản 2 Điều 25 (5 đến 10 triệu: sai trình tự) | `verified` | TH | Căn cứ nội quy lao động đã đăng ký | C / T2 | Vàng |
| `BH-01A` | Thỏa thuận không tham gia bảo hiểm bắt buộc hoặc "lương đã gồm bảo hiểm" khi NLĐ thuộc diện bắt buộc; hoặc bỏ đóng BHTNLĐ-BNN ở HĐ thứ 2 trở đi | Khoản 1 Điều 168 BLLĐ; Điều 2 Luật BHXH (`19/VBHN-VPQH`); Điều 12, điểm b khoản 5 Điều 13 Luật BHYT (`40/VBHN-VPQH`); Điều 31, 32 Luật Việc làm `74/2025/QH15`; khoản 2 Điều 43 Luật ATVSLĐ (`14/VBHN-VPQH`) | Điều 43, 45 (chậm đóng) và Điều 44, 46 (trốn đóng BHXH, BHTN) NĐ 283. Lưu ý điểm a khoản 2 Điều 48 phạt NLĐ, không phạt DN | `verified` | TH | `socialInsuranceContext`. Ký nhiều HĐLĐ: BHXH, BHYT, BHTN đóng đồng bộ tại HĐ giao kết đầu tiên; **BHTNLĐ-BNN vẫn phải đóng theo từng HĐ** (`05/VBHN-BNV` đến 31/01/2027; NĐ 424/2026 từ 01/02/2027). NLĐ nước ngoài không thuộc diện BHTN | C / T2 | Vàng; Xám khi chưa khai |
| `BH-01B` | NLĐ thuộc nhóm **không thuộc đối tượng tham gia** BHXH, BHYT, BHTN nhưng hợp đồng thiếu khoản tiền trả thêm tương đương mức đóng của NSDLĐ | Khoản 3 Điều 168 BLLĐ | Khoản 4 Điều 23 NĐ 283 (khung theo số NLĐ) | `verified` | TH | Chỉ kích hoạt cho nhóm không thuộc diện tham gia (đang hưởng lương hưu, giúp việc gia đình, không trọn thời gian dưới mức đóng tối thiểu); **không** kích hoạt cho nhánh "đã đóng ở HĐ giao kết đầu tiên" | B / T2 | Xám |
| `DL-01` | Điều khoản dữ liệu cá nhân của NLĐ (tuyển dụng, lưu trữ, xóa/hủy khi chấm dứt HĐ, giám sát bằng công nghệ) | Khoản 2, 3 Điều 25 Luật 91/2025/QH15 | Điều 61 NĐ 330/2026/NĐ-CP (**mức tổ chức `org`**): k1 tuyển dụng (20 đến 50 triệu); k2 lưu quá hạn/không xóa khi chấm dứt/giám sát không thông báo (50 đến 70 triệu); k3 xử lý từ công nghệ trái luật (70 đến 100 triệu); cá nhân bằng một nửa | `verified` | TH | Chính sách bảo mật riêng ngoài hợp đồng | D / T1 | Xám |
| `NN-01` | HĐLĐ với NLĐ nước ngoài có thời hạn vượt giấy phép lao động | Khoản 2 Điều 151 BLLĐ (kèm sửa đổi khoản 1 Điều 151 bởi Luật 52/2026 từ 01/03/2027); NĐ 393/2026/NĐ-CP (từ 05/12/2026) | Khoản 5 Điều 13 NĐ 283 (30 đến 75 triệu theo số NLĐ). Điều 13 hiện vẫn dẫn chiếu NĐ 219/2025 đã hết hiệu lực từ 05/12/2026 | `legacy-pending-replacement` | TH | Thời hạn giấy phép lao động hoặc diện miễn theo Điều 154 BLLĐ / nghị quyết Quốc hội | A / T2 | Xám |
| `CTN-01` | Giao kết HĐLĐ với người từ đủ 15 đến dưới 18 tuổi thiếu đồng ý bằng văn bản của người đại diện theo pháp luật | Điểm b khoản 4 Điều 18 BLLĐ | Điểm c khoản 2 Điều 15 NĐ 283 (20 đến 25 triệu) | `verified` | GK | Ngày sinh NLĐ và văn bản đồng ý đính kèm riêng | A / T2 | Vàng khi có ngày sinh |
| `BM-01` | Thỏa thuận bảo vệ bí mật kinh doanh, bí mật công nghệ, không cạnh tranh | Khoản 2 Điều 21 BLLĐ; Điều 4 TT 10/2020 | Không có khung phạt hành chính | `no-provision-found` | TH | Vùng xám thực tiễn xét xử | D / T1 | Xám |
| `DT-01` | Cam kết hoàn trả chi phí đào tạo nhưng thiếu hợp đồng đào tạo nghề | Điều 62 BLLĐ | Khoản 1 Điều 20 NĐ 283 phạt HĐ đào tạo nghề thiếu nội dung chủ yếu, không phạt câu cam kết trong HĐLĐ | `no-provision-found` | TH | Có thể lập hợp đồng đào tạo nghề riêng | D / T1 | Xám |
| `ĐT-01` đến `ĐT-03` | Mô-đun HĐLĐ điện tử: (1) điều kiện ký số, dấu thời gian, chứng thực eContract và gửi gắn ID trong 24 giờ; (2) thời điểm có hiệu lực Điều 7; (3) chuyển đổi giữa bản giấy và bản điện tử Điều 8 | Điều 6, 7, 8 NĐ 337/2025/NĐ-CP; TT 08/2026/TT-BNV; khoản 1 Điều 1 NQ 44/2026/NQ-CP | Rà riêng khung xử phạt giao dịch điện tử/lao động khi lập Phiếu; bản đầu hiển thị danh mục tự kiểm không gán khung phạt | `no-provision-found` | GK | Phân nhánh theo ngày ký: trước 01/01/2027 (chuyển tiếp theo NQ 44/2026) so với từ 01/01/2027 (bắt buộc đầy đủ Điều 6 NĐ 337/2025) | D / T1 | Xám |

### 5.5. Phiếu quy phạm 10 chiều và phân tầng kiểm soát (T1 / T2)

**Phân tầng theo hậu quả đầu ra (áp dụng bài học chống lạm phát quy trình của báo cáo RCA):**
- **Tầng T2 (đủ 10 chiều + đọc luật mù độc lập + tối thiểu 03 phản ví dụ hợp pháp):** bắt buộc cho mọi quy tắc nhóm A, B, C (mức Đỏ và Vàng).
- **Tầng T1 (rút gọn 5 chiều: Chiều 1, 2, 5, 6, 7 + đối chiếu nguyên văn):** áp dụng cho nhóm D vùng xám (`CD-02`, `DL-01`, `BM-01`, `DT-01`, `ĐT-01` đến `ĐT-03`) và `FORM-06`.

**Cấu trúc 10 chiều của Phiếu quy phạm (Tầng T2):**

1. **Chuỗi hiệu lực, thứ bậc và xung đột văn bản (Điều 58 Luật 64/2025/QH15):** khóa trích dẫn đầy đủ số hiệu `DOC_CODE:CITATION` (ví dụ `BLLD-45-2019:D15` khác `ND-283-2026:D15`), cấm trích dẫn chỉ ghi số điều.
2. **Chủ thể, định nghĩa và ngoại lệ:** bắt buộc có trường **`definitionRef`** trỏ trực tiếp tới điều giải thích từ ngữ (như Điều 4 Luật Doanh nghiệp, Điều 148 BLLĐ, Điều 3 NĐ 337/2025).
3. **Ánh xạ hành vi và chế tài một đối một:** ghi rõ `penaltyTiming` (`khi_giao_ket` hay `khi_thuc_hien`).
4. **Khung tiền phạt và trạng thái chế tài:** `amountSubject` (`individual` hay `org`), bậc theo `affectedHeadcount`, và `penaltyStatus` thuộc đúng 05 giá trị chuẩn.
5. **Cơ quan có thẩm quyền theo văn bản hiện hành:** đối chiếu NĐ 283/2026/NĐ-CP, NĐ 129/2025/NĐ-CP và Luật 52/2026/QH16.
6. **Cửa sổ thời gian, điều khoản chuyển tiếp và `watchList`.**
7. **Ranh giới quan sát:** đoạn nào trong hợp đồng là chứng cứ, trường nào bắt buộc khai ở Hồ sơ hợp đồng.
8. **Phạm vi lãnh thổ và yếu tố người nước ngoài.**
9. **Mốc thời gian kép (`dualDateEvaluation`):** kết quả đánh giá tại `effectiveDate` và tại `reviewDate` (và cảnh báo sắp áp dụng trong 90 ngày tới).
10. **Tình trạng thời điểm hành vi (`conductTiming`):** phân biệt `ongoing` (hành vi đang diễn ra -> áp nghị định xử phạt hiện hành) với `completed` (hành vi đã kết thúc tại ngày giao kết -> không áp hồi tố NĐ 283/2026 cho hợp đồng ký trước 10/09/2026).

**Quy trình lập và duyệt Phiếu (thay chữ ký bằng `reviewLog` theo Q6):**
1. **Đọc luật mù độc lập:** tác tử A soạn Phiếu. Tác tử B không xem Phiếu của A, chỉ nhận mã quy tắc và nguyên văn các điều liên quan (gồm cả điều được dẫn chiếu), tự lập bảng chủ thể, định nghĩa, điều kiện, ngoại lệ, khung phạt và mốc thời điểm. Sau đó đối khớp hai bảng; mọi điểm lệch giải quyết bằng nguyên văn và ghi vào `reviewLog`.
2. **Sổ phản ví dụ hợp pháp:** mỗi Phiếu T2 có tối thiểu 03 ca hợp pháp dễ bị báo nhầm (ví dụ: lương thử việc 85% của 5.700.000 đồng với `LG-01`; người đang hưởng lương hưu và người đã đóng ở HĐ đầu tiên với `BH-01A`/`BH-01B`; lịch làm việc theo tuần 10 giờ/ngày với `TG-01`) và chứng minh quy tắc không báo nhầm.
3. **Tham khảo nguồn ngoài vòng tác tử ở ca biên:** án lệ có giá trị áp dụng; bản án đã công bố và mục hỏi đáp của cơ quan nhà nước chỉ dùng làm tài liệu tham khảo khi thiết kế, không thay nguyên văn quy phạm pháp luật.
4. Một Phiếu chỉ được phép chuyển sang viết mã khi `reviewLog` không còn phát hiện mức Nghiêm trọng và vượt qua script đối chiếu nguyên văn.

### 5.6. Chuẩn diễn đạt báo cáo và gợi ý sửa

- Không dùng cụm khẳng định "vô hiệu", "vi phạm pháp luật"; dùng *"có dấu hiệu không phù hợp với [căn cứ]"*.
- Gợi ý sửa là đoạn văn tham khảo thay thế cho điều khoản; không chỉnh sửa trực tiếp tệp gốc của người dùng.
- Viết ngắn gọn, rõ ràng cho chủ doanh nghiệp và nhân sự, giữ nguyên văn điều khoản luật để đơn vị tư vấn đối chiếu.
- Khi thỏa thuận trong hợp đồng có lợi hơn cho người lao động so với luật (ví dụ thời hạn báo trước ngắn hơn cho NLĐ, mức lương cao hơn ít nhất 7% so với mức tối thiểu vùng theo khoản 3 Điều 5 NĐ 399/2026), tuyệt đối không cảnh báo.

---

## 6. Thiết kế kỹ thuật và kiểm soát chất lượng

### 6.1. Kiến trúc sản phẩm và danh mục tái dùng chính xác từ `monday-web-legal-doctor`

Sản phẩm là tiện ích Chrome Manifest V3 (tương thích Chromium như Edge, Cốc Cốc sau khi kiểm thử). Bấm biểu tượng tiện ích sẽ mở **trang rà soát nội bộ của chính tiện ích** (Q2, Q9), không chèn script vào website khác.

**Nguyên tắc tách lõi khỏi API của Chrome:** toàn bộ phần lõi phân tích và giao diện trang rà soát viết bằng JavaScript chuẩn không phụ thuộc `chrome.*`; chỉ tệp `background/service-worker.js` (~15 dòng) mở trang nội bộ khi bấm biểu tượng. Cách tách này giữ trọn phương án đóng gói thành trang HTML chạy cục bộ nếu doanh nghiệp có chính sách IT chặn cài tiện ích.

**Chính sách quyền và CSP chặt:** `"permissions": []`, không có `host_permissions`, không có `optional_host_permissions`; CSP bắt buộc `default-src 'self'; script-src 'self'; connect-src 'none'; object-src 'none';`. Toàn bộ thư viện (giải nén ZIP/XML cho `.docx`, `pdf.js` kèm worker/cmaps/font với cấu hình `isEvalSupported: false`) đóng gói nội bộ trong tiện ích.

**Phân định chính xác mức độ tái dùng từ kho mã `monday-web-legal-doctor` (đã kiểm kê thực tế toàn bộ 10.769 dòng mã/script/schema):**

Tỷ lệ tái dùng cao (80 đến 95%) tập trung ở **hạ tầng QA, kiểm định và CI**, còn **mã nguồn chạy của tiện ích (runtime)** viết mới khoảng **85 đến 90%**:

| Nhóm tái dùng | Tệp cụ thể trong `monday-web-legal-doctor` | Công việc điều chỉnh cho dự án HĐLĐ |
|---|---|---|
| **Tái dùng trực tiếp (80 đến 95%)** | `.github/workflows/ci-release.yml`, `scripts/kiem_sha256_manifest.py`, `scripts/tinh_thong_ke_kiem_dinh.py` (đã có Clopper-Pearson và Cohen's kappa), `scripts/xuat_watchlist_manifest.py`, `scripts/kiem_cong_6_ui.py`, cấu trúc `defect_ledger.json` | Đổi tên/đường dẫn dự án; **chuyển Gate 7 kiểm `audit_manifest.json` từ optional sang cưỡng chế chặn (blocking)** trên `main` và tag `v*` |
| **Tái dùng khung (35 đến 60%)** | `rulepacks/vn-2026/legal_rule_cards_v2.schema.json`, `scripts/kiem_quy_pham_8_chieu.py`, `scripts/kiem_e2_mv3.py`, `engine/report-exporter.js` | • Nâng schema và validator lên 10 chiều (`conductTiming`, `dualDateEvaluation`, `definitionRef`), hỗ trợ phân tầng T1/T2, đổi `verifiedBy` thành `reviewLog`, bỏ enum website.<br>• Thay `kiem_e2_mv3.py` bằng `kiem_e2_hdld_mv3.py`: giữ kiểm DOM IDs, cấm `\b` cạnh chữ tiếng Việt, đối khớp `PRIVACY.md`; thay phần web bằng kiểm `permissions: []`, CSP `connect-src 'none'`, cấm API mạng (`fetch`, `XMLHttpRequest`, `WebSocket`, `sendBeacon`), `isEvalSupported: false` cho `pdf.js`.<br>• `report-exporter.js`: giữ khung HTML in PDF/JSON và thoát ký tự XSS; viết lại thẻ 4 khối, đảo ẩn danh mặc định = BẬT, bộ che PII lao động và chế độ xuất góp ý khử nhận dạng khóa cứng |
| **Viết mới (95 đến 100%)** | Không tái dùng `content/collector.js`, `highlighter.js`, `engine/classifier.js`, `site-merger.js`, `codefix-generator.js`, `evaluator.js`, `sidepanel/` | Viết mới bộ đọc `.docx` (OOXML + track changes), bộ đọc `.pdf` (`pdf.js` + phát hiện scan/lỗi bảng mã/nhiều cột), phân đoạn điều khoản, trích xuất số/chữ tiếng Việt + `PLACEHOLDER_BLANK`, và bộ đánh giá 2 mốc ngày tách rời `chrome.*` |

### 6.2. Luồng xử lý 7 bước

1. **Nạp và kiểm tra tệp:**
   - `.docx`: đọc XML thân văn bản, bảng, chú thích (`word/comments.xml`) và phần thay đổi được theo dõi. Dựng văn bản theo trạng thái đã chấp nhận (bỏ `<w:del>`, giữ `<w:ins>`); nếu phát hiện còn `<w:ins>`, `<w:del>` hoặc bình luận thì hiện cảnh báo "Tài liệu còn thay đổi chưa chốt".
   - `.pdf`: trích lớp chữ bằng `pdf.js` (`isEvalSupported: false`), dựng lại dòng theo tọa độ x, y và cảnh báo khi phát hiện bố cục nhiều cột. Kiểm mật độ chữ và tỷ lệ ký tự tiếng Việt hợp lệ (phát hiện 100% PDF quét, font TCVN3/VNI hoặc thiếu ToUnicode); nếu không đạt thì dừng ngay và hướng dẫn người dùng chuyển sang tệp `.docx`, tuyệt đối không chạy quy tắc trên chữ hỏng.
2. **Chuẩn hóa và phân đoạn:** chuẩn hóa Unicode NFC; tách theo Điều, khoản, điểm của hợp đồng; lưu khoảng vị trí ký tự gốc để đánh dấu trực tiếp.
3. **Trích xuất trường dữ liệu:** biểu thức chính quy có cờ `/u` (không dùng `\b` cạnh chữ có dấu) trích tiền, phần trăm, ngày tháng, thời hạn, giờ làm việc; nhận diện số viết bằng chữ; phân biệt "ngày" và "ngày làm việc"; tách bạch lương chính thức, lương thử việc và phụ cấp. Gắn trạng thái `PLACEHOLDER_BLANK` cho chỗ trống chờ điền (`"…… đồng/tháng"`, `"[Số tháng]"`): không báo thiếu nội dung chủ yếu và chuyển quy tắc số liên quan sang Xám (cho phép người dùng nhập thử số dự kiến ở bước 4).
4. **Xác nhận và khai báo bối cảnh:** hiển thị mọi giá trị đã trích cạnh đoạn văn gốc cùng biểu mẫu Hồ sơ hợp đồng (Mục 5.2). Người dùng xác nhận hoặc sửa trực tiếp; chỉ khi đã xác nhận giá trị số thì quy tắc nhóm A mới đủ điều kiện hiện mức Đỏ.
5. **Đánh giá quy tắc theo hai mốc ngày:** chạy `rulepack.json` với `effectiveDate`, `reviewDate`, `signedDate` và đối chiếu bảng địa bàn JSON theo từng nghị định.
6. **Hiển thị kết quả:** nhóm phát hiện theo mức Đỏ, Vàng, Xám; tô sáng đoạn trích tương ứng trong văn bản; hiện đủ bốn phần của phát hiện và dòng giả định đã áp dụng.
7. **Xuất báo cáo:** xuất HTML in được ra PDF qua trình duyệt và JSON lưu vết; ẩn danh bật mặc định; in số phiên bản rule pack, ngày cập nhật căn cứ, danh sách quy tắc đã chạy và mục cố định "Những điều công cụ không kiểm".

### 6.3. Lược đồ một quy tắc trong `rulepack.json`

```json
{
  "id": "TV-03",
  "tier": "T2",
  "group": "A",
  "title": "Lương thử việc thấp hơn 85% mức lương của công việc",
  "conductCitation": "BLLD-45-2019:D26",
  "conductQuote": "ít nhất phải bằng 85% mức lương của công việc đó",
  "definitionRef": ["BLLD-45-2019:D24"],
  "penaltyCitation": "ND-283-2026:D16.K2.c",
  "penaltyTiming": "khi_thuc_hien",
  "conductTiming": "ongoing",
  "amountSubject": "individual",
  "penaltyIndividual": [2000000, 5000000],
  "penaltyOrg": [4000000, 10000000],
  "penaltyStatus": "verified",
  "conductValidFrom": "2021-01-01",
  "penaltyValidFrom": "2026-09-10",
  "validTo": null,
  "inputs": ["probationSalaryPct | probationSalary+salary"],
  "nonObservableFactors": [],
  "evidenceSpanRequired": true,
  "level": "YELLOW",
  "reviewLog": [],
  "fixTemplate": "Tiền lương thử việc bằng …% (không thấp hơn 85%) mức lương của công việc.",
  "watchList": []
}
```

### 6.4. Bảo mật, quyền riêng tư, theo dõi lỗi và cập nhật căn cứ

- **Không kết nối mạng, không lưu trữ tệp:** tệp hợp đồng chỉ tồn tại trong bộ nhớ trang rà soát, đóng tab là xóa; không ghi vào `chrome.storage` hay `localStorage`.
- **Ẩn danh mặc định và cảnh báo giới hạn khử nhận dạng:** báo cáo xuất mặc định che họ tên, số định danh/CCCD, hộ chiếu, ngày sinh, địa chỉ, số điện thoại, thư điện tử, mã số thuế cá nhân, số sổ BHXH, số tài khoản ngân hàng; tùy chọn che thêm tên doanh nghiệp và chức danh. Hộp thoại xuất ghi rõ: (a) che bằng biểu thức chính quy không bảo đảm che hết thông tin viết tự do; (b) theo khoản 11 Điều 2 Luật số 91/2025/QH15, dữ liệu chỉ được coi là khử nhận dạng khi *"không thể xác định hoặc không thể giúp xác định được một con người cụ thể"*; (c) doanh nghiệp vẫn chịu trách nhiệm lưu trữ và xóa/hủy bản báo cáo đã xuất theo điểm b, c khoản 2 Điều 25 Luật số 91/2025/QH15.
- **Kênh góp ý kỹ thuật khóa cứng khử nhận dạng:** nếu người dùng muốn báo lỗi kỹ thuật cho nhóm dự án, nút riêng *"Xuất bản khử nhận dạng để góp ý kỹ thuật"* khóa cứng chế độ che, chỉ xuất đoạn điều khoản liên quan, mã quy tắc và ghi chú; nhóm dự án công bố không nhận tệp chứa thông tin định danh và xóa ngay nếu nhận nhầm. Tiện ích không tự gửi dữ liệu ra ngoài.
- **Cập nhật rule pack và nối `watchlist_manifest.json` (E6):** rule pack cập nhật qua phát hành phiên bản mới; tiện ích tự cảnh báo khi rule pack quá 90 ngày kể từ ngày phát hành căn cứ. Script `xuat_watchlist_manifest.py` xuất `watchlist_manifest.json` để nối tự động với luồng rà văn bản mới của kho Drive `16_Lao động và việc làm`.
- **Sổ lỗi `defect_ledger.json` (E3):** ghi nhận mọi lỗi phát hiện qua phản biện, kiểm thử hoặc phản hồi sau phát hành kèm mã nhóm nguyên nhân (`N1` đến `N6`, `R1` đến `R4`) và theo dõi định kỳ: số lỗi Red-Team mỗi bản, số lỗi lọt sau phát hành (mục tiêu 0), tỷ lệ quy tắc Đỏ qua đọc luật mù và tuổi trung bình nguồn căn cứ (ngưỡng cảnh báo 90 ngày).

### 6.5. Mô-đun hợp đồng lao động điện tử (đã chốt theo bộ ba văn bản trong kho)

Theo khoản 1 Điều 14 BLLĐ, hợp đồng lao động điện tử có giá trị như văn bản nên toàn bộ quy tắc nội dung ở Mục 5.4 áp dụng nguyên vẹn khi người dùng nạp tệp `.docx` hoặc `.pdf` có lớp chữ.

Phần riêng của mô-đun (`ĐT-01` đến `ĐT-03`) thiết kế ngay ở Giai đoạn 1 theo `NĐ 337/2025/NĐ-CP`, `TT 08/2026/TT-BNV` và `NQ 44/2026/NQ-CP` ở dạng **Danh mục tự kiểm có điều kiện theo ngày ký (mức Xám)**, không tích hợp kiểm chứng chữ ký số hay kết nối Nền tảng:
- **`ĐT-01` (Điều kiện giao kết và gắn ID):** nếu `signedDate` từ `01/07/2026` đến hết `31/12/2026`, hiển thị nhắc lộ trình chuyển tiếp theo điểm a, b, c khoản 1 Điều 1 NQ 44/2026/NQ-CP; nếu `signedDate` từ **`01/01/2027`**, hiển thị danh mục tự kiểm đầy đủ Điều 6 NĐ 337/2025/NĐ-CP (nhà cung cấp eContract có giấy phép chứng thực thông điệp dữ liệu, xác thực định danh/VNeID mức 2, chữ ký số kèm dấu thời gian, gửi Nền tảng gắn mã định danh ID trong vòng 24 giờ theo khoản 4 Điều 6).
- **`ĐT-02` (Thời điểm có hiệu lực):** nhắc đối chiếu Điều 7 NĐ 337/2025/NĐ-CP (có hiệu lực kể từ thời điểm bên sau cùng ký số, gắn dấu thời gian và chứng thực thông điệp dữ liệu của nhà cung cấp eContract, trừ trường hợp các bên có thỏa thuận khác).
- **`ĐT-03` (Chuyển đổi hình thức):** nếu hợp đồng là bản chuyển đổi giữa giấy và điện tử, nhắc đối chiếu điều kiện xác thực chủ thể, ký số xác nhận của người có thẩm quyền NSDLĐ và gắn ID theo Điều 8 NĐ 337/2025/NĐ-CP.

### 6.6. Kiểm thử kỹ thuật, kiểm soát Lớp 2 và cổng CI bắt buộc

| Lớp kiểm soát | Nội dung bắt buộc |
|---|---|
| Đơn vị (Unit) | Mỗi biểu thức trích xuất có tối thiểu 10 ca dương tính và 10 ca âm tính (gồm số viết bằng chữ, dấu chấm/phẩy, NFC, đơn vị "ngày" so với "ngày làm việc", `PLACEHOLDER_BLANK`) |
| Quy tắc (Rule) | Mỗi quy tắc có ca dương tính, âm tính, ca biên đúng bằng ngưỡng (85%, 36 tháng, 60 ngày, 10 giờ/ngày, 11 và 13 ngày lễ), ca chuyển mốc ngày (31/12/2026 và 01/01/2027; 28/02/2027 và 01/03/2027) và ca thiếu hồ sơ |
| Kiểm thử validator bằng tập lỗi giữ kín (Mục 4.3 RCA) | Trước khi khóa Giai đoạn 1, một tác tử không viết script validator cài bí mật **15 đến 20 lỗi mới** vào bản sao `rulepack.json` và bộ Phiếu (sai `amountSubject`, thiếu `definitionRef`, lệch `penaltyStatus`, trùng số điều thiếu mã văn bản); script `kiem_quy_pham_10_chieu.py` phải bắt được **tối thiểu 80%** |
| Checklist kỹ thuật `kiem_e2_hdld_mv3.py` (E2) | Kiểm tự động: `"permissions": []`, không có `host_permissions`, CSP `connect-src 'none'`, cấm lệnh gọi mạng, `isEvalSupported: false` cho `pdf.js`, chuẩn hóa NFC, cấm `\b` cạnh chữ tiếng Việt, đồng bộ 100% DOM IDs, đối khớp `PRIVACY.md` |
| Quy tắc phiên làm việc & CI phát hành (Lớp 2) | Chia công việc theo đại lượng đo được (**tối đa 3 đến 5 quy tắc hoặc 1 đến 5 tệp sửa mỗi phiên** thay vì dựa vào bộ đếm token tự khai). Bản phát hành ZIP chỉ do GitHub Actions tạo sau khi vượt đủ cổng CI; **Gate kiểm SHA-256 `audit_manifest.json` đặt ở chế độ cưỡng chế chặn (blocking)** trên `main` và tag `v*` |

---

## 7. Kiểm thử độ chính xác khi không có chuyên gia và không có hợp đồng thật

Bối cảnh (Q11): dự án không sử dụng hợp đồng thật của doanh nghiệp và không có luật sư lao động ký duyệt. Kiểm thử nhằm kiểm chứng hai việc: (1) công cụ thực thi trung thực các quy tắc đã viết; (2) phát hiện lệch hiểu hoặc điểm mù giữa hai tác tử độc lập trước khi phát hành.

### 7.1. Ba nguồn mẫu kiểm thử và quy tắc tách tập Dev / Holdout

| Nguồn | Cách xây dựng và phân tách | Dùng để đo |
|---|---|---|
| **M1. Mẫu hợp đồng công khai (tối thiểu 30 đến 50 tệp)** | Người dùng tải 15 đến 20 tệp `.docx`, `.pdf` gốc vào thư mục Drive `Plugin rà soát hợp đồng lao động/Mau_kiem_thu_M1`; Antigravity bổ sung 20 đến 30 mẫu từ nguồn công khai và bộ tệp định dạng khó (track changes, bảng lồng, Unicode tổ hợp, PDF nhiều cột, PDF quét, PDF lỗi bảng mã). **Tách cứng ngay từ đầu:** 60% vào tập **Dev** (dùng tinh chỉnh parser, segmenter, regex) và 40% vào tập **Holdout khóa kín** (chỉ mở để đo lần cuối ở Giai đoạn 2) | Độ chính xác trích xuất trường số; tỷ lệ báo nhầm (FPR) trên điều khoản sạch; độ đồng thuận giữa hai tác tử |
| **M2. Hợp đồng cài lỗi độc lập** | Lấy các mẫu M1 sạch khác nhau, cài **đúng một lỗi đã biết** cho từng quy tắc theo tối thiểu **05 cấu trúc câu và ngữ cảnh khác nhau** (không lặp lại cùng một câu chỉ thay vài con số để bảo đảm tính độc lập thống kê) | Tỷ lệ phát hiện (Recall) và góp nguồn cảnh báo Đỏ độc lập cho Precision |
| **M3. Ca đối kháng (Adversarial)** | Viết tay các điều khoản né từ khóa, câu phủ định lồng ghép, điều khoản có lợi hơn cho NLĐ, dẫn chiếu sang nội quy, lương thử việc hợp pháp 85% của lương tối thiểu vùng, người lao động đã đóng BHXH ở HĐ đầu tiên | Báo nhầm trên ca biên (Precision/FPR) và bỏ sót ở ca khó |

### 7.2. Chấm mù độc lập hai tác tử và tường lửa vai trò

1. **Tường lửa vai trò cứng:** tác tử viết mã nguồn và biểu thức chính quy không được soạn mẫu M2, M3 và không được xem tập Holdout M1; tác tử còn lại (không đọc mã nguồn regex) trực tiếp xây dựng bộ M2, M3 và kiểm định trên Holdout.
2. **Chấm mù độc lập trên M1:** Claude và Antigravity nhận cùng bộ Phiếu 10 chiều và cùng tệp mẫu M1, chấm độc lập hoàn toàn (không xem kết quả của nhau và không xem kết quả công cụ), gắn nhãn mã quy tắc, đoạn trích, căn cứ và mức Đỏ/Vàng/Xám hoặc không vi phạm.
3. **Tính toán thống kê bằng script `tinh_thong_ke_kiem_dinh.py`:** tính tỷ lệ đồng thuận, hệ số Cohen's kappa theo từng quy tắc và khoảng tin cậy Clopper-Pearson một phía 95%. Mọi điểm lệch giữa hai bên được phân giải bằng nguyên văn văn bản gốc và ghi vào sổ đáp án tham chiếu.

### 7.3. Ngưỡng bắt buộc để mở mức Đỏ cho từng quy tắc nhóm A

| Chỉ số | Tập đo và đơn vị cỡ mẫu | Ngưỡng bắt buộc (áp dụng riêng cho từng quy tắc) |
|---|---|---|
| **Precision mức Đỏ** | Tính trên **số cảnh báo Đỏ độc lập** công cụ phát ra trên tập Holdout M1 + M2 (đa ngữ cảnh) + M3 | **Tối thiểu 29/29 cảnh báo Đỏ đúng** (hoặc 46 cảnh báo sai tối đa 1), bảo đảm cận dưới Clopper-Pearson một phía 95% **từ 90% trở lên** |
| **Báo nhầm (FPR) mức Đỏ** | Tính trên **tối thiểu 29 điều khoản sạch hoặc ca đối kháng âm tính** (Holdout M1 sạch + M3) | **0 cảnh báo Đỏ sai** |
| **Phát hiện lỗi cài sẵn (Recall)** | Trên tập M2 (đa cấu trúc diễn đạt, do tác tử độc lập tạo) | **Từ 90% trở lên** (hoặc tối thiểu 26/29 biến thể độc lập) |
| **Độ đồng thuận giữa hai tác tử** | Trên tập M1 | **Cohen's kappa từ 0,6 trở lên**; dưới 0,6 phải dừng sửa lại Phiếu quy phạm trước khi đo lại |
| **Trích xuất trường số** | Trên tập Holdout M1 + M2, tách theo định dạng | **`.docx` từ 97% trở lên**; **`.pdf` có lớp chữ từ 90% trở lên**; nhận diện **100%** PDF quét và PDF lỗi bảng mã |

Quy tắc không đạt bất kỳ dòng nào trong bảng trên phải giữ ở mức Vàng (hoặc gỡ bỏ). Nhóm C tối đa Vàng; nhóm D luôn ở mức Xám.

### 7.4. Giới hạn phải công bố minh bạch trên báo cáo phát hành

1. **Vòng tròn quy tắc:** M2 và đáp án tham chiếu đều bám theo Phiếu quy phạm; kiểm định chứng minh công cụ trung thành với Phiếu, không thay thế thẩm định của luật sư lao động.
2. **Điểm mù chung của mô hình ngôn ngữ:** hai tác tử khác nhau vẫn có thể cùng hiểu lệch một ngoại lệ pháp lý hiếm gặp; kappa cao chỉ phản ánh độ rõ của Phiếu.
3. **Tính đại diện của mẫu công khai:** hợp đồng mẫu trên mạng không bao phủ hết biến thể tự soạn trong doanh nghiệp; mọi con số đo được ghi rõ là *"số liệu kiểm thử nội bộ trên bộ mẫu công khai và mẫu cài lỗi, chưa kiểm định trên hợp đồng thật"*.
4. **Biện pháp bù:** đối chiếu nguyên văn tự động 100%, đọc luật mù hai tác tử kèm sổ phản ví dụ, cảnh báo miễn trừ rõ ràng, và nút xuất bản khử nhận dạng khóa cứng để doanh nghiệp hoặc đơn vị tư vấn góp ý kỹ thuật khi phát hiện cảnh báo sai.

---

## 8. Lộ trình triển khai, chủ sở hữu và mốc kiểm soát (E4)

Do toàn bộ văn bản pháp luật lõi (bao gồm `Luật 52/2026/QH16`, `NĐ 337/2025/NĐ-CP`, `TT 08/2026/TT-BNV`, `NQ 44/2026/NQ-CP`) đã có sẵn trong kho Drive, **Luồng B của người dùng được rút gọn tối đa** và không còn chặn Luồng A.

| Giai đoạn & Mốc dự kiến | Chủ sở hữu | Đầu việc cụ thể | Điều kiện hoàn thành (Exit Gate) |
|---|---|---|---|
| **GĐ 0. Chuẩn bị & Khóa nền** *(Tuần 1 đến Tuần 2–3, chạy hai luồng song song)* | **Luồng A:** Antigravity & Claude (phân vai tường lửa)<br>**Luồng B:** Người dùng | **Luồng A1 (Pháp lý):** Lập Phiếu 10 chiều (T2) cho **12 quy tắc lõi** kèm đọc luật mù độc lập và tối thiểu 03 phản ví dụ/quy tắc; rà chuỗi sửa đổi BLLĐ 2019 và NĐ 145/2020; chạy script tách Phụ lục địa bàn NĐ 293/2025 và NĐ 399/2026 thành 02 tệp JSON có kiểm tổng số đơn vị.<br>**Luồng A2 (Kỹ thuật):** Tạo kho mã mới, kế thừa hạ tầng CI + `defect_ledger.json` + `watchlist_manifest.json` (khóa Gate SHA-256 thành blocking); dựng **bản thử dọc MV3** (`permissions: []`, CSP chặt, `pdf.js` + parser `.docx` xử lý track changes/PDF lỗi bảng mã).<br>**Luồng B (Người dùng):** Nạp 15 đến 20 mẫu gốc vào `Mau_kiem_thu_M1`; hỏi nhanh 05 doanh nghiệp/nhân sự về định dạng tệp, chính sách IT và 05 lỗi hay gặp. | 12/12 Phiếu lõi đạt 0 lỗi Nghiêm trọng sau đọc luật mù; 02 JSON địa bàn khớp 100% số đơn vị hành chính; bản thử dọc đọc sạch 03 tệp khó dưới CSP chặt; nhận bộ mẫu M1 và kết quả khảo sát nhanh. |
| **GĐ 1. Dựng bản dùng thử** *(Tuần 4 đến Tuần 10–11)* | **Mã nguồn & parser:** Tác tử A<br>**Mẫu M2/M3 & tập lỗi giữ kín:** Tác tử B (tường lửa) | Hoàn thiện bộ đọc `.docx`/`.pdf`, phân đoạn, trích xuất trường + `PLACEHOLDER_BLANK`, lõi đánh giá 2 mốc ngày tách khỏi `chrome.*`; lập Phiếu và mã hóa toàn bộ 25 đến 30 quy tắc (kể cả `TG-03A/B`, `CD-04A/B`, `BH-01A/B` và mô-đun `ĐT-01..03`) ở mức Vàng/Xám; giao diện trang rà soát và báo cáo ẩn danh bật mặc định; xây script `kiem_quy_pham_10_chieu.py` và `kiem_e2_hdld_mv3.py`; tách M1 thành 60% Dev / 40% Holdout. | Trích xuất trên tập kiểm đạt `.docx >= 97%`, `.pdf >= 90%`, chặn 100% PDF quét/lỗi bảng mã; script validator bắt >= 80% trên 15 đến 20 lỗi giữ kín; CI xanh toàn bộ cổng gồm Gate SHA-256 blocking. |
| **GĐ 2. Kiểm định Holdout & Phát hành v1.0** *(Tuần 12 đến Tuần 15)* | **Chấm mù độc lập:** Claude & Antigravity<br>**Phát hành:** CI + Người dùng duyệt | Chấm mù tập Holdout M1; chạy thống kê Clopper-Pearson & Cohen's kappa bằng `tinh_thong_ke_kiem_dinh.py`; quy tắc nhóm A đạt đủ ngưỡng Mục 7.3 mới mở Đỏ, còn lại giữ Vàng hoặc gỡ; đóng gói bản phát hành qua CI kèm `SHA256SUMS.txt` và `audit_manifest.json`; xuất báo cáo kiểm định công bố rõ giới hạn Mục 7.4. | Mọi quy tắc mở Đỏ đạt đầy đủ 5 tiêu chí Mục 7.3; 0 lỗi chặn trên `defect_ledger.json`; bản ZIP ký bởi CI sẵn sàng phân phối. |
| **GĐ 3. Vận hành & Mở rộng** *(Sau phát hành)* | Nhóm dự án & Người dùng | Kích hoạt theo dõi định kỳ `watchlist_manifest.json` (dự thảo sửa NĐ 145/2020, sửa Điều 13 NĐ 283/2026); mở rộng mô-đun người lao động nước ngoài, an toàn vệ sinh lao động (Luật 57/2026/QH16) và xem xét hỗ trợ ảnh chụp nếu công nghệ OCR cục bộ đạt chuẩn. | Phát hành theo từng gói rule pack có số phiên bản và biên bản kiểm toán riêng. |

---

## 9. Phụ lục A. Nguyên văn các căn cứ chính đã đối chiếu trong kho Drive

Trích trực tiếp từ các tệp `.docx` gốc trong thư mục Drive `Văn bản pháp luật/16_Lao động và việc làm`, đối chiếu ngày 14/12/2026 đến 18/12/2026:

1. **Bộ luật Lao động số 45/2019/QH14:**
   - Khoản 1 Điều 14: *"Hợp đồng lao động được giao kết thông qua phương tiện điện tử dưới hình thức thông điệp dữ liệu theo quy định của pháp luật về giao dịch điện tử có giá trị như hợp đồng lao động bằng văn bản."*
   - Điều 17: *"1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động. 2. Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động. 3. Buộc người lao động thực hiện hợp đồng lao động để trả nợ cho người sử dụng lao động."*
   - Điểm b khoản 1 Điều 20: *"Hợp đồng lao động xác định thời hạn là hợp đồng mà trong đó hai bên xác định thời hạn, thời điểm chấm dứt hiệu lực của hợp đồng trong thời gian không quá 36 tháng kể từ thời điểm có hiệu lực của hợp đồng."*
   - Khoản 2 Điều 22: *"Phụ lục hợp đồng lao động quy định chi tiết, sửa đổi, bổ sung một số điều, khoản của hợp đồng lao động nhưng không được sửa đổi thời hạn của hợp đồng lao động."*
   - Khoản 2 và khoản 3 Điều 24: *"Nội dung chủ yếu của hợp đồng thử việc gồm thời gian thử việc và nội dung quy định tại các điểm a, b, c, đ, g và h khoản 1 Điều 21 của Bộ luật này."* / *"Không áp dụng thử việc đối với người lao động giao kết hợp đồng lao động có thời hạn dưới 01 tháng."*
   - Điều 25: *"chỉ được thử việc một lần đối với một công việc"*; *"Không quá 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên"*; *"Không quá 06 ngày làm việc đối với công việc khác."*
   - Điều 26: *"Tiền lương của người lao động trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó."*
   - Khoản 1 Điều 35: *"Ít nhất 45 ngày nếu làm việc theo hợp đồng lao động không xác định thời hạn"*; *"Ít nhất 30 ngày nếu làm việc theo hợp đồng lao động xác định thời hạn có thời hạn từ 12 tháng đến 36 tháng"*; *"Ít nhất 03 ngày làm việc nếu làm việc theo hợp đồng lao động xác định thời hạn có thời hạn dưới 12 tháng"*.
   - Điều 50: *"Tòa án nhân dân có quyền tuyên bố hợp đồng lao động vô hiệu."*
   - Khoản 3 Điều 102: *"Mức khấu trừ tiền lương hằng tháng không được quá 30% tiền lương thực trả hằng tháng của người lao động sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp, thuế thu nhập cá nhân."*
   - Khoản 1 và khoản 2 Điều 105: *"Thời giờ làm việc bình thường không quá 08 giờ trong 01 ngày và không quá 48 giờ trong 01 tuần."* / *"không quá 10 giờ trong 01 ngày và không quá 48 giờ trong 01 tuần"*.
   - Khoản 2 Điều 127: *"Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động."*
   - Khoản 2 Điều 151: *"Thời hạn của hợp đồng lao động đối với người lao động nước ngoài làm việc tại Việt Nam không được vượt quá thời hạn của Giấy phép lao động."*
   - Khoản 3 Điều 168: *"Đối với người lao động không thuộc đối tượng tham gia bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp thì người sử dụng lao động có trách nhiệm chi trả thêm cùng lúc với kỳ trả lương một khoản tiền cho người lao động tương đương với mức người sử dụng lao động đóng bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp cho người lao động theo quy định của pháp luật về bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp."*

2. **Luật số 52/2026/QH16 (sửa đổi Bộ luật Lao động, Luật Việc làm và một số luật):**
   - Khoản 8 Điều 1 (bổ sung điểm g và điểm h khoản 1 Điều 112 BLLĐ): *"g) Ngày Tổ quốc tri ân và Ngày Thương binh, liệt sĩ: 01 ngày (ngày 27 tháng 7 dương lịch); h) Ngày Văn hóa Việt Nam: 01 ngày (ngày 24 tháng 11 dương lịch)."*
   - Khoản 1 Điều 6: *"Luật này có hiệu lực thi hành từ ngày 01 tháng 3 năm 2027."*

3. **Nghị định số 283/2026/NĐ-CP (xử phạt vi phạm hành chính về lao động, BHXH):**
   - Khoản 1 Điều 7: *"Mức phạt tiền đối với tổ chức bằng 02 lần mức phạt tiền đối với cá nhân."*
   - Khoản 1 Điều 15: phạt hành vi *"giao kết hợp đồng lao động không đầy đủ các nội dung chủ yếu của hợp đồng lao động theo quy định của pháp luật"* (từ 2.000.000 đến 25.000.000 đồng theo số người lao động); không quy định hành vi đối với hợp đồng thử việc thiếu nội dung.
   - Khoản 2 Điều 16: phạt tiền từ 2.000.000 đến 5.000.000 đồng đối với các hành vi về thử việc, trong đó điểm d ghi rõ *"Không giao kết hợp đồng lao động khi thử việc đạt yêu cầu đối với trường hợp hai bên có giao kết hợp đồng thử việc."*
   - Khoản 2 Điều 18: phạt tiền từ 1.000.000 đến 20.000.000 đồng theo số người lao động đối với hành vi *"Sửa đổi thời hạn của hợp đồng bằng phụ lục hợp đồng lao động"* và *"không trả hoặc trả không đủ tiền cho người lao động theo quy định của pháp luật khi đơn phương chấm dứt hợp đồng lao động trái pháp luật"*.
   - Khoản 3 Điều 25: phạt tiền từ 20.000.000 đến 40.000.000 đồng đối với hành vi điểm c *"Dùng hình thức phạt tiền hoặc cắt lương thay việc xử lý kỷ luật lao động"* và điểm d *"Xử lý kỷ luật lao động đối với người lao động có hành vi vi phạm không được quy định trong nội quy lao động hoặc không thỏa thuận trong hợp đồng lao động đã giao kết hoặc pháp luật về lao động không quy định"*.
   - Khoản 1 Điều 66: *"Nghị định này có hiệu lực thi hành từ ngày 10 tháng 9 năm 2026."*

4. **Nhóm văn bản Bảo hiểm (BHXH, BHYT, BHTN, BHTNLĐ-BNN):**
   - Điểm b khoản 5 Điều 13 Luật Bảo hiểm y tế (`40/VBHN-VPQH`): *"Người thuộc đối tượng quy định tại các điểm a, c, d, đ và e khoản 1 Điều 12 của Luật này đồng thời có một hoặc nhiều hợp đồng lao động thì đóng bảo hiểm y tế theo hợp đồng lao động làm căn cứ tham gia bảo hiểm xã hội bắt buộc"*.
   - Đoạn cuối khoản 1 Điều 31 Luật Việc làm số 74/2025/QH15: *"Trong trường hợp người lao động đồng thời thuộc nhiều đối tượng tham gia bảo hiểm thất nghiệp khác nhau quy định tại khoản này thì người lao động và người sử dụng lao động có trách nhiệm tham gia bảo hiểm thất nghiệp cùng với việc tham gia bảo hiểm xã hội bắt buộc."*
   - Khoản 1 Điều 32 Luật Việc làm số 74/2025/QH15: *"Việc xác định đối tượng tham gia bảo hiểm thất nghiệp, đăng ký tham gia bảo hiểm thất nghiệp, điều chỉnh thông tin đăng ký kê khai tham gia bảo hiểm thất nghiệp được thực hiện đồng bộ với việc xác định đối tượng tham gia bảo hiểm xã hội bắt buộc..."*
   - Khoản 4 Điều 30 Nghị định số 374/2025/NĐ-CP: *"Người lao động giao kết nhiều hợp đồng lao động khi chấm dứt hợp đồng lao động đang tham gia bảo hiểm thất nghiệp phải thông báo với người sử dụng lao động kế tiếp để tiếp tục tham gia bảo hiểm thất nghiệp theo quy định."*
   - Khoản 2 Điều 43 Luật An toàn, vệ sinh lao động (`14/VBHN-VPQH`): *"Trường hợp người lao động giao kết hợp đồng lao động với nhiều người sử dụng lao động thì người sử dụng lao động phải đóng bảo hiểm tai nạn lao động, bệnh nghề nghiệp theo từng hợp đồng lao động đã giao kết nếu người lao động thuộc đối tượng phải tham gia bảo hiểm xã hội bắt buộc."*
   - Khoản 1 Điều 8 Nghị định số 424/2026/NĐ-CP: *"Nghị định này có hiệu lực thi hành từ ngày 01 tháng 02 năm 2027."*

5. **Nhóm văn bản Hợp đồng lao động điện tử và tổ chức bộ máy:**
   - Điều 7 Nghị định số 337/2025/NĐ-CP: *"Hợp đồng lao động điện tử có hiệu lực kể từ thời điểm bên sau cùng ký số, dấu thời gian gắn kèm chữ ký số của các chủ thể tham gia giao kết và chứng thực thông điệp dữ liệu của Nhà cung cấp eContract vào hợp đồng lao động điện tử, trừ trường hợp các bên có thỏa thuận khác."*
   - Điểm d khoản 1 Điều 1 Nghị quyết số 44/2026/NQ-CP: *"Từ ngày 01 tháng 01 năm 2027, việc giao kết hợp đồng lao động điện tử phải đảm bảo điều kiện, phương thức quy định tại Điều 6 Nghị định số 337/2025/NĐ-CP ngày 24 tháng 12 năm 2025 của Chính phủ."*
   - Điều 80 Nghị định số 129/2025/NĐ-CP: *"1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 7 năm 2025. 2. Nghị định này hết hiệu lực kể từ ngày 01 tháng 3 năm 2027..."*
   - Khoản 1 Điều 7 Nghị định số 330/2026/NĐ-CP: *"Mục 6 Chương II Nghị định này quy định về mức phạt tiền được áp dụng đối với hành vi vi phạm hành chính trong lĩnh vực bảo vệ dữ liệu cá nhân do tổ chức thực hiện."*

---

## 10. Trạng thái chốt kế hoạch và điều kiện khởi chạy Giai đoạn 0

Toàn bộ câu hỏi mở từ bản 0.1 đến bản 0.4 đã được đối chiếu nguyên văn và giải quyết dứt điểm:

| Hạng mục | Trạng thái | Kết quả chốt |
|---|---|---|
| Câu hỏi 1 (`FORM-03B`) | **Đã chốt** | Không thuộc khoản 1 Điều 15 NĐ 283/2026; gán `no-provision-found` |
| Câu hỏi 2 (`BH-01A` đa hợp đồng BHYT, BHTN, BHTNLĐ-BNN) | **Đã chốt** | BHXH, BHYT, BHTN đồng bộ theo HĐ giao kết đầu tiên; BHTNLĐ-BNN đóng theo từng HĐ; tách nhánh `BH-01B` |
| Câu hỏi 3 (Danh mục tái dùng `monday-web-legal-doctor`) | **Đã chốt** | Tái dùng 80 đến 95% hạ tầng QA/CI (khóa Gate SHA-256 blocking); viết mới 85 đến 90% mã nguồn chạy |
| Nạp Luật 52/2026/QH16 và NĐ 337/2025/NĐ-CP vào kho Drive | **Đã hoàn thành** | Đã có bản gốc trong `16_Lao động và việc làm` cùng `TT 08/2026/TT-BNV`, `NQ 44/2026/NQ-CP`, `05/VBHN-BNV` |
| Luồng B của người dùng (15 đến 20 mẫu M1 và khảo sát 05 doanh nghiệp) | **Sẵn sàng thực hiện song song** | Chạy song song cùng Luồng A Giai đoạn 0, không chặn việc bắt đầu lập 12 Phiếu lõi và dựng bản thử dọc |

**Kế hoạch bản 1.0 đủ điều kiện khởi chạy ngay Giai đoạn 0.**

---

*Tài liệu này là kế hoạch nghiên cứu và xây dựng phần mềm nội bộ, không phải ý kiến tư vấn pháp lý về bất kỳ hợp đồng lao động cụ thể nào.*
