---
layout: thtt_article
title: "Sai lầm ở đâu? (Đúng hay sai?)"
slug: "12-sai-lam-o-dau-552"
section: "Sai lầm ở đâu?"
author: "Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai)"
issue: 552
month: 6
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/552/13-sai-lam-o-dau-552/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Đúng hay sai?

Trong một đề thi học sinh giỏi có bài tập sau:

*Cho hàm số $f(x) = \log_3 x + 3^x - 3^{\frac{1}{x} }$. Tìm các giá trị của tham số $m$ để phương trình*
$$f\left(\frac{1}{4\lvert x - m + 1 \rvert + 3}\right) + f(x^2 - 4x + 7) = 0$$
*có đúng $3$ nghiệm thực phân biệt?*

**Có một lời giải như sau:**

Xét hàm số $f(x) = \log_3 x + 3^x - 3^{\frac{1}{x} }$. Điều kiện xác định: $x > 0$. Ta có:
$$f(x^{-1}) = f\left(\frac{1}{x}\right) = \log_3\frac{1}{x} + 3^{\frac{1}{x} } - 3^x = -\left(\log_3 x + 3^x - 3^{\frac{1}{x} }\right) = -f(x)$$
và $f'(x) = \dfrac{1}{x\ln 3} + 3^x\ln 3 + \dfrac{1}{x^2}3^{\frac{1}{x} }\ln 3 > 0,\ \forall x \in (0; +\infty)$, suy ra hàm số $f(x)$ đồng biến trên khoảng $(0; +\infty)$.

Vậy phương trình tương đương với:
$$f\left((4\lvert x - m + 1 \rvert + 3)^{-1}\right) + f(x^2 - 4x + 7) = 0 \Leftrightarrow -f(4\lvert x - m + 1 \rvert + 3) + f(x^2 - 4x + 7) = 0$$
$$\Leftrightarrow f(4\lvert x - m + 1 \rvert + 3) = f(x^2 - 4x + 7) \Leftrightarrow 4\lvert x - m + 1 \rvert + 3 = x^2 - 4x + 7$$
$$\Leftrightarrow 4\lvert x - m + 1 \rvert = (x - 2)^2 \Leftrightarrow \left[\begin{array}{l} x^2 - 8x + 4m = 0 \quad (1) \\ x^2 = 4m - 8 \quad (2). \end{array}\right.$$

Ta nhận thấy (2) chỉ có duy nhất $1$ nghiệm dương khi $m > 2$ và nghiệm dương đó là $x = \sqrt{4m - 8}$. Cho nên yêu cầu bài toán trở thành: phương trình $x^2 - 8x + 4m = 0$ (1) phải có hai nghiệm dương phân biệt khác $\sqrt{4m - 8}$. Điều này tương đương với:
$$\begin{cases} S = -\dfrac{b}{a} = 8 > 0 \\ P = \dfrac{c}{a} = 4m > 0 \\ \Delta' = 16 - 4m > 0 \\ 4m - 8 - 8\sqrt{4m - 8} + 4m \neq 0 \end{cases} \Leftrightarrow \begin{cases} 0 < m < 4 \\ m - 1 \neq \sqrt{4m - 8}. \end{cases}$$
Khi $m > 2$ thì $m - 1 \neq \sqrt{4m - 8} \Leftrightarrow (m - 1)^2 \neq 4m - 8 \Leftrightarrow m \neq 3$.

*Kết luận:* $2 < m < 4$ và $m \neq 3$ là các giá trị cần tìm.

**Câu hỏi:** *Theo các bạn, lời giải trên đúng hay sai? Nếu sai hãy chỉ ra điểm sai và điều chỉnh lại cho đúng.*

*(Trần Minh Vũ — GV THPT Trần Cao Vân, Gia Lai)*
