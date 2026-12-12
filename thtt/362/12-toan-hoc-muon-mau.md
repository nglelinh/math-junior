---
layout: thtt_article
title: "Phân chia tam giác thành các tam giác bằng nhau & Giải đáp bài «Phân chia một đa giác theo đường chéo»"
slug: "12-toan-hoc-muon-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 362
month: "08"
year: 2007
magazine_pages: "30–31"
pages: "30–31"
lang: vi
permalink: /thtt/362/12-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/photos/banner-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Phân chia tam giác thành các tam giác bằng nhau

Ta luôn có thể phân chia một tam giác cho trước thành $n^2$ ($n \in \mathbb{N}^*$) tam giác nhỏ bằng nhau bằng cách chia mỗi cạnh của tam giác thành $n$ đoạn thẳng bằng nhau, rồi qua các điểm chia kẻ các đường thẳng song song với các cạnh của tam giác (với $n = 3$, xem Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/muon-mau-tam-giac.svg' | relative_url }}" alt="Hình 1 — Phân chia tam giác thành 9 tam giác bằng nhau">
  <figcaption>Hình 1</figcaption>
</figure>

Nhưng nếu số tam giác cần phân chia khác $n^2$ thì sao? Trong trường hợp tam giác vuông, ta có thể tìm được nhiều cách phân chia thú vị hơn.

**Dành cho bạn đọc:**

1. Cho tam giác $ABC$ vuông tại $A$ với $AB = 3\text{ cm}$ và $AC = 5\text{ cm}$. Hãy trình bày cách phân chia tam giác $ABC$ thành $34$ tam giác bằng nhau.
2. Hãy khái quát hóa bài toán trên và cho lời giải.

## Giải đáp bài «Phân chia một đa giác theo đường chéo»

*(Đề đăng trong Toán học và Tuổi trẻ số 359, tháng 5/2007)*

Để giải bài toán, trước hết ta chứng minh bổ đề sau:

**Bổ đề.** *Nếu vẽ $n$ đường chéo của một đa giác lồi sao cho chúng đôi một cắt nhau tại $k$ điểm nằm ở miền trong đa giác (không có quá hai đường chéo nào đồng quy tại một điểm bên trong đa giác) thì số miền đa giác rời nhau được phân chia ra bằng*

$$s_n = 1 + n + k.$$

**Chứng minh.** Ta chứng minh bằng phương pháp quy nạp theo $n$.

- Với $n = 2$ và $k = 1$, hai đường chéo cắt nhau tại $1$ điểm bên trong đa giác chia đa giác thành $s_2 = 4 = 1 + 2 + 1$ miền. Công thức đúng.
- Giả sử công thức đúng với $n$ đường chéo có $k$ giao điểm bên trong, tức là $s_n = 1 + n + k$.
- Xét thêm đường chéo thứ $n + 1$. Giả sử đường chéo này cắt $n$ đường chéo đã vẽ tại $h$ điểm phân biệt ở bên trong đa giác. Khi đó $h$ giao điểm này chia đường chéo thứ $n + 1$ thành $h + 1$ đoạn nhỏ, mỗi đoạn nằm trọn trong một miền cũ và chia miền đó thành hai miền mới. Do vậy số miền tăng thêm đúng $h + 1$:

$$s_{n+1} = s_n + (h + 1) = (1 + n + k) + h + 1 = 1 + (n + 1) + (k + h).$$

Vì tổng số giao điểm bên trong đa giác lúc này là $k + h$, công thức đúng với $n + 1$. Theo nguyên lí quy nạp toán học, bổ đề được chứng minh.

**Áp dụng vào bài toán:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/muon-mau-da-giac-24.svg' | relative_url }}" alt="Hình 2 — Đa giác đều 24 cạnh với 10 đường chéo">
  <figcaption>Hình 2</figcaption>
</figure>

1. Xét đa giác đều $24$ cạnh với $n = 10$ đường chéo đã vẽ như trên Hình 2. Trong $10$ đường chéo này, có $7$ đường chéo (xuất phát từ $A_1, A_2, A_3, A_4, A_5, A_6, A_7$) đôi một cắt nhau và mỗi đường chéo trong nhóm $7$ đường này đều cắt cả $3$ đường chéo còn lại (xuất phát từ $A_8, A_9, A_{15}$), còn $3$ đường chéo sau không cắt nhau bên trong đa giác. Do đó số giao điểm bên trong đa giác là:

$$k = C_7^2 + 7 \cdot 3 = 21 + 21 = 42.$$

Áp dụng bổ đề, số miền đa giác được phân chia ra là:

$$s_{10} = 1 + 10 + 42 = 53.$$

2. Với $n = 10$ đường chéo bất kì của đa giác lồi sao cho không có ba đường chéo nào đồng quy bên trong đa giác, số giao điểm bên trong đa giác đạt tối đa khi mọi cặp đường chéo đều cắt nhau bên trong đa giác, tức là $k_{\max} = C_{10}^2 = 45$. Khi đó số miền tối đa tạo thành là:

$$\max s_{10} = 1 + 10 + 45 = 56.$$

**Các bạn có lời giải tốt:** Dương Văn An (lớp 11A1, THPT Châu Thành, Bà Rịa – Vũng Tàu), Trần Văn Hạnh (lớp 10A5, THPT Ninh Giang, Hải Dương).
