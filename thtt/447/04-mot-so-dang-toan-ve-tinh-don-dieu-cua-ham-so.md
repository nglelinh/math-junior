---
layout: thtt_article
title: "Một số dạng toán về tính đơn điệu của hàm số"
slug: "04-mot-so-dang-toan-ve-tinh-don-dieu-cua-ham-so"
section: "Chuẩn bị thi vào Đại học"
author: "Lê Hồ Quý (GV THPT Lê Lợi, Kon Tum)"
issue: 447
month: "09"
year: 2014
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/447/04-mot-so-dang-toan-ve-tinh-don-dieu-cua-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong những năm gần đây, mỗi đề thi Đại học thường có một vài câu về nghiệm của phương trình (PT), bất phương trình (BPT), hệ phương trình; tìm giá trị lớn nhất và nhỏ nhất của hàm số, chứng minh bất đẳng thức (BĐT), ... mà công cụ hữu hiệu để giải chúng là sử dụng tính đơn điệu của hàm số (HS). Nhằm giúp các bạn học sinh làm tốt phần này, bài viết xin giới thiệu một số dạng toán trên và phương pháp giải chúng.

## I. Kiến thức cần nhớ

Kí hiệu $K$ là một khoảng hoặc một đoạn hoặc nửa khoảng.

**Định lí.** Giả sử hàm số $y = f(x)$ có đạo hàm trên $K$. Khi đó:

- $f'(x) \ge 0, \forall x \in K$ và $f'(x) = 0$ chỉ tại một số hữu hạn điểm của $K \Rightarrow f(x)$ đồng biến trên $K$.
- $f'(x) \le 0, \forall x \in K$ và $f'(x) = 0$ chỉ tại một số hữu hạn điểm của $K \Rightarrow f(x)$ nghịch biến trên $K$.

## II. Một số dạng toán liên quan

### 1. Tìm điều kiện của tham số để hàm số đồng biến hoặc nghịch biến trên một miền cho trước

Để giải bài toán tìm điều kiện của tham số $m$ để hàm số $y = f(x)$ đồng biến hoặc nghịch biến trên một miền $D$ nào đó, ta thường làm như sau:

- Tính $f'(x)$.
- Áp dụng định lí về điều kiện đủ để HS đơn điệu.
- Biến đổi BPT $f'(x) \ge 0$ (hoặc $f'(x) \le 0$) về dạng $g(x) \ge h(m)$ hoặc $g(x) \le h(m)$.
- Lập bảng biến thiên của HS $g(x)$.
- Tìm $\max\limits_D g(x)$; $\min\limits_D g(x)$.
- Từ bảng biến thiên suy ra kết quả bài toán.

**Thí dụ 1.** *Cho hàm số $y = -\dfrac{1}{3}x^3 + mx^2 + (m - 2)x - \dfrac{1}{3}$ ($m$ là tham số thực). Tìm $m$ để:*
a) *Hàm số đồng biến trên khoảng $(1; 3)$.*
b) *Hàm số đồng biến trên một đoạn có độ dài không nhỏ hơn $4$.*

**Lời giải.** Ta có $y' = -x^2 + 2mx + m - 2$.

a) HS đồng biến trên $(1; 3)$

$$\Leftrightarrow y' = -x^2 + 2mx + m - 2 \ge 0, \; \forall x \in (1; 3) \Leftrightarrow (2x + 1)m \ge x^2 + 2, \; \forall x \in (1; 3) \Leftrightarrow m \ge \frac{x^2 + 2}{2x + 1}, \; \forall x \in (1; 3).$$

Xét HS $g(x) = \dfrac{x^2 + 2}{2x + 1}$ trên $[1; 3]$. Ta có $g'(x) = \dfrac{2x^2 + 2x - 4}{(2x + 1)^2} > 0, \; \forall x \in (1; 3)$. Mặt khác, dễ thấy $g(x)$ liên tục trên $[1; 3]$. Do đó $g(x)$ đồng biến trên $[1; 3]$.

Vậy $m \ge g(x), \; \forall x \in (1; 3) \Leftrightarrow m \ge \max\limits_{[1; 3]} g(x) = g(3) = \dfrac{11}{7}$.

