---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 91 & Đề bài toán 93"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-91-93"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 563
month: 5
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/563/12-du-lich-the-gioi-qua-cac-bai-toan-hay-91-93/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### BÀI TOÁN 91 (Putnam, 1940)
*Hãy tìm tất cả bộ ba các số hữu tỷ $(a, b, c)$ là những nghiệm của phương trình $x^3 + ax^2 + bx + c = 0$ (1).*

**Lời giải.** Do $a, b, c$ là ba nghiệm của phương trình (1) nên theo định lý Viète ta có:
$$\begin{cases} a + b + c = -a \quad (2) \\ ab + bc + ca = b \quad (3) \\ abc = -c \quad (4). \end{cases}$$
Ta có $(4) \Leftrightarrow c(ab + 1) = 0$.
- **Nếu $c = 0$** thì (4) luôn đúng và hệ (2), (3) trở thành:
  $$\begin{cases} a + b = -a \\ ab = b \end{cases} \Leftrightarrow \begin{cases} b = -2a \\ 2a(a - 1) = 0 \end{cases} \Leftrightarrow \begin{cases} a = 0 \\ b = 0 \end{cases} \vee \begin{cases} a = 1 \\ b = -2. \end{cases}$$
  Ta được hai bộ số hữu tỷ $(a, b, c)$ là $(0, 0, 0)$ và $(1, -2, 0)$ thỏa mãn bài toán.
- **Nếu $c \neq 0$** thì từ (4) ta có $ab = -1$. Từ (3) suy ra $-1 + bc + ca = b$ (5).
  Từ (2) ta có $c = -b - 2a$. Thay vào (5):
  $$-1 + b(-b - 2a) + (-b - 2a)a = b \Leftrightarrow -1 - b^2 - 3ab - 2a^2 = b \Leftrightarrow 2a^2 + b^2 + b - 2 = 0 \quad (6).$$
  Từ $ab = -1$ suy ra $b = -\dfrac{1}{a}$, thay vào (6):
  $$2a^2 + \frac{1}{a^2} - \frac{1}{a} - 2 = 0 \Leftrightarrow 2a^4 - 2a^2 - a + 1 = 0 \Leftrightarrow (a - 1)(2a^3 + 2a^2 - 1) = 0.$$
  - Xét $a = 1$: ta tìm được $b = -1, c = -1$. Bộ $(1, -1, -1)$ thỏa mãn.
  - Xét $2a^3 + 2a^2 - 1 = 0$ (7): giả sử (7) có nghiệm hữu tỷ $a = \dfrac{m}{n}$ với $m, n \in \mathbb{Z}, n \neq 0, (m, n) = 1$. Khi đó $2m^3 + 2m^2n = n^3$. Do vế trái chẵn nên $n^3 \mathrel{\vdots} 2 \Rightarrow n \mathrel{\vdots} 2 \Rightarrow 2m^3 \mathrel{\vdots} 4 \Rightarrow m^3 \mathrel{\vdots} 2 \Rightarrow m \mathrel{\vdots} 2$, vô lý vì $(m, n) = 1$. Vậy (7) không có nghiệm hữu tỷ.

**Kết luận:** Các bộ ba số hữu tỷ $(a, b, c)$ cần tìm là: $(0, 0, 0),\ (1, -2, 0),\ (1, -1, -1)$.

*Nhận xét:* Hoan nghênh bạn Đào Văn Nam (GV TH, THCS May Academy, Hoàng Mai, Hà Nội) đã có lời giải đúng cho bài toán này. — **Như Hoàng**

### BÀI TẬP ĐỀ NGHỊ — BÀI TOÁN 93
*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/6/2024.*

**BÀI TOÁN 93.** *Cho $a, b, c$ là các số nguyên phân biệt và $P$ là đa thức với các hệ số nguyên. Chứng minh rằng không thể xảy ra đồng thời $P(a) = b,\ P(b) = c,\ P(c) = a$.*

*Khánh Hữu (Hà Nội)*
