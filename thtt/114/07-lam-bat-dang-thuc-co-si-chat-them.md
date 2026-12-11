---
layout: thtt_article
title: "Làm bất đẳng thức Cô-si chặt thêm"
slug: "07-lam-bat-dang-thuc-co-si-chat-them"
section: "Bạn đọc tìm tòi"
author: "Hoàng Tiến Tùng (Lớp 10 chuyên toán, Thái Phiên, Hải Phòng)"
issue: 114
month: "5–6"
year: 1980
magazine_pages: "16"
lang: vi
permalink: /thtt/114/07-lam-bat-dang-thuc-co-si-chat-them/
---

Tôi xin trình bày với các bạn một bất đẳng thức: «Cho $a_1, a_2, \dots, a_n$ là các số dương. Hãy chứng minh rằng:

$$
a_1 + a_2 + \dots + a_n \ge \sqrt[n]{a_1 a_2 \dots a_n} \times \left(\sqrt[n]{a_1/a_2} + \sqrt[n]{a_2/a_3} + \dots + \sqrt[n]{a_{n-1}/a_n} + \sqrt[n]{a_n/a_1}\right). \tag{1}
$$

Đẳng thức xảy ra khi $a_1 = a_2 = \dots = a_n$.»

Bất đẳng thức này chặt hơn bất đẳng thức Cô-si vì ta luôn có với $a_1, a_2, \dots, a_n$ dương thì

$$
n \le \sqrt[n]{a_1/a_2} + \sqrt[n]{a_2/a_3} + \dots + \sqrt[n]{a_{n-1}/a_n} + \sqrt[n]{a_n/a_1}.
$$

Cách chứng minh bất đẳng thức (1) như sau:

Đặt $a_i = x_i^n$ ($i = 1, 2, \dots, n$), $x_i > 0$. Khi đó (1) tương đương với:

$$
\begin{aligned}
x_1^n + x_2^n + \dots + x_n^n &\ge x_1 x_2 \dots x_n \left(\frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_{n-1}}{x_n} + \frac{x_n}{x_1}\right) \\
\iff x_1^n + x_2^n + \dots + x_n^n &\ge x_1^2 x_3 \dots x_n + x_1 x_2^2 x_4 \dots x_n + \dots + x_1 x_2 \dots x_{n-1}^2 + x_2 x_3 \dots x_{n-1} x_n^2.
\end{aligned}
$$

Trước hết ta chứng minh:

$$
x_1^n + \frac{1}{2} x_3^n + \dots + \frac{1}{2} x_n^n \ge \frac{n}{2} \cdot x_1^2 x_3 \dots x_n.
$$

Ta hãy áp dụng bất đẳng thức Cô-si suy rộng:

*«Cho $a_1, a_2, \dots, a_n$ là các số dương và $m_1, m_2, \dots, m_n$ là các số hữu tỉ dương, ta có:*

$$
\sqrt[m_1 + m_2 + \dots + m_n]{a_1^{m_1} a_2^{m_2} \dots a_n^{m_n}} \le \frac{m_1 a_1 + m_2 a_2 + \dots + m_n a_n}{m_1 + m_2 + \dots + m_n}.\text{»}
$$

Lấy $(n - 1)$ số với

$$
a_1 = x_1^n,\; a_3 = x_3^n,\; \dots,\; a_n = x_n^n,
$$

$$
m_1 = 1,\; m_3 = m_4 = \dots = m_n = \frac{1}{2},
$$

ta có:

$$
\begin{aligned}
\frac{x_1^n + \frac{1}{2} x_3^n + \dots + \frac{1}{2} x_n^n}{1 + \underbrace{1/2 + 1/2 + \dots + 1/2}_{n - 2}}
&\ge \sqrt[1 + \underbrace{1/2 + \dots + 1/2}_{n - 2}]{x_1^n \cdot (x_3^n)^{1/2} \dots (x_n^n)^{1/2}} \\
\iff \frac{x_1^n + \frac{1}{2} x_3^n + \dots + \frac{1}{2} x_n^n}{n/2}
&\ge \sqrt[n/2]{x_1^n x_3^{n/2} \dots x_n^{n/2}} = x_1^2 x_3 \dots x_n \\
\iff x_1^n + \frac{1}{2} x_3^n + \dots + \frac{1}{2} x_n^n
&\ge \frac{n}{2} \cdot x_1^2 x_3 \dots x_n.
\end{aligned}
$$

Tương tự, ta có:

$$
\begin{aligned}
x_2^n + \frac{1}{2} x_4^n + \dots + \frac{1}{2} x_n^n + \frac{1}{2} x_1^n &\ge \frac{n}{2} \cdot x_2^2 x_4 \dots x_n x_1, \\
&\;\;\vdots \\
x_{n-1}^n + \frac{1}{2} x_1^n + \dots + \frac{1}{2} x_{n-2}^n &\ge \frac{n}{2} \cdot x_{n-1}^2 x_1 \dots x_{n-2}, \\
x_n^n + \frac{1}{2} x_2^n + \dots + \frac{1}{2} x_{n-1}^n &\ge \frac{n}{2} \cdot x_n^2 x_2 \dots x_{n-1}.
\end{aligned}
$$

Cộng các bất đẳng thức trên lại ta có:

$$
\begin{aligned}
&\left(1 + \underbrace{1/2 + \dots + 1/2}_{n - 2}\right) x_1^n + \left(1 + \underbrace{1/2 + \dots + 1/2}_{n - 2}\right) x_2^n + \dots + \left(1 + \underbrace{1/2 + \dots + 1/2}_{n - 2}\right) x_n^n \\
&\qquad \ge \frac{n}{2} \left(x_1^2 x_3 \dots x_n + x_2^2 x_4 \dots x_n x_1 + \dots + x_n^2 x_2 \dots x_{n-1}\right) \\
\iff &x_1^n + x_2^n + \dots + x_n^n \ge x_1^2 x_3 \dots x_n + x_2^2 x_4 \dots x_n x_1 + \dots + x_n^2 x_2 \dots x_{n-1} \\
\iff &x_1^n + x_2^n + \dots + x_n^n \ge x_1 x_2 \dots x_n \left(\frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_{n-1}}{x_n} + \frac{x_n}{x_1}\right).
\end{aligned}
$$

Thay các $x_i$ bằng các $a_i$ theo cách đặt trên ta có bất đẳng thức (1).
