---
layout: thtt_article
title: "Một số phương pháp thường dùng khi giải hệ phương trình mũ và lôgarit"
slug: "04-mot-so-phuong-phap-thuong-dung-khi-giai-he-phuong-trinh-mu-va-logarit"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 413
month: "11"
year: 2011
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/413/04-mot-so-phuong-phap-thuong-dung-khi-giai-he-phuong-trinh-mu-va-logarit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Hệ phương trình mũ và lôgarit là một phần trong cấu trúc đề thi tuyển sinh vào Đại học và Cao đẳng. Đây là loại toán tương đối khó vì ngoài các thao tác chung của giải hệ phương trình, nó còn có phần riêng biệt của hàm số mũ và lôgarit. Do khuôn khổ bài viết có hạn nên tác giả bỏ qua các phép tính hoặc biến đổi đơn giản.*

### 1. Phương pháp thế

**Lưu ý.** Từ một phương trình (PT) trong hệ, ta tính một ẩn số theo ẩn số thứ hai. Thay kết quả đó vào PT còn lại, ta sẽ được PT một ẩn số. Từ đó có thể tìm được nghiệm của hệ đã cho.

**Thí dụ 1.** *Giải hệ phương trình*

$$\begin{cases} x^2 - 2y^2 - xy - 3y - 1 = 0 & (1) \\ 2^{x+1} + 2^{y+2} = 5. & (2) \end{cases}$$

**Lời giải.** Ta có PT (1) $\Leftrightarrow x^2 - yx - 2y^2 - 3y - 1 = 0$.

Coi đây là PT bậc hai của $x$, giải ra, ta được $x = -y - 1$ hoặc $x = 2y + 1$.

- Với $x = 2y + 1$, thay vào PT (2) được $4\cdot 2^{2y} + 4\cdot 2^y - 5 = 0$. Đặt $t = 2^y \; (t > 0)$, PT trở thành

$$4t^2 + 4t - 5 = 0 \Leftrightarrow t = \frac{-1 + \sqrt{6}}{2}; \quad t = \frac{-1 - \sqrt{6}}{2} \text{ (loại).}$$

Giải ra, ta được $y = \log_2(\sqrt{6} - 1) - 1 \Rightarrow x = 2\log_2(\sqrt{6} - 1) - 1$.

- Với $x = -y - 1$, thay vào PT (2) ta được $4\cdot 2^{2y} - 5\cdot 2^y + 1 = 0$. Tìm được $y = 0 \Rightarrow x = -1$ hoặc $y = -2 \Rightarrow x = 1$.

Hệ PT đã cho có ba nghiệm $(x; y)$ là $(-1; 0)$, $(1; -2)$, $\bigl(2\log_2(\sqrt{6} - 1) - 1;\; \log_2(\sqrt{6} - 1) - 1\bigr)$. $\blacksquare$

**Thí dụ 2.** *Giải hệ phương trình*

$$\begin{cases} 3\log_{\frac{1}{2}}^2 x - \log_{\frac{1}{2}}^2 y = \log_{\sqrt{2}} x \cdot \log_2 y & (1) \\ 3^x + 3^y = 4. & (2) \end{cases}$$

**Lời giải.** Điều kiện $x > 0, \; y > 0$.

$$\text{PT (1)} \Leftrightarrow 3\log_2^2 x - \log_2^2 y - 2\log_2 x \log_2 y = 0 \Leftrightarrow (\log_2 x - \log_2 y)(3\log_2 x + \log_2 y) = 0$$

$$\Leftrightarrow y = x \quad \text{hoặc} \quad y = \frac{1}{x^3}.$$

- Với $y = x$, thay vào PT (2) được $x = y = \log_3 2$.
- Với $y = \dfrac{1}{x^3}$, thay vào PT (2): $3^x + 3^{\frac{1}{x^3}} = 4 \quad (3)$.

Ta có $x \ge 1 \Rightarrow 3^x + 3^{\frac{1}{x^3}} > 3 + 1 = 4$ và $0 < x < 1 \Rightarrow 3^x + 3^{\frac{1}{x^3}} > 1 + 3 = 4$.

