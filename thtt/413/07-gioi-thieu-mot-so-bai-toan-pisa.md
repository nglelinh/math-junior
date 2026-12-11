---
layout: thtt_article
title: "Giới thiệu một số bài toán của Chương trình đánh giá học sinh Quốc tế (PISA)"
slug: "07-gioi-thieu-mot-so-bai-toan-pisa"
section: "Nhìn ra thế giới"
author: "Nguyễn Hải Châu (Phó Vụ trưởng Vụ Giáo dục Trung học, Bộ Giáo dục và Đào tạo)"
issue: 413
month: "11"
year: 2011
magazine_pages: "13–15, 28"
pages: "13–15, 28"
lang: vi
permalink: /thtt/413/07-gioi-thieu-mot-so-bai-toan-pisa/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/photos/header-nhin-ra-the-gioi.webp' | relative_url }}" alt="Nhìn ra thế giới">
</figure>

PISA (*Programme for International Student Assessment* — Chương trình đánh giá học sinh Quốc tế) đánh giá kiến thức và kĩ năng của học sinh ở độ tuổi 15 nhằm xem các em đã sẵn sàng cho các tình huống thực tiễn sau bậc giáo dục bắt buộc hay chưa. Chương trình tổ chức theo chu kì 3 năm một lần với sự tham gia của khoảng 70 quốc gia.

Nội dung đánh giá của PISA hướng vào "năng lực phổ thông" (*literacy*), không chỉ bó hẹp trong chương trình giáo dục quốc gia. Mỗi bài toán PISA gắn với một tình huống thực tiễn, gồm ba phần: tiêu đề, phần đề dẫn mô tả bối cảnh và các câu hỏi giải quyết vấn đề. Dưới đây là 4 dạng bài toán PISA tiêu biểu.

---

### Thí dụ 1. Diện tích lục địa

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/photos/pisa-chau-nam-cuc.webp' | relative_url }}" alt="Bản đồ Châu Nam Cực kèm thước tỉ lệ ki-lô-mét">
  <figcaption>Bản đồ Châu Nam Cực</figcaption>
</figure>

**Câu hỏi.** Dựa vào bản đồ Châu Nam Cực và thước tỉ lệ kèm theo, hãy ước lượng diện tích lục địa này và giải thích cách tính (có thể vẽ thêm hình phụ trực tiếp trên bản đồ).

**Gợi ý và lược giải.** Để ước lượng diện tích một miền không có dạng hình học chuẩn, ta chọn một hoặc vài hình cơ bản (hình tròn, hình chữ nhật, hình tam giác) xấp xỉ phủ kín miền đó, đo kích thước theo tỉ lệ bản đồ rồi tính tổng diện tích.

**Kết quả.** Giá trị chấp nhận nằm trong khoảng từ $12\,000\,000\text{ km}^2$ đến $18\,000\,000\text{ km}^2$.

---

### Thí dụ 2. Ngọn đèn hải đăng

Đèn hải đăng phát ra tín hiệu sáng – tối lặp lại đều đặn theo một chu kì cố định. Biểu đồ dưới đây minh họa một mẫu tín hiệu phát sáng theo thời gian (đơn vị giây).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/07-den-hai-dang.svg' | relative_url }}" alt="Biểu đồ tín hiệu sáng tối của ngọn đèn hải đăng">
  <figcaption>Biểu đồ tín hiệu ngọn đèn hải đăng</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/photos/pisa-hai-dang.webp' | relative_url }}" alt="Minh họa ngọn đèn hải đăng">
  <figcaption>Đèn hải đăng</figcaption>
</figure>

**Câu hỏi.** Hãy vẽ biểu đồ biểu diễn tín hiệu của một ngọn đèn hải đăng phát sáng $30$ giây trong mỗi phút và có chu kì đúng bằng $6$ giây.

**Gợi ý và lược giải.** Trong mỗi chu kì $6$ giây (đánh số các giây $1, 2, 3, 4, 5, 6$), đèn sáng $3$ giây và tối $3$ giây. Có tất cả $18$ cách sắp xếp thỏa mãn chu kì cơ bản đúng bằng $6$ giây:

- **Trường hợp 1 (nháy sáng 3 lần, mỗi lần 1 giây):** Có $2$ cách, tương ứng các giây sáng là $(1; 3; 6)$ và $(1; 4; 6)$. Lưu ý $(1; 3; 5)$ và $(2; 4; 6)$ bị loại vì khi đó chu kì thu gọn còn $2$ giây.
- **Trường hợp 2 (nháy sáng 2 lần: một lần 1 giây và một lần 2 giây):** Có $12$ cách: $(1; 34)$, $(1; 45)$, $(1; 56)$, $(2; 45)$, $(2; 56)$, $(3; 56)$, $(12; 4)$, $(12; 5)$, $(12; 6)$, $(23; 5)$, $(23; 6)$, $(34; 6)$.
- **Trường hợp 3 (sáng liên tục 1 lần dài 3 giây):** Có $4$ cách: $(123)$, $(234)$, $(345)$, $(456)$.

---

