---
layout: thtt_article
title: "Ứng dụng của hàm liên tục trong bài toán phương trình"
slug: "11-ung-dung-cua-ham-lien-tuc-trong-bai-toan-phuong-trinh"
section: "Diễn đàn Phương pháp giải Toán"
author: "Văn Phú Quốc (GV THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam)"
issue: 452
month: "02"
year: 2015
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/452/11-ung-dung-cua-ham-lien-tuc-trong-bai-toan-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/photos/header-diendangiaitoan.webp' | relative_url }}" alt="Diễn đàn Phương pháp giải Toán">
</figure>

*Hàm liên tục mang một cái đẹp đa chiều trong toán học bởi tính ứng dụng rộng rãi. Những kết quả của nó hết sức ngắn gọn nhưng lại là công cụ giúp ta giải quyết một cách tối ưu nhiều bài toán khó. Trong phạm vi một bài báo ngắn, tôi chỉ xin giới thiệu vài bài toán điển hình về phương trình có sử dụng những ứng dụng của hàm liên tục.*

## I. Những ý tưởng

Sử dụng tính chất: *"Nếu hàm số $f(x)$ liên tục trên đoạn $[a; b]$ và $f(a)f(b) < 0$ thì phương trình $f(x) = 0$ có ít nhất một nghiệm $x \in (a; b)$"*, ta thực hiện:
- **Bước 1:** Biến đổi phương trình về dạng $f(x) = 0$.
- **Bước 2:** Tìm hai số $a, b$ thích hợp sao cho $f(a)f(b) < 0$.
- **Bước 3:** Kiểm tra $f$ liên tục trên $[a; b]$, suy ra phương trình có ít nhất một nghiệm thuộc $(a; b)$.

Để ý rằng:
- Nếu $f(a)f(b) \le 0$ thì phương trình có nghiệm thuộc $[a; b]$.
- Nếu $f$ liên tục trên $[a; +\infty)$ và $f(a) \cdot \lim_{x \to +\infty} f(x) < 0$ thì PT có nghiệm thuộc $(a; +\infty)$. Tương tự trên $(-\infty; a]$.
- Một phương trình bậc lẻ luôn có ít nhất một nghiệm thực.

## II. Phân tích, bình luận một số bài toán điển hình

**Bài toán 1.** *Chứng minh rằng phương trình $x \cdot 2015^x = 1$ có nghiệm duy nhất nằm trong khoảng $(0; 1)$.*

*Phân tích – bình luận.*
- *Phần 1 (Tồn tại):* Xét $f(x) = x \cdot 2015^x - 1$ liên tục trên $\mathbb{R}$. Có $f(0) = -1; f(1) = 2014 \Rightarrow f(0)f(1) < 0 \Rightarrow \exists x_0 \in (0; 1): f(x_0) = 0$.
- *Phần 2 (Duy nhất):* Giả sử có $0 < x_0 < x_1 < 1 \Rightarrow 0 = x_0 \cdot 2015^{x_0} - 1 < x_1 \cdot 2015^{x_1} - 1 = 0$, vô lí. Vậy $x_0 \in (0; 1)$ là nghiệm duy nhất. $\square$

**Bài toán 2 (IMO 1988).** *Chứng minh tập nghiệm của bất phương trình $\dfrac{1}{x - 1} + \dfrac{2}{x - 2} + \dots + \dfrac{70}{x - 70} \ge \dfrac{5}{4}$ là hợp các khoảng rời nhau và có tổng độ dài $1988$.*

*Phân tích – bình luận.* Viết lại vế trái trừ vế phải:

$$\sum_{k=1}^{70} \frac{k}{x - k} - \frac{5}{4} = \frac{4\sum_{k=1}^{70} k\prod_{j \ne k}(x - j) - 5\prod_{j=1}^{70}(x - j)}{4\prod_{j=1}^{70}(x - j)} = \frac{f(x)}{g(x)}.$$

Rõ ràng $g(x) = 0$ có $70$ nghiệm $x \in \{1, 2, \dots, 70\}$, còn $f$ liên tục trên $\mathbb{R}$, $f(k)f(k + 1) < 0$ ($k = 1, \dots, 69$), $f(70) > 0$, $\lim_{x \to +\infty} f(x) < 0$ nên $f$ có đủ $70$ nghiệm xen kẽ $1 < x_1 < 2 < x_2 < \dots < x_{69} < 70 < x_{70}$. Tổng độ dài các khoảng nghiệm của $\dfrac{f(x)}{g(x)} \ge 0$ là:

