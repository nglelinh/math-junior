---
layout: thtt_article
title: "Câu lạc bộ: Thi Vui Hè '99 — Sai lầm ở đâu?"
slug: "16-cau-lac-bo"
section: "Câu lạc bộ"
author: "Kihivi, Nguyễn Quang Hưng"
issue: 264
month: "06"
year: 1999
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/264/16-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Thi Vui Hè '99

Mùa hè đã sang. Bạn sẽ chơi hay học? Câu lạc bộ xin mời các bạn hãy tham gia cuộc thi Vui Hè 1999 với tinh thần chơi mà học. Đề thi gồm $6$ câu được đăng trong hai số tạp chí 264 và 265 (tháng 6 và 7). Kết quả cuộc thi sẽ công bố vào dịp đầu năm học mới. Bài dự thi của các bạn học sinh ngoài địa chỉ lớp, trường, huyện, thành, tỉnh; nhớ ghi cho địa chỉ nơi ở. Tất cả những ai yêu thích (dù không là học sinh) đều có thể tham gia dự thi, xin ghi rõ địa chỉ cơ quan hoặc nơi ở.

### Câu 1. Số trong câu nào?

Trong bảng ô vuông ở hình dưới, có những ô đã ghi một con số nào đó, có những ô bị tô màu và còn những ô trống.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-16-cau1-bang-o.svg' | relative_url }}" alt="Bảng ô vuông Câu 1 Thi Vui Hè 99">
  <figcaption>Bảng ô vuông Câu 1</figcaption>
</figure>

Bạn hãy điền vào các ô trống mỗi ô đúng một từ sao cho mỗi dòng trong bảng là một câu quen thuộc (đọc cả các số và các từ trong dòng).

### Câu 2. Đánh số các miền

Có $4$ đường tròn trên mặt phẳng chia mặt phẳng thành $11$ phần, trong đó có $10$ miền kín (như hình dưới). Các bạn thử đánh số từ $1$ đến $10$ vào trong các miền kín sao cho tổng các số trong mỗi hình tròn là như nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-16-cau2-bon-duong-tron.svg' | relative_url }}" alt="Bốn đường tròn chia mặt phẳng thành 10 miền kín">
  <figcaption>Hình vẽ Câu 2 — Đánh số các miền</figcaption>
</figure>

### Câu 3. Ghép hình

Khi ghép $4$ ô vuông bằng nhau được các hình chữ I, L, O, T, Z như hình dưới:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-16-cau3-tetromino.svg' | relative_url }}" alt="Năm hình ghép 4 ô vuông chữ I, L, O, T, Z">
  <figcaption>Các hình chữ I, L, O, T, Z</figcaption>
</figure>

Bạn hãy tìm nhiều cách để ghép $2$ hình, mỗi hình được ghép bởi hình chữ I, L, O, T, Z, thành một hình chữ nhật $5$ dòng $8$ cột (diện tích $40$ ô vuông).

---

## Sai lầm ở đâu?

### Kết quả số 262

Tất cả các "nhà phân tích" đều phát hiện đúng "bệnh" của lời giải 1 và khẳng định sự đúng đắn của lời giải 2.

Sai lầm của lời giải thứ hai, khi cho $\sqrt[3]{1 - 2\sqrt{6}} = \sqrt[6]{(1 - 2\sqrt{6})^2}$. Ta có thể thấy ngay $\sqrt[3]{1 - 2\sqrt{6}} < 0 < \sqrt[6]{(1 - 2\sqrt{6})^2}$. Cần lưu ý rằng:
$$\sqrt[6]{(1 - 2\sqrt{6})^2} = \sqrt[3]{|1 - 2\sqrt{6}|} = \sqrt[3]{2\sqrt{6} - 1}.$$

Vì quá nhiều bạn "trúng" nên xin "bốc thăm" để được $5$ bạn may mắn hơn: Nguyễn Hoàng Phương (8C, THCS chuyên Nguyễn Du, Buôn Ma Thuột); Nguyễn Trọng Quý (lớp T1D, ĐHSP TP Hồ Chí Minh); Bùi Hồng Phong (12A, THPT Nghĩa Hưng B, Nghĩa Hưng, Nam Định); Trần Quang Anh (9A, THCS Ngô Mây, Phù Cát, Bình Định); Vương Duy Hữu (7A, trường phổ thông dân tộc nội trú huyện Vị Xuyên, Hà Giang).

*KIHIVI*

### Kỳ này: Một tính chất mới của tam giác?

Với tam giác $ABC$ bất kì, ta có thể chứng minh được: $\cos A \cdot \cos B \cdot \cos C = -1$. Thật vậy: với điểm $O$ bất kì nằm trong tam giác, ta dựng các vectơ đơn vị $\vec{e}_1, \vec{e}_2, \vec{e}_3$ có gốc là $O$ và lần lượt vuông góc với $AB, AC, BC$. Khi đó ta có:
$$\vec{e}_1 \cdot \vec{e}_2 = |\vec{e}_1| \cdot |\vec{e}_2| \cdot \cos(\vec{e}_1, \vec{e}_2) = \cos(\pi - A) = -\cos A. \tag{1}$$

Tương tự:
$$\vec{e}_2 \cdot \vec{e}_3 = -\cos C \tag{2}$$
và
$$\vec{e}_3 \cdot \vec{e}_1 = -\cos B. \tag{3}$$

Nhân từng vế của $(1)$, $(2)$, $(3)$ có:
$$\cos A \cdot \cos B \cdot \cos C = -\vec{e}_1 \cdot \vec{e}_2 \cdot \vec{e}_2 \cdot \vec{e}_3 \cdot \vec{e}_3 \cdot \vec{e}_1 = -|\vec{e}_1|^2 \cdot |\vec{e}_2|^2 \cdot |\vec{e}_3|^2 = -1.$$

Phải chăng đây là tính chất mới trong tam giác?

*NGUYỄN QUANG HƯNG*
*(Lớp Toán 4A, ĐHSP Huế)*
