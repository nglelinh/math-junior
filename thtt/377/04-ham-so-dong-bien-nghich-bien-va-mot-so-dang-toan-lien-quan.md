---
layout: thtt_article
title: "Hàm số đồng biến, nghịch biến và một số dạng toán liên quan"
slug: "04-ham-so-dong-bien-nghich-bien-va-mot-so-dang-toan-lien-quan"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 377
month: "11"
year: 2008
magazine_pages: "6–8, 11"
pages: "6–8, 11"
lang: vi
permalink: /thtt/377/04-ham-so-dong-bien-nghich-bien-va-mot-so-dang-toan-lien-quan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/photos/banner-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Đồng biến, nghịch biến là các khái niệm cơ bản nhất của hàm số (HS). Sử dụng khảo sát sự biến thiên của HS, giúp chúng ta giải quyết được một lớp rất rộng các bài toán (Các bạn có thể xem thêm các bài trong cùng chuyên mục trên các số báo 359 (5/2007) hoặc 361 (7/2007)). Sau đây là một số vấn đề và dạng toán thường gặp trong chương trình phổ thông.*

## I. Lí thuyết

- Hàm số $y = y(x)$ đồng biến trong khoảng $(a ; b)$ khi và chỉ khi $y'(x) \ge 0$, $\forall x \in (a ; b)$, và tập hợp các giá trị $x$ trong khoảng $(a ; b)$ thoả mãn $y'(x) = 0$ là hữu hạn.
- Nếu hàm số $y = y(x)$ xác định trên $\mathbb{R}$, $y'(x) \ge 0$, $\forall x \in \mathbb{R}$ và tập hợp các giá trị $x$ trong mỗi khoảng $(a ; b)$ thoả mãn $y'(x) = 0$ là hữu hạn thì hàm số đồng biến trên $\mathbb{R}$.

Đối với HS nghịch biến, ta cũng có các mệnh đề tương tự.

## II. Các dạng toán có liên quan

### 1. Tìm điều kiện để hàm số đồng biến, nghịch biến trong một khoảng cho trước

#### Thí dụ 1

*Cho hàm số*
$$y = \frac{1}{3}x^3 - \frac{1}{2}(2m + 1)x^2 + (3m + 2)x - 5m + 2.$$
*a) Tìm $m$ để hàm số nghịch biến trong khoảng $(0 ; 1)$.*
*b) Tìm $m$ để hàm số nghịch biến trong một khoảng có độ dài lớn hơn $1$.*

**Lời giải.**

a) Ta có $y' = x^2 - (2m + 1)x + 3m + 2$. HS nghịch biến trong khoảng $(0 ; 1)$ khi và chỉ khi
$$y' = f(x) = x^2 - (2m + 1)x + 3m + 2 \le 0, \quad \forall x \in (0 ; 1).$$

Điều đó xảy ra khi và chỉ khi phương trình (PT) $f(x) = 0$ có hai nghiệm $x_1, x_2$ thoả mãn $x_1 \le 0 < 1 \le x_2$:
$$\Leftrightarrow \begin{cases} x_1 x_2 \le 0 \\ (1 - x_1)(1 - x_2) \le 0 \end{cases} \Leftrightarrow \begin{cases} 3m + 2 \le 0 \\ m + 2 \le 0 \end{cases} \Leftrightarrow m \le -2.$$

b) Tam thức $y' = f(x)$ có biệt thức $\Delta = 4m^2 - 8m - 7$.

Nếu $\Delta \le 0$ thì $y' \ge 0$, $\forall x \in \mathbb{R}$, HS luôn đồng biến, không thoả mãn.

Nếu $\Delta > 0$ thì $y' \le 0 \Leftrightarrow x_1 \le x \le x_2$, HS nghịch biến trong khoảng $(x_1 ; x_2)$. Để HS nghịch biến trong khoảng có độ dài lớn hơn $1$ thì
$$|x_1 - x_2| > 1 \Leftrightarrow (x_1 - x_2)^2 > 1 \Leftrightarrow (x_1 + x_2)^2 - 4x_1 x_2 > 1. \qquad (1)$$

Theo định lí Viète, ta có $x_1 + x_2 = 2m + 1$; $x_1 x_2 = 3m + 2$. Thay vào $(1)$, tìm được $m < 1 - \sqrt{3}$ hoặc $m > 1 + \sqrt{3}$. $\square$

