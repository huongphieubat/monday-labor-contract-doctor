# GÓI ĐỌC LUẬT MÙ ĐỘC LẬP 12 QUY TẮC LÕI GIAI ĐOẠN 0 (DÀNH CHO CLAUDE)

**Dự án:** MONDAY Labor Contract Doctor
**Giai đoạn / Mốc:** Giai đoạn 0, Mốc 0.3 (Đọc luật mù độc lập 12 quy tắc lõi tầng T2)
**Ngày chốt nguồn pháp luật:** 18/12/2026
**Ranh giới tường lửa:** Tài liệu này chỉ cung cấp danh sách 12 mã quy tắc lõi kèm phạm vi kiểm tra trung tính và nguyên văn 85 Điều pháp luật trích xuất trực tiếp từ 09 tệp `.docx` gốc trong kho Google Drive. Tài liệu tuyệt đối không chứa bất kỳ Phiếu quy phạm, kết luận phân tích, khung chế tài đã giải mã hay phản ví dụ nào của tác tử soạn thảo.

## 1. Yêu cầu thực hiện đối với tác tử đọc luật mù độc lập (Claude)

1. Không mở và không tham khảo tệp `rulepacks/vn-2026/legal_rule_cards_core12.json` hoặc báo cáo tóm tắt Gói Phiếu trước khi hoàn tất bảng đọc luật mù độc lập.
2. Dựa hoàn toàn trên nguyên văn các điều khoản tại Mục 3 dưới đây (và tệp gốc trong kho Drive nếu cần kiểm tra mở rộng), lập bảng phân tích độc lập cho từng mã trong 12 mã quy tắc theo đủ 10 chiều của lược đồ `rulepacks/vn-2026/legal_rule_cards_hdld.schema.json`:
   - Chiều 1: Khóa căn cứ `DOC_CODE:CITATION`, chuỗi sửa đổi đến năm 2026/2027 và quan hệ thứ bậc văn bản.
   - Chiều 2: Chủ thể áp dụng, điều khoản định nghĩa (`definitionRef`) và toàn bộ ngoại lệ luật định.
   - Chiều 3: Ánh xạ một đối một giữa hành vi và điều khoản xử phạt, thời điểm phát sinh chế tài (`khi_giao_ket`, `khi_thuc_hien`, `khi_giao_ket_hoac_thuc_hien`, `khong_ap_dung`) và rủi ro vô hiệu từng phần.
   - Chiều 4: Trạng thái chế tài thuộc đúng 05 giá trị (`verified`, `legacy-pending-replacement`, `source-not-loaded`, `no-provision-found`, `no-penalty-decree`), chủ thể mức phạt gốc (`individual`, `org`, `none`), khung phạt cá nhân, khung phạt tổ chức, các bậc theo số lượng người lao động và biện pháp khắc phục hậu quả.
   - Chiều 5: Cơ quan, chức danh có thẩm quyền xử phạt và quản lý nhà nước hiện hành (cập nhật theo mô hình chính quyền địa phương 02 cấp và cơ cấu Bộ Nội vụ, Sở Nội vụ).
   - Chiều 6: Ngày bắt đầu hiệu lực quy phạm nội dung, ngày hiệu lực chế tài, quy tắc chuyển tiếp và mã theo dõi `watchList`.
   - Chiều 7: Chứng cứ quan sát được trong văn bản hợp đồng, biến Hồ sơ hợp đồng bắt buộc khai và yếu tố ngoài văn bản.
   - Chiều 8: Phạm vi lãnh thổ và áp dụng đối với người lao động nước ngoài làm việc tại Việt Nam.
   - Chiều 9: Chiến lược đánh giá hai mốc ngày (`effectiveDate` và `reviewDate`) kèm cảnh báo ngưỡng sắp thay đổi trong 90 ngày tới.
   - Chiều 10: Tình trạng thời điểm hành vi (`ongoing`, `completed`, `mixed`) và nguyên tắc không áp hồi tố chế tài hành chính mới cho hành vi đã kết thúc.
   - Sổ phản ví dụ hợp pháp: tự đề xuất tối thiểu 03 tình huống hợp pháp hoặc thiếu dữ liệu dễ bị báo nhầm cho mỗi quy tắc.
3. Sau khi khóa bảng đọc luật mù, đối khớp từng chiều với `legal_rule_cards_core12.json`, giải quyết mọi điểm lệch bằng nguyên văn điều luật và ghi biên bản vào `reviewLog`.

## 2. Danh sách 12 mã quy tắc lõi và danh mục 09 tệp văn bản gốc

### 2.1. Danh sách 12 mã quy tắc cần lập bảng đọc luật mù

| STT | Mã quy tắc | Lô | Vấn đề pháp lý cần đối chiếu độc lập từ nguyên văn |
|---|---|---|---|
| 1 | `FORM-01` | Lô 1 | Thời hạn tối đa của hợp đồng lao động xác định thời hạn (cách tính theo lịch tháng kể từ thời điểm có hiệu lực). |
| 2 | `FORM-03A` | Lô 1 | Danh mục nội dung chủ yếu bắt buộc của hợp đồng lao động (kể cả dẫn chiếu và trường hợp giảm nội dung). |
| 3 | `FORM-03B` | Lô 1 | Danh mục nội dung chủ yếu bắt buộc của hợp đồng thử việc độc lập và chế tài hành chính tương ứng (nếu có). |
| 4 | `FORM-04` | Lô 1 | Sử dụng phụ lục hợp đồng lao động để sửa đổi thời hạn của hợp đồng lao động. |
| 5 | `BAN-01` | Lô 2 | Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động. |
| 6 | `BAN-02` | Lô 2 | Yêu cầu người lao động đặt cọc, ký quỹ hoặc thực hiện biện pháp bảo đảm bằng tiền, tài sản khác cho việc thực hiện hợp đồng lao động. |
| 7 | `TV-01` | Lô 2 | Áp dụng thử việc đối với người lao động giao kết hợp đồng lao động có thời hạn dưới 01 tháng. |
| 8 | `TV-02` | Lô 2 | Giới hạn thời gian thử việc tối đa theo nhóm công việc, chức danh và trình độ chuyên môn, kỹ thuật. |
| 9 | `TV-03` | Lô 3 | Mức tiền lương tối thiểu của người lao động trong thời gian thử việc so với mức lương của công việc đó. |
| 10 | `TV-04` | Lô 3 | Số lần thử việc tối đa đối với một công việc và việc kéo dài, gia hạn thời gian thử việc. |
| 11 | `LG-01` | Lô 3 | Mức lương theo công việc hoặc chức danh so với mức lương tối thiểu vùng (theo tháng hoặc theo giờ) qua hai mốc thời điểm năm 2026 và từ ngày 01/01/2027. |
| 12 | `LG-02` | Lô 3 | Quy định phạt tiền hoặc cắt lương thay việc xử lý kỷ luật lao động. |

### 2.2. Danh mục 09 tệp `.docx` gốc và khóa mã văn bản chuẩn (`DOC_CODE`)

| Mã `DOC_CODE` | Văn bản pháp luật | Tên tệp `.docx` gốc trong kho Drive | SHA-256 tệp `.docx` gốc | Số Điều trích |
|---|---|---|---|---|
| `BLLD-45-2019` | Bộ luật Lao động số 45/2019/QH14 ngày 20/11/2019 (hiệu lực từ 01/01/2021) | `01-BỘ LUẬT_45-2019-QH14_2019-11-20_Lao động_333670.docx` | `0752306d1018c236945c1c34f0ac9e45ce2d2897688c6f9718d3996b4876f5cd` | 40 |
| `LUAT-52-2026` | Luật số 52/2026/QH16 ngày 21/11/2026 sửa đổi, bổ sung một số điều của Bộ luật Lao động, Luật Lưu trữ, Luật Bình đẳng giới, Luật Hoạt động chữ thập đỏ và Luật Việc làm (hiệu lực từ 01/03/2027) | `01-LUẬT_52-2026-QH16_2026-11-21_Sửa đổi Bộ luật Lao động, Luật Việc làm (hiệu lực từ 2027-03-01)_736662.docx` | `e809152430916064f99c3f34004f64ee5bb25c8f0b15418c0044d5ab2d1c6dd9` | 2 |
| `LUAT-DN-67-VBHN-2025` | Luật Doanh nghiệp (Văn bản hợp nhất số 67/VBHN-VPQH ngày 15/08/2025) | `01-LUẬT_67-VBHN-VPQH_2025-08-15_Doanh nghiệp (hợp nhất)_671127.docx` | `bcd5600ead64cd6419b623b7ca875709f616892a1a0b4d5c5bb84ae28a64852f` | 1 |
| `TT-10-2020` | Thông tư số 10/2020/TT-BLĐTBXH ngày 12/11/2020 quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về nội dung của hợp đồng lao động (hiệu lực từ 01/01/2021) | `03-TT_10-2020-TT-BLĐTBXH_2020-11-12_Hướng dẫn Bộ luật Lao động về nội dung hợp đồng lao động_454406.docx` | `5c5b2cb575cd06fc67e85725a8e6d72b979ea4ff95d0fa16f9775e7c9675310a` | 6 |
| `ND-145-2020` | Nghị định số 145/2020/NĐ-CP ngày 14/12/2020 quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động (hiệu lực từ 01/02/2021) | `02-NĐ_145-2020-NĐ-CP_2020-12-14_Hướng dẫn Bộ luật Lao động về điều kiện và quan hệ lao động_459400.docx` | `e64ef7405be75a2b226f9a68a6fec0ca8cc1f224d1a2e31972376d4e4a8e27cc` | 5 |
| `ND-129-2025` | Nghị định số 129/2025/NĐ-CP ngày 11/06/2025 quy định về phân định thẩm quyền của chính quyền địa phương 02 cấp trong lĩnh vực quản lý nhà nước của Bộ Nội vụ (hiệu lực từ 01/07/2025 đến 01/03/2027) | `02-NĐ_129-2025-NĐ-CP_2025-06-11_Phân định thẩm quyền 2 cấp Bộ Nội vụ (hết hiệu lực từ 2027-03-01)_660603.docx` | `e69d4936177fdd486cefb5521c7fa8fd7bb6fccbb99c36e375ac580724283a26` | 3 |
| `ND-283-2026` | Nghị định số 283/2026/NĐ-CP ngày 15/07/2026 quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng (hiệu lực từ 10/09/2026) | `02-NĐ_283-2026-NĐ-CP_2026-07-15_Xử phạt VPHC về lao động, BHXH, người lao động làm việc ở nước ngoài_642116.docx` | `5a3245f1d8673fa2114ba2035a2b20dff735c37908779a1da62bf959b87fd664` | 18 |
| `ND-293-2025` | Nghị định số 293/2025/NĐ-CP ngày 10/11/2025 quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động (hiệu lực từ 01/01/2026 đến hết 31/12/2026) | `02-NĐ_293-2025-NĐ-CP_2025-11-10_Mức lương tối thiểu người lao động (hết hiệu lực từ 2027-01-01)_665866.docx` | `d7e95b0a04d5323c6e3980a5b931f2bfe4cc14c3857da1697d93c79727822d2a` | 5 |
| `ND-399-2026` | Nghị định số 399/2026/NĐ-CP ngày 02/11/2026 quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động (hiệu lực từ 01/01/2027) | `02-NĐ_399-2026-NĐ-CP_2026-11-02_Mức lương tối thiểu người lao động (hiệu lực từ 2027-01-01)_731671.docx` | `1e40d454e2e7921be3c5787af250cf78d7e7fbfb57ef5a0b5b1b0d91dd15ea13` | 5 |

## 3. Nguyên văn các điều khoản pháp luật liên quan và điều được dẫn chiếu

### 3.1. `BLLD-45-2019`: Bộ luật Lao động số 45/2019/QH14 ngày 20/11/2019 (hiệu lực từ 01/01/2021)

- **Tệp nguồn:** `01-BỘ LUẬT_45-2019-QH14_2019-11-20_Lao động_333670.docx`
- **SHA-256 đầy đủ:** `0752306d1018c236945c1c34f0ac9e45ce2d2897688c6f9718d3996b4876f5cd`

#### `BLLD-45-2019:D2` (Điều 2. Đối tượng áp dụng)

```text
Điều 2. Đối tượng áp dụng
1. Người lao động, người học nghề, người tập nghề và người làm việc không có quan hệ lao động.
2. Người sử dụng lao động.
3. Người lao động nước ngoài làm việc tại Việt Nam.
4. Cơ quan, tổ chức, cá nhân khác có liên quan trực tiếp đến quan hệ lao động.
```

#### `BLLD-45-2019:D3` (Điều 3. Giải thích từ ngữ)

```text
Điều 3. Giải thích từ ngữ
Trong Bộ luật này, các từ ngữ dưới đây được hiểu như sau:
1. Người lao động là người làm việc cho người sử dụng lao động theo thỏa thuận, được trả lương và chịu sự quản lý, điều hành, giám sát của người sử dụng lao động.
Độ tuổi lao động tối thiểu của người lao động là đủ 15 tuổi, trừ trường hợp quy định tại Mục 1 Chương XI của Bộ luật này.
2. Người sử dụng lao động là doanh nghiệp, cơ quan, tổ chức, hợp tác xã, hộ gia đình, cá nhân có thuê mướn, sử dụng người lao động làm việc cho mình theo thỏa thuận; trường hợp người sử dụng lao động là cá nhân thì phải có năng lực hành vi dân sự đầy đủ.
3. Tổ chức đại diện người lao động tại cơ sở là tổ chức được thành lập trên cơ sở tự nguyện của người lao động tại một đơn vị sử dụng lao động nhằm mục đích bảo vệ quyền và lợi ích hợp pháp, chính đáng của người lao động trong quan hệ lao động thông qua thương lượng tập thể hoặc các hình thức khác theo quy định của pháp luật về lao động. Tổ chức đại diện người lao động tại cơ sở bao gồm công đoàn cơ sở và tổ chức của người lao động tại doanh nghiệp.
4. Tổ chức đại diện người sử dụng lao động là tổ chức được thành lập hợp pháp, đại diện và bảo vệ quyền, lợi ích hợp pháp của người sử dụng lao động trong quan hệ lao động.
5. Quan hệ lao động là quan hệ xã hội phát sinh trong việc thuê mướn, sử dụng lao động, trả lương giữa người lao động, người sử dụng lao động, các tổ chức đại diện của các bên, cơ quan nhà nước có thẩm quyền. Quan hệ lao động bao gồm quan hệ lao động cá nhân và quan hệ lao động tập thể.
6. Người làm việc không có quan hệ lao động là người làm việc không trên cơ sở thuê mướn bằng hợp đồng lao động.
7. Cưỡng bức lao động là việc dùng vũ lực, đe dọa dùng vũ lực hoặc các thủ đoạn khác để ép buộc người lao động phải làm việc trái ý muốn của họ.
8. Phân biệt đối xử trong lao động là hành vi phân biệt, loại trừ hoặc ưu tiên dựa trên chủng tộc, màu da, nguồn gốc quốc gia hoặc nguồn gốc xã hội, dân tộc, giới tính, độ tuổi, tình trạng thai sản, tình trạng hôn nhân, tôn giáo, tín ngưỡng, chính kiến, khuyết tật, trách nhiệm gia đình hoặc trên cơ sở tình trạng nhiễm HIV hoặc vì lý do thành lập, gia nhập và hoạt động công đoàn, tổ chức của người lao động tại doanh nghiệp có tác động làm ảnh hưởng đến bình đẳng về cơ hội việc làm hoặc nghề nghiệp.
Việc phân biệt, loại trừ hoặc ưu tiên xuất phát từ yêu cầu đặc thù của công việc và các hành vi duy trì, bảo vệ việc làm cho người lao động dễ bị tổn thương thì không bị xem là phân biệt đối xử.
9. Quấy rối tình dục tại nơi làm việc là hành vi có tính chất tình dục của bất kỳ người nào đối với người khác tại nơi làm việc mà không được người đó mong muốn hoặc chấp nhận. Nơi làm việc là bất kỳ nơi nào mà người lao động thực tế làm việc theo thỏa thuận hoặc phân công của người sử dụng lao động.
```

#### `BLLD-45-2019:D13` (Điều 13. Hợp đồng lao động)

```text
Điều 13. Hợp đồng lao động
1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ của mỗi bên trong quan hệ lao động.
Trường hợp hai bên thỏa thuận bằng tên gọi khác nhưng có nội dung thể hiện về việc làm có trả công, tiền lương và sự quản lý, điều hành, giám sát của một bên thì được coi là hợp đồng lao động.
2. Trước khi nhận người lao động vào làm việc thì người sử dụng lao động phải giao kết hợp đồng lao động với người lao động.
```

#### `BLLD-45-2019:D14` (Điều 14. Hình thức hợp đồng lao động)

```text
Điều 14. Hình thức hợp đồng lao động
1. Hợp đồng lao động phải được giao kết bằng văn bản và được làm thành 02 bản, người lao động giữ 01 bản, người sử dụng lao động giữ 01 bản, trừ trường hợp quy định tại khoản 2 Điều này.
Hợp đồng lao động được giao kết thông qua phương tiện điện tử dưới hình thức thông điệp dữ liệu theo quy định của pháp luật về giao dịch điện tử có giá trị như hợp đồng lao động bằng văn bản.
2. Hai bên có thể giao kết hợp đồng lao động bằng lời nói đối với hợp đồng có thời hạn dưới 01 tháng, trừ trường hợp quy định tại khoản 2 Điều 18, điểm a khoản 1 Điều 145 và khoản 1 Điều 162 của Bộ luật này.
```

#### `BLLD-45-2019:D15` (Điều 15. Nguyên tắc giao kết hợp đồng lao động)

```text
Điều 15. Nguyên tắc giao kết hợp đồng lao động
1. Tự nguyện, bình đẳng, thiện chí, hợp tác và trung thực.
2. Tự do giao kết hợp đồng lao động nhưng không được trái pháp luật, thỏa ước lao động tập thể và đạo đức xã hội.
```

#### `BLLD-45-2019:D16` (Điều 16. Nghĩa vụ cung cấp thông tin khi giao kết hợp đồng lao động)

```text
Điều 16. Nghĩa vụ cung cấp thông tin khi giao kết hợp đồng lao động
1. Người sử dụng lao động phải cung cấp thông tin trung thực cho người lao động về công việc, địa điểm làm việc, điều kiện làm việc, thời giờ làm việc, thời giờ nghỉ ngơi, an toàn, vệ sinh lao động, tiền lương, hình thức trả lương, bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp, quy định về bảo vệ bí mật kinh doanh, bảo vệ bí mật công nghệ và vấn đề khác liên quan trực tiếp đến việc giao kết hợp đồng lao động mà người lao động yêu cầu.
2. Người lao động phải cung cấp thông tin trung thực cho người sử dụng lao động về họ tên, ngày tháng năm sinh, giới tính, nơi cư trú, trình độ học vấn, trình độ kỹ năng nghề, xác nhận tình trạng sức khỏe và vấn đề khác liên quan trực tiếp đến việc giao kết hợp đồng lao động mà người sử dụng lao động yêu cầu.
```

#### `BLLD-45-2019:D17` (Điều 17. Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động)

```text
Điều 17. Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động
1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động.
2. Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động.
3. Buộc người lao động thực hiện hợp đồng lao động để trả nợ cho người sử dụng lao động.
```

#### `BLLD-45-2019:D18` (Điều 18. Thẩm quyền giao kết hợp đồng lao động)

```text
Điều 18. Thẩm quyền giao kết hợp đồng lao động
1. Người lao động trực tiếp giao kết hợp đồng lao động, trừ trường hợp quy định tại khoản 2 Điều này.
2. Đối với công việc theo mùa vụ, công việc nhất định có thời hạn dưới 12 tháng thì nhóm người lao động từ đủ 18 tuổi trở lên có thể ủy quyền cho một người lao động trong nhóm để giao kết hợp đồng lao động; trong trường hợp này, hợp đồng lao động phải được giao kết bằng văn bản và có hiệu lực như giao kết với từng người lao động.
Hợp đồng lao động do người được ủy quyền ký kết phải kèm theo danh sách ghi rõ họ tên, ngày tháng năm sinh, giới tính, nơi cư trú và chữ ký của từng người lao động.
3. Người giao kết hợp đồng lao động bên phía người sử dụng lao động là người thuộc một trong các trường hợp sau đây:
a) Người đại diện theo pháp luật của doanh nghiệp hoặc người được ủy quyền theo quy định của pháp luật;
b) Người đứng đầu cơ quan, tổ chức có tư cách pháp nhân theo quy định của pháp luật hoặc người được ủy quyền theo quy định của pháp luật;
c) Người đại diện của hộ gia đình, tổ hợp tác, tổ chức khác không có tư cách pháp nhân hoặc người được ủy quyền theo quy định của pháp luật;
d) Cá nhân trực tiếp sử dụng lao động.
4. Người giao kết hợp đồng lao động bên phía người lao động là người thuộc một trong các trường hợp sau đây:
a) Người lao động từ đủ 18 tuổi trở lên;
b) Người lao động từ đủ 15 tuổi đến chưa đủ 18 tuổi khi có sự đồng ý bằng văn bản của người đại diện theo pháp luật của người đó;
c) Người chưa đủ 15 tuổi và người đại diện theo pháp luật của người đó;
d) Người lao động được những người lao động trong nhóm ủy quyền hợp pháp giao kết hợp đồng lao động.
5. Người được ủy quyền giao kết hợp đồng lao động không được ủy quyền lại cho người khác giao kết hợp đồng lao động.
```

#### `BLLD-45-2019:D20` (Điều 20. Loại hợp đồng lao động)

```text
Điều 20. Loại hợp đồng lao động
1. Hợp đồng lao động phải được giao kết theo một trong các loại sau đây:
a) Hợp đồng lao động không xác định thời hạn là hợp đồng mà trong đó hai bên không xác định thời hạn, thời điểm chấm dứt hiệu lực của hợp đồng;
b) Hợp đồng lao động xác định thời hạn là hợp đồng mà trong đó hai bên xác định thời hạn, thời điểm chấm dứt hiệu lực của hợp đồng trong thời gian không quá 36 tháng kể từ thời điểm có hiệu lực của hợp đồng.
2. Khi hợp đồng lao động quy định tại điểm b khoản 1 Điều này hết hạn mà người lao động vẫn tiếp tục làm việc thì thực hiện như sau:
a) Trong thời hạn 30 ngày kể từ ngày hợp đồng lao động hết hạn, hai bên phải ký kết hợp đồng lao động mới; trong thời gian chưa ký kết hợp đồng lao động mới thì quyền, nghĩa vụ và lợi ích của hai bên được thực hiện theo hợp đồng đã giao kết;
b) Nếu hết thời hạn 30 ngày kể từ ngày hợp đồng lao động hết hạn mà hai bên không ký kết hợp đồng lao động mới thì hợp đồng đã giao kết theo quy định tại điểm b khoản 1 Điều này trở thành hợp đồng lao động không xác định thời hạn;
c) Trường hợp hai bên ký kết hợp đồng lao động mới là hợp đồng lao động xác định thời hạn thì cũng chỉ được ký thêm 01 lần, sau đó nếu người lao động vẫn tiếp tục làm việc thì phải ký kết hợp đồng lao động không xác định thời hạn, trừ hợp đồng lao động đối với người được thuê làm giám đốc trong doanh nghiệp có vốn nhà nước và trường hợp quy định tại khoản 1 Điều 149, khoản 2 Điều 151 và khoản 4 Điều 177 của Bộ luật này.
```

