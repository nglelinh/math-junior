---
layout: thtt_article
title: "Chuỗi và ứng dụng để nghiên cứu dãy số"
slug: "19-chuoi-va-ung-dung-de-nghien-cuu-day-so"
section: "Giới thiệu về toán học cao cấp"
author: "Đàm Văn Nhỉ"
issue: 323
month: "05"
year: 2004
magazine_pages: "Bìa 3, tiếp tr. 12–13"
pages: "Bìa 3, tiếp tr. 12–13"
lang: vi
permalink: /thtt/323/19-chuoi-va-ung-dung-de-nghien-cuu-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/photos/banner-toan-hoc-cao-cap.webp' | relative_url }}" alt="Chuyên mục Giới thiệu về Toán học cao cấp">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/photos/portrait-dam-van-nhi.webp' | relative_url }}" alt="Chân dung TS Đàm Văn Nhỉ">
  <figcaption>TS Đàm Văn Nhỉ sinh ngày 18 tháng 3 năm 1952 tại Kiến Xương, Thái Bình. Sau khi tốt nghiệp khối PT chuyên toán ĐHSP Hà Nội, học ĐH Tổng hợp Toán tại Halle CHDC Đức. Từ 1976 dạy tại ĐHSP Hà Nội 2. Sau đó chuyển về dạy tại CĐSP Thái Bình và nay giảng dạy tại khoa Toán – Tin ĐHSP Hà Nội. Bảo vệ luận án Tiến sĩ năm 2001 tại Viện Toán học. Đã có nhiều bài báo đăng ở trong nước và nước ngoài. Vẫn yêu thích giải và sáng tác các bài toán sơ cấp tạp chí THTT.</figcaption>
</figure>

Bài báo này nhằm giới thiệu khái niệm chuỗi và một số ứng dụng vào nghiên cứu dãy số.

### 1. Chuỗi và các phép toán

Xét hai đa thức của biến $x$:
$$f(x) = a_0 + a_1 x + \ldots + a_n x^n = \sum_{i=0}^{n} a_i x^i$$
$$g(x) = b_0 + b_1 x + \ldots + b_n x^n = \sum_{j=0}^{n} b_j x^j$$
trong đó $a_i, b_j$ là các hệ số thực (không nhất thiết khác $0$).

Khi đó ta xác định các phép toán của đa thức như sau:
- $f(x) = g(x) \iff a_i = b_i$ với mọi $i = 0, 1, \ldots, n$;
- $f(x) + g(x) = \displaystyle\sum_{i=0}^{n} (a_i + b_i)x^i$;
- $\alpha f(x) = \displaystyle\sum_{i=0}^{n} (\alpha a_i)x^i$; $\alpha \in \mathbb{R}$;
- $f(x) \cdot g(x) = \displaystyle\sum_{i=0}^{2n}\left(\sum_{p+q=i} a_p b_q\right)x^i$.

Thử hình dung, cho $n$ tiến ra vô tận, ta nhận được tổng $f(x) = \displaystyle\sum_{i=0}^{\infty} a_i x^i$. Mỗi tổng như vậy được gọi là *một chuỗi lũy thừa hình thức*.

Xét hai chuỗi $f(x) = \displaystyle\sum_{i=0}^{\infty} a_i x^i$ và $g(x) = \displaystyle\sum_{i=0}^{\infty} b_i x^i$. Ta định nghĩa các phép toán của các chuỗi này tương tự như của đa thức:
- $f(x) = g(x)$ nếu $a_i = b_i$ với mọi $i \ge 0$;
- $f(x) + g(x) = \displaystyle\sum_{i=0}^{\infty} (a_i + b_i)x^i$;
- $\alpha f(x) = \displaystyle\sum_{i=0}^{\infty} (\alpha a_i)x^i$; $\alpha \in \mathbb{R}$;
- $f(x) \cdot g(x) = \displaystyle\sum_{i=0}^{\infty}\left(\sum_{p+q=i} a_p b_q\right)x^i$.

