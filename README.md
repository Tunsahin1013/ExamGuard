# ExamGuard – bộ sản phẩm 0.1
Stack: React + TypeScript, FastAPI, PostgreSQL, OpenCV.

## Chạy trên Windows
1. Cài Docker Desktop và Node.js LTS.
2. Mở terminal tại thư mục gốc, chạy `docker compose up --build`.
3. API docs: http://localhost:8000/docs ; AI docs: http://localhost:8001/docs
4. Mở terminal khác: `cd frontend` → `npm install` → `npm run dev`.
5. Truy cập http://localhost:5173.

## API thử nghiệm
- GET `/health`
- POST `/api/exams` body `{"title":"Thi thử","duration_minutes":45}`
- GET `/api/exams`
- POST `/api/proctor-events` body `{"attempt_id":1,"event_type":"multiple_faces","severity":"high","risk_score":80}`
- GET `/api/proctor-events`
- PATCH `/api/proctor-events/1/review`
- AI: POST `http://localhost:8001/detect-face` multipart field `file`.

## Trạng thái trung thực
MVP hiện chạy được luồng tạo/liệt kê kỳ thi, ghi nhận/xem xét cảnh báo, giao diện dashboard và face detection baseline. Chưa triển khai engine thi hoàn chỉnh, đăng nhập/RBAC production, enrollment, embedding matching, liveness, xác thực định kỳ, browser telemetry, WebSocket, detector vật thể/âm thanh, báo cáo PDF/Excel và hardening. Không trình bày các mục này là đã hoàn thành.
