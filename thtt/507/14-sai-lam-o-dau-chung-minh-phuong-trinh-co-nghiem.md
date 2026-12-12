---
layout: thtt_article
title: "Sai lầm ở đâu?: Chứng minh phương trình có nghiệm!"
slug: 14-sai-lam-o-dau-chung-minh-phuong-trinh-co-nghiem
section: "Sai lầm ở đâu?"
author: "KIHIVI & La Đại Cương"
issue: 507
month: "09"
year: 2019
magazine_pages: "47"
pages: [51]
lang: vi
permalink: /thtt/507/14-sai-lam-o-dau-chung-minh-phuong-trinh-co-nghiem/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Ai đúng!

*(Đề đăng trên TH&TT số 503, tháng 5 năm 2019)*

### Phân tích và đáp án

Bạn Hoài đã sai ở những lập luận sau:

- **Trật tự lôgic:** Yêu cầu bài toán tìm $a, b$ để HPT (1), (2) có nghiệm $x$ với mọi $m$, bạn Hoài đi làm tìm $x$ để $a$ là hằng số.
- Hệ phương trình (1), (2) có tối đa là một nghiệm; HPT (1), (2) có nghiệm thì điều kiện cần là phương trình (1) có nghiệm và phương trình (2) cũng có nghiệm. PT(1) là phương trình bậc nhất có tối đa là một nghiệm, PT(2) là phương trình (quy về) bậc 2 nếu có nghiệm thì chỉ có thể có 2 nghiệm. Do đó theo trật tự thì ta đi tìm $a, b$ để nghiệm của PT(1) là nghiệm của PT(2) với mọi $m$. Ở đây, bạn Hoài lập luận ngược lại dẫn đến lúng túng trong lập luận và đi đến kết luận sai.

**Sau đây là lời giải đúng:**

Ta có điều kiện tiếp xúc của đường thẳng $d$ với đồ thị $(C)$ là hệ phương trình

$$\begin{cases} a = 2x - (2m + 3) & (1) \\ ax + b = x^2 - (2m + 3)x + m^2 + 2m & (2) \end{cases}$$

có nghiệm $x$. Bây giờ ta tìm $a, b$ để HPT (1), (2) có nghiệm $x$ với mọi tham số $m$.

Từ (1), suy ra $x = \dfrac{a + 2m + 3}{2}$, thay vào (2) ta được

$$a \cdot \frac{a + 2m + 3}{2} + b = \left(\frac{a + 2m + 3}{2}\right)^2 - (2m + 3)\frac{a + 2m + 3}{2} + m^2 + 2m \qquad (*)$$

Bây giờ, tìm $a, b$ để PT$(*)$ đúng với mọi $m$. Ta có

$$\begin{aligned}
(*) &\Leftrightarrow 2a(a + 2m + 3) + 4b = (a + 2m + 3)^2 - 2(2m + 3)(a + 2m + 3) + 4(m^2 + 2m) \\
&\Leftrightarrow 4m(a + 1) + a^2 + 6a + 4b + 9 = 0 \text{ đúng với mọi } m \\
&\Leftrightarrow \begin{cases} a + 1 = 0 \\ a^2 + 6a + 4b + 9 = 0 \end{cases} \Leftrightarrow \begin{cases} a = -1 \\ b = -1. \end{cases}
\end{aligned}$$

Kiểm tra lại các giá trị $a, b$ tìm được thỏa mãn yêu cầu bài toán. **Chọn đáp án B.**

**Nhận xét.** Đã không có bạn nào phát hiện được sai lầm.

*KIHIVI*

## Chứng minh phương trình có nghiệm!

**Bài toán.** *Cho $a, b, c, d$ là các số thực phân biệt và khác $0$. Chứng minh PT*

$$\frac{a}{a - x} + \frac{b}{b - x} + \frac{c}{c - x} + \frac{d}{d - x} = 0$$

*có ít nhất 1 nghiệm thực.*

**Học sinh 1 làm bài như sau:**

Đặt $f(x) = \dfrac{a}{a - x} + \dfrac{b}{b - x} + \dfrac{c}{c - x} + \dfrac{d}{d - x}$.

*Trường hợp 1.* Với $a < 0$ thì ta có:
- $\lim\limits_{x \to a^-} f(x) = -\infty$, điều này có nghĩa là tồn tại số thực $m < a$ sao cho $f(m) < 0$.
- $\lim\limits_{x \to a^+} f(x) = +\infty$, điều này có nghĩa là tồn tại số thực $n > a$ sao cho $f(n) > 0$.

Vì $f(m) \cdot f(n) < 0$ nên phương trình $f(x) = 0$ có ít nhất 1 nghiệm thuộc $(m; n)$.

*Trường hợp 2.* Với $a > 0$ thì tương tự như trên ta cũng chỉ ra được $m < a$ để $f(m) > 0$ và $n > a$ để $f(n) < 0$.

Từ đó suy ra PT $f(x) = 0$ có ít nhất 1 nghiệm thực.

**Học sinh 2 làm bài như sau:**

Ta có:

$$\begin{aligned}
&\frac{a}{a - x} + \frac{b}{b - x} + \frac{c}{c - x} + \frac{d}{d - x} = 0 \\
&\Leftrightarrow \frac{-(a + b + c + d)x^3 + 2(ab + ac + ad + bc + bd + cd)x^2 - 3(abc + bcd + cda + dab)x + 4abcd}{(a - x)(b - x)(c - x)(d - x)} = 0 \\
&\Leftrightarrow -(a + b + c + d)x^3 + 2(ab + ac + ad + bc + bd + cd)x^2 - 3(abc + bcd + cda + dab)x + 4abcd = 0 \qquad (*).
\end{aligned}$$

Vì $(*)$ là PT bậc 3 luôn có nghiệm nên PT đã cho có ít nhất 1 nghiệm (đpcm).

*Bạn đánh giá thế nào về lời giải của 2 học sinh trên?*

**LA ĐẠI CƯƠNG** *(GV THPT Cam Lộ, Quảng Trị)*
