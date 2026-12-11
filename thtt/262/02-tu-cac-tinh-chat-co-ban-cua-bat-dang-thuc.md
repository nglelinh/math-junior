---
layout: thtt_article
title: "Từ các tính chất cơ bản của bất đẳng thức"
slug: "02-tu-cac-tinh-chat-co-ban-cua-bat-dang-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Vũ Đức Cảnh (Đại học An Ninh – Hà Nội)"
issue: 262
month: "04"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/262/02-tu-cac-tinh-chat-co-ban-cua-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Ta đã biết các tính chất cơ bản của bất đẳng thức được coi là những yếu tố nền tảng, cơ sở để từ đó xây dựng được các bất đẳng thức mới phức tạp hơn. Ngược lại muốn chứng minh một bất đẳng thức, ta cần phải sử dụng các tính chất cơ bản của bất đẳng thức và các bất đẳng thức quen thuộc như Côsi, Bunhiacôpxki sau khi biến đổi biểu thức hoặc thêm bớt vào biểu thức một số hạng nào đó.

Sau đây là một số ví dụ minh họa:

## Ví dụ 1

Cho $a, b, c$ là ba số thực dương. Chứng minh rằng:
$$\frac{(a+b)^2}{c} + \frac{(b+c)^2}{a} + \frac{(c+a)^2}{b} \ge 4(a+b+c). \qquad (1)$$

**Giải.**

*Cách 1.* Ta có:
$$(1) \iff \frac{(a+b)^2}{c} + \frac{(b+c)^2}{a} + \frac{(c+a)^2}{b} + 4(a+b+c) \ge 8(a+b+c). \qquad (2)$$

Mặt khác, theo bất đẳng thức Côsi, ta có:
$$\frac{(a+b)^2}{c} + 4c \ge 2\sqrt{\frac{(a+b)^2}{c} \cdot 4c}$$
hay
$$\frac{(a+b)^2}{c} + 4c \ge 4(a+b).$$

Chứng minh tương tự, ta cũng có:
$$\frac{(b+c)^2}{a} + 4a \ge 4(b+c); \qquad \frac{(c+a)^2}{b} + 4b \ge 4(c+a).$$

Cộng từng vế ba bất đẳng thức trên sẽ thu được $(2)$. Từ đó có điều phải chứng minh.

*Cách 2.* Ta có:
$$(1) \iff \left[\frac{(a+b)^2}{c} + \frac{(b+c)^2}{a} + \frac{(c+a)^2}{b}\right](a+b+c) \ge 4(a+b+c)^2. \qquad (3)$$

Áp dụng bất đẳng thức Bunhiacôpxki, ta có:
$$\begin{aligned}
4(a+b+c)^2 &= [(a+b) + (b+c) + (c+a)]^2 \\
&= \left[\left(\frac{a+b}{\sqrt{c}}\right)\cdot \sqrt{c} + \left(\frac{b+c}{\sqrt{a}}\right)\cdot \sqrt{a} + \left(\frac{c+a}{\sqrt{b}}\right)\cdot \sqrt{b}\right]^2 \\
&\le \left[\left(\frac{a+b}{\sqrt{c}}\right)^2 + \left(\frac{b+c}{\sqrt{a}}\right)^2 + \left(\frac{c+a}{\sqrt{b}}\right)^2\right]\left[(\sqrt{c})^2 + (\sqrt{a})^2 + (\sqrt{b})^2\right] \\
&= \left[\frac{(a+b)^2}{c} + \frac{(b+c)^2}{a} + \frac{(c+a)^2}{b}\right](a+b+c).
\end{aligned}$$

Suy ra bất đẳng thức $(3)$ đúng. Từ đó có điều phải chứng minh.

## Ví dụ 2

Cho $a, b, c$ là ba số dương. Chứng minh rằng:
$$\frac{a^3}{b} + \frac{b^3}{c} + \frac{c^3}{a} \ge a^2 + b^2 + c^2. \qquad (4)$$

**Giải.** Ta có:
$$(4) \iff 2\left(\frac{a^3}{b} + \frac{b^3}{c} + \frac{c^3}{a}\right) + (a^2 + b^2 + c^2) \ge 3(a^2 + b^2 + c^2). \qquad (5)$$

