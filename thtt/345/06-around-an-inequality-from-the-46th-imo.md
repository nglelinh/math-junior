---
layout: thtt_article
title: "Around an Inequality from the 46th IMO"
slug: "06-around-an-inequality-from-the-46th-imo"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nairi M. Sedrakyan"
issue: 345
month: "03"
year: 2006
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/345/06-around-an-inequality-from-the-46th-imo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

**LTS.** *Ngày 9-2-2006 Tòa soạn THTT đã nhận được bức thư của **GS.TSKH. Trần Văn Nhung**, Thứ trưởng Bộ Giáo dục và Đào tạo gửi kèm một bài báo của tác giả Nairi M. Sedrakyan nêu các hướng tổng quát hóa cho một bất đẳng thức trong Kì thi Toán Quốc tế lần thứ 46 tại Mexico. Trong thư viết:*

> *"Hơn 10 năm trước đây tôi đã kiến nghị nên dịch đầu đề các bài toán từ tiếng Việt ra tiếng Anh và có thêm các bài viết bằng tiếng Anh trên Tạp chí của chúng ta và rất mừng thấy rằng, những năm gần đây điều đó đã được thực hiện. Nói riêng, loạt bài của GS.TSKH. Ngô Việt Trung rất bổ ích cho việc này.*
>
> *Thiết nghĩ, hiện nay Việt Nam đang tích cực tham gia vào quá trình hội nhập quốc tế, việc tăng cường dùng các ngoại ngữ quốc tế, mà trước hết là tiếng Anh, và Công nghệ Thông tin – truyền thông trong giảng dạy, nghiên cứu, in ấn các tài liệu khoa học – kĩ thuật, mà trước hết là toán học, là rất cần thiết và bổ ích. Trong các trường Đại học, Cao đẳng nơi có điều kiện, chủ trương này sẽ sớm được thí điểm và triển khai.*
>
> *Xin được giới thiệu cùng bạn đọc bài báo và đề nghị Tòa soạn cho đăng nguyên bản tiếng Anh và không cần kèm theo bản dịch tiếng Việt".*

*Tòa soạn xin cảm ơn Thứ trưởng và trân trọng giới thiệu toàn văn bài báo cùng bạn đọc.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/nairi-sedrakyan.webp' | relative_url }}" alt="Chân dung Nairi M. Sedrakyan">
  <figcaption>Nairi M. Sedrakyan</figcaption>
</figure>

*Nairi Sedrakyan teaches mathematics in the Shahinyan High School of Physics and Mathematics in Yerevan, Armenia. From 1986 he has been a Jury member of the Armenian Mathematical Olympiads. From 1997 he has been Leader and Deputy leader of the Armenian team at IMO. He is author of books Inequalities: Methods of Proving, Fizmatlit, Moscow, 2002, 256p; Geometrical Inequalities, Edit Print, Yerevan, 2004 (both in Russian) 364p.*

---

The problem No. 3 proposed at the 46th IMO was to prove the following inequality:

$$\frac{x^5 - x^2}{x^5 + y^2 + z^2} + \frac{y^5 - y^2}{y^5 + x^2 + z^2} + \frac{z^5 - z^2}{z^5 + x^2 + y^2} \ge 0 \qquad (1)$$

where $x, y, z$ are positive numbers and $xyz \ge 1$.

In this article a solution will be presented which differs from the author's solution which can be found in the *Short-listed problems of the 46th IMO*.

Note that:

$$\frac{x^5 - x^2}{x^5 + y^2 + z^2} = \frac{x^2 - \dfrac{1}{x}}{x^2 + \dfrac{1}{x^3}(y^2 + z^2)} \ge \frac{x^2 - \dfrac{1}{x}}{x^2 + y^2 + z^2},$$

hence:

$$\frac{x^5 - x^2}{x^5 + y^2 + z^2} + \frac{y^5 - y^2}{y^5 + x^2 + z^2} + \frac{z^5 - z^2}{z^5 + x^2 + y^2} \ge \frac{x^2 + y^2 + z^2 - \dfrac{1}{x} - \dfrac{1}{y} - \dfrac{1}{z}}{x^2 + y^2 + z^2} \ge \frac{x^2 + y^2 + z^2 - xy - yz - zx}{x^2 + y^2 + z^2} \ge 0.$$

Hence the inequality (1) is correct.

