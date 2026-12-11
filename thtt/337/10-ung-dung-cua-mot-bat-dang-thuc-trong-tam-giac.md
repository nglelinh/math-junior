---
layout: thtt_article
title: "Ứng dụng của một bất đẳng thức trong tam giác"
slug: "10-ung-dung-cua-mot-bat-dang-thuc-trong-tam-giac"
section: "Phương pháp giải toán"
author: "Lê Quang Trung (GV Cao đẳng sư phạm Bạc Liêu)"
issue: 337
month: "07"
year: 2005
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/337/10-ung-dung-cua-mot-bat-dang-thuc-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/photos/banner-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Xét tam giác $ABC$ có các cạnh $AB = c$, $BC = a$, $CA = b$. Ta có các bất đẳng thức (BĐT) $a + b > c$, $a + c > b$, $b + c > a$, suy ra:

$$a + b + c > 2a;\qquad a + b + c > 2b;\qquad a + b + c > 2c.$$

Nếu ta đặt

$$\begin{cases} \delta_1 = a + b + c \\ \delta_2 = ab + ac + bc \\ \delta_3 = abc \end{cases}$$

thì $\delta_1 - 2a > 0$, $\delta_1 - 2b > 0$, $\delta_1 - 2c > 0$, suy ra $(\delta_1 - 2a)(\delta_1 - 2b)(\delta_1 - 2c) > 0$, hay

$$\delta_1^3 - 4\delta_1\delta_2 + 8\delta_3 < 0. \qquad (1)$$

Áp dụng bất đẳng thức Cô-si chúng ta lại có:

$$(\delta_1 - 2a)(\delta_1 - 2b) \le c^2; \qquad (\delta_1 - 2b)(\delta_1 - 2c) \le a^2; \qquad (\delta_1 - 2c)(\delta_1 - 2a) \le b^2.$$

Nhân theo từng vế ba BĐT trên suy ra $(\delta_1 - 2a)(\delta_1 - 2b)(\delta_1 - 2c) \le \delta_3$, hay

$$\delta_1^3 - 4\delta_1\delta_2 + 9\delta_3 \ge 0. \qquad (2)$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c$ hay $\triangle ABC$ là tam giác đều.

Sử dụng hai BĐT $(1)$ và $(2)$ vào một số bài toán hình học và lượng giác ta thấy rất hiệu quả. Sau đây là một số thí dụ minh họa.

### Thí dụ 1

*Giả sử $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:*

a) $a^3 + b^3 + c^3 + 2abc < a^2(b + c) + b^2(a + c) + c^2(a + b)$.

b) $\dfrac{a}{b + c - a} + \dfrac{b}{a + c - b} + \dfrac{c}{a + b - c} \ge 3$.

**Lời giải.**

a) Ta có:

$$a^2b + a^2c + b^2a + b^2c + c^2a + c^2b = (a + b + c)(ab + ac + bc) - 3abc = \delta_1\delta_2 - 3\delta_3.$$

Vì $a^3 + b^3 + c^3 = \delta_1^3 - 3\delta_1\delta_2 + 3\delta_3$ nên BĐT đã cho tương đương với $\delta_1^3 - 4\delta_1\delta_2 + 8\delta_3 < 0$. BĐT này đúng theo $(1)$. Vậy BĐT đã được chứng minh.

b) Ta có BĐT trên tương đương với:

$$\frac{a}{\delta_1 - 2a} + \frac{b}{\delta_1 - 2b} + \frac{c}{\delta_1 - 2c} \ge 3$$

$$\Leftrightarrow a(\delta_1 - 2b)(\delta_1 - 2c) + b(\delta_1 - 2a)(\delta_1 - 2c) + c(\delta_1 - 2a)(\delta_1 - 2b) \ge 3(\delta_1 - 2a)(\delta_1 - 2b)(\delta_1 - 2c)$$

$$\Leftrightarrow \delta_1^3 - 4\delta_1\delta_2 + 12\delta_3 \ge 3(-\delta_1^3 + 4\delta_1\delta_2 - 8\delta_3) \Leftrightarrow \delta_1^3 - 4\delta_1\delta_2 + 9\delta_3 \ge 0.$$

BĐT này đúng theo $(2)$. Đẳng thức xảy ra $\Leftrightarrow a = b = c \Leftrightarrow \triangle ABC$ là tam giác đều.

*Chú ý:* Hai câu này có thể chứng minh trực tiếp, tuy nhiên nếu biết $(1)$ và $(2)$ thì dễ thấy hướng giải hơn.

### Thí dụ 2

*Cho tam giác $ABC$ có diện tích $S$ và độ dài ba cạnh là $a, b, c$. Chứng minh rằng:*

$$a^4 + b^4 + c^4 \ge 16S^2.$$

**Lời giải.**

Ta có:

$$a^4 + b^4 + c^4 = (a^2 + b^2 + c^2)^2 - 2(a^2b^2 + b^2c^2 + c^2a^2)$$

$$= \left[(a + b + c)^2 - 2(ab + bc + ca)\right]^2 - 2\left[(ab + bc + ca)^2 - 2abc(a + b + c)\right] = \delta_1^4 - 4\delta_1^2\delta_2 + 2\delta_2^2 + 4\delta_1\delta_3.$$

Từ công thức Hê-rông $S = \sqrt{p(p - a)(p - b)(p - c)}$ với $p = \dfrac{a + b + c}{2} = \dfrac{\delta_1}{2}$, suy ra:

