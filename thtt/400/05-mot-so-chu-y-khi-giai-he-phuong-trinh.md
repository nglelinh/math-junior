---
layout: thtt_article
title: "Một số chú ý khi giải hệ phương trình"
slug: "05-mot-so-chu-y-khi-giai-he-phuong-trinh"
section: "Chuẩn bị thi vào đại học"
author: "Phạm Văn Hùng (GV trường chuyên Khoa học Tự nhiên, ĐHQG Hà Nội)"
issue: 400
month: "10"
year: 2010
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/400/05-mot-so-chu-y-khi-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong tạp chí THTT số 389, tháng 11 năm 2009, chúng ta đã xét các loại hệ phương trình đối xứng. Trong bài báo này chúng ta sẽ xét đến một số dạng khác, thường được đặt ra trong các kì thi tuyển sinh vào các trường Đại học và Cao đẳng. Đối với các dạng này, để giải được nó đôi khi chỉ cần thành thạo các hằng đẳng thức, cũng có những trường hợp phải dùng đến các bất đẳng thức hoặc công cụ đạo hàm.

**Bài toán 1 (A/2008).** *Giải hệ phương trình*

$$\begin{cases} x^2 + y + x^3 y + xy^2 + xy = -\dfrac{5}{4} \\ x^4 + y^2 + xy(1 + 2x) = -\dfrac{5}{4}. \end{cases}$$

**Lời giải.** Hệ đã cho tương đương với

$$\begin{cases} x^2 + y + xy(x^2 + y) + xy = -\dfrac{5}{4} \\ (x^2 + y)^2 + xy = -\dfrac{5}{4}. \end{cases}$$

Suy ra $x^2 + y + xy(x^2 + y) = (x^2 + y)^2 \Leftrightarrow (x^2 + y)(x^2 + y - 1 - xy) = 0$.

a) $x^2 + y = 0 \Rightarrow \begin{cases} x^2 + y = 0 \\ xy = -\dfrac{5}{4} \end{cases}$ (I). Hệ (I) có nghiệm $(x; y) = \left(\sqrt[3]{\dfrac{5}{4}};\, -\sqrt[3]{\dfrac{25}{16}}\right)$.

b) $x^2 + y - 1 - xy = 0 \Rightarrow \begin{cases} x^2 + y = -\dfrac{1}{2} \\ xy = -\dfrac{3}{2} \end{cases}$ (II). Hệ (II) có nghiệm $(x; y) = \left(1;\, -\dfrac{3}{2}\right)$.

Vậy hệ đã cho có hai nghiệm $(x; y)$ là $\left(\sqrt[3]{\dfrac{5}{4}};\, -\sqrt[3]{\dfrac{25}{16}}\right)$; $\left(1;\, -\dfrac{3}{2}\right)$. $\square$

**Bài toán 2 (B/2009).** *Giải hệ phương trình*

$$\begin{cases} xy + x + 1 = 7y \\ x^2 y^2 + xy + 1 = 13y^2. \end{cases}$$

**Lời giải.** Dễ thấy $y \ne 0$ nên hệ đã cho tương đương với

$$\begin{cases} x + \dfrac{x}{y} + \dfrac{1}{y} = 7 \\ x^2 + \dfrac{x}{y} + \dfrac{1}{y^2} = 13 \end{cases} \Leftrightarrow \begin{cases} x + \dfrac{1}{y} + \dfrac{x}{y} = 7 \\ \left(x + \dfrac{1}{y}\right)^2 - \dfrac{x}{y} = 13. \end{cases}$$

Suy ra $\left(x + \dfrac{1}{y}\right)^2 + \left(x + \dfrac{1}{y}\right) - 20 = 0$.

a) $x + \dfrac{1}{y} = -5 \Rightarrow \begin{cases} x + \dfrac{1}{y} = -5 \\ x = 12y \end{cases}$ (hệ vô nghiệm).