Do đó PT (3) vô nghiệm. Hệ PT có một nghiệm $(x; y) = (\log_3 2; \log_3 2)$. $\blacksquare$

---

### 2. Phương pháp đặt ẩn số phụ

**Lưu ý.** Trong nhiều hệ phương trình, nếu đặt ẩn số phụ là các biểu thức có chứa $\log_a u(x)$ hoặc $a^{u(x)}$, ta sẽ thu được một hệ PT đại số thông thường với cách giải quen thuộc.

**Thí dụ 3.** *Giải hệ phương trình*

$$\begin{cases} \log_2 x + \log_2 y = 5 \\ \sqrt{\log_x 2} + \sqrt{\log_y 2} = \dfrac{3}{2}. \end{cases}$$

**Lời giải.** Điều kiện $x > 1, \; y > 1$. Hệ PT có thể viết thành

$$\begin{cases} \log_2 x + \log_2 y = 5 \\ \dfrac{1}{\sqrt{\log_2 x}} + \dfrac{1}{\sqrt{\log_2 y}} = \dfrac{3}{2}. \end{cases}$$

Đặt $a = \sqrt{\log_2 x}, \; b = \sqrt{\log_2 y} \; (a > 0, b > 0)$ ta được

$$\begin{cases} a^2 + b^2 = 5 \\ \dfrac{1}{a} + \dfrac{1}{b} = \dfrac{3}{2} \end{cases} \Leftrightarrow \begin{cases} (a+b)^2 - 2ab = 5 \\ \dfrac{a+b}{ab} = \dfrac{3}{2}. \end{cases}$$

Lại đặt $S = a + b, \; P = ab \; (S > 0, P > 0)$ ta được

$$\begin{cases} S^2 - 2P = 5 & (1) \\ P = \dfrac{2S}{3}. & (2) \end{cases}$$

Thay (2) vào (1) ta được $3S^2 - 4S - 15 = 0 \Leftrightarrow S = 3$; $S = -\dfrac{5}{3}$ (loại).

Với $S = 3$ thì $P = 2$ suy ra $(a; b) = (1; 2)$ hoặc $(a; b) = (2; 1)$.

Từ đó tính được $(x; y) = (2; 16)$ hoặc $(x; y) = (16; 2)$. $\blacksquare$

**Thí dụ 4.** *Giải hệ phương trình*

$$\begin{cases} 2^{x+1} + \sqrt{3 - 2^y} = 5 \\ 2^{y+1} + \sqrt{3 - 2^x} = 5. \end{cases}$$

**Lời giải.** Điều kiện $2^x \le 3, \; 2^y \le 3$. Đặt $a = \sqrt{3 - 2^x}, \; b = \sqrt{3 - 2^y} \; (a \ge 0, b \ge 0)$. Ta được hệ

$$\begin{cases} 2a^2 - b - 1 = 0 & (1) \\ 2b^2 - a - 1 = 0. & (2) \end{cases}$$

Trừ theo vế của (1) cho (2) ta được $2(a^2 - b^2) + a - b = 0 \Leftrightarrow (a - b)(2a + 2b + 1) = 0$.

Vì $a \ge 0, b \ge 0$ nên $2a + 2b + 1 > 0$, suy ra $a = b$.

Thay vào PT (1) ta được $2a^2 - a - 1 = 0 \Rightarrow a = 1$; $a = -\dfrac{1}{2}$ (loại).

Do đó $a = b = 1$. Hệ có nghiệm $(x; y) = (1; 1)$. $\blacksquare$

---

### 3. Phương pháp lôgarit hóa và mũ hóa

**Lưu ý.**
- Với PT dạng $a^{u(x,y)} b^{v(x,y)} = c \quad (1)$ ($0 < a \ne 1, b > 0, c > 0$) ta biến đổi như sau:

$$\text{PT (1)} \Leftrightarrow \log_a \left(a^{u(x,y)} b^{v(x,y)}\right) = \log_a c \Leftrightarrow u(x,y) + v(x,y)\log_a b = \log_a c.$$

