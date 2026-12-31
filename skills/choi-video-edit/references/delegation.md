# Phân công trong Codex

Chỉ agent chính điều phối. Cả ba skill dùng chung một kế hoạch. Ưu tiên chỉ định mới của người dùng. Trước khi giao việc, tách mẫu theo [quy trình Antigravity](antigravity.md). Không giao video mẫu, hình/tiếng trích từ mẫu hay thư mục lẫn mẫu cho agent phụ. Chưa có báo cáo hợp lệ thì chỉ chuẩn bị nguồn riêng và kiểm tra kỹ thuật. Không để agent phụ tự đọc mẫu hoặc gọi lại Antigravity.

## Chọn người thực hiện

- Giữ ở agent chính việc ngắn, quyết định liên quan nhiều ngữ cảnh và kiểm duyệt. Dùng script trực tiếp cho thao tác xác định được như ffprobe, hash, truy vấn doc_timeline.py, render, theo dõi tiến trình và kiểm tra quy tắc. Không gọi thêm mô hình để chờ.
- Chỉ tách việc khi phần xử lý tránh được ở mô hình chính đáng kể so với chi phí khởi tạo và kiểm tra lại. Gộp nhiều cảnh hoặc nhiều tệp cùng loại. Với việc phù hợp, tự gọi `spawn_agent` theo bảng sau. Chọn một mô hình phù hợp cho cả nhóm việc, không gọi đủ ba theo mặc định. Dùng `fork_turns="none"`, truyền chính xác `model`, `reasoning_effort`, tên việc và yêu cầu ngắn. Kiểm tra danh sách mô hình một lần khi chưa rõ khả dụng.

| Nhiệm vụ | model | reasoning_effort |
| --- | --- | --- |
| Viết hoặc sửa code dựng, animation theo chỉ đạo, xử lý lỗi, ánh xạ và kiểm thử bản CapCut | `gpt-6.2-sol` | `medium` |
| Soát bố cục, chữ bị khuất, lỗi hình trên nguồn được phép hoặc bản dựng, kiểm tra UI CapCut khi cần, tránh mở mẫu | `gpt-6.1-terra` | `low` |
| Phân loại lô dữ liệu, đối chiếu metadata, tóm tắt ngoại lệ từ log hoặc manifest cần hiểu ngữ cảnh | `gpt-6-luna` | `low` |

Astra (`gpt-6.3-astra`) phụ trách ý tưởng, kịch bản, hook, chọn cảnh, nhịp, chữ, âm thanh, quyết định thay đổi và duyệt cuối. Nếu phiên chính dùng mô hình khác và người dùng vẫn yêu cầu Astra, giao riêng các quyết định đó cho Astra khi khả dụng. Giữ cùng một agent Astra cho hai bước khi có thể. Không tự đổi cấu hình tài khoản. Nếu thiếu quyền, công cụ, mô hình hoặc hết lượt, xử lý tại phiên chính và nói rõ vai trò nào chưa thực hiện được. Không nhận là đã được Astra duyệt khi chưa có kết quả.

## Phạm vi và nghiệm thu

1. Mỗi lần giao chỉ gửi mục tiêu, phiên bản, tệp cần thiết, đoạn thời gian, ràng buộc chất lượng và tiêu chí đạt. Nhắc agent phụ dùng code lọc trường cần thiết, không in nguyên JSON hay log, không giao việc cho agent khác, không đọc mẫu. Mặc định chỉ đọc. Nếu cần ghi, cấp riêng thư mục thử theo phiên bản. Không sửa nguồn, bản đã duyệt hay dự án người dùng đang mở. Với sản phẩm, truyền yêu cầu Product Lock ngay khi giao.
2. Chỉ chạy song song khi độc lập. Một người ghi timeline hoặc draft tại một thời điểm. Chỉ kiểm tra bản đã ghi xong. Agent chính quản lý việc hợp nhất và ghi resume.json. Dùng lại agent cùng việc nếu còn phù hợp, chờ kết quả thay vì hỏi tiến độ liên tục.
3. Yêu cầu trả ngắn gọn kết quả, mốc hoặc ID, tệp đã tạo, kiểm tra đã chạy và điểm chưa rõ. Không gửi lại toàn log. Nếu lỗi hoặc thiếu bằng chứng, trả về agent chính để xử lý có mục tiêu. Không tự chuyển qua nhiều mô hình hay chạy lại cả quy trình.
4. Đối chiếu kết quả với đúng phiên bản và yêu cầu gốc. Giữ nguyên toàn bộ kiểm tra của skill, gồm Product Lock, xem và nghe bản cuối, kiểm tra draft thực tế khi cần. Báo cáo của agent phụ không thay nghiệm thu. Lưu ngắn gọn vai trò và model thực dùng, kết quả và phần chưa xác minh trong resume.json khi cập nhật bản.
