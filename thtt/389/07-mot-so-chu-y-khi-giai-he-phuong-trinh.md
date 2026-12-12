---
layout: thtt_article
title: "Một số chú ý khi giải hệ phương trình"
slug: "07-mot-so-chu-y-khi-giai-he-phuong-trinh"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Phạm Văn Hùng (GV Khối THPT chuyên ĐHKHTN, ĐHQG Hà Nội)"
issue: 389
month: "11"
year: 2009
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/389/07-mot-so-chu-y-khi-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong các kì thi tuyển sinh vào các trường Đại học và Cao đẳng chúng ta thường thấy có bài toán giải một hệ phương trình hoặc các bài toán giải phương trình (PT) mà để giải được nó ta phải dẫn về hệ phương trình. Vì vậy, để chuẩn bị tốt cho kì thi Đại học và Cao đẳng sắp tới, chúng ta cần ôn tập kĩ các bài toán thuộc loại này.

Trong bài báo này chúng ta quan tâm đến cách giải một số hệ *cơ bản* và *đơn giản*.

## I. HỆ ĐỐI XỨNG LOẠI MỘT

Một hệ hai PT hai ẩn $x$ và $y$ được gọi là *đối xứng loại một* nếu khi đổi vai trò $x$ cho $y$ thì các PT trong hệ được giữ nguyên.

Đối với hệ dạng này, thông thường chúng ta đưa hệ đã cho về hệ dạng cơ bản $\begin{cases} x + y = A \\ xy = B \end{cases}$ ($A, B$ là các số thực cho trước).

### Thí dụ 1

*Giải hệ phương trình*

$$\begin{cases} x^2 + xy + y^2 = 4 \\ x^4 + x^2y^2 + y^4 = 8. \end{cases}$$

**Lời giải.** Ta có $8 = (x^2 + y^2)^2 - (xy)^2 = (x^2 + y^2 + xy)(x^2 + y^2 - xy)$

$$\Rightarrow \begin{cases} x^2 + xy + y^2 = 4 \\ x^2 - xy + y^2 = 2 \end{cases} \Leftrightarrow \begin{cases} x^2 + y^2 = 3 \\ xy = 1 \end{cases}$$

$$\Rightarrow \begin{cases} x + y = \sqrt{5} \\ xy = 1 \end{cases} \quad \text{hoặc} \quad \begin{cases} x + y = -\sqrt{5} \\ xy = 1. \end{cases}$$

Từ đó suy ra hệ đã cho có tất cả bốn nghiệm. $\square$

### Thí dụ 2 *(Khối D/2004)*

*Tìm $m$ để hệ phương trình sau có nghiệm thực:*

$$\begin{cases} \sqrt{x} + \sqrt{y} = 1 \\ x\sqrt{x} + y\sqrt{y} = 1 - 3m. \end{cases}$$

**Lời giải.** Đặt $u = \sqrt{x}$, $v = \sqrt{y}$, $u \ge 0$, $v \ge 0$. Hệ đã cho trở thành

$$\begin{cases} u + v = 1 \\ u^3 + v^3 = 1 - 3m \end{cases} \Rightarrow \begin{cases} u + v = 1 \\ uv = m. \end{cases}$$

Do đó $u$ và $v$ là hai nghiệm của PT $t^2 - t + m = 0 \; (*)$.

Hệ đã cho có nghiệm khi và chỉ khi PT $(*)$ có cả hai nghiệm $t$ không âm. Điều này tương đương với

$$\begin{cases} \Delta = 1 - 4m \ge 0 \\ S = 1 \ge 0 \\ P = m \ge 0 \end{cases} \Leftrightarrow 0 \le m \le \frac{1}{4}. \quad \square$$

### Thí dụ 3 *(Khối D/2007)*

*Tìm $m$ để hệ phương trình sau có nghiệm thực:*

$$\begin{cases} x + \dfrac{1}{x} + y + \dfrac{1}{y} = 5 \\ x^3 + \dfrac{1}{x^3} + y^3 + \dfrac{1}{y^3} = 15m - 10. \end{cases}$$

**Lời giải.** Đặt $x + \dfrac{1}{x} = u$, $y + \dfrac{1}{y} = v$ ($|u| \ge 2$, $|v| \ge 2$). Hệ đã cho trở thành