b) $x + \dfrac{1}{y} = 4 \Rightarrow \begin{cases} x + \dfrac{1}{y} = 4 \\ x = 3y. \end{cases}$ Trường hợp này hệ có hai nghiệm $(x; y) = \left(1;\, \dfrac{1}{3}\right)$ và $(x; y) = (3; 1)$. $\square$

*Nhận xét.* Qua hai đề thi tuyển sinh nêu trên, chúng ta thấy rằng đôi khi chỉ cần những biến đổi cơ bản, dựa vào các hằng đẳng thức là có thể được kết quả. Ta xét tiếp các thí dụ đòi hỏi các phép biến đổi phức tạp hơn.

**Bài toán 3.** *Giải hệ phương trình*

$$\begin{cases} \left(1 - \dfrac{12}{y + 3x}\right)\sqrt{x} = 2 \\ \left(1 + \dfrac{12}{y + 3x}\right)\sqrt{y} = 6. \end{cases}$$

**Lời giải.** ĐK $x > 0$; $y > 0$; $y + 3x \ne 0$. Hệ đã cho tương đương với

$$\begin{cases} 1 - \dfrac{12}{y + 3x} = \dfrac{2}{\sqrt{x}} \\ 1 + \dfrac{12}{y + 3x} = \dfrac{6}{\sqrt{y}} \end{cases} \Leftrightarrow \begin{cases} \dfrac{1}{\sqrt{x}} + \dfrac{3}{\sqrt{y}} = 1 \\ \dfrac{1}{\sqrt{x}} - \dfrac{3}{\sqrt{y}} = \dfrac{-12}{y + 3x}. \end{cases}$$

Suy ra $\dfrac{1}{x} - \dfrac{9}{y} = \dfrac{-12}{y + 3x} \Rightarrow y^2 + 6xy - 27x^2 = 0 \Rightarrow \left(\dfrac{y}{x}\right)^2 + 6\left(\dfrac{y}{x}\right) - 27 = 0$.

Tìm được $\dfrac{y}{x} = 3$ và $\dfrac{y}{x} = -9$ (loại). Với $\dfrac{y}{x} = 3$ ta được $x = (1 + \sqrt{3})^2$; $y = 3(1 + \sqrt{3})^2$. $\square$

**Bài toán 4.** *Giải hệ phương trình*

$$\begin{cases} \log_y \sqrt{xy} = \log_x y & (1) \\ 2^x + 2^y = 3 & (2) \end{cases}$$

**Lời giải.** ĐK $x > 0, y > 0, x \ne 1, y \ne 1$. Từ $(1)$ có $t^2 + t - 2 = 0$ (với $t = \log_y x$).

a) Với $\log_y x = 1$, ta được $x = y = \log_2\left(\dfrac{3}{2}\right)$.

b) Với $\log_y x = -2$, ta được $x = \dfrac{1}{y^2}$. Thế vào $(2)$ được $2^y + 2^{\frac{1}{y^2}} = 3 \quad (3)$. Trường hợp này PT $(3)$ vô nghiệm. Thật vậy:
- Nếu $y > 1$ thì $2^y > 2$; $2^{\frac{1}{y^2}} > 1 \Rightarrow 2^y + 2^{\frac{1}{y^2}} > 3$.
- Nếu $0 < y < 1$ thì $\dfrac{1}{y^2} > 1$, suy ra $2^y > 1$; $2^{\frac{1}{y^2}} > 2 \Rightarrow 2^y + 2^{\frac{1}{y^2}} > 3$.

Vậy hệ đã cho chỉ có một nghiệm $(x; y) = \left(\log_2\left(\dfrac{3}{2}\right);\, \log_2\left(\dfrac{3}{2}\right)\right)$. $\square$

**Bài toán 5 (Dự bị D/2008).** *Giải hệ phương trình*

$$\begin{cases} 36x^2 y - 60x^2 + 25y = 0 \\ 36y^2 z - 60y^2 + 25z = 0 \\ 36z^2 x - 60z^2 + 25x = 0. \end{cases}$$

**Lời giải.** Hệ đã cho tương đương với

