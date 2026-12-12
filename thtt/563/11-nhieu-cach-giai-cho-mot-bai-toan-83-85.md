---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 83 & Đề bài toán 85"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-83-85"
section: "Nhiều cách giải cho một bài toán"
author: "Mai Văn Năm – Lê Mai – Đào Văn Nam"
issue: 563
month: 5
year: 2024
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/563/11-nhieu-cach-giai-cho-mot-bai-toan-83-85/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### BÀI TOÁN 83 (Olympic Canada 2002)
*Cho các số dương $a, b, c$. Chứng minh rằng:*
$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge a + b + c \quad (*).$$

**Lời giải.**

**Cách 1.** Áp dụng bất đẳng thức Cauchy cho $3$ số, ta có:
$$\frac{a^3}{bc} + b + c \ge 3a \quad (1); \qquad \frac{b^3}{ca} + c + a \ge 3b \quad (2); \qquad \frac{c^3}{ab} + a + b \ge 3c \quad (3).$$
Cộng (1), (2), (3) theo vế:
$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} + 2(a + b + c) \ge 3(a + b + c) \Leftrightarrow \frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge a + b + c \quad (\text{đpcm}).$$
Đẳng thức xảy ra khi $a = b = c$.

**Cách 2.** Áp dụng bất đẳng thức Cauchy cho $4$ số, ta có:
$$\frac{a^3}{bc} + \frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge 4\sqrt[4]{\frac{a^6b^3c^3}{a^2b^3c^3} } = 4a.$$
Tương tự: $\dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab} \ge 4b$; $\dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab} + \dfrac{c^3}{ab} \ge 4c$. Cộng theo vế ta có:
$$4\left(\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab}\right) \ge 4(a + b + c) \Leftrightarrow \frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge a + b + c.$$

**Cách 3.** Áp dụng bất đẳng thức Cauchy cho $3$ số: $\dfrac{a^3}{bc} + \sqrt{bc} + \sqrt{bc} \ge 3a$, và tương tự cho $b, c$. Cộng theo vế:
$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge 3(a + b + c) - 2(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) \ge 3(a + b + c) - 2(a + b + c) = a + b + c.$$

**Cách 4.** Áp dụng bất đẳng thức Cauchy cho $2$ số: $\dfrac{a^3}{bc} + a \ge 2\dfrac{a^2}{\sqrt{bc} }$, và tương tự cho $b, c$. Cộng theo vế:
$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge 2\left(\frac{a^2}{\sqrt{bc} } + \frac{b^2}{\sqrt{ca} } + \frac{c^2}{\sqrt{ab} }\right) - (a + b + c)$$
$$\ge 2\left(\frac{2a^2}{b + c} + \frac{2b^2}{c + a} + \frac{2c^2}{a + b}\right) - (a + b + c) \ge 2\cdot\frac{2(a + b + c)^2}{2(a + b + c)} - (a + b + c) = a + b + c.$$

**Cách 5.** Áp dụng bất đẳng thức Cauchy cho $2$ số liên tiếp $2$ lần:
$$\frac{a^3}{bc} + \frac{b^3}{ca} \ge 2\sqrt{\frac{a^3b^3}{abc^2} } = \frac{2ab}{c}, \quad \text{tương tự } \frac{b^3}{ca} + \frac{c^3}{ab} \ge \frac{2bc}{a},\ \frac{c^3}{ab} + \frac{a^3}{bc} \ge \frac{2ca}{b}.$$
Cộng lại suy ra $\dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab} \ge \dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b}$. Lại áp dụng Cauchy: $\dfrac{ab}{c} + \dfrac{bc}{a} \ge 2b$ (và tương tự), cộng lại suy ra $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge a + b + c$.

**Cách 6.** Bất đẳng thức tương đương với $a^4 + b^4 + c^4 \ge abc(a + b + c)$, hay:
$$(a^2 - b^2)^2 + (b^2 - c^2)^2 + (c^2 - a^2)^2 + (ab - bc)^2 + (bc - ca)^2 + (ca - ab)^2 \ge 0$$
(luôn đúng). Đẳng thức xảy ra khi $a = b = c$.

**Cách 7.** Đặt $\dfrac{a}{bc} = x,\ \dfrac{b}{ca} = y,\ \dfrac{c}{ab} = z$ ($x, y, z > 0$). Bất đẳng thức trở thành:
$$\frac{x}{yz} + \frac{y}{zx} + \frac{z}{xy} \ge \frac{1}{\sqrt{xy} } + \frac{1}{\sqrt{yz} } + \frac{1}{\sqrt{zx} } \Leftrightarrow x^2 + y^2 + z^2 \ge \sqrt{xyz}(\sqrt{x} + \sqrt{y} + \sqrt{z}).$$
Áp dụng bất đẳng thức quen thuộc $u^2 + v^2 + w^2 \ge uv + vw + wu$ liên tiếp:
$$x^2 + y^2 + z^2 \ge xy + yz + zx \ge \sqrt{xy}\sqrt{yz} + \sqrt{yz}\sqrt{zx} + \sqrt{zx}\sqrt{xy} = \sqrt{xyz}(\sqrt{x} + \sqrt{y} + \sqrt{z}).$$
Đẳng thức xảy ra khi $a = b = c$.

*Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)*

*Nhận xét:* Hoan nghênh các bạn Hà Phương Anh (Phú Thọ), Nguyễn Văn Đức Thắng (Nghệ An), Trương Quang An (Quảng Ngãi), Nguyễn Hùng Cường (Bình Định), Trần Minh Hùng (Bình Phước), Nguyễn Gia Văn và Nguyễn Phương Hoàng Minh (TP. Hồ Chí Minh) đã đóng góp các cách giải tốt. — **Lê Mai** *(Hà Nội)*

### ĐỀ BÀI TOÁN 85
*Mời các bạn gửi lời giải bài toán 85 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30/6/2024.*

**BÀI TOÁN 85.** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\frac{a^2}{a^2 + 3ab + 2b^2} + \frac{b^2}{b^2 + 3bc + 2c^2} + \frac{c^2}{c^2 + 3ca + 2a^2} \ge \frac{1}{2}.$$
*Đào Văn Nam (GV TH, THCS May Academy, Định Công, Hoàng Mai, Hà Nội)*
