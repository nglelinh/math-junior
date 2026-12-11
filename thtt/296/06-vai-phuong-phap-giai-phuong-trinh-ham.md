---
layout: thtt_article
title: "Vài phương pháp giải phương trình hàm"
slug: "06-vai-phuong-phap-giai-phuong-trinh-ham"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Thị Nga (GV THPT DL Nguyễn Trường Tộ, Vinh, Nghệ An)"
issue: 296
month: "02"
year: 2002
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/296/06-vai-phuong-phap-giai-phuong-trinh-ham/
---

Phương trình hàm (PTH) là phương trình có chứa ẩn dưới dạng hàm số chưa biết. Giải PTH là tìm hàm số chưa biết đó. Nếu xét dãy số như là hàm số xác định trên $\mathbb{N}$ thì bài toán tìm số hạng tổng quát của dãy được cho bởi công thức quy nạp chính là giải PTH của nó.

Ta thường gặp PTH ở rất nhiều bài toán trên các báo toán và các kì thi học sinh giỏi trong và ngoài nước. Mặc dù là một loại toán khó, song phương pháp giải của nhiều dạng PTH không đòi hỏi những kiến thức vượt ra khỏi phạm vi chương trình toán phổ thông. Tùy theo dạng của PTH mà có cách giải phù hợp. Trong bài báo này, chúng tôi giới thiệu một số phương pháp giải PTH thông qua các ví dụ cụ thể.

## 1. Phương pháp thế

Nội dung của phương pháp này là: ta chọn các dạng đặc biệt của đối số để thế vào PTH với mục đích dẫn việc tìm hàm số chưa biết về giải hệ phương trình đại số.

**Ví dụ 1.** *Hãy tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:*
$$2f(x) + f(1 - x) = x^2 \quad \text{với mọi } x \in \mathbb{R}. \qquad (1)$$

**Giải.** Thay thế $x = t$ và $x = 1 - t$ vào (1) ta nhận được hệ:
$$\begin{cases} 2f(t) + f(1 - t) = t^2 \\ 2f(1 - t) + f(t) = (1 - t)^2. \end{cases}$$
Giải hệ này tìm được $f(t) = \dfrac{t^2 + 2t - 1}{3}$. Do $t$ là số thực tùy ý, ta có $f(x) = \dfrac{x^2 + 2x - 1}{3}$ là nghiệm duy nhất của (1).

Ta có thể áp dụng phương pháp thế vào (1) bằng một cách khác. Ta đặt $g(x) = 1 - x$, và xây dựng dãy số $(x_n)$ như sau: $x_1 \in \mathbb{R}$, $x_n = g(x_{n - 1})$ với mọi $n \ge 2$. Ta thấy ngay $(x_n)$ là dãy tuần hoàn với chu kì $2$ và (1) có dạng:
$$2f(x) + f(g(x)) = x^2.$$
Thay thế $x = x_1$ và $x = x_2 = g(x_1)$ vào phương trình trên ta nhận được hệ:
$$\begin{cases} 2f(x_1) + f(x_2) = x_1^2 \\ 2f(x_2) + f(x_1) = x_2^2. \end{cases}$$
Giải hệ này với ẩn $f(x_1)$ ta được:
$$f(x_1) = \frac{2x_1^2 - x_2^2}{3}.$$
Do $x_2 = 1 - x_1$ nên $f(x_1) = \dfrac{x_1^2 + 2x_1 - 1}{3}$. Do $x_1$ tùy ý nên nghiệm của (1) là $f(x) = \dfrac{x^2 + 2x - 1}{3}$.

**Ví dụ 2.** *Giải phương trình hàm:*
$$f(x) + f\!\left(\frac{x - 1}{x}\right) = 1 + x \quad \text{với mọi số thực } x \text{ khác } 0, 1. \qquad (2)$$