- Với PT dạng $\log_{u(x,y)} v(x,y) = n \quad (2)$ ta biến đổi:

$$\text{PT (2)} \Leftrightarrow u^n(x,y) = v(x,y); \quad u(x,y) > 0; \; u(x,y) \ne 1.$$

Ta sẽ thu được một PT đại số thông thường.

**Thí dụ 5.** *Giải hệ phương trình*

$$\begin{cases} 3^{x-1} \cdot 4^{\frac{y+1}{y}} = 24 \\ 3^{y-1} \cdot 4^{\frac{x+1}{x}} = 24. \end{cases}$$

**Lời giải.** Điều kiện $x \ne 0, \; y \ne 0$. Hệ PT tương đương với

$$\begin{cases} 3^x \cdot 4^{\frac{1}{y}} = 18 & (1) \\ 3^y \cdot 4^{\frac{1}{x}} = 18. & (2) \end{cases}$$

Ta có PT (1) $\Leftrightarrow \log_3 \left(3^x \cdot 4^{\frac{1}{y}}\right) = \log_3 18 \Leftrightarrow x + \dfrac{2}{y}\log_3 2 = 2 + \log_3 2 \Leftrightarrow xy - (2 + \log_3 2)y + 2\log_3 2 = 0 \quad (3)$.

PT (2) $\Leftrightarrow xy - (2 + \log_3 2)x + 2\log_3 2 = 0 \quad (4)$.

Trừ theo vế của PT (3) cho PT (4) ta được $(2 + \log_3 2)(x - y) = 0 \Leftrightarrow x = y$.

Thay vào (3) ta có $x^2 - (2 + \log_3 2)x + 2\log_3 2 = 0 \Leftrightarrow x = 2$ hoặc $x = \log_3 2$.

Vậy hệ PT có hai nghiệm $(x; y)$ là $(2; 2)$, $(\log_3 2; \log_3 2)$. $\blacksquare$

**Thí dụ 6.** *Giải hệ phương trình*

$$\begin{cases} \log_{\sqrt{2}} \sqrt{y} = 2 + \log_{\frac{1}{2}} (x^2 - y) \\ \log_{\sqrt{2}} \sqrt{x} = 2 + \log_{\frac{1}{2}} (y^2 - x). \end{cases}$$

**Lời giải.** ĐK $x > 0, \; y > 0, \; x^2 - y > 0, \; y^2 - x > 0$. Hệ đã cho tương đương với

$$\begin{cases} \log_2 y + \log_2(x^2 - y) = 2 \\ \log_2 x + \log_2(y^2 - x) = 2 \end{cases} \Leftrightarrow \begin{cases} x^2 y - y^2 = 4 & (1) \\ y^2 x - x^2 = 4. & (2) \end{cases}$$

Trừ theo vế của (1) cho (2) và biến đổi, ta được $(x - y)(xy + x + y) = 0 \Leftrightarrow x = y$ (do $xy + x + y > 0$).

Thay vào (1) ta được $x^3 - x^2 - 4 = 0 \Leftrightarrow (x - 2)(x^2 + x + 2) = 0$.

*Đáp số.* Hệ có nghiệm $(x; y) = (2; 2)$. $\blacksquare$

---

### 4. Sử dụng sự biến thiên của hàm số

**Lưu ý.**
- Nếu hàm số $f(t)$ đồng biến (hoặc nghịch biến) và liên tục trong tập xác định thì $f(x) = f(y) \Leftrightarrow x = y$.
- Hệ PT dạng $\begin{cases} f(x) = g(y) \\ f(y) = g(x) \end{cases}$, trong đó các hàm số $f(t), g(t)$ cùng đồng biến (hoặc cùng nghịch biến) và liên tục trong tập xác định thì có thể suy ra $x = y$.

**Thí dụ 7.** *Giải hệ phương trình*

$$\begin{cases} e^x - e^y = x - y & (1) \\ \log_x 2 + \log_{\sqrt{2}}(xy) = 5. & (2) \end{cases}$$

**Lời giải.** Điều kiện $x > 0, \; y > 0, \; x \ne 1$.