Áp dụng bất đẳng thức Côsi:
$$\frac{a^3}{b} + \frac{a^3}{b} + b^2 \ge 3\sqrt[3]{\frac{a^3}{b} \cdot \frac{a^3}{b} \cdot b^2}$$
hay
$$2\cdot \frac{a^3}{b} + b^2 \ge 3a^2.$$

Chứng minh tương tự, ta cũng có:
$$2\cdot \frac{b^3}{c} + c^2 \ge 3b^2; \qquad 2\cdot \frac{c^3}{a} + a^2 \ge 3c^2.$$

Cộng từng vế ba bất đẳng thức trên ta thu được $(5)$. Từ đó có điều phải chứng minh.

## Ví dụ 3

Cho $a, b, c, d$ là các số dương. Đặt
$$M = \frac{a+b}{a+b+c} + \frac{b+c}{b+c+d} + \frac{c+d}{c+d+a} + \frac{d+a}{d+a+b}.$$
Chứng minh rằng: $2 < M < 3$.

**Giải.** Vì $a, b, c, d$ là các số dương nên $a+b+c$, $b+c+d$, $c+d+a$, $d+a+b$ đều nhỏ hơn $a+b+c+d$.

Do đó, ta có:
$$M > \frac{a+b}{a+b+c+d} + \frac{b+c}{a+b+c+d} + \frac{c+d}{a+b+c+d} + \frac{d+a}{a+b+c+d} = \frac{2(a+b+c+d)}{a+b+c+d} = 2 \qquad (6)$$
và
$$\begin{aligned}
M &= \left(1 - \frac{c}{a+b+c}\right) + \left(1 - \frac{d}{b+c+d}\right) + \left(1 - \frac{a}{c+d+a}\right) + \left(1 - \frac{b}{d+a+b}\right) \\
&= 4 + \frac{(-c)}{a+b+c} + \frac{(-d)}{b+c+d} + \frac{(-a)}{c+d+a} + \frac{(-b)}{d+a+b} \\
&< 4 + \frac{(-c)}{a+b+c+d} + \frac{(-d)}{a+b+c+d} + \frac{(-a)}{a+b+c+d} + \frac{(-b)}{a+b+c+d} \\
&= 4 - \frac{a+b+c+d}{a+b+c+d} = 3. \qquad (7)
\end{aligned}$$

Từ $(6)$ và $(7)$ ta có: $2 < M < 3$ (Đpcm).

## Ví dụ 4

Cho $x \ge y \ge z > 0$. Chứng minh rằng:
$$\frac{x^2 y}{z} + \frac{y^2 z}{x} + \frac{z^2 x}{y} \ge x^2 + y^2 + z^2.$$

**Giải.** Xét hiệu:
$$H = \left(\frac{x^2 y}{z} + \frac{y^2 z}{x} + \frac{z^2 x}{y}\right) - (x^2 + y^2 + z^2) = \frac{x^2(y-z)}{z} + \frac{y^2(z-x)}{x} + \frac{z^2(x-y)}{y}.$$

Từ giả thiết $z \le y$ và $x^2(y-z) \ge 0$ suy ra:
$$\frac{x^2(y-z)}{z} \ge \frac{x^2(y-z)}{y};$$
từ $x \ge y$ và $y^2(z-x) \le 0$ suy ra:
$$\frac{y^2(z-x)}{x} \ge \frac{y^2(z-x)}{y}.$$

Do đó:
$$H \ge \frac{x^2(y-z) + y^2(z-x) + z^2(x-y)}{y}$$
$$\begin{aligned}
\implies yH &\ge x^2[(y-x) + (x-z)] + y^2(z-x) + z^2(x-y) \\
&= (x-y)(z^2 - x^2) + (x-z)(x^2 - y^2) \\
&= (x-y)(x-z)[(x+y) - (x+z)] \\
&= (x-y)(x-z)(y-z) \ge 0 \quad (\text{do } x \ge y \ge z > 0).
\end{aligned}$$

Vậy $H \ge 0$, từ đó ta có điều phải chứng minh.

## Ví dụ 5

Cho $a, b, c$ là ba số dương. Chứng minh rằng:
$$\frac{a^2}{b^2 + c^2} + \frac{b^2}{c^2 + a^2} + \frac{c^2}{a^2 + b^2} \ge \frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b}.$$

**Giải.** Do vai trò của $a, b, c$ là như nhau nên ta có thể giả sử $a \ge b \ge c > 0$.