**Giải.** Đặt $g(x) = \dfrac{x - 1}{x}$ và lập dãy $(x_n)$ được xác định bởi: $x_1 \in \mathbb{R} \setminus \{0, 1\}$, $x_n = g(x_{n - 1})$ với mọi $n \ge 2$.

Xét dãy $x_1$, $x_2 = \dfrac{x_1 - 1}{x_1}$, $x_3 = \dfrac{1}{1 - x_1}$, $x_4 = x_1$, ..., ta thấy $(x_n)$ là dãy tuần hoàn chu kỳ $3$. Thay thế $x = x_i$ ($i = 1, 2, 3$) vào (2) ta được:
$$\begin{cases} f(x_1) + f(x_2) = 1 + x_1 \\ f(x_2) + f(x_3) = 1 + x_2 \\ f(x_3) + f(x_1) = 1 + x_3. \end{cases}$$
Giải hệ này với ẩn $f(x_1)$ ta được:
$$f(x_1) = \frac{1 + x_1 - x_2 + x_3}{2} = \frac{1}{2}\left(x_1 + \frac{1}{x_1} + \frac{1}{1 - x_1}\right).$$
Do $x_1$ tùy ý nên nghiệm của (2) là:
$$f(x) = \frac{1}{2}\left(x + \frac{1}{x} + \frac{1}{1 - x}\right).$$

## 2. Phương pháp chuyển qua giới hạn

**Ví dụ 3.** *Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x) + f\!\left(\dfrac{2x}{3}\right) = \dfrac{3x}{5}$ với mọi $x \in \mathbb{R}$.* $(3)$

**Giải.** Đặt $g(x) = \dfrac{2x}{3}$ và lập dãy $(x_n)$ như sau: $x_1 \in \mathbb{R}$, $x_n = g(x_{n - 1})$ với mọi $n \ge 2$.

Vì dãy $(x_n)$ không tuần hoàn nên ta không thể đưa (3) về hệ phương trình đại số có hữu hạn phương trình. Nhưng vì $x_n = x_1\left(\dfrac{2}{3}\right)^{n - 1}$ nên dãy $(x_n)$ là cấp số nhân lùi vô hạn. Do đó $\lim\limits_{n \to \infty} x_n = 0$ với bất kì $x_1 \in \mathbb{R}$. Thay $x$ bởi $x_1, \dots, x_{n - 1}$ vào (3) ta được:
$$f(x_1) + f(x_2) = \frac{3x_1}{5}, \qquad f(x_2) + f(x_3) = \frac{3x_2}{5}, \qquad \dots, \qquad f(x_{n - 1}) + f(x_n) = \frac{3x_{n - 1}}{5}.$$
Từ đó có:
$$f(x_1) + (-1)^n f(x_n) = \frac{3}{5}\big(x_1 - x_2 + \dots + (-1)^n x_{n - 1}\big).$$
Suy ra:
$$f(x_1) + (-1)^n f(x_n) = \frac{9}{25}x_1\left(1 + (-1)^n\left(\frac{2}{3}\right)^{n - 1}\right).$$
Do $f(x)$ là hàm liên tục và $f(0) = 0$ nên khi chuyển qua giới hạn thì $f(x_1) = \dfrac{9x_1}{25}$. Vậy nghiệm của (3) là $f(x) = \dfrac{9x}{25}$.

*Chú ý.* Các ví dụ trên là trường hợp riêng của phương trình hàm $af(x) + bf(g(x)) = c$, trong đó $a, b, c$ là các số thực (hoặc hàm số cho trước) và hàm $g(x)$ đã biết. Để giải PTH này, ta lập dãy số $(x_n)$ với $x_1$ thuộc tập xác định của hàm $f(x)$, $x_n = g(x_{n - 1})$ với mọi $n \ge 2$. Nếu dãy $(x_n)$ tuần hoàn thì có thể giải được PTH này nhờ phương pháp thế, nếu dãy hội tụ thì áp dụng phương pháp chuyển qua giới hạn.

*(Kì sau đăng tiếp)*
