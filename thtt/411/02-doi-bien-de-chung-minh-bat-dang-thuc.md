---
layout: thtt_article
title: "Đổi biến để chứng minh bất đẳng thức"
slug: "02-doi-bien-de-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Lê Anh Tuấn (GV Đại học Đồng Nai)"
issue: 411
month: "09"
year: 2011
magazine_pages: "2, 27"
pages: "2, 27"
lang: vi
permalink: /thtt/411/02-doi-bien-de-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Khi chứng minh bất đẳng thức (BĐT), việc đổi biến một cách linh hoạt có thể làm cho BĐT ban đầu trở nên đơn giản hơn hoặc giúp ta có thêm một hướng giải quyết bài toán. Bài viết này chúng tôi xin đề cập đến vấn đề đó thông qua một số thí dụ minh họa sau.

**★ Thí dụ 1.** *Cho $a, b$ khác $0$. Chứng minh rằng*

$$\frac{a^2}{b^2} + \frac{b^2}{a^2} - 3\left(\frac{a}{b} + \frac{b}{a}\right) + 4 \ge 0.$$

**Lời giải.** Đặt $x = \dfrac{a}{b} + \dfrac{b}{a}$.

Ta có $|x| = \dfrac{a^2 + b^2}{|ab|} \ge 2$.

Khi đó

$$\text{VT} = \left(\frac{a}{b} + \frac{b}{a}\right)^2 - 3\left(\frac{a}{b} + \frac{b}{a}\right) + 2 = x^2 - 3x + 2 = (x - 2)(x - 1) \ge 0$$

(luôn đúng do $|x| \ge 2$). $\blacksquare$

**★ Thí dụ 2.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$(a + b - c)(b + c - a)(c + a - b) \le abc.$$

**Lời giải.** Đặt $x = a + b - c$; $y = b + c - a$; $z = c + a - b$. Do $a, b, c$ là độ dài ba cạnh của một tam giác nên $x > 0$; $y > 0$; $z > 0$ và

$$a = \frac{x + z}{2}; \quad b = \frac{x + y}{2}; \quad c = \frac{y + z}{2}.$$

BĐT đã cho trở thành

$$xyz \le \frac{x + z}{2} \cdot \frac{x + y}{2} \cdot \frac{y + z}{2}.$$

Điều này chứng minh được nhờ áp dụng BĐT Cauchy cho hai số dương với ba thừa số ở vế phải. $\blacksquare$

**★ Thí dụ 3.** *Cho $a, b, c$ là các số dương. Chứng minh rằng*

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2} \quad \text{(BĐT Nesbit)}.$$

**Lời giải.** Đặt $x = b + c$; $y = c + a$; $z = a + b$.

Suy ra $a = \dfrac{y + z - x}{2}$; $b = \dfrac{x + z - y}{2}$; $c = \dfrac{x + y - z}{2}$.

Khi đó VT của BĐT đã cho trở thành

$$\frac{1}{2}\left(\left(\frac{y}{x} + \frac{x}{y}\right) + \left(\frac{z}{x} + \frac{x}{z}\right) + \left(\frac{y}{z} + \frac{z}{y}\right)\right) - \frac{3}{2} \ge \frac{1}{2}(2 + 2 + 2) - \frac{3}{2} = \frac{3}{2} \quad \text{(đpcm). } \blacksquare$$

**★ Thí dụ 4.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$\frac{a}{b + c - a} + \frac{b}{a + c - b} + \frac{c}{a + b - c} \ge 3.$$

**Lời giải.** Đặt $x = b + c - a$; $y = a + c - b$; $z = a + b - c$. Do $a, b, c$ là độ dài ba cạnh của một tam giác nên $x > 0$; $y > 0$; $z > 0$ và

$$a = \frac{y + z}{2}; \quad b = \frac{x + z}{2}; \quad c = \frac{x + y}{2}.$$

Khi đó VT của BĐT đã cho trở thành

$$\frac{1}{2}\left(\left(\frac{y}{x} + \frac{x}{y}\right) + \left(\frac{z}{x} + \frac{x}{z}\right) + \left(\frac{y}{z} + \frac{z}{y}\right)\right) \ge \frac{1}{2}(2 + 2 + 2) = 3 \quad \text{(đpcm). } \blacksquare$$

**★ Thí dụ 5.** *Cho $a, b, c$ là ba số dương. Chứng minh rằng*

$$\frac{a}{2a + b + c} + \frac{b}{a + 2b + c} + \frac{c}{a + b + 2c} \le \frac{3}{4}.$$

**Lời giải.** Đặt $x = 2a + b + c$; $y = a + 2b + c$; $z = a + b + 2c$.

Suy ra $4a = 3x - y - z$; $4b = 3y - x - z$; $4c = 3z - x - y$.

BĐT đã cho tương đương với

$$\frac{4a}{2a + b + c} + \frac{4b}{a + 2b + c} + \frac{4c}{a + b + 2c} \le 3.$$

Ta có

$$\text{VT} = \frac{3x - y - z}{x} + \frac{3y - x - z}{y} + \frac{3z - x - y}{z} = 9 - \left(\left(\frac{y}{x} + \frac{x}{y}\right) + \left(\frac{z}{y} + \frac{y}{z}\right) + \left(\frac{z}{x} + \frac{x}{z}\right)\right) \le 3 \quad \text{(đpcm). } \blacksquare$$

**★ Thí dụ 6.** *Cho $a + b + c = 1$; $3a + 2b > c$; $3b + 2c > a$; $3c + 2a > b$. Chứng minh rằng*

$$\frac{1}{3a + 2b - c} + \frac{1}{3b + 2c - a} + \frac{1}{3c + 2a - b} \ge \frac{9}{4}.$$

**Lời giải.** Đặt $x = 3a + 2b - c$; $y = 3b + 2c - a$; $z = 3c + 2a - b$.

Từ giả thiết, ta có $x, y, z$ đều dương và

$$x + y + z = 4(a + b + c) = 4.$$

Khi đó BĐT đã cho trở thành

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{9}{4} \Leftrightarrow 4\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 9$$

$$\Leftrightarrow (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 9 \Leftrightarrow 3 + \left(\frac{x}{y} + \frac{y}{x}\right) + \left(\frac{x}{z} + \frac{z}{x}\right) + \left(\frac{y}{z} + \frac{z}{y}\right) \ge 9.$$

BĐT này đúng do áp dụng BĐT Cauchy cho hai số dương (đpcm). $\blacksquare$

### Bài tập tự luyện

Cuối cùng mời bạn đọc tự luyện tập thông qua các bài toán sau:

**1.** Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh các bất đẳng thức sau:

a) $\dfrac{a}{2b + 2c - a} + \dfrac{b}{2c + 2a - b} + \dfrac{c}{2a + 2b - c} \ge 1$.

b) $\dfrac{a}{\sqrt{b + c - a}} + \dfrac{b}{\sqrt{a + c - b}} + \dfrac{c}{\sqrt{a + b - c}} \ge \sqrt{a} + \sqrt{b} + \sqrt{c}$.

**2.** Cho $a, b, c$ là các số dương. Chứng minh rằng

$$\frac{4}{2a + b + c} + \frac{4}{a + 2b + c} + \frac{4}{a + b + 2c} \le \frac{9}{a + b + c}.$$
