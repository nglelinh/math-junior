---
layout: thtt_article
title: "Một phương pháp tìm giá trị lớn nhất và giá trị nhỏ nhất"
slug: "06-mot-phuong-phap-tim-gia-tri-lon-nhat-va-gia-tri-nho-nhat"
section: "Tìm hiểu sâu toán phổ thông"
author: "Lê Thống Nhất"
issue: 133
month: "9–10"
year: 1983
magazine_pages: "13–15"
lang: vi
permalink: /thtt/133/06-mot-phuong-phap-tim-gia-tri-lon-nhat-va-gia-tri-nho-nhat/
---

Trong số báo 113, chúng ta đã bàn về một số phương pháp tìm giá trị lớn nhất và nhỏ nhất của hàm số. Ở bài này, tôi muốn trao đổi thêm về phương pháp dựa vào miền giá trị của hàm số.

Trước hết ta nhắc lại khái niệm miền giá trị của hàm số là gì? Cho hàm số $y = f(x)$, miền giá trị của hàm số là tất cả các giá trị của $y$ sao cho tồn tại $x$ mà $y = f(x)$. Nếu hàm số cho bởi công thức giải tích thì ta có thể coi đẳng thức $y = f(x)$ là phương trình đối với ẩn $x$, còn tham số là $y$. Vậy trong trường hợp này để tìm miền giá trị của $y$, ta làm bài toán: *«Tìm các giá trị của tham số $y$ sao cho phương trình $y = f(x)$ đối với ẩn $x$, có nghiệm».*

## Thí dụ 1

*Tìm giá trị lớn nhất và nhỏ nhất của hàm số*

$$y = \frac{x + 1}{x^2 + x + 1}.$$

**Giải.** Ta tìm miền giá trị bằng cách tìm giá trị của $y$ để phương trình

$$y = \frac{x + 1}{x^2 + x + 1}$$

có nghiệm đối với ẩn $x$.

Do $x^2 + x + 1 \ne 0$ nên phương trình trên tương đương:

$$yx^2 + (y - 1)x + y - 1 = 0. \qquad (1)$$

Khi $y = 0$ ta có phương trình: $-x - 1 = 0$, phương trình có nghiệm $x = -1$. Vậy $y = 0$ là một trong các giá trị cần tìm. *(Ở bài báo số 113 bỏ sót trường hợp này ở ví dụ 4).*

Khi $y \ne 0$ ta có $(1)$ là phương trình bậc 2, muốn có nghiệm thì:

$$\begin{aligned}
\Delta = (y - 1)^2 - 4y(y - 1) \ge 0
&\iff (y - 1)(y - 1 - 4y) \ge 0 \\
&\iff (y - 1)(-1 - 3y) \ge 0 \\
&\iff -\frac{1}{3} \le y \le 1; \quad y \ne 0.
\end{aligned}$$

Kết hợp cả $y = 0$ và $y \ne 0$ đã xét ta có đáp số

$$-\frac{1}{3} \le y \le 1.$$

Vậy giá trị lớn nhất của $y$ là $1$ và nhỏ nhất của $y$ là $-\frac{1}{3}$.

Ở thí dụ 1, ta mới đưa về biện luận phương trình đơn giản. Ta xét thí dụ phức tạp hơn:

## Thí dụ 2

*Tìm giá trị lớn nhất và nhỏ nhất của hàm số:*

$$y = \frac{-4^{|x|} + 2^{|x|+2}}{4^{|x|} - 2^{|x|+1} + 2}.$$

**Giải.** Ta hãy tìm $y$ để phương trình:

$$y = \frac{-4^{|x|} + 2^{|x|+2}}{4^{|x|} - 2^{|x|+1} + 2}$$

có nghiệm. Đặt $X = 2^{|x|}$ ta thấy do $|x| \ge 0$ nên $X = 2^{|x|} \ge 1$. Phương trình trên có nghiệm khi và chỉ khi phương trình:

$$y = \frac{-X^2 + 4X}{X^2 - 2X + 2}$$

có ít nhất một nghiệm thỏa mãn $X \ge 1$.

Do $X^2 - 2X + 2 \ne 0$ nên phương trình tương đương với

$$(y + 1)X^2 - 2(y + 2)X + 2y = 0. \qquad (2)$$

Với $y = -1$ ta có: $-2X - 2 = 0$, không thỏa mãn $X \ge 1$. Vậy $y = -1$ không nằm trong những giá trị cần tìm. Với $y \ne -1$ ta có $(2)$ là phương trình bậc 2: cần phải biện luận và so sánh nghiệm của $(2)$ với số $1$. Ta có:

$$\Delta' = -y^2 + 2y + 4, \qquad af(1) = (y + 1)(y - 3), \qquad 1 - \frac{S}{2} = -\frac{1}{y + 1}.$$

Ta có bảng sau:

| $y$ | $\Delta'$ | $af(1)$ | $1 - \dfrac{S}{2}$ | Nghiệm của $(2)$ |
| :-: | :-: | :-: | :-: | :-: |
| $(-\infty;\ 1 - \sqrt{5})$ | $-$ | $+$ | $+$ | vô nghiệm |
| $1 - \sqrt{5}$ | $0$ | $+$ | $+$ | $X_1 = X_2 = -(1 + \sqrt{5}) < 1$ |
| $(1 - \sqrt{5};\ -1)$ | $+$ | $+$ | $+$ | $X_1 < X_2 < 1$ |
| $-1$ | | $0$ | $\Vert$ | $X = -1$ |
| $(-1;\ 3)$ | $+$ | $-$ | $-$ | $X_1 < 1 < X_2$ |
| $3$ | $+$ | $0$ | $-$ | $X_1 = 1 < X_2$ |
| $(3;\ 1 + \sqrt{5})$ | $+$ | $+$ | $-$ | $1 < X_1 < X_2$ |
| $1 + \sqrt{5}$ | $0$ | $+$ | $-$ | $X_1 = X_2 = \sqrt{5} - 1 > 1$ |
| $(1 + \sqrt{5};\ +\infty)$ | $-$ | $+$ | $-$ | vô nghiệm |

