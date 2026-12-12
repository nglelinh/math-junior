---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 60 & Đề bài toán 62"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-60"
section: "Nhiều cách giải cho một bài toán"
author: "La Đại Cương & Lê Mai"
issue: 540
month: 6
year: 2022
magazine_pages: "42–44"
pages: "42–44"
lang: vi
permalink: /thtt/540/10-nhieu-cach-giai-cho-mot-bai-toan-60/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/540/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

Bài toán 60 là một câu trong Đề thi học sinh giỏi Toán tỉnh Quảng Trị lớp 12, năm học 2021–2022. Dưới đây là 6 cách giải của tác giả *La Đại Cương (GV THPT Cam Lộ, Quảng Trị)*.

**BÀI TOÁN 60.** Giải phương trình:

$$\sqrt{x^2 + 2x + 2} - \sqrt{x^2 - 2x + 2} = \sqrt{5} - 1. \quad (*)$$

**Nhận xét mở đầu.** Với $x \le 0$ ta có:

$$\sqrt{x^2 + 2x + 2} - \sqrt{x^2 - 2x + 2} = \frac{4x}{\sqrt{x^2 + 2x + 2} + \sqrt{x^2 - 2x + 2}} \le 0 < \sqrt{5} - 1,$$

nên $(*)$ vô nghiệm trên $(-\infty; 0]$. Ta chỉ cần xét $x \in (0; +\infty)$.

## Cách 1 (Biến đổi tương đương)

Ta có:

$$(*) \iff \sqrt{x^2 + 2x + 2} = \sqrt{5} - 1 + \sqrt{x^2 - 2x + 2}$$

$$\iff x^2 + 2x + 2 = 6 - 2\sqrt{5} + 2(\sqrt{5} - 1)\sqrt{x^2 - 2x + 2} + x^2 - 2x + 2$$

$$\iff 2x + \sqrt{5} - 3 = (\sqrt{5} - 1)\sqrt{x^2 - 2x + 2} \qquad (\text{ĐK: } 2x + \sqrt{5} - 3 \ge 0).$$

Bình phương hai vế và rút gọn:

