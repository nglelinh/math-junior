---
layout: thtt_article
title: "Ma phương Đô-mi-nô"
slug: "08-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Vân Khanh"
issue: 349
month: "07"
year: 2006
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/349/08-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

*(Giải đáp đề đăng trên THTT số 347 tháng 5.2006)*

Xét ma phương đô-mi-nô gồm $8$ quân bài xếp thành bảng $4 \times 4$ với kí hiệu số dấu tròn trong từng ô như Hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gtth-hinh-1.svg' | relative_url }}" alt="Hình 1 — Kí hiệu các ô của ma phương đô-mi-nô">
  <figcaption>Hình 1</figcaption>
</figure>

Điều kiện: $1 \le a_i \le 6$, $1 \le b_i \le 6$ mà $(a_i, b_i) \neq (a_j, b_j)$ và $(a_i, b_i) \neq (b_j, a_j)$ với mọi $i \neq j$ ($i, j \in \{1, 2, 3, 4, 5, 6, 7, 8\}$).

1. Giả sử có số $6$ nằm ở một ô nào đó, chẳng hạn $a_4 = 6$, thì bắt buộc $a_1 = a_2 = a_3 = b_4 = a_8 = b_8 = 1$. Từ đó suy ra $b_1, b_2, b_3$ đôi một khác nhau và lớn hơn $1$, dẫn tới $b_4 + b_1 + b_2 + b_3 \ge 1 + 2 + 3 + 4 = 10 > 9$, trái giả thiết. Vậy không có ô vuông nào chứa $6$ dấu tròn.

2. Vì $9 = 1 + 1 + 2 + 5 = 1 + 1 + 3 + 4 = 1 + 2 + 2 + 4 = 1 + 2 + 3 + 3 = 2 + 2 + 2 + 3$, mỗi hàng và mỗi cột của ma phương chỉ có thể lấy từ năm bộ bốn số này.

- Trường hợp $a_1 = b_1 = a_5 = 2, b_5 = 3$ không xảy ra: nếu $a_2 + b_2 = 4$ thì $a_2 = 3, b_2 = 1$ và $a_3 = a_4 = 2, b_3 = b_4 = 3$ (trùng quân bài, trái giả thiết); nếu $a_2 + b_2 = 5$ cũng không tìm được $a_3, b_3, a_4, b_4$ thỏa mãn.
- Tương tự, trường hợp $a_1 = 1, b_1 = 2, a_5 = b_5 = 3$ cũng bị loại.

Chọn các bộ $(a_1, b_1, a_5, b_5)$ lần lượt là $(1, 1, 2, 5)$; $(1, 1, 3, 4)$; $(1, 2, 2, 4)$ ta thu được các nghiệm minh họa ở Hình 2, Hình 3 và Hình 4.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gtth-hinh-234.svg' | relative_url }}" alt="Hình 2, Hình 3, Hình 4 — Các nghiệm ma phương đô-mi-nô">
  <figcaption>Hình 2, Hình 3, Hình 4</figcaption>
</figure>

- Ở Hình 2 hoặc Hình 3 có thể chọn $(a_2, b_2, a_3, b_3)$ là $(1, 4, 3, 2)$, $(2, 3, 4, 1)$ hoặc $(3, 2, 4, 1)$; trong mỗi trường hợp đều có thể đổi chỗ $(a_6, b_6)$ với $(a_7, b_7)$.
- Ở Hình 4 còn có thể chọn $(a_2, b_2, a_3, b_3) = (2, 2, 3, 1)$, và cũng có thể đổi chỗ $(a_6, b_6)$ với $(a_7, b_7)$.

**Các bạn lập luận chặt chẽ và chỉ ra nhiều nghiệm:** Nguyễn Văn Huyên (Bắc Ninh), Ngô Thị Phương Trinh (Bà Rịa – Vũng Tàu), Trần Thế Phúc (Hải Dương), Lê Tiến Cường (Hà Nội), Dương Văn An (Bà Rịa – Vũng Tàu).