$$S = (x_1 - 1) + (x_2 - 2) + \dots + (x_{70} - 70) = \sum_{k=1}^{70} x_k - \sum_{k=1}^{70} k.$$

Đa thức $f$ bậc $70$ có hệ số cao nhất là $-5$ và hệ số của $x^{69}$ là $9(1 + 2 + \dots + 70)$. Theo Viète:

$$S = \frac{-9(1 + 2 + \dots + 70)}{-5} - (1 + 2 + \dots + 70) = \frac{4}{5}\cdot \frac{70 \cdot 71}{2} = 1988. \quad \square$$

**Bài toán 3 (Olympic 30/4).** *Cho phương trình $x^{12} + 1 = 4x^4\sqrt{x^n - 1}$ (1). Tìm số $n$ nguyên dương bé nhất để phương trình có nghiệm.*

*Phân tích – bình luận.* ĐK: $x^n - 1 \ge 0$, $x = 1$ không là nghiệm. Chỉ cần xét $x > 1$. Từ $x > 1$ ta có $x^4 + 1 > 2x^2$ và $x^8 - x^4 + 1 = x^4(x^4 - 1) + 1 > 2x^2\sqrt{x^4 - 1}$. Nhân vế theo vế: $x^{12} + 1 > 4x^4\sqrt{x^4 - 1}$ (2). Do đó với $n \le 4$ phương trình vô nghiệm. Với $n = 5$, xét $f(x) = x^{12} + 1 - 4x^4\sqrt{x^5 - 1}$ liên tục trên $[1; +\infty)$ có $f(1) = 2 > 0$, $f\left(\dfrac{6}{5}\right) < 0$, nên có nghiệm $x_0 \in \left(1; \dfrac{6}{5}\right)$. Vậy $n = 5$ là số nguyên dương bé nhất cần tìm. $\square$

**Bài toán 4.** *Chứng minh phương trình sau luôn có nghiệm với mọi tham số: $mn(x - m)(x - n) + np(x - n)(x - p) + pm(x - p)(x - m) = 0$.*

*Phân tích – bình luận.* Xét $f(x) = mn(x - m)(x - n) + np(x - n)(x - p) + pm(x - p)(x - m)$. Ta có $f(0) = m^2n^2 + n^2p^2 + p^2m^2 \ge 0$, và $f(m)f(n)f(p) = -m^2n^2p^2(m - n)^2(m - p)^2(n - p)^2 \le 0$. Do đó tồn tại $q \in \{m, n, p\}$ sao cho $f(q) \le 0$, suy ra $f(0)f(q) \le 0$. $\square$

**Bài toán 5.** *Cho hàm số $y = f(x)$ liên tục trên $[a; b]$ mà $f(a) \ne f(b)$. Chứng minh rằng phương trình $cf(a) + df(b) - (c + d)f(x) = 0$ có nghiệm với hai số $c, d$ bất kì có tích $cd > 0$.*

*Phân tích – bình luận.* Xét $g(x) = cf(a) + df(b) - (c + d)f(x)$ liên tục trên $[a; b]$. Ta có $g(a) = d[f(b) - f(a)]$, $g(b) = c[f(a) - f(b)] \Rightarrow g(a)g(b) = -cd[f(a) - f(b)]^2 < 0$. Suy ra PT có nghiệm. $\square$

**Bài toán 6.** *Giả sử hàm số $f$ liên tục trên $[0; +\infty)$, $f(x) \ge 0 \; \forall x \ge 0$ và $\displaystyle\lim_{x \to +\infty} \frac{f(x)}{x} = \frac{2014}{2015}$. Chứng minh phương trình $f(x) = x$ có nghiệm trên $[0; +\infty)$.*

*Phân tích – bình luận.* Nếu $f(0) = 0$ thì $x = 0$ là nghiệm. Nếu $f(0) > 0$, xét $g(x) = f(x) - x$ liên tục trên $[0; +\infty)$ có $g(0) = f(0) > 0$. Vì $\lim_{x \to +\infty} \dfrac{f(x)}{x} = \dfrac{2014}{2015} < 1$, tồn tại $b > 0$ sao cho $f(b) < b$, tức $g(b) < 0$. Suy ra $g(0)g(b) < 0 \Rightarrow \exists c \in (0; b): f(c) = c$. $\square$

**Bài toán 7.** *Cho $f$ là hàm số liên tục trên đoạn $[0; 1]$ thỏa điều kiện $f(0) = f(1)$. Chứng minh rằng với bất kì số tự nhiên $n$ nào phương trình $f(x) = f\left(x + \dfrac{1}{n}\right)$ cũng có nghiệm thuộc đoạn $[0; 1]$.*

