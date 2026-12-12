---
layout: thtt_article
title: "Từ một bài toán thi học sinh giỏi"
slug: "01-tu-mot-bai-toan-thi-hoc-sinh-gioi"
section: "Dành cho Trung học Cơ sở"
author: "Từ Hữu Sơn (Sở Giáo dục và Đào tạo Hà Tĩnh)"
issue: 525
month: 3
year: 2021
magazine_pages: "1–3, 24"
pages: "1–3, 24"
lang: vi
permalink: /thtt/525/01-tu-mot-bai-toan-thi-hoc-sinh-gioi/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong một đề thi học sinh giỏi cấp THCS có bài toán như sau: *Cho các số thực $x, y$ thỏa mãn*
$$\left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right) = 2.$$
*Tính giá trị của biểu thức $Q = x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}$.*

Đây là bài toán được phát biểu khá đẹp mắt và cũng gây ra không ít khó khăn cho học sinh.

Trước hết chúng tôi xin trích lại lời giải của đáp án:

Từ giả thiết ta có:
$$2 = \sqrt{(x^2 + 1)(y^2 + 1)} + xy + x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1} = \sqrt{(x^2 + 1)(y^2 + 1)} + xy + Q$$
$$\Rightarrow 2 - Q = \sqrt{(x^2 + 1)(y^2 + 1)} + xy$$
$$\Rightarrow 4 - 4Q + Q^2 = 2x^2y^2 + x^2 + y^2 + 2xy\sqrt{(x^2 + 1)(y^2 + 1)} + 1 \quad (1).$$

Mặt khác
$$Q^2 = 2x^2y^2 + x^2 + y^2 + 2xy\sqrt{(x^2 + 1)(y^2 + 1)} \quad (2).$$

Từ $(1)$ và $(2)$ ta có $4 - 4Q = 1 \Rightarrow Q = \dfrac{3}{4}$.

Cách giải trên rất hay tuy nhiên hơi thiếu tự nhiên so với tư duy của học sinh trung học cơ sở. Chúng tôi xin đưa ra một cách tiếp cận khác, từ đó đề xuất một số bài toán xung quanh bài toán này.

Ý tưởng tiếp cận của chúng tôi là sử dụng đẳng thức quen thuộc $\left(\sqrt{a^2 + 1} + a\right)\left(\sqrt{a^2 + 1} - a\right) = 1$
$$\Rightarrow \sqrt{a^2 + 1} - a = \frac{1}{\sqrt{a^2 + 1} + a} \quad (*),\ \forall a \in \mathbb{R}.$$

Từ giả thiết ta có:
$$\sqrt{(x^2 + 1)(y^2 + 1)} + xy + x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1} = 2$$
$$\Leftrightarrow \sqrt{(x^2 + 1)(y^2 + 1)} + xy + Q = 2 \quad (3).$$

Mặt khác từ $(*)$ ta có:
$$\left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right) = \frac{1}{\left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right)} = \frac{1}{2},$$
suy ra:
$$\sqrt{(x^2 + 1)(y^2 + 1)} + xy - Q = \frac{1}{2} \quad (4).$$

Từ $(3)$ và $(4)$ suy ra: $2Q = \dfrac{3}{2} \Rightarrow Q = \dfrac{3}{4}$.

**Từ cách giải trên ta rút ra các tính chất sau:**

Đặt $F = \left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right) > 0$, ta có:

- *Tính chất 1:* $x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1} = \dfrac{1}{2}\left(F - \dfrac{1}{F}\right)$.
- *Tính chất 2:* $\sqrt{(x^2 + 1)(y^2 + 1)} + xy = \dfrac{1}{2}\left(F + \dfrac{1}{F}\right)$.

Áp dụng kết quả đó ta có thể giải quyết các bài toán sau:

**Bài 1.** *Cho các số thực $x, y$ thỏa mãn $x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1} = 2$. Tính giá trị của các biểu thức:*

a) $F = \left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right)$.

b) $G = \left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right)$.

c) $M = \sqrt{(x^2 + 1)(y^2 + 1)} + xy$.

**Lời giải.** Ta có $F > 0$.