b) Tam thức $y'$ có biệt thức $\Delta' = m^2 + m - 2$.

- Nếu $\Delta' \le 0$ thì $y' \le 0, \; \forall x \in \mathbb{R}$, HS luôn nghịch biến trên $\mathbb{R}$ (loại trường hợp này).
- Nếu $\Delta' > 0 \Leftrightarrow m < -2$ hoặc $m > 1$ thì $y' \ge 0 \Leftrightarrow x_1 \le x \le x_2$, HS đồng biến trên $[x_1; x_2]$. Để HS đồng biến trên đoạn có độ dài không nhỏ hơn $4$ thì

$$|x_1 - x_2| \ge 4 \Leftrightarrow (x_1 - x_2)^2 \ge 16 \Leftrightarrow (x_1 + x_2)^2 - 4x_1 x_2 \ge 16. \tag{1}$$

Theo định lí Viète, ta có $x_1 + x_2 = 2m$; $x_1 x_2 = 2 - m$. Thay vào (1) và rút gọn, ta được

$$m^2 + m - 6 \ge 0 \Leftrightarrow m \le -3 \text{ hoặc } m \ge 2 \quad (\text{thỏa mãn ĐK}). \;\square$$

*Lưu ý:*
- Cho HS $y = f(x)$ liên tục trên tập $D$. Khi đó BPT $f(x) \le m$ nghiệm đúng với mọi $x \in D \Leftrightarrow \max\limits_D f(x) \le m$; BPT $f(x) \ge m$ nghiệm đúng với mọi $x \in D \Leftrightarrow \min\limits_D f(x) \ge m$.
- Khi gặp bài toán tìm điều kiện của tham số để HS $y = ax^3 + bx^2 + cx + d$ ($a < 0$) đồng biến trên một đoạn có độ dài lớn hơn hoặc bằng $k$ (không nhỏ hơn $k$) ta thường làm như sau: Tính $y'$; khi đó yêu cầu của bài toán tương đương với PT $y' = 0$ có hai nghiệm phân biệt $x_1, x_2$ ($\Delta > 0$) thỏa mãn $|x_1 - x_2| \ge k \Leftrightarrow (x_1 - x_2)^2 \ge k^2 \Leftrightarrow (x_1 + x_2)^2 - 4x_1 x_2 \ge k^2$. Sử dụng định lí Viète suy ra kết quả.

**Thí dụ 2.** *Tìm $m$ để hàm số $y = -x^3 + 3x^2 + mx + 4$ nghịch biến trên khoảng $(0; +\infty)$.*

**Lời giải.** Ta có $y' = -3x^2 + 6x + m$.

HS nghịch biến trên $(0; +\infty) \Leftrightarrow y' = -3x^2 + 6x + m \le 0, \; \forall x \in (0; +\infty) \Leftrightarrow m \le 3x^2 - 6x, \; \forall x \in (0; +\infty)$.

Xét HS $g(x) = 3x^2 - 6x$ trên $(0; +\infty)$. Ta có $g'(x) = 6x - 6$; $g'(x) = 0 \Leftrightarrow x = 1$.

Bảng biến thiên:

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $0$ | $\searrow$ | $-3$ | $\nearrow$ | $+\infty$ |

Từ bảng biến thiên, ta có $m \le g(x), \; \forall x \in (0; +\infty) \Leftrightarrow m \le \min\limits_{(0; +\infty)} g(x) = g(1) = -3$. $\square$

**Thí dụ 3.** *Tìm $m$ để hàm số $y = \dfrac{mx - 4}{m - x}$ nghịch biến trên khoảng $(-3; 1)$.*

**Lời giải.** Ta có $y' = \dfrac{m^2 - 4}{(m - x)^2}$.

HS nghịch biến trên khoảng $(-3; 1)$

$$\Leftrightarrow y' < 0, \; \forall x \in (-3; 1) \Leftrightarrow \begin{cases} m^2 - 4 < 0 \\ m \notin (-3; 1) \end{cases} \Leftrightarrow \begin{cases} -2 < m < 2 \\ m \le -3 \text{ hoặc } m \ge 1 \end{cases} \Leftrightarrow 1 \le m < 2. \;\square$$