$$\begin{cases} y = \dfrac{60x^2}{36x^2 + 25} \\ z = \dfrac{60y^2}{36y^2 + 25} \\ x = \dfrac{60z^2}{36z^2 + 25}. \end{cases}$$

Hiển nhiên hệ này có nghiệm $(x; y; z) = (0; 0; 0)$. Dưới đây ta xét $x, y, z \ne 0$. Từ hệ trên ta thấy $x, y, z > 0$. Sử dụng BĐT Cauchy ta có

$$y = \frac{60x^2}{36x^2 + 25} \le \frac{60x^2}{2\sqrt{36x^2 \cdot 25}} = \frac{60x^2}{60x} = x.$$

Tương tự ta thu được $y \le x \le z \le y$. Suy ra $x = y = z$. Từ đó suy ra hệ có một nghiệm nữa là $x = y = z = \dfrac{5}{6}$. $\square$

**Bài toán 6.** *Giải hệ phương trình*

$$\begin{cases} \sqrt{x - 1} - \sqrt{y} = 8 - x^3 & (1) \\ (x - 1)^4 = y & (2) \end{cases}$$

**Lời giải.** ĐK $x \ge 1, y \ge 0$. Thế $y$ từ PT $(2)$ vào PT $(1)$ ta được

$$\sqrt{x - 1} - (x - 1)^2 = 8 - x^3 \qquad (3)$$

Từ $(3)$ có $\sqrt{x - 1} = -x^3 + x^2 - 2x + 9 \qquad (4)$.

Xét hàm số $f(x) = -x^3 + x^2 - 2x + 9$ ($x \ge 1$). Ta có $f'(x) = -3x^2 + 2x - 2 < 0$, $\forall x \ge 1$. Suy ra hàm $f(x)$ luôn luôn nghịch biến khi $x \ge 1$. Mặt khác, hàm số $g(x) = \sqrt{x - 1}$ luôn đồng biến khi $x \ge 1$ nên $x = 2$ là nghiệm duy nhất của PT $(4)$.

Vậy hệ có một nghiệm duy nhất $(x; y) = (2; 1)$. $\square$

*Nhận xét.* Ta cũng có thể tránh đạo hàm bằng biến đổi:

$$\text{PT}(3) \Leftrightarrow (\sqrt{x - 1} - 1) - ((x - 1)^2 - 1) + x^3 - 8 = 0 \Leftrightarrow \frac{x - 2}{\sqrt{x - 1} + 1} - x(x - 2) + (x - 2)(x^2 + 2x + 4) = 0 \Leftrightarrow x = 2$$

(do $\dfrac{1}{\sqrt{x - 1} + 1} + x^2 + x + 4 > 0$, $\forall x \ge 1$). $\square$

**Bài toán 7 (A/2010).** *Giải hệ phương trình*

$$\begin{cases} (4x^2 + 1)x + (y - 3)\sqrt{5 - 2y} = 0 & (1) \\ 4x^2 + y^2 + 2\sqrt{3 - 4x} = 7 & (2) \end{cases}$$

**Lời giải.** ĐK $x \le \dfrac{3}{4}$; $y \le \dfrac{5}{2}$. PT $(1) \Leftrightarrow (4x^2 + 1)2x = (5 - 2y + 1)\sqrt{5 - 2y}$.

Đặt $\begin{cases} 2x = u \\ \sqrt{5 - 2y} = v \end{cases} \Rightarrow (u^2 + 1)u = (v^2 + 1)v$.

Hàm $f(t) = (t^2 + 1)t$ có $f'(t) = 3t^2 + 1 > 0$ nên $f(t)$ luôn đồng biến trên $\mathbb{R}$, suy ra

$$u = v \Leftrightarrow 2x = \sqrt{5 - 2y} \Leftrightarrow \begin{cases} x \ge 0 \\ y = \dfrac{5 - 4x^2}{2}. \end{cases}$$

Thế $y$ vào PT $(2)$ ta được

$$4x^2 + \left(\frac{5}{2} - 2x^2\right)^2 + 2\sqrt{3 - 4x} - 7 = 0 \qquad (3)$$