#### `BLLD-45-2019:D21` (Điều 21. Nội dung hợp đồng lao động)

```text
Điều 21. Nội dung hợp đồng lao động
1. Hợp đồng lao động phải có những nội dung chủ yếu sau đây:
a) Tên, địa chỉ của người sử dụng lao động và họ tên, chức danh của người giao kết hợp đồng lao động bên phía người sử dụng lao động;
b) Họ tên, ngày tháng năm sinh, giới tính, nơi cư trú, số thẻ Căn cước công dân, Chứng minh nhân dân hoặc hộ chiếu của người giao kết hợp đồng lao động bên phía người lao động;
c) Công việc và địa điểm làm việc;
d) Thời hạn của hợp đồng lao động;
đ) Mức lương theo công việc hoặc chức danh, hình thức trả lương, thời hạn trả lương, phụ cấp lương và các khoản bổ sung khác;
e) Chế độ nâng bậc, nâng lương;
g) Thời giờ làm việc, thời giờ nghỉ ngơi;
h) Trang bị bảo hộ lao động cho người lao động;
i) Bảo hiểm xã hội, bảo hiểm y tế và bảo hiểm thất nghiệp;
k) Đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề.
2. Khi người lao động làm việc có liên quan trực tiếp đến bí mật kinh doanh, bí mật công nghệ theo quy định của pháp luật thì người sử dụng lao động có quyền thỏa thuận bằng văn bản với người lao động về nội dung, thời hạn bảo vệ bí mật kinh doanh, bảo vệ bí mật công nghệ, quyền lợi và việc bồi thường trong trường hợp vi phạm.
3. Đối với người lao động làm việc trong lĩnh vực nông nghiệp, lâm nghiệp, ngư nghiệp, diêm nghiệp thì tùy theo loại công việc mà hai bên có thể giảm một số nội dung chủ yếu của hợp đồng lao động và thỏa thuận bổ sung nội dung về phương thức giải quyết trong trường hợp thực hiện hợp đồng chịu ảnh hưởng của thiên tai, hỏa hoạn, thời tiết.
4. Chính phủ quy định nội dung của hợp đồng lao động đối với người lao động được thuê làm giám đốc trong doanh nghiệp có vốn nhà nước.
5. Bộ trưởng Bộ Lao động - Thương binh và Xã hội quy định chi tiết các khoản 1, 2 và 3 Điều này.
```

#### `BLLD-45-2019:D22` (Điều 22. Phụ lục hợp đồng lao động)

```text
Điều 22. Phụ lục hợp đồng lao động
1. Phụ lục hợp đồng lao động là bộ phận của hợp đồng lao động và có hiệu lực như hợp đồng lao động.
2. Phụ lục hợp đồng lao động quy định chi tiết, sửa đổi, bổ sung một số điều, khoản của hợp đồng lao động nhưng không được sửa đổi thời hạn của hợp đồng lao động.
Trường hợp phụ lục hợp đồng lao động quy định chi tiết một số điều, khoản của hợp đồng lao động mà dẫn đến cách hiểu khác với hợp đồng lao động thì thực hiện theo nội dung của hợp đồng lao động.
Trường hợp phụ lục hợp đồng lao động sửa đổi, bổ sung một số điều, khoản của hợp đồng lao động thì phải ghi rõ nội dung điều, khoản sửa đổi, bổ sung và thời điểm có hiệu lực.
```

#### `BLLD-45-2019:D24` (Điều 24. Thử việc)

```text
Điều 24. Thử việc
1. Người sử dụng lao động và người lao động có thể thỏa thuận nội dung thử việc ghi trong hợp đồng lao động hoặc thỏa thuận về thử việc bằng việc giao kết hợp đồng thử việc.
2. Nội dung chủ yếu của hợp đồng thử việc gồm thời gian thử việc và nội dung quy định tại các điểm a, b, c, đ, g và h khoản 1 Điều 21 của Bộ luật này.
3. Không áp dụng thử việc đối với người lao động giao kết hợp đồng lao động có thời hạn dưới 01 tháng.
```

#### `BLLD-45-2019:D25` (Điều 25. Thời gian thử việc)

```text
Điều 25. Thời gian thử việc
Thời gian thử việc do hai bên thỏa thuận căn cứ vào tính chất và mức độ phức tạp của công việc nhưng chỉ được thử việc một lần đối với một công việc và bảo đảm điều kiện sau đây:
1. Không quá 180 ngày đối với công việc của người quản lý doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật Quản lý, sử dụng vốn nhà nước đầu tư vào sản xuất, kinh doanh tại doanh nghiệp;
2. Không quá 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên;
3. Không quá 30 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật trung cấp, công nhân kỹ thuật, nhân viên nghiệp vụ;
4. Không quá 06 ngày làm việc đối với công việc khác.
```

#### `BLLD-45-2019:D26` (Điều 26. Tiền lương thử việc)

```text
Điều 26. Tiền lương thử việc
Tiền lương của người lao động trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó.
```

#### `BLLD-45-2019:D27` (Điều 27. Kết thúc thời gian thử việc)

```text
Điều 27. Kết thúc thời gian thử việc
1. Khi kết thúc thời gian thử việc, người sử dụng lao động phải thông báo kết quả thử việc cho người lao động.
Trường hợp thử việc đạt yêu cầu thì người sử dụng lao động tiếp tục thực hiện hợp đồng lao động đã giao kết đối với trường hợp thỏa thuận thử việc trong hợp đồng lao động hoặc phải giao kết hợp đồng lao động đối với trường hợp giao kết hợp đồng thử việc.
Trường hợp thử việc không đạt yêu cầu thì chấm dứt hợp đồng lao động đã giao kết hoặc hợp đồng thử việc.
2. Trong thời gian thử việc, mỗi bên có quyền hủy bỏ hợp đồng thử việc hoặc hợp đồng lao động đã giao kết mà không cần báo trước và không phải bồi thường.
```

#### `BLLD-45-2019:D33` (Điều 33. Sửa đổi, bổ sung hợp đồng lao động)

```text
Điều 33. Sửa đổi, bổ sung hợp đồng lao động
1. Trong quá trình thực hiện hợp đồng lao động, nếu bên nào có yêu cầu sửa đổi, bổ sung nội dung hợp đồng lao động thì phải báo cho bên kia biết trước ít nhất 03 ngày làm việc về nội dung cần sửa đổi, bổ sung.
2. Trường hợp hai bên thỏa thuận được thì việc sửa đổi, bổ sung nội dung hợp đồng lao động được tiến hành bằng việc ký kết phụ lục hợp đồng lao động hoặc giao kết hợp đồng lao động mới.
3. Trường hợp hai bên không thỏa thuận được việc sửa đổi, bổ sung nội dung hợp đồng lao động thì tiếp tục thực hiện hợp đồng lao động đã giao kết.
```

#### `BLLD-45-2019:D49` (Điều 49. Hợp đồng lao động vô hiệu)

```text
Điều 49. Hợp đồng lao động vô hiệu
1. Hợp đồng lao động vô hiệu toàn bộ trong trường hợp sau đây:
a) Toàn bộ nội dung của hợp đồng lao động vi phạm pháp luật;
b) Người giao kết hợp đồng lao động không đúng thẩm quyền hoặc vi phạm nguyên tắc giao kết hợp đồng lao động quy định tại khoản 1 Điều 15 của Bộ luật này;
c) Công việc đã giao kết trong hợp đồng lao động là công việc mà pháp luật cấm.
2. Hợp đồng lao động vô hiệu từng phần khi nội dung của phần đó vi phạm pháp luật nhưng không ảnh hưởng đến các phần còn lại của hợp đồng.
```

#### `BLLD-45-2019:D50` (Điều 50. Thẩm quyền tuyên bố hợp đồng lao động vô hiệu)

```text
Điều 50. Thẩm quyền tuyên bố hợp đồng lao động vô hiệu
Tòa án nhân dân có quyền tuyên bố hợp đồng lao động vô hiệu.
```

#### `BLLD-45-2019:D51` (Điều 51. Xử lý hợp đồng lao động vô hiệu)

```text
Điều 51. Xử lý hợp đồng lao động vô hiệu
1. Khi hợp đồng lao động bị tuyên bố vô hiệu từng phần thì xử lý như sau:
a) Quyền, nghĩa vụ và lợi ích của hai bên được giải quyết theo thỏa ước lao động tập thể đang áp dụng; trường hợp không có thỏa ước lao động tập thể thì thực hiện theo quy định của pháp luật;
b) Hai bên tiến hành sửa đổi, bổ sung phần của hợp đồng lao động bị tuyên bố vô hiệu để phù hợp với thỏa ước lao động tập thể hoặc pháp luật về lao động.
2. Khi hợp đồng lao động bị tuyên bố vô hiệu toàn bộ thì quyền, nghĩa vụ và lợi ích của người lao động được giải quyết theo quy định của pháp luật; trường hợp do ký sai thẩm quyền thì hai bên ký lại.
3. Chính phủ quy định chi tiết Điều này.
```

#### `BLLD-45-2019:D90` (Điều 90. Tiền lương)

```text
Điều 90. Tiền lương
1. Tiền lương là số tiền mà người sử dụng lao động trả cho người lao động theo thỏa thuận để thực hiện công việc, bao gồm mức lương theo công việc hoặc chức danh, phụ cấp lương và các khoản bổ sung khác.
2. Mức lương theo công việc hoặc chức danh không được thấp hơn mức lương tối thiểu.
3. Người sử dụng lao động phải bảo đảm trả lương bình đẳng, không phân biệt giới tính đối với người lao động làm công việc có giá trị như nhau.
```

#### `BLLD-45-2019:D91` (Điều 91. Mức lương tối thiểu)

```text
Điều 91. Mức lương tối thiểu
1. Mức lương tối thiểu là mức lương thấp nhất được trả cho người lao động làm công việc giản đơn nhất trong điều kiện lao động bình thường nhằm bảo đảm mức sống tối thiểu của người lao động và gia đình họ, phù hợp với điều kiện phát triển kinh tế - xã hội.
2. Mức lương tối thiểu được xác lập theo vùng, ấn định theo tháng, giờ.
3. Mức lương tối thiểu được điều chỉnh dựa trên mức sống tối thiểu của người lao động và gia đình họ; tương quan giữa mức lương tối thiểu và mức lương trên thị trường; chỉ số giá tiêu dùng, tốc độ tăng trưởng kinh tế; quan hệ cung, cầu lao động; việc làm và thất nghiệp; năng suất lao động; khả năng chi trả của doanh nghiệp.
4. Chính phủ quy định chi tiết Điều này; quyết định và công bố mức lương tối thiểu trên cơ sở khuyến nghị của Hội đồng tiền lương quốc gia.
```

#### `BLLD-45-2019:D93` (Điều 93. Xây dựng thang lương, bảng lương và định mức lao động)

```text
Điều 93. Xây dựng thang lương, bảng lương và định mức lao động
1. Người sử dụng lao động phải xây dựng thang lương, bảng lương và định mức lao động làm cơ sở để tuyển dụng, sử dụng lao động, thỏa thuận mức lương theo công việc hoặc chức danh ghi trong hợp đồng lao động và trả lương cho người lao động.
2. Mức lao động phải là mức trung bình bảo đảm số đông người lao động thực hiện được mà không phải kéo dài thời giờ làm việc bình thường và phải được áp dụng thử trước khi ban hành chính thức.
3. Người sử dụng lao động phải tham khảo ý kiến của tổ chức đại diện người lao động tại cơ sở đối với nơi có tổ chức đại diện người lao động tại cơ sở khi xây dựng thang lương, bảng lương và định mức lao động.
Thang lương, bảng lương và mức lao động phải được công bố công khai tại nơi làm việc trước khi thực hiện.
```

#### `BLLD-45-2019:D95` (Điều 95. Trả lương)

```text
Điều 95. Trả lương
1. Người sử dụng lao động trả lương cho người lao động căn cứ vào tiền lương đã thỏa thuận, năng suất lao động và chất lượng thực hiện công việc.
2. Tiền lương ghi trong hợp đồng lao động và tiền lương trả cho người lao động bằng tiền Đồng Việt Nam, trường hợp người lao động là người nước ngoài tại Việt Nam thì có thể bằng ngoại tệ.
3. Mỗi lần trả lương, người sử dụng lao động phải thông báo bảng kê trả lương cho người lao động, trong đó ghi rõ tiền lương, tiền lương làm thêm giờ, tiền lương làm việc vào ban đêm, nội dung và số tiền bị khấu trừ (nếu có).
```

#### `BLLD-45-2019:D96` (Điều 96. Hình thức trả lương)

```text
Điều 96. Hình thức trả lương
1. Người sử dụng lao động và người lao động thỏa thuận về hình thức trả lương theo thời gian, sản phẩm hoặc khoán.
2. Lương được trả bằng tiền mặt hoặc trả qua tài khoản cá nhân của người lao động được mở tại ngân hàng.
Trường hợp trả lương qua tài khoản cá nhân của người lao động được mở tại ngân hàng thì người sử dụng lao động phải trả các loại phí liên quan đến việc mở tài khoản và chuyển tiền lương.
3. Chính phủ quy định chi tiết Điều này.
```

#### `BLLD-45-2019:D97` (Điều 97. Kỳ hạn trả lương)

```text
Điều 97. Kỳ hạn trả lương
1. Người lao động hưởng lương theo giờ, ngày, tuần thì được trả lương sau giờ, ngày, tuần làm việc hoặc được trả gộp do hai bên thỏa thuận nhưng không quá 15 ngày phải được trả gộp một lần.
2. Người lao động hưởng lương theo tháng được trả một tháng một lần hoặc nửa tháng một lần. Thời điểm trả lương do hai bên thỏa thuận và phải được ấn định vào một thời điểm có tính chu kỳ.
3. Người lao động hưởng lương theo sản phẩm, theo khoán được trả lương theo thỏa thuận của hai bên; nếu công việc phải làm trong nhiều tháng thì hằng tháng được tạm ứng tiền lương theo khối lượng công việc đã làm trong tháng.
4. Trường hợp vì lý do bất khả kháng mà người sử dụng lao động đã tìm mọi biện pháp khắc phục nhưng không thể trả lương đúng hạn thì không được chậm quá 30 ngày; nếu trả lương chậm từ 15 ngày trở lên thì người sử dụng lao động phải đền bù cho người lao động một khoản tiền ít nhất bằng số tiền lãi của số tiền trả chậm tính theo lãi suất huy động tiền gửi có kỳ hạn 01 tháng do ngân hàng nơi người sử dụng lao động mở tài khoản trả lương cho người lao động công bố tại thời điểm trả lương.
```

#### `BLLD-45-2019:D102` (Điều 102. Khấu trừ tiền lương)

```text
Điều 102. Khấu trừ tiền lương
1. Người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, tài sản của người sử dụng lao động theo quy định tại Điều 129 của Bộ luật này.
2. Người lao động có quyền được biết lý do khấu trừ tiền lương của mình.
3. Mức khấu trừ tiền lương hằng tháng không được quá 30% tiền lương thực trả hằng tháng của người lao động sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp, thuế thu nhập cá nhân.
```

#### `BLLD-45-2019:D104` (Điều 104. Thưởng)

```text
Điều 104. Thưởng
1. Thưởng là số tiền hoặc tài sản hoặc bằng các hình thức khác mà người sử dụng lao động thưởng cho người lao động căn cứ vào kết quả sản xuất, kinh doanh, mức độ hoàn thành công việc của người lao động.
2. Quy chế thưởng do người sử dụng lao động quyết định và công bố công khai tại nơi làm việc sau khi tham khảo ý kiến của tổ chức đại diện người lao động tại cơ sở đối với nơi có tổ chức đại diện người lao động tại cơ sở.
THỜI GIỜ LÀM VIỆC, THỜI GIỜ NGHỈ NGƠI
```

#### `BLLD-45-2019:D115` (Điều 115. Nghỉ việc riêng, nghỉ không hưởng lương)

```text
Điều 115. Nghỉ việc riêng, nghỉ không hưởng lương
1. Người lao động được nghỉ việc riêng mà vẫn hưởng nguyên lương và phải thông báo với người sử dụng lao động trong trường hợp sau đây:
a) Kết hôn: nghỉ 03 ngày;
b) Con đẻ, con nuôi kết hôn: nghỉ 01 ngày;
c) Cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi; cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi của vợ hoặc chồng; vợ hoặc chồng; con đẻ, con nuôi chết: nghỉ 03 ngày.
2. Người lao động được nghỉ không hưởng lương 01 ngày và phải thông báo với người sử dụng lao động khi ông nội, bà nội, ông ngoại, bà ngoại, anh, chị, em ruột chết; cha hoặc mẹ kết hôn; anh, chị, em ruột kết hôn.
3. Ngoài quy định tại khoản 1 và khoản 2 Điều này, người lao động có thể thỏa thuận với người sử dụng lao động để nghỉ không hưởng lương.
```

#### `BLLD-45-2019:D117` (Điều 117. Kỷ luật lao động)

```text
Điều 117. Kỷ luật lao động
Kỷ luật lao động là những quy định về việc tuân theo thời gian, công nghệ và điều hành sản xuất, kinh doanh do người sử dụng lao động ban hành trong nội quy lao động và do pháp luật quy định.
```

#### `BLLD-45-2019:D124` (Điều 124. Hình thức xử lý kỷ luật lao động)

```text
Điều 124. Hình thức xử lý kỷ luật lao động
1. Khiển trách.
2. Kéo dài thời hạn nâng lương không quá 06 tháng.
3. Cách chức.
4. Sa thải.
```

#### `BLLD-45-2019:D127` (Điều 127. Các hành vi bị nghiêm cấm khi xử lý kỷ luật lao động)

```text
Điều 127. Các hành vi bị nghiêm cấm khi xử lý kỷ luật lao động
1. Xâm phạm sức khỏe, danh dự, tính mạng, uy tín, nhân phẩm của người lao động.
2. Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động.
3. Xử lý kỷ luật lao động đối với người lao động có hành vi vi phạm không được quy định trong nội quy lao động hoặc không thỏa thuận trong hợp đồng lao động đã giao kết hoặc pháp luật về lao động không có quy định.
```

#### `BLLD-45-2019:D129` (Điều 129. Bồi thường thiệt hại)

```text
Điều 129. Bồi thường thiệt hại
1. Người lao động làm hư hỏng dụng cụ, thiết bị hoặc có hành vi khác gây thiệt hại tài sản của người sử dụng lao động thì phải bồi thường theo quy định của pháp luật hoặc nội quy lao động của người sử dụng lao động.
Trường hợp người lao động gây thiệt hại không nghiêm trọng do sơ suất với giá trị không quá 10 tháng lương tối thiểu vùng do Chính phủ công bố được áp dụng tại nơi người lao động làm việc thì người lao động phải bồi thường nhiều nhất là 03 tháng tiền lương và bị khấu trừ hằng tháng vào lương theo quy định tại khoản 3 Điều 102 của Bộ luật này.
2. Người lao động làm mất dụng cụ, thiết bị, tài sản của người sử dụng lao động hoặc tài sản khác do người sử dụng lao động giao hoặc tiêu hao vật tư quá định mức cho phép thì phải bồi thường thiệt hại một phần hoặc toàn bộ theo thời giá thị trường hoặc nội quy lao động; trường hợp có hợp đồng trách nhiệm thì phải bồi thường theo hợp đồng trách nhiệm; trường hợp do thiên tai, hỏa hoạn, địch họa, dịch bệnh nguy hiểm, thảm họa, sự kiện xảy ra khách quan không thể lường trước được và không thể khắc phục được mặc dù đã áp dụng mọi biện pháp cần thiết và khả năng cho phép thì không phải bồi thường.
```

#### `BLLD-45-2019:D148` (Điều 148. Người lao động cao tuổi)

```text
Điều 148. Người lao động cao tuổi
1. Người lao động cao tuổi là người tiếp tục lao động sau độ tuổi theo quy định tại khoản 2 Điều 169 của Bộ luật này.
2. Người lao động cao tuổi có quyền thỏa thuận với người sử dụng lao động về việc rút ngắn thời giờ làm việc hằng ngày hoặc áp dụng chế độ làm việc không trọn thời gian.
3. Nhà nước khuyến khích sử dụng người lao động cao tuổi làm việc phù hợp với sức khỏe để bảo đảm quyền lao động và sử dụng hiệu quả nguồn nhân lực.
```

#### `BLLD-45-2019:D149` (Điều 149. Sử dụng người lao động cao tuổi)

```text
Điều 149. Sử dụng người lao động cao tuổi
1. Khi sử dụng người lao động cao tuổi, hai bên có thể thỏa thuận giao kết nhiều lần hợp đồng lao động xác định thời hạn.
2. Khi người lao động cao tuổi đang hưởng lương hưu theo quy định của Luật Bảo hiểm xã hội mà làm việc theo hợp đồng lao động mới thì ngoài quyền lợi đang hưởng theo chế độ hưu trí, người lao động cao tuổi được hưởng tiền lương và các quyền lợi khác theo quy định của pháp luật, hợp đồng lao động.
3. Không được sử dụng người lao động cao tuổi làm nghề, công việc nặng nhọc, độc hại, nguy hiểm hoặc đặc biệt nặng nhọc, độc hại, nguy hiểm có ảnh hưởng xấu tới sức khỏe người lao động cao tuổi, trừ trường hợp bảo đảm các điều kiện làm việc an toàn.
4. Người sử dụng lao động có trách nhiệm quan tâm chăm sóc sức khỏe của người lao động cao tuổi tại nơi làm việc.
```

#### `BLLD-45-2019:D151` (Điều 151. Điều kiện người lao động nước ngoài làm việc tại Việt Nam)

