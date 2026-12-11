---
layout: thtt_article
title: "Định lí Lagrange và các ứng dụng"
slug: "05-dinh-li-lagrange-va-cac-ung-dung"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Ngô Thế Phiệt (Quảng Nam – Đà Nẵng)"
issue: 217
month: "7"
year: 1995
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/217/05-dinh-li-lagrange-va-cac-ung-dung/
---

Trong chương trình toán ở lớp 12 phổ thông có định lí Lagrange với rất nhiều ứng dụng. Tuy nhiên định lí đã bị các sách giáo khoa bỏ quên. Nhằm giúp các bạn trẻ một phương pháp giải toán hữu hiệu, chúng tôi giới thiệu định lí Lagrange và một số ứng dụng. Tuy nhiên cũng cần nêu ở đây định lí Rolle mà có bạn đã biết là một trường hợp đặc biệt của định lí Lagrange.

### I. Ý nghĩa hình học của định lí Lagrange

Cho một cung $AB$ nối hai điểm $A, B$ có tính chất:
- Cung liền từ $A$ đến $B$.
- Cung trơn (có tiếp tuyến) tại mọi điểm trên cung trừ tại $A, B$.

Thì tồn tại một điểm $M_0$ trên cung khác $A, B$ sao cho tiếp tuyến tại $M_0$ trên cung $AB$ song song với đoạn $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-08-lagrange.svg' | relative_url }}" alt="Ý nghĩa hình học của định lí Lagrange">
  <figcaption>Ý nghĩa hình học của định lí Lagrange</figcaption>
</figure>

### II. Phát biểu định lí Lagrange

Diễn tả tính chất hình học trên đây bằng "ngôn ngữ giải tích":

| Hình học | Giải tích |
| --- | --- |
| Cung $AB$ | Hàm số $y = f(x)$ xác định trên $[a, b]$ |
| Cung $AB$ liền | $f(x)$ liên tục trên $[a, b]$ |
| Trơn trên $(AB)$ | $f(x)$ có đạo hàm trên $(a, b)$ |
| Tiếp tuyến $MT$ song song $AB$ | $f'(c) = \dfrac{f(b) - f(a)}{b - a}$ |

**Định lí Lagrange.** Cho hàm số $y = f(x)$ xác định trên đoạn $[a, b]$ có tính chất sau đây: $f(x)$ liên tục trên $[a, b]$ và $f(x)$ có đạo hàm trên khoảng $(a, b)$, thì tồn tại $x_0 \in (a, b)$ sao cho:

$$f'(x_0) = \frac{f(b) - f(a)}{b - a}.$$

**Định lí Rolle.** Cho hàm số $f(x)$ xác định trên $[a, b]$, liên tục trên $[a, b]$, có đạo hàm trên $(a, b)$ và $f(a) = f(b)$, thì tồn tại $x_0 \in (a, b)$ sao cho $f'(x_0) = 0$.

---

### Ứng dụng 1: Chứng minh một hàm số là hàm hằng trên $[a, b]$

**Hệ quả.** Nếu hàm số $f(x)$ xác định và liên tục trên $[a, b]$, có $f'(x) = 0$ với mọi $x \in (a, b)$ thì theo định lí Lagrange, với mọi $x_1 \ne x_2$ thuộc $[a, b]$ tồn tại $x_0 \in (x_1, x_2)$ sao cho:

$$f'(x_0) = 0 = \frac{f(x_2) - f(x_1)}{x_2 - x_1}.$$

Suy ra $f(x_1) = f(x_2)$. Vậy $f(x) = C^{\text{te}}$ (hằng số) với mọi $x \in [a, b]$.

**Thí dụ 1.** Chứng minh rằng với mọi $x \in [-1, 1]$ ta đều có:

$$\arcsin x + \arccos x = \frac{\pi}{2}.$$

*(Đề số 77 câu IVa – Bộ đề thi tuyển sinh)*

**Bài giải.** Đặt $f(x) = \arcsin x + \arccos x$ có $D_f = [-1, 1]$ thì:

$$f'(x) = \frac{1}{\sqrt{1 - x^2}} - \frac{1}{\sqrt{1 - x^2}} = 0 \quad \forall x \in (-1, 1).$$