**Lưu ý.** Nếu $a > 0$ thì tam thức bậc hai
$$f(x) = ax^2 + bx + c \le 0, \quad \forall x \in (\alpha ; \beta) \Leftrightarrow \begin{cases} f(\alpha) \le 0 \\ f(\beta) \le 0. \end{cases}$$

- **Bài toán.** Cho hàm số $y = ax^3 + bx^2 + cx + d$ ($a > 0$). Tìm điều kiện để HS nghịch biến trong một khoảng có độ dài lớn hơn $k$.
- **Cách giải.** Tính $y'$; điều kiện của bài toán được thoả mãn khi PT $y' = 0$ có hai nghiệm $x_1, x_2$ phân biệt ($\Delta > 0$) sao cho
$$|x_1 - x_2| > k \Leftrightarrow (x_1 - x_2)^2 > k^2 \Leftrightarrow (x_1 + x_2)^2 - 4x_1 x_2 > k^2;$$
sử dụng định lí Viète suy ra kết quả.

#### Thí dụ 2

*Tìm $m$ để hàm số*
$$y = \frac{1}{3}x^3 - (3m - 1)x^2 + (m + 3)x + 4m - 3$$
*đồng biến trong khoảng $(1 ; +\infty)$.*

**Lời giải.** Ta có $y' = x^2 - 2(3m - 1)x + m + 3$. HS đồng biến trong khoảng $(1 ; +\infty)$ khi và chỉ khi
$$y' = f(x) = x^2 - 2(3m - 1)x + m + 3 \ge 0, \quad \forall x \in (1 ; +\infty).$$

Điều kiện đề ra được thoả mãn trong hai trường hợp sau:

1) $\Delta' \le 0$ (vì khi đó $y' \ge 0$, $\forall x \in \mathbb{R}$, HS đồng biến trên $\mathbb{R}$). Ta có
$$\Delta' \le 0 \Leftrightarrow 9m^2 - 7m - 2 \le 0 \Leftrightarrow -\frac{2}{9} \le m \le 1.$$

2) PT $y' = f(x) = 0$ có hai nghiệm phân biệt thoả mãn $x_1 < x_2 \le 1$. Khi đó
$$\begin{cases} \Delta' > 0 \\ af(1) \ge 0 \\ \dfrac{S}{2} < 1 \end{cases} \Leftrightarrow \begin{cases} 9m^2 - 7m - 2 > 0 \\ -5m + 6 \ge 0 \\ 3m - 1 < 1 \end{cases} \Leftrightarrow m < -\frac{2}{9}.$$

Hợp kết quả hai trường hợp, ta được $m \le 1$. $\square$

**Lưu ý.** Giả sử $a$ là một số thực dương thì HS $y = ax^2 + bx + c \ge 0$, $\forall x \in (\alpha ; \beta)$ trong hai trường hợp sau:
1) $\Delta \le 0$.
2) PT $y' = 0$ (tức $ax^2 + bx + c = 0$) có hai nghiệm phân biệt thoả mãn $(\alpha ; \beta) \cap (x_1 ; x_2) = \varnothing$.

#### Thí dụ 3

*Cho hàm số*
$$y = \frac{x^2 - (3m + 1)x + 5m - 1}{x - m}.$$
*Tìm $m$ để hàm số đồng biến trong khoảng $(0 ; 1)$.*

**Lời giải.** Điều kiện xác định $x \ne m$. HS xác định trong khoảng $(0 ; 1)$ khi $m \le 0$ hoặc $m \ge 1$. $\qquad (1)$

Ta có
$$y' = \frac{x^2 - 2mx + 3m^2 - 4m + 1}{(x - m)^2}.$$

HS đồng biến trong khoảng $(0 ; 1)$ khi và chỉ khi $y' \ge 0$ hay
$$f(x) = x^2 - 2mx + 3m^2 - 4m + 1 \ge 0, \quad \forall x \in (0 ; 1).$$