```text
Điều 151. Điều kiện người lao động nước ngoài làm việc tại Việt Nam
1. Người lao động nước ngoài làm việc tại Việt Nam là người có quốc tịch nước ngoài và phải đáp ứng các điều kiện sau đây:
a) Đủ 18 tuổi trở lên và có năng lực hành vi dân sự đầy đủ;
b) Có trình độ chuyên môn, kỹ thuật, tay nghề, kinh nghiệm làm việc; có đủ sức khỏe theo quy định của Bộ trưởng Bộ Y tế;
c) Không phải là người đang trong thời gian chấp hành hình phạt hoặc chưa được xóa án tích hoặc đang trong thời gian bị truy cứu trách nhiệm hình sự theo quy định của pháp luật nước ngoài hoặc pháp luật Việt Nam;
d) Có giấy phép lao động do cơ quan nhà nước có thẩm quyền của Việt Nam cấp, trừ trường hợp quy định tại Điều 154 của Bộ luật này.
2. Thời hạn của hợp đồng lao động đối với người lao động nước ngoài làm việc tại Việt Nam không được vượt quá thời hạn của Giấy phép lao động. Khi sử dụng người lao động nước ngoài làm việc tại Việt Nam, hai bên có thể thỏa thuận giao kết nhiều lần hợp đồng lao động xác định thời hạn.
3. Người lao động nước ngoài làm việc tại Việt Nam phải tuân theo pháp luật lao động Việt Nam và được pháp luật Việt Nam bảo vệ, trừ trường hợp điều ước quốc tế mà nước Cộng hòa xã hội chủ nghĩa Việt Nam là thành viên có quy định khác.
```

#### `BLLD-45-2019:D177` (Điều 177. Nghĩa vụ của người sử dụng lao động đối với tổ chức đại diện người lao động tại cơ sở)

```text
Điều 177. Nghĩa vụ của người sử dụng lao động đối với tổ chức đại diện người lao động tại cơ sở
1. Không được cản trở, gây khó khăn khi người lao động tiến hành các hoạt động hợp pháp nhằm thành lập, gia nhập và tham gia các hoạt động của tổ chức đại diện người lao động tại cơ sở.
2. Công nhận và tôn trọng các quyền của tổ chức đại diện người lao động tại cơ sở đã được thành lập hợp pháp.
3. Phải thỏa thuận bằng văn bản với ban lãnh đạo của tổ chức đại diện người lao động tại cơ sở khi đơn phương chấm dứt hợp đồng lao động, chuyển làm công việc khác, kỷ luật sa thải đối với người lao động là thành viên ban lãnh đạo của tổ chức đại diện người lao động tại cơ sở. Trường hợp không thỏa thuận được, hai bên phải báo cáo với cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh. Sau 30 ngày kể từ ngày báo cho cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh biết, người sử dụng lao động mới có quyền quyết định. Trường hợp không nhất trí với quyết định của người sử dụng lao động thì người lao động, ban lãnh đạo của tổ chức đại diện người lao động tại cơ sở có quyền yêu cầu giải quyết tranh chấp lao động theo trình tự, thủ tục do pháp luật quy định.
4. Phải gia hạn hợp đồng lao động đã giao kết đến hết nhiệm kỳ cho người lao động là thành viên ban lãnh đạo của tổ chức đại diện người lao động tại cơ sở đang trong nhiệm kỳ mà hết hạn hợp đồng lao động.
5. Các nghĩa vụ khác theo quy định của pháp luật.
```

#### `BLLD-45-2019:D212` (Điều 212. Nội dung quản lý nhà nước về lao động)

```text
Điều 212. Nội dung quản lý nhà nước về lao động
1. Ban hành và tổ chức thực hiện văn bản quy phạm pháp luật về lao động.
2. Theo dõi, thống kê, cung cấp thông tin về cung cầu và biến động cung, cầu lao động; quyết định chính sách tiền lương đối với người lao động; quyết định chính sách, quy hoạch, kế hoạch về nguồn nhân lực, phân bố và sử dụng lao động toàn xã hội, giáo dục nghề nghiệp, phát triển kỹ năng nghề; xây dựng khung trình độ kỹ năng nghề quốc gia, khung trình độ quốc gia Việt Nam đối với các trình độ thuộc giáo dục nghề nghiệp. Quy định danh mục nghề chỉ được sử dụng lao động đã qua đào tạo giáo dục nghề nghiệp hoặc có chứng chỉ kỹ năng nghề quốc gia.
3. Tổ chức và tiến hành nghiên cứu khoa học về lao động; thống kê, thông tin về lao động và thị trường lao động, về mức sống, tiền lương và thu nhập của người lao động; quản lý lao động về số lượng, chất lượng và biến động lao động.
4. Xây dựng các cơ chế, thiết chế hỗ trợ phát triển quan hệ lao động tiến bộ, hài hòa và ổn định; thúc đẩy việc áp dụng quy định của Bộ luật này đối với người làm việc không có quan hệ lao động; thực hiện việc đăng ký và quản lý hoạt động của tổ chức của người lao động tại doanh nghiệp.
5. Kiểm tra, thanh tra, xử lý vi phạm pháp luật và giải quyết khiếu nại, tố cáo về lao động; giải quyết tranh chấp lao động theo quy định của pháp luật.
6. Hợp tác quốc tế về lao động.
```

#### `BLLD-45-2019:D213` (Điều 213. Thẩm quyền quản lý nhà nước về lao động)

```text
Điều 213. Thẩm quyền quản lý nhà nước về lao động
1. Chính phủ thống nhất quản lý nhà nước về lao động trong phạm vi cả nước.
2. Bộ Lao động - Thương binh và Xã hội chịu trách nhiệm trước Chính phủ thực hiện quản lý nhà nước về lao động.
3. Bộ, cơ quan ngang Bộ, trong phạm vi nhiệm vụ, quyền hạn của mình, có trách nhiệm thực hiện và phối hợp với Bộ Lao động - Thương binh và Xã hội trong quản lý nhà nước về lao động.
4. Ủy ban nhân dân các cấp thực hiện quản lý nhà nước về lao động trong phạm vi địa phương mình.
THANH TRA LAO ĐỘNG, XỬ LÝ VI PHẠM PHÁP LUẬT VỀ LAO ĐỘNG
```

#### `BLLD-45-2019:D214` (Điều 214. Nội dung thanh tra lao động)

```text
Điều 214. Nội dung thanh tra lao động
1. Thanh tra việc chấp hành quy định của pháp luật về lao động.
2. Điều tra tai nạn lao động và vi phạm an toàn, vệ sinh lao động.
3. Tham gia hướng dẫn áp dụng hệ thống tiêu chuẩn, quy chuẩn kỹ thuật về điều kiện lao động, an toàn, vệ sinh lao động.
4. Giải quyết khiếu nại, tố cáo về lao động theo quy định của pháp luật.
5. Xử lý theo thẩm quyền và kiến nghị cơ quan có thẩm quyền xử lý vi phạm pháp luật về lao động.
```

#### `BLLD-45-2019:D220` (Điều 220. Hiệu lực thi hành)

```text
Điều 220. Hiệu lực thi hành
1. Bộ luật này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2021.
Bộ luật Lao động số 10/2012/QH13 hết hiệu lực thi hành kể từ ngày Bộ luật này có hiệu lực.
2. Kể từ ngày Bộ luật này có hiệu lực thi hành, hợp đồng lao động, thỏa ước lao động tập thể, các thỏa thuận hợp pháp đã giao kết có nội dung không trái hoặc bảo đảm cho người lao động có quyền và điều kiện thuận lợi hơn so với quy định của Bộ luật này được tiếp tục thực hiện, trừ trường hợp các bên có thỏa thuận về việc sửa đổi, bổ sung để phù hợp và để áp dụng quy định của Bộ luật này.
3. Chế độ lao động đối với cán bộ, công chức, viên chức, người thuộc lực lượng Quân đội nhân dân, Công an nhân dân, tổ chức xã hội, xã viên hợp tác xã, người làm việc không có quan hệ lao động do các văn bản pháp luật khác quy định nhưng tùy từng đối tượng mà được áp dụng một số quy định trong Bộ luật này.
Bộ luật này được Quốc hội nước Cộng hòa xã hội chủ nghĩa Việt Nam khóa XIV, kỳ họp thứ 8 thông qua ngày 20 tháng 11 năm 2019./.
CHỦ TỊCH QUỐC HỘINguyễn Thị Kim Ngân
```

### 3.2. `LUAT-52-2026`: Luật số 52/2026/QH16 ngày 21/11/2026 sửa đổi, bổ sung một số điều của Bộ luật Lao động, Luật Lưu trữ, Luật Bình đẳng giới, Luật Hoạt động chữ thập đỏ và Luật Việc làm (hiệu lực từ 01/03/2027)

- **Tệp nguồn:** `01-LUẬT_52-2026-QH16_2026-11-21_Sửa đổi Bộ luật Lao động, Luật Việc làm (hiệu lực từ 2027-03-01)_736662.docx`
- **SHA-256 đầy đủ:** `e809152430916064f99c3f34004f64ee5bb25c8f0b15418c0044d5ab2d1c6dd9`

#### `LUAT-52-2026:D1` (Điều 1. Sửa đổi, bổ sung một số điều của Bộ luật Lao động)

```text
Điều 1. Sửa đổi, bổ sung một số điều của Bộ luật Lao động
1. Sửa đổi, bổ sung khoản 2 Điều 52 như sau:
“2. Hoạt động cho thuê lại lao động chỉ được thực hiện bởi doanh nghiệp đã thực hiện ký quỹ, thông báo hoạt động với cơ quan nhà nước có thẩm quyền và áp dụng đối với một số công việc nhất định.”.
2. Sửa đổi, bổ sung khoản 4 Điều 53 như sau:
“4. Bên thuê lại lao động không được chuyển người lao động thuê lại cho người sử dụng lao động khác; không được sử dụng người lao động thuê lại được cung cấp bởi doanh nghiệp không phải là doanh nghiệp cho thuê lại lao động.”.
3. Sửa đổi, bổ sung Điều 54 như sau:
“Điều 54. Doanh nghiệp cho thuê lại lao động
1. Doanh nghiệp cho thuê lại lao động phải ký quỹ và thực hiện thông báo hoạt động, chấm dứt hoạt động cho thuê lại lao động với cơ quan nhà nước có thẩm quyền.
2. Chính phủ quy định việc ký quỹ, thông báo hoạt động, chấm dứt hoạt động cho thuê lại lao động và danh mục công việc được thực hiện cho thuê lại lao động.”.
4. Bổ sung khoản 7 vào sau khoản 6 Điều 56 như sau:
“7. Hằng tháng, thông báo cho bên thuê lại lao động về việc thực hiện nghĩa vụ đối với người lao động theo thỏa thuận trong hợp đồng cho thuê lại lao động.”.
5. Bổ sung khoản 7 và khoản 8 vào sau khoản 6 Điều 57 như sau:
“7. Yêu cầu doanh nghiệp cho thuê lại lao động trả đủ tiền lương cho người lao động thuê lại trong trường hợp doanh nghiệp cho thuê lại lao động vi phạm quy định tại khoản 4 Điều 56 của Bộ luật này.
8. Tổng hợp, kịp thời báo cáo với cơ quan chuyên môn tham mưu, giúp Ủy ban nhân dân cấp tỉnh thực hiện quản lý nhà nước về lao động trong trường hợp doanh nghiệp cho thuê lại lao động vi phạm quy định về tiền lương, bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp và các chế độ khác đối với người lao động thuê lại theo thỏa thuận trong hợp đồng cho thuê lại lao động.”.
6. Sửa đổi, bổ sung khoản 4 Điều 73 như sau:
“4. Bộ trưởng Bộ Nội vụ quy định trình tự, thủ tục thành lập, chức năng, nhiệm vụ, hoạt động của Hội đồng thương lượng tập thể.”.
7. Sửa đổi, bổ sung khoản 2 Điều 92 như sau:
“2. Thủ tướng Chính phủ thành lập Hội đồng tiền lương quốc gia bao gồm các thành viên là đại diện của Bộ Nội vụ, Tổng Liên đoàn Lao động Việt Nam, một số tổ chức đại diện người sử dụng lao động ở trung ương và chuyên gia độc lập; quy định chức năng, nhiệm vụ, cơ cấu tổ chức và hoạt động của Hội đồng tiền lương quốc gia.”.
8. Sửa đổi, bổ sung một số điểm, khoản của Điều 112 như sau:
a) Bổ sung điểm g và điểm h vào sau điểm e khoản 1 như sau:
“g) Ngày Tổ quốc tri ân và Ngày Thương binh, liệt sĩ: 01 ngày (ngày 27 tháng 7 dương lịch);
h) Ngày Văn hóa Việt Nam: 01 ngày (ngày 24 tháng 11 dương lịch).”;
b) Sửa đổi, bổ sung khoản 3 như sau:
“3. Hằng năm, căn cứ điều kiện thực tế, Thủ tướng Chính phủ quyết định cụ thể ngày nghỉ quy định tại điểm b và điểm đ khoản 1 Điều này. Trước ngày 30 tháng 9 hằng năm, Bộ trưởng Bộ Nội vụ căn cứ quyết định của Thủ tướng Chính phủ thông báo lịch nghỉ lễ, tết của năm sau.”.
9. Sửa đổi, bổ sung khoản 5 Điều 119 như sau:
“5. Căn cứ điều kiện cụ thể, người đứng đầu cơ quan chuyên môn tham mưu, giúp Ủy ban nhân dân cấp tỉnh thực hiện quản lý nhà nước về lao động có thể ủy quyền cho Chủ tịch Ủy ban nhân dân cấp xã thực hiện việc đăng ký nội quy lao động theo quy định tại Điều này.”.
10. Sửa đổi, bổ sung khoản 1 Điều 133 như sau:
“1. Thủ tướng Chính phủ quyết định phê duyệt Chương trình quốc gia về an toàn, vệ sinh lao động.”.
11. Sửa đổi, bổ sung một số điểm của khoản 1 Điều 151 như sau:
a) Sửa đổi, bổ sung điểm b như sau:
“b) Có trình độ chuyên môn, kỹ thuật, tay nghề, kinh nghiệm làm việc; có đủ sức khỏe làm việc theo quy định của pháp luật nước ngoài hoặc pháp luật Việt Nam;”;
b) Sửa đổi, bổ sung điểm d như sau:
“d) Có giấy phép lao động do cơ quan nhà nước có thẩm quyền của Việt Nam cấp, trừ trường hợp quy định tại Điều 154 của Bộ luật này hoặc nghị quyết của Quốc hội có quy định khác.”.
12. Sửa đổi, bổ sung khoản 3 Điều 202 như sau:
“3. Ít nhất là 05 ngày làm việc trước ngày bắt đầu đình công, tổ chức đại diện người lao động tổ chức và lãnh đạo đình công phải gửi văn bản về việc quyết định đình công cho người sử dụng lao động, Ủy ban nhân dân cấp xã và cơ quan chuyên môn tham mưu, giúp Ủy ban nhân dân cấp tỉnh thực hiện quản lý nhà nước về lao động.”.
13. Sửa đổi, bổ sung khoản 3 Điều 205 như sau:
“3. Ủy ban nhân dân cấp xã có nơi làm việc dự kiến đóng cửa.”.
14. Sửa đổi, bổ sung Điều 211 như sau:
“Điều 211. Xử lý cuộc đình công không đúng trình tự, thủ tục
Trong thời hạn 12 giờ kể từ khi nhận được thông báo về cuộc đình công không tuân theo quy định tại các điều 200, 201 và 202 của Bộ luật này, Chủ tịch Ủy ban nhân dân cấp xã nơi dự kiến hoặc nơi diễn ra đình công chủ trì, phối hợp với công đoàn hoạt động trên địa bàn, cơ quan chuyên môn tham mưu, giúp Ủy ban nhân dân cấp tỉnh thực hiện quản lý nhà nước về lao động, tổ chức có liên quan gặp gỡ trực tiếp người sử dụng lao động và đại diện ban lãnh đạo tổ chức đại diện người lao động tại cơ sở để nghe ý kiến, hỗ trợ các bên tìm biện pháp giải quyết, đưa hoạt động sản xuất, kinh doanh trở lại bình thường.
Trường hợp phát hiện có hành vi vi phạm pháp luật thì lập biên bản, tiến hành xử lý hoặc kiến nghị cơ quan có thẩm quyền xử lý cá nhân, tổ chức đã thực hiện hành vi vi phạm pháp luật theo quy định của pháp luật.
Đối với các nội dung tranh chấp lao động thì tùy từng loại tranh chấp, hướng dẫn, hỗ trợ các bên tiến hành các thủ tục giải quyết tranh chấp lao động theo quy định của Bộ luật này.”.
15. Sửa đổi, bổ sung Điều 214 như sau:
“Điều 214. Thanh tra, kiểm tra việc thực hiện pháp luật về lao động
1. Cơ quan thanh tra theo quy định của Luật Thanh tra thực hiện thanh tra về lao động.
2. Cơ quan quản lý nhà nước về lao động tổ chức kiểm tra việc chấp hành pháp luật về lao động theo quy định của pháp luật.”.
16. Thay thế một số cụm từ, bãi bỏ một số khoản, điều như sau:
a) Thay thế cụm từ “Bộ Lao động - Thương binh và Xã hội” bằng cụm từ “Bộ Nội vụ” tại khoản 5 Điều 21, khoản 4 Điều 61, Điều 116, khoản 1 Điều 142, khoản 3 Điều 143, khoản 4 Điều 145, khoản 2 Điều 146, khoản 3 Điều 147, khoản 2 Điều 160, khoản 2 Điều 181, khoản 2 và khoản 3 Điều 213;
b) Thay thế cụm từ “cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh” bằng cụm từ “cơ quan chuyên môn tham mưu, giúp Ủy ban nhân dân cấp tỉnh thực hiện quản lý nhà nước về lao động” tại khoản 2 Điều 12, khoản 5 Điều 56, khoản 2 Điều 60, khoản 5 Điều 76, Điều 77, khoản 4 Điều 107, các khoản 1, 3 và 4 Điều 119, khoản 3 Điều 145, khoản 3 Điều 177, điểm a khoản 2 và điểm b khoản 3 Điều 185; cụm từ “cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân” bằng cụm từ “cơ quan chuyên môn tham mưu, giúp Ủy ban nhân dân thực hiện quản lý nhà nước về lao động” tại khoản 3 Điều 181;
c) Thay thế cụm từ “đường thủy, đường hàng không” bằng cụm từ “đường thủy nội địa, hàng hải, hàng không” tại Điều 116;
d) Thay thế cụm từ “THANH TRA LAO ĐỘNG” bằng cụm từ “THANH TRA, KIỂM TRA” tại tên Chương XVI;
đ) Bãi bỏ khoản 3 Điều 92, Điều 215 và Điều 216.
```

#### `LUAT-52-2026:D6` (Điều 6. Điều khoản thi hành)

```text
Điều 6. Điều khoản thi hành
1. Luật này có hiệu lực thi hành từ ngày 01 tháng 3 năm 2027.
2. Doanh nghiệp đã được cấp Giấy phép hoạt động cho thuê lại lao động hoặc đã thực hiện thông báo hoạt động cho thuê lại lao động trước ngày Luật này có hiệu lực thi hành thì không phải thực hiện thông báo hoạt động cho thuê lại lao động theo quy định của Luật này.
3. Doanh nghiệp đã được cấp Giấy phép hoạt động dịch vụ việc làm hoặc đã thực hiện thông báo hoạt động dịch vụ việc làm trước ngày Luật này có hiệu lực thi hành thì không phải thực hiện thông báo hoạt động dịch vụ việc làm theo quy định của Luật này.
4. Bãi bỏ quy định về Lệ phí cấp Chứng chỉ hành nghề lưu trữ tại số thứ tự 10 mục V phần B của Phụ lục số 01 về Danh mục phí, lệ phí ban hành kèm theo Luật Phí và lệ phí số 97/2015/QH13 đã được sửa đổi, bổ sung một số điều theo Luật số 09/2017/QH14, Luật số 23/2018/QH14, Luật số 72/2020/QH14, Luật số 16/2023/QH15, Luật số 20/2023/QH15, Luật số 24/2023/QH15, Luật số 33/2024/QH15, Luật số 35/2024/QH15, Luật số 47/2024/QH15, Luật số 60/2024/QH15, Luật số 74/2025/QH15, Luật số 89/2025/QH15, Luật số 94/2025/QH15, Luật số 95/2025/QH15, Luật số 116/2025/QH15, Luật số 118/2025/QH15, Luật số 130/2025/QH15, Luật số 142/2025/QH15, Luật số 144/2025/QH15, Luật số 17/2026/QH16, Luật số 27/2026/QH16 và Luật số 46/2026/QH16.
Luật này được Quốc hội nước Cộng hòa xã hội chủ nghĩa Việt Nam khóa XVI, Kỳ họp thứ 2 thông qua ngày 21 tháng 11 năm 2026.
CHỦ TỊCH QUỐC HỘITrần Thanh Mẫn
```

### 3.3. `LUAT-DN-67-VBHN-2025`: Luật Doanh nghiệp (Văn bản hợp nhất số 67/VBHN-VPQH ngày 15/08/2025)

- **Tệp nguồn:** `01-LUẬT_67-VBHN-VPQH_2025-08-15_Doanh nghiệp (hợp nhất)_671127.docx`
- **SHA-256 đầy đủ:** `bcd5600ead64cd6419b623b7ca875709f616892a1a0b4d5c5bb84ae28a64852f`

#### `LUAT-DN-67-VBHN-2025:D4` (Điều 4. Giải thích từ ngữ)