$$\begin{cases} u + v = 5 \\ u^3 + v^3 - 3(u + v) = 15m - 10 \end{cases} \Leftrightarrow \begin{cases} u + v = 5 \\ uv = 8 - m. \end{cases}$$

Do đó $u, v$ là nghiệm của PT $t^2 - 5t + 8 - m = 0 \; (*)$.

Hệ đã cho có nghiệm khi và chỉ khi PT $(*)$ có hai nghiệm $t_1, t_2$ thỏa mãn $|t_1| \ge 2$ và $|t_2| \ge 2$.

Từ đó suy ra $\dfrac{7}{4} \le m \le 2$ hoặc $m \ge 22$. $\square$

### Thí dụ 4

*Giải hệ phương trình sau (tìm nghiệm thực):*

$$\begin{cases} x^5 + y^5 = 1 & (1) \\ x^6 + y^6 = 1. & (2) \end{cases}$$

**Lời giải.** Đây là hệ đối xứng loại một, tuy nhiên rất khó đưa được về hệ PT tổng và tích.

Trước hết, từ $(2)$ có $|x| \le 1$ và $|y| \le 1$. Hơn nữa $0 \le x \le 1$ và $0 \le y \le 1$. Thật vậy, nếu chẳng hạn $-1 \le x < 0$ thì $x^5 + y^5 < 1$, trái với $(1)$. Lấy $(1)$ trừ đi $(2)$ theo vế ta được

$$x^5(1 - x) + y^5(1 - y) = 0. \qquad (3)$$

Dễ thấy trong $(3)$ mỗi số hạng đều không âm vậy phải có

$$\begin{cases} x^5(1 - x) = 0 \\ y^5(1 - y) = 0. \end{cases}$$

Hệ có hai nghiệm $(x; y)$ là $(0; 1)$, $(1; 0)$. $\square$

### Thí dụ 5

*Giải phương trình*

$$\sqrt[4]{8x - 1} + \sqrt[4]{9x + 1} = 3\sqrt[4]{x}.$$

**Lời giải.** ĐK $x \ge \dfrac{1}{8}$. Chia cả hai vế của PT cho $\sqrt[4]{x} > 0$ ta được PT tương đương

$$\sqrt[4]{8 - \frac{1}{x}} + \sqrt[4]{9 + \frac{1}{x}} = 3.$$

Đặt $\sqrt[4]{8 - \dfrac{1}{x}} = u$; $\sqrt[4]{9 + \dfrac{1}{x}} = v$, ta được hệ

$$\begin{cases} u + v = 3 \\ u^4 + v^4 = 17. \end{cases}$$

Hệ này cho hai nghiệm $\begin{cases} u = 1 \\ v = 2 \end{cases}$ và $\begin{cases} u = 2 \\ v = 1. \end{cases}$

Do đó nghiệm của PT đã cho là $x = \dfrac{1}{7}$. $\square$

### BÀI TẬP (Mục I)

1. Giải các hệ phương trình sau:
   a) $\begin{cases} x + y - \sqrt{xy} = 3 \\ \sqrt{x + 1} + \sqrt{y + 1} = 4, \end{cases}$
   b) $\begin{cases} x^3 + y^3 + 10 = 0 \\ x^2 + xy + y^2 = 1, \end{cases}$
   c) $\begin{cases} x + xy + y = 5 \\ x^3 + x^3y^3 + y^3 = 17, \end{cases}$
   d) $\begin{cases} x + y + \dfrac{1}{x} + \dfrac{1}{y} = \dfrac{9}{2} \\ xy + \dfrac{1}{xy} = \dfrac{5}{2}. \end{cases}$
2. Tìm $m$ để hệ phương trình sau có nghiệm:
   $$\begin{cases} x + y + x^2 + y^2 = 8 \\ xy(x + 1)(y + 1) = m. \end{cases}$$
3. Tìm $m$ để hệ sau có một nghiệm duy nhất:
   $$\begin{cases} x + y + xy = 2m + 1 \\ x^2y + y^2x = m^2 + m. \end{cases}$$
4. Tìm $m$ để các phương trình sau có nghiệm:
   a) $\sqrt[3]{1 - x} + \sqrt[3]{1 + x} = m$; $\qquad$ b) $\sqrt[4]{1 - \sin x} + \sqrt[4]{1 + \sin x} = m$.