Nhìn vào bảng ta thấy với $-1 < y \le 1 + \sqrt{5}$ thì phương trình $(2)$ có nghiệm thỏa mãn $X \ge 1$.

Từ đó, ta kết luận $y_{\max} = 1 + \sqrt{5}$ còn $y_{\min}$ là không tồn tại.

Như vậy phương pháp này còn chứng tỏ được sự tồn tại hay không của các giá trị lớn nhất và nhỏ nhất.

Bây giờ ta chuyển sang làm với những hàm số không chỉ là 1 đối số. Chẳng hạn ta xét lại ví dụ 12 của bài đã nói: *«Cho $x^2 + y^2 = 1$. Tìm giá trị lớn nhất, nhỏ nhất của $S = x + y$».* Đây là nội dung của bài thi khối A, vào các trường Đại học năm 1970. Có rất nhiều lời giải cho bài này, nay xin trình bày 1 lời giải chưa từng giới thiệu.

Ta coi $S$ là tham số, ta có hệ

$$\begin{cases} x^2 + y^2 = 1 \\ x + y = S \end{cases} \qquad (3)$$

Miền giá trị của $S$ chính là những giá trị của $S$ làm cho hệ trên có nghiệm. Ta có:

$$(x + y)^2 - 2xy = x^2 + y^2 = 1$$

Vậy: $xy = \frac{S^2 - 1}{2}$.

Do đó $x, y$ là nghiệm của phương trình (do định lý Vi-ét):

$$X^2 - SX + \frac{S^2 - 1}{2} = 0. \qquad (4)$$

Hệ $(3)$ có nghiệm $\iff (4)$ có nghiệm, hay

$$\Delta = S^2 - 2(S^2 - 1) \ge 0 \iff 2 - S^2 \ge 0 \iff 2 \ge S^2 \iff -\sqrt{2} \le S \le \sqrt{2}.$$

Vậy $S_{\max} = \sqrt{2}$; $S_{\min} = -\sqrt{2}$.

Ta có thể giải ví dụ 1 của bài viết số 113 bằng cách này. Bây giờ ta xét ví dụ phức tạp hơn:

## Thí dụ 3

*Biết $\sin^2 x + \sin^2 y = \frac{1}{2}$. Tìm giá trị lớn nhất và nhỏ nhất của*

$$S = \operatorname{tg}^2 x + \operatorname{tg}^2 y.$$

**Giải.** Ta tìm $S \ge 0$ để hệ

$$\begin{cases} \sin^2 x + \sin^2 y = \dfrac{1}{2} \\ \operatorname{tg}^2 x + \operatorname{tg}^2 y = S \end{cases} \qquad (5)$$

có nghiệm.

Hệ $(5)$ tương đương với

$$\begin{cases} \cos^2 x + \cos^2 y = \dfrac{3}{2} \\ \dfrac{1}{\cos^2 x} + \dfrac{1}{\cos^2 y} = S + 2 \end{cases}$$

Từ đó suy ra:

$$\frac{\cos^2 x + \cos^2 y}{\cos^2 x \cos^2 y} = S + 2 \quad \text{hay} \quad \cos^2 x \cos^2 y = \frac{3}{2(S + 2)}.$$

Vậy $\cos^2 x, \cos^2 y$ là nghiệm của phương trình:

$$X^2 - \frac{3}{2}X + \frac{3}{2(S + 2)} = 0. \qquad (6)$$

Do $0 \le \cos^2 x \le 1$; $0 \le \cos^2 y \le 1$, nên để $(5)$ có nghiệm thì $(6)$ phải có tất cả các nghiệm thỏa mãn $0 \le X \le 1$. Ta có hệ điều kiện

$$\begin{cases} \Delta = \dfrac{9}{4} - \dfrac{6}{S + 2} \ge 0 \\ af(0) = \dfrac{3}{2(S + 2)} \ge 0 \\ -\dfrac{b}{2a} - 0 > 0 \\ af(1) = \dfrac{3}{2(S + 2)} - \dfrac{1}{2} \ge 0 \\ -\dfrac{b}{2a} - 1 < 0 \end{cases}
\iff
\begin{cases} \dfrac{9S - 6}{S + 2} \ge 0 \\ S > -2 \\ \dfrac{-S + 1}{S + 2} \ge 0 \end{cases}
\iff
\begin{cases} S \ge \dfrac{2}{3} \text{ hoặc } S < -2 \\ S > -2 \\ -2 < S \le 1 \end{cases}
\iff \frac{2}{3} \le S \le 1.$$

Vậy $S_{\max} = 1$; $S_{\min} = \frac{2}{3}$.

## Bài tập tự làm

**Bài 1.** Tìm giá trị lớn nhất và nhỏ nhất:

1) $y = \dfrac{\sin^2 x + 2\cos x + 1}{\sin^2 x - 2\cos x + 2}$;

2) $y = \dfrac{1 - 3 \cdot 4^{|x|}}{4^{|x|} + 2^{|x|+1} + 1}$.

**Bài 2.** Biết $\cos x + \cos y = 1$. Tìm giá trị lớn nhất, nhỏ nhất của

$$S = \cos\frac{x}{2} + \cos\frac{y}{2}.$$
