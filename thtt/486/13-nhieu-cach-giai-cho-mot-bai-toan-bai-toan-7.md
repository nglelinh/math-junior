---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 7"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-7
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định) – Lê Mai"
issue: 486
month: "12"
year: 2017
magazine_pages: "41-44"
pages: [43, 44, 45, 46]
lang: vi
permalink: /thtt/486/13-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-7/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Biểu trưng chuyên mục Nhiều cách giải cho một bài toán">
  <figcaption>Nhiều cách giải cho một bài toán</figcaption>
</figure>

**Bài toán 7 (TH&TT số 484, tháng 10 năm 2017).** *Cho tam giác $ABC$ ($BC = a, AC = b, AB = c$) thỏa mãn $\cos B = \dfrac{R - r}{R}$ (trong đó $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp tam giác). Tìm hệ thức liên hệ giữa các cạnh $a, b, c$.*

## Cách giải 1

Theo định lý côsin và sin, ta có $\cos B = \dfrac{c^2 + a^2 - b^2}{2ca}$ và $R = \dfrac{b}{2\sin B}$. Ta có diện tích tam giác $ABC$: $S = \dfrac{1}{2}ac\sin B$, $S = p \cdot r \Rightarrow r = \dfrac{S}{p} = \dfrac{ac\sin B}{a + b + c}$ với $p = \dfrac{a + b + c}{2}$. Do đó:
$$\frac{r}{R} = \frac{2ac\sin^2 B}{b(a + b + c)} = \frac{2ac(1 - \cos^2 B)}{b(a + b + c)}.$$
Từ $\cos B = \dfrac{R - r}{R} = 1 - \dfrac{r}{R} \Leftrightarrow \dfrac{r}{R} = 1 - \cos B$, vì $1 - \cos B \ne 0$, ta suy ra:
$$\frac{2ac(1 + \cos B)}{b(a + b + c)} = 1 \iff \frac{2ac\left(1 + \dfrac{c^2 + a^2 - b^2}{2ca}\right)}{b(a + b + c)} = 1 \iff (a + c)^2 - b^2 = b(a + b + c)$$
$$\iff (a + c - b)(a + b + c) = b(a + b + c) \iff a + c = 2b.$$

## Cách giải 2

Ta có $S = \dfrac{abc}{4R} = pr = \sqrt{p(p - a)(p - b)(p - c)}$ với $p = \dfrac{a + b + c}{2}$. Từ $\dfrac{r}{R} = 1 - \cos B$:
$$\frac{4S^2}{pabc} = 1 - \frac{c^2 + a^2 - b^2}{2ca} \iff \frac{8S^2}{pb} = b^2 - (a - c)^2 \iff \frac{8p(p - a)(p - b)(p - c)}{pb} = (b - a + c)(b + a - c)$$
$$\iff \frac{8(p - a)(p - b)(p - c)}{b} = 4(p - a)(p - c) \iff 2(p - b) = b \iff a + c = 2b.$$

## Cách giải 3

Từ $\dfrac{r}{R} = 1 - \cos B$, nhân hai vế với $1 + \cos B$:
$$\frac{r}{R}(1 + \cos B) = 1 - \cos^2 B \iff r\left(1 + \frac{c^2 + a^2 - b^2}{2ca}\right) = R\sin^2 B$$
$$\iff \frac{S}{p} \cdot \frac{(a + c)^2 - b^2}{2ca} = \frac{b}{2\sin B}\sin^2 B \iff \frac{S}{a + b + c}\big[(a + c)^2 - b^2\big] = \frac{abc\sin B}{2} = bS$$
$$\iff a + c - b = b \iff a + c = 2b.$$

## Cách giải 4

Từ $\cos B = \dfrac{R - r}{R} \Leftrightarrow R\cos B + r = R$, nhân hai vế với $\sin B > 0$ và dùng $R\sin B = \dfrac{b}{2}$:
$$\frac{b}{2}\cos B + r\sin B = \frac{b}{2} \iff r\sin B = \frac{b}{2}(1 - \cos B) \iff r\sqrt{1 - \cos^2 B} = \frac{b}{2}(1 - \cos B)$$
$$\iff r\sqrt{1 + \cos B} = \frac{b}{2}\sqrt{1 - \cos B} \iff r^2(1 + \cos B) = \frac{b^2}{4}(1 - \cos B)$$
$$\iff \frac{S^2}{p^2}\left(1 + \frac{c^2 + a^2 - b^2}{2ca}\right) = \frac{b^2}{4}\left(1 - \frac{c^2 + a^2 - b^2}{2ca}\right) \iff \frac{S^2}{p^2}(a + c - b)(a + c + b) = \frac{b^2}{4}(b - a + c)(b + a - c)$$
$$\iff \frac{p(p - a)(p - b)(p - c)}{p^2} \cdot 2(p - b) \cdot 2p = \frac{b^2}{4} \cdot 2(p - a) \cdot 2(p - c) \iff 4(p - b)^2 = b^2 \iff 2(p - b) = b \iff a + c = 2b.$$