Hơn nữa, mỗi hàm số $f(x)$ có đạo hàm mọi cấp tại $x = a$ thì ta có sự biểu diễn sau với đạo hàm cấp $i$ của $f(x)$ kí hiệu là $f^{(i)}(x)$:
$$f(x) = \sum_{i=0}^{\infty} \frac{f^{(i)}(a)}{i!}(x - a)^i$$
và $\dfrac{1}{1 - x} = 1 + x + x^2 + \ldots$ với $|x| < 1$.

### 2. Ứng dụng chuỗi vào nghiên cứu một số dãy số

**a)** Chúng ta bắt đầu bằng việc xét dãy Fibonacci được cho như sau: $a_0 = 0$, $a_1 = 1$, $a_{n+2} = a_{n+1} + a_n$, $\forall n \ge 0$. Tìm công thức tường minh cho $a_n$.

Xét chuỗi $f(x) = a_0 + a_1 x + a_2 x^2 + \ldots$
Khi đó:
$$\begin{aligned}
x f(x) &= a_0 x + a_1 x^2 + a_2 x^3 + \ldots \\
x^2 f(x) &= a_0 x^2 + a_1 x^3 + a_2 x^4 + \ldots
\end{aligned}$$
Trừ theo từng vế:
$$f(x) - x f(x) - x^2 f(x) = a_0 + (a_1 - a_0)x + (a_2 - a_1 - a_0)x^2 + \ldots + (a_{n+2} - a_{n+1} - a_n)x^{n+2} + \ldots = 1 \cdot x.$$
Vậy
$$\begin{aligned}
f(x) &= \frac{-x}{x^2 + x - 1} = \frac{-x}{\left(x + \dfrac{1 + \sqrt{5}}{2}\right)\left(x + \dfrac{1 - \sqrt{5}}{2}\right)} \\
&= \frac{1}{\sqrt{5}}\left(\frac{1}{1 - \dfrac{1 + \sqrt{5}}{2}x} - \frac{1}{1 - \dfrac{1 - \sqrt{5}}{2}x}\right) \\
&= \frac{1}{\sqrt{5}}\left[\left(1 + \left(\frac{1 + \sqrt{5}}{2}\right)x + \left(\frac{1 + \sqrt{5}}{2}\right)^2 x^2 + \ldots\right) - \left(1 + \left(\frac{1 - \sqrt{5}}{2}\right)x + \left(\frac{1 - \sqrt{5}}{2}\right)^2 x^2 + \ldots\right)\right] \\
&= \frac{1}{\sqrt{5}}\sum_{n=0}^{\infty}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n\right]x^n.
\end{aligned}$$
Qua so sánh các hệ số của chuỗi trên và $f(x)$, ta có:
$$a_n = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n\right]$$
với mọi $n = 0, 1, 2, \ldots$

**b)** Chúng ta xét dãy $a_1 = 1$, $a_2 = 1$, $a_n = 1 \cdot a_{n-1} + 2 \cdot a_{n-2} + \ldots + (n - 1)a_1$ với $n = 3, 4, \ldots$ Tìm công thức cho $a_n$.

Xét chuỗi $f(x) = a_1 x + a_2 x^2 + a_3 x^3 + \ldots$ Ta có:
$$f(x) \cdot (x + 2x^2 + 3x^3 + \ldots) = a_1 x^2 + (1 \cdot a_2 + 2 \cdot a_1)x^3 + \ldots = f(x) - x.$$
Lấy đạo hàm của $\dfrac{1}{1 - x} = 1 + x + x^2 + \ldots$ được $\dfrac{1}{(x - 1)^2} = 1 + 2x + 3x^2 + \ldots$

