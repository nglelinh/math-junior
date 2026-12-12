---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp Đúng hay sai? & Giá trị nhỏ nhất bằng bao nhiêu?"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Thanh Giang"
issue: 556
month: 10
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/556/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Biểu trưng chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Đúng hay sai?

*(Đề đăng trên TH&TT số 552, tháng 6 năm 2023)*

**Phân tích sai lầm.** Lời giải trên bị nhầm lẫn khi cho rằng nghiệm của phương trình

$$f\left(\frac{1}{4|x - m + 1| + 3}\right) + f\left(x^2 - 4x + 7\right) = 0$$

phải là số dương, trong khi đó $x > 0$ chỉ là điều kiện xác định của hàm số $f$, còn phương trình cần tìm nghiệm xác định với mọi $x$ bởi vì

$$4|x - m + 1| + 3 > 0; \quad x^2 - 4x + 7 = (x - 2)^2 + 3 > 0.$$

**Sau đây là lời giải đúng.** Xét hàm số

$$f(x) = \log_3 x + 3^x - 3^{\frac{1}{x} }.$$

Điều kiện xác định: $x > 0$. Ta có:

$$f\left(x^{-1}\right) = f\left(\frac{1}{x}\right) = \log_3 \frac{1}{x} + 3^{\frac{1}{x} } - 3^x = -\left(\log_3 x + 3^x - 3^{\frac{1}{x} }\right) = -f(x)$$

và

$$f'(x) = \frac{1}{x \ln 3} + 3^x \cdot \ln 3 + \frac{1}{x^2} 3^{\frac{1}{x} } \ln 3 > 0, \quad \forall x \in (0; +\infty)$$

suy ra hàm số $f(x)$ đồng biến trên khoảng $(0; +\infty)$. Do đó:

$$\begin{aligned}
f\left(\frac{1}{4|x - m + 1| + 3}\right) + f\left(x^2 - 4x + 7\right) = 0 &\Leftrightarrow f\left(\left(4|x - m + 1| + 3\right)^{-1}\right) + f\left(x^2 - 4x + 7\right) = 0 \\
&\Leftrightarrow -f\left(4|x - m + 1| + 3\right) + f\left(x^2 - 4x + 7\right) = 0 \\
&\Leftrightarrow f\left(4|x - m + 1| + 3\right) = f\left(x^2 - 4x + 7\right) \\
&\Leftrightarrow 4|x - m + 1| + 3 = x^2 - 4x + 7 \\
&\Leftrightarrow 4|x - m + 1| = (x - 2)^2 \Leftrightarrow \left[\begin{array}{l} x^2 - 8x + 4m = 0 \quad (1) \\ x^2 = 4m - 8 \quad (2). \end{array}\right.
\end{aligned}$$

Để phương trình cần tìm có đúng $3$ nghiệm phân biệt thì xảy ra ba trường hợp:

- **TH1:** PT(1) có $1$ nghiệm kép, khi đó nghiệm kép đó là $4$, còn PT(2) có $2$ nghiệm phân biệt khác $4$. Giải hệ:

$$\begin{cases} 16 - 4m = 0 \\ \sqrt{4m - 8} \ne 4 \end{cases} \Leftrightarrow \begin{cases} m = 4 \\ 4m - 8 \ne 4^2 \end{cases} \Leftrightarrow m = 4.$$

- **TH2:** PT(2) có $1$ nghiệm kép, khi đó nghiệm kép đó là $0$, còn PT(1) có $2$ nghiệm phân biệt khác $0$. Giải hệ:

$$\begin{cases} 4m - 8 = 0 \\ 4m \ne 0 \end{cases} \Leftrightarrow m = 2.$$

- **TH3:** Các PT (1), (2) có $2$ nghiệm phân biệt và có đúng $1$ nghiệm của hai PT giống nhau. Ta giả sử $x_0$ là một nghiệm chung của hai PT (1), (2). Khi đó:

$$\begin{cases} x_0^2 - 8x_0 + 4m = 0 \\ x_0^2 = 4m - 8 \end{cases} \Rightarrow 8x_0 - 4m = 4m - 8 \Leftrightarrow x_0 = m - 1.$$

Thay $x = m - 1$ vào PT(2), ta có:

$$(m - 1)^2 = 4m - 8 \Leftrightarrow m^2 - 6m + 9 = 0 \Leftrightarrow m = 3.$$

Thử lại $m = 3$, PT(1) có hai nghiệm phân biệt $x = 2; x = 6$ và PT(2) có hai nghiệm phân biệt $x = 2; x = -2$. Vì vậy $m = 3$ là một giá trị cần tìm.

**Kết luận:** $m = 2; m = 3; m = 4$ là các giá trị cần tìm.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm.

*KIHIVI*

## Đề kỳ này: Giá trị nhỏ nhất bằng bao nhiêu?

Trong giờ luyện tập thầy giáo cho bài toán: *Tìm giá trị nhỏ nhất của hàm số*

$$y = 16^{\sqrt{1 - x^2} } - 16 \cdot 4^{\sqrt{1 - x^2} } + 13.$$

**Bạn Hưng lên bảng giải như sau:** Gọi $D$ là tập xác định của hàm số, khi đó: $x \in D \Leftrightarrow 1 - x^2 \ge 0 \Leftrightarrow -1 \le x \le 1 \Rightarrow D = [-1; 1]$. Đặt $t = 4^{\sqrt{1 - x^2} }$, khi đó $t = 4^{\sqrt{1 - x^2} } \ge 4^0 = 1$. Xét hàm $f(t) = t^2 - 16t + 13$ trên miền $[1; +\infty)$ có: $f'(t) = 2t - 16 = 0 \Leftrightarrow t = 8$.

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-11-1.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t) trên [1; +∞)">
</figure>

Khi đó $\min_{[-1; 1]} y = \min_{[1; +\infty)} f(t) = -57$.

Trong lớp một số bạn cũng làm ra kết quả như Hưng. Sau khi xem lời giải thầy giáo nói kết quả trên chưa đúng. Theo bạn Hưng đã làm sai ở đâu và giá trị nhỏ nhất cần tìm bằng bao nhiêu?

*NGUYỄN THANH GIANG (GV THPT chuyên Hưng Yên)*