$$(2\sqrt{5} - 2)x^2 + 2 - 2\sqrt{5} = 0 \iff x^2 = 1 \iff \left[\begin{aligned} &x = 1 \\ &x = -1 \text{ (loại)}. \end{aligned}\right.$$

Thử điều kiện thấy $x = 1$ thỏa mãn. Vậy phương trình có nghiệm duy nhất $x = 1$.

## Cách 2 (Vận dụng tính đơn điệu của hàm số)

Đặt $f(x) = \sqrt{x^2 + 2x + 2} - \sqrt{x^2 - 2x + 2}$. Ta có:

$$f'(x) = \frac{x + 1}{\sqrt{(x + 1)^2 + 1}} - \frac{x - 1}{\sqrt{(x - 1)^2 + 1}}.$$

Rõ ràng $f'(1) = \frac{2}{\sqrt{5}} > 0$. Với $x \in (0; +\infty) \setminus \{1\}$, do $(x + 1)^2 > (x - 1)^2$:

$$f'(x) \ge \frac{x + 1}{\sqrt{(x + 1)^2 + 1}} - \frac{|x - 1|}{\sqrt{(x - 1)^2 + 1}} = \frac{1}{\sqrt{1 + \frac{1}{(x + 1)^2}}} - \frac{1}{\sqrt{1 + \frac{1}{(x - 1)^2}}} > 0.$$

Suy ra $f(x)$ đồng biến trên $(0; +\infty)$, nên $(*) \iff f(x) = f(1) \iff x = 1$.

## Cách 3 (Chuyển về hệ phương trình)

Đặt $\sqrt{x^2 + 2x + 2} = x + \alpha$ và $\sqrt{x^2 - 2x + 2} = x - \beta$ với $\alpha > 1 > \beta$ (do $\sqrt{(x+1)^2+1} > x + 1$ và $\sqrt{(x-1)^2+1} > x - 1$).

Từ đó $x = \frac{2 - \alpha^2}{2\alpha - 2} = \frac{\beta^2 - 2}{2\beta - 2}$, ta có hệ:

$$\begin{cases} \alpha + \beta = \sqrt{5} - 1 & (1) \\ \dfrac{2 - \alpha^2}{2\alpha - 2} = \dfrac{\beta^2 - 2}{2\beta - 2} & (2). \end{cases}$$

Biến đổi $(2)$ thu được $\alpha\beta(\alpha + \beta + 2) = (\alpha + \beta + 1)^2 - 5$. Thay $(1)$ vào được $\alpha\beta = 0$, kết hợp $\alpha > 1 > \beta$ suy ra $\beta = 0$ và $\alpha = \sqrt{5} - 1$, từ đó $\sqrt{x^2 - 2x + 2} = x \iff x = 1$.

## Cách 4 (Chứng minh tính duy nhất của nghiệm)

Rõ ràng $x = 1$ là nghiệm. Giả sử $(*)$ có hai nghiệm $a > b > 0$. Khi đó:

$$\sqrt{a^2 + 2a + 2} - \sqrt{b^2 + 2b + 2} = \sqrt{a^2 - 2a + 2} - \sqrt{b^2 - 2b + 2}$$

$$\iff \frac{a + b + 2}{\sqrt{a^2 + 2a + 2} + \sqrt{b^2 + 2b + 2}} = \frac{a + b - 2}{\sqrt{a^2 - 2a + 2} + \sqrt{b^2 - 2b + 2}}. \quad (**)$$

- Nếu $a + b - 2 \le 0$ thì $\text{VT}(**) > 0 \ge \text{VP}(**)$, vô lý.
- Nếu $a + b - 2 > 0$: vì $\frac{M}{N} > \frac{M - r}{N - r}$ với $N > M > 0, r > 0$, nên với $r = 4$:

$$\frac{a + b + 2}{\sqrt{a^2 + 2a + 2} + \sqrt{b^2 + 2b + 2}} > \frac{a + b - 2}{\sqrt{a^2 + 2a + 2} + \sqrt{b^2 + 2b + 2} - 4}.$$

Mặt khác, $\left(\sqrt{a^2 + 2a + 2} - \sqrt{a^2 - 2a + 2}\right) + \left(\sqrt{b^2 + 2b + 2} - \sqrt{b^2 - 2b + 2}\right) < \frac{4a}{2a} + \frac{4b}{2b} = 4$, nên $\text{VT}(**) > \text{VP}(**)$, mâu thuẫn. Vậy $x = 1$ là nghiệm duy nhất.

## Cách 5 (Vận dụng hình học phẳng)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-10-c5.svg' | relative_url }}" alt="Minh họa hình học Cách 5 bài toán 60">
</figure>

Trong mặt phẳng tọa độ $Oxy$, xét $A(-1; 1)$, $B(1; 1)$ và $K(x; 0)$ thì $f(x) = KA - KB$. Với $M(x_1; 0)$, $N(x_2; 0)$ thỏa $x_2 > x_1 > 0$:

Đường tròn $(M; MB)$ cắt $AM$ tại $M'$ và cắt $AN$ tại $E$; đường tròn $(N; NB)$ cắt $AN$ tại $N'$. Ta có $AM' = AM - BM$ và $AN' = AN - BN$. Vì $E$ thuộc đoạn $AN'$ và $\widehat{AM'E} > 90^\circ$ nên $\widehat{AM'N'} > 90^\circ$, suy ra $AM' < AN'$, tức $f(x_1) < f(x_2)$. Do $f(x)$ đồng biến trên $(0; +\infty)$ nên $x = 1$ là nghiệm duy nhất.

## Cách 6 (Dựa vào một bổ đề hình học)

**Bổ đề.** Cho 4 điểm $A, B, C, D$ thẳng hàng sao cho $AB, CD$ có chung trung điểm $I$. Khi đó với mọi điểm $E$ không thuộc đường thẳng $AB$, ta có $EA + EB = EC + ED \iff AB = CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-10-c6.svg' | relative_url }}" alt="Minh họa bổ đề hình học Cách 6 bài toán 60">
</figure>

*Chứng minh.* Giả sử $C \in IA$, $D \in IB$ và gọi $F$ đối xứng với $E$ qua $I$, $G = EA \cap FC$. Khi đó:

$$EC + ED = EC + FC \le (EG + GC) + FC = EG + GF \le EG + (AG + AF) = EA + AF = EA + EB.$$

Dấu bằng xảy ra khi và chỉ khi $C \equiv A$ và $D \equiv B$.

Áp dụng cho $(*)$ viết lại dưới dạng:

$$\sqrt{(x + 1)^2 + 1^2} + \sqrt{0^2 + 1^2} = \sqrt{(x - 1)^2 + 1^2} + \sqrt{2^2 + 1^2}.$$

Đặt $A(x + 1; 1)$, $B(0; 1)$, $C(x - 1; 1)$, $D(2; 1)$ cùng thuộc đường thẳng $y = 1$ và có chung trung điểm $I\left(\frac{x + 1}{2}; 1\right)$. Theo bổ đề trên với $E = O(0; 0)$, đẳng thức $OA + OB = OC + OD$ xảy ra khi và chỉ khi $A \equiv D$ và $B \equiv C$, tức $x + 1 = 2$ và $x - 1 = 0 \iff x = 1$.

## Đề bài toán 62

**BÀI TOÁN 62.** Cho ba số thực dương $a, b, c$ và $\alpha, \beta \in \mathbb{R}$, $\alpha, \beta \ge 0$. Chứng minh rằng:

$$\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta} \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

*(Ngô Văn Thái, Tổ 9, phường Hoàng Diệu, TP. Thái Bình)*