### Thí dụ 3. Lái xe

Kelly lái xe đi chơi; trên đường bất ngờ có một con chó chạy ngang trước đầu xe nên cô phải phanh gấp để tránh rồi quay trở về nhà. Đồ thị dưới đây ghi lại vận tốc của xe theo thời gian từ 9:00 đến 9:12.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/07-kelly-lai-xe.svg' | relative_url }}" alt="Đồ thị vận tốc theo thời gian của xe Kelly">
  <figcaption>Kelly lái xe</figcaption>
</figure>

**Câu hỏi.** Từ đồ thị, hãy xác định xem quãng đường về nhà của Kelly có ngắn hơn quãng đường cô đã đi từ nhà đến chỗ gặp con chó hay không và giải thích vì sao.

**Gợi ý và lược giải.**
- Thời gian đi từ nhà đến nơi xảy ra sự cố (9:00–9:06) và thời gian quay về nhà (9:06–9:12) đều là $6$ phút.
- Trên đồ thị, vận tốc trung bình ở lượt đi lớn hơn lượt về.
- Mỗi ô lưới biểu thị quãng đường $12\text{ km/h} \times \dfrac{1}{60}\text{ h} = 0{,}2\text{ km}$. Đếm số ô dưới đồ thị cho quãng đường lượt đi là $4{,}7\text{ km}$ và quãng đường lượt về là $2{,}9\text{ km}$. Vậy đoạn đường về nhà ngắn hơn.

---

### Thí dụ 4. Phát triển chiều cao

Đồ thị dưới đây biểu diễn chiều cao trung bình năm 1998 của nam và nữ thanh niên Hà Lan từ 10 đến 20 tuổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/07-phat-trien-chieu-cao.svg' | relative_url }}" alt="Đồ thị chiều cao trung bình nam và nữ Hà Lan năm 1998">
  <figcaption>Chiều cao trung bình của nam và nữ thanh niên Hà Lan năm 1998</figcaption>
</figure>

**Câu hỏi.** Hãy giải thích vì sao đồ thị cho thấy sau $12$ tuổi, tốc độ tăng chiều cao trung bình của nữ chậm lại và tăng chậm hơn so với nam.

**Gợi ý và lược giải.**

Xét các hàm số $f(x), g(x)$ liên tục trên $D = [a; b]$, có đạo hàm trên $(a; b)$ và đồng biến trên $[a; b]$; kí hiệu $M = [c; d] \subset D$.

a) Hàm số $f(x)$ gọi là *tăng nhanh* (hoặc *tăng chậm*) trên $M$ nếu với mọi $u < v$, $t > 0$ sao cho $u, v, u + t, v + t \in M$, ta có

$$f(u + t) - f(u) < f(v + t) - f(v) \quad \bigl(\text{hoặc } f(u + t) - f(u) > f(v + t) - f(v)\bigr).$$

- **Mệnh đề.** $f(x)$ tăng nhanh (hoặc tăng chậm) trên $M$ khi và chỉ khi $f'(x)$ tăng (hoặc giảm) trên $M$.
- **Ý nghĩa hình học.** Độ dốc (hệ số góc tiếp tuyến) của đồ thị tăng lên (hoặc giảm xuống).

b) Hàm số $f(x)$ gọi là *tăng nhanh hơn* $g(x)$ trên $M$ nếu với mọi $u, t > 0$ ($u, u + t \in M$) ta có $f(u + t) - f(u) > g(u + t) - g(u)$.

- **Mệnh đề.** $f(x)$ tăng nhanh hơn $g(x)$ trên $M$ khi và chỉ khi $f'(x) > g'(x)$ trên $M$ (độ dốc đồ thị $f$ lớn hơn độ dốc đồ thị $g$ tại mọi điểm thuộc $M$).

c) Xét hàm số $h(x)$ đồng biến trên $D$ và hai đoạn $M = [c; d]$, $K = [p; q]$ ($p = c + r, q = d + r, r \ne 0$). Ta nói $h(x)$ tăng trên $M$ chậm hơn tăng trên $K$ nếu với mọi $u, v, t > 0$ ($u, u + t \in M$, $v = u + r$, $v + t \in K$) ta có $h(u + t) - h(u) < h(v + t) - h(v)$, tương đương $h'(x) < h'(x + r)$ với mọi $x \in M$. (Khi $M, K$ khác độ dài, chẳng hạn $K$ dài hơn $M$, xét một đoạn con thích hợp $L \subset K$.)

Áp dụng vào đồ thị:
- Sau $12$ tuổi, độ dốc đường cong của nữ giảm dần nên tỉ lệ tăng chiều cao trung bình của nữ chậm lại.
- Sau $12$ tuổi, độ dốc đường cong của nữ nhỏ hơn đường cong của nam nên chiều cao trung bình của nữ tăng chậm hơn nam.

*Chú thích.* Ở bậc phổ thông, học sinh chỉ cần nhận biết trực quan qua độ dốc của đồ thị để trả lời; các mệnh đề giải tích ở trên nhằm làm rõ bản chất toán học của vấn đề.