$$S^2 = p(p - a)(p - b)(p - c) = \frac{\delta_1}{16}(\delta_1 - 2a)(\delta_1 - 2b)(\delta_1 - 2c).$$

Khi đó BĐT đã cho tương đương với:

$$\delta_1^4 - 4\delta_1^2\delta_2 + 2\delta_2^2 + 4\delta_1\delta_3 \ge -\delta_1^4 + 4\delta_1^2\delta_2 - 8\delta_1\delta_3$$

$$\Leftrightarrow \delta_1^4 - 4\delta_1^2\delta_2 + 6\delta_1\delta_3 + \delta_2^2 \ge 0 \Leftrightarrow \delta_1(\delta_1^3 - 4\delta_1\delta_2 + 9\delta_3) + (\delta_2^2 - 3\delta_1\delta_3) \ge 0.$$

BĐT này đúng (vì $\delta_1^3 - 4\delta_1\delta_2 + 9\delta_3 \ge 0$ theo $(2)$ và $(x + y + z)^2 \ge 3(xy + yz + zx)$ với mọi $x, y, z$, đặt $x = ab, y = bc, z = ca$ thì $\delta_2^2 \ge 3\delta_1\delta_3$ hay $\delta_2^2 - 3\delta_1\delta_3 \ge 0$).

Đẳng thức xảy ra $\Leftrightarrow a = b = c$ hay $\triangle ABC$ là tam giác đều.

### Thí dụ 3

*Giả sử $A, B, C$ là ba góc của $\triangle ABC$. Chứng minh rằng:*

a) $1 < \cos A + \cos B + \cos C \le \dfrac{3}{2}$.

b) Nếu $\sin A + \sin B + \sin C = \sin 2A + \sin 2B + \sin 2C$ thì $\triangle ABC$ là tam giác đều.

**Lời giải.**

a) Đặt $a = BC$, $b = CA$, $c = AB$, $T = \cos A + \cos B + \cos C$. Theo định lí hàm số cô-sin cho $\triangle ABC$ ta có:

$$T = \frac{ab^2 + ac^2 + a^2b + a^2c + c^2a + c^2b - a^3 - b^3 - c^3}{2abc}$$

$$= \frac{\delta_1\delta_2 - 3\delta_3 - (\delta_1^3 - 3\delta_1\delta_2 + 3\delta_3)}{2\delta_3} = \frac{4\delta_1\delta_2 - \delta_1^3 - 6\delta_3}{2\delta_3}.$$

- Vì $4\delta_1\delta_2 - \delta_1^3 - 6\delta_3 > 2\delta_3$ theo $(1)$ nên $T > 1$.
- Vì $4\delta_1\delta_2 - \delta_1^3 - 6\delta_3 \le 3\delta_3$ theo $(2)$ nên $T \le \dfrac{3}{2}$.

Đẳng thức xảy ra khi $\triangle ABC$ là tam giác đều.

b) Theo định lí hàm số sin và định lí hàm cô-sin cho $\triangle ABC$ ta có:

$$\sin 2A + \sin 2B + \sin 2C = \frac{1}{R}(a\cos A + b\cos B + c\cos C)$$

$$= \frac{1}{R}\left(\frac{2a^2b^2 + 2a^2c^2 + 2b^2c^2 - a^4 - b^4 - c^4}{2abc}\right) = \frac{-\delta_1^4 + 4\delta_1^2\delta_2 - 8\delta_1\delta_3}{2R\delta_3}.$$

Vì $\sin A + \sin B + \sin C = \dfrac{a + b + c}{2R} = \dfrac{\delta_1}{2R}$ nên từ $\sin A + \sin B + \sin C = \sin 2A + \sin 2B + \sin 2C$ ta có:

$$\frac{-\delta_1^4 + 4\delta_1^2\delta_2 - 8\delta_1\delta_3}{2R\delta_3} = \frac{\delta_1}{2R} \Leftrightarrow -\delta_1^4 + 4\delta_1^2\delta_2 - 9\delta_1\delta_3 = 0 \Leftrightarrow \delta_1^3 - 4\delta_1\delta_2 + 9\delta_3 = 0 \Leftrightarrow a = b = c$$

theo $(2)$, hay $\triangle ABC$ là tam giác đều.

### Bài tập tự luyện

**Bài 1.** Gọi $a, b, c$ là độ dài ba cạnh của một tam giác, $p$ là nửa chu vi. Chứng minh rằng:

$$\frac{1}{p - a} + \frac{1}{p - b} + \frac{1}{p - c} \ge 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

Đẳng thức xảy ra khi nào?

**Bài 2.** Cho $\triangle ABC$ có $AB = c, BC = a, CA = b$ thỏa mãn hệ thức:

$$\frac{a\cos A + b\cos B + c\cos C}{a + b + c} = \frac{1}{2}.$$

Chứng minh rằng $\triangle ABC$ là tam giác đều.

**Bài 3.** Với $A, B, C$ là ba góc của một tam giác $ABC$ bất kì, chứng minh rằng:

$$\frac{1}{\sin^2 A} + \frac{1}{\sin^2 B} + \frac{1}{\sin^2 C} \ge \frac{1}{\cos^2\dfrac{A}{2}} + \frac{1}{\cos^2\dfrac{B}{2}} + \frac{1}{\cos^2\dfrac{C}{2}}.$$

Đẳng thức xảy ra khi nào?