This solution allows to make the following generalization.

*Given $x, y, z > 0$ and $xyz \ge 1$, prove the following inequalities:*

a) $\dfrac{x^\alpha - x^2}{x^\alpha + y^2 + z^2} + \dfrac{y^\alpha - y^2}{y^\alpha + x^2 + z^2} + \dfrac{z^\alpha - z^2}{z^\alpha + x^2 + y^2} \ge 0 \quad (2)$, where $2 \le \alpha \le 5$.

b) $\dfrac{x^\alpha - x^2}{x^\alpha + y^2 + z^2} + \dfrac{y^\alpha - y^2}{y^\alpha + x^2 + z^2} + \dfrac{z^\alpha - z^2}{z^\alpha + x^2 + y^2} \le 0 \quad (3)$, where $-1 \le \alpha \le 2$.

**Proof.**

a) If $\alpha \ge 2$, then:

$$\frac{x^\alpha - x^2}{x^\alpha + y^2 + z^2} = \frac{x^2 - x^{4-\alpha}}{x^2 + \dfrac{1}{x^{\alpha-2}}(y^2 + z^2)} \ge \frac{x^2 - x^{4-\alpha}}{x^2 + y^2 + z^2}.$$

Now we will prove that if $2 \le \alpha \le 5$, then $x^2 + y^2 + z^2 \ge x^{4-\alpha} + y^{4-\alpha} + z^{4-\alpha}$, from which we will find that the inequality (2) holds:

Indeed, for $2 \le \alpha \le 4$, we have that $x^{4-\alpha}(x^{\alpha-2} - 1) \ge x^{\alpha-2} - 1$, hence:

$$x^2 - x^{4-\alpha} + y^2 - y^{4-\alpha} + z^2 - z^{4-\alpha} \ge x^{\alpha-2} + y^{\alpha-2} + z^{\alpha-2} - 3 \ge 3\sqrt[3]{(xyz)^{\alpha-2}} - 3 \ge 0.$$

If $4 < \alpha \le 5$ we have:

$$x^{4-\alpha} + y^{4-\alpha} + z^{4-\alpha} = \frac{1}{x^{\alpha-4}} + \frac{1}{y^{\alpha-4}} + \frac{1}{z^{\alpha-4}} \le (yz)^{\alpha-4} + (xz)^{\alpha-4} + (xy)^{\alpha-4}$$

$$\le \frac{y^{2(\alpha-4)} + z^{2(\alpha-4)}}{2} + \frac{x^{2(\alpha-4)} + z^{2(\alpha-4)}}{2} + \frac{x^{2(\alpha-4)} + y^{2(\alpha-4)}}{2} = x^{2(\alpha-4)} + y^{2(\alpha-4)} + z^{2(\alpha-4)}.$$

On the other hand:

$$x^2 - x^{2(\alpha-4)} = x^{2(\alpha-4)}\left(x^{10-2\alpha} - 1\right) \ge x^{10-2\alpha} - 1,$$

consequently:

$$x^2 + y^2 + z^2 - x^{2(\alpha-4)} - y^{2(\alpha-4)} - z^{2(\alpha-4)} \ge x^{10-2\alpha} + y^{10-2\alpha} + z^{10-2\alpha} - 3 \ge 3\sqrt[3]{(xyz)^{10-2\alpha}} - 3 \ge 0.$$

Thus $x^2 + y^2 + z^2 \ge x^{2(\alpha-4)} + y^{2(\alpha-4)} + z^{2(\alpha-4)} \ge x^{4-\alpha} + y^{4-\alpha} + z^{4-\alpha}$ and hence the point a) is proven.

b) Note that:

$$\frac{x^\alpha - x^2}{x^\alpha + y^2 + z^2} \le \frac{x^\alpha - x^2}{x^2 + y^2 + z^2},$$

hence:

$$\frac{x^\alpha - x^2}{x^\alpha + y^2 + z^2} + \frac{y^\alpha - y^2}{y^\alpha + x^2 + z^2} + \frac{z^\alpha - z^2}{z^\alpha + x^2 + y^2} \le \frac{x^\alpha + y^\alpha + z^\alpha - x^2 - y^2 - z^2}{x^2 + y^2 + z^2}.$$

