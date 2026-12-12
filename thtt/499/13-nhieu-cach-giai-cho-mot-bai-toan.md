---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 18 & Bài toán 22)"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Phù Du, Lê Mai & Nguyễn Đức Tấn"
issue: 499
month: "01"
year: 2019
magazine_pages: "44–45"
pages: [48, 49]
lang: vi
permalink: /thtt/499/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

### BÀI TOÁN 18

**Bài toán** *(Olympic Canada 2002)*. *Cho các số dương $a, b, c$. Chứng minh rằng:*

$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge a + b + c. \qquad (*)$$

**Lời giải.**

- **Cách 1.** Áp dụng bất đẳng thức Cauchy cho $3$ số dương, ta có:

$$\frac{a^3}{bc} + b + c \ge 3a \ (1); \qquad \frac{b^3}{ca} + c + a \ge 3b \ (2); \qquad \frac{c^3}{ab} + a + b \ge 3c \ (3).$$

Cộng (1), (2) và (3) ta có $\dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab} + 2(a+b+c) \ge 3(a+b+c) \Leftrightarrow \dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab} \ge a + b + c$. Đẳng thức xảy ra khi $a = b = c$.

- **Cách 2.** Áp dụng bất đẳng thức Cauchy cho $4$ số:

$$\frac{a^3}{bc} + \frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge 4\sqrt[4]{\frac{a^6 b^3 c^3}{a^2 b^3 c^3}} = 4a.$$

Tương tự với $4b$ và $4c$, cộng lại ta có $4\left(\dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab}\right) \ge 4(a+b+c) \Leftrightarrow (*)$.

- **Cách 3.** Áp dụng bất đẳng thức Cauchy cho $3$ số dương: $\dfrac{a^3}{bc} + \sqrt{bc} + \sqrt{bc} \ge 3a$, tương tự cho $b, c$. Cộng lại:

$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge 3(a+b+c) - 2(\sqrt{ab}+\sqrt{bc}+\sqrt{ca}) \ge 3(a+b+c) - 2(a+b+c) = a + b + c.$$

- **Cách 4.** Áp dụng bất đẳng thức Cauchy cho $2$ số dương: $\dfrac{a^3}{bc} + a \ge 2\dfrac{a^2}{\sqrt{bc}}$, tương tự cho $b, c$. Cộng lại và dùng $\sqrt{bc} \le \dfrac{b+c}{2}$ cùng BĐT Schwarz:

$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge 2\left(\frac{2a^2}{b+c} + \frac{2b^2}{c+a} + \frac{2c^2}{a+b}\right) - (a+b+c) \ge 2 \cdot \frac{2(a+b+c)^2}{2(a+b+c)} - (a+b+c) = a + b + c.$$

- **Cách 5.** Áp dụng BĐT Cauchy cho $2$ số liên tiếp $2$ lần: $\dfrac{a^3}{bc} + \dfrac{b^3}{ca} \ge 2\dfrac{ab}{c}$, tương tự cho hai cặp còn lại, cộng lại được $\dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab} \ge \dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b}$. Lại có $\dfrac{ab}{c} + \dfrac{bc}{a} \ge 2b$, tương tự, cộng lại được $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge a + b + c$.

- **Cách 6.** Quy đồng, bất đẳng thức tương đương $a^4 + b^4 + c^4 \ge abc(a+b+c)$, viết lại thành

$$(a^2-b^2)^2 + (b^2-c^2)^2 + (c^2-a^2)^2 + (ab-bc)^2 + (bc-ca)^2 + (ca-ab)^2 \ge 0.$$

- **Cách 7.** Đặt $x = \dfrac{a}{bc}, y = \dfrac{b}{ca}, z = \dfrac{c}{ab}$ ($x, y, z > 0$). Bất đẳng thức trở thành

$$x^2 + y^2 + z^2 \ge \sqrt{xyz}(\sqrt{x} + \sqrt{y} + \sqrt{z}),$$

đúng vì $x^2 + y^2 + z^2 \ge xy + yz + zx \ge \sqrt{xy}\sqrt{yz} + \sqrt{yz}\sqrt{zx} + \sqrt{zx}\sqrt{xy} = \sqrt{xyz}(\sqrt{x} + \sqrt{y} + \sqrt{z})$.

*Phù Du (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)*

- **Cách 8** *(Trương Quang An, Quảng Ngãi — Lê Mai giới thiệu)*. Áp dụng BĐT Schwarz:

$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} = \frac{a^4}{abc} + \frac{b^4}{abc} + \frac{c^4}{abc} \ge \frac{(a^2+b^2+c^2)^2}{3abc} \ge \frac{(ab+bc+ca)^2}{3abc} \ge \frac{3abc(a+b+c)}{3abc} = a + b + c.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

### BÀI TOÁN 22 (ĐỀ NGHỊ)

*Mời các bạn gửi lời giải Bài toán 22 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 28.2.2019.*

**Bài toán 22.** *Trên đường tròn tâm $O$ bán kính $R$ cho $5$ điểm phân biệt $A, B, C, D, E$ theo thứ tự đó sao cho $AB = BC = DE = R$. Gọi $M, N$ lần lượt là trung điểm của $CD$ và $AE$. Hãy xác định giá trị lớn nhất có thể có của chu vi tam giác $BMN$.*

*(Nguyễn Đức Tấn — TP. Hồ Chí Minh)*