## II. HỆ ĐỐI XỨNG LOẠI HAI

Một hệ hai PT hai ẩn $x$ và $y$ được gọi là hệ *đối xứng loại hai* nếu khi đổi vai trò $x$ cho $y$ thì PT này biến thành PT kia và ngược lại.

Đối với hệ dạng này, thông thường chúng ta lấy một PT trừ đi PT kia và dẫn về dạng $(x - y) \cdot F(x, y) = 0$.

### Thí dụ 1

*Giải hệ phương trình*

$$\begin{cases} x^2 = y^3 - 4y^2 + 8y & (1) \\ y^2 = x^3 - 4x^2 + 8x. & (2) \end{cases}$$

**Lời giải.** Lấy PT $(1)$ trừ đi PT $(2)$ theo vế ta được

$$x^2 - y^2 = y^3 - x^3 + 4(x^2 - y^2) + 8(y - x) \Leftrightarrow (x - y)(x^2 + y^2 - 3(x + y) + xy + 8) = 0.$$

Dễ thấy

$$x^2 + y^2 - 3(x + y) + xy + 8 = (x - 1)^2 + (x - 1)(y - 1) + (y - 1)^2 + 5 > 0.$$

Do đó $x - y = 0 \Leftrightarrow x = y$, thế vào $(1)$ ta được $x = 0$; $y = 0$.

Vậy hệ đã cho chỉ có một nghiệm duy nhất $(x; y) = (0; 0)$. $\square$

### Thí dụ 2

*Chứng minh rằng hệ phương trình*

$$\begin{cases} x^2 + y^3 = 1 & (1) \\ x^3 + y^2 = 1 & (2) \end{cases}$$

*có đúng ba nghiệm thực phân biệt.*

**Lời giải.** Lấy PT $(1)$ trừ PT $(2)$ theo vế ta được

$$\begin{aligned}
x^2(1 - x) - y^2(1 - y) = 0 &\Rightarrow (1 - y^3)(1 - x) - (1 - x^3)(1 - y) = 0 \\
&\Leftrightarrow (1 - y)(1 + y + y^2)(1 - x) - (1 - x)(1 + x + x^2)(1 - y) = 0 \\
&\Leftrightarrow (1 - x)(1 - y)(y - x)(1 + x + y) = 0.
\end{aligned}$$

- Với $1 - x = 0$ thì hệ có nghiệm $(x; y)$ là $(1; 0)$.
- Với $1 - y = 0$ thì hệ có nghiệm $(x; y)$ là $(0; 1)$.
- Với $y - x = 0$ thì $x = y$, thế vào PT $(1)$ ta được $x^3 + x^2 - 1 = 0$. Xét hàm $F(x) = x^3 + x^2 - 1$, dễ thấy đồ thị của hàm $F(x)$ cắt trục hoành tại một điểm duy nhất, nên hệ có nghiệm $x = y = x_0$ trong đó $x_0$ là nghiệm của phương trình $x^3 + x^2 - 1 = 0$.
- Với $1 + x + y = 0$, trường hợp này hệ không có thêm nghiệm nào.

Vậy hệ có đúng ba nghiệm phân biệt $(x; y)$ là $(0; 1)$, $(1; 0)$ và $(x_0; x_0)$, với $x_0$ là nghiệm của PT $x^3 + x^2 - 1 = 0$. $\square$

### Thí dụ 3

*Giải hệ phương trình*

$$\begin{cases} x + \dfrac{2xy}{\sqrt[3]{x^2 - 2x + 9}} = x^2 + y & (1) \\ y + \dfrac{2xy}{\sqrt[3]{y^2 - 2y + 9}} = y^2 + x. & (2) \end{cases}$$

**Lời giải.** Hiển nhiên $x = y = 0$ là một nghiệm của hệ. Dưới đây xét $x \ne 0$ và $y \ne 0$.

Cộng theo vế hai PT trong hệ ta được

$$2xy\left(\frac{1}{\sqrt[3]{(x - 1)^2 + 8}} + \frac{1}{\sqrt[3]{(y - 1)^2 + 8}}\right) = x^2 + y^2.$$

Chú ý rằng $\dfrac{1}{\sqrt[3]{(x - 1)^2 + 8}} \le \dfrac{1}{2}$; $\dfrac{1}{\sqrt[3]{(y - 1)^2 + 8}} \le \dfrac{1}{2}$.

