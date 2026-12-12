---
layout: thtt_article
title: "Sử dụng hàm đặc trưng để giải một số dạng toán liên quan đến chủ đề mũ và lôgarit"
slug: "05-su-dung-ham-dac-trung-giai-toan-mu-va-logarit"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Nguyễn Công Chuẩn (GV THPT chuyên, Đại học Vinh, Nghệ An)"
issue: 549
month: 3
year: 2023
magazine_pages: "11–15"
pages: "11–15"
lang: vi
permalink: /thtt/549/05-su-dung-ham-dac-trung-giai-toan-mu-va-logarit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Trong kì thi tốt nghiệp THPT Quốc gia và thi học sinh giỏi tỉnh những năm gần đây thường xuất hiện các câu phân loại rơi vào chủ đề mũ và lôgarit. Các em thường gặp rất nhiều khó khăn khi giải dạng toán này. Để giúp các em ôn tập và chuẩn bị tốt cho kì thi sắp tới, bài viết này xin giới thiệu đến các em phương pháp thường sử dụng để giải dạng toán này đó là biến đổi về hàm đặc trưng. Đi theo phương pháp này ta tiến hành qua các bước sau:

- Biến đổi phương trình (bất phương trình) về dạng $f(u) = f(v)$ ($f(u) \ge f(v)$) với $u, v \in (a; b)$.
- Chứng minh hàm số $y = f(t)$ đồng biến (nghịch biến) trên khoảng $(a; b)$.
- Suy ra $u = v$ ($u \ge v$ hoặc $u \le v$). Từ giả thiết này ta sẽ đưa bài toán về dạng quen thuộc để giải.

Sau đây là một số dạng toán thường gặp:

### 1. Tính giá trị biểu thức

**Thí dụ 1.** *Cho $x$, $y$ là hai số thực dương thỏa mãn điều kiện $e^{x^2 - xy - 2y^2} = \dfrac{3y}{x + y}$. Giá trị biểu thức $P = \log_3\left(\dfrac{x + y}{4x + y}\right)$ là*

- **A.** $3$
- **B.** $1$
- **C.** $-1$ *(Đáp án đúng)*
- **D.** $-3$.

**Lời giải.** Ta đưa giả thiết về dạng
$$e^{(x + y)^2 - 3y(x + y)} = \frac{3y(x + y)}{(x + y)^2}.$$
Đặt $\begin{cases} u = (x + y)^2 \\ v = 3y(x + y). \end{cases}$ Vì $x, y > 0 \Rightarrow u, v > 0$.

Ta thu được $e^{u - v} = \dfrac{v}{u} \Leftrightarrow u e^u = v e^v$ (1).

Xét hàm $f(t) = t e^t$ trên $(0; +\infty)$. Ta có $f'(t) = e^t + t e^t > 0,\ \forall t \in (0; +\infty)$.

Suy ra hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Từ $(1)$ ta được:
$$u = v \Leftrightarrow x^2 - xy - 2y^2 = 0 \Leftrightarrow (x + y)(x - 2y) = 0 \Leftrightarrow x = 2y.$$
Vậy $P = \log_3\left(\dfrac{3y}{9y}\right) = \log_3\dfrac{1}{3} = -1$. Chọn **C**.

**Thí dụ 2.** *Gọi $x_1$, $x_2$ là hai nghiệm của phương trình $5^{x^2 + 1} + x^2 + 2x - 1 = 25^{1 - x}$. Giá trị biểu thức $P = \dfrac{1}{x_1^2} + \dfrac{1}{x_2^2}$ là*

- **A.** $4$
- **B.** $5$
- **C.** $7$
- **D.** $6$. *(Đáp án đúng)*

**Lời giải.** Ta biến đổi phương trình đã cho về dạng
$$5^{x^2 + 1} + x^2 + 1 = 5^{2 - 2x} + 2 - 2x \quad (2).$$
Xét hàm $f(t) = 5^t + t$ trên $\mathbb{R}$. Ta có $f'(t) = 5^t \ln 5 + 1 > 0,\ \forall t \in \mathbb{R}$.

Suy ra hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Do đó từ $(2)$ ta được:
$$x^2 + 1 = 2 - 2x \Leftrightarrow x^2 + 2x - 1 = 0 \quad (3).$$
Suy ra $x_1$, $x_2$ là hai nghiệm của phương trình $(3)$. Theo định lí Viète ta có $\begin{cases} x_1 + x_2 = -2 \\ x_1 x_2 = -1. \end{cases}$