```text
Điều 4. Giải thích từ ngữ
Trong Luật này, các từ ngữ dưới đây được hiểu như sau:
1. Bản sao là giấy tờ được sao từ sổ gốc hoặc được chứng thực từ bản chính bởi cơ quan, tổ chức có thẩm quyền hoặc đã được đối chiếu với bản chính.
2. Cá nhân nước ngoài là người mang giấy tờ xác định quốc tịch nước ngoài.
3. Cổ đông là cá nhân, tổ chức sở hữu ít nhất một cổ phần của công ty cổ phần.
4. Cổ đông sáng lập là cổ đông sở hữu ít nhất một cổ phần phổ thông và ký tên trong danh sách cổ đông sáng lập công ty cổ phần.
5.[2] Cổ tức là khoản lợi nhuận sau thuế được trả cho mỗi cổ phần bằng tiền hoặc bằng tài sản khác.
6. Công ty bao gồm công ty trách nhiệm hữu hạn, công ty cổ phần và công ty hợp danh.
7. Công ty trách nhiệm hữu hạn bao gồm công ty trách nhiệm hữu hạn một thành viên và công ty trách nhiệm hữu hạn hai thành viên trở lên.
8. Cổng thông tin quốc gia về đăng ký doanh nghiệp là cổng thông tin điện tử được sử dụng để đăng ký doanh nghiệp qua mạng thông tin điện tử, công bố thông tin về đăng ký doanh nghiệp và truy cập thông tin về đăng ký doanh nghiệp.
9. Cơ sở dữ liệu quốc gia về đăng ký doanh nghiệp là tập hợp dữ liệu về đăng ký doanh nghiệp trên phạm vi toàn quốc.
10. Doanh nghiệp là tổ chức có tên riêng, có tài sản, có trụ sở giao dịch, được thành lập hoặc đăng ký thành lập theo quy định của pháp luật nhằm mục đích kinh doanh.
11. Doanh nghiệp nhà nước bao gồm các doanh nghiệp do Nhà nước nắm giữ trên 50% vốn điều lệ, tổng số cổ phần có quyền biểu quyết theo quy định tại Điều 88 của Luật này.
12. Doanh nghiệp Việt Nam là doanh nghiệp được thành lập hoặc đăng ký thành lập theo quy định của pháp luật Việt Nam và có trụ sở chính tại Việt Nam.
13. Địa chỉ liên lạc là địa chỉ đăng ký trụ sở chính đối với tổ chức; địa chỉ thường trú hoặc nơi làm việc hoặc địa chỉ khác của cá nhân mà người đó đăng ký với doanh nghiệp để làm địa chỉ liên lạc.
14.[3] Giá thị trường của phần vốn góp hoặc cổ phần là:
a) Giá giao dịch bình quân trong vòng 30 ngày liền kề trước ngày xác định giá hoặc giá thỏa thuận giữa người bán và người mua hoặc giá do một tổ chức thẩm định giá xác định đối với cổ phiếu niêm yết, đăng ký giao dịch trên hệ thống giao dịch chứng khoán;
b) Giá giao dịch trên thị trường tại thời điểm liền kề trước đó hoặc giá thỏa thuận giữa người bán và người mua hoặc giá do một tổ chức thẩm định giá xác định đối với phần vốn góp hoặc cổ phần không thuộc điểm a khoản này.
15. Giấy chứng nhận đăng ký doanh nghiệp là văn bản bằng bản giấy hoặc bản điện tử ghi lại những thông tin về đăng ký doanh nghiệp mà Cơ quan đăng ký kinh doanh cấp cho doanh nghiệp.
16.[4] Giấy tờ pháp lý của cá nhân là một trong các loại giấy tờ sau đây: thẻ Căn cước, thẻ Căn cước công dân, Hộ chiếu, giấy tờ chứng thực cá nhân hợp pháp khác.
17. Giấy tờ pháp lý của tổ chức là một trong các loại giấy tờ sau đây: Quyết định thành lập, Giấy chứng nhận đăng ký doanh nghiệp, tài liệu tương đương khác.
18. Góp vốn là việc góp tài sản để tạo thành vốn điều lệ của công ty, bao gồm góp vốn để thành lập công ty hoặc góp thêm vốn điều lệ của công ty đã được thành lập.
19. Hệ thống thông tin quốc gia về đăng ký doanh nghiệp bao gồm Cổng thông tin quốc gia về đăng ký doanh nghiệp, Cơ sở dữ liệu quốc gia về đăng ký doanh nghiệp, cơ sở dữ liệu liên quan và hạ tầng kỹ thuật hệ thống.
20. Hồ sơ hợp lệ là hồ sơ có đầy đủ giấy tờ theo quy định của Luật này và nội dung các giấy tờ đó được kê khai đầy đủ theo quy định của pháp luật.
21. Kinh doanh là việc thực hiện liên tục một, một số hoặc tất cả công đoạn của quá trình từ đầu tư, sản xuất đến tiêu thụ sản phẩm hoặc cung ứng dịch vụ trên thị trường nhằm mục đích tìm kiếm lợi nhuận.
22. Người có quan hệ gia đình bao gồm: vợ, chồng, bố đẻ, mẹ đẻ, bố nuôi, mẹ nuôi, bố chồng, mẹ chồng, bố vợ, mẹ vợ, con đẻ, con nuôi, con rể, con dâu, anh ruột, chị ruột, em ruột, anh rể, em rể, chị dâu, em dâu, anh ruột của vợ, anh ruột của chồng, chị ruột của vợ, chị ruột của chồng, em ruột của vợ, em ruột của chồng.
23. Người có liên quan là cá nhân, tổ chức có quan hệ trực tiếp hoặc gián tiếp với doanh nghiệp trong các trường hợp sau đây:
a) Công ty mẹ, người quản lý và người đại diện theo pháp luật của công ty mẹ và người có thẩm quyền bổ nhiệm người quản lý của công ty mẹ;
b) Công ty con, người quản lý và người đại diện theo pháp luật của công ty con;
c) Cá nhân, tổ chức hoặc nhóm cá nhân, tổ chức có khả năng chi phối hoạt động của doanh nghiệp đó thông qua sở hữu, thâu tóm cổ phần, phần vốn góp hoặc thông qua việc ra quyết định của công ty;
d) Người quản lý doanh nghiệp, người đại diện theo pháp luật, Kiểm soát viên;
đ) Vợ, chồng, bố đẻ, mẹ đẻ, bố nuôi, mẹ nuôi, bố chồng, mẹ chồng, bố vợ, mẹ vợ, con đẻ, con nuôi, con rể, con dâu, anh ruột, chị ruột, em ruột, anh rể, em rể, chị dâu, em dâu của người quản lý công ty, người đại diện theo pháp luật, Kiểm soát viên, thành viên và cổ đông sở hữu phần vốn góp hay cổ phần chi phối;
e) Cá nhân là người đại diện theo ủy quyền của công ty, tổ chức quy định tại các điểm a, b và c khoản này;
g) Doanh nghiệp trong đó cá nhân, công ty, tổ chức quy định tại các điểm a, b, c, d, đ và e khoản này có sở hữu đến mức chi phối việc ra quyết định của công ty.
24. Người quản lý doanh nghiệp là người quản lý doanh nghiệp tư nhân và người quản lý công ty, bao gồm chủ doanh nghiệp tư nhân, thành viên hợp danh, Chủ tịch Hội đồng thành viên, thành viên Hội đồng thành viên, Chủ tịch công ty, Chủ tịch Hội đồng quản trị, thành viên Hội đồng quản trị, Giám đốc hoặc Tổng giám đốc và cá nhân giữ chức danh quản lý khác theo quy định tại Điều lệ công ty.
25. Người thành lập doanh nghiệp là cá nhân, tổ chức thành lập hoặc góp vốn để thành lập doanh nghiệp.
26. Nhà đầu tư nước ngoài là cá nhân, tổ chức theo quy định của Luật Đầu tư.
27. Phần vốn góp là tổng giá trị tài sản của một thành viên đã góp hoặc cam kết góp vào công ty trách nhiệm hữu hạn, công ty hợp danh. Tỷ lệ phần vốn góp là tỷ lệ giữa phần vốn góp của một thành viên và vốn điều lệ của công ty trách nhiệm hữu hạn, công ty hợp danh.
28. Sản phẩm, dịch vụ công ích là sản phẩm, dịch vụ thiết yếu đối với đời sống kinh tế - xã hội của đất nước, địa phương hoặc cộng đồng dân cư mà Nhà nước cần bảo đảm vì lợi ích chung hoặc bảo đảm quốc phòng, an ninh và việc sản xuất, cung ứng sản phẩm, dịch vụ này theo cơ chế thị trường khó có khả năng bù đắp chi phí.
29. Thành viên công ty là cá nhân, tổ chức sở hữu một phần hoặc toàn bộ vốn điều lệ của công ty trách nhiệm hữu hạn hoặc công ty hợp danh.
30. Thành viên công ty hợp danh bao gồm thành viên hợp danh và thành viên góp vốn.
31. Tổ chức lại doanh nghiệp là việc chia, tách, hợp nhất, sáp nhập hoặc chuyển đổi loại hình doanh nghiệp.
32. Tổ chức nước ngoài là tổ chức được thành lập ở nước ngoài theo pháp luật nước ngoài.
33. Vốn có quyền biểu quyết là phần vốn góp hoặc cổ phần, theo đó người sở hữu có quyền biểu quyết về những vấn đề thuộc thẩm quyền quyết định của Hội đồng thành viên hoặc Đại hội đồng cổ đông.
34. Vốn điều lệ là tổng giá trị tài sản do các thành viên công ty, chủ sở hữu công ty đã góp hoặc cam kết góp khi thành lập công ty trách nhiệm hữu hạn, công ty hợp danh; là tổng mệnh giá cổ phần đã bán hoặc được đăng ký mua khi thành lập công ty cổ phần.
35.[5] Chủ sở hữu hưởng lợi của doanh nghiệp có tư cách pháp nhân (sau đây gọi là chủ sở hữu hưởng lợi của doanh nghiệp) là cá nhân có quyền sở hữu trên thực tế vốn điều lệ hoặc có quyền chi phối đối với doanh nghiệp đó, trừ trường hợp người đại diện chủ sở hữu trực tiếp tại doanh nghiệp do Nhà nước nắm giữ 100% vốn điều lệ và người đại diện phần vốn nhà nước tại công ty cổ phần, công ty trách nhiệm hữu hạn hai thành viên trở lên theo quy định của pháp luật về quản lý và đầu tư vốn nhà nước tại doanh nghiệp.
```

### 3.4. `TT-10-2020`: Thông tư số 10/2020/TT-BLĐTBXH ngày 12/11/2020 quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về nội dung của hợp đồng lao động (hiệu lực từ 01/01/2021)

- **Tệp nguồn:** `03-TT_10-2020-TT-BLĐTBXH_2020-11-12_Hướng dẫn Bộ luật Lao động về nội dung hợp đồng lao động_454406.docx`
- **SHA-256 đầy đủ:** `5c5b2cb575cd06fc67e85725a8e6d72b979ea4ff95d0fa16f9775e7c9675310a`

#### `TT-10-2020:D1` (Điều 1. Phạm vi điều chỉnh)

```text
Điều 1. Phạm vi điều chỉnh
Thông tư này quy định chi tiết và hướng dẫn thi hành một số điều, khoản sau đây của Bộ luật Lao động:
1. Nội dung của hợp đồng lao động theo khoản 1, 2 và 3 Điều 21.
2. Chức năng, nhiệm vụ và hoạt động của Hội đồng thương lượng tập thể theo khoản 4 Điều 73.
3. Danh mục nghề, công việc có ảnh hưởng xấu tới chức năng sinh sản và nuôi con theo khoản 1 Điều 142.
```

#### `TT-10-2020:D2` (Điều 2. Đối tượng áp dụng)

```text
Điều 2. Đối tượng áp dụng
1. Người lao động, người sử dụng lao động theo khoản 1, khoản 2 và khoản 3 Điều 2 của Bộ luật Lao động.
2. Cơ quan, tổ chức, cá nhân khác có liên quan trực tiếp đến việc thực hiện quy định tại Thông tư này.
NỘI DUNG CỦA HỢP ĐỒNG LAO ĐỘNG
```

#### `TT-10-2020:D3` (Điều 3. Nội dung chủ yếu của hợp đồng lao động)

```text
Điều 3. Nội dung chủ yếu của hợp đồng lao động
Nội dung chủ yếu phải có của hợp đồng lao động theo khoản 1 Điều 21 của Bộ luật Lao động được quy định như sau:
1. Thông tin về tên, địa chỉ của người sử dụng lao động và họ tên, chức danh của người giao kết hợp đồng lao động bên phía người sử dụng lao động được quy định như sau:
a) Tên của người sử dụng lao động: đối với doanh nghiệp, cơ quan, tổ chức, hợp tác xã, liên hiệp hợp tác xã thì lấy theo tên của doanh nghiệp, cơ quan, tổ chức, hợp tác xã, liên hiệp hợp tác xã ghi trong giấy chứng nhận đăng ký doanh nghiệp, hợp tác xã, liên hiệp hợp tác xã hoặc giấy chứng nhận đăng ký đầu tư hoặc văn bản chấp thuận chủ trương đầu tư hoặc quyết định thành lập cơ quan, tổ chức; đối với tổ hợp tác thì lấy theo tên tổ hợp tác ghi trong hợp đồng hợp tác; đối với hộ gia đình, cá nhân thì lấy theo họ tên của người đại diện hộ gia đình, cá nhân ghi trong Căn cước công dân hoặc Chứng minh nhân dân hoặc hộ chiếu được cấp;
b) Địa chỉ của người sử dụng lao động: đối với doanh nghiệp, cơ quan, tổ chức, hợp tác xã, liên hiệp hợp tác xã thì lấy theo địa chỉ ghi trong giấy chứng nhận đăng ký doanh nghiệp, hợp tác xã, liên hiệp hợp tác xã hoặc giấy chứng nhận đăng ký đầu tư hoặc văn bản chấp thuận chủ trương đầu tư hoặc quyết định thành lập cơ quan, tổ chức; đối với tổ hợp tác thì lấy theo địa chỉ trong hợp đồng hợp tác; đối với hộ gia đình, cá nhân thì lấy theo địa chỉ nơi cư trú của hộ gia đình, cá nhân đó; số điện thoại, địa chỉ thư điện tử (nếu có);
c) Họ tên, chức danh của người giao kết hợp đồng lao động bên phía người sử dụng lao động: ghi theo họ tên, chức danh của người có thẩm quyền giao kết hợp đồng lao động theo quy định tại khoản 3 Điều 18 của Bộ luật Lao động.
2. Thông tin về họ tên, ngày tháng năm sinh, giới tính, nơi cư trú, số thẻ Căn cước công dân hoặc Chứng minh nhân dân hoặc hộ chiếu của người giao kết hợp đồng lao động bên phía người lao động và một số thông tin khác, gồm:
a) Họ tên, ngày tháng năm sinh, giới tính, địa chỉ nơi cư trú, số điện thoại, địa chỉ thư điện tử (nếu có), số thẻ Căn cước công dân hoặc Chứng minh nhân dân hoặc hộ chiếu do cơ quan có thẩm quyền cấp của người giao kết hợp đồng lao động bên phía người lao động theo quy định tại khoản 4 Điều 18 của Bộ luật Lao động;
b) Số giấy phép lao động hoặc văn bản xác nhận không thuộc diện cấp giấy phép lao động do cơ quan có thẩm quyền cấp đối với người lao động là người nước ngoài;
c) Họ tên, địa chỉ nơi cư trú, số thẻ Căn cước công dân hoặc Chứng minh nhân dân hoặc hộ chiếu, số điện thoại, địa chỉ thư điện tử (nếu có) của người đại diện theo pháp luật của người chưa đủ 15 tuổi.
3. Công việc và địa điểm làm việc được quy định như sau:
a) Công việc: những công việc mà người lao động phải thực hiện;
b) Địa điểm làm việc của người lao động: địa điểm, phạm vi người lao động làm công việc theo thỏa thuận; trường hợp người lao động làm việc có tính chất thường xuyên ở nhiều địa điểm khác nhau thì ghi đầy đủ các địa điểm đó.
4. Thời hạn của hợp đồng lao động: thời gian thực hiện hợp đồng lao động (số tháng hoặc số ngày), thời điểm bắt đầu và thời điểm kết thúc thực hiện hợp đồng lao động (đối với hợp đồng lao động xác định thời hạn); thời điểm bắt đầu thực hiện hợp đồng lao động (đối với hợp đồng lao động không xác định thời hạn).
5. Mức lương theo công việc hoặc chức danh, hình thức trả lương, kỳ hạn trả lương, phụ cấp lương và các khoản bổ sung khác được quy định như sau:
a) Mức lương theo công việc hoặc chức danh: ghi mức lương tính theo thời gian của công việc hoặc chức danh theo thang lương, bảng lương do người sử dụng lao động xây dựng theo quy định tại Điều 93 của Bộ luật Lao động; đối với người lao động hưởng lương theo sản phẩm hoặc lương khoán thì ghi mức lương tính theo thời gian để xác định đơn giá sản phẩm hoặc lương khoán;
b) Phụ cấp lương theo thỏa thuận của hai bên như sau:
b1) Các khoản phụ cấp lương để bù đắp yếu tố về điều kiện lao động, tính chất phức tạp công việc, điều kiện sinh hoạt, mức độ thu hút lao động mà mức lương thỏa thuận trong hợp đồng lao động chưa được tính đến hoặc tính chưa đầy đủ;
b2) Các khoản phụ cấp lương gắn với quá trình làm việc và kết quả thực hiện công việc của người lao động.
c) Các khoản bổ sung khác theo thỏa thuận của hai bên như sau:
c1) Các khoản bổ sung xác định được mức tiền cụ thể cùng với mức lương thỏa thuận trong hợp đồng lao động và trả thường xuyên trong mỗi kỳ trả lương;
c2) Các khoản bổ sung không xác định được mức tiền cụ thể cùng với mức lương thỏa thuận trong hợp đồng lao động, trả thường xuyên hoặc không thường xuyên trong mỗi kỳ trả lương gắn với quá trình làm việc, kết quả thực hiện công việc của người lao động.
Đối với các chế độ và phúc lợi khác như thưởng theo quy định tại Điều 104 của Bộ luật Lao động, tiền thưởng sáng kiến; tiền ăn giữa ca; các khoản hỗ trợ xăng xe, điện thoại, đi lại, tiền nhà ở, tiền giữ trẻ, nuôi con nhỏ; hỗ trợ khi người lao động có thân nhân bị chết, người lao động có người thân kết hôn, sinh nhật của người lao động, trợ cấp cho người lao động gặp hoàn cảnh khó khăn khi bị tai nạn lao động, bệnh nghề nghiệp và các khoản hỗ trợ, trợ cấp khác thì ghi thành mục riêng trong hợp đồng lao động.
d) Hình thức trả lương do hai bên xác định theo quy định tại Điều 96 của Bộ luật Lao động;
đ) Kỳ hạn trả lương do hai bên xác định theo quy định tại Điều 97 của Bộ luật Lao động.
6. Chế độ nâng bậc, nâng lương: theo thỏa thuận của hai bên về điều kiện, thời gian, mức lương sau khi nâng bậc, nâng lương hoặc thực hiện theo thỏa ước lao động tập thể, quy định của người sử dụng lao động.
7. Thời giờ làm việc, thời giờ nghỉ ngơi: theo thỏa thuận của hai bên hoặc thỏa thuận thực hiện theo nội quy lao động, quy định của người sử dụng lao động, thỏa ước lao động tập thể và quy định của pháp luật.
8. Trang bị bảo hộ lao động cho người lao động: những loại phương tiện bảo vệ cá nhân trong lao động theo thỏa thuận của hai bên hoặc theo thỏa ước lao động tập thể hoặc theo quy định của người sử dụng lao động và quy định của pháp luật về an toàn, vệ sinh lao động.
9. Bảo hiểm xã hội, bảo hiểm y tế và bảo hiểm thất nghiệp: theo quy định của pháp luật về lao động, bảo hiểm xã hội, bảo hiểm y tế và bảo hiểm thất nghiệp.
10. Đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề: quyền, nghĩa vụ và lợi ích của người sử dụng lao động và người lao động trong việc bảo đảm thời gian, kinh phí đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề.
```

#### `TT-10-2020:D4` (Điều 4. Bảo vệ bí mật kinh doanh, bí mật công nghệ)

```text
Điều 4. Bảo vệ bí mật kinh doanh, bí mật công nghệ
1. Khi người lao động làm việc có liên quan trực tiếp đến bí mật kinh doanh, bí mật công nghệ theo quy định của pháp luật thì người sử dụng lao động có quyền thỏa thuận với người lao động về nội dung bảo vệ bí mật kinh doanh, bí mật công nghệ trong hợp đồng lao động hoặc bằng văn bản khác theo quy định của pháp luật.
2. Thỏa thuận về bảo vệ bí mật kinh doanh, bí mật công nghệ có thể gồm những nội dung chủ yếu sau:
a) Danh mục bí mật kinh doanh, bí mật công nghệ;
b) Phạm vi sử dụng bí mật kinh doanh, bí mật công nghệ;
c) Thời hạn bảo vệ bí mật kinh doanh, bí mật công nghệ;
d) Phương thức bảo vệ bí mật kinh doanh, bí mật công nghệ;
đ) Quyền, nghĩa vụ, trách nhiệm của người lao động, người sử dụng lao động trong thời hạn bảo vệ bí mật kinh doanh, bí mật công nghệ;
e) Xử lý vi phạm thỏa thuận bảo vệ bí mật kinh doanh, bí mật công nghệ.
3. Khi phát hiện người lao động vi phạm thỏa thuận bảo vệ bí mật kinh doanh, bí mật công nghệ thì người sử dụng lao động có quyền yêu cầu người lao động bồi thường theo thỏa thuận của hai bên. Trình tự, thủ tục xử lý bồi thường được thực hiện như sau:
a) Trường hợp phát hiện người lao động có hành vi vi phạm trong thời hạn thực hiện hợp đồng lao động thì xử lý theo trình tự, thủ tục xử lý việc bồi thường thiệt hại quy định tại khoản 2 Điều 130 của Bộ luật Lao động;
b) Trường hợp phát hiện người lao động có hành vi vi phạm sau khi chấm dứt hợp đồng lao động thì xử lý theo quy định của pháp luật dân sự và pháp luật khác có liên quan.
4. Đối với bí mật kinh doanh, bí mật công nghệ thuộc danh mục bí mật nhà nước thì thực hiện theo quy định của pháp luật về bảo vệ bí mật nhà nước.
```

#### `TT-10-2020:D5` (Điều 5. Nội dung chủ yếu của hợp đồng lao động trong lĩnh vực nông nghiệp, lâm nghiệp, ngư nghiệp, diêm nghiệp)

```text
Điều 5. Nội dung chủ yếu của hợp đồng lao động trong lĩnh vực nông nghiệp, lâm nghiệp, ngư nghiệp, diêm nghiệp
1. Hợp đồng lao động đối với người lao động làm việc trong lĩnh vực nông nghiệp, lâm nghiệp, ngư nghiệp, diêm nghiệp bao gồm các nội dung chủ yếu của hợp đồng lao động theo khoản 1 Điều 21 của Bộ luật Lao động và Điều 3 Thông tư này. Đối với những công việc có tính chất giản đơn, thực hiện trong thời gian ngắn hạn hoặc theo mùa vụ thì hai bên có thể giảm nội dung thỏa thuận về nâng bậc quy định tại điểm e khoản 1 Điều 21 và đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề quy định tại điểm k khoản 1 Điều 21 của Bộ luật Lao động.
2. Đối với những công việc và địa điểm làm việc chịu ảnh hưởng trực tiếp của thiên tai, hỏa hoạn, thời tiết thì hai bên có thể thỏa thuận trong hợp đồng lao động những nội dung về cơ chế giải quyết việc thực hiện hợp đồng lao động phù hợp với điều kiện thực tế và quy định của pháp luật.
HỘI ĐỒNG THƯƠNG LƯỢNG TẬP THỂ
```

#### `TT-10-2020:D12` (Điều 12. Hiệu lực thi hành)