Vậy $f(x) = C^{\text{te}}$ với mọi $x \in [-1, 1]$. Vì $f(0) = \arcsin 0 + \arccos 0 = \dfrac{\pi}{2}$, vậy $f(x) = \dfrac{\pi}{2}$ với mọi $x \in [-1, 1]$.

---

### Ứng dụng 2: Phương trình

#### 1) Chứng minh một phương trình có nghiệm duy nhất

**Thí dụ 2.** Chứng minh phương trình:

$$2x\arctan x = \ln(1 + x^2)$$

có một nghiệm duy nhất $x = 0$.

**Bài giải.** Phương trình tương đương với $f(x) = 0$ với $f(x) = 2x\arctan x - \ln(1 + x^2)$ là hàm số xác định và liên tục trên $\mathbb{R}$, có đạo hàm:

$$f'(x) = 2\arctan x + \frac{2x}{1 + x^2} - \frac{2x}{1 + x^2} = 2\arctan x.$$

Ta nhận thấy $f(0) = 0$. Với mọi $x > 0$, theo định lí Lagrange tồn tại $0 < c < x$ sao cho:

$$f'(c) = \frac{f(x) - f(0)}{x - 0} \iff 2\arctan c = \frac{f(x)}{x}.$$

Vì $x > 0$ và $2\arctan c > 0$ nên $f(x) > 0$ với mọi $x > 0$. Chứng minh tương tự được $f(x) < 0$ với mọi $x < 0$.

Vậy phương trình chỉ có nghiệm duy nhất $x = 0$.

*Chú ý:* Các bạn có thể giải bài toán này nhờ tính chất đơn điệu của hàm số $f(x)$.

#### 2) Khẳng định một phương trình có nghiệm

**Thí dụ 3.** Cho $m > 0$ còn $a, b, c$ là $3$ số thực bất kì thỏa mãn điều kiện:

$$\frac{a}{m + 2} + \frac{b}{m + 1} + \frac{c}{m} = 0.$$

Chứng minh rằng khi đó phương trình $ax^2 + bx + c = 0$ có ít nhất một nghiệm thuộc khoảng $(0, 1)$.

*(Đề thi 105 câu III – Bộ đề thi tuyển sinh; giải bằng phương pháp khác đáp án)*

**Bài giải.** Đặt $F(x) = \dfrac{ax^{m+2}}{m+2} + \dfrac{bx^{m+1}}{m+1} + \dfrac{cx^m}{m}$ là hàm số liên tục trên đoạn $[0, 1]$ và có đạo hàm trên $(0, 1)$, và:

$$F(0) = F(1) = \frac{a}{m + 2} + \frac{b}{m + 1} + \frac{c}{m} = 0.$$

Nên theo định lí Rolle (trường hợp riêng của định lí Lagrange) tồn tại số $0 < x_0 < 1$ sao cho $F'(x_0) = 0$:

$$\iff ax_0^{m+1} + bx_0^m + cx_0^{m-1} = 0 \iff x_0^{m-1}(ax_0^2 + bx_0 + c) = 0.$$

Vì $0 < x_0 < 1$ nên điều này tương đương với $ax_0^2 + bx_0 + c = 0$ và bài toán đã được chứng minh.

---

### Ứng dụng 3: Chứng minh bất đẳng thức

**Thí dụ 4.** Chứng minh rằng nếu $0 < b < a$ thì:

$$\frac{a - b}{a} < \ln\frac{a}{b} < \frac{a - b}{b}.$$

*(Đề thi số 72 câu IVa – Bộ đề thi tuyển sinh)*

**Bài giải.** Đặt $f(x) = \ln x$ liên tục và có đạo hàm trên $\mathbb{R}^+ = (0, +\infty)$ là $f'(x) = \dfrac{1}{x}$. Vậy theo định lí Lagrange tồn tại $x_0$ với $b < x_0 < a$ sao cho:

$$f'(x_0) = \frac{f(a) - f(b)}{a - b} \iff \frac{1}{x_0} = \frac{\ln a - \ln b}{a - b} \iff \frac{a - b}{x_0} = \ln\frac{a}{b}.$$

Vì $b < x_0 < a$ nên $\dfrac{1}{a} < \dfrac{1}{x_0} < \dfrac{1}{b}$. Suy ra:

$$\frac{a - b}{a} < \ln\frac{a}{b} < \frac{a - b}{b}.$$

