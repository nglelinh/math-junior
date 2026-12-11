---
layout: thtt_article
title: "Về một đề toán trong số 1 của Báo Toán học và Tuổi trẻ"
slug: "05-ve-mot-de-toan-trong-so-1-cua-bao-thtt"
section: "Trao đổi với bạn đọc"
author: "Đỗ Văn Sĩ"
issue: 140
month: "11–12"
year: 1984
magazine_pages: "14–15"
lang: vi
permalink: /thtt/140/05-ve-mot-de-toan-trong-so-1-cua-bao-thtt/
---

Những đề toán trong mục «Đề ra kỳ này» đã đem đến cho bạn đọc nhiều điều hấp dẫn và lý thú. Chúng đã gợi ý, hướng dẫn các bạn tìm tòi, vận dụng vốn hiểu biết toán học của mình để chứng minh, phát hiện nhiều điều mới mẻ. Nhân dịp Báo Toán học và Tuổi trẻ tròn 20 tuổi (1964–1984) tôi mời bạn đọc trở về với đề toán số 1/64 trong mục Đề ra kỳ này của số báo đầu tiên:

*Chứng minh rằng số*

$$\underbrace{11\dots 1}_{2n \text{ chữ số } 1} - \underbrace{22\dots 2}_{n \text{ chữ số } 2}$$

*bao giờ cũng là một số chính phương.*

Từ bài toán này ta có thể dẫn ra những bài toán lý thú tương tự:

**Đề 1.1.** *Với $A = \underbrace{11\dots 1}_{2n \text{ chữ số } 1}$, $B = \underbrace{44\dots 4}_{n \text{ chữ số } 4}$. Chứng minh rằng $A + B + 1$ bao giờ cũng là một số chính phương.*

**Đề 1.2.** *Với $A = \underbrace{11\dots 1}_{2n \text{ chữ số } 1}$, $B = \underbrace{11\dots 1}_{n+1 \text{ chữ số } 1}$, $C = \underbrace{66\dots 6}_{n \text{ chữ số } 6}$. Chứng minh rằng $A + B + C + 8$ bao giờ cũng là một số chính phương.*

**Đề 1.3.** *Cho dãy số $49;\ 4489;\ 444889;\ \dots$ được hình thành bằng cách đưa $48$ vào giữa mỗi số hạng. Chứng minh rằng mỗi số hạng của dãy số đều là số chính phương.*

Chắc rằng còn có thể sáng tạo thêm nhiều đề mới nữa, việc làm này xin nhường các bạn đọc và coi đây là cách thiết thực chúc mừng Báo Toán học và Tuổi trẻ và mục Đề ra kỳ này của báo ngày càng phát triển phong phú và sáng tạo.

Dưới đây xin nêu lên cách giải chung nhất cho các đề toán:

### Giải Đề 1.1

Ta có:

$$A = \underbrace{11\dots 1}_{2n} = 1 + 10 + 10^2 + \dots + 10^{2n-1} = \frac{10^{2n} - 1}{9},$$

$$B = \underbrace{44\dots 4}_{n} = 4 \times \underbrace{11\dots 1}_{n} = 4 \times (1 + 10 + 10^2 + \dots + 10^{n-1}) = 4 \times \frac{10^n - 1}{9}.$$

Do đó:

$$A + B + 1 = \frac{10^{2n} - 1 + 4(10^n - 1)}{9} + 1 = \frac{10^{2n} + 4 \cdot 10^n + 4}{9} = \left(\frac{10^n + 2}{3}\right)^2 = \bigl(\underbrace{33\dots 34}_{n}\bigr)^2.$$

### Giải Đề 1.2

Ta có:

$$A = \underbrace{11\dots 1}_{2n} = \frac{10^{2n} - 1}{9}, \qquad B = \underbrace{11\dots 1}_{n+1} = \frac{10^{n+1} - 1}{9}, \qquad C = \underbrace{66\dots 6}_{n} = 6 \times \underbrace{11\dots 1}_{n} = 6 \times \frac{10^n - 1}{9}.$$

Do đó:

$$\begin{aligned}
A + B + C + 8 &= \frac{10^{2n} + 10^{n+1} + 6 \times 10^n + 64}{9} \\
&= \frac{10^{2n} + 16 \times 10^n + 64}{9} \\
&= \left(\frac{10^n + 8}{3}\right)^2 = \left(\frac{1\overbrace{0\dots 0}^{n-1 \text{ chữ số } 0}8}{3}\right)^2 \\
&= \bigl(\underbrace{33\dots 3}_{n-1 \text{ chữ số } 3}6\bigr)^2.
\end{aligned}$$

### Giải Đề 1.3

Số hạng thứ $n$ của dãy số có dạng:

$$\begin{aligned}
U_n &= 4\left(10^n + 10^{n+1} + \dots + 10^{2n-1}\right) + 8\left(1 + 10 + \dots + 10^{n-1}\right) + 1 \\
&= 4 \times 10^n \times \frac{10^n - 1}{9} + 8 \times \frac{10^n - 1}{9} + 1 \\
&= \frac{4 \times 10^{2n} + 4 \times 10^n + 1}{9} \\
&= \left(\frac{2 \times 10^n + 1}{3}\right)^2 = \bigl(\underbrace{66\dots 6}_{n-1 \text{ chữ số } 6}7\bigr)^2.
\end{aligned}$$

Từ những vấn đề đào sâu, mở rộng và phát triển những hiểu biết đã có để đi đến những hiểu biết, phát hiện mới rộng hơn, sâu sắc hơn, phong phú hơn các bạn sẽ đi đến những sáng tạo toán học.
