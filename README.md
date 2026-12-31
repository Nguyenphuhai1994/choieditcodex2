# Choi Edit Codex 2

Ba skill dựng video trong Codex dùng chung dữ liệu dự án. Khi sửa một đoạn ngắn, Codex có thể tìm đúng lớp theo mốc giây, sau đó dùng timeline đầy đủ để dựng và kiểm tra thành phẩm.

| Skill | Khi nào dùng |
| --- | --- |
| [choi-video-edit](skills/choi-video-edit/SKILL.md) | Dựng hoặc sửa video từ tư liệu, lời thoại và kịch bản. Xuất MP4, hỗ trợ Choi Edittor. |
| [choi-code-to-capcut](skills/choi-code-to-capcut/SKILL.md) | Tạo dự án CapCut có các lớp chỉnh sửa được, kể cả từ bản MP4 đã duyệt có lưu timeline. |
| [edit-recap](skills/edit-recap/SKILL.md) | Dựng recap theo nhạc, chia ô, xếp ảnh và chuyển cảnh bằng khung lồng. |

## Cài đặt

Giữ cả ba thư mục cạnh nhau vì hai skill dùng chung tài liệu và tiện ích của `choi-video-edit`. Trên macOS hoặc Linux, chạy các lệnh sau để cài mới. Nếu đã có bản cũ, lệnh sẽ dừng trước khi sao chép để bạn có thể đối chiếu và sao lưu.

```sh
git clone https://github.com/Nguyenphuhai1994/choieditcodex2.git
cd choieditcodex2
(
  set -eu
  dest="${CODEX_HOME:-$HOME/.codex}/skills"
  mkdir -p "$dest"
  for src in skills/*; do
    if [ -e "$dest/${src##*/}" ] || [ -L "$dest/${src##*/}" ]; then
      echo "Đã có $dest/${src##*/}. Chưa sao chép skill nào."
      exit 1
    fi
  done
  cp -R skills/* "$dest/"
)
```

Mở phiên Codex mới và gọi skill theo tên. Kho chứa hướng dẫn và các tiện ích hỗ trợ. Các ứng dụng, mô hình, plugin và tư liệu dựng được cung cấp riêng.

- Dùng Python 3 để chạy tiện ích đọc timeline. Cài FFmpeg và ffprobe cho các bước xử lý và kiểm tra media.
- Với sản phẩm thật, cài **Product Lock** riêng tại `skills/product-lock/SKILL.md` cạnh ba skill trên. Nếu thiếu, dừng phần liên quan đến sản phẩm cho đến khi có quy trình bảo vệ.
- Dùng Antigravity khi có video mẫu. Để xuất dự án CapCut, cần CapCut Desktop cùng MCP hoặc adapter tương thích. Choi Edittor chỉ cần khi làm việc với ứng dụng đó.

## Quy trình

**Video mẫu.** Theo [quy trình Antigravity](skills/choi-video-edit/references/antigravity.md), tách video mẫu khỏi nguồn, đối chiếu tên tệp, SHA-256 và phạm vi báo cáo. Chỉ dựng theo mẫu khi đã đọc báo cáo hoàn tất. Nếu thiếu dữ liệu, yêu cầu Antigravity bổ sung. Các agent không tự xem video mẫu.

**Phân công.** [Quy tắc dùng chung](skills/choi-video-edit/references/delegation.md) giữ phần sáng tạo và duyệt cuối cho Astra. Sol xử lý kỹ thuật, Terra kiểm tra hình và Luna tổng hợp dữ liệu khi công việc đủ lớn. Codex ưu tiên chạy script cho thao tác đơn giản. Việc gọi agent phụ tùy vào công cụ, quyền và mô hình khả dụng trong phiên. Mỗi agent có chi phí riêng.

**Tiếp tục dự án.** [Hướng dẫn lưu trạng thái](skills/choi-video-edit/references/edit-session.md) mô tả cách dùng lại bản dựng và kiểm tra đầu ra. Ví dụ truy vấn các lớp giao với đoạn từ giây 12 đến trước giây 15 của một timeline Recap đã lưu.

```sh
python3 skills/choi-video-edit/scripts/doc_timeline.py timeline.json --giay 12 15
python3 skills/choi-video-edit/scripts/doc_timeline.py timeline.json --giay 12 15 --audio
```

## Thử trong Codex

> Dùng $edit-recap và $choi-code-to-capcut dựng recap 90 giây từ thư mục nguồn. Video tham chiếu nằm riêng trong Style. Giữ các lớp chữ và âm thanh chỉnh sửa được.

> Dùng $choi-video-edit sửa tiêu đề ở giây 12–15 của bản đã lưu. Giữ nhịp cắt, kiểm tra hai đầu nối và xuất phiên bản mới.

## Kiểm thử

Chạy `python3 -m unittest discover -s tests -v` từ thư mục gốc. Kiểm thử dùng dữ liệu giả lập, không cần mở CapCut hoặc gửi media ra ngoài.