**Thí dụ 5.** Cho $a, b, c, d$ là $4$ số dương bất kì. Chứng minh:

$$\sqrt[3]{\frac{abc + abd + acd + bcd}{4}} \le \sqrt{\frac{ab + ac + ad + bc + bd + cd}{6}}.$$

Khi nào xảy ra đẳng thức? *(Vô địch Đức năm 70)*

**Bài giải.** Vì bất đẳng thức phải chứng minh là một bất đẳng thức đối xứng, nên vai trò của $a, b, c, d$ như nhau; không làm mất tính tổng quát ta có thể giả sử $a \le b \le c \le d$.

Xét hàm số $F(x) = (x - a)(x - b)(x - c)(x - d)$. Hàm $F(x)$ liên tục và có đạo hàm trên cả đường thẳng thực $\mathbb{R}$. Vì $F(a) = F(b) = F(c) = F(d) = 0$ và $F'(x)$ là một hàm bậc ba, nên theo định lí Rolle trên từng đoạn $[a, b], [b, c], [c, d]$ tồn tại $a \le y_1 \le b \le y_2 \le c \le y_3 \le d$ sao cho $F'(y_1) = F'(y_2) = F'(y_3) = 0$. Vậy:

$$F'(y) = 4(y - y_1)(y - y_2)(y - y_3).$$

Số hạng hằng của $F'(x)$ là $-4y_1 y_2 y_3$. Đó cũng là hệ số của số hạng chứa $x$ của $F(x)$ là $-(abc + abd + acd + bcd)$. Vậy:

$$y_1 y_2 y_3 = \frac{abc + abd + acd + bcd}{4} \qquad (1)$$

Số hạng chứa $x$ của $F'(x)$ có hệ số $4(y_1 y_2 + y_2 y_3 + y_3 y_1)$, cũng là hai lần hệ số của hạng tử chứa $x^2$ của $F(x)$ là $2(ab + ac + ad + bc + bd + cd)$. Vậy:

$$y_1 y_2 + y_2 y_3 + y_3 y_1 = \frac{ab + ac + ad + bc + bd + cd}{2} \qquad (2)$$

Theo bất đẳng thức Cauchy cho ba số dương $y_1 y_2, y_2 y_3, y_3 y_1$:

$$\frac{y_1 y_2 + y_2 y_3 + y_3 y_1}{3} \ge \sqrt[3]{(y_1 y_2 y_3)^2}.$$

Thay (1) và (2) vào bất đẳng thức vừa tìm được ta có ngay kết quả. Dấu đẳng thức xảy ra khi $a = b = c = d$.

---

### Bài tập tự giải

**Bài 1.** Chứng minh:

$$2\arctan x + \arcsin\frac{2x}{1 + x^2} = \begin{cases} \pi & \text{nếu } x \ge 1, \\ -\pi & \text{nếu } x \le -1. \end{cases}$$

*(Đề thi số 92 Bộ đề thi tuyển sinh)*

**Bài 2.** Cho phương trình bậc $n$:

$$a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0 = 0$$

trong đó $a_n \ne 0$, $a_{n-1}, \dots, a_1, a_0$ là các số thực thỏa mãn:

$$\frac{a_n}{n + 1} + \frac{a_{n-1}}{n} + \dots + \frac{a_1}{2} + a_0 = 0.$$

Chứng minh phương trình đã cho có ít nhất một nghiệm $x_0 \in (0, 1)$.

**Bài 3.** Chứng minh rằng với hai số $a, b$ bất kì:
a) $|\sin a - \sin b| \le |a - b|$.
b) $|\arctan a - \arctan b| \le |a - b|$.

*(Đề thi số 100 – Bộ đề thi tuyển sinh)*

**Bài 4.** Cho $n \in \mathbb{Z}^+$. Chứng minh:

$$\frac{1}{1 + (n + 1)^2} < \arctan\frac{1}{n^2 + n + 1} < \frac{1}{1 + n^2}.$$

**Bài 5.** Cho hàm số liên tục $f: [0, 1] \to [0, 1]$ có đạo hàm trên $(0, 1)$ thỏa mãn $f(0) = 0$ và $f(1) = 1$. Chứng minh rằng tồn tại $a, b \in (0, 1)$ sao cho $a \ne b$ và $f'(a)\cdot f'(b) = 1$.

*(Thi Olympic Toán New-York năm 76)*
