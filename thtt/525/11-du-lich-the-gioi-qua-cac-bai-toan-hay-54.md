---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 54, Đề bài toán 56 & Đố vui Số xuôi ngược"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-54"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu & Việt Hải (Hà Nội)"
issue: 525
month: 3
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/525/11-du-lich-the-gioi-qua-cac-bai-toan-hay-54/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 54 (Japan TST 2004)

*Chứng minh rằng với $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 1$ thì ta có bất đẳng thức:*
$$\frac{1 + x}{1 - x} + \frac{1 + y}{1 - y} + \frac{1 + z}{1 - z} \le \frac{2x}{y} + \frac{2y}{z} + \frac{2z}{x} \quad (1).$$

**Lời giải.** Bất đẳng thức $(1)$ tương đương với:
$$\frac{2x + y + z}{y + z} + \frac{2y + z + x}{z + x} + \frac{2z + x + y}{x + y} \le \frac{2x}{y} + \frac{2y}{z} + \frac{2z}{x}$$
$$\Leftrightarrow \frac{2x}{y + z} + \frac{2y}{z + x} + \frac{2z}{x + y} + 3 \le \frac{2x}{y} + \frac{2y}{z} + \frac{2z}{x}$$
$$\Leftrightarrow \frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y} + \frac{3}{2} \le \frac{x}{y} + \frac{y}{z} + \frac{z}{x}$$
$$\Leftrightarrow \left(\frac{x}{y} - \frac{x}{y + z}\right) + \left(\frac{y}{z} - \frac{y}{z + x}\right) + \left(\frac{z}{x} - \frac{z}{x + y}\right) \ge \frac{3}{2}$$
$$\Leftrightarrow \frac{xz}{y(y + z)} + \frac{yx}{z(z + x)} + \frac{zy}{x(x + y)} \ge \frac{3}{2} \quad (2).$$

Theo bất đẳng thức Schwarz ta có:
$$\frac{xz}{y(y + z)} + \frac{yx}{z(z + x)} + \frac{zy}{x(x + y)} = \frac{1}{xyz}\left(\frac{x^2z^2}{y + z} + \frac{y^2x^2}{z + x} + \frac{z^2y^2}{x + y}\right) \ge \frac{(xy + yz + zx)^2}{2xyz(x + y + z)} \quad (3).$$

Với mọi $a, b, c$ ta luôn có $(a + b + c)^2 \ge 3(ab + bc + ca)$ nên $(xy + yz + zx)^2 \ge 3xyz(x + y + z)$, hay $\dfrac{(xy + yz + zx)^2}{2xyz(x + y + z)} \ge \dfrac{3}{2}$.
Từ $(2)$ và $(3)$ suy ra $(1)$ được chứng minh. Dấu "$=$" xảy ra khi $x = y = z = \dfrac{1}{3}$.

*Nhận xét (Như Hoàng, Hà Nội):* Tuyên dương các bạn có lời giải tốt từ Thừa Thiên Huế, Bến Tre và Nam Định.

---

## Bài tập đề nghị *(Gửi lời giải trước ngày 30.4.2021)*

**Bài toán 56.** *$BCED$ là tứ giác lồi sao cho $\widehat{BDC} = \widehat{CEB} = 90^\circ$ và $BE$ cắt $CD$ tại $A$. Gọi $F, G$ lần lượt là trung điểm của các cạnh $DE, BC$. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Chứng minh rằng $AO$ và $FG$ song song với nhau.*

*Khánh Hữu (Hà Nội)*

---

## Đố vui: Số xuôi ngược

Cho số nguyên dương viết trong hệ thập phân $a = \overline{a_n a_{n-1}\dots a_1 a_0}$ với $a_n > 0$, ta gọi *số viết ngược* của số $a$ là số $b = \overline{a_0 a_1 \dots a_{n-1} a_n}$. Số nguyên dương $a$ được gọi là *số xuôi ngược* (*palindromic number*) nếu $a = b$, chẳng hạn: $3; 22; 121; 34543; 345543; \dots$

Chữ *palindrome* lần đầu tiên được nhà biên kịch Ben Jonson dùng vào thế kỉ XVII khi ghép hai từ gốc Hy Lạp là *palin* (ngược lại) và *dromos* (di chuyển, chạy, chảy).

Số viết ngược của số $2021$ là số $1202$, ta thấy điều thú vị sau: $1202^2 = 1444804$, số này là số viết ngược của số $4084441 = 2021^2$. Tính chất khác: tích của số $211$ với số viết ngược của nó bằng $211 \cdot 112 = 23632$, tích này là số xuôi ngược.

**Bài toán.** *Hãy tìm các số nguyên dương gồm bốn chữ số viết trong hệ thập phân sao cho tích của số đó với số viết ngược của nó là một số xuôi ngược gồm bảy chữ số.*

*Việt Hải (Hà Nội)*