Now we will prove: $-1 \le \alpha \le 2$, $x^\alpha + y^\alpha + z^\alpha \le x^2 + y^2 + z^2$, from which will follow proof of inequality (3).

Indeed, when $0 \le \alpha \le 2$ we have that:

$$x^2 + y^2 + z^2 - x^\alpha - y^\alpha - z^\alpha = x^\alpha(x^{2-\alpha} - 1) + y^\alpha(y^{2-\alpha} - 1) + z^\alpha(z^{2-\alpha} - 1)$$

$$\ge 1(x^{2-\alpha} - 1) + 1(y^{2-\alpha} - 1) + 1(z^{2-\alpha} - 1) \ge 3\sqrt[3]{(xyz)^{2-\alpha}} - 3 \ge 0.$$

When $-1 \le \alpha \le 0$ we have that:

$$x^\alpha + y^\alpha + z^\alpha = \frac{1}{x^{-\alpha}} + \frac{1}{y^{-\alpha}} + \frac{1}{z^{-\alpha}} \le (yz)^{-\alpha} + (xz)^{-\alpha} + (xy)^{-\alpha}$$

$$\le \frac{y^{-2\alpha} + z^{-2\alpha}}{2} + \frac{x^{-2\alpha} + z^{-2\alpha}}{2} + \frac{x^{-2\alpha} + y^{-2\alpha}}{2} = x^{-2\alpha} + y^{-2\alpha} + z^{-2\alpha} \le x^2 + y^2 + z^2$$

(see the proof in the case $0 \le \alpha \le 2$). Thus the proof of b) is completed.

A natural question arises, whether inequality (2) in the case $\alpha > 5$ (or the inequality (3) in the case $\alpha \le -1$) is still correct. Now we will prove in the another way that the inequality (2) holds also in the case $2 \le \alpha \le 6$ (a similar approach was used by Titu Andreescu in the case $\alpha = 5$).

We introduce the following notations: $\beta = \dfrac{1}{2}\alpha$, $a = x^2$, $b = y^2$, $c = z^2$, then $a, b, c > 0$, $abc \ge 1$ and $1 \le \beta \le 3$. Now we have to prove that:

$$\frac{a^\beta - a}{a^\beta + b + c} + \frac{b^\beta - b}{b^\beta + a + c} + \frac{c^\beta - c}{c^\beta + a + b} \ge 0 \qquad (4)$$

Here we will make use of the following inequality:

$$\frac{a_1^p}{b_1^{p-1}} + \dots + \frac{a_n^p}{b_n^{p-1}} \ge \frac{(a_1 + \dots + a_n)^p}{(b_1 + \dots + b_n)^{p-1}},$$

where $p \ge 1$ and $a_1, \dots, a_n, b_1, \dots, b_n$ are positive numbers.

The latter can be obtained by using Hölder's inequality:

$$\left(\sum_{i=1}^n a_i^p\right)^{\frac{1}{p}}\left(\sum_{i=1}^n b_i^q\right)^{\frac{1}{q}} \ge \sum_{i=1}^n a_i b_i,$$

for $a_1, \dots, a_n, b_1, \dots, b_n > 0$, $p, q > 0$ and $\dfrac{1}{p} + \dfrac{1}{q} = 1$. Indeed we have:

$$\left(\sum_{i=1}^n \left(\frac{a_i}{b_i^{\frac{p-1}{p}}}\right)^p\right)^{\frac{1}{p}}\left(\sum_{i=1}^n \left(b_i^{\frac{p-1}{p}}\right)^{\frac{p}{p-1}}\right)^{\frac{p-1}{p}} \ge \sum_{i=1}^n a_i,$$

consequently $\left(\displaystyle\sum_{i=1}^n \dfrac{a_i^p}{b_i^{p-1}}\right)\cdot\left(\displaystyle\sum_{i=1}^n b_i\right)^{p-1} \ge \left(\displaystyle\sum_{i=1}^n a_i\right)^p$, from which we get:

$$\sum_{i=1}^n \frac{a_i^p}{b_i^{p-1}} \ge \frac{\left(\sum_{i=1}^n a_i\right)^p}{\left(\sum_{i=1}^n b_i\right)^{p-1}}.$$

Note that:

$$a^\beta + b + c = \frac{a^\beta}{1^{\beta-1}} + \frac{b^\beta}{b^{\beta-1}} + \frac{c^\beta}{c^{\beta-1}} \ge \frac{(a + b + c)^\beta}{(1 + b + c)^{\beta-1}},$$