a) Áp dụng tính chất 1, ta có:
$$F - \frac{1}{F} = 2\left(x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}\right) = 4$$
$$\Leftrightarrow F^2 - 4F - 1 = 0 \Leftrightarrow F = 2 + \sqrt{5} \quad (\text{vì } F > 0).$$

b) Ta có: $G = \dfrac{1}{F} = \sqrt{5} - 2$.

c) Áp dụng tính chất 2 ta có:
$$M = \frac{1}{2}\left(F + \frac{1}{F}\right) = \frac{1}{2}\left(2 + \sqrt{5} + \sqrt{5} - 2\right) = \sqrt{5}.$$

**Bài 2.** *Cho các số thực $x, y$ thỏa mãn $\sqrt{x^2 + 1} + \sqrt{y^2 + 1} = 2xy$.*

a) *Tính giá trị của biểu thức:*
$$F = \frac{\left(\sqrt{x^2 + 1} + 1\right)\left(\sqrt{y^2 + 1} + 1\right)}{xy}.$$

b) *Tính giá trị của biểu thức:*
$$G = \frac{\left(\sqrt{x^2 + 1} - 1\right)\left(\sqrt{y^2 + 1} - 1\right)}{xy}.$$

c) *Chứng minh rằng:* $\sqrt{(x^2 + 1)(y^2 + 1)} = \sqrt{5}xy - 1$.

**Lời giải.** Từ giả thiết suy ra $xy > 0$, do đó $F > 0$.

a) Ta có
$$F = \frac{\sqrt{(x^2 + 1)(y^2 + 1)} + \sqrt{x^2 + 1} + \sqrt{y^2 + 1} + 1}{xy}$$
và
$$\frac{1}{F} = \frac{xy}{\left(\sqrt{x^2 + 1} + 1\right)\left(\sqrt{y^2 + 1} + 1\right)} = \frac{\left(\sqrt{x^2 + 1} - 1\right)\left(\sqrt{y^2 + 1} - 1\right)}{xy} = \frac{\sqrt{(x^2 + 1)(y^2 + 1)} - \sqrt{x^2 + 1} - \sqrt{y^2 + 1} + 1}{xy}.$$

Do đó
$$F - \frac{1}{F} = \frac{2\left(\sqrt{x^2 + 1} + \sqrt{y^2 + 1}\right)}{xy} = 4 \Leftrightarrow F^2 - 4F - 1 = 0 \Rightarrow F = 2 + \sqrt{5} \quad (\text{do } F > 0).$$

b) Ta có:
$$G = \frac{xy}{\left(\sqrt{x^2 + 1} + 1\right)\left(\sqrt{y^2 + 1} + 1\right)} = \frac{1}{F} = \sqrt{5} - 2.$$

c) Ta có:
$$\sqrt{(x^2 + 1)(y^2 + 1)} = \sqrt{5}xy - 1$$
$$\Leftrightarrow \sqrt{x^2 + 1} + \sqrt{y^2 + 1} + \sqrt{(x^2 + 1)(y^2 + 1)} + 1 = \sqrt{x^2 + 1} + \sqrt{y^2 + 1} + \sqrt{5}xy$$
$$\Leftrightarrow \left(\sqrt{x^2 + 1} + 1\right)\left(\sqrt{y^2 + 1} + 1\right) = (2 + \sqrt{5})xy$$
(đẳng thức cuối đúng theo kết quả câu a).

**Bài 3.** *Cho các số thực $x, y$ thỏa mãn $x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1} = 2\sqrt{2}$. Tính giá trị nhỏ nhất của các biểu thức sau:*

a) $P = \sqrt{x^2 + 1} + \sqrt{y^2 + 1} + x + y$.

b) $Q = \sqrt{x^2 + 1} + \sqrt{y^2 + 1} - x - y$.

**Lời giải.**

a) Áp dụng bất đẳng thức Cauchy cho 2 số dương $\left(\sqrt{x^2 + 1} + x\right),\ \left(\sqrt{y^2 + 1} + y\right)$ ta có:
$$P \ge 2\sqrt{\left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right)} \quad (*).$$

Đặt $F = \left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right) > 0$.

