---
layout: thtt_article
title: "Tạo phần dư kết hợp hằng đẳng thức để chứng minh bất đẳng thức"
slug: "01-tao-phan-du-ket-hop-hang-dang-thuc-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học Cơ sở"
author: "Phạm Văn Sơn (GV THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ)"
issue: 552
month: 6
year: 2023
magazine_pages: "1–6"
pages: "1–6"
lang: vi
permalink: /thtt/552/01-tao-phan-du-ket-hop-hang-dang-thuc-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Hằng đẳng thức là dạng toán rất cơ bản của chương trình môn Toán THCS và THPT. Xuất phát từ ý tưởng biến đổi $f(x)$ bất kì thành dạng $f(x) = (x - a)^2 g(x) + h(x),\ a \in \mathbb{R}$, bài viết này giới thiệu đến bạn đọc cách *"Tạo lượng dư kết hợp hằng đẳng thức"* để giải một dạng toán bất đẳng thức mà trước nay chúng ta thường dùng phương pháp hệ số bất định để xử lí.

## I. Dạng $f(a) + f(b) + f(c) \ge m(a^k + b^k + c^k)$ (hoặc $\le$)

**Thí dụ 1.** *Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh rằng:*
$$\frac{1}{1 + a^2} + \frac{1}{1 + b^2} + \frac{1}{1 + c^2} \ge \frac{3}{2} \quad (1).$$

**Phân tích và hướng dẫn giải.** Dự đoán dấu "=" xảy ra khi $a = b = c = 1$, khi đó $\dfrac{1}{1 + x^2} = \dfrac{1}{2}$. Xét:
$$\frac{1}{1 + x^2} - \frac{1}{2} = (1 - x)\frac{1 + x}{2(1 + x^2)} = (1 - x)\left[\frac{1 + x}{2(1 + x^2)} - \frac{1}{2}\right] + \frac{1 - x}{2} = (1 - x)^2\frac{x}{2(x^2 + 1)} + \frac{1 - x}{2} \ge \frac{1 - x}{2}.$$
Suy ra $\dfrac{1}{1 + x^2} \ge 1 - \dfrac{x}{2}$ với $x > 0$. Thay $x$ bởi $a, b, c$ rồi cộng từng vế ta được:
$$\frac{1}{1 + a^2} + \frac{1}{1 + b^2} + \frac{1}{1 + c^2} \ge 3 - \frac{a + b + c}{2} = \frac{3}{2}.$$

**Thí dụ 2.** *Cho $a, b, c > 0$ và $a^2 + b^2 + c^2 = 3$. Chứng minh rằng:*
$$2(a^3 + b^3 + c^3) \ge \frac{3}{2} + \frac{3}{2}(a + b + c) \quad (2).$$

**Phân tích và hướng dẫn giải.** Đặt $f(x) = 2x^3 - \dfrac{3}{2}x\ (x > 0)$. Dự đoán dấu "=" khi $a = b = c = 1$, khi đó $f(1) = \dfrac{1}{2}$. Tạo hằng đẳng thức $(x - 1)^2$ và phần dư bậc hai:
$$2x^3 - \frac{3}{2}x - \frac{1}{2} = (x^2 - 1)\left(\frac{2x^2 + 2x + \frac{1}{2} }{x + 1} - \frac{9}{4}\right) + \frac{9x^2}{4} - \frac{9}{4} = \frac{1}{4}(x - 1)^2(8x + 7) + \frac{9}{4}x^2 - \frac{9}{4} \ge \frac{9}{4}x^2 - \frac{9}{4}.$$
Suy ra $2x^3 - \dfrac{3}{2}x \ge \dfrac{9}{4}x^2 - \dfrac{7}{4}$. Thay $x$ bởi $a, b, c$ rồi cộng từng vế:
$$\left(2a^3 - \frac{3}{2}a\right) + \left(2b^3 - \frac{3}{2}b\right) + \left(2c^3 - \frac{3}{2}c\right) \ge \frac{9}{4}(a^2 + b^2 + c^2) - \frac{21}{4} = \frac{27}{4} - \frac{21}{4} = \frac{3}{2}.$$

