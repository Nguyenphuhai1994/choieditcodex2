## Xuất từ dữ liệu MP4 đã được duyệt

Đầu vào ưu tiên là snapshot timeline/manifest đã dùng render đúng MP4 người dùng duyệt. Kiểm tra phiên bản, hash MP4, hash tài nguyên, canvas, fps, đơn vị thời gian và đường dẫn. Nếu người dùng chỉ nói “ok”, xác định MP4 họ đang duyệt từ ngữ cảnh phiên, ghi nhận snapshot tương ứng trước khi xuất. Nếu có nhiều bản và không xác định được, hỏi đúng phiên bản cần dùng. Giữ nguyên snapshot đã duyệt.

1. Đọc manifest, asset registry, script render và cache đã lưu từ lúc dựng MP4. Dùng dữ liệu clip, text, audio, effect và keyframe đó để tạo draft mới. Giữ ID nguồn ổn định trong bảng ánh xạ source ID → CapCut ID, tạo CapCut ID mới cho bản xuất. Không mặc định dò lại nội dung, font, màu, thời điểm hay dựng lại timeline từ MP4.
2. Tái sử dụng media sạch, stem âm thanh, foreground và các clip hiệu ứng đã cache. Ánh xạ native những thuộc tính CapCut hỗ trợ, dùng cách gradient hai lớp đã kiểm chứng cho chữ chuyển màu dọc. Giữ khả năng sửa của từng thành phần, ghi rõ phần hiệu ứng đã render sẵn. Chỉ render lại phần cache thiếu hoặc cần chuyển codec.
3. Lưu trạng thái adapter, phiên bản CapCut và kết quả tương thích để tiếp tục từ checkpoint khi lỗi. Nếu thiếu metadata, tìm source/script/manifest cũ và khôi phục phần thiếu. Không khởi tạo lại toàn bộ dự án chỉ vì một thành phần chưa ánh xạ được.
4. Kiểm tra tự động số clip, source range, thời lượng, thứ tự lớp, nội dung chữ, nhịp phụ đề, keyframe, đường âm thanh và các đường dẫn. Dùng MP4 đã duyệt để đối chiếu bản xuất từ CapCut ở các đoạn đại diện và phần có hiệu ứng mới. Tái sử dụng thông số tương thích, chỉ hiệu chỉnh đoạn sai. Mở dự án để xác minh thực tế trước khi tuyên bố mở được.

Nếu bắt đầu dựng mới trong skill này, lưu đủ dữ liệu ngay từ lần render MP4 đầu tiên theo mục lưu dữ liệu của choi-video-edit. Không chờ đến lúc duyệt xong mới bắt đầu ghi timeline nguồn. Không tự thay nội dung hoặc phong cách đã duyệt trong bước xuất CapCut.
