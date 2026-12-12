---
layout: thtt_article
title: "Về \"Bài toán con rắn\""
slug: "14-ve-bai-toan-con-ran"
section: "Diễn đàn dạy học toán"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 456
month: "06"
year: 2015
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/456/14-ve-bai-toan-con-ran/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/photos/header-diendan-dht.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Vừa qua, báo điện tử Vietnamnet đăng bài toán do một giáo viên ở huyện Bảo Lộc, tỉnh Lâm Đồng ra trong đề ôn tập lớp 3: *Điền chín số tự nhiên từ $1$ đến $9$ vào các ô trống* (hình dưới). Tờ *The Guardian* của Anh gọi đây là **"Bài toán con rắn"** (Snake problem).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/conran-1.svg' | relative_url }}" alt="Sơ đồ Bài toán con rắn">
  <figcaption>Sơ đồ "Bài toán con rắn"</figcaption>
</figure>

Viết lại bài toán dưới dạng phương trình:

$$a + \frac{13b}{c} + d + 12e - f - 11 + \frac{gh}{i} - 10 = 66 \Longleftrightarrow a + \frac{13b}{c} + d + 12e - f + \frac{gh}{i} = 87. \tag{1}$$

Bài báo trên *The Guardian* (Alex Bellos) giới thiệu lời giải thử-sai của độc giả Brollachain cho một đáp số: $a = 3, b = 2, c = 1, d = 5, e = 4, f = 7, g = 9, h = 8, i = 6$.

## Cách giải đầy đủ "Bài toán con rắn"

Để tìm **tất cả** các đáp số (với điều kiện bổ sung kết quả trung gian $\dfrac{13b}{c}$ và $\dfrac{gh}{i}$ đều là số nguyên), không mất tính tổng quát giả sử $a < d$ và $h < g$. Do $\gcd(13, c) = 1$ nên $b \vdots c$. Nếu $\dfrac{b}{c} \ge 5$ thì $c = 1, e \ge 2$ và vế trái của (1) $\ge 88 > 87$ (loại). Vậy $\dfrac{b}{c} \in \{2, 3, 4\}$.

### A. Xét $\dfrac{b}{c} = 2$
Phương trình (1) thành $a + d + 12e - f + \dfrac{gh}{i} = 61$ (2). Có 4 cặp $(b, c) \in \{(2, 1), (4, 2), (6, 3), (8, 4)\}$.
- **I. $(b, c) = (2, 1)$:** $e \in \{3, 4, 5\}$. Thử từng giá trị $e$ và các giá trị hợp lệ của $i$, chỉ thu được **1 đáp số** khi $e = 4, i = 6$:
  $$3 + \frac{13\cdot 2}{1} + 5 + 12\cdot 4 - 7 + \frac{9\cdot 8}{6} = 87.$$
- **II. $(b, c) = (4, 2)$, III. $(6, 3)$, IV. $(8, 4)$:** Xét tương tự đều không có thêm đáp số mới.

### B. Xét $\dfrac{b}{c} = 3$
Phương trình (1) thành $a + d + 12e - f + \dfrac{gh}{i} = 48$ (5), với $(b, c) \in \{(3, 1), (6, 2), (9, 3)\}$ và $e \le 4$. Giải chi tiết thu được **3 đáp số**:
1. $b = 3, c = 1, e = 2, i = 4, g = 8, h = 7, a = 6, d = 9, f = 5$: $6 + \dfrac{13\cdot 3}{1} + 9 + 12\cdot 2 - 5 + \dfrac{8\cdot 7}{4} = 87$.
2. $b = 3, c = 1, e = 2, i = 4, g = 9, h = 8, a = 5, d = 7, f = 6$: $5 + \dfrac{13\cdot 3}{1} + 7 + 12\cdot 2 - 6 + \dfrac{9\cdot 8}{4} = 87$.
3. $b = 9, c = 3, e = 2, i = 4, g = 8, h = 7, a = 5, d = 6, f = 1$: $5 + \dfrac{13\cdot 9}{3} + 6 + 12\cdot 2 - 1 + \dfrac{8\cdot 7}{4} = 87$.

### C. Xét $\dfrac{b}{c} = 4$
Phương trình (1) thành $a + d + 12e - f + \dfrac{gh}{i} = 35$ (6), với $(b, c) \in \{(4, 1), (8, 2)\}$ và $e \le 3$. Thu được thêm **1 đáp số**:
- $b = 4, c = 1, e = 2, i = 6, g = 8, h = 3, a = 5, d = 9, f = 7$: $5 + \dfrac{13\cdot 4}{1} + 9 + 12\cdot 2 - 7 + \dfrac{8\cdot 3}{6} = 87$.

## Kết luận

Ta tìm được $5$ đáp số chuẩn hóa ($a < d$ và $h < g$). Hoán đổi $(a, d)$ và $(h, g)$ cho mỗi đáp số sinh ra $4$ cách điền, vậy bài toán có tất cả **$20$ đáp số** (trong điều kiện phép chia nguyên). Bài toán hoàn toàn có đường lối giải toán học chặt chẽ chứ không chỉ dành cho khoa học máy tính.

## Bài toán con rắn mới

*Điền các số tự nhiên từ $1$ đến $6$ vào các ô trống (các kết quả trung gian cũng là số tự nhiên).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/conran-2.svg' | relative_url }}" alt="Bài toán con rắn mới">
  <figcaption>"Bài toán con rắn mới" (có tất cả 4 đáp số)</figcaption>
</figure>