Áp dụng tính chất 1, ta có:
$$F - \frac{1}{F} = 2\left(x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}\right) = 4\sqrt{2}$$
$$\Leftrightarrow F^2 - 4\sqrt{2}F - 1 = 0 \Leftrightarrow F = 2\sqrt{2} + 3 \quad (\text{vì } F > 0).$$

Thay vào $(*)$ ta có: $P \ge 2\sqrt{3 + 2\sqrt{2}} = 2\sqrt{2} + 2$.

Dấu "$=$" xảy ra $\Leftrightarrow \sqrt{x^2 + 1} + x = \sqrt{y^2 + 1} + y = 1 + \sqrt{2} \Rightarrow x = y = 1$.

Vậy giá trị nhỏ nhất của $P$ là $2\sqrt{2} + 2$.

b) Áp dụng bất đẳng thức Cauchy cho 2 số dương $\left(\sqrt{x^2 + 1} - x\right),\ \left(\sqrt{y^2 + 1} - y\right)$ ta có:
$$Q \ge 2\sqrt{\left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right)} \quad (**).$$

Từ kết quả câu a) ta có:
$$\left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right) = \frac{1}{\left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right)} = \frac{1}{3 + 2\sqrt{2}} = 3 - 2\sqrt{2}.$$

Thay vào $(**)$ ta có: $Q \ge 2\sqrt{3 - 2\sqrt{2}} = 2\sqrt{2} - 2$.

Dấu "$=$" xảy ra khi $x = y = 1$.

**Bài 4.** *Cho các số thực $x, y$ thỏa mãn $\sqrt{x^2 + 1} + \sqrt{y^2 + 1} + x + y = 2\sqrt{2} + 2$. Tính giá trị lớn nhất của biểu thức $P = x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}$.*

**Lời giải.** Đặt $F = \left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right) > 0$.

Áp dụng bất đẳng thức Cauchy ta có:
$$2\sqrt{2} + 2 = \left(\sqrt{x^2 + 1} + x\right) + \left(\sqrt{y^2 + 1} + y\right) \ge 2\sqrt{\left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 1} + y\right)} = 2\sqrt{F}$$
$$\Rightarrow F \le (\sqrt{2} + 1)^2 = 3 + 2\sqrt{2} \Rightarrow \frac{1}{F} \ge \frac{1}{3 + 2\sqrt{2}} = 3 - 2\sqrt{2}.$$

Áp dụng tính chất 1, ta có:
$$x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1} = \frac{1}{2}\left(F - \frac{1}{F}\right) \le 2\sqrt{2}.$$

Dấu "$=$" xảy ra khi $x = y = 1$. Vậy giá trị lớn nhất của $P$ là $2\sqrt{2}$.

**Bài 5.** *Cho các số thực $x, y$ thỏa mãn $\sqrt{x^2 + 1} + \sqrt{y^2 + 1} - x - y = 2\sqrt{2} - 2$. Tính giá trị nhỏ nhất của biểu thức*
$$P = \sqrt{(x^2 + 1)(y^2 + 1)} + xy.$$

**Lời giải.** Đặt $F = \left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right) > 0$.

Ta có:
$$2\sqrt{2} - 2 = \left(\sqrt{x^2 + 1} - x\right) + \left(\sqrt{y^2 + 1} - y\right) \ge 2\sqrt{\left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right)} = 2\sqrt{F}$$
$$\Rightarrow F \le (\sqrt{2} - 1)^2 = 3 - 2\sqrt{2}.$$

Áp dụng tính chất 2, ta có:
$$2P = F + \frac{1}{F} = \left(F + \frac{17 - 12\sqrt{2}}{F}\right) + \frac{12\sqrt{2} - 16}{F} \ge 2\sqrt{17 - 12\sqrt{2}} + \frac{12\sqrt{2} - 16}{3 - 2\sqrt{2}} = 2(3 - 2\sqrt{2}) + 4\sqrt{2} = 6$$
(do $12\sqrt{2} - 16 > 0,\ 0 < F \le 3 - 2\sqrt{2}$), suy ra $P \ge 3$. Dấu "$=$" xảy ra khi $x = y = 1$.

