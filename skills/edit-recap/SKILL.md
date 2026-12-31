---
name: edit-recap
description: Dựng, lên timeline hoặc phân tích video recap theo nhạc kiểu cinematic travel montage. Dùng khi người dùng gọi “edit recap”, muốn dựng theo hai mẫu recap đã lưu, chia ô theo nhạc, xếp khung chéo hoặc hé lộ cảnh tiếp theo bằng khung hình lồng trong CapCut.
---

# edit recap

Dùng âm nhạc để điều khiển cả điểm cắt cảnh chính lẫn thời điểm đổi bố cục trong cảnh. Tạo tương phản giữa đoạn dồn hình và đoạn giữ cảnh dài. Trả lời bằng ngôn ngữ của người dùng.

## Video mẫu và Antigravity

Tách riêng video mẫu, kể cả thư mục Style, trước khi quét nguồn. Khi phân tích hoặc dựng theo mẫu, bắt buộc áp dụng [quy trình Antigravity](../choi-video-edit/references/antigravity.md) trước khi quyết định phong cách hay lập timeline. Chỉ tiếp tục khi đã đọc và kiểm tra báo cáo hoàn tất của từng mẫu. Thiếu kết quả thì dừng phần phụ thuộc mẫu. GPT không tự xem, trích hình hoặc thay Antigravity. Bỏ qua khi không dùng mẫu, người dùng bỏ mẫu hoặc chỉ chuyển bản đã duyệt sang CapCut.

## Tự động phân công khi dựng hoặc sửa

Astra giữ quyết định sáng tạo và duyệt cuối. Ưu tiên script cho thao tác cố định. Với phần việc độc lập đáng giao, agent chính tự áp dụng [phân công theo mô hình](../choi-video-edit/references/delegation.md) một lần cho cả dự án và gọi `spawn_agent` với ngữ cảnh riêng. Dùng Sol cho kỹ thuật, Terra cho kiểm tra hình, Luna cho dữ liệu. Agent phụ không tạo thêm agent, không đọc video mẫu. Giữ các bước kiểm tra chất lượng ở phiên chính.

## Khi dựng hoặc sửa

Dùng lại skill và kết quả đã nạp đủ, còn đúng phiên bản. Chỉ đọc tài liệu theo nhánh cần làm. Các skill phối hợp dùng chung một lần kiểm tra, một timeline và một báo cáo cho mỗi mẫu.

Khi có dự án, xác định đúng phiên bản và đọc `work/<bản>/resume.json` nếu có. Khi dựng hoặc sửa trên timeline đã lưu, chạy [doc_timeline.py](../choi-video-edit/scripts/doc_timeline.py) một lần trên manifest.json hoặc timeline.json liên quan. Nếu đã biết mốc, truy vấn thẳng đoạn cần sửa. Đọc [cách chạy và lưu trạng thái](../choi-video-edit/references/edit-session.md) một lần khi dựng hoặc sửa thực tế. Không in toàn bộ draft, log hay code vào hội thoại. Dữ liệu tóm tắt chỉ để định vị, luôn dùng bản đầy đủ để dựng và kiểm tra.

Với sản phẩm thật của người dùng, áp dụng Product Lock (`../product-lock/SKILL.md`, cài riêng) ngay khi nhận nguồn. Chỉ mở tài liệu của mẫu đang dùng. Khi bàn giao dự án CapCut, phối hợp [choi-code-to-capcut](../choi-code-to-capcut/SKILL.md) cho phần xuất và kiểm tra.

## Chọn phong cách theo yêu cầu

