---
layout: thtt_article
title: "Giải đáp Cuộc thi vui Giải trí ngày hè — đợt 1"
slug: "17-giai-dap-cuoc-thi-vui-giai-tri-ngay-he-dot-1"
section: "Bìa 3"
author: "THTT"
issue: 375
month: "09"
year: 2008
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/375/17-giai-dap-cuoc-thi-vui-giai-tri-ngay-he-dot-1/
---

*Cuộc thi vui **Giải trí ngày hè** gồm sáu bài đố vui đăng trên THTT số 371 (5/2008) và số 372 (6/2008). Dưới đây là đáp án ba bài của đợt thứ nhất; đáp án đợt hai và danh sách đoạt giải sẽ đăng trên THTT số 376 (10/2008).*

## Bài 1. Quả bóng

Gọi số lục giác đều, số ngũ giác đều, số cạnh và số đỉnh của quả bóng theo thứ tự là $m, n, c, d$. Xét số cạnh của các ngũ giác đều và các lục giác đều ta có $5n = 3m$. Có tất cả $5n + 6m$ cạnh (cũng là số đỉnh) của các mảnh da.

Mỗi cạnh của quả bóng là cạnh chung của hai mảnh da, mỗi đỉnh của quả bóng là đỉnh chung của ba mảnh da nên có

$$2c = 3d = 5n + 6m = 15n = 9m.$$

Từ các hệ thức trên, chỉ cần tìm được $n$ (hoặc $m$) là tính được các giá trị còn lại:

- **Cách 1.** Khi nối từng cặp hai tâm gần nhau nhất của các hình lục giác đều trên quả bóng bằng các đoạn thẳng thì ta được khối đa diện 12 mặt mà các mặt là các ngũ giác đều bằng nhau (Hình 1), nên $n = 12$. Từ $5n = 3m$ suy ra $m = 20$ (bằng số đỉnh của khối đa diện này). Từ đó $c = 90, d = 60$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/17-hinh-1.svg' | relative_url }}" alt="Hình 1 — Khối đa diện đều 12 mặt ngũ giác">
  <figcaption>Hình 1</figcaption>
</figure>

- **Cách 2.** Khi nối từng cặp hai tâm gần nhau nhất của các hình ngũ giác đều trên quả bóng bằng các đoạn thẳng thì ta được khối đa diện 20 mặt mà các mặt là các tam giác đều bằng nhau (Hình 2), nên $m = 20$. Từ $5n = 3m$ suy ra $n = 12$. Từ đó $c = 90, d = 60$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/17-hinh-2.svg' | relative_url }}" alt="Hình 2 — Khối đa diện đều 20 mặt tam giác">
  <figcaption>Hình 2</figcaption>
</figure>

## Bài 2. Ghép thành hình vuông

Chú ý rằng $2^2 + 3^2 + 6^2 = 7^2$ nên ta có thể phân chia hình vuông kích thước $6 \times 6\text{ (dm)}$ thành ba mảnh rồi ghép với hai hình vuông kích thước $2 \times 2\text{ (dm)}$ và $3 \times 3\text{ (dm)}$ để được hình vuông $7 \times 7\text{ (dm)}$ như ở Hình 3. Có nhiều cách ghép với số mảnh ít nhất là năm mảnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/17-hinh-3.svg' | relative_url }}" alt="Hình 3 — Ghép ba hình vuông 2x2, 3x3 và 6x6 thành hình vuông 7x7 từ 5 mảnh">
  <figcaption>Hình 3</figcaption>
</figure>

## Bài 3. Biển số xe buýt

Do biển số xe bị xoay ngược mà vẫn nhìn thành một số nên các chữ số của số xe có thể là $0, 1, 6, 8, 9$.

Xe mang biển số có không quá ba chữ số nên số chính phương mà nhà toán học nhìn thấy có thể là: $1; 9; 16; 81; 100; 169; 196; 900$ hoặc $961$.

Tương ứng số xe có thể là: $1; 6; 91; 18; 001; 691; 961; 006$ hoặc $196$.

Thử lại giả thiết ta thấy số cần tìm là **$18$**.
