# Chính sách bảo mật và quyền riêng tư - MONDAY Labor Contract Doctor

Ngày ban hành: 18/12/2026.

## 1. Cam kết xử lý hoàn toàn cục bộ

1. **Không xin quyền truy cập mạng và trang web:** tệp cấu hình tiện ích (`manifest.json`) khai báo `"permissions": []`, không có `host_permissions` và không có `optional_host_permissions`.
2. **Khóa kết nối mạng ngoài bằng CSP:** chính sách bảo mật nội dung bắt buộc `default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; worker-src 'self'; connect-src 'self'; object-src 'none';`. Chỉ thị `connect-src 'self'` chỉ cho phép `pdf.js` đọc bảng mã `cmaps` và `standard_fonts` đóng gói sẵn bên trong gói tiện ích, đồng thời chặn tuyệt đối mọi kết nối mạng tới máy chủ bên ngoài.
3. **Không thu thập và không gửi dữ liệu ra ngoài:** tiện ích không gửi nội dung hợp đồng, kết quả rà soát hay số liệu sử dụng về bất kỳ máy chủ nào.
4. **Không lưu trữ tệp hợp đồng:** tệp người dùng nạp vào chỉ tồn tại trong bộ nhớ tạm (RAM) của trang rà soát và bị xóa ngay khi đóng trang.

## 2. Bảo vệ dữ liệu cá nhân theo Luật số 91/2025/QH15

1. **Ẩn danh bật mặc định khi xuất báo cáo:** mọi báo cáo HTML/JSON xuất ra mặc định che họ tên, số căn cước/định danh cá nhân, hộ chiếu, ngày sinh, địa chỉ, số điện thoại, thư điện tử, mã số thuế cá nhân, số sổ bảo hiểm xã hội và số tài khoản ngân hàng; có tùy chọn che thêm tên doanh nghiệp và chức danh.
2. **Giới hạn của việc che bằng quy tắc:** che bằng biểu thức chính quy không bảo đảm loại bỏ hết thông tin nhận dạng viết tự do. Theo khoản 11 Điều 2 Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, dữ liệu chỉ được coi là khử nhận dạng khi không thể xác định hoặc không thể giúp xác định được một con người cụ thể. Người dùng cần tự rà lại trước khi gửi báo cáo ra ngoài.
3. **Trách nhiệm lưu trữ và xóa hủy của doanh nghiệp:** báo cáo lưu trên máy hoặc gửi cho đơn vị tư vấn vẫn thuộc trách nhiệm bảo vệ, lưu trữ đúng thời hạn và xóa hủy khi chấm dứt hợp đồng lao động của doanh nghiệp theo điểm b và điểm c khoản 2 Điều 25 Luật số 91/2025/QH15.
4. **Kênh góp ý kỹ thuật:** nút xuất bản góp ý kỹ thuật khóa cứng chế độ che, chỉ giữ đoạn điều khoản liên quan, mã quy tắc và ghi chú kỹ thuật. Nhóm dự án không tiếp nhận tệp còn thông tin định danh cá nhân và sẽ xóa ngay nếu nhận nhầm.
