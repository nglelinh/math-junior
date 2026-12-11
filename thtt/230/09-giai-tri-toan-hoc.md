---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Viết số trong bàn cờ» — Tìm cửa vào và đường đi"
slug: "09-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Tuấn Đăng"
issue: 230
month: "08"
year: 1996
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/230/09-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/photos/giai-tri-toan-hoc.webp' | relative_url }}" alt="Giải trí toán học — THTT Số 230">
</figure>

## Giải đáp bài: Viết số trong bàn cờ

*Lời giải của Nguyễn Thị Nhung (7D, Phú Thứ, Kim Môn, Hải Hưng) — tổng hợp bởi Bình Phương*

Ta đã biết cách điền các số từ $1$ đến $16$ vào ma phương $4 \times 4$ sao cho tổng các số trên mỗi hàng ngang, mỗi cột dọc và hai đường chéo chính đều bằng $34$ (xem THTT số 7 (229)/1996, lời giải của Bùi Thu Hà, 4A, Minh Tân, Kim Môn, Hải Hưng):

| 16 | 2 | 3 | 13 |
| :---: | :---: | :---: | :---: |
| 5 | 11 | 10 | 8 |
| 9 | 7 | 6 | 12 |
| 4 | 14 | 15 | 1 |

Bàn cờ vua gồm $64$ ô ($32$ ô đen, $32$ ô trắng). Chia bàn cờ thành $16$ hình vuông nhỏ cỡ $2 \times 2$ (mỗi hình vuông $2 \times 2$ gồm $2$ ô đen và $2$ ô trắng xen kẽ nhau), rồi chép số ở mỗi ô của bảng $4 \times 4$ trên vào cả $4$ ô thuộc hình vuông $2 \times 2$ tương ứng của bàn cờ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-18-giai-tri-ban-co.svg' | relative_url }}" alt="Bàn cờ vua 8x8 điền các số từ 1 đến 16 thỏa mãn điều kiện bài toán">
  <figcaption>Cách điền số vào bàn cờ vua 8×8</figcaption>
</figure>

Cách điền này thỏa mãn trọn vẹn cả ba yêu cầu của đề bài:

1. Mỗi số từ $1$ đến $16$ xuất hiện đúng $4$ lần.
2. Tổng các số viết trong các ô trắng trên mỗi hàng ngang hay mỗi cột dọc đều bằng $34$, và đúng bằng tổng các số trong các ô đen của hàng hay cột đó.
3. Tổng các số trên mỗi đường chéo chính của bàn cờ đều bằng $2 \times 34 = 68$.

*Nhận xét (Bình Phương):* Bạn Võ Thế Duy (10A2, Trần Quốc Tuấn, Quảng Ninh) cũng có lời giải đúng với tổng trên mỗi đường chéo bằng $66$; bạn Nguyễn Hữu Thuần (11A3, Đông Hà, Quảng Trị) có lời giải với tổng các số trên mỗi đường chéo đều bằng $48$.

## Đề mới: Tìm cửa vào và đường đi

*Tuấn Đăng*

Một khu triển lãm có sơ đồ gồm $15$ phòng tròn xếp thành $5$ hàng theo hình tam giác như hình vẽ dưới đây, trong đó phòng có mũi tên là **lối ra**.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-19-giai-tri-trien-lam.svg' | relative_url }}" alt="Sơ đồ 15 phòng tròn của khu triển lãm với mũi tên lối ra">
  <figcaption>Sơ đồ khu triển lãm — Tìm cửa vào và đường đi</figcaption>
</figure>

Hãy tìm xem khu triển lãm có tối đa bao nhiêu **lối vào** để từ đó có thể đi qua tất cả các phòng, mỗi phòng đúng một lần, rồi tới lối ra?

> **Cùng bạn đọc (THVTT):** Khi gửi bài giải, các bạn cần ghi rõ địa chỉ vào từng bài; ngoài phong bì ghi rõ bài giải của số báo nào; không gửi bài của nhiều số báo chung trong một phong bì; không gấp bài phức tạp.