Vì $f(x)$ là một tam thức bậc hai có $\dfrac{S}{2} = m \notin (0 ; 1)$ nên HS đồng biến trong khoảng $(0 ; 1)$ khi và chỉ khi
$$f(x) \ge 0, \forall x \in (0 ; 1) \Leftrightarrow \begin{cases} f(0) \ge 0 \\ f(1) \ge 0 \end{cases} \Leftrightarrow \begin{cases} 3m^2 - 4m + 1 \ge 0 \\ 3m^2 - 6m + 2 \ge 0 \end{cases}$$
(kết hợp với $m \le 0$ hoặc $m \ge 1$ và điều kiện tương ứng, từ $f(0) = 3m^2 - 4m + 1 \ge 0$, $f(1) = 3m^2 - 6m + 2 \ge 0$ ta suy ra với $m \le 0$ luôn thỏa mãn, còn với $m \ge 1$ thì $3m^2 - 6m + 2 \ge 0$ cho $m \ge 1 + \frac{\sqrt{3}}{3}$). Trên báo gốc ghi:
$$\Leftrightarrow \begin{cases} -4m + 1 \ge 0 \\ 3m^2 - 6m + 2 \ge 0 \end{cases} \Leftrightarrow m \le \frac{1}{4}. \qquad (2)$$
Kết hợp $(1)$ và $(2)$, ta được $m \le 0$. $\square$

**Lưu ý.**
- Khi nói một HS đồng biến hoặc nghịch biến trong khoảng nào đó thì trước hết, nó phải xác định trong khoảng đó.
- Nếu $f(x) = ax^2 + bx + c$ ($a > 0$) và $\dfrac{S}{2} = -\dfrac{b}{2a} \notin (\alpha ; \beta)$ thì
$$f(x) \ge 0, \forall x \in (\alpha ; \beta) \Leftrightarrow \begin{cases} f(\alpha) \ge 0 \\ f(\beta) \ge 0 \end{cases}, \qquad f(x) \le 0, \forall x \in (\alpha ; \beta) \Leftrightarrow \begin{cases} f(\alpha) \le 0 \\ f(\beta) \le 0. \end{cases}$$

### 2. Sử dụng tính đồng biến, nghịch biến của hàm số để giải phương trình, bất phương trình

#### Thí dụ 4

*Giải phương trình*
$$\log_3 \frac{x^2 + x + 1}{2x^2 - 2x + 3} = x^2 - 3x + 2.$$

**Lời giải.** Đặt $u = x^2 + x + 1$; $v = 2x^2 - 2x + 3$ ($u > 0, v > 0$) suy ra $v - u = x^2 - 3x + 2$.

PT đã cho tương đương với
$$\log_3 \frac{u}{v} = v - u \Leftrightarrow \log_3 u - \log_3 v = v - u \Leftrightarrow \log_3 u + u = \log_3 v + v. \qquad (1)$$

Xét HS $f(t) = \log_3 t + t$, có $f'(t) = \dfrac{1}{t\ln 3} + 1 > 0$, $\forall t > 0$ nên HS đồng biến khi $t > 0$.

Từ $(1)$ có $f(u) = f(v)$, suy ra $u = v$ hay $v - u = 0$, tức là $x^2 - 3x + 2 = 0$.

PT có nghiệm $x = 1$, $x = 2$. $\square$

**Lưu ý.**
- Với phương trình dạng $\log_a \dfrac{u}{v} = v - u$ với $u, v$ dương và $a > 1$, ta thường biến đổi $\log_a u - \log_a v = v - u \Leftrightarrow \log_a u + u = \log_a v + v$. Vì HS $f(t) = \log_a t + t$ đồng biến khi $t > 0$, suy ra $v = u$.
- Với các điều kiện trên, ta có BPT $\log_a \dfrac{u}{v} < v - u \Leftrightarrow f(u) < f(v) \Leftrightarrow u < v$.

#### Thí dụ 5

*Giải bất phương trình*
$$\log_5(3 + \sqrt{x}) > \log_4 x.$$

**Lời giải.** ĐK $x > 0$. Đặt $t = \log_4 x \Leftrightarrow x = 4^t$, BPT trở thành
$$\log_5(3 + 2^t) > t \Leftrightarrow 3 + 2^t > 5^t \Leftrightarrow \frac{3}{5^t} + \left(\frac{2}{5}\right)^t > 1.$$

