---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Việt Hải (Hà Nội), Trần Văn Hạnh (Quảng Ngãi)"
issue: 481
month: "07"
year: 2017
magazine_pages: "43–44"
pages: [45, 46]
lang: vi
permalink: /thtt/481/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 1

Cho các số $a, x, y$ thỏa mãn $x + y \ge a > 0$. Chứng minh rằng $x^4 + y^4 \ge \dfrac{a^4}{8}$. Đẳng thức xảy ra khi nào?

**Lời giải.** Ta chứng minh $8(x^4 + y^4) \ge a^4$ theo 4 cách:

- **Cách giải 1 (Khai triển lũy thừa bậc 4).**
$$a^4 \le (x + y)^4 = x^4 + y^4 + 6x^2 y^2 + 4xy(x^2 + y^2) \le x^4 + y^4 + 3(x^4 + y^4) + 2(x^2 + y^2)^2 = 6(x^4 + y^4) + 4x^2 y^2 \le 8(x^4 + y^4).$$
Dấu bằng xảy ra khi $x = y = \dfrac{a}{2}$.

- **Cách giải 2 (Bình phương hai lần).** Từ $x + y \ge a > 0 \Rightarrow (x + y)^2 \ge a^2 \Rightarrow 2(x^2 + y^2) \ge a^2$. Bình phương tiếp được $4(x^4 + y^4 + 2x^2 y^2) \ge a^4$. Cộng với $4(x^2 - y^2)^2 = 4(x^4 + y^4 - 2x^2 y^2) \ge 0$ suy ra $8(x^4 + y^4) \ge a^4$.

- **Cách giải 3 (Dùng BĐT trung bình bình phương).** Áp dụng hai lần BĐT $\left(\dfrac{u + v}{2}\right)^2 \le \dfrac{u^2 + v^2}{2}$:
$$\frac{a^4}{16} = \left(\frac{a^2}{4}\right)^2 \le \left(\frac{x^2 + y^2}{2}\right)^2 \le \frac{x^4 + y^4}{2} \Rightarrow x^4 + y^4 \ge \frac{a^4}{8}.$$

- **Cách giải 4 (Đổi biến đối xứng).** Đặt $x = \dfrac{a}{2} + u$, $y = \dfrac{a}{2} - v$ với $u - v \ge 0$. Khi đó:
$$16(x^4 + y^4) = 2a^4 + 16(u^4 + v^4) + 24a^2(u^2 + v^2) + 8a^3(u - v) + 32a(u^3 - v^3) \ge 2a^4,$$
vì $u - v \ge 0$ và $u^3 - v^3 = (u - v)(u^2 + uv + v^2) \ge 0$. Suy ra $8(x^4 + y^4) \ge a^4$.

## Bài toán 2

Cho tam giác $ABC$ có các cạnh $a, b, c$, nửa chu vi $p = \dfrac{a + b + c}{2}$ và ba đường cao $h_A, h_B, h_C$. Chứng minh $h_A + h_B + h_C \le \sqrt{3}\,p$.

**Lời giải.**
- **Cách giải 1 (Công thức Heron & Bunyakovsky).** Ta có $ah_A = 2\sqrt{p(p - a)(p - b)(p - c)}$. Vì $a = (p - b) + (p - c) \ge 2\sqrt{(p - b)(p - c)}$ nên $h_A \le \sqrt{p(p - a)}$; tương tự $h_B \le \sqrt{p(p - b)}$, $h_C \le \sqrt{p(p - c)}$. Cộng ba BĐT và áp dụng BĐT Bunyakovsky:
$$h_A + h_B + h_C \le \sqrt{p}\bigl(\sqrt{p - a} + \sqrt{p - b} + \sqrt{p - c}\bigr) \le \sqrt{p}\cdot\sqrt{3(p - a + p - b + p - c)} = \sqrt{3}\,p.$$
Đẳng thức khi $a = b = c$.

- **Cách giải 2 (Đối xứng & định lí Pythagoras).** Qua $A$ vẽ $d \parallel BC$, lấy $D$ đối xứng $B$ qua $d$ thì $\triangle DBC$ vuông tại $B$. Có $4h_A^2 + a^2 = BD^2 + BC^2 = CD^2 \le (AD + AC)^2 = (b + c)^2$, suy ra $4h_A^2 \le (b + c)^2 - a^2 = 4p(p - a) \Rightarrow h_A \le \sqrt{p(p - a)}$. Sau đó làm tiếp như Cách 1.

- **Cách giải 3 (Diện tích & bán kính ngoại tiếp $R$).** Từ $ah_A = \dfrac{abc}{2R} \Rightarrow 2Rh_A = bc$, cộng ba hệ thức được $2R(h_A + h_B + h_C) = ab + bc + ca \le \dfrac{(a + b + c)^2}{3}$, nên $6R(h_A + h_B + h_C) \le (a + b + c)^2$. Kết hợp $a + b + c = 2R(\sin A + \sin B + \sin C) \le 3\sqrt{3}\,R$ suy ra $h_A + h_B + h_C \le \sqrt{3}\,p$. *(Nguyễn Việt Hải, Hà Nội)*

## Bài toán 3 (Dành cho bạn đọc)

Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $F = x + 2y$, trong đó $x, y \in \mathbb{R}$ thỏa mãn $x^2 + y^2 = x + y$. *(Trần Văn Hạnh, GV ĐH Phạm Văn Đồng, Quảng Ngãi)*
