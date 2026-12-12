---
layout: thtt_article
title: "Giải bài Cuộc thi giải toán đặc biệt kỉ niệm 50 năm Tạp chí TH&TT"
slug: "11-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt"
section: "Giải bài Cuộc thi giải toán đặc biệt"
author: "THTT"
issue: 444
month: "06"
year: 2014
magazine_pages: "24–26"
pages: "24–26"
lang: vi
permalink: /thtt/444/11-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt/
---

## Bài T1/THCS

*Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn phương trình $y^2(x^2 - 1) = x(3x - y)$.*

**Lời giải (Theo đa số các bạn).** Phương trình đã cho có thể viết dưới dạng $x^2(y^2 - 3) = y^2 - xy$ hay $x^2(4y^2 - 11) = (2y - x)^2$.

Từ đây suy ra hoặc $x^2(4y^2 - 11) = (2y - x)^2 = 0$, hoặc $4y^2 - 11 = z^2$ với $z \in \mathbb{Z}$.

- Trường hợp đầu cho ta nghiệm $(x, y) = (0, 0)$.
- Trường hợp thứ hai cho ta $(2|y| - |z|)(2|y| + |z|) = 11 \Leftrightarrow \begin{cases} 2|y| - |z| = 1 \\ 2|y| + |z| = 11 \end{cases} \Leftrightarrow \begin{cases} |y| = 3 \\ |z| = 5. \end{cases}$
  - Với $y = 3$, thay vào PT đã cho được $2x^2 + x - 3 = 0$ ($x \in \mathbb{Z}$) $\Leftrightarrow x = 1$.
  - Với $y = -3$, thay vào PT đã cho được $2x^2 - x - 3 = 0$ ($x \in \mathbb{Z}$) $\Leftrightarrow x = -1$.

*Kết luận:* Có ba cặp số nguyên $(x, y)$ thỏa mãn là $(0, 0)$, $(1, 3)$, $(-1, -3)$.

*Nhận xét (Nguyễn Văn Mậu):* Nhiều bạn thiếu nghiệm $(0, 0)$. Tuyên dương 23 bạn ở Bình Định, Đà Nẵng, Nghệ An, Phú Thọ, TP. Hồ Chí Minh, Hà Tĩnh, Kon Tum, Quảng Nam, Thanh Hóa, Hà Nam.

## Bài T2/THCS

*Cho đa thức $P(x) = x^4 - 4x^3 + 7x^2 - 8x + 16$. Chứng minh rằng $P(a) \cdot P(b) \cdot P(c) \ge 144(ab + bc + ca)$ với mọi $a, b, c$ là các số thực.*

**Lời giải.** Ta có

$$P(x) = (x^4 - 4x^3 + 4x^2) + (2x^2 - 8x + 8) + x^2 + 8 = x^2(x - 2)^2 + 2(x - 2)^2 + x^2 + 8 \ge x^2 + 8,$$

đẳng thức xảy ra khi và chỉ khi $x = 2$. Do đó $P(a)P(b)P(c) \ge (a^2 + 8)(b^2 + 8)(c^2 + 8)$ (1).

Mặt khác $(a^2 + 8)(b^2 + 8) = (ab - 4)^2 + 2(a - b)^2 + 6(a + b)^2 + 48 \ge 6[(a + b)^2 + 8]$.

Suy ra

$$\begin{aligned}
(a^2 + 8)(b^2 + 8)(c^2 + 8) &\ge 6[(a + b)^2 + 8](c^2 + 8) \ge 6((a + b)\sqrt{8} + \sqrt{8}c)^2 \quad (\text{Bunyakovsky}) \\
&= 48(a + b + c)^2 = 24[(a - b)^2 + (b - c)^2 + (c - a)^2 + 6(ab + bc + ca)] \\
&\ge 144(ab + bc + ca). \tag{2}
\end{aligned}$$

Từ (1) và (2) ta nhận được bất đẳng thức cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 2$.

*Nhận xét (Nguyễn Minh Đức):* Tuyên dương 3 bạn ở Thanh Hóa, Nghệ An, Bình Định có cách giải khác.

## Bài T1/THPT

*Ta viết vào các ô của bảng $10 \times 10$ các chữ số $0, 1, 2, 3, \dots, 9$ sao cho mỗi chữ số xuất hiện $10$ lần.*

a) *Tồn tại hay không một cách viết mà trong mỗi hàng và mỗi cột xuất hiện không quá bốn chữ số khác nhau?*
b) *Chứng minh tồn tại một dòng hoặc một cột trong đó có ít nhất bốn chữ số khác nhau.*

**Lời giải (Theo bạn Nguyễn Như Hoàng, 10T1, THPT chuyên Hà Tĩnh).**

a) Tồn tại. Chẳng hạn với bảng $10 \times 10$ sau:

| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 2 | 3 | 7 | 7 | 7 | 7 |
| 1 | 1 | 1 | 6 | 6 | 6 | 7 | 7 | 7 | 0 |
| 1 | 1 | 1 | 6 | 6 | 6 | 7 | 7 | 7 | 0 |
| 2 | 2 | 2 | 6 | 6 | 6 | 8 | 8 | 8 | 0 |
| 2 | 2 | 2 | 5 | 5 | 5 | 8 | 8 | 8 | 0 |
| 2 | 2 | 2 | 5 | 5 | 5 | 8 | 8 | 8 | 8 |
| 3 | 3 | 3 | 5 | 5 | 5 | 9 | 9 | 9 | 0 |
| 3 | 3 | 3 | 4 | 4 | 4 | 9 | 9 | 9 | 0 |
| 3 | 3 | 3 | 4 | 4 | 4 | 9 | 9 | 9 | 9 |
| 6 | 5 | 4 | 4 | 4 | 4 | 0 | 0 | 0 | 0 |

b) Với mỗi $i \in \{0, 1, \dots, 9\}$, kí hiệu $c_i$ và $h_i$ lần lượt là số cột và số hàng mà $i$ xuất hiện. Gọi $S$ là tổng số các chữ số khác nhau ở mỗi hàng và mỗi cột. Dễ thấy $S = \displaystyle\sum_{i=0}^{9} (c_i + h_i)$.

Do $i$ xuất hiện đúng $10$ lần nên $c_i h_i \ge 10$. Theo BĐT AM-GM, $c_i + h_i \ge 2\sqrt{c_i h_i} \ge 2\sqrt{10} \Rightarrow c_i + h_i \ge 7$ (do nguyên). Vậy $S \ge 70$.

Theo nguyên lí Dirichlet, trong $20$ hàng và cột luôn tồn tại ít nhất một dòng hoặc một cột có ít nhất $\left[\dfrac{70}{20}\right] + 1 = 4$ số khác nhau. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Ngoài bạn Hoàng, tuyên dương 3 bạn ở Hà Tĩnh và TP. Hồ Chí Minh có lời giải đúng.

## Bài T2/THPT

*Cho tam giác $ABC$ có $H$ là trực tâm và $M$ là trung điểm của $BC$. $P$ là một điểm thuộc đường thẳng $HM$, đường tròn $(K)$ đường kính $AP$ cắt $CA, AB$ lần lượt tại $E, F$ khác $A$. Chứng minh rằng tiếp tuyến tại $E, F$ của $(K)$ cắt nhau trên trung trực $BC$.*

**Lời giải.** Gọi $T$ là giao điểm của các tiếp tuyến với $(K)$ tại $E, F$; $Y, Z$ theo thứ tự là giao điểm của $CH, BH$ và $CA, AB$; $(K_0)$ là đường tròn đường kính $AH$, $S$ là giao điểm thứ hai của $(K)$ và $(K_0)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-11-t2-thpt.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/THPT">
  <figcaption>Hình vẽ giải Bài T2/THPT</figcaption>
</figure>

- *Trường hợp 1.* $P$ trùng với $H$. Dễ thấy $E \equiv Y;\; F \equiv Z$. Do đó $T \equiv M$.
- *Trường hợp 2.* $P$ không trùng với $H$. Dễ thấy các tam giác $SEY$ và $SFZ$ đồng dạng cùng hướng. Do đó $\triangle SEF \sim \triangle SYZ$ cùng hướng (1).
  Chú ý $TE, TF$ tiếp xúc với $(K)$ tại $E, F$ và $MY, MZ$ tiếp xúc với $(K_0)$ tại $Y, Z$, suy ra $\triangle TEF \sim \triangle MYZ$ cùng hướng (2).
  Từ (1) và (2) suy ra $\triangle STF \sim \triangle SMZ$ cùng hướng, do đó $\triangle STM \sim \triangle SFZ$ cùng hướng (3).
  Dễ thấy $\widehat{ASH} = 90^\circ = \widehat{ASP}$, do đó $SH \equiv SP$. Kết hợp với $P \in HM$, suy ra $SM \equiv SH$ (4).
  Từ (3) và (4), chú ý $A, S, Z, H$ cùng thuộc một đường tròn, suy ra:
  $$(TM, AH) \equiv (TM, FZ) + (FZ, AH) \equiv (SM, SZ) + (AZ, AH) \equiv (SH, SZ) + (SZ, SH) \equiv 0 \pmod{\pi}.$$
  Vậy $TM \parallel AH \perp BC$, tức $T$ thuộc trung trực của $BC$. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Có 10 bạn ở Hà Tĩnh, Nam Định, Hải Phòng, Thanh Hoá, Yên Bái, Bình Định, TP Hồ Chí Minh giải đúng. Một số bạn nhận xét đúng rằng cần thêm giả thiết $\widehat{BAC} \neq 90^\circ$.