HS $f(t) = \dfrac{3}{5^t} + \left(\dfrac{2}{5}\right)^t$ nghịch biến trên $\mathbb{R}$ và $f(1) = 1$.

BPT trở thành $f(t) > f(1) \Leftrightarrow t < 1$, ta được $\log_4 x < 1 \Leftrightarrow 0 < x < 4$. $\square$

**Lưu ý.**
- Với BPT dạng $\log_a u < \log_b v$, ta thường giải như sau: Đặt $t = \log_a u$ (hoặc $t = \log_b v$); đưa về BPT mũ; sử dụng chiều biến thiên của HS để suy ra nghiệm.
- Với PT dạng $\log_a u = \log_b v$, ta thường giải như sau: Đặt $t = \log_a u = \log_b v \Rightarrow \begin{cases} u = a^t \\ v = b^t \end{cases}$; sử dụng phương pháp thế để đưa về một PT mũ; tìm $t$ (thông thường PT có nghiệm $t$ duy nhất); suy ra $x$.

### 3. Sử dụng tính đồng biến, nghịch biến của hàm số để chứng minh bất đẳng thức

#### Thí dụ 6

*Chứng minh rằng với $x$ dương, ta có bất đẳng thức* $e^x > 1 + x + \dfrac{x^2}{2}$.

**Lời giải.** BĐT phải chứng minh tương đương với $x > \ln\left(1 + x + \dfrac{x^2}{2}\right)$.

Xét HS $f(x) = x - \ln\left(1 + x + \dfrac{x^2}{2}\right)$, có
$$f'(x) = 1 - \frac{1 + x}{1 + x + \dfrac{x^2}{2}} = \frac{x^2}{2 + 2x + x^2} > 0.$$

HS đồng biến trên $\mathbb{R}$. Do đó với $x > 0$, ta có $f(x) > f(0) = 0 \Rightarrow x > \ln\left(1 + x + \dfrac{x^2}{2}\right)$. $\square$

**Lưu ý.** Với $x$ dương và $n \in \mathbb{N}^*$, ta có bất đẳng thức tổng quát sau:
$$e^x > 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!}, \quad \text{hay} \quad \ln\left(1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!}\right) < x.$$
Cách chứng minh tương tự thí dụ 6. $\square$

#### Thí dụ 7

*Chứng minh rằng với $x \in \left(0 ; \dfrac{\pi}{2}\right)$, ta có $\sin x + \tan x > 2x$.*

**Lời giải.** Xét HS $f(x) = \sin x + \tan x - 2x$, để ý rằng với $x \in \left(0 ; \dfrac{\pi}{2}\right)$ thì $0 < \cos x < 1$, suy ra $\cos x > \cos^2 x$, nên
$$f'(x) = \cos x + \frac{1}{\cos^2 x} - 2 > \cos^2 x + \frac{1}{\cos^2 x} - 2 = \left(\cos x - \frac{1}{\cos x}\right)^2 > 0, \quad \forall x \in \left(0 ; \frac{\pi}{2}\right).$$

HS đồng biến trong khoảng $x \in \left(0 ; \dfrac{\pi}{2}\right)$ và liên tục trong $\left[0 ; \dfrac{\pi}{2}\right)$ nên với $x \in \left(0 ; \dfrac{\pi}{2}\right)$ có $f(x) > f(0) = 0$, suy ra $\sin x + \tan x > 2x$. $\square$

**Lưu ý.** Cũng chứng minh tương tự như trên, với $x \in \left(0 ; \dfrac{\pi}{2}\right)$, ta có $2\sin x + \tan x > 3x$.

## Bài tập

1. Giải phương trình, bất phương trình:
   a) $\log_2 \sin x = 2\log_3 \tan x$;
   b) $\log_2 \dfrac{x^2 + 3x + 5}{2x^2 + 2x + 3} < x^2 - x - 2$.

2. Chứng minh các bất đẳng thức sau:
   a) $x - \dfrac{x^3}{6} < \sin x < x$, $\forall x > 0$;
   b) $\cos x + e^x \ge 2 + x - \dfrac{x^2}{2}$, $\forall x \in \mathbb{R}$;
   c) $\left(2^a + \dfrac{1}{2^a}\right)^b \le \left(2^b + \dfrac{1}{2^b}\right)^a$, $a \ge b > 0$.
