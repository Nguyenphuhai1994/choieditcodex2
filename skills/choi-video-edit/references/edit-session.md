# Dùng chung khi dựng và sửa video

## Tìm đúng dữ liệu

- Với dự án mới, lưu inventory, transcript, mốc nhịp và preset trong thư mục dự án khi tạo ra. Không yêu cầu có manifest trước khi dựng lần đầu. Khi đã có timeline, lưu ID lớp ổn định và đơn vị thời gian. Kiểm tra bản tóm tắt khi chốt phiên bản.
- Với dự án cũ, khớp đường dẫn, phiên bản, hash nguồn và snapshot với yêu cầu trước khi dùng lại. Nếu sửa ở mốc đã biết, lấy luôn khoảng đó kèm hai đầu nối. Khi chuyển toàn bộ sang CapCut, dùng tóm tắt để tìm bản, rồi xử lý đầy đủ mọi lớp bằng code từ snapshot gốc.
- Chạy bằng Python 3, thay đường dẫn và mốc giây phù hợp. Chọn một lệnh cần thiết. Dùng đường dẫn thực của skill nếu thư mục cài đặt khác.

```sh
reader="${CODEX_HOME:-$HOME/.codex}/skills/choi-video-edit/scripts/doc_timeline.py"
python3 "$reader" "$manifest"
python3 "$reader" "$manifest" --giay 10 15
python3 "$reader" "$manifest" --giay 10 15 --audio
```

- Mặc định chỉ tóm tắt. `--giay` trả lớp hình giao với đoạn [từ, đến). `--audio` lọc clip tiếng riêng theo khoảng thời gian. Recap dùng loại tài nguyên trong assets và mốc frame. Clip dài không chứng minh có tiếng tại mốc đó. Kiểm tra cả tiếng gốc, mute, gain, audioEdits hoặc sound và nghe đoạn liên quan. Nếu `omitted` dương, thu hẹp đoạn hoặc tăng `--limit` để xem đủ lớp liên quan. Lấy keyframe, mask, hiệu ứng và thông số gốc bằng ID.
- Nếu thiếu công cụ, thiếu manifest, sai schema hoặc đơn vị, kiểm tra các trường liên quan bằng code cục bộ, đối chiếu nguồn và script, khôi phục phần thiếu. Không suy đoán mốc, tình trạng duyệt hay kết luận thiếu lớp từ bản tóm tắt. Không dùng đường dẫn báo cáo thay nội dung báo cáo Antigravity.

## Chạy và nghiệm thu

- Tái dùng cache khi hash nguồn, khoảng cắt, tham số, model và phiên bản xử lý còn khớp. Chỉ dựng lại phần thay đổi cùng các phần phụ thuộc. Kiểm tra cả đoạn sau khi đổi thời lượng, các cảnh dùng chung preset và đồng bộ nhạc, thoại, phụ đề. Khi chỉ sửa tiếng, giữ nguyên luồng hình nếu tương thích.
- Gom tác vụ kỹ thuật trong script. Với render dài, ghi log vào thư mục phiên bản, ưu tiên chờ hoàn tất hoặc nhận thông báo. Nếu cần theo dõi, kiểm tra theo mốc tiến độ hoặc khi nghi bị treo. Tránh gọi mô hình chỉ để đọc cùng trạng thái. Khi lỗi, dừng bước phụ thuộc, trả mã lỗi, đường dẫn và các dòng liên quan, chẩn đoán trước khi chạy lại.
- Khi render thành công, nối bước kiểm tra ffprobe, so thời lượng, codec, kích thước, fps và các luồng với mục tiêu. Kiểm tra liên kết và lớp bằng dữ liệu đầy đủ. Dùng proxy để thử, render từ nguồn chất lượng gốc. Xem và nghe toàn bộ bản video cuối ở tốc độ thật, kiểm tra kỹ chỗ sửa và hai đầu nối. Với draft, kiểm tra thực tế trong ứng dụng theo yêu cầu của skill. Giữ các bước kiểm tra riêng, gồm Product Lock khi có sản phẩm. Nêu rõ phần chưa xác minh.
- Sau mỗi bản hoặc khi tạm dừng, lưu một tệp ngắn `work/<bản>/resume.json` dùng chung, gồm ID, trạng thái duyệt thực, đường dẫn manifest, bản giao, script và cache, hash snapshot và đầu ra nếu có, báo cáo mẫu kèm hash nguồn và phạm vi, kiểm tra đã làm, phần còn thiếu và bước tiếp theo. Dùng đường dẫn thay cho nội dung dài. Không sửa snapshot đã duyệt, không ghi đè bản giao.
