---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 85 – Bài toán 87)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-85-87"
section: "Nhiều cách giải cho một bài toán"
author: "Đào Văn Nam – Lê Mai – Nguyễn Văn Xá"
issue: 565
month: 7
year: 2024
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/565/nhieu-cach-giai-cho-mot-bai-toan-85-87/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### GIẢI BÀI TOÁN 85
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$\frac{a^2}{a^2 + 3ab + 2b^2} + \frac{b^2}{b^2 + 3bc + 2c^2} + \frac{c^2}{c^2 + 3ca + 2a^2} \ge \frac{1}{2}.$$

**Lời giải** *(Đào Văn Nam, GV TH&THCS May Academy, Hoàng Mai, Hà Nội).*
Đặt vế trái của bài toán là $M$.

#### Cách 1
Ta viết:
$$M = \frac{1}{1 - \dfrac{a^2}{2a^2 + 3ab + 2b^2}} + \frac{1}{1 - \dfrac{b^2}{2b^2 + 3bc + 2c^2}} + \frac{1}{1 - \dfrac{c^2}{2c^2 + 3ca + 2a^2}} - 3.$$
Theo BĐT Schwarz:
$$M \ge \frac{9}{3 - P} - 3, \quad \text{với } P = \frac{a^2}{2a^2 + 3ab + 2b^2} + \frac{b^2}{2b^2 + 3bc + 2c^2} + \frac{c^2}{2c^2 + 3ca + 2a^2}.$$
Dễ chứng minh $\dfrac{7a^2}{2a^2 + 3ab + 2b^2} \ge \dfrac{3a^2}{a^2 + ab + b^2}$; cộng ba BĐT tương tự ta có $\dfrac{7}{3}P \ge Q$, với
$$Q = \frac{a^2}{a^2 + ab + b^2} + \frac{b^2}{b^2 + bc + c^2} + \frac{c^2}{c^2 + ca + a^2}.$$
Theo BĐT Schwarz:
$$\frac{a^2}{a^2 + ab + b^2} + \frac{c^2}{c(a+b+c)} \ge \frac{(a+c)^2}{a^2+b^2+c^2+ab+bc+ca},$$
và hai BĐT tương tự; cộng vế theo vế thu được $Q + 1 \ge 2 \Leftrightarrow Q \ge 1$. Vậy $P \ge \dfrac{3}{7}$, suy ra:
$$M \ge \frac{9}{3 - \dfrac{3}{7}} - 3 = \frac{1}{2}.$$
Dấu bằng xảy ra $\Leftrightarrow a = b = c$.

#### Cách 2
Theo BĐT Schwarz ta có:
$$\frac{a^2}{a^2 + 3ab + 2b^2} + \frac{\left(\dfrac{a}{2}\right)^2}{2a^2 + b^2} \ge \frac{\left(a + \dfrac{a}{2}\right)^2}{3(a^2 + ab + b^2)} = \frac{3}{4}\cdot\frac{a^2}{a^2 + ab + b^2} \Leftrightarrow \frac{a^2}{a^2 + 3ab + 2b^2} \ge \frac{3}{4}\cdot\frac{a^2}{a^2 + ab + b^2} - \frac{1}{4}\cdot\frac{a^2}{2a^2 + b^2}.$$
Cộng ba BĐT tương tự: $M \ge \dfrac{3}{4}Q - \dfrac{1}{4}\sum_{\text{cyc}} \dfrac{a^2}{2a^2 + b^2}$.
Theo Cách 1 có $Q \ge 1$. Mặt khác:
$$\sum_{\text{cyc}} \frac{a^2}{2a^2 + b^2} = \frac{3}{2} - \frac{1}{2}\sum_{\text{cyc}} \frac{b^2}{2a^2 + b^2} \le \frac{3}{2} - \frac{1}{2}\cdot\frac{(a^2+b^2+c^2)^2}{a^4+b^4+c^4 + 2(a^2b^2+b^2c^2+c^2a^2)} = 1.$$
Vậy $M \ge \dfrac{3}{4} - \dfrac{1}{4} = \dfrac{1}{2}$.

#### Cách 3
Chứng minh trực tiếp $\dfrac{a^2}{a^2 + 3ab + 2b^2} \ge \dfrac{7}{12}\cdot\dfrac{a^2}{a^2 + ab + b^2} - \dfrac{1}{36}$, tương đương với:
$$\frac{(a - b)^2(16a^2 + 9ab + 2b^2)}{36(a + b)(a + 2b)(a^2 + ab + b^2)} \ge 0 \quad (\text{luôn đúng}).$$
Cộng ba BĐT tương tự và dùng $Q \ge 1$: $M \ge \dfrac{7}{12}Q - \dfrac{1}{12} \ge \dfrac{7}{12} - \dfrac{1}{12} = \dfrac{1}{2}$.

#### Cách 4
Sử dụng bổ đề quen thuộc $(a^2 + b^2 + c^2)^2 \ge 3(a^3 b + b^3 c + c^3 a)$, vì hiệu hai vế bằng:
$$\frac{1}{2}(a^2 - ab + 2bc - b^2 - ca)^2 + \frac{1}{2}(b^2 - bc + 2ca - c^2 - ab)^2 + \frac{1}{2}(c^2 - ca + 2ab - a^2 - bc)^2 \ge 0.$$
Áp dụng BĐT Schwarz:
$$M = \sum_{\text{cyc}} \frac{a^4}{a^4 + 3a^3b + 2a^2b^2} \ge \frac{(a^2 + b^2 + c^2)^2}{(a^2 + b^2 + c^2)^2 + 3(a^3b + b^3c + c^3a)} \ge \frac{1}{2}.$$

*Nhận xét (Lê Mai – Hà Nội):* Kỳ này hai bạn Đặng Đinh Minh Tri (Hải Phòng) và Nguyễn Văn Đức Thắng (Nghệ An) cũng đóng góp lời giải tương tự.

### BÀI TOÁN 87
*(Mời bạn đọc gửi lời giải về Tòa soạn TH&TT trước ngày 31/8/2024)*

*Cho các số thực $x, y$ thỏa mãn $x^2 + y^2 - xy = 4$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức $P = x^2 + y^2$.*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