Suy ra $P = \dfrac{(x_1 + x_2)^2 - 2x_1 x_2}{x_1^2 x_2^2} = 6$. Chọn **D**.

### 2. Giải phương trình mũ, lôgarit

**Thí dụ 3.** *Có bao nhiêu cặp số nguyên dương $(x; y)$ thỏa mãn*
$$\log_{\sqrt{3} }\frac{x + y}{x^2 + y^2 + xy + 2} = x(x - 3) + y(y - 3) + xy$$

- **A.** $3$
- **B.** $2$ *(Đáp án đúng)*
- **C.** $4$
- **D.** $8$.

**Lời giải.** Ta đưa phương trình đã cho về dạng
$$3(x + y) + \log_{\sqrt{3} } 3(x + y) = x^2 + y^2 + xy + 2 + \log_{\sqrt{3} }(x^2 + y^2 + xy + 2) \quad (4).$$
Xét hàm $f(t) = t + \log_{\sqrt{3} } t$ trên $(0; +\infty)$. Ta có $f'(t) = 1 + \dfrac{1}{t \ln\sqrt{3} } > 0,\ \forall t \in (0; +\infty)$.

Suy ra hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Do đó từ $(4)$ ta được:
$$3(x + y) = x^2 + y^2 + xy + 2 \Leftrightarrow x^2 + (y - 3)x + y^2 - 3y + 2 = 0 \quad (5).$$
Phương trình bậc hai ẩn $x$ có nghiệm khi
$$\Delta = (y - 3)^2 - 4(y^2 - 3y + 2) = -3y^2 + 6y + 1 \ge 0 \Leftrightarrow \frac{3 - 2\sqrt{3} }{3} \le y \le \frac{3 + 2\sqrt{3} }{3}.$$
Vì $y$ nguyên dương nên $y \in \{1; 2\}$.
- Với $y = 1$ thay vào phương trình $(5)$ ta tìm được $x = 2$.
- Với $y = 2$ thay vào phương trình $(5)$ ta tìm được $x = 1$.

Chọn **B**.

**Thí dụ 4.** *Cho hàm số $y = f(x)$ có đồ thị như hình vẽ bên. Phương trình*
$$e^{(f(x) - 1)(f(x) - 2)} = \log_{f^2(x) + 1}\big(3f(x) - 1\big)$$
*có bao nhiêu nghiệm?*

- **A.** $4$
- **B.** $5$ *(Đáp án đúng)*
- **C.** $2$
- **D.** $3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-05-1.svg' | relative_url }}" alt="Đồ thị hàm số y = f(x) đạt cực tiểu bằng 1 tại x = ±1 và cực đại bằng 2 tại x = 0">
</figure>

**Lời giải.** Phương trình đã cho tương đương với
$$e^{f^2(x) + 1 - (3f(x) - 1)} = \frac{\ln\big(3f(x) - 1\big)}{\ln\big(f^2(x) + 1\big)}.$$
Từ đồ thị ta suy ra $f(x) \ge 1,\ \forall x \in \mathbb{R}$. Đặt $\begin{cases} u = f^2(x) + 1 \\ v = 3f(x) - 1 \end{cases}$ ($u, v \ge 2$).

Phương trình đã cho trở thành:
$$e^{u - v} = \frac{\ln v}{\ln u} \Leftrightarrow e^u \ln u = e^v \ln v \quad (6).$$
Xét hàm $f(t) = e^t \ln t$ trên $[2; +\infty)$. Ta có $f'(t) = e^t \ln t + \dfrac{e^t}{t} > 0,\ \forall t \in [2; +\infty)$.

