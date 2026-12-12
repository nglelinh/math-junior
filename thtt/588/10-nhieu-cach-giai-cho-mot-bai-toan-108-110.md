---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 108 – Đề bài toán 110)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-108-110"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Tri Phương – Khánh Bình – Nguyễn Thanh Hải"
issue: 588
month: 6
year: 2026
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/588/nhieu-cach-giai-cho-mot-bai-toan-108-110/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 108

*Giải phương trình nghiệm nguyên sau:* $$x^2 + xy - 2y + 1 = 0$$.

### Cách 1. Đưa về phương trình ước số

Với $$x \in \mathbb{Z}, y \in \mathbb{Z}$$ ta có:

$$x^2 + xy - 2y + 1 = 0 \Leftrightarrow x^2 - 4 + y(x - 2) = -5 \Leftrightarrow (x - 2)(x + y + 2) = -5 \quad (*).$$

Vì $$x, y \in \mathbb{Z}$$ nên $$x - 2 \in \mathbb{Z}, x + y + 2 \in \mathbb{Z}$$. Kết hợp với $$(*)$$ ta có $$4$$ trường hợp:

1. $$\left\{\begin{array}{l} x - 2 = -1 \\ x + y + 2 = 5 \end{array}\right. \Rightarrow (x; y) = (1; 2)$$.
2. $$\left\{\begin{array}{l} x - 2 = 1 \\ x + y + 2 = -5 \end{array}\right. \Rightarrow (x; y) = (3; -10)$$.
3. $$\left\{\begin{array}{l} x - 2 = -5 \\ x + y + 2 = 1 \end{array}\right. \Rightarrow (x; y) = (-3; 2)$$.
4. $$\left\{\begin{array}{l} x - 2 = 5 \\ x + y + 2 = -1 \end{array}\right. \Rightarrow (x; y) = (7; -10)$$.

Vậy các nghiệm nguyên của phương trình đã cho là: $$(1; 2); (-3; 2); (3; -10); (7; -10)$$.

### Cách 2. Đưa về phương trình ước số (tạo hiệu hai bình phương)

Với $$x, y \in \mathbb{Z}$$ ta có:

$$x^2 + xy - 2y + 1 = 0 \Leftrightarrow 4x^2 + 4xy - 8y + 4 = 0 \Leftrightarrow (4x^2 + 4xy + y^2) - (y^2 + 8y + 16) = -20$$

$$\Leftrightarrow (2x + y)^2 - (y + 4)^2 = -20 \Leftrightarrow (x - 2)(x + y + 2) = -5.$$

Đến đây giải tiếp như cách 1.

### Cách 3. Sử dụng điều kiện chính phương của biệt thức Delta

Xét phương trình $$x^2 + xy - 2y + 1 = 0 \quad (1)$$ là phương trình bậc hai theo ẩn $$x$$, ta có $$\Delta = y^2 + 8y - 4$$. Phương trình (1) có nghiệm nguyên khi và chỉ khi $$\Delta = k^2$$ ($$k \in \mathbb{N}$$):

$$y^2 + 8y - 4 = k^2 \Leftrightarrow (y + 4)^2 - k^2 = 20 \Leftrightarrow (y - k + 4)(y + k + 4) = 20 \quad (*).$$

Do $$(y - k + 4) + (y + k + 4) = 2(y + 4)$$ chẵn và $$y - k + 4 \le y + k + 4$$, chỉ xảy ra hai trường hợp:

- TH1: $$\left\{\begin{array}{l} y - k + 4 = -10 \\ y + k + 4 = -2 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} y = -10 \\ k = 4. \end{array}\right.$$ Với $$y = -10$$ ta có $$x^2 - 10x + 21 = 0 \Leftrightarrow x \in \{3; 7\}$$.
- TH2: $$\left\{\begin{array}{l} y - k + 4 = 2 \\ y + k + 4 = 10 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} y = 2 \\ k = 4. \end{array}\right.$$ Với $$y = 2$$ ta có $$x^2 + 2x - 3 = 0 \Leftrightarrow x \in \{1; -3\}$$.

Vậy tất cả các nghiệm nguyên là $$(1; 2); (-3; 2); (3; -10); (7; -10)$$.

### Cách 4. Biểu diễn ẩn này theo ẩn kia

Ta có $$y(2 - x) = x^2 + 1 \quad (*)$$.
- Với $$x = 2$$: $$x^2 + 1 = 0$$ (vô nghiệm).
- Với $$x \ne 2$$: $$y = \dfrac{x^2 + 1}{2 - x} = -x - 2 - \dfrac{5}{x - 2}$$.

Để $$y \in \mathbb{Z}$$ cần và đủ $$\dfrac{5}{x - 2} \in \mathbb{Z} \Leftrightarrow x - 2 \in \{-5; -1; 1; 5\} \Leftrightarrow x \in \{-3; 1; 3; 7\}$$. Suy ra các nghiệm nguyên $$(1; 2); (-3; 2); (3; -10); (7; -10)$$.

### Cách 5. Vận dụng định lí Viète

Xem phương trình $$x^2 + xy - 2y + 1 = 0$$ là phương trình bậc hai theo ẩn $$x$$, giả sử có hai nghiệm $$x_1, x_2$$. Theo Viète:

$$\left\{\begin{array}{l} x_1 + x_2 = -y \\ x_1 x_2 = -2y + 1. \end{array}\right.$$

Khử $$y$$ suy ra $$x_1 x_2 - 2(x_1 + x_2) = 1 \Leftrightarrow (x_1 - 2)(x_2 - 2) = 5$$. Giải hai trường hợp:
- TH1: $$x_1 - 2 = -1, x_2 - 2 = -5 \Rightarrow x_1 = 1, x_2 = -3, y = 2$$.
- TH2: $$x_1 - 2 = 1, x_2 - 2 = 5 \Rightarrow x_1 = 3, x_2 = 7, y = -10$$.

Vậy các nghiệm nguyên của phương trình là $$(1; 2); (-3; 2); (3; -10); (7; -10)$$.

*Nguyễn Tri Phương (GV THCS Nhơn Mỹ, An Nhơn, Bình Định)*

*Nhận xét (Khánh Bình, Hà Nội):* Kỳ này chỉ có bạn Vũ Đức Duy (phường Bình Lợi Trung, TP. Hồ Chí Minh) tham gia giải và đóng góp $$2$$ cách giải giống với tác giả bài toán.

## Đề bài toán 110

*Mời các bạn gửi lời giải Bài toán 110 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30/7/2026.*

**Bài toán 110.** *Đội thanh niên tình nguyện của một trường gồm có $$2$$ học sinh lớp $$A$$, $$4$$ học sinh lớp $$B$$ và $$6$$ học sinh lớp $$C$$. Trong đợt tham gia tiếp sức mùa thi, họ đứng ngẫu nhiên thành một hàng ngang để chụp ảnh kỷ niệm. Tính xác suất mà đứng giữa hai học sinh lớp $$A$$ không có học sinh lớp $$C$$.*

*Nguyễn Thanh Hải (GV THPT Triệu Sơn 4, Thanh Hóa)*
