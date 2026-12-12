---
layout: thtt_article
title: "Sai lầm ở đâu?: Chứng minh phương trình có nghiệm! & Có đúng không?"
slug: 15-sai-lam-o-dau-chung-minh-phuong-trinh-co-nghiem
section: "Sai lầm ở đâu?"
author: "KIHIVI & Trần Minh Hiền"
issue: 511
month: "01"
year: 2020
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/511/15-sai-lam-o-dau-chung-minh-phuong-trinh-co-nghiem/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Chứng minh phương trình có nghiệm!

*(Đề đăng trên TH&TT số 507, tháng 9 năm 2019)*

**Phân tích sai lầm:** Cả $2$ lời giải (của $2$ học sinh) đưa ra đều sai:
- Mặc dù $f(m) \cdot f(n) < 0$ nhưng hàm số $f(x)$ không liên tục trên $(m; n)$ nên không thể suy ra PT $f(x) = 0$ có ít nhất $1$ nghiệm thuộc $(m; n)$. Đây là lí do mà học sinh 1 mắc phải.
- Mặc dù có sự hiện diện $x^3$ trong PT $(*)$ nhưng nếu $a + b + c + d = 0$ thì $(*)$ có thể chỉ là PT bậc $2$. Đây là lí do mà học sinh 2 mắc phải.

**Lời giải đúng.** Không mất tính tổng quát ta giả sử $a < b < c < d$. Đặt:

$$f(x) = \frac{a}{a - x} + \frac{b}{b - x} + \frac{c}{c - x} + \frac{d}{d - x}$$

(hàm này liên tục trên các khoảng $(-\infty; a), (a; b), (b; c), (c; d), (d; +\infty)$). Theo nguyên lí Dirichlet thì luôn tồn tại $2$ số cùng dấu trong $4$ số $a, b, c, d$.
- *TH1:* Với $a < b < 0$ thì $\lim_{x \to a^+} f(x) = +\infty$ (nên tồn tại $a < m < \dfrac{a + b}{2}$ sao cho $f(m) > 0$) và $\lim_{x \to b^-} f(x) = -\infty$ (nên tồn tại $\dfrac{a + b}{2} < n < b$ sao cho $f(n) < 0$). Vì $f(m)f(n) < 0$ và $f$ liên tục trên $[m; n] \subset (a; b)$ nên phương trình $f(x) = 0$ có ít nhất $1$ nghiệm thuộc $(m; n) \subset (a; b)$.
- *TH2:* Với $0 < c < d$ thì $\lim_{x \to c^+} f(x) = -\infty$ (tồn tại $c < m < \dfrac{c + d}{2}$ sao cho $f(m) < 0$) và $\lim_{x \to d^-} f(x) = +\infty$ (tồn tại $\dfrac{c + d}{2} < n < d$ sao cho $f(n) > 0$). Vì $f(m)f(n) < 0$ nên phương trình $f(x) = 0$ có ít nhất $1$ nghiệm thuộc $(m; n) \subset (c; d)$.

*Nhận xét:* Đã không có bạn nào phát hiện được sai lầm. — **KIHIVI**

## Có đúng không?

Trong tiết ôn tập chương khảo sát hàm số của lớp 12A, thầy giáo đưa ra bài toán:

> *"Cho hàm số $y = \dfrac{x^2 - mx - 3}{x^2 + x + 1}$. Có bao nhiêu giá trị nguyên của $m$ để hàm số có giá trị lớn nhất và giá trị lớn nhất không vượt quá $2$?*
> *A. $6$ &emsp; B. $7$ &emsp; C. $8$ &emsp; D. $9$."*

Bạn Nam xung phong lên bảng giải: Vì giá trị lớn nhất của $y$ không vượt quá $2$, tức là $y \le 2, \forall x \in \mathbb{R}$, tương đương với $x^2 - mx - 3 \le 2x^2 + 2x + 2, \forall x \in \mathbb{R} \Leftrightarrow x^2 + (m + 2)x + 5 \ge 0, \forall x \in \mathbb{R} \Leftrightarrow \Delta \le 0 \Leftrightarrow (m + 2)^2 - 20 \le 0 \Leftrightarrow -2 - 2\sqrt{5} \le m \le -2 + 2\sqrt{5}$. Do $m \in \mathbb{Z}$ nên $m \in \{-6; -5; -4; -3; -2; -1; 0; 1; 2\}$ — có $9$ giá trị, chọn D.

Thầy giáo nhận xét: *"Bài này đáp án chỉ có $8$ giá trị nguyên của $m$ thôi. Đáp án của bài toán này là phương án C."* Các bạn đọc thân mến, hãy giúp bạn Nam và lớp 12A chỉ ra sai lầm trong lời giải trên nhé! Và lời giải đúng của các bạn là gì?

— *Trần Minh Hiền (GV THPT chuyên Quang Trung, Bình Phước)*