**Thí dụ 3.** *Cho $a, b, c > 0$ và $a^3 + b^3 + c^3 = 3$. Chứng minh rằng:*
$$4\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + 5(a^2 + b^2 + c^2) \ge 27 \quad (3).$$

**Phân tích và hướng dẫn giải.** Đặt $f(x) = \dfrac{4}{x} + 5x^2\ (x > 0)$, $f(1) = 9$. Xét:
$$\frac{4}{x} + 5x^2 - 9 = (x^3 - 1)\left[\frac{5x^2 + 5x - 4}{x(x^2 + x + 1)} - 2\right] + 2x^3 - 2 = (x - 1)^2\cdot\frac{-2x^2 + x + 4}{x} + 2x^3 - 2.$$
Vì $a^3 + b^3 + c^3 = 3 \Rightarrow 0 < a, b, c < \sqrt[3]{3}$, mà với $0 < x < \sqrt[3]{3}$ thì $-2x^2 + x + 4 > 0$, nên $\dfrac{4}{x} + 5x^2 \ge 2x^3 + 7$. Thay $x$ bởi $a, b, c$ rồi cộng từng vế được $4\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) + 5(a^2 + b^2 + c^2) \ge 2(a^3 + b^3 + c^3) + 21 = 27$.

## II. Dạng $f(a, b) + f(b, c) + f(c, a) \ge m(a^k + b^k + c^k)$ (hoặc $\le$)

**Thí dụ 4.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{a^3}{a^2 + 3ab + b^2} + \frac{b^3}{b^2 + 3bc + c^2} + \frac{c^3}{c^2 + 3ca + a^2} \ge \frac{a + b + c}{5} \quad (4).$$

**Phân tích và hướng dẫn giải.** Với $x, y > 0$, xét:
$$\frac{x^3}{x^2 + 3xy + y^2} - \frac{x}{5} = (x - y)\left(\frac{4x^2 + yx}{5x^2 + 15xy + 5y^2} - \frac{1}{5}\right) + \frac{x - y}{5} = (x - y)^2\cdot\frac{3x + y}{5(x^2 + 3xy + y^2)} + \frac{x - y}{5} \ge \frac{x - y}{5}.$$
Suy ra $\dfrac{x^3}{x^2 + 3xy + y^2} \ge \dfrac{2x - y}{5}$. Thay $(x, y)$ lần lượt bởi $(a, b); (b, c); (c, a)$ rồi cộng từng vế ta được đpcm.

**Thí dụ 5.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{5a^3 - b^3}{ab + 3a^2} + \frac{5b^3 - c^3}{bc + 3b^2} + \frac{5c^3 - a^3}{ac + 3c^2} \le a + b + c \quad (5).$$

**Phân tích và hướng dẫn giải.** Với $x, y > 0$, xét:
$$\frac{5x^3 - y^3}{xy + 3x^2} - x = (x - y)\left(\frac{2x^2 + yx + y^2}{xy + 3x^2} - 1\right) + x - y = -(x - y)^2\cdot\frac{x + y}{xy + 3x^2} + x - y \le x - y.$$
Suy ra $\dfrac{5x^3 - y^3}{xy + 3x^2} \le 2x - y$. Thay $(x, y)$ lần lượt bởi $(a, b); (b, c); (c, a)$ rồi cộng từng vế ta được đpcm.

**Thí dụ 6.** *Cho $a, b, c, d > 0$. Chứng minh rằng:*
$$\frac{a^2}{b^5} + \frac{b^2}{c^5} + \frac{c^2}{d^5} + \frac{d^2}{a^5} \ge \frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3} + \frac{1}{d^3} \quad (6).$$

