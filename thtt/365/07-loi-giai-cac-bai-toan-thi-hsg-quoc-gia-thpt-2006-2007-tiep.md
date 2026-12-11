---
layout: thtt_article
title: "Lời giải các bài toán thi Học sinh giỏi Quốc gia THPT năm học 2006–2007 (Tiếp theo kì trước)"
slug: "07-loi-giai-cac-bai-toan-thi-hsg-quoc-gia-thpt-2006-2007-tiep"
section: "Olympic Quốc gia"
author: "Vũ Đình Hòa (GV Trường ĐHSP Hà Nội)"
issue: 365
month: "11"
year: 2007
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/365/07-loi-giai-cac-bai-toan-thi-hsg-quoc-gia-thpt-2006-2007-tiep/
---

### Câu 5 *(3 điểm)*

*Cho $b$ là một số thực dương. Hãy xác định tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn phương trình hàm:*

$$f(x + y) = f(x) \cdot 3^{b^y + f(y) - 1} + b^x\left(3^{b^y + f(y) - 1} - b^y\right), \quad \forall x, y \in \mathbb{R}.$$

**Lời giải.** Viết lại phương trình dưới dạng tương đương:

$$f(x + y) + b^{x + y} = \big(f(x) + b^x\big) 3^{b^y + f(y) - 1}, \quad \forall x, y \in \mathbb{R}. \quad (1)$$

Đặt $g(x) = f(x) + b^x$, khi đó (1) trở thành:

$$g(x + y) = g(x) \cdot 3^{g(y) - 1}, \quad \forall x, y \in \mathbb{R}. \quad (2)$$

Thay $y = 0$ vào (2) được $g(x) = g(x) \cdot 3^{g(0) - 1}$ ($\forall x \in \mathbb{R}$), suy ra hoặc $g(x) \equiv 0$ với mọi $x \in \mathbb{R}$, hoặc $g(0) = 1$.

- Nếu $g(x) \equiv 0$ ($\forall x \in \mathbb{R}$) thì $f(x) = -b^x$.
- Nếu $g(0) = 1$, thay $x = 0$ vào (2) ta thu được:

$$g(y) = 3^{g(y) - 1} \Leftrightarrow 3^{g(y) - 1} - g(y) = 0, \quad \forall y \in \mathbb{R}. \quad (3)$$

Xét hàm số $h(t) = 3^{t - 1} - t$ có $h'(t) = 3^{t - 1}\ln 3 - 1$; $h'(t) = 0 \Leftrightarrow t = \log_3(\log_3 e) + 1 < 1$. Ta có bảng biến thiên (với $a = \log_3 e - \log_3(\log_3 e) - 1 < 0$):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/hsg-qg-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số h(t) = 3^(t-1) - t">
  <figcaption>Bảng biến thiên hàm số $h(t) = 3^{t-1} - t$</figcaption>
</figure>

Do $h(0) = \dfrac{1}{3} > 0$, phương trình $h(t) = 0$ có đúng hai nghiệm $t_1 = 1$ và $t_2 = c \in (0; 1)$. Suy ra với mọi $y \in \mathbb{R}$, $g(y) \in \{1, c\}$ (4).

Giả sử tồn tại $y_0 \in \mathbb{R}$ sao cho $g(y_0) = c$. Khi đó:

$$1 = g(0) = g(y_0 - y_0) = g(-y_0) \cdot 3^{g(y_0) - 1} = c \cdot g(-y_0) \Rightarrow g(-y_0) = \frac{1}{c} \notin \{1, c\},$$

mâu thuẫn với (4). Do đó $g(y) = 1$ với mọi $y \in \mathbb{R}$, hay $f(x) = 1 - b^x$.

Vậy có hai hàm số thỏa mãn đề bài: $f(x) = -b^x$ và $f(x) = 1 - b^x$. $\square$

### Câu 6 *(3 điểm)*

*Cho hình thang $ABCD$ có đáy lớn $BC$ và nội tiếp đường tròn $(O)$. Điểm $P$ di động trên đường thẳng $BC$ và nằm ngoài đoạn $BC$ sao cho $PA$ không tiếp xúc với $(O)$. Đường tròn đường kính $PD$ cắt $(O)$ tại $E$ ($E \ne D$). Gọi $M = BC \cap DE$ và $N$ là giao điểm thứ hai của $PA$ với $(O)$. Chứng minh rằng đường thẳng $MN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/hsg-qg-cau6.svg' | relative_url }}" alt="Hình vẽ Câu 6 — Đường thẳng MN đi qua điểm A' đối xứng với A qua O">
</figure>