Vậy giá trị nhỏ nhất của $P$ là $3$.

**Bài 6.** *Cho các số thực $x, y$ thỏa mãn $2\left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right) = 1$. Tìm giá trị nhỏ nhất của biểu thức $F = x + y$.*

**Lời giải.** Từ giả thiết suy ra:
$$2\left(\sqrt{x^2 + 1} - x\right) = \sqrt{y^2 + 1} + y \quad \text{và} \quad 2\left(\sqrt{y^2 + 1} - y\right) = \sqrt{x^2 + 1} + x.$$

Cộng vế theo vế hai đẳng thức trên ta được:
$$\sqrt{x^2 + 1} + \sqrt{y^2 + 1} = 3(x + y) \quad (1).$$

Áp dụng bất đẳng thức Bunyakovsky ta có:
$$\sqrt{(x^2 + 1)\left(\frac{1}{8} + 1\right)} \ge \sqrt{\left(\frac{x\sqrt{2}}{4} + 1\right)^2} = \frac{x\sqrt{2}}{4} + 1.$$
Dấu "$=$" xảy ra khi $x = \dfrac{\sqrt{2}}{4}$. Tương tự:
$$\sqrt{(y^2 + 1)\left(\frac{1}{8} + 1\right)} \ge \sqrt{\left(\frac{y\sqrt{2}}{4} + 1\right)^2} = \frac{y\sqrt{2}}{4} + 1.$$

Kết hợp với $(1)$ ta có:
$$3(x + y) \ge \frac{x + y}{3} + \frac{4\sqrt{2}}{3} \Rightarrow x + y \ge \frac{\sqrt{2}}{2}.$$
Dấu "$=$" xảy ra khi $x = y = \dfrac{\sqrt{2}}{4}$.

Vậy giá trị nhỏ nhất $F$ là $\dfrac{\sqrt{2}}{2}$.

### Bài tập tương tự

**Bài 1.** Cho các số thực $x, y$ thỏa mãn $\left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{y^2 + 1} - y\right) = 2$. Tính giá trị của các biểu thức:

a) $F = x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}$;

b) $G = \sqrt{(x^2 + 1)(y^2 + 1)} + xy$.

**Bài 2.** Cho các số thực $x, y$ thỏa mãn $\left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 4} + y\right) = 4$. Tính giá trị của biểu thức $F = x\sqrt{y^2 + 4} + y\sqrt{x^2 + 1}$.

**Bài 3.** Cho các số thực $x, y$ thỏa mãn $x\sqrt{y^2 + 4} - y\sqrt{x^2 + 1} = 4$. Tính giá trị của biểu thức $F = \left(\sqrt{x^2 + 1} + x\right)\left(\sqrt{y^2 + 4} - y\right)$.

**Bài 4.** Cho các số thực $x, y$ thỏa mãn $\sqrt{x^2 + 1} + \sqrt{y^2 + 1} + x + y = 2\sqrt{2} - 2$.

a) Tìm giá trị lớn nhất của biểu thức $Q = x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1}$.

b) Tìm giá trị nhỏ nhất của biểu thức $P = \sqrt{(x^2 + 1)(y^2 + 1)} + xy$.

**Bài 5.** Cho các số thực $x, y$ thỏa mãn $\sqrt{x^2 + 4} - \sqrt{y^2 + 1} = x + y$.

a) Tính giá trị của biểu thức $F = y\sqrt{x^2 + 4} + x\sqrt{y^2 + 1}$.

b) Tìm giá trị nhỏ nhất của biểu thức $G = x + 2y$.

**Bài 6.** Cho các số thực $x, y$ thỏa mãn $x\sqrt{y^2 + 2} + y\sqrt{x^2 + 2} = 4\sqrt{6}$. Tìm giá trị nhỏ nhất của các biểu thức sau:

a) $E = x^2 + y^2$.

b) $F = \sqrt{x^2 + 2} + \sqrt{y^2 + 2} + x + y$.

c) $P = \sqrt{x^2 + 2} + \sqrt{y^2 + 2} - x - y$.

d) $Q = x + y$.