**Phân tích và hướng dẫn giải.** Đặt $x = \dfrac{1}{a},\ y = \dfrac{1}{b},\ z = \dfrac{1}{c},\ t = \dfrac{1}{d} > 0$, bất đẳng thức trở thành $\dfrac{y^5}{x^2} + \dfrac{z^5}{y^2} + \dfrac{t^5}{z^2} + \dfrac{x^5}{t^2} \ge x^3 + y^3 + z^3 + t^3$. Xét:
$$\frac{y^5}{x^2} - y^3 = (y^3 - x^3)\left(\frac{y^3(y + x)}{x^2y^2 + x^3y + x^4} - \frac{2}{3}\right) + \frac{2}{3}(y^3 - x^3) = (y - x)^2\cdot\frac{3y^3 + 6y^2x + 4yx^2 + 2x^3}{3x^2} + \frac{2}{3}(y^3 - x^3) \ge \frac{2}{3}(y^3 - x^3).$$
Suy ra $\dfrac{y^5}{x^2} \ge \dfrac{5}{3}y^3 - \dfrac{2}{3}x^3$. Cộng bốn bất đẳng thức tương tự thu được đpcm.

**Thí dụ 7.** *Cho $x, y, z > 0$. Chứng minh rằng:*
$$\sqrt{13x^2 - 8xy + 20y^2} + \sqrt{13y^2 - 8yz + 20z^2} + \sqrt{13z^2 - 8xz + 20x^2} \ge 5x + 5y + 5z \quad (7).$$

**Lời giải.** Xét:
$$\sqrt{13x^2 - 8xy + 20y^2} - 5x = (y - x)\left(\frac{12x + 20y}{\sqrt{13x^2 - 8xy + 20y^2} + 5x} - \frac{16}{5}\right) + \frac{16}{5}(y - x)$$
$$= \frac{244}{5}(y - x)^2\cdot\frac{5y + 3x}{(\sqrt{13x^2 - 8xy + 20y^2} + 5x)(25y - 5x + 4\sqrt{13x^2 - 8xy + 20y^2})} + \frac{16}{5}(y - x).$$
Ta kiểm tra $25y - 5x + 4\sqrt{13x^2 - 8xy + 20y^2} > 0$ (đúng với mọi $x, y > 0$ vì bình phương hai vế của $25y + 4\sqrt{13x^2 - 8xy + 20y^2} > 5x$ cho $64(x - y)^2 + 881y^2 + 119x^2 + 200y\sqrt{13x^2 - 8xy + 20y^2} > 0$).
Do đó $\sqrt{13x^2 - 8xy + 20y^2} \ge \dfrac{16}{5}y + \dfrac{9}{5}x$. Thiết lập hai bất đẳng thức tương tự rồi cộng từng vế ta được đpcm. Dấu "=" xảy ra khi $x = y = z$.

## Bài tập

1. Cho $x, y, z > 0$ thỏa mãn $\sqrt{xy} + \sqrt{yz} + \sqrt{zx} = 1$. Tìm GTNN của biểu thức:
   $$\sqrt{2x^2 + 3xy + 4y^2} + \sqrt{2y^2 + 3yz + 4z^2} + \sqrt{2z^2 + 3xz + 4x^2}.$$
2. Cho $x, y, z > 0$ thỏa mãn $x + y + z = 3$. Chứng minh rằng:
   $$\frac{1}{\sqrt{x^2 + xy + y^2} } + \frac{1}{\sqrt{y^2 + yz + z^2} } + \frac{1}{\sqrt{z^2 + xz + x^2} } \ge \sqrt{3}.$$
3. Chứng minh rằng với $a, b, c > 0$ thì:
   $$\frac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \frac{(2b + a + c)^2}{2b^2 + (a + c)^2} + \frac{(2c + b + a)^2}{2c^2 + (b + a)^2} \le 8.$$
4. Chứng minh rằng với $a, b, c$ không âm thì:
   $$\frac{a^3}{2a^2 + b^2} + \frac{b^3}{2b^2 + c^2} + \frac{c^3}{2c^2 + a^2} \ge \frac{a + b + c}{3}.$$
5. Cho $a, b, c$ là các số dương, chứng minh rằng:
   $$\frac{a^{n+1} + b^{n+1} }{a^n + b^n} + \frac{b^{n+1} + c^{n+1} }{b^n + c^n} + \frac{c^{n+1} + a^{n+1} }{c^n + a^n} \ge a + b + c$$
   với mọi $n$ nguyên dương.
