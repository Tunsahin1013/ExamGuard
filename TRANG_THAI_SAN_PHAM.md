# Trạng thái bàn giao ExamGuard 0.1
| Nhóm mục 8 | Sản phẩm | Trạng thái |
|---|---|---|
| 1 | Tài liệu phân tích, Use Case, ERD, kiến trúc, tuần tự | Có bản thiết kế và sơ đồ nguồn Mermaid |
| 2 | Source code + hướng dẫn | Có frontend/backend/AI service |
| 3 | Hệ thống demo + dữ liệu mẫu | MVP chạy API, dashboard, face detection baseline; tạo dữ liệu qua UI/API |
| 4 | Báo cáo đánh giá AI | Có phương pháp và bảng điền kết quả; cần chạy thử để có số liệu thật |
| 5 | Báo cáo bảo mật/đạo đức | Có chính sách thiết kế; cần triển khai kiểm soát tương ứng trong code |
| 6 | Video 5–7 phút + slide | Có slide và kịch bản; cần quay demo thực tế |

## Việc cần làm tiếp để đạt đủ phạm vi 3 mức
1. Đăng nhập, RBAC, lớp, đề thi, ca thi và engine làm bài.
2. Autosave, chấm trắc nghiệm, chấm tự luận/phúc khảo.
3. Enrollment, embedding, face verification và liveness có consent.
4. Browser telemetry, WebSocket, dashboard realtime, evidence store.
5. Gaze/head pose, object detection, audio detection và đánh giá trên tập thử.
6. Kiểm thử bảo mật, tải, khả dụng, rút consent và xóa dữ liệu.
