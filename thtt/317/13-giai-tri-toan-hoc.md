---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Viết số nào?» — Từ độ dài đoán thể tích"
slug: "13-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Hồng Quang, Vân Khanh"
issue: 317
month: "11"
year: 2003
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/317/13-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài: Viết số nào?

*(Theo bạn Nguyễn Nam Hải, 10A1, THPT chuyên Hà Nam, Tx. Phủ Lý, Hà Nam)*

Trong các số kiểu chữ in Ả-rập có $5$ số mà khi nhìn từ hai phía đối diện đều có nghĩa là $0, 1, 6, 8, 9$. Gọi số có $4$ chữ số Tính viết là $\overline{abcd}$ và số có $4$ chữ số Toán nhìn thấy là $\overline{mnpq}$ ($a, d, m, q \ne 0$); $a, b, c, d, m, n, p, q$ nhận một trong $5$ số: $0, 1, 6, 8, 9$. Đặt $A = \overline{abcd} - \overline{mnpq}$. Nếu $A$ là số có $3$ chữ số thì $A = 999$ hay $\overline{abcd} - \overline{mnpq} = 999 \quad (1) \Rightarrow d \ne q \Rightarrow a \ne m$. Từ $(1)$ suy ra $a = m + 1$. Vì $m \ne 0$ nên $a = 9$ và $m = 8 \Rightarrow d = 8$ và $q = 6$ (vô lí vì $\overline{9bc8} - \overline{8np6} \ne 999$). Vậy $A$ là số có $4$ chữ số. Đặt $A = \overline{xyzt}$ ($x \ne 0$).

Nhận thấy rằng với $x = 1, 2, 3, 4, 5$ thử với các giá trị của $a$ và $m$ thấy $A$ có tổng các chữ số nhỏ hơn $27$ (không thỏa mãn).

Với $x = 6$, suy ra $a = 8, m = 1 \Rightarrow d = 1, q = 8 \Rightarrow t = 3$, lúc đó: $y + z = 18 \Rightarrow y = z = 9 \Rightarrow c = p, b = n$. Vậy $(b, c)$ bằng $(0, 0); (1, 1); (6, 9); (8, 8); (9, 6)$.

Thử lại thấy $5$ trường hợp này đều thỏa mãn đề bài.

Với $x = 7$, chỉ có thể xảy ra $2$ khả năng $(a, m)$ bằng $(8, 1) \quad (2)$ hoặc $(9, 1) \quad (3)$.

Đối với khả năng $(2)$ ta thấy không có số $\overline{abcd}$ nào thỏa mãn.

Từ $(3)$ có $d = 1, q = 7$ *(tức $q = 6$, hiệu tận cùng $1 - 6 \Rightarrow t = 5$)* và từ đây $y + z = 15$. Ta thấy với các cặp $(y, z)$ là $(9, 6), (6, 9)$ không có số $\overline{abcd}$ nào thỏa mãn đề ra.

- Nếu $(y, z) = (8, 7)$ thì: $c = p + 8$ hoặc $c = p - 2$.
  - $c = p + 8 \Rightarrow c = 8, p = 0, n = 8$, khi đó $9081 - 1806 = 7275$ (loại) hoặc $c = 9, p = 1 \Rightarrow b = 1, n = 6$, khi đó $9191 - 1616 = 7572$ (loại).
  - $c = p - 2$ thì $c = 6, p = 8 \Rightarrow b = 8, n = 9$; lúc đó $9861 - 1986 = 7875$ (thỏa mãn đề bài).
- Nếu $(y, z) = (7, 8)$ thì $c = p + 9$ hoặc $c = p - 1$.
  - $c = p + 9 \Rightarrow c = 9, p = 0 \Rightarrow n = 6, b = 0$, lúc đó $9091 - 1606 = 7485$ (loại).
  - $c = p - 1$ thì hoặc $c = 0, p = 1$, lúc đó $n = 0, b = 1 \Rightarrow 9101 - 1016 = 8085$ (loại); hoặc $c = 8, p = 9 \Rightarrow n = 8, b = 6$, khi đó hiệu $9681 - 1896 = 7785$ (thỏa mãn).

Xét tiếp các trường hợp $x = 8, x = 9$ ta thấy không có số $\overline{abcd}$ nào thỏa mãn đề bài.

Vậy có $7$ số mà Tính có thể viết là: **8001, 8111, 8691, 8881, 8961, 9861, 9681**.

**Nhận xét.** Ngoài bạn Hải tìm được $7$ nghiệm đúng cho bài toán trên, các bạn sau có đáp án tương đối tốt: *Vũ Văn Dũng* (K28E), *Nguyễn Văn Huynh* (K28C, khoa toán, ĐHSP Hà Nội 2, Vĩnh Phúc); *Bùi Hồng Giang* (10A4, THPT Phan Chu Trinh, Tp. Đà Nẵng).

*Hồng Quang*

## Từ độ dài đoán thể tích

Trinh sát theo dõi từ xa một nhóm người buôn lậu đang đi trong rừng, chở một kiện hàng hình hộp chữ nhật, nhưng khi đến nơi thì kiện hàng đã bị tẩu tán, ở hiện trường chỉ còn lại nhiều đoạn dây buộc hàng đã bị cắt rời. Trinh sát nhận thấy có $4$ nút buộc và khi chắp nối các đoạn dây lại thì tổng độ dài của chúng là $18\text{ dm}$ (không kể đến nút buộc). Hỏi kiện hàng có thể có thể tích lớn nhất là bao nhiêu nếu buộc dây song song với các mép hộp?

*Vân Khanh*