```text
Điều 12. Hiệu lực thi hành
1. Thông tư này có hiệu lực thi hành kể từ ngày 01 tháng 01 năm 2021.
2. Kể từ ngày Thông tư này có hiệu lực thi hành, các Thông tư sau đây hết hiệu lực thi hành:
a) Thông tư số 47/2015/TT-BLĐTBXH ngày 16 tháng 11 năm 2015 của Bộ trưởng Bộ Lao động - Thương binh và Xã hội hướng dẫn thực hiện một số điều về hợp đồng lao động, kỷ luật lao động, trách nhiệm vật chất của Nghị định số 05/2015/NĐ-CP ngày 12 tháng 01 năm 2015 của Chính phủ quy định chi tiết và hướng dẫn thi hành một số nội dung của Bộ luật Lao động;
b) Thông tư số 26/2013/TT-BLĐTBXH ngày 18 tháng 10 năm 2013 của Bộ trưởng Bộ Lao động - Thương binh và Xã hội ban hành Danh mục công việc không được sử dụng lao động nữ.
3. Tiền lương làm căn cứ tính trả trợ cấp thôi việc, trợ cấp mất việc làm là tiền lương bình quân theo hợp đồng lao động, bao gồm mức lương, phụ cấp lương và các khoản bổ sung khác quy định tại điểm a, tiết b1 điểm b và tiết c1 điểm c khoản 5 Điều 3 Thông tư này của 06 tháng liền kề trước khi người lao động thôi việc, mất việc làm.
Trong quá trình thực hiện nếu có vướng mắc, đề nghị các cơ quan, đơn vị và doanh nghiệp phản ánh về Bộ Lao động - Thương binh và Xã hội để hướng dẫn bổ sung kịp thời./.
Nơi nhận:- Thủ tướng và các Phó Thủ tướng Chính phủ;- Văn phòng Trung ương Đảng và các Ban của Đảng;- Văn phòng Quốc hội,- Văn phòng Chủ tịch nước;- Văn phòng Chính phủ;- Các Bộ, cơ quan ngang Bộ, cơ quan thuộc Chính phủ;- Tòa án nhân dân tối cao;- Viện Kiểm sát nhân dân tối cao;- Kiểm toán Nhà nước;- Cơ quan Trung ương các đoàn thể và các Hội;- Cục Kiểm tra văn bản QPPL (Bộ Tư pháp);- HĐND, UBND, Sở LĐTBXH các tỉnh, thành phố trực thuộc Trung ương;- Công báo, Cổng thông tin điện tử Chính phủ;- Cổng thông tin điện tử Bộ LĐTBXH;- Lưu: Văn thư, Cục QHLĐTL, Cục ATLĐ (30 bản).
BỘ TRƯỞNGĐào Ngọc Dung
```

### 3.5. `ND-145-2020`: Nghị định số 145/2020/NĐ-CP ngày 14/12/2020 quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động (hiệu lực từ 01/02/2021)

- **Tệp nguồn:** `02-NĐ_145-2020-NĐ-CP_2020-12-14_Hướng dẫn Bộ luật Lao động về điều kiện và quan hệ lao động_459400.docx`
- **SHA-256 đầy đủ:** `e64ef7405be75a2b226f9a68a6fec0ca8cc1f224d1a2e31972376d4e4a8e27cc`

#### `ND-145-2020:D1` (Điều 1. Phạm vi điều chỉnh)

```text
Điều 1. Phạm vi điều chỉnh
Nghị định này quy định chi tiết và hướng dẫn thi hành một số nội dung về điều kiện lao động và quan hệ lao động theo các điều, khoản sau đây của Bộ luật Lao động:
1. Quản lý lao động theo khoản 3 Điều 12.
2. Hợp đồng lao động theo khoản 4 Điều 21; điểm d khoản 1 Điều 35, điểm d khoản 2 Điều 36; khoản 4 Điều 46; khoản 4 Điều 47; khoản 3 Điều 51.
3. Cho thuê lại lao động theo khoản 2 Điều 54.
4. Tổ chức đối thoại và thực hiện quy chế dân chủ ở cơ sở tại nơi làm việc theo khoản 4 Điều 63.
5. Tiền lương theo khoản 3 Điều 92; khoản 3 Điều 96; khoản 4 Điều 98.
6. Thời giờ làm việc, thời giờ nghỉ ngơi theo khoản 5 Điều 107, khoản 7 Điều 113, Điều 116.
7. Kỷ luật lao động, trách nhiệm vật chất theo khoản 5 Điều 118; khoản 6 Điều 122; khoản 2 Điều 130; Điều 131.
8. Lao động nữ và bảo đảm bình đẳng giới theo khoản 6 Điều 135.
9. Lao động là người giúp việc gia đình theo khoản 2 Điều 161.
10. Giải quyết tranh chấp lao động theo khoản 2 Điều 184; khoản 6 Điều 185; khoản 2 Điều 209; khoản 2 Điều 210.
```

#### `ND-145-2020:D2` (Điều 2. Đối tượng áp dụng)

```text
Điều 2. Đối tượng áp dụng
1. Người lao động, người học nghề, tập nghề theo khoản 1 Điều 2 của Bộ luật Lao động.
2. Người sử dụng lao động theo khoản 2 Điều 2 của Bộ luật Lao động.
3. Các cơ quan, tổ chức, cá nhân khác có liên quan đến việc thực hiện quy định tại Nghị định này.
QUẢN LÝ LAO ĐỘNG
```

#### `ND-145-2020:D5` (Điều 5. Nội dung hợp đồng lao động đối với người lao động được thuê làm giám đốc trong doanh nghiệp do Nhà nước nắm giữ 100% vốn điều lệ hoặc Nhà nước nắm giữ trên 50% vốn điều lệ hoặc tổng số cổ phần có quyền biểu quyết)

```text
Điều 5. Nội dung hợp đồng lao động đối với người lao động được thuê làm giám đốc trong doanh nghiệp do Nhà nước nắm giữ 100% vốn điều lệ hoặc Nhà nước nắm giữ trên 50% vốn điều lệ hoặc tổng số cổ phần có quyền biểu quyết
Hợp đồng lao động đối với người lao động được thuê làm giám đốc trong doanh nghiệp do Nhà nước nắm giữ 100% vốn điều lệ hoặc Nhà nước nắm giữ trên 50% vốn điều lệ hoặc tổng số cổ phần có quyền biểu quyết tại khoản 4 Điều 21 của Bộ luật Lao động gồm những nội dung chủ yếu:
1. Tên, địa chỉ trụ sở chính của doanh nghiệp theo giấy chứng nhận đăng ký doanh nghiệp; họ tên, ngày tháng năm sinh, số thẻ Căn cước công dân hoặc Chứng minh nhân dân hoặc hộ chiếu, số điện thoại, địa chỉ liên lạc của Chủ tịch Hội đồng thành viên hoặc Chủ tịch công ty hoặc Chủ tịch Hội đồng quản trị.
2. Họ tên; ngày tháng năm sinh; giới tính; quốc tịch; trình độ đào tạo; địa chỉ nơi cư trú tại Việt Nam, địa chỉ nơi cư trú tại nước ngoài (đối với người lao động là người nước ngoài); số thẻ Căn cước công dân hoặc Chứng minh nhân dân hoặc hộ chiếu; số điện thoại, địa chỉ liên lạc; số Giấy phép lao động do cơ quan nhà nước có thẩm quyền cấp hoặc văn bản xác nhận không thuộc diện cấp Giấy phép lao động; các giấy tờ khác theo yêu cầu của người sử dụng lao động (đối với người lao động là người nước ngoài) nếu có của người lao động được thuê làm giám đốc.
3. Công việc được làm, không được làm và nghĩa vụ gắn với kết quả thực hiện công việc của người lao động được thuê làm giám đốc.
4. Địa điểm làm việc của người lao động được thuê làm giám đốc.
5. Thời hạn của hợp đồng lao động do hai bên thỏa thuận tối đa không quá 36 tháng. Đối với người lao động là người nước ngoài được thuê làm giám đốc thì thời hạn hợp đồng lao động không vượt quá thời hạn của Giấy phép lao động do cơ quan nhà nước có thẩm quyền cấp.
6. Nội dung, thời hạn, trách nhiệm bảo vệ bí mật kinh doanh, bí mật công nghệ của doanh nghiệp đối với người lao động được thuê làm giám đốc và xử lý vi phạm.
7. Quyền và nghĩa vụ của người sử dụng lao động, bao gồm:
a) Cung cấp thông tin cho người lao động được thuê làm giám đốc để thực hiện nhiệm vụ;
b) Kiểm tra, giám sát, đánh giá hiệu quả thực hiện công việc của người được thuê làm giám đốc;
c) Các quyền và nghĩa vụ theo quy định của pháp luật;
d) Ban hành quy chế làm việc đối với giám đốc;
đ) Thực hiện nghĩa vụ đối với người lao động được thuê làm giám đốc về: trả lương, thưởng; đóng bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp; trang bị phương tiện làm việc, đi lại, ăn, ở; đào tạo, bồi dưỡng;
e) Các quyền và nghĩa vụ khác do hai bên thỏa thuận.
8. Quyền và nghĩa vụ của người lao động được thuê làm giám đốc, bao gồm:
a) Thực hiện các công việc theo hợp đồng lao động;
b) Báo cáo, đề xuất giải pháp xử lý những khó khăn, vướng mắc trong quá trình thực hiện công việc theo hợp đồng lao động;
c) Báo cáo tình hình quản lý, sử dụng về vốn, tài sản, lao động và các nguồn lực khác;
d) Được hưởng các chế độ về: tiền lương, thưởng; thời giờ làm việc, thời giờ nghỉ ngơi; trang bị phương tiện làm việc, đi lại, ăn, ở; bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp; đào tạo, bồi dưỡng; chế độ khác do hai bên thỏa thuận;
đ) Các quyền và nghĩa vụ khác do hai bên thỏa thuận.
9. Điều kiện, quy trình, thủ tục sửa đổi, bổ sung hợp đồng lao động, đơn phương chấm dứt hợp đồng lao động.
10. Quyền và nghĩa vụ của người sử dụng lao động và người lao động được thuê làm giám đốc khi chấm dứt hợp đồng lao động.
11. Kỷ luật lao động, trách nhiệm vật chất, giải quyết tranh chấp lao động và khiếu nại.
12. Các nội dung khác do hai bên thỏa thuận.
```

#### `ND-145-2020:D6` (Điều 6. Nội dung hợp đồng lao động đối với người lao động được thuê làm giám đốc trong doanh nghiệp do Nhà nước nắm giữ từ 50% vốn điều lệ hoặc tổng số cổ phần có quyền biểu quyết trở xuống)

```text
Điều 6. Nội dung hợp đồng lao động đối với người lao động được thuê làm giám đốc trong doanh nghiệp do Nhà nước nắm giữ từ 50% vốn điều lệ hoặc tổng số cổ phần có quyền biểu quyết trở xuống
Nội dung hợp đồng lao động đối với người lao động được thuê làm giám đốc trong doanh nghiệp do Nhà nước nắm giữ từ 50% vốn điều lệ hoặc tổng số cổ phần có quyền biểu quyết trở xuống thực hiện theo quy định tại khoản 1 Điều 21 của Bộ luật Lao động.
```

#### `ND-145-2020:D114` (Điều 114. Hiệu lực thi hành)

```text
Điều 114. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành kể từ ngày 01 tháng 02 năm 2021.
2. Kể từ ngày Nghị định này có hiệu lực thi hành, các Nghị định sau đây hết hiệu lực thi hành:
a) Nghị định số 03/2014/NĐ-CP ngày 16 tháng 01 năm 2014 của Chính phủ quy định chi tiết thi hành một số điều của Bộ luật Lao động về việc làm;
b) Nghị định số 44/2013/NĐ-CP ngày 09 tháng 5 năm 2013 của Chính phủ quy định chi tiết thi hành một số điều của Bộ luật Lao động về hợp đồng lao động; Nghị định số 05/2015/NĐ-CP ngày 12 tháng 01 năm 2015 của Chính phủ quy định chi tiết và hướng dẫn thi hành một số nội dung của Bộ luật Lao động; Nghị định số 148/2018/NĐ-CP ngày 24 tháng 10 năm 2018 của Chính phủ sửa đổi, bổ sung một số điều của Nghị định số 05/2015/NĐ-CP ngày 12 tháng 01 năm 2015 của Chính phủ quy định chi tiết và hướng dẫn thi hành một số nội dung của Bộ luật Lao động;
c) Nghị định số 29/2019/NĐ-CP ngày 20 tháng 3 năm 2019 của Chính phủ quy định chi tiết thi hành khoản 3 Điều 54 của Bộ luật Lao động về việc cấp phép hoạt động cho thuê lại lao động, việc ký quỹ và danh mục công việc được thực hiện cho thuê lại lao động;
d) Nghị định số 149/2018/NĐ-CP ngày 07 tháng 11 năm 2018 của Chính phủ quy định chi tiết khoản 3 Điều 63 của Bộ luật Lao động về thực hiện quy chế dân chủ ở cơ sở tại nơi làm việc;
đ) Nghị định số 49/2013/NĐ-CP ngày 14 tháng 5 năm 2013 của Chính phủ quy định chi tiết thi hành một số điều của Bộ luật Lao động về tiền lương; Nghị định số 121/2018/NĐ-CP ngày 13 tháng 9 năm 2018 của Chính phủ sửa đổi, bổ sung một số điều của Nghị định số 49/2013/NĐ-CP ngày 14 tháng 5 năm 2013 của Chính phủ quy định chi tiết thi hành một số điều của Bộ luật Lao động về tiền lương;
e) Nghị định số 45/2013/NĐ-CP ngày 10 tháng 5 năm 2013 của Chính phủ quy định chi tiết một số điều của Bộ luật Lao động về thời giờ làm việc, thời giờ nghỉ ngơi và an toàn lao động, vệ sinh lao động;
g) Nghị định số 85/2015/NĐ-CP ngày 01 tháng 10 năm 2015 của Chính phủ quy định chi tiết một số điều của Bộ luật Lao động về chính sách đối với lao động nữ;
h) Nghị định số 27/2014/NĐ-CP ngày 07 tháng 4 năm 2014 của Chính phủ quy định chi tiết thi hành một số điều của Bộ luật Lao động về lao động là người giúp việc gia đình;
i) Nghị định số 46/2013/NĐ-CP ngày 10 tháng 5 năm 2013 của Chính phủ quy định chi tiết thi hành một số điều của Bộ luật Lao động về tranh chấp lao động;
k) Nghị định số 41/2013/NĐ-CP ngày 08 tháng 5 năm 2013 của Chính phủ quy định chi tiết thi hành Điều 220 của Bộ luật Lao động về danh mục đơn vị sử dụng lao động không được đình công và giải quyết yêu cầu của tập thể lao động ở đơn vị sử dụng lao động không được đình công.
3. Các doanh nghiệp cho thuê lại lao động đã được cấp giấy phép hoạt động cho thuê lại lao động trước ngày Nghị định này có hiệu lực thi hành thì tiếp tục thực hiện hoạt động cho thuê lại lao động cho đến khi giấy phép hết hạn. Các trường hợp gia hạn, cấp lại, thu hồi giấy phép thì thực hiện theo quy định tại Điều 26, Điều 27 và Điều 28 Nghị định này.
4. Người sử dụng lao động sử dụng dưới 10 người lao động thì không phải tổ chức hội nghị người lao động và ban hành quy chế dân chủ ở cơ sở tại nơi làm việc quy định tại Điều 47, Điều 48 Nghị định này. Người sử dụng lao động là cơ quan hành chính nhà nước, đơn vị sự nghiệp công lập có thuê mướn, sử dụng lao động theo hợp đồng lao động quy định tại Nghị định số 68/2000/NĐ-CP ngày 17 tháng 11 năm 2000 của Chính phủ về thực hiện chế độ hợp đồng một số loại công việc trong cơ quan hành chính nhà nước, đơn vị sự nghiệp, Nghị định số 161/2018/NĐ-CP ngày 29 tháng 11 năm 2018 của Chính phủ sửa đổi, bổ sung một số quy định về tuyển dụng công chức, viên chức, nâng ngạch công chức, thăng hạng viên chức và thực hiện chế độ hợp đồng một số loại công việc trong cơ quan hành chính nhà nước, đơn vị sự nghiệp công lập thuộc đối tượng áp dụng của Nghị định số 04/2015/NĐ-CP ngày 09 tháng 01 năm 2015 của Chính phủ về thực hiện dân chủ trong hoạt động của cơ quan hành chính nhà nước và đơn vị sự nghiệp công lập thì không phải thực hiện tổ chức đối thoại và thực hiện quy chế dân chủ ở cơ sở tại nơi làm việc tại Chương V Nghị định này.
5. Chế độ thời giờ làm việc, thời giờ nghỉ ngơi đối với cán bộ, công chức, viên chức, người thuộc lực lượng Quân đội nhân dân, Công an nhân dân do các văn bản pháp luật khác quy định; trường hợp các văn bản pháp luật khác không quy định thì áp dụng các quy định tại Chương VII của Nghị định này.
6. Hòa giải viên lao động được bổ nhiệm trước ngày Nghị định này có hiệu lực thi hành mà đang trong thời gian bổ nhiệm thì tiếp tục làm hòa giải viên lao động cho đến hết thời hạn được bổ nhiệm, trừ trường hợp thuộc diện miễn nhiệm quy định tại các điểm a, c, d và đ khoản 1 Điều 94 Nghị định này.
7. Trường hợp các văn bản được viện dẫn tại Nghị định này được sửa đổi, bổ sung, thay thế thì thực hiện theo văn bản mới ban hành.
```

### 3.6. `ND-129-2025`: Nghị định số 129/2025/NĐ-CP ngày 11/06/2025 quy định về phân định thẩm quyền của chính quyền địa phương 02 cấp trong lĩnh vực quản lý nhà nước của Bộ Nội vụ (hiệu lực từ 01/07/2025 đến 01/03/2027)

- **Tệp nguồn:** `02-NĐ_129-2025-NĐ-CP_2025-06-11_Phân định thẩm quyền 2 cấp Bộ Nội vụ (hết hiệu lực từ 2027-03-01)_660603.docx`
- **SHA-256 đầy đủ:** `e69d4936177fdd486cefb5521c7fa8fd7bb6fccbb99c36e375ac580724283a26`

#### `ND-129-2025:D1` (Điều 1. Phạm vi điều chỉnh)

```text
Điều 1. Phạm vi điều chỉnh
Nghị định này quy định về:
1. Phân định nhiệm vụ, quyền hạn của chính quyền địa phương 02 cấp (cấp tỉnh, cấp xã) trong lĩnh vực quản lý nhà nước của Bộ Nội vụ.
2. Trình tự, thủ tục thực hiện nhiệm vụ, quyền hạn của chính quyền địa phương cấp tỉnh, cấp xã được phân định theo quy định của Nghị định này.
```

#### `ND-129-2025:D2` (Điều 2. Nguyên tắc phân định thẩm quyền thực hiện nhiệm vụ quản lý nhà nước trong lĩnh vực nội vụ)

```text
Điều 2. Nguyên tắc phân định thẩm quyền thực hiện nhiệm vụ quản lý nhà nước trong lĩnh vực nội vụ
1. Bảo đảm phù hợp với quy định của Hiến pháp; phù hợp với các nguyên tắc, quy định về phân định thẩm quyền, phân quyền của Luật Tổ chức Chính phủ, Luật Tổ chức chính quyền địa phương.
2. Bảo đảm phân định nhiệm vụ, quyền hạn giữa các cấp chính quyền địa phương phù hợp với nhiệm vụ, quyền hạn và năng lực của cơ quan, người có thẩm quyền thực hiện nhiệm vụ, quyền hạn được phân định; không trùng lặp, chồng chéo, bỏ sót chức năng, nhiệm vụ giữa chính quyền địa phương các cấp và giữa cơ quan, tổ chức thuộc chính quyền địa phương.
3. Bảo đảm phân định rõ thẩm quyền giữa Hội đồng nhân dân, Ủy ban nhân dân, Chủ tịch Ủy ban nhân dân.
4. Bảo đảm cơ sở pháp lý cho hoạt động bình thường, liên tục, thông suốt của cơ quan, xã hội, người dân và doanh nghiệp; bảo đảm quyền con người, quyền công dân; tạo điều kiện thuận lợi cho cá nhân, tổ chức trong việc tiếp cận thông tin, thực hiện các quyền, nghĩa vụ và các thủ tục theo quy định của pháp luật.
5. Bảo đảm tính thống nhất trong tổ chức thi hành Hiến pháp và pháp luật; bảo đảm tính công khai, minh bạch, trách nhiệm giải trình và thực hiện có hiệu quả việc kiểm soát quyền lực gắn với trách nhiệm kiểm tra, thanh tra, giám sát của cơ quan nhà nước cấp trên.
6. Bảo đảm không ảnh hưởng đến việc thực hiện các điều ước quốc tế, thỏa thuận quốc tế mà nước Cộng hoà xã hội chủ nghĩa Việt Nam là thành viên.
7. Nguồn lực thực hiện nhiệm vụ phân định thẩm quyền do ngân sách nhà nước bảo đảm theo quy định.
8. Các nội dung công việc, nhiệm vụ, thẩm quyền, thủ tục khác về lĩnh vực nội vụ không quy định tại Nghị định này được tiếp tục thực hiện theo quy định của pháp luật có liên quan.
```

#### `ND-129-2025:D80` (Điều 80. Hiệu lực thi hành)

```text
Điều 80. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 7 năm 2025.
2. Nghị định này hết hiệu lực kể từ ngày 01 tháng 3 năm 2027 trừ các trường hợp sau:
a) Bộ, cơ quan ngang bộ báo cáo Chính phủ đề xuất và được Quốc hội quyết định kéo dài thời gian áp dụng toàn bộ hoặc một phần Nghị định này;
b) Luật, nghị quyết của Quốc hội, pháp lệnh, nghị quyết của Ủy ban Thường vụ Quốc hội, nghị định, nghị quyết của Chính phủ, quyết định của Thủ tướng Chính phủ có quy định về thẩm quyền, trách nhiệm quản lý nhà nước, trình tự, thủ tục quy định tại Nghị định này được thông qua hoặc ban hành kể từ ngày 01 tháng 7 năm 2025, có hiệu lực trước ngày 01 tháng 3 năm 2027 và các quy định tương ứng trong Nghị định này hết hiệu lực tại thời điểm các văn bản quy phạm pháp luật đó có hiệu lực.
3. Trong thời gian các quy định của Nghị định này có hiệu lực, nếu quy định về thẩm quyền, trách nhiệm quản lý nhà nước, trình tự, thủ tục trong Nghị định này khác với các văn bản quy phạm pháp luật có liên quan thì thực hiện theo quy định tại Nghị định này.
```

### 3.7. `ND-283-2026`: Nghị định số 283/2026/NĐ-CP ngày 15/07/2026 quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng (hiệu lực từ 10/09/2026)

- **Tệp nguồn:** `02-NĐ_283-2026-NĐ-CP_2026-07-15_Xử phạt VPHC về lao động, BHXH, người lao động làm việc ở nước ngoài_642116.docx`
- **SHA-256 đầy đủ:** `5a3245f1d8673fa2114ba2035a2b20dff735c37908779a1da62bf959b87fd664`

#### `ND-283-2026:D1` (Điều 1. Phạm vi điều chỉnh)

