---
layout: thtt_article
title: "Về cách nhìn hàm số lồi"
slug: "04-ve-cach-nhin-ham-so-loi"
section: "Tìm hiểu sâu thêm"
author: "Hồ Quang Vinh (Nghệ An)"
issue: 211
month: 1
year: 1995
magazine_pages: "9, 16"
lang: vi
permalink: /thtt/211/04-ve-cach-nhin-ham-so-loi/
---

Trong bài *«Bất đẳng thức Jenxen»* thầy giáo Trần Văn Vàng đã giới thiệu với các bạn ở số báo 2/1991 về cách nhìn các bất đẳng thức Côsi, Bunhiacốpxki, ... theo quan điểm hàm lồi. Trong bài báo này chúng tôi cũng sẽ dùng cách nhìn trên vào một số bất đẳng thức khác nữa cũng khá thú vị.

## I. Định nghĩa hàm số lồi

Hàm số $f(x)$ xác định trên $(a, b)$ gọi là lồi trên khoảng đó, nếu với $x_1, x_2$ bất kì thuộc $(a, b)$ và $t \in [0, 1]$ ta có:

$$f[(1 - t)x_1 + t x_2] \le (1 - t)f(x_1) + t f(x_2). \tag{1}$$

## II. Tính chất

Nếu hàm số $f(x)$ xác định trên $(a, b)$ có đạo hàm cấp hai dương trên khoảng cách đó thì nó lồi trên $(a, b)$.

**Nhận xét:** Giả sử $m_1, m_2$ là hai số dương có tổng bằng $1$. Ta đặt $m_2 = t$, $m_1 = 1 - t$ và nếu $f$ là hàm lồi thì theo $(1)$ ta có:

$$f(m_1 x_1 + m_2 x_2) \le m_1 f(x_1) + m_2 f(x_2). \tag{*}$$

Ta vận dụng nhận xét này vào một vài ví dụ đơn giản về hàm số lồi:

**$1^\circ$)** $f(x) = x^2$ có đạo hàm cấp hai $f''(x) = 2 > 0$. Vậy nó lồi trên mọi khoảng, từ đó suy ra:

$$(m_1 x_1 + m_2 x_2)^2 \le m_1 x_1^2 + m_2 x_2^2 \tag{2}$$

hay:

$$|m_1 x_1 + m_2 x_2| \le \sqrt{m_1 x_1^2 + m_2 x_2^2} \tag{3}$$

với $m_1 > 0$, $m_2 > 0$ và $m_1 + m_2 = 1$.

**$2^\circ$)** $f(x) = -\ln x$ có đạo hàm cấp hai $f''(x) = 1/x^2 > 0$, nó là hàm lồi trên mọi khoảng của nửa trục dương. Từ đó:

$$\ln(m_1 x_1 + m_2 x_2) \ge m_1 \ln x_1 + m_2 \ln x_2$$

với $m_1 \ge 0$, $m_2 \ge 0$, $m_1 + m_2 = 1$ và $x_1, x_2 > 0$.

Vì hàm lôga nêpe là hàm tăng nên bất đẳng thức trên còn có dạng:

$$m_1 x_1 + m_2 x_2 \ge x_1^{m_1} \cdot x_2^{m_2} \tag{4}$$

với $m_1 \ge 0$, $m_2 \ge 0$, $m_1 + m_2 = 1$ và $x_1, x_2 > 0$.

**$3^\circ$)** $f(x) = 1/x$ có đạo hàm cấp hai là $f''(x) = 2/x^3$. Nó lồi trên mọi khoảng trong đó $x > 0$. Từ đó ta có:

$$\frac{1}{m_1 x_1 + m_2 x_2} \le \frac{m_1}{x_1} + \frac{m_2}{x_2} \tag{5}$$

trong đó $m_1 \ge 0$, $m_2 \ge 0$, $m_1 + m_2 = 1$ và $x_1, x_2 > 0$. Từ $(4)$ nếu thay $x_1, x_2$ (là các số dương) bởi $1/x_1, 1/x_2$, thì ta có bất đẳng thức:

