---
layout: thtt_article
title: "Dãy Fibonacci và mạch điện"
slug: "05-day-fibonacci-va-mach-dien"
section: "Toán học và ứng dụng"
author: "Nguyễn Dũng"
issue: 229
month: "07"
year: 1996
magazine_pages: "10"
pages: "10"
lang: vi
permalink: /thtt/229/05-day-fibonacci-va-mach-dien/
---

### Bài toán đôi thỏ và dãy Fibonacci

Đầu tháng thứ nhất có một đôi thỏ con; đầu tháng thứ hai có một đôi thỏ trưởng thành; đầu tháng thứ ba đôi thỏ này sinh ra một đôi thỏ con nên tổng cộng có một đôi thỏ lớn và một đôi thỏ con. Hỏi đầu tháng thứ $n$ có bao nhiêu đôi thỏ?

Gọi $u_n$ là số đôi thỏ vào đầu tháng thứ $n$. Đến đầu tháng thứ $n + 1$, tất cả $u_n$ đôi thỏ của tháng trước vẫn còn, đồng thời số đôi thỏ mới sinh đúng bằng số đôi thỏ đã có từ hai tháng trước là $u_{n-1}$. Ta có công thức truy hồi:
$$u_{n+1} = u_n + u_{n-1}. \tag{1}$$

Các số hạng đầu tiên của dãy là:
$$u_1 = 1,\; u_2 = 1,\; u_3 = 2,\; u_4 = 3,\; u_5 = 5,\; u_6 = 8,\; u_7 = 13,\; u_8 = 21,\; u_9 = 34,\; u_{10} = 55,\dots$$
Đây chính là **dãy số Fibonacci**, do nhà toán học thời trung cổ Fibonacci (1170–1250) nêu ra. Công thức tường minh của $u_n$ là:
$$u_n = \frac{\alpha^n - \beta^n}{\sqrt{5}}, \tag{2}$$
với:
$$\alpha = \frac{1 + \sqrt{5}}{2}, \qquad \beta = \frac{1 - \sqrt{5}}{2}. \tag{3}$$

Cũng có thể viết $u_n = \operatorname{round}\!\left(\dfrac{\alpha^n}{\sqrt{5}}\right)$ (làm tròn đến số nguyên gần nhất). Chẳng hạn với $n = 39$ ta được $u_{39} = 63\,245\,986$.

### Ứng dụng vào mạch điện hình thang

Xét mạch điện gồm $10$ điện trở giống nhau đều bằng $R$ mắc theo sơ đồ hình thang như hình vẽ dưới đây, đặt dưới hiệu điện thế $U$. Hãy tính các cường độ dòng điện $I_1, I_2, \dots, I_{10}$ qua từng điện trở $R_1, R_2, \dots, R_{10}$ và điện trở tương đương của toàn mạch.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-05-mach-fibonacci.svg' | relative_url }}" alt="Sơ đồ mạch điện hình thang gồm 10 điện trở R1 đến R10">
  <figcaption>Mạch điện thang gồm 10 điện trở bằng nhau $R_1 = R_2 = \dots = R_{10} = R$</figcaption>
</figure>

**Lời giải.** Hiệu điện thế hai đầu $R_3$ bằng tổng hiệu điện thế trên $R_1$ và $R_2$, tức là:
$$I_3 R = I_1 R + I_2 R \implies I_3 = I_1 + I_2. \tag{4}$$

Tại nút kế tiếp, dòng điện $I_4$ rẽ thành $I_2$ và $I_3$, nên:
$$I_4 = I_2 + I_3. \tag{5}$$

So sánh $(4)$, $(5)$ với hệ thức $(1)$ và lưu ý $I_1 = I_2$ (do $R_1, R_2$ mắc nối tiếp) tương ứng với $u_1 = u_2 = 1$, ta thấy các cường độ dòng điện $I_1, I_2, \dots, I_{10}$ tỉ lệ thuận với các số hạng của dãy Fibonacci:
$$I_3 = 2I_1,\quad I_4 = 3I_1,\quad \dots,\quad I_9 = 34I_1,\quad I_{10} = 55I_1.$$

Hiệu điện thế toàn mạch là:
$$U = I_9 R + I_{10} R = (I_9 + I_{10})R = 89 I_1 R \quad (\text{vì } u_9 + u_{10} = 34 + 55 = 89).$$

Từ đó:
$$I_1 = I_2 = \frac{U}{89R}, \qquad I_k = \frac{u_k U}{89R} \quad (k = 1, 2, \dots, 10),$$
và điện trở tương đương của toàn mạch là:
$$R_{\text{tđ}} = \frac{U}{I_{10}} = \frac{89}{55}R.$$
