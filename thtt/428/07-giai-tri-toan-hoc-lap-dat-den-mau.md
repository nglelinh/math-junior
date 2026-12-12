---
layout: thtt_article
title: "Lắp đặt đèn màu & Giải đáp (Đề đăng trên THTT số 425)"
slug: "07-giai-tri-toan-hoc-lap-dat-den-mau"
section: "Giải trí toán học"
author: "Hoàng Nguyễn, Đan Quỳnh"
issue: 428
month: "02"
year: 2013
magazine_pages: "11"
pages: "11"
lang: vi
permalink: /thtt/428/07-giai-tri-toan-hoc-lap-dat-den-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/photos/header-giai-tri-toan-hoc.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

## Lắp đặt đèn màu

Để chuẩn bị đón Xuân Quý Tỵ, bạn Mai làm một khung đa diện (hình thập nhị diện đều) như hình vẽ (các cạnh phía trước vẽ nét đậm). Bạn Mai dự định lắp ở mỗi đỉnh một bóng đèn màu và đi một đường dây điện theo các cạnh nối tất cả các bóng đèn, bắt đầu ở đỉnh $A$ và kết thúc ở đỉnh $B$, sao cho đường dây đi qua mỗi đỉnh đúng một lần. Bạn Mai đã đặt dây ở đoạn $AC$ và muốn đi tiếp đến đỉnh $D$, rồi theo đoạn $DB$ tới đỉnh $B$. Hãy giúp bạn Mai đặt đường dây điện và tìm xem có bao nhiêu cách đặt như thế.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-07-da-dien-den-mau.svg' | relative_url }}" alt="Khung đa diện lắp đặt đèn màu">
  <figcaption>Khung đa diện (cạnh phía trước vẽ nét đậm)</figcaption>
</figure>

*Hoàng Nguyễn*

## Giải đáp *(Đề đăng trên THTT số 425, tháng 11 năm 2012)*

### Bài 1. Đếm số theo vòng tròn

Đánh số thứ tự các học sinh đứng theo chiều kim đồng hồ là $1, 2, \dots, n$:
- Nếu $n = 2m$ và bạn số $1$ đếm $1$: sau một vòng còn lại $m$ bạn mang số lẻ; ở vòng sau bạn số $k$ ($1 \le k \le m$) ứng với số $2k - 1$ ở vòng trước, và bạn số $1$ tiếp tục đếm $1$.
- Nếu $n = 2m + 1$ và bạn số $1$ đếm $1$: sau một vòng còn $m + 1$ bạn mang số lẻ; ở vòng sau bạn số $1$ đếm $1$ ứng với bạn số $n = 2m + 1$ vòng trước, còn bạn số $k$ ($2 \le k \le m + 1$) ứng với số $2k - 3$ vòng trước.

Số lượng bạn qua các vòng lần lượt là: $60 \to 30 \to 15 \to 8 \to 4 \to 2 \to 1$. Truy ngược từ bạn còn lại cuối cùng $A$: từ vòng 6 về vòng 4 (đều chẵn), $A$ luôn mang số $1$; ở vòng 3 ($15$ bạn, lẻ), $A$ mang số $15$; ở vòng 2 ($30$ bạn, chẵn), $A$ mang số $2 \cdot 15 - 1 = 29$; ở vòng 1 ($60$ bạn, chẵn), $A$ mang số $2 \cdot 29 - 1 = 57$. Vậy bạn mang số $57$ (tính từ lớp trưởng số $1$) là người ở lại cuối cùng.

*Nhận xét:* Tuyên dương bạn Nguyễn Văn Tuyến (11A1, THPT Lương Ngọc Quyến, Thái Nguyên) đã giải đúng bài này.

### Bài 2. Bài toán về Ngày Nhà giáo Việt Nam

Với mọi số nguyên $n > 2$ và $2 \le k \le n - 1$, ta có $k(n - k + 1) = (n - k)(k - 1) + n > n$. Từ đó

$$(n!)^2 = (1 \cdot n)\bigl(2(n - 1)\bigr)\bigl(3(n - 2)\bigr)\cdots\bigl((n - 1)\cdot 2\bigr)(n \cdot 1) > n^2 \cdot n^{n-2} = n^n.$$

Áp dụng với $n = 20112012$ suy ra $(20112012!)^2 > (20112012)^{20112012}$.

*Nhận xét:* Tuyên dương bạn Phan Thanh Hào (9A1, THCS Bùi Thị Xuân, Quy Nhơn, Bình Định) đã giải đúng bài này.

*Đan Quỳnh*