Nhận thấy $x = 0$ và $x = \dfrac{3}{4}$ không phải là nghiệm của PT $(3)$. Xét hàm số $g(x) = 4x^2 + \left(\dfrac{5}{2} - 2x^2\right)^2 + 2\sqrt{3 - 4x} - 7$ trên $\left(0; \dfrac{3}{4}\right)$. Ta có

$$g'(x) = 8x - 8x\left(\frac{5}{2} - 2x^2\right) - \frac{4}{\sqrt{3 - 4x}} = 4x(4x^2 - 3) - \frac{4}{\sqrt{3 - 4x}} < 0 \quad \text{trên } \left(0; \frac{3}{4}\right).$$

Suy ra hàm số $g(x)$ nghịch biến trên $\left(0; \dfrac{3}{4}\right)$. Nhận thấy $g\left(\dfrac{1}{2}\right) = 0$, nên PT $(3)$ có nghiệm duy nhất $x = \dfrac{1}{2}$. Với $x = \dfrac{1}{2}$ thì $y = 2$. Vậy hệ đã cho có một nghiệm $(x; y) = \left(\dfrac{1}{2}; 2\right)$. $\square$

**Bài toán 8.** *Giải hệ phương trình*

$$\begin{cases} x^5 + xy^4 = y^{10} + y^6 & (1) \\ \sqrt{4x + 5} + \sqrt{y^2 + 8} = 6 & (2) \end{cases}$$

**Lời giải.** Hiển nhiên $y \ne 0$. Chia cả hai vế của PT $(1)$ cho $y^5 \ne 0$ ta được $\left(\dfrac{x}{y}\right)^5 + \left(\dfrac{x}{y}\right) = y^5 + y$.

Hàm số $f(t) = t^5 + t$ có $f'(t) = 5t^4 + 1 > 0$, $\forall t$ nên hàm $f(t)$ luôn đồng biến, suy ra $\dfrac{x}{y} = y \Rightarrow x = y^2$. Thế $x = y^2$ vào PT $(2)$ ta được $\sqrt{4x + 5} + \sqrt{x + 8} = 6$. Tìm được $x = 1$.

Vậy hệ có hai nghiệm $(x; y) = (1; 1)$ và $(x; y) = (1; -1)$. $\square$

### Bài tập

Giải các hệ phương trình sau:

1. $\begin{cases} x^4 - x^3 y + x^2 y^2 = 1 \\ x^3 y - x^2 + xy = -1. \end{cases}$
2. $\begin{cases} x^4 + 2x^3 y + x^2 y^2 = 2x + 9 \\ x^2 + 2xy = 6x + 6. \end{cases}$
3. $\begin{cases} 2 + 6y = \dfrac{x}{y} - \sqrt{x - 2y} \\ \sqrt{x + \sqrt{x - 2y}} = x + 3y - 2. \end{cases}$
4. $\begin{cases} \sqrt{11x - y} - \sqrt{y - x} = 1 \\ 7\sqrt{y - x} + 6y - 26x = 3. \end{cases}$
5. $\begin{cases} x^2 + y = y^2 + x \\ 2^{x+y} - 2^{x-1} = x - y. \end{cases}$
6. $\begin{cases} x^2 - 12xy + 20y^2 = 0 \\ \ln(1 + x) - \ln(1 + y) = x - y. \end{cases}$
7. $\begin{cases} 2^{\frac{1-x^2}{x^2}} + xy + \dfrac{3}{2} = 2^y \\ (x^2 y + 2x)^2 - 2x^2 y - 4x + 1 = 0. \end{cases}$
8. $\begin{cases} 2x^2 y + y^3 = 2x^4 + x^6 \\ (x + 2)\sqrt{y + 1} = (x + 1)^2. \end{cases}$
9. $\begin{cases} x^3 - 3x^2 = y^3 - 3y - 2 \\ \log_y\left(\dfrac{x - 2}{y - 1}\right) + \log_x\left(\dfrac{y - 1}{x - 2}\right) = (x - 3)^3. \end{cases}$
