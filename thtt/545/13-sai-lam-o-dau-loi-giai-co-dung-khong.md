---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 541 & Lời giải có đúng không?"
slug: "13-sai-lam-o-dau-loi-giai-co-dung-khong"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Thanh Giang"
issue: 545
month: 11
year: 2022
magazine_pages: "47"
lang: vi
permalink: /thtt/545/13-sai-lam-o-dau-loi-giai-co-dung-khong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Phương trình có nghiệm thuộc tập xác định của hàm số không?
*(Đề đăng trên TH&TT số 541, tháng 7 năm 2022)*

**Phân tích sai lầm.** Khi làm bài tập về giải phương trình mũ học sinh hay mắc sai lầm về biến đổi:
$$3^x \cdot 4^{\frac{x^2 + 2}{3}} = 3^2 \cdot 4^2 \Leftrightarrow \begin{cases} 3^x = 3^2 \\ 4^{\frac{x^2 + 2}{3}} = 4^2 \end{cases}$$
(Chỉ có $\begin{cases} 3^x = 3^2 \\ 4^{\frac{x^2 + 2}{3}} = 4^2 \end{cases} \Rightarrow 3^x \cdot 4^{\frac{x^2 + 2}{3}} = 3^2 \cdot 4^2$ mà không có điều ngược lại).

**Lời giải đúng như sau.**
$$\begin{aligned}
3^x \cdot 4^{\frac{x^2 + 2}{3}} = 144 &\Leftrightarrow 3^x \cdot 4^{\frac{x^2 + 2}{3}} = 3^2 \cdot 4^2 \\
&\Leftrightarrow 4^{\frac{x^2 + 2}{3} - 2} = 3^{2 - x} \\
&\Leftrightarrow 2^{\frac{2(x^2 - 4)}{3}} = 3^{2 - x} \\
&\Leftrightarrow \frac{2(x^2 - 4)}{3} = (2 - x)\log_2 3 \\
&\Leftrightarrow (x - 2)\left[2(x + 2) + 3\log_2 3\right] = 0 \\
&\Leftrightarrow \left[\begin{array}{l} x_1 = 2 \\ x_2 = -2 - \dfrac{3}{2}\log_2 3. \end{array}\right.
\end{aligned}$$

Ta có $x_1 = 2 \notin D$; $x_2 = -2 - \dfrac{3}{2}\log_2 3 \in D$.

Vậy $x = -2 - \dfrac{3}{2}\log_2 3$ là nghiệm của phương trình thuộc tập xác định của hàm số đã cho.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm.

*— KIHIVI*

---

## Lời giải có đúng không?

**Bài toán.** *Phương trình*
$$(5x^2)^{4\lg\frac{x^2}{2} + 1} = 2022 x^{10}$$
*có mấy nghiệm khác nhau và tìm tích các nghiệm của phương trình.*

**Một học sinh đã giải bài toán như sau:**

Với điều kiện $x \ne 0$, đặt $t = x^2 > 0$, ta có:
$$\begin{aligned}
&(5t)^{4\lg\frac{t}{2} + 1} = 2022 t^5 \\
\Leftrightarrow \quad &\left(4\lg\frac{t}{2} + 1\right)(\lg 5 + \lg t) = \lg 2022 + 5\lg t \\
\Leftrightarrow \quad &(4\lg t - 4\lg 2 + 1)(\lg 5 + \lg t) = \lg 2022 + 5\lg t \\
\Leftrightarrow \quad &4(\lg t)^2 + 4(\lg 5 - \lg 2 - 1)\lg t + \lg 5(1 - 4\lg 2) - \lg 2022 = 0 \quad (1).
\end{aligned}$$

Ta thấy $1 - 4\lg 2 < 0 \Rightarrow \lg 5(1 - 4\lg 2) - \lg 2022 < 0$, do đó phương trình $(1)$ ẩn $u = \lg t$ là phương trình bậc hai có hai nghiệm phân biệt $u_1 < 0 < u_2$. Khi đó $\lg t_1 = u_1$; $\lg t_2 = u_2$.

Gọi $x_1, x_2$ thoả mãn $t_1 = x_1^2$, $t_2 = x_2^2$, sử dụng định lý Viète về nghiệm của phương trình bậc hai ẩn $u$ ta có:
$$\lg t_1 + \lg t_2 = u_1 + u_2 = 1 + \lg 2 - \lg 5 = \lg\frac{10 \cdot 2}{5} = \lg 4$$
hay $\lg x_1^2 + \lg x_2^2 = \lg 4 \Leftrightarrow \lg(x_1 x_2)^2 = \lg 2^2 \Leftrightarrow 2\lg|x_1 x_2| = 2\lg 2 \Leftrightarrow |x_1 x_2| = 2 \Leftrightarrow x_1 x_2 = \pm 2$.

Vậy phương trình có hai nghiệm và tích các nghiệm của phương trình đã cho bằng $2$ hoặc bằng $-2$.

*Theo bạn lời giải trên có đúng không?*

*— Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên)*