**Lời giải.** Gọi $A'$ là điểm đối xứng với $A$ qua $O$ ($A'$ cố định). Ta chứng minh $M, N, A'$ thẳng hàng.

Xét ba đường tròn: $(O)$, đường tròn $(\gamma_1)$ đường kính $PD$, và đường tròn $(\gamma_2)$ đường kính $PA'$:
- $DE$ là trục đẳng phương của $(O)$ và $(\gamma_1)$.
- Vì $\widehat{PNA'} = \widehat{ANA'} = 90^\circ$ nên $N \in (\gamma_2)$, suy ra $NA'$ là trục đẳng phương của $(O)$ và $(\gamma_2)$.
- Gọi $F = DA' \cap BC$. Vì $ABCD$ là hình thang cân có $AD \parallel BC$ và $\widehat{ADA'} = 90^\circ$ nên $DA' \perp BC$, suy ra $\widehat{PFA'} = \widehat{PFD} = 90^\circ$. Do đó $F$ thuộc cả $(\gamma_1)$ và $(\gamma_2)$, nên $PF$ (tức $BC$) là trục đẳng phương của $(\gamma_1)$ và $(\gamma_2)$.

Ba trục đẳng phương $DE$, $BC$ và $NA'$ đồng quy tại tâm đẳng phương của ba đường tròn, tức là $NA'$ đi qua $M = DE \cap BC$. Vậy $MN$ luôn đi qua điểm cố định $A'$. $\square$

### Câu 7 *(3 điểm)*

*Cho số thực $a > 2$. Đặt $f_n(x) = a^{10} x^{n+10} + x^n + \cdots + x + 1$ ($n = 1, 2, \ldots$). Chứng minh rằng với mỗi $n$, phương trình $f_n(x) = a$ có đúng một nghiệm $x_n \in (0; +\infty)$ và dãy số $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$.*

**Lời giải.** Đặt $g_n(x) = f_n(x) - a$. Trên $[0; +\infty)$, hàm $g_n$ liên tục và đồng biến nghiêm ngặt, lại có $g_n(0) = 1 - a < 0$ và $g_n(1) = a^{10} + n + 1 - a > 0$, nên phương trình $g_n(x) = 0$ có nghiệm duy nhất $x_n \in (0; 1)$.

Ta chứng minh dãy $(x_n)$ tăng và bị chặn trên bởi $1 - \dfrac{1}{a}$. Thật vậy:

$$g_n\!\left(1 - \frac{1}{a}\right) = a^{10}\left(1 - \frac{1}{a}\right)^{n+10} + \frac{1 - \left(1 - \dfrac{1}{a}\right)^{n+1}}{\dfrac{1}{a}} - a$$

$$= a\left(1 - \frac{1}{a}\right)^{n+1}\!\left[a^9\left(1 - \frac{1}{a}\right)^9 - 1\right] = a\left(1 - \frac{1}{a}\right)^{n+1}\!\big((a - 1)^9 - 1\big) > 0.$$

Do $g_n$ tăng nên $x_n < 1 - \dfrac{1}{a}$ với mọi $n \ge 1$.

Mặt khác, từ $g_n(x_n) = 0$ suy ra $x_n g_n(x_n) = a^{10} x_n^{n+11} + x_n^{n+1} + \cdots + x_n - a x_n = 0$, kéo theo:

$$g_{n+1}(x_n) = x_n g_n(x_n) + 1 + ax_n - a = ax_n + 1 - a < 0 \quad \left(\text{vì } x_n < 1 - \frac{1}{a}\right).$$

Vì $g_{n+1}$ tăng và $g_{n+1}(x_n) < 0 = g_{n+1}(x_{n+1})$ nên $x_n < x_{n+1}$. Dãy $(x_n)$ tăng và bị chặn trên nên có giới hạn hữu hạn khi $n \to +\infty$. $\square$

*Nhận xét.* Ta còn chứng minh được $\displaystyle\lim_{n \to +\infty} x_n = 1 - \dfrac{1}{a}$ nhờ kẹp bất đẳng thức:

$$1 - \frac{1}{a} - a\big((a - 1)^9 - 1\big)\left(1 - \frac{1}{a}\right)^{n+1} < x_n < 1 - \frac{1}{a}.$$

Thật vậy, từ $a = a^{10}x_n^{n+10} + x_n^n + \cdots + x_n + 1 < a^{10}\left(1 - \dfrac{1}{a}\right)^{n+10} + \displaystyle\sum_{k=2}^n \left(1 - \dfrac{1}{a}\right)^k + x_n + 1$, rút gọn tổng cấp số nhân ta thu được ngay đánh giá dưới của $x_n$.
