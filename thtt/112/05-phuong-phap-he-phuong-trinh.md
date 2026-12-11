---
layout: thtt_article
title: "«Phương pháp hệ phương trình»"
slug: "05-phuong-phap-he-phuong-trinh"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Quốc Hán"
issue: 112
month: "1–2"
year: 1980
magazine_pages: "13–14"
lang: vi
permalink: /thtt/112/05-phuong-phap-he-phuong-trinh/
---

Trong thời gian qua, báo «Toán học và tuổi trẻ» đã đăng rất nhiều bài bàn về các phương pháp giải phương trình không mẫu mực. Chúng tôi xin trình bày thêm một phương pháp thú vị mà nhiều bạn còn chưa chú ý tới.

Như ta đã biết, để giải một hệ phương trình gồm nhiều ẩn số, ta tìm cách khử dần các ẩn để đưa về việc giải phương trình có một ẩn số. Ở đây, ta tiến hành công việc theo chiều ngược lại: để giải một phương trình không mẫu mực, ta đưa vào các ẩn phụ thích hợp rồi đưa việc giải phương trình đã cho về việc giải một hệ phương trình quen thuộc.

### Thí dụ 1

Giải phương trình

$$\sqrt{2x + \sqrt{x + 1} + 1} + \sqrt{2x - \sqrt{x + 1}} = 2\sqrt{x + 1} + 1. \tag{1}$$

Chắc bạn không thú vị gì khi phải dùng phương pháp nâng lên lũy thừa để đưa phương trình đã cho về phương trình bậc bốn đủ (mà ngoài nghiệm hữu tỷ của nó, bạn chẳng còn biết xoay xở ra sao). Vậy ta phải dùng một phương pháp khác để giải.

Ta có nhận xét là:

$$2\sqrt{x + 1} + 1 = \left(\sqrt{2x + \sqrt{x + 1} + 1}\right)^2 - \left(\sqrt{2x - \sqrt{x + 1}}\right)^2.$$

Do đó nếu đặt

$$\sqrt{2x + \sqrt{x + 1} + 1} = u, \qquad \sqrt{2x - \sqrt{x + 1}} = v$$

thì phương trình $(1)$ tương đương với hệ:

$$\begin{cases}
u + v = 2\sqrt{x + 1} + 1 \\
u^2 - v^2 = 2\sqrt{x + 1} + 1 \\
u, v \ge 0.
\end{cases}$$

Giải hệ này, ta đi đến $u = \sqrt{x + 1} + 1$, $v = \sqrt{x + 1}$. Do đó giải phương trình $(1)$, ta chỉ cần giải phương trình đơn giản: $\sqrt{2x - \sqrt{x + 1}} = \sqrt{x + 1}$, mà nghiệm của nó là $x = 3$. Đó cũng là nghiệm duy nhất của phương trình đã cho.

Ta lấy một thí dụ tương tự về phương trình lượng giác, mà báo Toán học và tuổi trẻ đã đăng với lời giải rất phức tạp.

### Thí dụ 2 (bài 7/39)

Giải phương trình

$$\sqrt{\operatorname{tg} x - \operatorname{cotg} x} - \sqrt{1 - \operatorname{cotg} x} = 1 - \operatorname{cotg} x.$$

Ta áp dụng phương pháp trên, đặt:

$$\sqrt{\operatorname{tg} x - \operatorname{cotg} x} = X, \qquad \sqrt{1 - \operatorname{cotg} x} = Y,$$

để đưa về giải hệ:

$$\begin{cases}
X - Y = 1 - \operatorname{cotg} x \\
X^2 - Y^2 = \operatorname{tg} x - 1 \\
X, Y \ge 0.
\end{cases}$$

Từ $X^2 - Y^2 = \operatorname{tg} x - 1 = (1 - \operatorname{cotg} x)/\operatorname{cotg} x$, và $X - Y = 1 - \operatorname{cotg} x$ ta suy ra:

1. $X + Y = 1/\operatorname{cotg} x = \operatorname{tg} x \Rightarrow X = (\operatorname{tg} x - \operatorname{cotg} x + 1)/2 \Leftrightarrow X = (X^2 + 1)/2$.
   Sau những phép biến đổi tầm thường, ta đi đến $\operatorname{tg} x = (1 + \sqrt{5})/2 \Rightarrow x = \operatorname{arctg}\left[(1 + \sqrt{5})/2\right] + k\pi$.
2. $1 - \operatorname{cotg} x = 0 \Rightarrow x = \pi/4 + k\pi$.

Thí dụ sau đây có phần tế nhị hơn.

### Thí dụ 3

Giải phương trình:

$$x = \sqrt{a - \sqrt{a + x}}$$

với $a$ là thông số.

Đặt $\sqrt{a + x} = u$ ($u \ge 0$). Thế thì

$$\begin{cases}
x = \sqrt{a - u} \\
u = \sqrt{a + x} \\
u \ge 0
\end{cases}
\Leftrightarrow
\begin{cases}
x^2 = a - u \\
u^2 = a + x \\
0 \le u \le a,\ x \ge -a,\ x \ge 0.
\end{cases}$$

Từ đó

$$u^2 - x^2 = x + u \Rightarrow \begin{cases} u = -x \\ u = x + 1. \end{cases}$$

Đến đây, lời giải bài toán đã sáng rõ, xin các bạn tiếp tục.

### Bài tập áp dụng

Cuối cùng, các bạn hãy dùng «phương pháp hệ phương trình» vừa nêu ra, để giải các phương trình sau đây và so sánh ưu thế của nó so với việc dùng các phương pháp khác:

1. $\sqrt[4]{x} + \sqrt[4]{97 - x} = 5$.
2. $\sqrt{p + x} + \sqrt{p - x} = x$, với $p$ là thông số.
3. $\sqrt[3]{a + x} - \sqrt[3]{a - x} = \sqrt[6]{a^2 - x^2}$, với $a$ là thông số.
4. $(\sqrt{1 - \cos x} + 1)(\sqrt{1 + \cos x} - 1) = 2\cos x$.
5. $\sqrt{(2 + \sqrt{3})^x} + \sqrt{(2 - \sqrt{3})^x} = 2^x$.