PT (1) $\Leftrightarrow e^x - x = e^y - y \quad (3)$.

Xét hàm số $f(t) = e^t - t$ có $t > 0 \Rightarrow f'(t) = e^t - 1 > 0$. Hàm số $f(t)$ đồng biến khi $t > 0$.

Từ PT (3) có $f(x) = f(y) \Leftrightarrow x = y$.

Thay vào PT (2) ta được $\log_x 2 + \log_{\sqrt{2}} x^2 = 5 \Leftrightarrow \log_x 2 + 4\log_2 x = 5$.

Đặt $t = \log_2 x$, ta được

$$\frac{1}{t} + 4t = 5 \Leftrightarrow 4t^2 - 5t + 1 = 0 \Leftrightarrow t = 1; \quad t = \frac{1}{4}.$$

Từ đó suy ra $x = y = 2$; $x = y = \sqrt[4]{2}$. Hệ đã cho có hai nghiệm $(x; y)$ là $(2; 2)$, $(\sqrt[4]{2}; \sqrt[4]{2})$. $\blacksquare$

**Thí dụ 8.** *Giải hệ phương trình*

$$\begin{cases} x + \sqrt{x^2 + 1} = 3^y & (1) \\ y + \sqrt{y^2 + 1} = 3^x. \end{cases}$$

**Lời giải.** Xét các hàm số $f(t) = t + \sqrt{t^2 + 1}$; $g(t) = 3^t$.

Ta có $f'(t) = 1 + \dfrac{t}{\sqrt{t^2 + 1}} > 0$; $g'(t) = 3^t \ln 3 > 0$ với mọi $t \in \mathbb{R}$. Vậy $f(t)$ và $g(t)$ đồng biến trên $\mathbb{R}$.

Hệ PT có dạng $\begin{cases} f(x) = g(y) \\ f(y) = g(x). \end{cases}$

Nếu $x > y$ thì $f(x) > f(y) \Rightarrow g(y) > g(x) \Rightarrow y > x$ (mâu thuẫn).

Nếu $x < y$ thì $f(x) < f(y) \Rightarrow g(y) < g(x) \Rightarrow y < x$ (mâu thuẫn). Suy ra $x = y$.

Thay vào PT (1) ta được $x + \sqrt{x^2 + 1} = 3^x \Leftrightarrow 3^x\left(\sqrt{x^2 + 1} - x\right) = 1$.

Nhận thấy $x = 0$ thỏa mãn PT. Xét hàm số $q(x) = 3^x\left(\sqrt{x^2 + 1} - x\right)$.

Có $q'(x) = 3^x\left(\sqrt{x^2 + 1} - x\right)\left(\ln 3 - \dfrac{1}{\sqrt{x^2 + 1}}\right) > 0 \; (\forall x \in \mathbb{R})$ nên hàm số $q(x)$ đồng biến trên $\mathbb{R}$.

Vậy PT $q(x) = 1$ có nghiệm duy nhất $x = 0$. Hệ đã cho có một nghiệm $(x; y) = (0; 0)$. $\blacksquare$

---

### Bài tập

Giải các hệ phương trình sau:

1. $\begin{cases} 3^x + 2\sqrt{4 - 3^y} = 5 \\ 3^y + 2\sqrt{4 - 3^x} = 5. \end{cases}$

2. $\begin{cases} 5^{x-2} \cdot 8^{\frac{y-1}{y}} = 20 \\ 5^{y-2} \cdot 8^{\frac{x-1}{x}} = 20. \end{cases}$

3. $\begin{cases} e^x = 1 + y \\ e^y = 1 + x. \end{cases}$

4. $\begin{cases} \sqrt{x - 1} + \sqrt{2 - y} = 1 \\ 3\log_9(9x^2) - \log_3 y^3 = 3. \end{cases}$ *(Khối B – 2005)*

5. $\begin{cases} \log_2(x^2 + y^2) = 1 + \log_2(xy) \\ 3^{x^2 - xy + y^2} = 81. \end{cases}$ *(Khối A – 2009)*
