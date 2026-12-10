---
layout: thtt_article
title: "Một bất đẳng thức đã được giải quyết"
slug: "07-mot-bat-dang-thuc-da-duoc-giai-quyet"
section: "Bạn đọc trao đổi"
category: "Bạn đọc trao đổi"
author: "T. S. (theo lời giải của Hoàng Đức Tấn)"
issue: 109
month: 4
year: 1979
magazine_pages: "16"
pages: "Tr. 16"
lang: vi
permalink: /thtt/109/07-mot-bat-dang-thuc-da-duoc-giai-quyet/
prev_url: /thtt/109/06-vai-van-de-ve-so-sanh-cac-so/
next_url: /thtt/109/
---

Trong một bài báo ở số báo 106, để chứng minh bất đẳng thức Na-sơ-bit:

$$\frac{a_1}{a_2 + a_3} + \frac{a_2}{a_3 + a_4} + \dots + \frac{a_{n-1}}{a_n + a_1} + \frac{a_n}{a_1 + a_2} \ge \frac{n}{2} \tag{1}$$

cho các trường hợp $n = 4, 5, 6$, các tác giả đã đưa ra bất đẳng thức sau:

$$(a_1 + a_2 + \dots + a_n)^2 \ge \frac{n}{2}\left[a_1(a_2 + a_3) + a_2(a_3 + a_4) + \dots + a_n(a_1 + a_2)\right]. \tag{2}$$

Trong bài báo đó bất đẳng thức (2) đã được chứng minh nếu $n = 4, 5, 6$ (từ đó chứng minh được (1) với $n = 4, 5, 6$). Cuối bài báo các tác giả đặt vấn đề cho bạn đọc là tìm xem với những giá trị nào của $n$ thì bất đẳng thức (2) đúng.

Bạn **Hoàng Đức Tấn** (học sinh khoa Toán trường Đại học Tổng hợp Hà Nội) đã giải quyết xong bất đẳng thức (2), chứng minh được rằng với $n > 6$ thì bất đẳng thức (2) không đúng. Cách chứng minh như sau:

Giả sử bất đẳng thức (2) đúng, chọn $a_k = k$ ($k = 1, 2, \dots, n$) ta có

$$\begin{aligned}
a_1(a_2 + a_3) + \dots + a_n(a_1 + a_2) &= 1 \cdot 5 + 2 \cdot 7 + \dots + (n - 2)(2n - 1) + (n - 1)(n + 1) + n \cdot 3 \\
&= \sum_{k=1}^{n-2} k(2k + 3) + n^2 + 3n - 1 \\
&= 2\sum_{k=1}^{n-2} k^2 + 3\sum_{k=1}^{n-2} k + n^2 + 3n - 1 \\
&= 2\,\frac{(n - 2)(n - 1)(2n - 3)}{6} + 3\,\frac{(n - 2)(n - 1)}{2} + n^2 + 3n - 1 \\
&= \frac{n}{6}(4n^2 - 3n + 17).
\end{aligned}$$

Và

$$(a_1 + \dots + a_n)^2 = \frac{n^2(n + 1)^2}{4}.$$

Như vậy

$$\begin{aligned}
\frac{n^2(n + 1)^2}{4} &\ge \frac{n}{2} \cdot \frac{n}{6}(4n^2 - 3n + 17) \\
\Leftrightarrow 4n^2 - 3n + 17 &\le 3n^2 + 6n + 3 \\
\Leftrightarrow n^2 - 9n + 14 &\le 0 \\
\Leftrightarrow (n - 2)(n - 7) &\le 0.
\end{aligned}$$

Với $n > 7$ thì vế trái của bất đẳng thức sẽ lớn hơn $0$ nên bất đẳng thức không đúng.

Xét trường hợp $n = 7$. Chọn $a_k = k^2$ ($k = 1, 2, \dots, 7$) ta có

$$\frac{7}{2}\left[a_1(a_2 + a_3) + \dots + a_7(a_1 + a_2)\right] = 3{,}5\left[1^2(2^2 + 3^2) + 2^2(3^2 + 4^2) + \dots + 7^2(1^2 + 2^2)\right] = 19698.$$

Và

$$(a_1 + \dots + a_7)^2 = (1^2 + 2^2 + \dots + 7^2)^2 = 19600.$$

Như vậy với các số đã chọn trên thì

$$(a_1 + \dots + a_7)^2 < \frac{7}{2}\left[a_1(a_2 + a_3) + \dots + a_7(a_1 + a_2)\right]$$

tức là (2) không đúng với $n = 7$.

Tóm lại (2) chỉ đúng với $n \le 6$ và không đúng với $n > 6$ (dễ chứng minh khi $n = 3$).

*T. S.*