*Phân tích – bình luận.* Xét $g(x) = f(x) - f\left(x + \dfrac{1}{n}\right)$ liên tục trên $\left[0; 1 - \dfrac{1}{n}\right]$. Ta có:

$$g(0) + g\left(\frac{1}{n}\right) + \dots + g\left(\frac{n - 1}{n}\right) = f(0) - f(1) = 0.$$

Suy ra tồn tại $\dfrac{i}{n}, \dfrac{j}{n}$ sao cho $g\left(\dfrac{i}{n}\right) \le 0$ và $g\left(\dfrac{j}{n}\right) \ge 0$, nên PT có nghiệm thuộc $[0; 1]$. $\square$

**Bài toán 8.** *Giả sử $f(x)$ là hàm số liên tục trên $\mathbb{R}$ nhận giá trị khác dấu. Chứng minh rằng tồn tại cấp số cộng $a, b, c$ ($a < b < c$) sao cho $f(a) + f(b) + f(c) = 0$.*

*Phân tích – bình luận.* Do $f$ liên tục và nhận giá trị khác dấu, tồn tại $\delta > 0$ đủ bé và $x_1, x_2$ sao cho $f(x) < 0$ tại $x_1 - \delta, x_1, x_1 + \delta$ và $f(x) > 0$ tại $x_2 - \delta, x_2, x_2 + \delta$. Xét hàm liên tục:

$$g(t) = f(x_1 - \delta + t(x_2 - x_1)) + f(x_1 + t(x_2 - x_1)) + f(x_1 + \delta + t(x_2 - x_1)).$$

Có $g(0) < 0$ và $g(1) > 0$, nên tồn tại $x_0 \in (0; 1)$ để $g(x_0) = 0$. Đặt $a = x_1 - \delta + x_0(x_2 - x_1)$, $b = x_1 + x_0(x_2 - x_1)$, $c = x_1 + \delta + x_0(x_2 - x_1)$ ta có đpcm. $\square$

## Bài tập

1. Chứng minh rằng các phương trình sau có nghiệm:
   a) $x^5 + 7x^4 - 3x^2 + x + 2 = 0$;
   b) $2^x + 3^x + 4^x + 5^x = 7^x$;
   c) $x + \ln x = 0$.
2. Chứng minh rằng các phương trình sau luôn có nghiệm với mọi tham số $m$:
   a) $m\sin 2x + 2(\sin x - \cos x) = 0$;
   b) $(m^6 - m^3 + 1)x^4 + 2x = 1$;
   c) $\dfrac{1}{\sin x} + \dfrac{3}{\cos x} = m$.
3. Chứng minh rằng:
   a) Phương trình $x^5 - x - 2 = 0$ có nghiệm $x_0 \in (\sqrt[3]{2}; 2)$;
   b) Phương trình $\cos^2 x = \sqrt{|x|}$ có nghiệm $x_0 \in \left(0; \dfrac{\pi}{4}\right)$;
   c) Phương trình $2x + \tan x = 1$ có nghiệm duy nhất $x_0 \in \left(0; \dfrac{\pi}{3}\right)$;
   d) Phương trình $\sqrt{x + 1} + \sqrt[3]{x + 27} + 3\sqrt[3]{x - 16} = 0$ luôn có nghiệm $x_0 \in [0; 8]$.
4. Chứng minh rằng phương trình $ax^2 + bx + c = 0$ luôn có nghiệm $x_0 \in (0; 1)$ với điều kiện $\dfrac{a}{m} + \dfrac{b}{n} + \dfrac{c}{p} = 0$ và $m < n > p; n^2 \ge mp$.
5. Cho hàm số $y = f(x)$ liên tục trên đoạn $[a; b]$. Chứng minh rằng với mọi $x_1, x_2 \in [a; b]$, với mọi $m, n > 0$ phương trình $f(x) = \dfrac{mf(x_1) + nf(x_2)}{m + n}$ có nghiệm thuộc đoạn $[a; b]$.
6. Tồn tại hay không hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ sao cho khi $x$ vô tỉ, $f(x)$ nhận giá trị hữu tỉ còn khi $x$ hữu tỉ, $f(x)$ nhận giá trị vô tỉ?
7. Cho hàm $f: [a; b] \to [a; b]$ thỏa mãn điều kiện $|f(x) - f(y)| < |x - y|, \forall x, y \in [a; b]$ và $x \ne y$. Chứng minh phương trình $f(x) = x$ có nghiệm duy nhất trên $[a; b]$.