$$\frac{m_1}{x_1} + \frac{m_2}{x_2} \ge \frac{1}{x_1^{m_1} \cdot x_2^{m_2}}, \qquad m_1 \ge 0, \; m_2 \ge 0, \; m_1 + m_2 = 1. \tag{4'}$$

Như vậy từ $(4)$, $(4')$, $(5)$ ta có bất đẳng thức kép sau:

$$\frac{1}{m_1 x_1 + m_2 x_2} \le \frac{1}{x_1^{m_1} \cdot x_2^{m_2}} \le \frac{m_1}{x_1} + \frac{m_2}{x_2} \quad (m_1 \ge 0, \; m_2 \ge 0, \; m_1 + m_2 = 1).$$

Tổng quát, ta có bất đẳng thức:

$$f\!\left(\sum_{i=1}^n m_i x_i\right) \le \sum_{i=1}^n m_i f(x_i), \qquad m_i \ge 0, \; \sum_{i=1}^n m_i = 1. \tag{6}$$

Bất đẳng thức này là tổng quát hóa của bất đẳng thức $(*)$. Bây giờ ta vận dụng nó để chứng minh một số bất đẳng thức.

## III. Các ví dụ áp dụng

### Ví dụ 1
Chứng minh bất đẳng thức

$$x \ln\frac{x}{a} + y \ln\frac{y}{b} \ge (x + y)\ln\frac{x + y}{a + b}$$

khi $a, b, x, y$ là các số dương. *(Đây là một bài tập trong cuốn «Bất đẳng thức» của G. Hardy và các tác giả khác.)*

Bài này ta sẽ nhìn nó theo quan điểm hàm lồi. Xét hàm $f(x) = x\ln x$, có $f''(x) = 1/x > 0$ với $x > 0$.

Vậy hàm $f(x) = x\ln x$ lồi trên mọi khoảng của nửa trục thực dương, khi đó áp dụng bất đẳng thức $(*)$ ta được:

$$(m_1 x_1 + m_2 x_2)\ln(m_1 x_1 + m_2 x_2) \le m_1 x_1 \ln x_1 + m_2 x_2 \ln x_2$$

với $m_1 > 0, m_2 > 0, m_1 + m_2 = 1$.

Nếu ta đặt $m_1 = \dfrac{a}{a + b}$, $m_2 = \dfrac{b}{a + b}$, $a x_1 = x$, $b x_2 = y$ khi đó ta sẽ có ngay bất đẳng thức cần chứng minh.

#### Tổng quát hóa ví dụ 1
Nếu ta sử dụng $f(x) = x\ln x$ là hàm lồi trên mọi khoảng của nửa trục thực dương và bất đẳng thức $(6)$ thì ta có thể tổng quát hóa bất đẳng thức ở ví dụ 1 như sau:

Cho $a_i, b_i$ ($i = \overline{1, n}$) là các số dương. Ta có bất đẳng thức sau:

$$\sum_{i=1}^n a_i \ln\frac{a_i}{b_i} \ge \left(\sum_{i=1}^n a_i\right) \ln\left(\frac{\displaystyle\sum_{i=1}^n a_i}{\displaystyle\sum_{i=1}^n b_i}\right). \tag{7}$$

Dấu bằng chỉ xảy ra khi:

$$\frac{a_1}{b_1} = \frac{a_2}{b_2} = \dots = \frac{a_n}{b_n}.$$

*Thực vậy*, vì $f(x) = x\ln x$ là lồi trên mọi khoảng của nửa trục thực dương. Từ đó áp dụng $(6)$ ta có:

$$(m_1 x_1 + m_2 x_2 + \dots + m_n x_n)\ln(m_1 x_1 + \dots + m_n x_n) \le m_1 x_1 \ln x_1 + \dots + m_n x_n \ln x_n$$

với $m_i > 0, \sum_{i=1}^n m_i = 1$. Với cách đặt:

$$\begin{cases} m_i = b_i \Big/ \displaystyle\sum_{i=1}^n b_i & (i = \overline{1, n}) \\ b_i x_i = a_i & (i = \overline{1, n}) \end{cases}$$

ta có ngay bất đẳng thức $(7)$.

### Ví dụ 2
Cho $a, b, c$ là các số dương. Chứng minh rằng

$$a^{\frac{a}{a + b + c}} \cdot b^{\frac{b}{a + b + c}} \cdot c^{\frac{c}{a + b + c}} \ge \frac{1}{3}(a + b + c).$$

**Lời giải:** Bất đẳng thức đã cho tương đương với:

$$\left(\frac{a}{a + b + c}\right)\ln a + \left(\frac{b}{a + b + c}\right)\ln b + \left(\frac{c}{a + b + c}\right)\ln c \ge \ln\left(\frac{a + b + c}{3}\right).$$

Bất đẳng thức này tương đương với:

$$\frac{a\ln a + b\ln b + c\ln c}{3} \ge \left(\frac{a + b + c}{3}\right)\ln\left(\frac{a + b + c}{3}\right). \tag{8}$$

Sử dụng $f(x) = x\ln x$ là hàm lồi trên mọi khoảng của nửa trục thực dương và sử dụng bất đẳng thức $(6)$ ta sẽ chứng minh được bất đẳng thức $(8)$.

#### Tổng quát hóa ví dụ 2
Điều đặc biệt thú vị là từ ví dụ 2, nhờ bất đẳng thức $(6)$ và kết quả $f(x) = x\ln x$ lồi với $x > 0$, ta lại tổng quát hóa được bất đẳng thức ở ví dụ 2:

Cho $a_i$ ($i = \overline{1, n}$) là các số thực dương. Khi đó ta có bất đẳng thức:

$$a_1^{\frac{a_1}{\sum_{i=1}^n a_i}} \cdot a_2^{\frac{a_2}{\sum_{i=1}^n a_i}} \cdots a_n^{\frac{a_n}{\sum_{i=1}^n a_i}} \ge \frac{1}{n}\sum_{i=1}^n a_i. \tag{9}$$

Cách chứng minh bất đẳng thức $(9)$ hoàn toàn tương tự với cách chứng minh bất đẳng thức ở ví dụ 2.

## Bài tập tự luyện

Vì khuôn khổ bài báo có hạn, chúng tôi xin dừng ở đây. Mời các bạn hãy làm các bài tập sau:

1. Chứng minh bất đẳng thức: $\ln\!\left(\dfrac{x_1 + x_2}{2}\right) \ge \sqrt{\ln x_1 \cdot \ln x_2}$ nếu $x_1, x_2 > 1$. Từ đó tổng quát hóa bài toán.
2. Chứng minh bất đẳng thức:

$$e^{\frac{a + b}{2}} \le \frac{1}{2}(e^a + e^b) \quad (a, b > 0).$$

Từ đó hãy tổng quát hóa bài toán.

*Gợi ý:* Đối với bài $1^\circ$ xét hàm lồi $f(x) = -\ln(\ln x)$. Đối với bài $2^\circ$ xét hàm lồi $f(x) = e^x$.
