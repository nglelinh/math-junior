---
layout: thtt_article
title: "Câu lạc bộ: Cuộc chơi 2002 (Những số nào nhỉ?) — Giải đáp «Lịch sử toán ngắn gọn» — Sai lầm ở đâu?"
slug: "11-cau-lac-bo"
section: "Câu lạc bộ"
author: "Bính Nam Hà, VKT, Ngọc Hiển, Trần Ngọc Thắng"
issue: 306
month: "12"
year: 2002
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/306/11-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Cuộc chơi 2002: Ai biết nhiều hơn? — Những số nào nhỉ?

Toàn đang viết bài báo trên máy tính thì lỗi phần mềm làm biến mất tất cả các con số. Bạn hãy giúp Toàn điền lại các số sau:
- Năm ..., thời Lý Nhân Tông mở khoa thi Nho học tam trường đầu tiên ở nước ta; Lê Văn Thịnh đỗ thủ khoa kì thi đó.
- Năm ..., Nguyễn Quan Quang (Tam Sơn, Tiên Sơn, Bắc Ninh) đỗ Trạng nguyên — vị Trạng nguyên đầu tiên của Việt Nam.
- Năm ..., Nguyễn Hiền (Dương Á, Nam Thắng, Nam Trực, Nam Định) đỗ Trạng nguyên khi mới ... tuổi — Trạng nguyên trẻ tuổi nhất nước ta.
- Năm ..., Trịnh Tuệ (Sóc Biên, Vĩnh Lộc, Thanh Hóa) đỗ Trạng nguyên — vị Trạng nguyên cuối cùng của Khoa cử Việt Nam. Có tất cả ... khoa thi với ... Đình nguyên, trong đó có ... Trạng nguyên. Số Trạng nguyên phân theo quê quán các tỉnh: Bắc Ninh, Hải Dương, Hà Nội, Hà Tây, Hải Phòng, Hưng Yên, Nam Định, Bắc Giang, Thái Bình, Hà Tĩnh, Phú Thọ, Nghệ An, Thanh Hóa, Quảng Bình là bao nhiêu vị?

*(Bính Nam Hà)*

## Giải đáp: Lịch sử toán ngắn gọn

- **Theo nghĩa cổ điển:** Toán học là khoa học nghiên cứu về các quan hệ số lượng và hình dạng không gian trong thế giới khách quan, phát triển qua ba giai đoạn:
  1. Từ thời thượng cổ đến thế kỉ V TCN: *toán học kinh nghiệm* (chưa có lí luận).
  2. Từ thế kỉ V TCN đến đầu thế kỉ XVII: *toán học sơ cấp* (có lí luận, chưa có khái niệm biến số và hàm số).
  3. Từ đầu thế kỉ XVII đến cuối thế kỉ XIX: *toán học cao cấp* (xuất hiện biến số, hàm số và phương pháp tọa độ).
- **Theo nghĩa hiện đại:** Toán học là khoa học nghiên cứu các tập hợp với những khái niệm và tương quan cơ bản thỏa mãn một hệ tiên đề — tức nghiên cứu các *cấu trúc toán học*. Từ cuối thế kỉ XIX đến nay là giai đoạn *toán học hiện đại* với tính trừu tượng ngày càng cao.

*(VKT — ghi nhận bạn Lại Văn Thiết, K25A Toán – Tin ĐHSP Hà Nội 2 trả lời gần đúng nhất.)*

## Sai lầm ở đâu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

### Giải đáp bài: Đã phải là giá trị lớn nhất chưa?

Kết quả $\max M = \dfrac{3\sqrt{3}}{2}$ là **sai**, vì người giải suy từ $M \le \dfrac{3\sqrt{3}}{2}$ mà không kiểm tra xem có tồn tại **tam giác không nhọn** $ABC$ nào đạt dấu bằng hay không.

**Lời giải đúng:** Giả sử $\triangle ABC$ có $\widehat{A} \ge \dfrac{\pi}{2}$. Khi đó:
$$M = \sin A + \sin B + \sin C = \sin A + 2\cos\frac{A}{2}\cos\frac{B - C}{2} \le \sin A + 2\cos\frac{A}{2} \le 1 + 2\cos\frac{\pi}{4} = 1 + \sqrt{2}.$$
Dấu bằng xảy ra khi và chỉ khi $\cos\dfrac{B - C}{2} = 1$ và $\sin A = 1$, tức $\triangle ABC$ vuông cân tại $A$. Vậy giá trị lớn nhất của $M$ là $1 + \sqrt{2}$.

*(Ngọc Hiển)*

### Đã chính xác... chưa?

Liên nhờ Long chứng minh: *Với $a, b, c$ là độ dài ba cạnh tam giác, chứng minh:*
$$2(a^2 b^2 + b^2 c^2 + c^2 a^2) \le a^4 + b^4 + c^4 + abc(a + b + c) \qquad (1).$$

Long trình bày lời giải:
$$(1) \iff ab(2ab - c^2) + bc(2bc - a^2) + ca(2ca - b^2) \le a^4 + b^4 + c^4 \qquad (2).$$
Ta có $2ab - c^2 \le a^2 + b^2 - c^2 \Rightarrow ab(2ab - c^2) \le ab(a^2 + b^2 - c^2) \le \dfrac{(a^2 + b^2)(a^2 + b^2 - c^2)}{2} \qquad (3)$.
Tương tự:
$$bc(2bc - a^2) \le \frac{(b^2 + c^2)(b^2 + c^2 - a^2)}{2} \qquad (4), \qquad ca(2ca - b^2) \le \frac{(c^2 + a^2)(c^2 + a^2 - b^2)}{2} \qquad (5).$$
Cộng $(3), (4), (5)$ suy ra $(2)$ đúng, nên $(1)$ được chứng minh.

Các bạn thấy lời giải của Long đã chính xác chưa? Còn lời giải của bạn?

*(Trần Ngọc Thắng, SV K50A, khoa Toán – Tin, ĐHSP Hà Nội I)*
