---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 26 & Bài 28)"
slug: 13-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Hoàng Lê Nhật Tùng"
issue: 497
month: "11"
year: 2018
magazine_pages: "46"
pages: [54]
lang: vi
permalink: /thtt/497/13-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 495, T9.2018.

**Bài 26 (Turkey TST 2012).** *Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca \le 1$. Chứng minh rằng:*

$$a + b + c + \sqrt{3} \ge 8abc\left(\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1}\right).$$

**Lời giải.** Do $ab + bc + ca \le 1$ nên

$$\frac{1}{a^2+1} \le \frac{1}{a^2+ab+bc+ca} = \frac{1}{(a+b)(a+c)}.$$

Chứng minh tương tự ta được $\dfrac{1}{b^2+1} \le \dfrac{1}{(a+b)(b+c)}; \; \dfrac{1}{c^2+1} \le \dfrac{1}{(a+c)(b+c)}$.

Mặt khác, áp dụng BĐT Cauchy ta có:

$$a^2b + ab^2 + a^2c + ac^2 + c^2b + cb^2 \ge 6\sqrt[6]{(abc)^6} = 6abc$$

$$\Leftrightarrow 9(a^2b+ab^2+a^2c+ac^2+c^2b+cb^2) + 18abc \ge 8(a^2b+ab^2+a^2c+ac^2+c^2b+cb^2) + 24abc$$

$$\Leftrightarrow 9(a+b)(b+c)(c+a) \ge 8(a+b+c)(ab+bc+ca) \Leftrightarrow (a+b)(b+c)(c+a) \ge \frac{8}{9}(a+b+c)(ab+bc+ca).$$

Suy ra

$$\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1} \le \frac{2(a+b+c)}{(a+b)(a+c)(b+c)} \le \frac{2(a+b+c)}{\dfrac{8}{9}(a+b+c)(ab+bc+ca)} = \frac{9}{4(ab+bc+ca)}. \qquad (1)$$

Ta sẽ chứng minh $a + b + c + \sqrt{3} \ge \dfrac{18abc}{ab+bc+ca} \Leftrightarrow (ab+bc+ca)(a+b+c+\sqrt{3}) \ge 18abc$.

Thật vậy, ta có $(a+b+c)(ab+bc+ca) \ge 9abc$ và

$$\sqrt{3}(ab+bc+ca) \ge \sqrt{3}\cdot\sqrt{(ab+bc+ca)}\cdot(ab+bc+ca) \ge \sqrt{3}\cdot\sqrt{3\sqrt[3]{a^2b^2c^2}}\cdot 3\sqrt[3]{a^2b^2c^2} = 9abc.$$

Vậy $a + b + c + \sqrt{3} \ge \dfrac{18abc}{ab+bc+ca}$ $(2)$. Từ $(1)$ và $(2)$ ta có điều phải chứng minh.

*(Như Hoàng — Hà Nội)*

## Bài tập đề nghị

**Bài 28.** *Cho $a, b, c$ là các số thực dương thỏa mãn $abc(a+b+c) \le 3$. Chứng minh rằng:*

$$(a^5 - 2a + 4)(b^5 - 2b + 4)(c^5 - 2c + 4) \ge 9\sqrt{3}(a^2 + b^2 + c^2).$$

*(Hoàng Lê Nhật Tùng — SV K61 ngành SP Toán, ĐHQG Hà Nội)*

**Đính chính:** Bài 27, mục *Du lịch thế giới qua các bài toán hay*, TH&TT số 496 (T10.2018), trang 46, đã viết: $\dots \dfrac{(x_1^2+x_2^2+x_3^2)^3}{(x_1^3+x_3^3+x_3^3)^2} \le 3 \dots$, xin được sửa là: $\dots \dfrac{(x_1^2+x_2^2+x_3^2)^3}{(x_1^3+x_2^3+x_3^3)^2} \le 3 \dots$.