- **Mẫu 1 · Recap dồn nhịp** — Chọn cho tổng kết sự kiện, hành trình nhiều địa điểm hoặc đoạn nhạc có cao trào rõ. Chia 4 cột rồi 4 dải ngang, xen tiêu đề ngắn, phóng và thu khung theo nấc, xếp ảnh chéo. Khi trống vào, cắt thẳng mỗi phách, tăng tốc ngắn rồi giữ toàn cảnh 4 phách. Xem [nhịp và bố cục mẫu 1](references/recap.md).
- **Mẫu 2 · Khung lồng** — Chọn cho ít cảnh, chuyển động đẹp, cảm xúc nhẹ. Đưa cảnh B vào một phần khung A, thay đổi vùng hiển thị theo các nốt nhấn rồi mở B toàn màn hình. Xem [nhịp và bố cục mẫu 2](references/overlay.md).
- **Phối hợp** — Nếu được yêu cầu kết hợp hoặc chất liệu phù hợp cả hai, mở bằng chia ô, dùng khung lồng để dẫn vào cao trào, bỏ bớt lớp khi trống vào rồi giữ cảnh kết. Mỗi cụm nhạc chỉ cần một ý tưởng hình ảnh chính.

## Dựng theo nguồn thực tế

1. Bám sát đầu ra được yêu cầu. Nếu người dùng muốn phân tích, chỉ ra mốc, hình, âm và tác dụng. Nếu muốn kế hoạch, giao timeline có thời gian, cảnh nền, lớp phủ và điểm nhấn nhạc. Nếu muốn dựng, thực hiện bằng công cụ phù hợp và kiểm tra kết quả. Ưu tiên dự án chỉnh sửa được khi họ yêu cầu CapCut.
2. Xem tư liệu nguồn và nghe nhạc dựng. Với video mẫu, lấy các mốc từ báo cáo Antigravity. Xác định đoạn mở, nốt giai điệu, tiếng trống trầm đầu tiên, chỗ đổi câu và đoạn kết. Đo BPM và kiểm tra bằng tai. Hai mẫu trong tài liệu tham khảo là bản quay màn hình dọc chứa hình dựng ngang 16:9, 30 fps. Dùng tỷ lệ và tốc độ khung hình theo đầu ra mới. Với khung dọc, bố trí lại mặt nạ quanh chủ thể.
3. Dựng nhịp lớn bằng cảnh chính, nhịp nhỏ bằng lớp phủ. Với nhịp đều, một phách dài `60 / BPM` giây. Tính từng mốc từ phách gốc `round((t0 + k × 60 / BPM) × fps)` với k có thể là nửa hoặc một phần tư phách. Tránh cộng dồn số khung đã làm tròn. Nếu nhịp dao động, theo nốt và trống thực nghe được. Các mốc trong tài liệu chỉ là tham chiếu.
4. Chọn cảnh có chiều sâu, hướng chuyển động rõ và điểm nhìn dễ nhận ra. Xen toàn cảnh, người, phương tiện và chi tiết. Giữ khuôn mặt, sản phẩm hoặc chữ quan trọng ngoài vùng bị lớp phủ che. Nếu ít tư liệu, giảm số lớp hoặc kéo dài cảnh.
5. Trên CapCut, đặt cảnh nền trên đường chính, thêm Overlay, dùng Mask hình chữ nhật, Scale và Position cho từng nấc. Cắt lớp hoặc dùng cặp keyframe giữ nguyên giá trị rồi nhảy ở phách kế. Giữ chuyển động tự nhiên bên trong ô. Canh chớp sáng, vệt sáng hoặc tối dần vào điểm chuyển câu. Hạn chế chớp lặp và bỏ hẳn nếu người dùng muốn dịu mắt.
6. Hướng màu điện ảnh với bóng xanh teal và vùng nắng cam, giữ da tự nhiên và chi tiết vùng tối. Cân bằng sáng và màu giữa cảnh trước khi áp hiệu ứng chung. Dùng nhạc làm trục, giữ lời nói hoặc âm thanh hiện trường có ý nghĩa theo yêu cầu.

## Kiểm tra

Phát toàn bộ bản dựng ở tốc độ thật để cảm nhận nhịp. Xem chậm các chỗ chuyển khung để tìm lệch phách, viền hở, khung đen ngoài ý muốn, chủ thể bị che hoặc chuyển động bị lặp. Xác nhận thời lượng, hình, tiếng và khả năng mở đầu ra. Báo rõ phần đã làm, ước lượng và giới hạn nếu có.