Vì $1 \ge \frac{b}{a} \ge \frac{c}{a} > 0$ nên $\left(\frac{b}{a}\right)^2 \le \frac{b}{a}$; $\left(\frac{c}{a}\right)^2 \le \frac{c}{a}$, suy ra
$$\frac{b}{a} + \frac{c}{a} \ge \left(\frac{b}{a}\right)^2 + \left(\frac{c}{a}\right)^2 \iff a^2(b+c) \ge a(b^2 + c^2).$$

Từ đó kết hợp với $0 < (b^2 + c^2)(b+c) \le (a^2 + c^2)(a+c)$ có:
$$\frac{a^2}{b^2 + c^2} - \frac{a}{b+c} = \frac{a^2(b+c) - a(b^2 + c^2)}{(b^2 + c^2)(b+c)} \ge \frac{a^2(b+c) - a(b^2 + c^2)}{(a^2 + c^2)(a+c)}. \qquad (8)$$

Vì $\frac{a}{c} \ge \frac{b}{c} \ge 1$ nên $\left(\frac{a}{c}\right)^2 \ge \frac{a}{c}$; $\left(\frac{b}{c}\right)^2 \ge \frac{b}{c}$, suy ra
$$\frac{a}{c} + \frac{b}{c} \le \left(\frac{a}{c}\right)^2 + \left(\frac{b}{c}\right)^2 \iff c^2(a+b) \le c(a^2 + b^2).$$

Từ đó kết hợp với $0 < (a^2 + c^2)(a+c) \le (a^2 + b^2)(a+b)$ có:
$$\frac{c^2}{a^2 + b^2} - \frac{c}{a+b} = \frac{c^2(a+b) - c(a^2 + b^2)}{(a^2 + b^2)(a+b)} \ge \frac{c^2(a+b) - c(a^2 + b^2)}{(a^2 + c^2)(a+c)}. \qquad (9)$$

Có:
$$\frac{b^2}{c^2 + a^2} - \frac{b}{c+a} = \frac{b^2(c+a) - b(c^2 + a^2)}{(a^2 + c^2)(a+c)}. \qquad (10)$$

Cộng từng vế $(8)$, $(9)$ và $(10)$, ta được:
$$\frac{a^2}{b^2 + c^2} - \frac{a}{b+c} + \frac{c^2}{a^2 + b^2} - \frac{c}{a+b} + \frac{b^2}{c^2 + a^2} - \frac{b}{c+a} \ge 0$$
$$\iff \frac{a^2}{b^2 + c^2} + \frac{b^2}{c^2 + a^2} + \frac{c^2}{a^2 + b^2} \ge \frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b}. \quad \text{(Đpcm).}$$

## Bài tập

Nhiều bất đẳng thức trong kì thi chọn học sinh giỏi hoặc thi vào Đại học có thể chứng minh tương tự như trên. Mời các bạn thử sức với các bài tập sau:

**Bài tập 1.** Cho $a, b, c$ là độ dài các cạnh của một tam giác. Chứng minh:
1. $\sqrt{\dfrac{a}{b+c-a}} + \sqrt{\dfrac{b}{c+a-b}} + \sqrt{\dfrac{c}{a+b-c}} \ge 3$.
2. $\dfrac{a(b+c)}{b+c-a} + \dfrac{b(c+a)}{c+a-b} + \dfrac{c(a+b)}{a+b-c} \ge 2(a+b+c)$.

**Bài tập 2.** Cho $a, b, c$ là ba số dương. Chứng minh:
1. $\dfrac{a^2}{b+c} + \dfrac{b^2}{c+a} + \dfrac{c^2}{a+b} \ge \dfrac{3(ab+bc+ca)}{2(a+b+c)}$.
2. $\dfrac{a^2}{b^3} + \dfrac{b^2}{c^3} + \dfrac{c^2}{a^3} \ge \dfrac{ab+bc+ca}{abc}$.

**Bài tập 3.** Cho $n$ là một số nguyên dương. Chứng minh rằng:
$$\frac{1}{1^3} + \frac{1}{2^3} + \dots + \frac{1}{n^3} < \frac{5}{4}.$$

**Bài tập 4.** Hãy tổng quát hóa kết quả của ví dụ 4 và ví dụ 5 ở trên.