```text
Điều 1. Phạm vi điều chỉnh
Nghị định này quy định về hành vi vi phạm hành chính, hình thức xử phạt, mức xử phạt, biện pháp khắc phục hậu quả đối với hành vi vi phạm hành chính, thẩm quyền lập biên bản vi phạm hành chính, thẩm quyền xử phạt vi phạm hành chính, việc thi hành các hình thức xử phạt vi phạm hành chính, biện pháp khắc phục hậu quả trong các lĩnh vực sau đây:
a) Lao động, bao gồm: việc làm, tuyển dụng và quản lý lao động; điều kiện lao động và quan hệ lao động; an toàn, vệ sinh lao động; tổ chức đại diện người lao động tại cơ sở;
b) Bảo hiểm xã hội;
c) Người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng.
2. Các hành vi vi phạm hành chính khác trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng không quy định tại Nghị định này thì áp dụng theo quy định về xử phạt vi phạm hành chính trong các lĩnh vực quản lý nhà nước có liên quan.
```

#### `ND-283-2026:D2` (Điều 2. Đối tượng áp dụng)

```text
Điều 2. Đối tượng áp dụng
1. Người sử dụng lao động, người lao động và các cá nhân, tổ chức khác có hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng được quy định tại Nghị định này.
2. Người có thẩm quyền xử phạt, người có thẩm quyền lập biên bản.
3. Cơ quan, tổ chức, cá nhân khác có liên quan đến xử phạt vi phạm hành chính và thi hành các hình thức xử phạt, các biện pháp khắc phục hậu quả quy định tại Nghị định này.
```

#### `ND-283-2026:D3` (Điều 3. Hình thức xử phạt, biện pháp khắc phục hậu quả, thời hiệu xử phạt vi phạm hành chính, quy định về hành vi vi phạm hành chính đã kết thúc, hành vi vi phạm hành chính đang thực hiện)

```text
Điều 3. Hình thức xử phạt, biện pháp khắc phục hậu quả, thời hiệu xử phạt vi phạm hành chính, quy định về hành vi vi phạm hành chính đã kết thúc, hành vi vi phạm hành chính đang thực hiện
1. Tổ chức, cá nhân có hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng thì bị xử phạt theo hình thức xử phạt chính là cảnh cáo hoặc phạt tiền.
2. Căn cứ tính chất, mức độ của hành vi vi phạm, tổ chức, cá nhân có hành vi vi phạm hành chính còn bị áp dụng hình thức xử phạt bổ sung sau đây:
a) Tịch thu tang vật vi phạm hành chính;
b) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn;
c) Đình chỉ hoạt động có thời hạn;
d) Trục xuất người lao động nước ngoài làm việc tại Việt Nam.
3. Biện pháp khắc phục hậu quả
a) Biện pháp khắc phục hậu quả quy định tại điểm i khoản 1 Điều 28 của Luật Xử lý vi phạm hành chính số 15/2012/QH13 được sửa đổi, bổ sung bởi Luật số 67/2020/QH14 và Luật số 88/2025/QH15 (sau đây gọi là Luật Xử lý vi phạm hành chính);
b) Các biện pháp khác được quy định cụ thể tại Chương II, Chương III và Chương IV của Nghị định này.
4. Thời hiệu xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định như sau:
a) 01 năm đối với vi phạm hành chính về lao động, bảo hiểm xã hội;
b) 02 năm đối với vi phạm hành chính về người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng.
5. Việc xác định hành vi vi phạm hành chính đã kết thúc, hành vi vi phạm hành chính đang thực hiện để tính thời hiệu xử phạt vi phạm hành chính thực hiện theo quy định tại khoản 1 Điều 8 của Nghị định số 118/2021/NĐ-CP ngày 23 tháng 12 năm 2021 của Chính phủ quy định chi tiết một số điều và biện pháp thi hành của Luật Xử lý vi phạm hành chính được sửa đổi, bổ sung bởi Nghị định số 68/2025/NĐ-CP và Nghị định số 190/2025/NĐ-CP.
```

#### `ND-283-2026:D5` (Điều 5. Lập biên bản vi phạm hành chính đối với hành vi vi phạm quy định tại khoản 2 Điều 53 của Nghị định này)

```text
Điều 5. Lập biên bản vi phạm hành chính đối với hành vi vi phạm quy định tại khoản 2 Điều 53 của Nghị định này
1. Chủ tịch Ủy ban nhân dân, Cục trưởng Cục Quản lý lao động ngoài nước, Giám đốc Sở Nội vụ, người có thẩm quyền xử phạt của Công an nhân dân, người đứng đầu cơ quan đại diện ngoại giao, cơ quan lãnh sự, cơ quan khác được ủy quyền thực hiện chức năng lãnh sự của Việt Nam ở nước ngoài; công chức, viên chức đang thi hành công vụ, nhiệm vụ thanh tra, kiểm tra về người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng theo văn bản quy phạm pháp luật hoặc văn bản hành chính do cơ quan, người có thẩm quyền ban hành thực hiện lập biên bản vi phạm hành chính đối với hành vi tự ý ở lại nước ngoài trái pháp luật sau khi chấm dứt hợp đồng lao động hoặc hợp đồng đào tạo nghề mà không phải do bị đe dọa, ép buộc dưới bất kỳ hình thức nào và không thuộc trường hợp bị truy cứu trách nhiệm hình sự khi có một trong các căn cứ sau đây:
a) Trực tiếp phát hiện hành vi vi phạm khi đang thi hành công vụ;
b) Nhận được văn bản thông báo của cơ quan, tổ chức có thẩm quyền của nước sở tại về hành vi vi phạm của người lao động;
c) Nhận được văn bản thông báo của người sử dụng lao động ở nước ngoài về hành vi vi phạm của người lao động.
2. Trường hợp quy định tại điểm b và điểm c khoản 1 Điều này, việc lập biên bản vi phạm hành chính chỉ được thực hiện sau khi thông tin, tài liệu đã được kiểm tra, xác minh theo quy định của pháp luật.
```

#### `ND-283-2026:D6` (Điều 6. Xử lý vi phạm hành chính trên môi trường điện tử)

```text
Điều 6. Xử lý vi phạm hành chính trên môi trường điện tử
Việc xử lý vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng trên môi trường điện tử được thực hiện theo quy định tại Điều 18a của Luật Xử lý vi phạm hành chính và Chương IIIa của Nghị định số 118/2021/NĐ-CP ngày 23 tháng 12 năm 2021 của Chính phủ quy định chi tiết một số điều và biện pháp thi hành Luật Xử lý vi phạm hành chính được sửa đổi, bổ sung bởi Nghị định số 68/2025/NĐ-CP và Nghị định số 190/2025/NĐ-CP.
```

#### `ND-283-2026:D7` (Điều 7. Mức phạt tiền và nguyên tắc áp dụng đối với hành vi vi phạm hành chính nhiều lần)

```text
Điều 7. Mức phạt tiền và nguyên tắc áp dụng đối với hành vi vi phạm hành chính nhiều lần
1. Mức phạt tiền quy định đối với các hành vi vi phạm hành chính quy định tại Chương II, Chương III và Chương IV của Nghị định này là mức phạt đối với cá nhân; trừ trường hợp quy định tại: Điều 8; Điều 9; khoản 3 Điều 10; khoản 3, 4, 5, 6 Điều 19; khoản 2, 4 Điều 36; khoản 1 Điều 37; khoản 1, 5, 6, 7, 8 Điều 38; khoản 3 Điều 42; khoản 6, 11 Điều 48; Điều 49; khoản 1, 2, 3, 4, 5, 6, 7, 8 Điều 50; khoản 1, 2, 3, 4, 5, 6 Điều 52; khoản 4 Điều 53 của Nghị định này là mức phạt đối với tổ chức. Mức phạt tiền đối với tổ chức bằng 02 lần mức phạt tiền đối với cá nhân.
2. Tổ chức bị xử phạt tiền gấp 02 lần mức phạt tiền đối với cá nhân trong Nghị định này bao gồm:
a) Cơ quan nhà nước thực hiện hành vi vi phạm mà hành vi đó không thuộc nhiệm vụ quản lý nhà nước được giao;
b) Doanh nghiệp được thành lập và hoạt động theo pháp luật Việt Nam; chi nhánh, văn phòng đại diện của doanh nghiệp Việt Nam hoặc doanh nghiệp nước ngoài hoạt động tại Việt Nam;
c) Hợp tác xã, liên hiệp hợp tác xã;
d) Đơn vị sự nghiệp;
đ) Tổ chức chính trị - xã hội, tổ chức chính trị - xã hội - nghề nghiệp, tổ chức xã hội, tổ chức xã hội - nghề nghiệp, tổ chức kinh tế, đơn vị vũ trang nhân dân;
e) Văn phòng thường trú của cơ quan thông tấn, báo chí, phát thanh và truyền hình nước ngoài, văn phòng đại diện của nhà xuất bản nước ngoài hoặc tổ chức phát hành xuất bản phẩm nước ngoài tại Việt Nam;
g) Cơ quan đại diện ngoại giao, cơ quan lãnh sự nước ngoài, cơ quan đại diện các tổ chức quốc tế thuộc hệ thống Liên Hợp quốc, tổ chức quốc tế liên Chính phủ, các tổ chức khu vực, tiểu khu vực; Văn phòng đại diện của tổ chức thuộc Chính phủ nước ngoài tại Việt Nam;
h) Tổ chức phi chính phủ Việt Nam, Tổ chức phi chính phủ nước ngoài được cơ quan có thẩm quyền của Việt Nam cấp giấy đăng ký theo quy định của pháp luật Việt Nam;
i) Văn phòng đại diện hoạt động không sinh lời tại Việt Nam của tổ chức kinh tế, thương mại, tài chính, ngân hàng, bảo hiểm, khoa học - kỹ thuật, văn hóa, giáo dục, y tế, tư vấn pháp luật nước ngoài;
k) Cơ sở giáo dục, cơ sở hoạt động giáo dục nghề nghiệp, cơ sở y tế, cơ sở văn hóa - xã hội;
l) Các tổ chức khác được thành lập theo quy định của pháp luật.
3. Hộ kinh doanh, hộ gia đình có hành vi vi phạm quy định tại Nghị định này bị xử phạt như đối với cá nhân.
4. Tổ chức, cá nhân thực hiện vi phạm hành chính nhiều lần thì bị xử phạt về từng hành vi vi phạm, trừ trường hợp thực hiện từng hành vi vi phạm quy định tại khoản 1 Điều 42; các Điều 43, 44, 45, 46 của Nghị định này ở các thời điểm khác nhau mà những hành vi vi phạm này chưa bị xử lý và chưa hết thời hiệu xử lý thì chỉ bị xử phạt về một hành vi vi phạm, đồng thời áp dụng tình tiết tăng nặng vi phạm hành chính nhiều lần quy định tại điểm b khoản 1 Điều 10 của Luật Xử lý vi phạm hành chính.
HÀNH VI VI PHẠM, HÌNH THỨC XỬ PHẠT VÀ BIỆN PHÁP KHẮC PHỤC HẬU QUẢ ĐỐI VỚI HÀNH VI VI PHẠM TRONG LĨNH VỰC LAO ĐỘNG
```

#### `ND-283-2026:D15` (Điều 15. Vi phạm quy định về giao kết hợp đồng lao động)

```text
Điều 15. Vi phạm quy định về giao kết hợp đồng lao động
1. Phạt tiền đối với người sử dụng lao động khi có một trong các hành vi: giao kết hợp đồng lao động không bằng văn bản với người lao động làm công việc có thời hạn từ đủ 01 tháng trở lên; giao kết hợp đồng lao động không bằng văn bản với người được ủy quyền giao kết hợp đồng lao động cho nhóm người lao động từ đủ 18 tuổi trở lên làm công việc theo mùa vụ, công việc nhất định có thời hạn dưới 12 tháng quy định tại khoản 2 Điều 18 của Bộ luật Lao động; giao kết không đúng loại hợp đồng lao động với người lao động; giao kết hợp đồng lao động không đầy đủ các nội dung chủ yếu của hợp đồng lao động theo quy định của pháp luật theo một trong các mức sau đây:
a) Từ 2.000.000 đồng đến 5.000.000 đồng đối với vi phạm từ 01 người đến 10 người lao động;
b) Từ 5.000.000 đồng đến 10.000.000 đồng đối với vi phạm từ 11 người đến 50 người lao động;
c) Từ 10.000.000 đồng đến 15.000.000 đồng đối với vi phạm từ 51 người đến 100 người lao động;
d) Từ 15.000.000 đồng đến 20.000.000 đồng đối với vi phạm từ 101 người đến 300 người lao động;
đ) Từ 20.000.000 đồng đến 25.000.000 đồng đối với vi phạm từ 301 người lao động trở lên.
2. Phạt tiền từ 20.000.000 đồng đến 25.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây:
a) Giữ bản chính giấy tờ tùy thân, văn bằng hoặc chứng chỉ của người lao động khi giao kết hoặc thực hiện hợp đồng lao động;
b) Buộc người lao động thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động;
c) Giao kết hợp đồng lao động với người lao động từ đủ 15 tuổi đến dưới 18 tuổi mà không có sự đồng ý bằng văn bản của người đại diện theo pháp luật của người đó.
3. Biện pháp khắc phục hậu quả
a) Buộc người sử dụng lao động giao kết hợp đồng lao động bằng văn bản với người lao động khi có hành vi giao kết hợp đồng lao động không bằng văn bản với người lao động làm công việc có thời hạn từ đủ 01 tháng trở lên quy định tại khoản 1 Điều này;
b) Buộc người sử dụng lao động giao kết hợp đồng lao động bằng văn bản với người được ủy quyền giao kết hợp đồng lao động cho nhóm người lao động làm công việc theo mùa vụ, công việc nhất định có thời hạn dưới 12 tháng khi có hành vi không giao kết hợp đồng lao động bằng văn bản với người được ủy quyền giao kết hợp đồng lao động cho nhóm người lao động từ đủ 18 tuổi trở lên làm công việc theo mùa vụ, công việc nhất định có thời hạn dưới 12 tháng quy định tại khoản 2 Điều 18 của Bộ luật Lao động được quy định tại khoản 1 Điều này;
c) Buộc người sử dụng lao động giao kết đúng loại hợp đồng với người lao động đối với hành vi giao kết không đúng loại hợp đồng lao động với người lao động quy định tại khoản 1 Điều này;
d) Buộc người sử dụng lao động trả lại bản chính giấy tờ tùy thân; văn bằng; chứng chỉ đã giữ của người lao động đối với hành vi vi phạm quy định tại điểm a khoản 2 Điều này;
đ) Buộc người sử dụng lao động trả lại số tiền hoặc tài sản đã giữ của người lao động cộng với khoản tiền lãi của số tiền đã giữ của người lao động tính theo mức lãi suất tiền gửi không kỳ hạn cao nhất của các ngân hàng thương mại nhà nước công bố tại thời điểm xử phạt đối với hành vi vi phạm quy định tại điểm b khoản 2 Điều này.
```

#### `ND-283-2026:D16` (Điều 16. Vi phạm quy định về thử việc)

```text
Điều 16. Vi phạm quy định về thử việc
1. Phạt tiền từ 500.000 đồng đến 1.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây:
a) Thử việc đối với người lao động làm việc theo hợp đồng lao động có thời hạn dưới 01 tháng;
b) Không thông báo kết quả thử việc cho người lao động khi thời gian thử việc kết thúc.
2. Phạt tiền từ 2.000.000 đồng đến 5.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây:
a) Yêu cầu người lao động thử việc quá 01 lần đối với một công việc;
b) Thử việc quá thời gian thỏa thuận hoặc vượt quá điều kiện quy định tại Điều 25 của Bộ luật Lao động;
c) Trả lương thử việc thấp hơn thỏa thuận hoặc thấp hơn 85% mức lương của công việc đó;
d) Không giao kết hợp đồng lao động khi thử việc đạt yêu cầu đối với trường hợp hai bên có giao kết hợp đồng thử việc.
3. Biện pháp khắc phục hậu quả
a) Buộc người sử dụng lao động trả đủ tiền lương của công việc đó cho người lao động khi có hành vi vi phạm quy định tại điểm a khoản 1, điểm a, b, c khoản 2 Điều này;
b) Buộc người sử dụng lao động giao kết hợp đồng lao động với người lao động khi có hành vi vi phạm quy định tại điểm d khoản 2 Điều này.
```

#### `ND-283-2026:D18` (Điều 18. Vi phạm quy định về sửa đổi, bổ sung, chấm dứt hợp đồng lao động)

```text
Điều 18. Vi phạm quy định về sửa đổi, bổ sung, chấm dứt hợp đồng lao động
1. Phạt tiền từ 1.000.000 đồng đến 3.000.000 đồng đối với người sử dụng lao động có hành vi không thông báo bằng văn bản cho người lao động về việc chấm dứt hợp đồng lao động khi hợp đồng lao động chấm dứt theo quy định của Bộ luật Lao động, trừ trường hợp quy định tại các khoản 4, 5, 6, 7 và 8 Điều 34 của Bộ luật Lao động.
2. Phạt tiền đối với người sử dụng lao động có một trong các hành vi: Sửa đổi thời hạn của hợp đồng bằng phụ lục hợp đồng lao động; không thực hiện đúng quy định về thời hạn thanh toán các khoản về quyền lợi của người lao động khi chấm dứt hợp đồng lao động; không trả hoặc trả không đủ tiền trợ cấp thôi việc cho người lao động theo quy định của pháp luật; không trả hoặc trả không đủ tiền trợ cấp mất việc làm cho người lao động theo quy định của pháp luật; không trả hoặc trả không đủ tiền cho người lao động theo quy định của pháp luật khi đơn phương chấm dứt hợp đồng lao động trái pháp luật; không hoàn thành thủ tục xác nhận thời gian đóng bảo hiểm xã hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính giấy tờ khác đã giữ của người lao động sau khi chấm dứt hợp đồng lao động theo quy định của pháp luật; không cung cấp bản sao các tài liệu liên quan đến quá trình làm việc của người lao động nếu người lao động có yêu cầu sau khi chấm dứt hợp đồng lao động theo một trong các mức sau đây:
a) Từ 1.000.000 đồng đến 2.000.000 đồng đối với vi phạm từ 01 người đến 10 người lao động;
b) Từ 2.000.000 đồng đến 5.000.000 đồng đối với vi phạm từ 11 người đến 50 người lao động;
c) Từ 5.000.000 đồng đến 10.000.000 đồng đối với vi phạm từ 51 người đến 100 người lao động;
d) Từ 10.000.000 đồng đến 15.000.000 đồng đối với vi phạm từ 101 người đến 300 người lao động;
đ) Từ 15.000.000 đồng đến 20.000.000 đồng đối với vi phạm từ 301 người lao động trở lên.
3. Phạt tiền từ 5.000.000 đồng đến 10.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây:
a) Cho thôi việc đối với người lao động trong trường hợp thay đổi cơ cấu, công nghệ hoặc vì lý do kinh tế theo một trong các trường hợp sau: không trao đổi ý kiến trước với tổ chức đại diện người lao động tại cơ sở đối với nơi có tổ chức đại diện người lao động tại cơ sở mà người lao động là thành viên; không thông báo trước 30 ngày cho Ủy ban nhân dân cấp tỉnh hoặc người lao động;
b) Trong trường hợp thay đổi cơ cấu, công nghệ hoặc vì lý do kinh tế; khi chia, tách, hợp nhất, sáp nhập; bán, cho thuê, chuyển đổi loại hình doanh nghiệp; chuyển nhượng quyền sở hữu, quyền sử dụng tài sản của doanh nghiệp, hợp tác xã mà người sử dụng lao động có một trong các hành vi: không lập phương án sử dụng lao động; lập phương án sử dụng lao động nhưng không đầy đủ các nội dung chủ yếu theo quy định của pháp luật hoặc không trao đổi ý kiến với tổ chức đại diện người lao động tại cơ sở đối với nơi có tổ chức đại diện người lao động tại cơ sở khi xây dựng phương án sử dụng lao động;
c) Sử dụng quy chế đánh giá mức độ hoàn thành công việc nhưng không tham khảo ý kiến tổ chức đại diện người lao động tại cơ sở đối với nơi có tổ chức đại diện người lao động tại cơ sở.
4. Biện pháp khắc phục hậu quả
a) Buộc người sử dụng lao động trả đủ tiền trợ cấp thôi việc hoặc trợ cấp mất việc làm cho người lao động cộng với khoản tiền lãi của số tiền chưa trả tính theo mức lãi suất tiền gửi không kỳ hạn cao nhất của các ngân hàng thương mại nhà nước công bố tại thời điểm xử phạt đối với hành vi không trả hoặc trả không đủ tiền trợ cấp thôi việc hoặc trợ cấp mất việc làm cho người lao động quy định tại khoản 2 Điều này;
b) Buộc người sử dụng lao động hoàn thành thủ tục xác nhận và trả lại những giấy tờ khác đã giữ của người lao động cho người lao động đối với hành vi không hoàn thành thủ tục xác nhận thời gian đóng bảo hiểm xã hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính giấy khác đã giữ của người lao động sau khi chấm dứt hợp đồng lao động theo quy định của pháp luật quy định tại khoản 2 Điều này;
c) Buộc người sử dụng lao động trả cho người lao động một khoản tiền tương ứng với tiền lương theo hợp đồng lao động của những ngày không báo trước khi có hành vi vi phạm về thời hạn báo trước quy định tại điểm a khoản 3 Điều này.
```

#### `ND-283-2026:D23` (Điều 23. Vi phạm quy định về tiền lương)

