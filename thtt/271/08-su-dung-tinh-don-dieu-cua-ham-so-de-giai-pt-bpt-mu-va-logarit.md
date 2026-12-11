---
layout: thtt_article
title: "Sử dụng tính đơn điệu của hàm số để giải phương trình, bất phương trình mũ và lôgarit"
slug: "08-su-dung-tinh-don-dieu-cua-ham-so-de-giai-pt-bpt-mu-va-logarit"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Tô Xuân Hải (Hải Dương)"
issue: 271
month: "01"
year: 2000
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/271/08-su-dung-tinh-don-dieu-cua-ham-so-de-giai-pt-bpt-mu-va-logarit/
---

Đối với các phương trình, bất phương trình mũ và lôgarit, ngoài các dạng quen thuộc, đôi khi còn gặp dạng phức tạp mà để giải nó đòi hỏi phải có các nhận xét đặc biệt. Dựa trên cơ sở tính đơn điệu của hàm số, sau cách đặt ẩn số phụ thích hợp, ta có thể tìm được nghiệm của phương trình, bất phương trình.

### Ví dụ 1
Giải phương trình:
$$\log_2(1 + \sqrt[3]{x}) = \log_7 x.$$

**Giải.** Điều kiện $x > 0$, đặt $\log_7 x = t \implies x = 7^t$ và $1 + \sqrt[3]{x} = 2^t$
$$\implies 1 + \sqrt[3]{7^t} = 2^t \iff 1 = \left(\frac{\sqrt[3]{7}}{2}\right)^t + \left(\frac{1}{2}\right)^t = \left(\sqrt[3]{\frac{7}{8}}\right)^t + \left(\frac{1}{2}\right)^t = f(t).$$
Vì $f(t)$ là hàm nghịch biến trên $\mathbb{R}$, phương trình có nghiệm $t = 3 \implies t = 3$ là nghiệm duy nhất $\implies x = 7^3 = 343$.

### Ví dụ 2
Giải phương trình:
$$3\log_3(1 + \sqrt{x} + \sqrt[3]{x}) = 2\log_2\sqrt{x}.$$

**Hướng dẫn.** Đặt $2\log_2\sqrt{x} = 12t$. Có nghiệm duy nhất $t = 1 \implies x = 2^{12} = 4096$.

### Ví dụ 3
Giải phương trình:
$$-2^{x^2 - x} + 2^{x - 1} = (x - 1)^2.$$

**Giải.** Viết phương trình về dạng:
$$2^{x - 1} + x - 1 = 2^{x^2 - x} + x^2 - x.$$
Xét hàm $f(t) = 2^t + t$ đồng biến trên $\mathbb{R}$, mà $f(x - 1) = f(x^2 - x)$
$$\iff x - 1 = x^2 - x \iff x = 1.$$

### Ví dụ 4
Giải bất phương trình:
$$\frac{3^{2 - x} + 3 - 2x}{4^x - 2} \ge 0 \quad (*) \qquad \text{(Đại học Luật - 1996)}$$

**Giải.** Xét $f(x) = 3^{2 - x} - 2x + 3$ nghịch biến trên $\mathbb{R}$, $f(2) = 0$; $g(x) = 4^x - 2$ đồng biến trên $\mathbb{R}$, $g\left(\dfrac{1}{2}\right) = 0$.

Bất phương trình $(*) \iff \dfrac{f(x)}{g(x)} \ge 0$
$$\iff \left[\begin{aligned}
&\begin{cases} f(x) \ge 0 = f(2) \\ g(x) > 0 = g\left(\dfrac{1}{2}\right) \end{cases} \\
&\begin{cases} f(x) \le 0 = f(2) \\ g(x) < 0 = g\left(\dfrac{1}{2}\right) \end{cases}
\end{aligned}\right. \iff \left[\begin{aligned}
&\begin{cases} x \le 2 \\ x > \dfrac{1}{2} \end{cases} \\
&\begin{cases} x \ge 2 \\ x < \dfrac{1}{2} \end{cases}
\end{aligned}\right. \iff \frac{1}{2} < x \le 2.$$
Vậy bất phương trình có nghiệm là $\dfrac{1}{2} < x \le 2$.

### Ví dụ 5
Giải bất phương trình:
$$\log_7 x > \log_3(2 + \sqrt{x}) \quad (**).$$

**Giải.** Điều kiện $x > 0$, đặt $\log_7 x = t \iff x = 7^t$. Bất phương trình $(**)$
$$\iff t > \log_3(2 + \sqrt{7^t}) \iff 3^t > 2 + \sqrt{7^t} \iff 1 > 2\cdot\left(\frac{1}{3}\right)^t + \left(\frac{\sqrt{7}}{3}\right)^t = f(t).$$
Do $f(t)$ là hàm nghịch biến trên $\mathbb{R}$, $f(2) = 1$ nên bất phương trình $(**) \iff f(t) < f(2) \iff t > 2 \iff \log_7 x > 2 \iff x > 7^2 = 49$.

## Bài tập

Giải các phương trình, bất phương trình, hệ phương trình sau đây:

1. $\log_3(x^2 - 3x - 13) = \log_2 x$. *(ĐS: $x = 8$)*
2. $\log_{\frac{2}{\sqrt{2} - \sqrt{3}}}(x^2 - 4x - 2) = \log_{\frac{1}{2 - \sqrt{3}}}(x^2 - 4x - 3)$ *(lưu ý cơ số vế trái cần dương: $\dfrac{2}{\sqrt{3} - \sqrt{2}}$)*. *(ĐS: $x = 2 \pm \sqrt{14 + 4\sqrt{3}}$)*
3. $2^{\log_5(x + 3)} = x$. *(ĐS: $x = 2$)*
4. $2\log_3\operatorname{cotg} x = \log_2\cos x$. *(ĐS: $x = \dfrac{\pi}{3} + k2\pi,\; k \in \mathbb{Z}$)*
5. Giải hệ:
   $$\begin{cases} \log_6(\sqrt{x} + \sqrt[4]{x}) = \dfrac{1}{4}\log_2 x & (1) \\[6pt] \dfrac{\sin\dfrac{16\pi}{x} + 1}{\cos\dfrac{\pi x}{16}} < 1 - \cos\dfrac{\pi\sqrt{x}}{4} & (2). \end{cases}$$