- Với $xy > 0$ ta có
  $$2xy\left(\frac{1}{\sqrt[3]{(x - 1)^2 + 8}} + \frac{1}{\sqrt[3]{(y - 1)^2 + 8}}\right) \le xy \le x^2 + y^2.$$
  Đẳng thức xảy ra khi và chỉ khi $x = y = 1$.
- Với $xy < 0$. Khả năng này không thể xảy ra, thật vậy, không mất tổng quát giả sử $x < 0$, $y > 0 \Rightarrow$ đẳng thức $(1)$ không thể xảy ra.

Vậy hệ có hai nghiệm $(x; y)$ là $(0; 0)$ và $(1; 1)$. $\square$

### Thí dụ 4

*Giải hệ phương trình*

$$\begin{cases} x + \sqrt{x^2 - 2x + 2} = 3^{y-1} + 1 \\ y + \sqrt{y^2 - 2y + 2} = 3^{x-1} + 1. \end{cases}$$

**Lời giải.** Hệ đã cho tương đương với:

$$\begin{cases} u + \sqrt{u^2 + 1} = 3^v \\ v + \sqrt{v^2 + 1} = 3^u \end{cases} \quad \text{với } x - 1 = u, \; y - 1 = v.$$

Xét hàm $f(t) = t + \sqrt{t^2 + 1}$ có $f'(t) = \dfrac{\sqrt{t^2 + 1} + t}{\sqrt{t^2 + 1}} > 0$, $\forall t \in \mathbb{R} \Rightarrow f(t)$ đồng biến trên $\mathbb{R}$. Suy ra $u = v$.

Xét phương trình $u + \sqrt{u^2 + 1} = 3^u$. Ta có $3^u = \dfrac{1}{\sqrt{u^2 + 1} - u}$.

Vậy

$$\begin{cases} \sqrt{u^2 + 1} - u = 3^{-u} & (1) \\ \sqrt{u^2 + 1} + u = 3^u. & (2) \end{cases}$$

Lấy PT $(2)$ trừ PT $(1)$ theo vế ta có $2u = 3^u - 3^{-u} \Leftrightarrow 3^u - 3^{-u} - 2u = 0$.

Xét hàm số $F(u) = 3^u - 3^{-u} - 2u$. Ta có

$$F'(u) = 3^u \ln 3 + 3^{-u}\ln 3 - 2 = \ln 3 \cdot (3^u + 3^{-u}) - 2 > 0, \quad \forall u \in \mathbb{R}$$

(do $\ln 3 > 1$ và $3^u + 3^{-u} \ge 2$).

Do đó $F(u)$ luôn luôn đồng biến. Vậy $u = 0$ là nghiệm duy nhất của PT $F(u) = 0$.

Suy ra PT đã cho có nghiệm duy nhất $(x; y)$ là $(1; 1)$. $\square$

### Thí dụ 5

*Giải phương trình*

$$(x^2 + 2x - 5)^2 + 2(x^2 + 2x - 5) = x + 5.$$

**Lời giải.** Đặt $x^2 + 2x - 5 = t$, ta được hệ PT

$$\begin{cases} t^2 + 2t = x + 5 \\ x^2 + 2x = t + 5. \end{cases}$$

Giải hệ này ta được bốn nghiệm của PT đã cho là

$$x_{1,2} = \frac{-1 \pm \sqrt{21}}{2}; \qquad x_{3,4} = \frac{-3 \pm \sqrt{17}}{2}. \quad \square$$

### BÀI TẬP (Mục II)

1. Giải các hệ phương trình sau:
   a) $\begin{cases} 2x^2 = y + \dfrac{1}{y} \\ 2y^2 = x + \dfrac{1}{x}, \end{cases}$
   b) $\begin{cases} \sqrt{x - 1} + \sqrt{6 - y} = 3 \\ \sqrt{y - 1} + \sqrt{6 - x} = 3. \end{cases}$
2. Chứng minh rằng hệ phương trình sau có đúng hai nghiệm $(x; y)$ thỏa mãn $x > 0, y > 0$:
   $$\begin{cases} e^x = 2007 - \dfrac{y}{\sqrt{y^2 - 1}} \\ e^y = 2007 - \dfrac{x}{\sqrt{x^2 - 1}}. \end{cases}$$