## Cách giải 5

Do $R > r$ nên $\cos B = \dfrac{R - r}{R} > 0$. Từ $R\cos B = R - r$ bình phương hai vế:
$$R^2\cos^2 B = R^2 - 2Rr + r^2 \iff R^2\sin^2 B - 2Rr + r^2 = 0 \iff \left(\frac{b}{2}\right)^2 - \frac{b}{\sin B}r + r^2 = 0$$
$$\iff \left(\frac{b}{2} - \frac{r}{\sin B}\right)^2 = \frac{r^2}{\sin^2 B} - r^2 = \frac{\cos^2 B}{\sin^2 B}r^2 \iff \left[\begin{array}{l} \dfrac{b}{2} = \dfrac{1 + \cos B}{\sin B}r = \dfrac{1 + \cos B}{2p}ac = \dfrac{(c + a)^2 - b^2}{2(a + b + c)} \\[8pt] \dfrac{b}{2} = \dfrac{1 - \cos B}{\sin B}r = \dfrac{1 - \cos B}{2p}ac = \dfrac{b^2 - (c - a)^2}{2(a + b + c)} \end{array}\right.$$
Trường hợp 1 cho $b = c + a - b \Leftrightarrow a + c = 2b$. Trường hợp 2 cho $b(a + c) + (c - a)^2 = 0$ (vô lý). Vậy $a + c = 2b$.

## Cách giải 6

Tương tự cách 5, từ $R^2\sin^2 B - 2Rr + r^2 = 0$, chia hai vế cho $r^2$ ta được $\left(\dfrac{R}{r}\right)^2\sin^2 B - 2\dfrac{R}{r} + 1 = 0$, giải phương trình bậc hai theo $\dfrac{R}{r}$:
$$\left[\begin{array}{l} \dfrac{R}{r}\sin^2 B = 1 + \cos B \quad (1) \\ \dfrac{R}{r}\sin^2 B = 1 - \cos B. \quad (2) \end{array}\right.$$
Từ (1) biến đổi như cách 3 cho $a + c = 2b$. Từ (2) dẫn đến $b(a + c) + (c - a)^2 = 0$ (vô lý). Vậy $a + c = 2b$.

## Cách giải 7

Từ $R^2\sin^2 B - 2Rr + r^2 = 0$, thay $R = \dfrac{abc}{4S}$, $r = \dfrac{S}{p}$ và $R\sin B = \dfrac{b}{2}$:
$$\frac{b^2}{4} - \frac{abc}{2p} + \frac{p(p - a)(p - b)(p - c)}{p^2} = 0 \iff b^2(a + b + c) - 4abc + (b + c - a)(c + a - b)(a + b - c) = 0 \quad (*)$$
$$\iff b\big[b(a + c) + (a - c)^2\big] - (a + c - b)\big[b(a + c) + (c - a)^2\big] = 0 \iff b - (a + c - b) = 0 \iff a + c = 2b.$$
*Lời bình:* Việc phân tích đa thức ba biến $(*)$ thành nhân tử khá khó khăn nên cách giải 7 khó đến đích hơn các cách trên.

## Cách giải 8

Ta có $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$ và $\sin A + \sin C - \sin B = 4\sin\dfrac{A}{2}\sin\dfrac{C}{2}\cos\dfrac{B}{2}$. Từ $\dfrac{r}{R} = 1 - \cos B$:
$$4\sin\frac{A}{2}\sin\frac{C}{2}\sin\frac{B}{2} = 2\sin^2\frac{B}{2} \iff 4\sin\frac{A}{2}\sin\frac{C}{2} = 2\sin\frac{B}{2}$$
$$\iff 4\sin\frac{A}{2}\sin\frac{C}{2}\cos\frac{B}{2} = 2\sin\frac{B}{2}\cos\frac{B}{2} \iff \sin A + \sin C - \sin B = \sin B \iff 2\sin B = \sin A + \sin C \iff 2b = a + c.$$

## Cách giải 9

Sử dụng các đồng nhất thức trong tam giác:
- $\tan\dfrac{A}{2}\tan\dfrac{B}{2} + \tan\dfrac{B}{2}\tan\dfrac{C}{2} + \tan\dfrac{C}{2}\tan\dfrac{A}{2} = 1$,
- $\cos A + \cos C - \cos B = 4\cos\dfrac{A}{2}\cos\dfrac{C}{2}\sin\dfrac{B}{2} - 1$,
- $\cos A + \cos C + \cos B = 1 + 4\sin\dfrac{A}{2}\sin\dfrac{C}{2}\sin\dfrac{B}{2}$,
- $r = 4R\sin\dfrac{A}{2}\sin\dfrac{C}{2}\sin\dfrac{B}{2}$.

Trước tiên chứng minh $\tan\dfrac{C}{2}\tan\dfrac{A}{2} = \dfrac{1}{3} \Leftrightarrow \cos B = \dfrac{R - r}{R}$:
$$\tan\frac{C}{2}\tan\frac{A}{2} = \frac{1}{3} \iff \tan\frac{B}{2}\left(\tan\frac{A}{2} + \tan\frac{C}{2}\right) = \frac{2}{3} \iff \frac{2\sin^2\frac{B}{2}}{4\cos\frac{A}{2}\cos\frac{C}{2}\sin\frac{B}{2}} = \frac{1}{3}$$
$$\iff \frac{1 - \cos B}{\cos A + \cos C - \cos B + 1} = \frac{1}{3} \iff 2 - \cos B = \cos A + \cos C + \cos B = 1 + 4\sin\frac{A}{2}\sin\frac{C}{2}\sin\frac{B}{2}$$
$$\iff 1 - \cos B = \frac{r}{R} \iff \cos B = \frac{R - r}{R}.$$
Tiếp theo chứng minh $\tan\dfrac{C}{2}\tan\dfrac{A}{2} = \dfrac{1}{3} \Leftrightarrow a + c = 2b$:
$$\tan\frac{C}{2}\tan\frac{A}{2} = \frac{1}{3} \iff 3\sin\frac{A}{2}\sin\frac{C}{2} = \cos\frac{A}{2}\cos\frac{C}{2} \iff 2\sin\frac{A}{2}\sin\frac{C}{2} = \cos\left(\frac{A + C}{2}\right) = \sin\frac{B}{2}.$$
Bình phương hai vế và hạ bậc (hoặc biến đổi lượng giác $2\cos\dfrac{A + C}{2} = \cos\dfrac{A - C}{2}$, nhân hai vế với $\sin\dfrac{A + C}{2}$) ta thu được $2\sin B = \sin A + \sin C \Leftrightarrow a + c = 2b$.

*Nhận xét:*
1. Ta có chuỗi tương đương: $\cos B = \dfrac{R - r}{R} \Leftrightarrow \tan\dfrac{C}{2}\tan\dfrac{A}{2} = \dfrac{1}{3} \Leftrightarrow 2\sin B = \sin A + \sin C \Leftrightarrow 2b = a + c$ (điều kiện để $a, b, c$ lập thành cấp số cộng).
2. Ngoài ra từ $r = (p - b)\tan\dfrac{B}{2}$ và $S = p^2\tan\dfrac{A}{2}\tan\dfrac{B}{2}\tan\dfrac{C}{2} = \dfrac{1}{3}p^2\tan\dfrac{B}{2}$ cũng suy ra ngay $3(p - b) = p \Leftrightarrow a + c = 2b$.
3. *(Lê Mai, Hà Nội):* Ngoài tác giả Nguyễn Anh Vũ, bạn Bùi Thị Thùy Trang (10 Toán 1, THPT chuyên Hưng Yên) cũng gửi lời giải tương tự cách 2.

## Bài toán 9 (Kỳ tới)

*Mời các bạn gửi lời giải Bài toán 9 sau đây về Tòa soạn TH&TT trước ngày 30/1/2018:*

**Bài toán 9.** Cho $a, b, c$ là các số thực dương. Chứng minh rằng
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{a + b + c}{\sqrt{a^2 + b^2 + c^2}} \ge 3 + \sqrt{3}.$$
*(Trương Quang An — Xã Nghĩa Thắng, huyện Tư Nghĩa, tỉnh Quảng Ngãi)*
