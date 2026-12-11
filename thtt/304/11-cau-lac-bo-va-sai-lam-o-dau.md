---
layout: thtt_article
title: "Câu lạc bộ & Sai lầm ở đâu?"
slug: "11-cau-lac-bo-va-sai-lam-o-dau"
section: "Câu lạc bộ & Sai lầm ở đâu?"
author: "Bính Nam Hà, Vũ Thanh Thành, Ngọc Hiển, Nguyễn Bá Nam"
issue: 304
month: "10"
year: 2002
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/304/11-cau-lac-bo-va-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Cuộc chơi 2002: Ai biết nhiều hơn? — Lịch sử toán ngắn gọn

Bạn đọc báo Toán học Tuổi trẻ lâu rồi. Liệu bạn có điền tiếp được vào những chỗ còn bỏ trống dưới đây không nhỉ?

- Theo nghĩa cổ điển toán học là khoa học nghiên cứu về các $\dots$
- Toán học theo nghĩa đó đã phát triển qua ba giai đoạn:
  - Từ thời thượng cổ đến thế kỉ thứ 5 trước Công nguyên là giai đoạn $\dots$ (chưa có lí luận).
  - Từ thế kỉ thứ 5 trước Công nguyên đến đầu thế kỉ 17 là giai đoạn $\dots$ (có lí luận, chưa có khái niệm biến số và hàm số).
  - Từ đầu thế kỉ 17 đến cuối thế kỉ 19 là giai đoạn $\dots$ (có khái niệm biến số và hàm số, phương pháp tọa độ).
- Theo nghĩa hiện đại thì toán học là khoa học nghiên cứu về các $\dots$
- Từ cuối thế kỉ 19 toán học chuyển sang giai đoạn mới gọi là giai đoạn $\dots$

— **Bính Nam Hà**

## Kết quả: Ai - Thế nào?

1. Nhà khoa học Hy Lạp đó là **Clau Ptôlêmê** (Claudius Ptolemaeus, khoảng 85–165/178 sau CN), nhà thiên văn học, toán học, địa lí học phát triển mô hình vũ trụ địa tâm.
   - a) Nhà khoa học Ba Lan đó là **Nicôlai Côpecnic** (Nicolas Copernic, 1473–1543), người đề ra Hệ Nhật tâm.
   - b) Nhà khoa học Áo **Giôhan Kêple** (Johannes Kepler, 1571–1630), ngoài định luật quỹ đạo elip ông còn hai định luật: bán kính vectơ nối Mặt Trời tới hành tinh quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau; bình phương chu kì chuyển động của hành tinh tỉ lệ với lập phương bán trục lớn của quỹ đạo.
2. Thứ tự từ gần Mặt Trời nhất đến xa nhất của $5$ hành tinh và Trái Đất là: **sao Thủy, sao Kim, Trái Đất, sao Hỏa, sao Mộc, sao Thổ** (ngoài ra còn sao Thiên Vương, sao Hải Vương và sao Diêm Vương).
3. Trái Đất có dạng **elipxoit tròn xoay** hơi dẹt ở hai đầu: bán kính xích đạo $6378{,}16\text{ km}$, bán kính cực $6356{,}78\text{ km}$.

*(Các bạn được nhận quà tặng của THTT: Trần Thị Thu Hằng, Nguyễn Thị Mừng, Đường Hải Long, Đặng Xuân Cường, Lê Quang Đức).* — **Vũ Thanh Thành**

---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Lời giải có vấn đề gì không?

Chỗ sai trong lời giải là lập luận: *"Hàm số $y = \log_2(x + 1)$ đồng biến trên $(-1, +\infty)$, hàm số $y = \dfrac{2x}{3(x - 2)}$ nghịch biến trên $(-1, +\infty) \setminus \{2\}$, vì vậy PT $(2)$ nếu có nghiệm thì nghiệm đó là duy nhất."*

Thực ra hàm $y = \dfrac{2x}{3(x - 2)}$ gián đoạn tại $x = 2$, nên nó nghịch biến trên từng khoảng $(-1, 2)$ và $(2, +\infty)$ riêng biệt, do đó PT $(2)$ có tối đa hai nghiệm.

**Khắc phục sai lầm:** Xét tính đơn điệu trên hai khoảng $(-1, 2)$ và $(2, +\infty)$ ta suy ra PT $(2)$ có hai nghiệm là $x = 0$ và $x = 3$. Kết hợp lại, PT $(1)$ có hai nghiệm $x = 0,\; x = 3$.

*(Các bạn được nhận tặng phẩm kì này: Phạm Trọng Tiến, Phạm Văn Hoàng, Đỗ Thị Hải Yến, Lê Thành Lê, Đào Xuân Đức).* — **Ngọc Hiển**

## Đã phải là giá trị lớn nhất chưa?

**Bài toán:** *Tìm giá trị lớn nhất của biểu thức $M = \sin A + \sin B + \sin C$ với $A, B, C$ là ba góc của tam giác không nhọn $ABC$.*

**Lời giải như sau:** Trước hết ta chứng minh BĐT:
$$\sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4} \qquad (1)$$
Thật vậy:
$$(1) \iff \frac{1 - \cos 2A}{2} + \frac{1 - \cos 2B}{2} + (1 - \cos^2 C) \le \frac{9}{4} \iff -\cos(A + B)\cos(A - B) + (1 - \cos^2 C) \le \frac{5}{4}$$
$$\iff \cos^2 C - \cos C\cos(A - B) + \frac{1}{4} \ge 0 \qquad (2)$$
Đặt $\cos C = t$, tam thức $f(t) = t^2 - t\cos(A - B) + \dfrac{1}{4}$ có $\Delta_t = \cos^2(A - B) - 1 \le 0 \implies f(t) \ge 0$. Vậy BĐT $(2)$ đúng. Áp dụng BĐT Bunyakovsky cho $(1, 1, 1)$ và $(\sin A, \sin B, \sin C)$ ta có:
$$M = \sin A + \sin B + \sin C \le \sqrt{3(\sin^2 A + \sin^2 B + \sin^2 C)} \le \frac{3\sqrt{3}}{2}.$$
Suy ra GTLN của $M$ là $\dfrac{3\sqrt{3}}{2}$.

Bạn hãy cho biết ý kiến của mình về lời giải bài toán trên? Còn cách giải của bạn như thế nào?

— **Nguyễn Bá Nam** *(SV K26D Toán - Tin, ĐHSP Hà Nội 2, Xuân Hòa, Mê Linh, Vĩnh Phúc)*