*Lưu ý:* Cho HS $y = \dfrac{ax + b}{cx + d}$ ($c \ne 0; ad - bc \ne 0$). Ta có $y' = \dfrac{ad - bc}{(cx + d)^2}$.
- HS đồng biến trên $(\alpha; \beta) \Leftrightarrow y' > 0, \forall x \in (\alpha; \beta) \Leftrightarrow \begin{cases} ad - bc > 0 \\ -\dfrac{d}{c} \notin (\alpha; \beta) \end{cases} \Leftrightarrow \begin{cases} ad - bc > 0 \\ -\dfrac{d}{c} \le \alpha \text{ hoặc } -\dfrac{d}{c} \ge \beta. \end{cases}$
- HS nghịch biến trên $(\alpha; \beta) \Leftrightarrow y' < 0, \forall x \in (\alpha; \beta) \Leftrightarrow \begin{cases} ad - bc < 0 \\ -\dfrac{d}{c} \notin (\alpha; \beta) \end{cases} \Leftrightarrow \begin{cases} ad - bc < 0 \\ -\dfrac{d}{c} \le \alpha \text{ hoặc } -\dfrac{d}{c} \ge \beta. \end{cases}$

### 2. Sử dụng tính đơn điệu của hàm số để giải phương trình, bất phương trình và hệ phương trình

a) Đối với các bài toán về nghiệm của PT, BPT mà tham số độc lập với ẩn hoặc biến đổi PT, BPT, đặt ẩn phụ để được điều đó thì ta có thể sử dụng tính đơn điệu của HS để giải. Lược đồ chung của phương pháp này như sau:
- Biến đổi PT (BPT) đã cho về một trong các dạng $f(x) = g(m)$; $f(x) \ge g(m)$; $f(x) \le g(m)$.
- Tìm tập xác định $D$ của HS $f(x)$.
- Lập bảng biến thiên của HS $f(x)$.
- Tìm $\max\limits_{x \in D} f(x)$; $\min\limits_{x \in D} f(x)$.
- Từ bảng biến thiên, suy ra kết quả bài toán.

**Thí dụ 4.** *Tìm $m$ để phương trình $\sqrt[4]{x^2 + 1} - \sqrt{x} = m$ có nghiệm thực.*

**Lời giải.** ĐK: $x \ge 0$. Xét HS $f(x) = \sqrt[4]{x^2 + 1} - \sqrt{x}$ trên $[0; +\infty)$, ta có:

$$f'(x) = \frac{x}{2\sqrt[4]{(x^2 + 1)^3}} - \frac{1}{2\sqrt{x}} < 0, \; \forall x > 0.$$

$$\lim_{x \to +\infty} f(x) = \lim_{x \to +\infty} \left(\sqrt[4]{x^2 + 1} - \sqrt{x}\right) = \lim_{x \to +\infty} \frac{1}{(\sqrt[4]{x^2 + 1} + \sqrt{x})(\sqrt{x^2 + 1} + x)} = 0.$$

Bảng biến thiên:

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $-$ | |
| $f(x)$ | $1$ | $\searrow$ | $0$ |

Theo bảng biến thiên, PT $f(x) = m$ có nghiệm thực trên $[0; +\infty) \Leftrightarrow 0 < m \le 1$. $\square$

*Lưu ý:* Cho hàm số $y = f(x)$ liên tục trên tập $D$. Khi đó: Phương trình $f(x) = m$ có nghiệm $x \in D \Leftrightarrow \min\limits_D f(x) \le m \le \max\limits_D f(x)$.

**Thí dụ 5.** *Tìm $m$ để bất phương trình $m(\sqrt{x^2 - 2x + 2} + 1) + x(2 - x) \le 0$ có nghiệm $x \in [0; 1 + \sqrt{3}]$.*

**Lời giải.** Đặt $t = \sqrt{x^2 - 2x + 2}$. Ta có $t' = \dfrac{x - 1}{\sqrt{x^2 - 2x + 2}}$; $t' = 0 \Leftrightarrow x = 1$.

Bảng biến thiên:

| $x$ | $0$ | | $1$ | | $1 + \sqrt{3}$ |
|---|---|---|---|---|---|
| $t'$ | | $-$ | $0$ | $+$ | |
| $t$ | $\sqrt{2}$ | $\searrow$ | $1$ | $\nearrow$ | $2$ |