Suy ra hàm số $f(t)$ đồng biến trên $[2; +\infty)$. Do đó:
$$(6) \Leftrightarrow u = v \Leftrightarrow f^2(x) - 3f(x) + 2 = 0 \Leftrightarrow \left[\begin{aligned} &f(x) = 1 \\ &f(x) = 2. \end{aligned}\right.$$
Từ đồ thị suy ra phương trình đã cho có 5 nghiệm phân biệt. Chọn **B**.

### 3. Tìm điều kiện để phương trình có nghiệm

**Thí dụ 5.** *Cho phương trình $5^x + m = \log_5(x - m)$ với $m$ là tham số. Có bao nhiêu giá trị nguyên của $m \in (-20; 20)$ để phương trình đã cho có nghiệm?*

- **A.** $20$
- **B.** $19$ *(Đáp án đúng)*
- **C.** $9$
- **D.** $21$.

**Lời giải.** Điều kiện $x > m$. Phương trình đã cho tương đương với
$$5^x + x = 5^{\log_5(x - m)} + \log_5(x - m) \quad (7).$$
Xét hàm $f(t) = 5^t + t$. Ta có hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Do đó từ $(7)$ ta được:
$$x = \log_5(x - m) \Leftrightarrow x - 5^x = m \quad (8).$$
Xét hàm $g(x) = x - 5^x$ trên $\mathbb{R}$ có $g'(x) = 1 - 5^x \ln 5$; $g'(x) = 0 \Leftrightarrow x = \log_5\left(\dfrac{1}{\ln 5}\right) = a$.

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-05-2.svg' | relative_url }}" alt="Bảng biến thiên của hàm số g(x) = x - 5^x">
</figure>

Từ bảng biến thiên suy ra điều kiện để phương trình có nghiệm là $m \le g(a) \approx -0{,}92$.

Kết hợp với $m$ nguyên thuộc khoảng $(-20; 20)$ ta được $m \in \{-19; -18; \dots; -1\}$. Chọn **B**.

**Thí dụ 6.** *Có bao nhiêu giá trị nguyên dương của tham số $m$ để tồn tại các số thực $x$, $y$ thỏa mãn đồng thời $e^{3x + 5y - 10} - e^{x + 3y - 9} = 1 - 2x - 2y$ và $\log_5^2(3x + 2y + 4) - (m + 6)\log_5(x + 5) + m^2 + 9 = 0$?*

- **A.** $3$
- **B.** $5$
- **C.** $4$ *(Đáp án đúng)*
- **D.** $6$.

**Lời giải.** Đặt $\begin{cases} u = 3x + 5y - 10 \\ v = x + 3y - 9 \end{cases} \Rightarrow v - u = 1 - 2x - 2y$.

Từ giả thiết thứ nhất ta được:
$$e^u - e^v = v - u \Leftrightarrow e^u + u = e^v + v \quad (9).$$
Xét hàm $f(t) = e^t + t$. Ta có hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Do đó từ $(9)$ ta được $u = v \Leftrightarrow 2y = 1 - 2x$.

Thế vào phương trình thứ hai ta được
$$\log_5^2(x + 5) - (m + 6)\log_5(x + 5) + m^2 + 9 = 0 \quad (\text{điều kiện } x > -5).$$
Đặt $t = \log_5(x + 5)$, phương trình trên trở thành:
$$t^2 - (m + 6)t + m^2 + 9 = 0 \quad (10).$$
Bài toán quy về tìm $m$ để phương trình $(10)$ có nghiệm. Phương trình $(10)$ có nghiệm khi
$$\Delta = -3m^2 + 12m \ge 0 \Leftrightarrow m^2 - 4m \le 0 \Leftrightarrow m \in [0; 4].$$
Vì $m$ nhận giá trị nguyên dương nên $m \in \{1; 2; 3; 4\}$. Chọn **C**.

### 4. Giải bất phương trình mũ, lôgarit

**Thí dụ 7.** *Tìm số nghiệm nguyên của bất phương trình*
$$2023^{2x^2 - 4x + 9} - 2023^{x^2 + 5x + 1} - (x - 1)(8 - x) < 0.$$

- **A.** $7$
- **B.** $8$
- **C.** $6$ *(Đáp án đúng)*
- **D.** $5$.

**Lời giải.** Đặt $\begin{cases} u = 2x^2 - 4x + 9 \\ v = x^2 + 5x + 1. \end{cases}$ Bất phương trình đã cho tương đương với
$$2023^u + u < 2023^v + v \quad (11).$$
Xét hàm $f(t) = 2023^t + t$. Ta có hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Do đó từ $(11)$ ta được:
$$u < v \Leftrightarrow x^2 - 9x + 8 < 0 \Leftrightarrow 1 < x < 8.$$
Vì $x$ nhận giá trị nguyên nên $x \in \{2; 3; 4; 5; 6; 7\}$. Chọn **C**.

**Thí dụ 8.** *Tìm số nghiệm nguyên của bất phương trình $\log_2\left(x\sqrt{x^2 + 3} - x^2\right) \le \sqrt{x^2 + 3} - 2x$.*

- **A.** $2$
- **B.** $1$ *(Đáp án đúng)*
- **C.** $3$
- **D.** Vô số.

**Lời giải.** Điều kiện:
$$x\sqrt{x^2 + 3} - x^2 > 0 \Leftrightarrow x\left(\sqrt{x^2 + 3} - x\right) > 0 \Leftrightarrow \frac{3x}{\sqrt{x^2 + 3} + x} > 0 \Leftrightarrow x > 0.$$
Khi đó bất phương trình đã cho tương đương với
$$\log_2\left(\frac{3x}{\sqrt{x^2 + 3} + x}\right) \le \sqrt{x^2 + 3} - 2x \Leftrightarrow \log_2(3x) + 3x \le \log_2\left(\sqrt{x^2 + 3} + x\right) + \sqrt{x^2 + 3} + x.$$
Xét hàm $f(t) = \log_2 t + t$ trên $(0; +\infty)$. Ta có $f'(t) = \dfrac{1}{t \ln 2} + 1 > 0,\ \forall t \in (0; +\infty)$.

Suy ra hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Do đó bất phương trình trên tương đương với
$$3x \le \sqrt{x^2 + 3} + x \Leftrightarrow 2x \le \sqrt{x^2 + 3} \Leftrightarrow x^2 \le 1 \Leftrightarrow x \in [-1; 1].$$
Đối chiếu với điều kiện và yêu cầu đề bài suy ra $x = 1$. Chọn **B**.

### 5. Tìm giá trị lớn nhất, giá trị nhỏ nhất

**Thí dụ 9.** *Xét các số thực không âm $x$ và $y$ thỏa mãn $2x + y \cdot 4^{x + y - 1} \ge 3$. Giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 + 6x + 4y$ bằng*

- **A.** $\dfrac{65}{8}$ *(Đáp án đúng)*
- **B.** $\dfrac{33}{4}$
- **C.** $\dfrac{49}{8}$
- **D.** $\dfrac{57}{8}$.

**Lời giải.** Giả thiết bài toán tương đương với
$$2y \cdot 2^{2y} \ge (3 - 2x) \cdot 2^{3 - 2x} \quad (12).$$
Nếu $y \ge 0$, $x \ge \dfrac{3}{2}$ thì $(12)$ được thỏa mãn. Khi đó:
$$P = x^2 + y^2 + 6x + 4y > \frac{45}{4} \quad (13).$$
Nếu $y \ge 0$, $0 \le x < \dfrac{3}{2}$ ta xét hàm $f(t) = t \cdot 2^t$ trên $[0; +\infty)$. Ta có $f'(t) = 2^t + t \cdot 2^t \ln 2 > 0,\ \forall t \in [0; +\infty)$.

Suy ra hàm số $f(t)$ đồng biến trên $[0; +\infty)$. Do đó
$$(12) \Leftrightarrow 2y \ge 3 - 2x \Leftrightarrow (x + 3) + (y + 2) \ge \frac{13}{2}.$$
Ta có $P = x^2 + y^2 + 6x + 4y = (x + 3)^2 + (y + 2)^2 - 13 \Leftrightarrow (x + 3)^2 + (y + 2)^2 = P + 13$.

Áp dụng bất đẳng thức Bunyakovsky ta có:
$$P + 13 = (x + 3)^2 + (y + 2)^2 \ge \frac{1}{2}\big[(x + 3) + (y + 2)\big]^2 \ge \frac{169}{8} \Leftrightarrow P \ge \frac{65}{8} \quad (14).$$
Dấu bằng xảy ra khi $\begin{cases} x = \dfrac{1}{4} \\ y = \dfrac{5}{4}. \end{cases}$ Từ $(13)$ và $(14)$ suy ra giá trị nhỏ nhất của $P$ là $\dfrac{65}{8}$. Chọn **A**.

**Thí dụ 10.** *Xét các số thực dương $x$, $y$ thỏa mãn $2022^{2(x^2 - y + 1)} = \dfrac{2x + y}{(x + 1)^2}$. Tìm giá trị nhỏ nhất $P_{\min}$ của biểu thức $P = 2y - x$.*

- **A.** $P_{\min} = \dfrac{1}{4}$
- **B.** $P_{\min} = \dfrac{1}{2}$
- **C.** $P_{\min} = \dfrac{7}{8}$
- **D.** $P_{\min} = \dfrac{15}{8}$. *(Đáp án đúng)*

**Lời giải.** Phương trình đã cho tương đương với
$$2022^{(2x^2 + 4x + 2) - (4x + 2y)} = \frac{4x + 2y}{2x^2 + 4x + 2} \quad (15).$$
Đặt $\begin{cases} u = 2x^2 + 4x + 2 \\ v = 4x + 2y \end{cases}$ ($u, v > 0$). Phương trình $(15)$ trở thành:
$$2022^{u - v} = \frac{v}{u} \Leftrightarrow u \cdot 2022^u = v \cdot 2022^v \quad (16).$$
Xét hàm $f(t) = t \cdot 2022^t$ trên $(0; +\infty)$. Ta có $f'(t) = 2022^t + t \cdot 2022^t \ln 2022 > 0,\ \forall t \in (0; +\infty)$.

Suy ra hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Do đó từ $(16)$ ta được $u = v \Leftrightarrow y = x^2 + 1$.

Ta có:
$$P = 2y - x = 2x^2 - x + 2 = 2\left(x - \frac{1}{4}\right)^2 + \frac{15}{8} \ge \frac{15}{8}.$$
Dấu bằng xảy ra khi $\begin{cases} x = \dfrac{1}{4} \\ y = \dfrac{17}{16}. \end{cases}$ Chọn **D**.

### Sau đây là một số bài tập có lời giải tương tự

**Bài 1.** Tính tổng tất cả các nghiệm nguyên của bất phương trình $\log_2(x^2 + 3) - \log_2 x + x^2 - 4x + 1 \le 0$.  
**A.** $4$ · **B.** $6$ · **C.** $5$ · **D.** $3$.

**Bài 2.** Có bao nhiêu giá trị nguyên của tham số $m \in [-2022; 2022]$ để phương trình $3^x + 4 = 3m + \log_{\sqrt[3]{3} }\big(3(5x + 1) + 9m\big)$ có nghiệm?  
**A.** $2023$ · **B.** $2024$ · **C.** $2025$ · **D.** $2020$.

**Bài 3.** Có bao nhiêu cặp số nguyên $(x; y)$ thỏa mãn đồng thời các điều kiện $x$, $y$ thuộc đoạn $[-2; 10]$ và $2^x + y \le \log_2(x - y)$?  
**A.** $7$ · **B.** $8$ · **C.** $6$ · **D.** $5$.

**Bài 4.** Biết phương trình $\log_2\dfrac{2\sqrt{x} + 1}{x} = 2\log_3\left(\dfrac{\sqrt{x} }{2} - \dfrac{1}{2\sqrt{x} }\right)$ có một nghiệm dạng $x = a + b\sqrt{2}$ trong đó $a$, $b$ là các số nguyên. Tính $2a - b$.  
**A.** $3$ · **B.** $4$ · **C.** $6$ · **D.** $5$.

**Bài 5.** Xét các số thực dương $x$, $y$ thỏa mãn $\log_3\dfrac{1 - y}{x + 3xy} = 3xy + x + 3y - 4$. Tìm giá trị nhỏ nhất của biểu thức $P = x + y$.  
**A.** $\dfrac{4\sqrt{3} + 4}{3}$ · **B.** $\dfrac{4\sqrt{3} - 4}{3}$ · **C.** $\dfrac{4\sqrt{3} - 4}{9}$ · **D.** $\dfrac{4\sqrt{3} + 4}{9}$.

**Bài 6.** Có bao nhiêu giá trị nguyên của tham số $m \in (-2023; 2023)$ để phương trình $e^{x - m} = \ln x + m$ có nghiệm thực?  
**A.** $2019$ · **B.** $2022$ · **C.** $2020$ · **D.** $2021$.

**Bài 7.** Xét các số thực dương $x$, $y$ thỏa mãn $4(x^2 + y^2 + 4) + \log_2\left(\dfrac{2}{x} + \dfrac{2}{y}\right) = (xy - 4)^2$. Khi $x + 4y$ đạt giá trị nhỏ nhất, $\dfrac{x}{y}$ bằng  
**A.** $2$ · **B.** $\dfrac{1}{2}$ · **C.** $4$ · **D.** $\dfrac{1}{4}$.

**Bài 8.** Xét các số thực không âm $x$ và $y$ thỏa mãn $x + 3y \cdot 3^{x + 3y - 4} \ge 4$. Giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 + 5x + 4y$ bằng  
**A.** $\dfrac{43}{8}$ · **B.** $\dfrac{33}{4}$ · **C.** $\dfrac{49}{8}$ · **D.** $\dfrac{57}{8}$.

### Tài liệu tham khảo
- Đề thi tốt nghiệp THPT Quốc gia những năm gần đây.
- Đề thi thử của trường THPT chuyên Đại học Vinh và các trường THPT trên toàn quốc.
- Đề thi chọn học sinh giỏi lớp 12 của một số tỉnh.