```text
Điều 23. Vi phạm quy định về tiền lương
1. Phạt tiền từ 5.000.000 đồng đến 10.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây:
a) Không công bố công khai tại nơi làm việc trước khi thực hiện: thang lương, bảng lương; mức lao động; quy chế thưởng;
b) Không xây dựng thang lương, bảng lương hoặc định mức lao động; không áp dụng thử mức lao động trước khi ban hành chính thức;
c) Không tham khảo ý kiến của tổ chức đại diện người lao động tại cơ sở đối với nơi có tổ chức đại diện người lao động tại cơ sở khi xây dựng thang lương, bảng lương; định mức lao động; quy chế thưởng;
d) Không thông báo bảng kê trả lương hoặc có thông báo bảng kê trả lương cho người lao động nhưng không đúng theo quy định;
đ) Không trả lương bình đẳng hoặc phân biệt giới tính đối với người lao động làm công việc có giá trị như nhau.
2. Phạt tiền đối với người sử dụng lao động có một trong các hành vi: trả lương không đúng hạn theo quy định của pháp luật; không trả hoặc trả không đủ tiền lương cho người lao động theo thỏa thuận trong hợp đồng lao động; không trả hoặc trả không đủ tiền lương làm thêm giờ; không trả hoặc trả không đủ tiền lương làm việc vào ban đêm; không trả hoặc trả không đủ tiền lương ngừng việc cho người lao động theo quy định của pháp luật; hạn chế hoặc can thiệp vào quyền tự quyết chi tiêu lương của người lao động; ép buộc người lao động chi tiêu lương vào việc mua hàng hóa, sử dụng dịch vụ của người sử dụng lao động hoặc của đơn vị khác mà người sử dụng lao động chỉ định; khấu trừ tiền lương của người lao động không đúng quy định của pháp luật; không trả hoặc trả không đủ tiền lương theo quy định cho người lao động khi tạm thời chuyển người lao động sang làm công việc khác so với hợp đồng lao động hoặc trong thời gian đình công; không trả hoặc trả không đủ tiền lương của người lao động trong những ngày chưa nghỉ hằng năm hoặc chưa nghỉ hết số ngày nghỉ hằng năm khi người lao động thôi việc, bị mất việc làm; không tạm ứng hoặc tạm ứng không đủ tiền lương cho người lao động trong thời gian bị tạm đình chỉ công việc theo quy định của pháp luật; không trả đủ tiền lương cho người lao động cho thời gian bị tạm đình chỉ công việc trong trường hợp người lao động không bị xử lý kỷ luật lao động theo một trong các mức sau đây:
a) Từ 5.000.000 đồng đến 10.000.000 đồng đối với vi phạm từ 01 người đến 10 người lao động;
b) Từ 10.000.000 đồng đến 20.000.000 đồng đối với vi phạm từ 11 người đến 50 người lao động;
c) Từ 20.000.000 đồng đến 30.000.000 đồng đối với vi phạm từ 51 người đến 100 người lao động;
d) Từ 30.000.000 đồng đến 40.000.000 đồng đối với vi phạm từ 101 người đến 300 người lao động;
đ) Từ 40.000.000 đồng đến 50.000.000 đồng đối với vi phạm từ 301 người lao động trở lên.
3. Phạt tiền đối với người sử dụng lao động khi có hành vi trả lương cho người lao động thấp hơn mức lương tối thiểu do Chính phủ quy định theo các mức sau đây:
a) Từ 20.000.000 đồng đến 30.000.000 đồng đối với vi phạm từ 01 người đến 10 người lao động;
b) Từ 30.000.000 đồng đến 50.000.000 đồng đối với vi phạm từ 11 người đến 50 người lao động;
c) Từ 50.000.000 đồng đến 75.000.000 đồng đối với vi phạm từ 51 người lao động trở lên.
4. Phạt tiền đối với người sử dụng lao động khi có hành vi không trả hoặc trả không đủ cùng lúc với kỳ trả lương một khoản tiền cho người lao động tương đương với mức người sử dụng lao động đóng bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp cho người lao động không thuộc đối tượng tham gia bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp theo quy định của pháp luật theo một trong các mức sau đây:
a) Từ 3.000.000 đồng đến 5.000.000 đồng đối với vi phạm từ 01 người đến 10 người lao động;
b) Từ 5.000.000 đồng đến 8.000.000 đồng đối với vi phạm từ 11 người đến 50 người lao động;
c) Từ 8.000.000 đồng đến 12.000.000 đồng đối với vi phạm từ 51 người đến 100 người lao động;
d) Từ 12.000.000 đồng đến 15.000.000 đồng đối với vi phạm từ 101 người đến 300 người lao động;
đ) Từ 15.000.000 đồng đến 20.000.000 đồng đối với vi phạm từ 301 người lao động trở lên.
5. Biện pháp khắc phục hậu quả
a) Buộc người sử dụng lao động trả đủ tiền lương cộng với khoản tiền lãi của số tiền lương chậm trả, trả thiếu cho người lao động tính theo mức lãi suất tiền gửi không kỳ hạn cao nhất của các ngân hàng thương mại nhà nước công bố tại thời điểm xử phạt đối với hành vi vi phạm quy định tại khoản 2, khoản 3 Điều này;
b) Buộc người sử dụng lao động trả đủ khoản tiền tương đương với mức đóng bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp cộng với khoản tiền lãi của số tiền đó tính theo mức lãi suất tiền gửi không kỳ hạn cao nhất của các ngân hàng thương mại nhà nước công bố tại thời điểm xử phạt cho người lao động đối với hành vi vi phạm quy định tại khoản 4 Điều này.
```

#### `ND-283-2026:D25` (Điều 25. Vi phạm quy định về kỷ luật lao động, trách nhiệm vật chất)

```text
Điều 25. Vi phạm quy định về kỷ luật lao động, trách nhiệm vật chất
1. Phạt tiền từ 1.000.000 đồng đến 3.000.000 đồng đối với người sử dụng lao động không thông báo nội quy lao động đến toàn bộ người lao động hoặc không niêm yết những nội dung chính của nội quy lao động ở những nơi cần thiết tại nơi làm việc.
2. Phạt tiền từ 5.000.000 đồng đến 10.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây:
a) Không có nội quy lao động bằng văn bản khi sử dụng từ 10 lao động trở lên;
b) Không đăng ký nội quy lao động theo quy định của pháp luật;
c) Không tham khảo ý kiến của tổ chức đại diện người lao động tại cơ sở đối với nơi có tổ chức đại diện người lao động tại cơ sở trước khi ban hành hoặc sửa đổi, bổ sung nội quy lao động;
d) Sử dụng nội quy lao động chưa có hiệu lực hoặc đã hết hiệu lực;
đ) Xử lý kỷ luật lao động, bồi thường thiệt hại không đúng trình tự; thủ tục; thời hiệu theo quy định của pháp luật;
e) Tạm đình chỉ công việc quá thời hạn theo quy định của pháp luật;
g) Trước khi đình chỉ công việc của người lao động, người sử dụng lao động không tham khảo ý kiến của tổ chức đại diện người lao động tại cơ sở mà người lao động đang bị xem xét tạm đình chỉ công việc làm thành viên.
3. Phạt tiền từ 20.000.000 đồng đến 40.000.000 đồng đối với người sử dụng lao động khi có một trong các hành vi sau đây:
a) Xâm phạm sức khỏe, tính mạng của người lao động khi xử lý kỷ luật lao động nhưng chưa đến mức truy cứu trách nhiệm hình sự;
b) Xâm phạm danh dự, uy tín hoặc nhân phẩm của người lao động khi xử lý kỷ luật lao động mà không truy cứu trách nhiệm hình sự;
c) Dùng hình thức phạt tiền hoặc cắt lương thay việc xử lý kỷ luật lao động;
d) Xử lý kỷ luật lao động đối với người lao động có hành vi vi phạm không được quy định trong nội quy lao động hoặc không thỏa thuận trong hợp đồng lao động đã giao kết hoặc pháp luật về lao động không quy định;
đ) Áp dụng nhiều hình thức kỷ luật lao động đối với một hành vi vi phạm kỷ luật lao động;
e) Xử lý kỷ luật lao động đối với người lao động đang trong thời gian: nghỉ ốm đau; nghỉ điều dưỡng; nghỉ việc được sự đồng ý của người sử dụng lao động; đang bị tạm giữ; đang bị tạm giam; đang chờ kết quả của cơ quan có thẩm quyền điều tra, xác minh và kết luận đối với hành vi vi phạm được quy định tại khoản 1 và khoản 2 Điều 125 của Bộ luật Lao động.
4. Biện pháp khắc phục hậu quả
a) Buộc người sử dụng lao động nhận người lao động trở lại làm việc và trả đủ tiền lương theo hợp đồng lao động cho người lao động tương ứng với những ngày nghỉ việc khi người sử dụng lao động áp dụng hình thức xử lý kỷ luật sa thải thuộc hành vi vi phạm quy định tại điểm đ khoản 2, điểm d khoản 3 Điều này;
b) Buộc người sử dụng lao động trả đủ tiền lương những ngày tạm đình chỉ công việc đối với người lao động khi có hành vi quy định tại điểm e, g khoản 2 Điều này;
c) Buộc người sử dụng lao động xin lỗi công khai đối với người lao động và trả toàn bộ chi phí điều trị, tiền lương cho người lao động trong thời gian điều trị nếu việc xâm phạm gây tổn thương về thân thể người lao động đến mức phải điều trị tại cơ sở y tế khi vi phạm quy định tại điểm a khoản 3 Điều này;
d) Buộc người sử dụng lao động trả lại khoản tiền đã thu hoặc trả đủ tiền lương cho người lao động đối với hành vi vi phạm quy định tại điểm c khoản 3 Điều này.
```

#### `ND-283-2026:D54` (Điều 54. Thẩm quyền lập biên bản vi phạm hành chính)

```text
Điều 54. Thẩm quyền lập biên bản vi phạm hành chính
Những người sau đây đang thi hành công vụ, nhiệm vụ có thẩm quyền lập biên bản vi phạm hành chính:
1. Người có thẩm quyền xử phạt vi phạm hành chính quy định tại các Điều 55, 56, 57, 58, 59, 60, 61 và Điều 62 của Nghị định này.
2. Công chức, viên chức Sở Nội vụ lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại Chương II, Chương III và Chương IV của Nghị định này.
3. Công chức làm công tác văn hóa - xã hội lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại Chương II, Chương III và Chương IV của Nghị định này theo chức năng, nhiệm vụ được giao.
4. Công chức, viên chức các đơn vị thuộc Bộ Nội vụ có chức năng quản lý nhà nước, kiểm tra chuyên ngành về lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại Nghị định này trong phạm vi kiểm tra.
5. Công chức, viên chức Bộ Tài chính, Bảo hiểm xã hội cấp tỉnh, Bảo hiểm xã hội Việt Nam lập biên bản vi phạm hành chính đối với các hành vi vi phạm về bảo hiểm xã hội, đóng bảo hiểm thất nghiệp quy định tại Chương III của Nghị định này theo chức năng, nhiệm vụ được giao.
6. Công chức, viên chức Bộ Ngoại giao lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại Điều 14 của Nghị định này theo chức năng, nhiệm vụ được giao.
7. Công chức, viên chức thuộc lực lượng Công an nhân dân lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại điểm c khoản 2 Điều 8; điểm đ khoản 3 Điều 9; điểm a, b, c khoản 4 Điều 10; điểm d khoản 1, khoản 3 Điều 11; khoản 3, khoản 4 Điều 13; khoản 3 Điều 17; điểm a, b khoản 3 Điều 25; khoản 4 Điều 28; Điều 29; điểm đ khoản 3 Điều 32; điểm đ khoản 1 Điều 37; khoản 5, khoản 6 Điều 37; khoản 2 Điều 38; điểm a khoản 3 Điều 39; Điều 44; Điều 46; điểm a khoản 1, khoản 2 Điều 47; điểm b khoản 1 Điều 48; các điểm a, c, d khoản 4 Điều 48; điểm b khoản 6 Điều 48; các điểm a, b, e khoản 1 Điều 49; điểm a khoản 6 Điều 49; điểm a khoản 8 Điều 49; các điểm a, b, c, d, e, g, h khoản 9 Điều 49; khoản 8 Điều 50; khoản 1, các điểm a, b, c khoản 7 Điều 51; các điểm a, c khoản 6 Điều 52 và Điều 53 của Nghị định này theo chức năng, nhiệm vụ, quyền hạn được giao thuộc lĩnh vực, địa bàn mình quản lý.
8. Công chức, viên chức thuộc lực lượng Cảnh sát biển lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại Chương II của Nghị định này theo chức năng, nhiệm vụ, quyền hạn được giao thuộc lĩnh vực, địa bàn trên vùng biển được giao.
9. Công chức, viên chức thuộc lực lượng Bộ đội Biên phòng lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại điểm a khoản 9 Điều 49; khoản 8 Điều 50; điểm a khoản 7 Điều 51; điểm a khoản 6 Điều 52 của Nghị định này trong phạm vi, lĩnh vực quản lý, phù hợp chức năng, nhiệm vụ, quyền hạn, địa bàn được giao.
10. Viên chức ngoại giao, viên chức lãnh sự tại cơ quan đại diện ngoại giao, cơ quan lãnh sự, cơ quan khác được ủy quyền thực hiện chức năng lãnh sự của nước Cộng hòa xã hội chủ nghĩa Việt Nam ở nước ngoài lập biên bản vi phạm hành chính đối với các hành vi vi phạm quy định tại điểm c khoản 9 Điều 49; điểm c khoản 8 Điều 50; điểm c khoản 7 Điều 51; điểm c khoản 6 Điều 52; khoản 2 Điều 53; điểm c khoản 3 Điều 53 của Nghị định này.
11. Trưởng đoàn thanh tra, Thanh tra viên là thành viên Đoàn thanh tra lập biên bản vi phạm hành chính đối với hành vi vi phạm quy định tại Nghị định này trong phạm vi thanh tra.
```

#### `ND-283-2026:D55` (Điều 55. Thẩm quyền xử phạt của Chủ tịch Ủy ban nhân dân)

```text
Điều 55. Thẩm quyền xử phạt của Chủ tịch Ủy ban nhân dân
1. Chủ tịch Ủy ban nhân dân xã, phường, đặc khu (sau đây gọi chung là cấp xã) có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 37.500.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội;
c) Phạt tiền đến 50.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng;
d) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
đ) Tịch thu tang vật vi phạm hành chính;
e) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
2. Chủ tịch Ủy ban nhân dân tỉnh, thành phố (sau đây gọi chung là cấp tỉnh) có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 75.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội;
c) Phạt tiền đến 100.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng;
d) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
đ) Tịch thu tang vật vi phạm hành chính;
e) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
```

#### `ND-283-2026:D59` (Điều 59. Thẩm quyền xử phạt của Cảnh sát biển)

```text
Điều 59. Thẩm quyền xử phạt của Cảnh sát biển
1. Cảnh sát viên Cảnh sát biển đang thi hành công vụ có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 3.750.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tịch thu tang vật vi phạm hành chính có giá trị không vượt quá 02 lần mức tiền phạt được quy định tại điểm b khoản này.
2. Tổ trưởng Tổ nghiệp vụ Cảnh sát biển có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 7.500.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tịch thu tang vật vi phạm hành chính có giá trị không vượt quá 02 lần mức tiền phạt được quy định tại điểm b khoản này.
3. Đội trưởng Đội nghiệp vụ Cảnh sát biển, Trạm trưởng Trạm Cảnh sát biển có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 15.000.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tịch thu tang vật vi phạm hành chính có giá trị không vượt quá 02 lần mức tiền phạt được quy định tại điểm b khoản này.
4. Hải đội trưởng Hải đội Cảnh sát biển có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 22.500.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tịch thu tang vật vi phạm hành chính có giá trị không vượt quá 02 lần mức tiền phạt được quy định tại điểm b khoản này;
d) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
5. Hải đoàn trưởng Hải đoàn Cảnh sát biển; Đoàn trưởng Đoàn trinh sát, Đoàn trưởng Đoàn đặc nhiệm phòng chống tội phạm ma túy thuộc Cảnh sát biển Việt Nam có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 37.500.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
d) Tịch thu tang vật vi phạm hành chính;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
6. Tư lệnh Vùng Cảnh sát biển, Cục trưởng Cục Nghiệp vụ và Pháp luật thuộc Cảnh sát biển Việt Nam có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 60.000.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn;
d) Tịch thu tang vật vi phạm hành chính;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
7. Tư lệnh Cảnh sát biển Việt Nam có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 75.000.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
d) Tịch thu tang vật vi phạm hành chính;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
```

#### `ND-283-2026:D61` (Điều 61. Thẩm quyền xử phạt của Thủ trưởng cơ quan thực hiện nhiệm vụ quản lý nhà nước theo chuyên ngành, lĩnh vực và một số chức danh khác)

```text
Điều 61. Thẩm quyền xử phạt của Thủ trưởng cơ quan thực hiện nhiệm vụ quản lý nhà nước theo chuyên ngành, lĩnh vực và một số chức danh khác
1. Giám đốc Sở Nội vụ có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 60.000.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội; đến 80.000.000 đồng đối với hành vi vi phạm trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng;
c) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
d) Tịch thu tang vật vi phạm hành chính;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
2. Cục trưởng Cục Việc làm, Cục trưởng Cục Tiền lương và Bảo hiểm xã hội có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 75.000.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
d) Tịch thu tang vật vi phạm hành chính;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
3. Trưởng đoàn kiểm tra do Bộ trưởng Bộ Nội vụ thành lập, Trưởng đoàn kiểm tra do Bộ trưởng Bộ Tài chính thành lập, Trưởng đoàn kiểm tra do Bộ trưởng Bộ Ngoại giao thành lập có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 75.000.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội; đến 100.000.000 đồng đối với hành vi vi phạm trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng;
c) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
d) Tịch thu tang vật vi phạm hành chính;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
4. Trưởng đoàn kiểm tra do Cục trưởng Cục Việc làm thành lập, Trưởng đoàn kiểm tra do Cục trưởng Cục Tiền lương và Bảo hiểm xã hội thành lập có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 60.000.000 đồng đối với hành vi vi phạm trong lĩnh vực lao động, bảo hiểm xã hội;
c) Tước quyền sử dụng chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;
d) Tịch thu tang vật vi phạm hành chính;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.
```

#### `ND-283-2026:D63` (Điều 63. Nguyên tắc xác định và phân định thẩm quyền xử phạt)

```text
Điều 63. Nguyên tắc xác định và phân định thẩm quyền xử phạt
1. Thẩm quyền xử phạt vi phạm hành chính của những người có thẩm quyền quy định tại các Điều 55, 56, 57, 58, 59, 60, 61 và Điều 62 của Nghị định này là thẩm quyền áp dụng đối với một hành vi vi phạm hành chính của cá nhân. Trong trường hợp phạt tiền, thẩm quyền xử phạt đối với tổ chức gấp 02 lần thẩm quyền xử phạt đối với cá nhân.
2. Chủ tịch Ủy ban nhân dân các cấp có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại Chương II, Chương III và Chương IV của Nghị định này theo thẩm quyền quy định tại Điều 55 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
3. Cục trưởng Cục Quản lý lao động ngoài nước và Trưởng đoàn kiểm tra do Cục trưởng Cục quản lý lao động ngoài nước thành lập có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại Chương IV của Nghị định này theo thẩm quyền quy định tại Điều 56 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
4. Giám đốc Bảo hiểm xã hội cấp tỉnh, Giám đốc Bảo hiểm xã hội Việt Nam và Trưởng đoàn kiểm tra chuyên ngành do Bảo hiểm xã hội Việt Nam thành lập có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính về bảo hiểm xã hội, đóng bảo hiểm thất nghiệp quy định tại Chương III của Nghị định này theo thẩm quyền quy định tại Điều 57 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
5. Người có thẩm quyền xử phạt của Công an nhân dân có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại điểm c khoản 2 Điều 8; điểm đ khoản 3 Điều 9; điểm a, b, c khoản 4 Điều 10; điểm d khoản 1, khoản 3 Điều 11; khoản 3, khoản 4 Điều 13; khoản 3 Điều 17; điểm a, b khoản 3 Điều 25; khoản 4 Điều 28; Điều 29; điểm đ khoản 3 Điều 32; điểm đ khoản 1 Điều 37; khoản 5, khoản 6 Điều 37; khoản 2 Điều 38; điểm a khoản 3 Điều 39; Điều 44; Điều 46; điểm a khoản 1, khoản 2 Điều 47; điểm b khoản 1 Điều 48; các điểm a, c, d khoản 4 Điều 48; điểm b khoản 6 Điều 48; các điểm a, b, e khoản 1 Điều 49; điểm a khoản 6 Điều 49; điểm a khoản 8 Điều 49; các điểm a, b, c, d, e, g, h khoản 9 Điều 49; khoản 8 Điều 50; khoản 1, các điểm a, b, c khoản 7 Điều 51; các điểm a, c khoản 6 Điều 52 và Điều 53 của Nghị định này theo thẩm quyền quy định tại Điều 58 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao thuộc lĩnh vực, địa bàn mình quản lý.
6. Người có thẩm quyền xử phạt của Cảnh sát biển có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại Chương II của Nghị định này theo thẩm quyền quy định tại Điều 59 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao thuộc lĩnh vực, địa bàn trên vùng biển được giao.
7. Người có thẩm quyền xử phạt của Bộ đội Biên phòng có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại điểm a khoản 9 Điều 49; khoản 8 Điều 50; điểm a khoản 7 Điều 51; điểm a khoản 6 Điều 52 của Nghị định này theo thẩm quyền quy định tại Điều 60 của Nghị định này trong phạm vi, lĩnh vực quản lý, phù hợp chức năng, nhiệm vụ, quyền hạn, địa bàn được giao.
8. Giám đốc Sở Nội vụ có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại Chương II, Chương III, Chương IV của Nghị định này theo thẩm quyền quy định tại khoản 1 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
9. Cục trưởng Cục Việc làm có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính về việc làm, an toàn lao động, bảo hiểm thất nghiệp, thời giờ làm việc, thời giờ nghỉ ngơi tại các mục 1, 3 chương II; khoản 2 Điều 18; các điểm c, d, đ, e khoản 3 Điều 19; khoản 5 Điều 19; các Điều 20, 24, 26, 27, 28, 45, 46, 47 và Điều 48 của Nghị định này theo thẩm quyền quy định tại khoản 2 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
10. Trưởng đoàn kiểm tra do Cục trưởng Cục Việc làm thành lập có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính về việc làm, an toàn lao động, bảo hiểm thất nghiệp, thời giờ làm việc, thời giờ nghỉ ngơi quy định tại các mục 1, 3 chương II; khoản 2 Điều 18; các điểm c, d, đ, e khoản 3 Điều 19; khoản 5 Điều 19; các Điều 20, 24, 26, 27, 28, 45, 46, 47 và Điều 48 của Nghị định này theo thẩm quyền quy định tại khoản 4 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
11. Cục trưởng Cục Tiền lương và Bảo hiểm xã hội có thẩm quyền xử phạt vi phạm hành chính và áp dụng biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính về lao động, tiền lương, bảo hiểm xã hội quy định tại các mục 2, 4 Chương II và Chương III của Nghị định này theo thẩm quyền quy định tại khoản 2 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
12. Trưởng đoàn kiểm tra do Cục trưởng Cục Tiền lương và Bảo hiểm xã hội thành lập có thẩm quyền xử phạt vi phạm hành chính và áp dụng biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính về lao động, tiền lương, bảo hiểm xã hội quy định tại các mục 2, 4 Chương II và Chương III của Nghị định này theo thẩm quyền quy định tại khoản 4 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
13. Trưởng đoàn kiểm tra do Bộ trưởng Bộ Nội vụ thành lập có thẩm quyền xử phạt vi phạm hành chính và áp dụng biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại Chương II, Chương III và Chương IV của Nghị định này theo thẩm quyền quy định tại khoản 3 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
14. Trưởng đoàn kiểm tra do Bộ trưởng Bộ Tài chính thành lập có thẩm quyền xử phạt vi phạm hành chính và áp dụng biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính về bảo hiểm xã hội, đóng bảo hiểm thất nghiệp quy định tại Chương III của Nghị định này theo thẩm quyền quy định tại khoản 3 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
15. Trưởng đoàn kiểm tra do Bộ trưởng Bộ Ngoại giao thành lập có thẩm quyền xử phạt vi phạm hành chính và áp dụng biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính trong lĩnh vực lao động quy định tại Điều 14 của Nghị định này theo thẩm quyền quy định tại khoản 3 Điều 61 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
16. Người đứng đầu cơ quan đại diện ngoại giao, cơ quan lãnh sự, cơ quan khác được ủy quyền thực hiện chức năng lãnh sự của nước Cộng hòa xã hội chủ nghĩa Việt Nam ở nước ngoài có thẩm quyền xử phạt vi phạm hành chính và áp dụng các biện pháp khắc phục hậu quả đối với các hành vi vi phạm hành chính quy định tại điểm c khoản 9 Điều 49; điểm c khoản 8 Điều 50; điểm c khoản 7 Điều 51; điểm c khoản 6 Điều 52; khoản 2 Điều 53; điểm c khoản 3 Điều 53 của Nghị định này theo thẩm quyền quy định tại Điều 62 của Nghị định này và chức năng, nhiệm vụ, quyền hạn được giao.
```

