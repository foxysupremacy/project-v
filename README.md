# project-v 
Kho lưu trữ bản dịch tiếng Việt cho **UM:PD**, sử dụng với patch [Hachimi](https://hachimi.noccu.art).

> [!NOTE]
> Nhánh **`dev`** hiện đang trong quá trình phát triển và cập nhật liên tục. Bản dịch tập trung vào các phần cốt truyện, giao diện người dùng, kỹ năng và các dữ liệu hệ thống nền bằng tiếng Việt, một số phần vẫn đang ở tiếng Anh từ [UmaTL / hachimi-tl-en](https://github.com/UmaTL/hachimi-tl-en).

---

## Phạm vi hiện tại

  - Cốt truyện nhân vật.
  - Tiêu đề cốt truyện nhân vật.
  - Lời thoại nhân vật / hệ thống (Sảnh, Đào tạo, đăng nhập, v.v.; một số dòng chưa dịch vẫn giữ nguyên bản tiếng Anh).
  - Giao diện (UI), menu, mô tả kỹ năng, từ điển hệ thống và các asset đồ họa đi kèm (một số phần chưa dịch vẫn đang tạm giữ ở Tiếng Anh).

---

## Cài đặt/Sử dụng

project-v hiện tại cung cấp bản dịch qua nhánh `dev`:

1. Mở game đã cài sẵn [Hachimi Edge](https://hachimi.noccu.art/), mở menu cấu hình của Hachimi (hoặc chạy lại **First Time Setup** / mở mục cấu hình **Translation**).
2. Trỏ nguồn bản dịch (Translation Repo / Index URL) tới địa chỉ `index.json` của nhánh `dev` ở trên (hoặc chọn/nạp từ `meta.json`).
- **Index URL (`index.json`):**
  ```text
  https://raw.githubusercontent.com/foxysupremacy/project-v/dev/index.json
  ```
- **Meta URL (`meta.json`):**
  ```text
  https://raw.githubusercontent.com/foxysupremacy/project-v/dev/meta.json
  ```
3. Xác nhận tải dữ liệu bản dịch khi Hachimi kiểm tra và hỏi cập nhật.

### Cập nhật bản dịch

Khi khởi động game, Hachimi sẽ tự động kiểm tra bản cập nhật, hoặc bạn cũng thể vào giao diện Hachimi và . Nếu có bản mới, bạn chỉ cần đồng ý tải về; bản dịch sẽ được áp dụng ngay mà không cần khởi động lại game.

---

## Nguồn dữ liệu & Bản quyền

- Dữ liệu gốc của trò chơi thuộc bản quyền của Cygames. project-v là dự án cộng đồng phi lợi nhuận và không liên kết dưới bất kỳ hình thức nào với nhà phát triển hoặc nhà phát hành trò chơi.
- Bản dịch giao diện tiếng Anh, từ điển nền và các asset UI được lấy từ [UmaTL / hachimi-tl-en](https://github.com/UmaTL/hachimi-tl-en) ([UmaTL](https://github.com/noccu/umamusu-translate)) cùng các cộng tác viên của họ.
- Theo điều khoản sử dụng dữ liệu của UmaTL:
  - Dữ liệu trong kho lưu trữ này không được phát hành theo giấy phép mã nguồn mở (open license).
  - Mọi dữ liệu dịch thuật thuộc quyền của các tác giả và nguồn đóng góp tương ứng; chỉ được phép tái sử dụng trong các dự án cộng đồng liên quan đến trò chơi khi có ghi nguồn đầy đủ và khác phạm vi mục tiêu với UmaTL.
  - Nghiêm cấm mọi hình thức sử dụng dữ liệu từ kho lưu trữ này cho mục đích huấn luyện, đánh giá hoặc phát triển các mô hình Machine Learning / AI tạo sinh (generative ML/AI).