Do đó $1 \le t \le 2$. Suy ra $t^2 = x^2 - 2x + 2 \Rightarrow x(2 - x) = -(t^2 - 2)$. Khi đó BPT đã cho trở thành

$$m(t + 1) - (t^2 - 2) \le 0 \Leftrightarrow m \le \frac{t^2 - 2}{t + 1}. \tag{2}$$

Xét HS $f(t) = \dfrac{t^2 - 2}{t + 1}$ trên $[1; 2]$. Ta có $f'(t) = \dfrac{(t + 1)^2 + 1}{(t + 1)^2} > 0, \; \forall t \in [1; 2] \Rightarrow f(t)$ đồng biến trên $[1; 2]$.

BPT đã cho có nghiệm $x \in [0; 1 + \sqrt{3}] \Leftrightarrow$ BPT (2) có nghiệm $t \in [1; 2] \Leftrightarrow m \le \max\limits_{[1; 2]} f(t) = f(2) = \dfrac{2}{3}$. $\square$

*Lưu ý:*
- Trong bài toán giải và biện luận PT (BPT) có chứa tham số, khi đặt ẩn phụ $t = g(x)$ thì ta phải tìm điều kiện của ẩn phụ đó bằng cách tìm tập giá trị của HS $g(x)$.
- Cho HS $y = f(x)$ liên tục trên tập $D$. Khi đó: BPT $f(x) \ge m$ có nghiệm $x \in D \Leftrightarrow \max\limits_D f(x) \ge m$; BPT $f(x) \le m$ có nghiệm $x \in D \Leftrightarrow \min\limits_D f(x) \le m$.

b) Khi gặp hệ PT dạng $\begin{cases} f(x) = f(y) \\ g(x, y) = 0 \end{cases}$ ta có thể tìm lời giải theo hai hướng sau:
- *Hướng 1.* Biến đổi PT thứ nhất về dạng $f(x) - f(y) = 0$, sau đó tìm cách đưa về PT tích.
- *Hướng 2.* Xét hàm số $z = f(t)$ (thường là hàm số liên tục trên tập xác định của nó). Nếu hàm số $z = f(t)$ đơn điệu thì từ PT thứ nhất ta suy ra $x = y$. Lúc đó bài toán quy về giải hoặc biện luận PT thứ hai theo ẩn $x$. Nếu hàm số $z = f(t)$ có một cực trị tại $t = t_0$ thì nó thay đổi chiều biến thiên một lần khi qua $t_0$. Từ PT thứ nhất suy ra $x = y$ hoặc $x, y$ nằm về hai phía của $t_0$.

**Thí dụ 6.** *(Khối A - 2013)* *Giải hệ phương trình*

$$\begin{cases} \sqrt{x + 1} + \sqrt[4]{x - 1} - \sqrt{y^4 + 2} = y \\ x^2 + 2x(y - 1) + y^2 - 6y + 1 = 0. \end{cases}$$

**Lời giải.** ĐK: $x \ge 1$. PT thứ hai của hệ tương đương với

$$(x + y - 1)^2 = 4y \Rightarrow y \ge 0. \tag{3}$$

Với ĐK (3), PT thứ nhất của hệ tương đương với

$$\sqrt{x + 1} + \sqrt[4]{x - 1} = \sqrt{(y^4 + 1) + 1} + \sqrt[4]{(y^4 + 1) - 1}. \tag{4}$$

Xét HS $f(t) = \sqrt{t + 1} + \sqrt[4]{t - 1}$ trên $[1; +\infty)$, ta có:

$$f'(t) = \frac{1}{2\sqrt{t + 1}} + \frac{1}{4\sqrt[4]{(t - 1)^3}} > 0, \; \forall t > 1 \Rightarrow f(t) \text{ đồng biến trên } [1; +\infty).$$

Từ (4) ta có $f(x) = f(y^4 + 1) \Leftrightarrow x = y^4 + 1$. Thay vào (3), ta được

$$(y^4 + y)^2 = 4y \Leftrightarrow y(y^7 + 2y^4 + y - 4) = 0.$$