#### `ND-283-2026:D66` (Điều 66. Hiệu lực thi hành)

```text
Điều 66. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 10 tháng 9 năm 2026.
2. Quy định về thẩm quyền xử phạt vi phạm hành chính của Cục trưởng Cục tiền lương và Bảo hiểm xã hội tại khoản 2 Điều 61 và khoản 11 Điều 63 của Nghị định này có hiệu lực thi hành kể từ ngày Nghị định sửa đổi, bổ sung một số điều của Nghị định số 189/2025/NĐ-CP ngày 01 tháng 7 năm 2025 của Chính phủ quy định chi tiết Luật Xử lý vi phạm hành chính về thẩm quyền xử phạt vi phạm hành chính có hiệu lực thi hành.
3. Quy định tại các điểm e, g, h khoản 2 Điều 7 và Điều 14 của Nghị định này có hiệu lực thi hành kể từ ngày Nghị định quy định về tuyển dụng, quản lý người lao động Việt Nam làm việc cho tổ chức, cá nhân nước ngoài tại Việt Nam (sửa đổi, bổ sung Nghị định số 152/2020/NĐ-CP ngày 30 tháng 12 năm 2020 quy định về người lao động Việt Nam làm việc cho tổ chức, cá nhân nước ngoài tại Việt Nam được sửa đổi, bổ sung bởi Nghị định số 70/2023/NĐ-CP) có hiệu lực thi hành.
4. Nghị định số 12/2022/NĐ-CP ngày 17 tháng 01 năm 2022 của Chính phủ quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng hết hiệu lực thi hành kể từ ngày Nghị định này có hiệu lực thi hành.
```

#### `ND-283-2026:D67` (Điều 67. Điều khoản chuyển tiếp)

```text
Điều 67. Điều khoản chuyển tiếp
1. Đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng xảy ra và kết thúc trước thời điểm Nghị định này có hiệu lực mà bị phát hiện hoặc đang xem xét, giải quyết khi Nghị định này đã có hiệu lực thì áp dụng Nghị định của Chính phủ về xử phạt vi phạm hành chính và các văn bản quy phạm pháp luật có liên quan có hiệu lực tại thời điểm thực hiện hành vi vi phạm để xử lý.
2. Đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng xảy ra trước thời điểm Nghị định này có hiệu lực nhưng vẫn đang diễn ra khi Nghị định này đã có hiệu lực thì áp dụng quy định của Nghị định này để xử lý.
3. Đối với quyết định xử phạt vi phạm hành chính đã được ban hành hoặc đã được thi hành xong trước thời điểm Nghị định này có hiệu lực thi hành, mà cá nhân, tổ chức bị xử phạt vi phạm hành chính còn khiếu nại thì áp dụng quy định của Luật Xử lý vi phạm hành chính, Nghị định của Chính phủ về xử phạt vi phạm hành chính và các văn bản quy phạm pháp luật có liên quan có hiệu lực tại thời điểm ban hành quyết định xử phạt vi phạm hành chính để xử lý.
```

### 3.8. `ND-293-2025`: Nghị định số 293/2025/NĐ-CP ngày 10/11/2025 quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động (hiệu lực từ 01/01/2026 đến hết 31/12/2026)

- **Tệp nguồn:** `02-NĐ_293-2025-NĐ-CP_2025-11-10_Mức lương tối thiểu người lao động (hết hiệu lực từ 2027-01-01)_665866.docx`
- **SHA-256 đầy đủ:** `d7e95b0a04d5323c6e3980a5b931f2bfe4cc14c3857da1697d93c79727822d2a`

#### `ND-293-2025:D1` (Điều 1. Phạm vi điều chỉnh)

```text
Điều 1. Phạm vi điều chỉnh
Nghị định này quy định mức lương tối thiểu tháng và mức lương tối thiểu giờ áp dụng đối với người lao động làm việc theo hợp đồng lao động.
```

#### `ND-293-2025:D2` (Điều 2. Đối tượng áp dụng)

```text
Điều 2. Đối tượng áp dụng
1. Người lao động làm việc theo hợp đồng lao động theo quy định của Bộ luật Lao động.
2. Người sử dụng lao động theo quy định của Bộ luật Lao động, bao gồm:
a) Doanh nghiệp theo quy định của Luật Doanh nghiệp.
b) Cơ quan, tổ chức, hợp tác xã, hộ gia đình, cá nhân có thuê mướn, sử dụng người lao động làm việc cho mình theo thỏa thuận.
3. Các cơ quan, tổ chức, cá nhân khác có liên quan đến việc thực hiện mức lương tối thiểu quy định tại Nghị định này.
```

#### `ND-293-2025:D3` (Điều 3. Mức lương tối thiểu)

```text
Điều 3. Mức lương tối thiểu
1. Quy định mức lương tối thiểu tháng và mức lương tối thiểu giờ đối với người lao động làm việc cho người sử dụng lao động theo vùng như sau:
Vùng
Mức lương tối thiểu tháng (Đơn vị: đồng/tháng)
Mức lương tối thiểu giờ (Đơn vị: đồng/giờ)
Vùng I
5.310.000
25.500
Vùng II
4.730.000
22.700
Vùng III
4.140.000
20.000
Vùng IV
3.700.000
17.800
2. Danh mục địa bàn vùng I, vùng II, vùng III, vùng IV được quy định tại Phụ lục ban hành kèm theo Nghị định này.
3. Việc áp dụng địa bàn vùng được xác định theo nơi hoạt động của người sử dụng lao động như sau:
a) Người sử dụng lao động hoạt động trên địa bàn thuộc vùng nào thì áp dụng mức lương tối thiểu quy định đối với địa bàn đó.
b) Người sử dụng lao động có đơn vị, chi nhánh hoạt động trên các địa bàn có mức lương tối thiểu khác nhau thì đơn vị, chi nhánh hoạt động ở địa bàn nào, áp dụng mức lương tối thiểu quy định đối với địa bàn đó.
c) Người sử dụng lao động hoạt động trong khu công nghiệp, khu chế xuất, khu công nghệ cao, khu công nghệ số tập trung nằm trên các địa bàn có mức lương tối thiểu khác nhau thì áp dụng theo địa bàn có mức lương tối thiểu cao nhất.
d) Người sử dụng lao động hoạt động trên địa bàn có sự thay đổi tên hoặc chia thì tạm thời áp dụng mức lương tối thiểu quy định đối với địa bàn trước khi thay đổi tên hoặc chia cho đến khi Chính phủ có quy định mới.
đ) Người sử dụng lao động hoạt động trên địa bàn được thành lập mới từ một địa bàn hoặc nhiều địa bàn có mức lương tối thiểu khác nhau thì áp dụng mức lương tối thiểu theo địa bàn có mức lương tối thiểu cao nhất cho đến khi Chính phủ có quy định mới.
```

#### `ND-293-2025:D4` (Điều 4. Áp dụng mức lương tối thiểu)

```text
Điều 4. Áp dụng mức lương tối thiểu
1. Mức lương tối thiểu tháng là mức lương thấp nhất làm cơ sở để thỏa thuận và trả lương đối với người lao động áp dụng hình thức trả lương theo tháng, bảo đảm mức lương theo công việc hoặc chức danh của người lao động làm việc đủ thời giờ làm việc bình thường trong tháng và hoàn thành định mức lao động hoặc công việc đã thỏa thuận không được thấp hơn mức lương tối thiểu tháng.
2. Mức lương tối thiểu giờ là mức lương thấp nhất làm cơ sở để thỏa thuận và trả lương đối với người lao động áp dụng hình thức trả lương theo giờ, bảo đảm mức lương theo công việc hoặc chức danh của người lao động làm việc trong một giờ và hoàn thành định mức lao động hoặc công việc đã thỏa thuận không được thấp hơn mức lương tối thiểu giờ.
3. Đối với người lao động áp dụng hình thức trả lương theo tuần hoặc theo ngày hoặc theo sản phẩm hoặc lương khoán thì mức lương của các hình thức trả lương này nếu quy đổi theo tháng hoặc theo giờ không được thấp hơn mức lương tối thiểu tháng hoặc mức lương tối thiểu giờ. Mức lương quy đổi theo tháng hoặc theo giờ trên cơ sở thời giờ làm việc bình thường do người sử dụng lao động lựa chọn theo quy định của pháp luật lao động như sau:
a) Mức lương quy đổi theo tháng bằng mức lương theo tuần nhân với 52 tuần chia cho 12 tháng; hoặc mức lương theo ngày nhân với số ngày làm việc bình thường trong tháng; hoặc mức lương theo sản phẩm, lương khoán thực hiện trong thời giờ làm việc bình thường trong tháng.
b) Mức lương quy đổi theo giờ bằng mức lương theo tuần, theo ngày chia cho số giờ làm việc bình thường trong tuần, trong ngày; hoặc mức lương theo sản phẩm, lương khoán chia cho số giờ làm việc trong thời giờ làm việc bình thường để sản xuất sản phẩm, thực hiện nhiệm vụ khoán.
```

#### `ND-293-2025:D5` (Điều 5. Hiệu lực và trách nhiệm thi hành)

```text
Điều 5. Hiệu lực và trách nhiệm thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2026.
2. Nghị định số 74/2024/NĐ-CP ngày 30 tháng 6 năm 2024 của Chính phủ quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động hết hiệu lực kể từ ngày Nghị định này có hiệu lực thi hành.
3. Bãi bỏ khoản 7 Điều 15 và Phụ lục I kèm theo của Nghị định số 128/2025/NĐ-CP ngày 11 tháng 6 năm 2025 của Chính phủ quy định về phân quyền, phân cấp trong quản lý nhà nước lĩnh vực nội vụ.
4. Người sử dụng lao động có trách nhiệm tổ chức rà soát lại các thỏa thuận trong hợp đồng lao động, thoả ước lao động tập thể và các quy chế, quy định của người sử dụng lao động để điều chỉnh, bổ sung cho phù hợp; không được xoá bỏ hoặc cắt giảm các chế độ tiền lương khi người lao động làm thêm giờ, làm việc vào ban đêm, chế độ bồi dưỡng bằng hiện vật và các chế độ khác theo quy định của pháp luật lao động. Đối với các nội dung đã thỏa thuận, cam kết trong hợp đồng lao động, thoả ước lao động tập thể hoặc các thỏa thuận hợp pháp khác có lợi hơn cho người lao động (như chế độ trả lương cho người lao động làm công việc hoặc chức danh đòi hỏi qua học tập, đào tạo nghề cao hơn ít nhất 7% so với mức lương tối thiểu và chế độ trả lương cho người lao động làm công việc hoặc chức danh có điều kiện lao động nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 5%; công việc hoặc chức danh có điều kiện lao động đặc biệt nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 7% so với mức lương của công việc hoặc chức danh có độ phức tạp tương đương, làm việc trong điều kiện lao động bình thường) so với quy định tại Nghị định này, thì tiếp tục được thực hiện, trừ trường hợp các bên có thỏa thuận khác.
5. Đối với trường hợp do điều chỉnh địa bàn áp dụng mà mức lương tối thiểu gắn với địa bàn tại Phụ lục kèm theo Nghị định này thấp hơn mức lương tối thiểu do Chính phủ quy định tại thời điểm ngày 31 tháng 12 năm 2025 thì người sử dụng lao động phải tiếp tục thực hiện mức lương tối thiểu tại thời điểm ngày 31 tháng 12 năm 2025 đối với những người lao động được tuyển dụng từ ngày 31 tháng 12 năm 2025 trở về trước cho đến khi Chính phủ có quy định mới.
Các Bộ trưởng, Thủ trưởng cơ quan ngang bộ, Thủ trưởng cơ quan thuộc Chính phủ, Chủ tịch Ủy ban nhân dân tỉnh, thành phố trực thuộc trung ương và người sử dụng lao động chịu trách nhiệm thi hành Nghị định này.
Nơi nhận:- Ban Bí thư Trung ương Đảng;- Thủ tướng, các Phó Thủ tướng Chính phủ;- Các bộ, cơ quan ngang bộ, cơ quan thuộc Chính phủ;- HĐND, UBND các tỉnh, thành phố trực thuộc trung ương;- Văn phòng Trung ương và các Ban của Đảng;- Văn phòng Tổng Bí thư;- Văn phòng Chủ tịch nước;- Hội đồng Dân tộc và các Ủy ban của Quốc hội;- Văn phòng Quốc hội;- Tòa án nhân dân tối cao;- Viện kiểm sát nhân dân tối cao;- Kiểm toán nhà nước;- Ủy ban Trung ương Mặt trận Tổ quốc Việt Nam;- Cơ quan trung ương của các đoàn thể;- VPCP: BTCN, các PCN, Trợ lý TTg, TGĐ Cổng TTĐT,các Vụ, Cục, đơn vị trực thuộc, Công báo;- Lưu: VT, KTTH (2).
```

### 3.9. `ND-399-2026`: Nghị định số 399/2026/NĐ-CP ngày 02/11/2026 quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động (hiệu lực từ 01/01/2027)

- **Tệp nguồn:** `02-NĐ_399-2026-NĐ-CP_2026-11-02_Mức lương tối thiểu người lao động (hiệu lực từ 2027-01-01)_731671.docx`
- **SHA-256 đầy đủ:** `1e40d454e2e7921be3c5787af250cf78d7e7fbfb57ef5a0b5b1b0d91dd15ea13`

#### `ND-399-2026:D1` (Điều 1. Phạm vi điều chỉnh)

```text
Điều 1. Phạm vi điều chỉnh
Nghị định này quy định mức lương tối thiểu tháng và mức lương tối thiểu giờ theo vùng áp dụng đối với người lao động làm việc theo hợp đồng lao động.
```

#### `ND-399-2026:D2` (Điều 2. Đối tượng áp dụng)

```text
Điều 2. Đối tượng áp dụng
1. Người lao động làm việc theo hợp đồng lao động theo quy định của Bộ luật Lao động.
2. Người sử dụng lao động theo quy định của Bộ luật Lao động, bao gồm:
a) Doanh nghiệp theo quy định của Luật Doanh nghiệp.
b) Cơ quan, tổ chức, hợp tác xã, hộ gia đình, cá nhân có thuê mướn, sử dụng người lao động làm việc cho mình theo thỏa thuận.
3. Các cơ quan, tổ chức, cá nhân khác có liên quan đến việc thực hiện mức lương tối thiểu quy định tại Nghị định này.
```

#### `ND-399-2026:D3` (Điều 3. Mức lương tối thiểu)

```text
Điều 3. Mức lương tối thiểu
1. Quy định mức lương tối thiểu tháng và mức lương tối thiểu giờ đối với người lao động làm việc cho người sử dụng lao động theo vùng như sau:
Vùng
Mức lương tối thiểu tháng (Đơn vị: đồng/tháng)
Mức lương tối thiểu giờ (Đơn vị: đồng/giờ)
Vùng I
5.700.000
27.400
Vùng II
5.080.000
24.400
Vùng III
4.450.000
21.400
Vùng IV
4.040.000
19.400
2. Danh mục địa bàn vùng I, vùng II, vùng III, vùng IV được quy định tại Phụ lục ban hành kèm theo Nghị định này.
3. Việc áp dụng địa bàn vùng được xác định theo nơi hoạt động của người sử dụng lao động như sau:
a) Người sử dụng lao động hoạt động trên địa bàn thuộc vùng nào thì áp dụng mức lương tối thiểu quy định đối với địa bàn đó.
b) Người sử dụng lao động có đơn vị, chi nhánh hoạt động trên các địa bàn có mức lương tối thiểu khác nhau thì đơn vị, chi nhánh hoạt động ở địa bàn nào, áp dụng mức lương tối thiểu quy định đối với địa bàn đó.
c) Người sử dụng lao động hoạt động trong khu công nghiệp, khu chế xuất, khu công nghệ cao, khu công nghệ số tập trung, khu kinh tế đặc biệt, khu thương mại tự do, khu nông nghiệp ứng dụng công nghệ cao nằm trên các địa bàn có mức lương tối thiểu khác nhau thì áp dụng theo địa bàn có mức lương tối thiểu cao nhất.
d) Người sử dụng lao động hoạt động trên địa bàn có sự đổi tên hoặc chia thì tạm thời áp dụng mức lương tối thiểu quy định đối với địa bàn trước khi đổi tên hoặc chia cho đến khi Chính phủ có quy định mới.
đ) Người sử dụng lao động hoạt động trên địa bàn được thành lập từ một địa bàn hoặc nhiều địa bàn có mức lương tối thiểu khác nhau thì áp dụng mức lương tối thiểu theo địa bàn có mức lương tối thiểu cao nhất cho đến khi Chính phủ có quy định mới.
```

#### `ND-399-2026:D4` (Điều 4. Áp dụng mức lương tối thiểu)

```text
Điều 4. Áp dụng mức lương tối thiểu
1. Mức lương tối thiểu tháng là mức lương thấp nhất làm cơ sở để thỏa thuận và trả lương đối với người lao động áp dụng hình thức trả lương theo tháng, bảo đảm mức lương theo công việc hoặc chức danh của người lao động làm việc đủ thời giờ làm việc bình thường trong tháng và hoàn thành định mức lao động hoặc công việc đã thỏa thuận không được thấp hơn mức lương tối thiểu tháng.
2. Mức lương tối thiểu giờ là mức lương thấp nhất làm cơ sở để thỏa thuận và trả lương đối với người lao động áp dụng hình thức trả lương theo giờ, bảo đảm mức lương theo công việc hoặc chức danh của người lao động làm việc trong một giờ và hoàn thành định mức lao động hoặc công việc đã thỏa thuận không được thấp hơn mức lương tối thiểu giờ.
3. Đối với người lao động áp dụng hình thức trả lương theo tuần hoặc theo ngày hoặc theo sản phẩm hoặc lương khoán thì mức lương của các hình thức trả lương này nếu quy đổi theo tháng hoặc theo giờ không được thấp hơn mức lương tối thiểu tháng hoặc mức lương tối thiểu giờ. Mức lương quy đổi theo tháng hoặc theo giờ trên cơ sở thời giờ làm việc bình thường do người sử dụng lao động lựa chọn theo quy định của pháp luật lao động như sau:
a) Mức lương quy đổi theo tháng bằng mức lương theo tuần nhân với 52 tuần chia cho 12 tháng; hoặc bằng mức lương theo ngày nhân với số ngày làm việc bình thường trong tháng; hoặc bằng mức lương theo sản phẩm, lương khoán thực hiện trong thời giờ làm việc bình thường trong tháng.
b) Mức lương quy đổi theo giờ bằng mức lương theo tuần, theo ngày chia cho số giờ làm việc bình thường trong tuần, trong ngày; hoặc bằng mức lương theo sản phẩm, lương khoán chia cho số giờ làm việc trong thời giờ làm việc bình thường để sản xuất sản phẩm, thực hiện nhiệm vụ khoán.
```

#### `ND-399-2026:D5` (Điều 5. Hiệu lực và trách nhiệm thi hành)

```text
Điều 5. Hiệu lực và trách nhiệm thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2027.
2. Nghị định số 293/2025/NĐ-CP ngày 10 tháng 11 năm 2025 của Chính phủ quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động hết hiệu lực kể từ ngày Nghị định này có hiệu lực thi hành.
3. Người sử dụng lao động có trách nhiệm tổ chức rà soát lại các thoả thuận trong hợp đồng lao động, thoả ước lao động tập thể và các quy chế, quy định của người sử dụng lao động để điều chỉnh, bổ sung cho phù hợp; không được xoá bỏ hoặc cắt giảm các chế độ tiền lương khi người lao động làm thêm giờ, làm việc vào ban đêm, chế độ bồi dưỡng bằng hiện vật và các chế độ khác theo quy định của pháp luật lao động. Đối với các nội dung đã thỏa thuận, cam kết trong hợp đồng lao động, thỏa ước lao động tập thể hoặc các thỏa thuận hợp pháp khác có lợi hơn cho người lao động (như chế độ trả lương cho người lao động làm công việc hoặc chức danh đòi hỏi qua học tập, đào tạo nghề cao hơn ít nhất 7% so với mức lương tối thiểu và chế độ trả lương cho người lao động làm công việc hoặc chức danh có điều kiện lao động nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 5%; công việc hoặc chức danh có điều kiện lao động đặc biệt nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 7% so với mức lương của công việc hoặc chức danh có độ phức tạp tương đương, làm việc trong điều kiện lao động bình thường) so với quy định tại Nghị định này, thì tiếp tục được thực hiện, trừ trường hợp các bên có thoả thuận khác.
Các Bộ trưởng, Thủ trưởng cơ quan ngang bộ, Chủ tịch Ủy ban nhân dân tỉnh, thành phố và người sử dụng lao động chịu trách nhiệm thi hành Nghị định này.
Nơi nhận:- Ban Bí thư Trung ương Đảng;- Thủ tướng, các Phó Thủ tướng Chính phủ;- Các bộ, cơ quan ngang bộ;- HĐND, UBND các tỉnh, thành phố;- Văn phòng Trung ương và các Ban của Đảng;- Văn phòng Tổng Bí thư;- Văn phòng Chủ tịch nước;- Hội đồng Dân tộc và các Ủy ban của Quốc hội;- Văn phòng Quốc hội;- Tòa án nhân dân tối cao;- Viện kiểm sát nhân dân tối cao;- Kiểm toán nhà nước;- Ủy ban Trung ương Mặt trận Tổ quốc Việt Nam;- Cơ quan trung ương của các tổ chức chính trị - xã hội;- VPCP: BTCN, các PCN, Trợ lý TTg,các Vụ, Cục, Công báo;- Lưu: VT, KTTH (2).
TM. CHÍNH PHỦKT. THỦ TƯỚNGPHÓ THỦ TƯỚNGPhạm Thị Thanh Trà
```