hence:

$$\frac{1}{a^\beta + b + c} + \frac{1}{b^\beta + a + c} + \frac{1}{c^\beta + a + b} \le \frac{(1 + b + c)^{\beta-1} + (1 + a + c)^{\beta-1} + (1 + a + b)^{\beta-1}}{(a + b + c)^\beta}.$$

Let us prove now that if $0 \le \gamma = \beta - 1 \le 2$, then:

$$(1 + b + c)^\gamma + (1 + a + c)^\gamma + (1 + a + b)^\gamma \le 3(a + b + c)^\gamma \qquad (5)$$

First prove the inequality (5) in the case $\gamma = 2$. Indeed for $\gamma = 2$ the inequality (5) can be presented in the following form:

$$(a + b + c - 2)^2 + 2(ab + bc + ca) \ge 7,$$

which is correct since $a + b + c \ge 3\sqrt[3]{abc} \ge 3$ and $ab + bc + ac \ge 3\sqrt[3]{(abc)^2} \ge 3$.

When $0 \le \gamma < 2$ then according to *Jensen's inequality* we have:

$$(1 + b + c)^\gamma + (1 + a + c)^\gamma + (1 + a + b)^\gamma \le \left((1 + b + c)^2\right)^{\frac{\gamma}{2}} + \left((1 + a + c)^2\right)^{\frac{\gamma}{2}} + \left((1 + a + b)^2\right)^{\frac{\gamma}{2}}$$

$$\le 3\left(\frac{(1 + b + c)^2 + (1 + a + c)^2 + (1 + a + b)^2}{3}\right)^{\frac{\gamma}{2}} \le 3\left((a + b + c)^2\right)^{\frac{\gamma}{2}} = 3(a + b + c)^\gamma.$$

Thus using the inequality (5) we get:

$$\frac{1}{a^\beta + b + c} + \frac{1}{b^\beta + a + c} + \frac{1}{c^\beta + a + b} \le \frac{(1 + b + c)^{\beta-1} + (1 + a + c)^{\beta-1} + (1 + a + b)^{\beta-1}}{(a + b + c)^\beta} \le \frac{3(a + b + c)^{\beta-1}}{(a + b + c)^\beta} = \frac{3}{a + b + c},$$

consequently:

$$\frac{1}{a^\beta + b + c} + \frac{1}{b^\beta + a + c} + \frac{1}{c^\beta + a + b} \le \frac{3}{a + b + c},$$

which is just (4) written in another way.

I think that (2) is correct for all $\alpha \ge 2$. To end I will prove it for $\alpha = 8$. We must prove that:

$$\frac{1}{a^4 + b + c} + \frac{1}{b^4 + a + c} + \frac{1}{c^4 + a + b} \le \frac{3}{a + b + c},$$

where $a, b, c > 0$ and $abc \ge 1$.

We have:

$$a^4 + b + c = \frac{(a^2)^2}{1} + \frac{(b^2)^2}{b^3} + \frac{(c^2)^2}{c^3} \ge \frac{(a^2 + b^2 + c^2)^2}{1 + b^3 + c^3},$$

hence it will be sufficient to prove that:

$$\left(3 + 2(a^3 + b^3 + c^3)\right)(a + b + c) \le 3(a^2 + b^2 + c^2)^2.$$

Introduce the following notations $a + b + c = s$, $ab + bc + ac = p$. We have:

$$a^2 + b^2 + c^2 = (a + b + c)^2 - 2(ab + bc + ac) = s^2 - 2p,$$

$$a^3 + b^3 + c^3 = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ac) + 3abc = s(s^2 - 3p) + 3abc,$$

consequently we must prove that:

$$\left(3 + 2(s^3 - 3sp + 3abc)\right)s \le 3(s^2 - 2p)^2,$$

$$6sabc + 3s + 6s^2 p \le s^4 + 12p^2,$$

$$2(p^2 - 3sabc) + (s^2 - 3p)^2 + (p^2 - 3s) \ge 0.$$

The latter is true since $p^2 = (ab + bc + ac)^2 \ge 3(ab \cdot bc + ab \cdot ac + bc \cdot ac) = 3sabc$ (and $p^2 \ge 3sabc \ge 3s$).