Khi đó $\dfrac{x}{(x - 1)^2} = x + 2x^2 + 3x^3 + \ldots$, ta nhận được:
$$\begin{aligned}
f(x) &= \frac{-x}{-1 + \dfrac{x}{(x - 1)^2}} = x + \frac{x^2}{x^2 - 3x + 1} = x + \frac{x^2}{\left(x - \dfrac{3 + \sqrt{5}}{2}\right)\left(x - \dfrac{3 - \sqrt{5}}{2}\right)} \\
&= x + \frac{x^2}{\sqrt{5}}\left(\frac{\dfrac{3 + \sqrt{5}}{2}}{1 - \dfrac{3 + \sqrt{5}}{2}x} - \frac{\dfrac{3 - \sqrt{5}}{2}}{1 - \dfrac{3 - \sqrt{5}}{2}x}\right) \\
&= x + \frac{1}{\sqrt{5}}\left[\left(\left(\frac{3 + \sqrt{5}}{2}\right) - \left(\frac{3 - \sqrt{5}}{2}\right)\right)x^2 + \left(\left(\frac{3 + \sqrt{5}}{2}\right)^2 - \left(\frac{3 - \sqrt{5}}{2}\right)^2\right)x^3 + \ldots\right].
\end{aligned}$$
Qua so sánh các hệ số của chuỗi trên và $f(x)$, ta có:
$$a_n = \frac{1}{\sqrt{5}}\left[\left(\frac{3 + \sqrt{5}}{2}\right)^{n-1} - \left(\frac{3 - \sqrt{5}}{2}\right)^{n-1}\right] \quad \text{với } n = 2, 3, \ldots$$

**c)** Bây giờ ta chuyển sang xét dãy số Catalan được cho bởi $a_0 = 1$, $a_1 = 1$, $a_n = a_0 a_{n-1} + a_1 a_{n-2} + \ldots + a_{n-1} a_0$ với $n \ge 2$. Tìm công thức tường minh cho $a_n$.

Xét chuỗi $f(x) = a_0 + a_1 x + a_2 x^2 + a_3 x^3 + \ldots$ Khi đó:
$$f^2(x) = f(x) \cdot f(x) = a_0^2 + (a_0 a_1 + a_1 a_0)x + (a_0 a_2 + a_1 a_1 + a_2 a_0)x^2 + \ldots = a_1 + a_2 x + a_3 x^2 + \ldots = \frac{f(x) - 1}{x}.$$
Vậy $x f^2(x) = f(x) - 1$ hay $x f^2(x) - f(x) + 1 = 0 \Rightarrow f(x) = \dfrac{1 \pm \sqrt{1 - 4x}}{2x}$.

Do $(\sqrt{1 - 4x})^{(n)} = \left[(1 - 4x)^{1/2}\right]^{(n)}$, nên:
$$\sqrt{1 - 4x} = 1 + \frac{\left(\dfrac{1}{2}\right)}{1!}(-4x) + \frac{\left(\dfrac{1}{2}\right)\left(-\dfrac{1}{2}\right)}{2!}(-4x)^2 + \frac{\left(\dfrac{1}{2}\right)\left(-\dfrac{1}{2}\right)\left(-\dfrac{3}{2}\right)}{3!}(-4x)^3 + \ldots$$
Vì các hệ số của $f(x)$ đều là số nguyên dương nên:
$$\begin{aligned}
f(x) &= \frac{1 - \sqrt{1 - 4x}}{2x} = \frac{1}{2x}\left[2x + \frac{1}{2!\, 2^2}4^2 x^2 + \frac{1 \cdot 3}{3!\, 2^3}4^3 x^3 + \ldots\right] \\
&= 1 + \frac{2x}{2!} + \frac{1 \cdot 3}{3!}2^2 x^2 + \frac{1 \cdot 3 \cdot 5}{4!}2^3 x^3 + \ldots + \frac{1 \cdot 3 \cdot 5 \cdots (2n - 3)}{n!}2^{n-1}x^{n-1} + \ldots
\end{aligned}$$
Qua so sánh các hệ số của chuỗi trên và $f(x)$, ta có:
$$a_n = \frac{1 \cdot 3 \cdot 5 \cdots (2n - 1)}{(n + 1)!}2^n = \frac{1}{n + 1} C_{2n}^n$$
với mọi $n = 1, 2, \ldots$

*(Kì sau đăng tiếp)*