- Với $y = 0$, ta có $x = 1$.
- Với $y^7 + 2y^4 + y = 4$ $(5)$, xét HS $g(y) = y^7 + 2y^4 + y$ trên $[0; +\infty)$, ta có $g'(y) = 7y^6 + 8y^3 + 1 > 0, \; \forall y \ge 0 \Rightarrow g(y)$ đồng biến trên $[0; +\infty)$. Mặt khác, $g(1) = 4$ nên PT(5) có nghiệm duy nhất $y = 1 \Rightarrow x = 2$.

Vậy HPT đã cho có hai nghiệm $(x; y)$ là $(1; 0)$ và $(2; 1)$.

*Lưu ý:* Cho HS $y = f(x)$ đơn điệu và liên tục trên tập $D$. Khi đó:
- Nếu PT $f(x) = m$ ($m$ là hằng số) có nghiệm trên $D$ thì PT đó có nghiệm duy nhất trên $D$.
- $f(u) = f(v) \Leftrightarrow u = v, \; \forall u, v \in D$.

### 3. Sử dụng tính đơn điệu của hàm số để chứng minh bất đẳng thức

Để sử dụng phương pháp này, điều quan trọng là tương ứng với mỗi BĐT cần chứng minh, ta cần xây dựng một HS, rồi nghiên cứu tính đơn điệu của nó trên các đoạn thích hợp.

**Thí dụ 7.** *Cho các số thực dương $x, y, z$ thỏa mãn điều kiện $x + y + z \le \dfrac{3}{2}$. Chứng minh rằng:*

$$\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx} + x + y + z \ge \frac{27}{2}.$$

**Lời giải.** Gọi $P$ là vế trái của BĐT cần chứng minh. Áp dụng BĐT Cauchy, ta có

$$P \ge \frac{3}{\sqrt[3]{(xyz)^2}} + 3\sqrt[3]{xyz}.$$

Đặt $t = \sqrt[3]{xyz}$, ta có: $0 < t \le \dfrac{x + y + z}{3} \le \dfrac{1}{2} \Rightarrow t \in \left(0; \dfrac{1}{2}\right]$ và $P \ge \dfrac{3}{t^2} + 3t$.

Xét HS $f(t) = \dfrac{3}{t^2} + 3t, \; \forall t \in \left(0; \dfrac{1}{2}\right]$. Ta có

$$f'(t) = 3 - \frac{6}{t^3} \le 3 - 6 \cdot 2^3 < 0, \; \forall t \in \left(0; \frac{1}{2}\right].$$

Suy ra $f(t)$ nghịch biến trên $\left(0; \dfrac{1}{2}\right]$. Do đó, với mọi $t \in \left(0; \dfrac{1}{2}\right]$ ta có:

$$f(t) = \frac{3}{t^2} + 3t \ge f\left(\frac{1}{2}\right) = \frac{27}{2}.$$

Do đó $P \ge \dfrac{27}{2}$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{1}{2}$. $\square$

## Bài tập

1. *(Khối A - 2013)* Tìm $m$ để hàm số $y = -x^3 + 3x^2 + 3mx - 1$ nghịch biến trên khoảng $(0; +\infty)$.
2. Tìm $m$ để phương trình sau có nghiệm: $m(\sqrt{x - 2} + 2\sqrt[4]{x^2 - 4}) - \sqrt{x + 2} = 2\sqrt[4]{x^2 - 4}$.
3. Tìm $m$ để bất phương trình sau có nghiệm với mọi $x$: $m\sqrt{2x^2 + 9} < x + m$.
4. *(Khối A - 2010)* Giải hệ phương trình

$$\begin{cases} (4x^2 + 1)x + (y - 3)\sqrt{5 - 2y} = 0 \\ 4x^2 + y^2 + 2\sqrt{3 - 4x} = 7. \end{cases}$$

5. Cho ba số thực dương $a, b, c$ thỏa mãn điều kiện $a^3 + b^3 = c^3$. Chứng minh rằng: $a^2 + b^2 - c^2 > 6(c - a)(c - b)$.
6. *(Khối A - 2011)* Cho $x, y, z$ là ba số thực thuộc đoạn $[1; 4]$ và $x \ge y, x \ge z$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{x}{2x + 3y} + \frac{y}{y + z} + \frac{z}{z + x}.$$
