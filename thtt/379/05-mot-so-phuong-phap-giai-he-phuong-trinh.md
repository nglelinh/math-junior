---
layout: thtt_article
title: "Một số phương pháp giải hệ phương trình"
slug: "05-mot-so-phuong-phap-giai-he-phuong-trinh"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Minh Nhiên (GV THPT Quế Võ 1, Bắc Ninh)"
issue: 379
month: "01"
year: 2009
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/379/05-mot-so-phuong-phap-giai-he-phuong-trinh/
---

Trong các đề thi tuyển sinh Đại học, Cao đẳng nhiều năm gần đây, bài toán giải hệ phương trình (HPT) xuất hiện khá thường xuyên. Bên cạnh các hệ đối xứng loại 1 và loại 2 quen thuộc, bài viết này giới thiệu thêm một số dạng hệ phương trình và phương pháp giải hiệu quả.

### I. Phương pháp biến đổi tương đương

Phương pháp này dựa vào kĩ năng biến đổi đồng nhất và phân tích nhân tử nhằm đưa một phương trình của hệ về dạng đơn giản (rút ẩn này theo ẩn kia) rồi thế vào phương trình còn lại.

#### Loại 1. Một phương trình bậc nhất đối với một ẩn ($x$ hoặc $y$)

**Thí dụ 1.** *Giải hệ phương trình*

$$\begin{cases} x^2(y + 1)(x + y + 1) = 3x^2 - 4x + 1 & (1) \\ xy + x + 1 = x^2. & (2) \end{cases}$$

**Lời giải.** Nhận thấy $x = 0$ không thoả mãn $(2)$. Với $x \ne 0$, từ $(2)$ rút ra $y + 1 = \dfrac{x^2 - 1}{x}$, thế vào $(1)$:

$$x^2 \cdot \frac{x^2 - 1}{x}\left(x + \frac{x^2 - 1}{x}\right) = 3x^2 - 4x + 1 \Rightarrow (x^2 - 1)(2x^2 - 1) = (x - 1)(3x - 1)$$

$$\Leftrightarrow (x - 1)(2x^3 + 2x^2 - x - 1) = (x - 1)(3x - 1) \Leftrightarrow (x - 1)(2x^3 + 2x^2 - 4x) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = 0 \text{ (loại)} \\ x = 1 \\ x = -2. \end{array}\right.$$

Hệ có hai nghiệm $(x; y)$ là $(1; -1)$ và $\left(-2; -\dfrac{5}{2}\right)$.

#### Loại 2. Một phương trình đưa được về tích các phương trình bậc nhất hai ẩn

**Thí dụ 2.** *Giải hệ phương trình*

$$\begin{cases} xy + x + y = x^2 - 2y^2 & (1) \\ x\sqrt{2y} - y\sqrt{x - 1} = 2x - 2y. & (2) \end{cases}$$

**Lời giải.** Điều kiện $x \ge 1$; $y \ge 0$. Biến đổi phương trình $(1)$:

$$x^2 - xy - 2y^2 - (x + y) = 0 \Leftrightarrow (x + y)(x - 2y - 1) = 0.$$

Do $x + y > 0$ nên $x - 2y - 1 = 0 \Leftrightarrow x = 2y + 1$. Thế vào $(2)$ và thu gọn được:

$$(y + 1)\bigl(\sqrt{2y} - 2\bigr) = 0 \Leftrightarrow y = 2 \text{ (do } y \ge 0\text{)} \Rightarrow x = 5.$$

Hệ có nghiệm duy nhất $(x; y) = (5; 2)$.

#### Loại 3. Một phương trình là bậc hai theo một ẩn (xem ẩn kia là tham số)

**Thí dụ 3.** *Giải hệ phương trình*

$$\begin{cases} y^2 = (5x + 4)(4 - x) & (1) \\ y^2 - 5x^2 - 4xy + 16x - 8y + 16 = 0. & (2) \end{cases}$$

**Lời giải.** Viết lại $(2)$ theo ẩn $y$:

$$y^2 - (4x + 8)y - 5x^2 + 16x + 16 = 0.$$

Tính $\Delta' = (2x + 4)^2 + 5x^2 - 16x - 16 = 9x^2$, suy ra $y = 5x + 4$ hoặc $y = 4 - x$.

- Với $y = 5x + 4$, thế vào $(1)$: $(5x + 4)^2 = (5x + 4)(4 - x) \Leftrightarrow x = -\dfrac{4}{5} \Rightarrow y = 0$ hoặc $x = 0 \Rightarrow y = 4$.
- Với $y = 4 - x$, thế vào $(1)$: $(4 - x)^2 = (5x + 4)(4 - x) \Leftrightarrow x = 4 \Rightarrow y = 0$ hoặc $x = 0 \Rightarrow y = 4$.

Hệ có ba nghiệm $(x; y)$ là $(0; 4)$, $(4; 0)$ và $\left(-\dfrac{4}{5}; 0\right)$.

### II. Phương pháp đặt ẩn phụ

Mấu chốt của phương pháp này là phát hiện các biểu thức lặp lại $u = f(x, y)$, $v = g(x, y)$ xuất hiện trực tiếp hoặc sau vài phép biến đổi đồng nhất, chia cho biểu thức khác $0$.

**Thí dụ 4.** *Giải hệ phương trình*

$$\begin{cases} x^2 + 1 + y(y + x) = 4y & (1) \\ (x^2 + 1)(y + x - 2) = y. & (2) \end{cases}$$

**Lời giải.** Dễ thấy $y = 0$ không thoả mãn $(1)$. Chia hai vế của cả hai phương trình cho $y$:

$$\begin{cases} \dfrac{x^2 + 1}{y} + y + x = 4 \\ \left(\dfrac{x^2 + 1}{y}\right)(y + x - 2) = 1. \end{cases}$$

Đặt $u = \dfrac{x^2 + 1}{y}$ và $v = y + x - 2$, ta có hệ $\begin{cases} u + v = 2 \\ uv = 1 \end{cases} \Rightarrow u = v = 1$.

Suy ra $\begin{cases} x^2 + 1 = y \\ x + y = 3 \end{cases}$, giải được hai nghiệm $(x; y)$ là $(1; 2)$ và $(-2; 5)$.

**Thí dụ 5.** *Giải hệ phương trình*

$$\begin{cases} 4xy + 4(x^2 + y^2) + \dfrac{3}{(x + y)^2} = 7 \\ 2x + \dfrac{1}{x + y} = 3. \end{cases}$$

**Lời giải.** Điều kiện $x + y \ne 0$. Biến đổi hệ về dạng:

$$\begin{cases} 3(x + y)^2 + (x - y)^2 + \dfrac{3}{(x + y)^2} = 7 \\ x + y + \dfrac{1}{x + y} + x - y = 3. \end{cases}$$

Đặt $u = x + y + \dfrac{1}{x + y}$ ($|u| \ge 2$) và $v = x - y$, hệ trở thành:

$$\begin{cases} 3u^2 + v^2 = 13 \\ u + v = 3. \end{cases}$$

Giải ra được $u = 2$, $v = 1$ (do $|u| \ge 2$). Từ đó $\begin{cases} x + y + \dfrac{1}{x + y} = 2 \\ x - y = 1 \end{cases} \Leftrightarrow \begin{cases} x + y = 1 \\ x - y = 1 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 0. \end{cases}$

### III. Phương pháp hàm số

#### Loại 1. Một phương trình có dạng $f(x) = f(y)$ với $f$ đơn điệu trên miền xác định của $x, y$

**Thí dụ 6.** *Giải hệ phương trình*

$$\begin{cases} x^3 - 5x = y^3 - 5y & (1) \\ x^8 + y^4 = 1. & (2) \end{cases}$$

**Lời giải.** Từ $(2)$ suy ra $x^8 \le 1$ và $y^4 \le 1$, hay $|x| \le 1$, $|y| \le 1$.

Xét hàm số $f(t) = t^3 - 5t$ trên $[-1; 1]$ có $f'(t) = 3t^2 - 5 < 0$ với mọi $t \in [-1; 1]$. Do $f(t)$ nghịch biến nên từ $(1)$ suy ra $x = y$. Thay vào $(2)$ được $x^8 + x^4 - 1 = 0$. Đặt $a = x^4 \ge 0$, giải được $a = \dfrac{-1 + \sqrt{5}}{2}$, suy ra

$$y = x = \pm\sqrt[4]{\frac{-1 + \sqrt{5}}{2}}.$$

#### Loại 2. Hệ đối xứng loại hai dẫn đến phương trình $f(x) = 0$ hoặc $f(x) = f(y)$ với $f$ đơn điệu

**Thí dụ 7.** *Giải hệ phương trình*

$$\begin{cases} x + \sqrt{x^2 - 2x + 2} = 3^{y - 1} + 1 \\ y + \sqrt{y^2 - 2y + 2} = 3^{x - 1} + 1. \end{cases}$$

**Lời giải.** Đặt $a = x - 1$, $b = y - 1$, hệ trở thành:

$$\begin{cases} a + \sqrt{a^2 + 1} = 3^b & (1) \\ b + \sqrt{b^2 + 1} = 3^a. & (2) \end{cases}$$

Trừ theo vế $(1)$ và $(2)$:

$$a + \sqrt{a^2 + 1} + 3^a = b + \sqrt{b^2 + 1} + 3^b. \qquad (3)$$

Xét $f(t) = t + \sqrt{t^2 + 1} + 3^t$, có $f'(t) = \dfrac{\sqrt{t^2 + 1} + t}{\sqrt{t^2 + 1}} + 3^t \ln 3 > 0$ với mọi $t \in \mathbb{R}$ (vì $\sqrt{t^2 + 1} > |t| \ge -t$). Do đó $f$ đồng biến trên $\mathbb{R}$, nên $(3) \Leftrightarrow a = b$.

Thay vào $(1)$ được $a + \sqrt{a^2 + 1} = 3^a$ $(4)$. Vì $a + \sqrt{a^2 + 1} > 0$, lấy lôgarit tự nhiên hai vế:

$$\ln\bigl(a + \sqrt{a^2 + 1}\bigr) - a\ln 3 = 0.$$

Xét $g(a) = \ln\bigl(a + \sqrt{a^2 + 1}\bigr) - a\ln 3$, có $g'(a) = \dfrac{1}{\sqrt{a^2 + 1}} - \ln 3 < 1 - \ln 3 < 0$ với mọi $a \in \mathbb{R}$. Vậy $g$ nghịch biến trên $\mathbb{R}$, lại có $g(0) = 0$ nên $a = 0$ là nghiệm duy nhất. Suy ra hệ ban đầu có nghiệm duy nhất $(x; y) = (1; 1)$.

### IV. Phương pháp đánh giá

**Thí dụ 8.** *Giải hệ phương trình*

$$\begin{cases} x + \dfrac{2xy}{\sqrt[3]{x^2 - 2x + 9}} = x^2 + y \\ y + \dfrac{2xy}{\sqrt[3]{y^2 - 2y + 9}} = y^2 + x. \end{cases}$$

**Lời giải.** Cộng theo vế hai phương trình của hệ:

$$\frac{2xy}{\sqrt[3]{x^2 - 2x + 9}} + \frac{2xy}{\sqrt[3]{y^2 - 2y + 9}} = x^2 + y^2. \qquad (1)$$

Ta có $\sqrt[3]{x^2 - 2x + 9} = \sqrt[3]{(x - 1)^2 + 8} \ge 2$, suy ra

$$\frac{2xy}{\sqrt[3]{x^2 - 2x + 9}} \le \frac{2|xy|}{\sqrt[3]{x^2 - 2x + 9}} \le \frac{2|xy|}{2} = |xy|.$$

Tương tự $\dfrac{2xy}{\sqrt[3]{y^2 - 2y + 9}} \le |xy|$. Mặt khác theo bất đẳng thức Cauchy, $x^2 + y^2 \ge 2|xy|$, nên $\text{VT}(1) \le \text{VP}(1)$. Dấu bằng xảy ra khi và chỉ khi $x = y = 1$ hoặc $x = y = 0$. Thử lại, hệ có hai nghiệm $(0; 0)$ và $(1; 1)$.

**Thí dụ 9.** *Giải hệ phương trình*

$$\begin{cases} y = -x^3 + 3x + 4 \\ x = 2y^3 - 6y - 2. \end{cases}$$

**Lời giải.** Biến đổi hệ về dạng tương đương:

$$\begin{cases} y - 2 = -(x + 1)^2(x - 2) & (1) \\ x - 2 = 2(y + 1)^2(y - 2). & (2) \end{cases}$$

- Nếu $x > 2$ thì từ $(1)$ suy ra $y - 2 < 0$, mâu thuẫn với $(2)$ (vì từ $(2)$ ta có $x - 2$ và $y - 2$ cùng dấu).
- Tương tự, nếu $x < 2$ cũng dẫn đến vô lí.

Vậy hệ có nghiệm duy nhất $x = y = 2$.

---

### Bài tập tự luyện

Giải các hệ phương trình sau:

1. $\begin{cases} xy - 3x - 2y = 16 \\ x^2 + y^2 - 2x - 4y = 33 \end{cases}$
2. $\begin{cases} x^3(2 + 3y) = 8 \\ x(y^3 - 2) = 6 \end{cases}$
3. $\begin{cases} x^2 + 3y = 9 \\ y^4 + 4(2x - 3)y^2 - 48y - 48x + 155 = 0 \end{cases}$
4. $\begin{cases} 2(x^3 + 2x - y - 1) = x^2(y + 1) \\ y^3 + 4x + 1 + \ln(y^2 + 2x) = 0 \end{cases}$
5. $\begin{cases} \sqrt{x} + \sqrt{x + 2} + \sqrt{x + 4} = \sqrt{y - 1} + \sqrt{y - 3} + \sqrt{y - 5} \\ x + y + x^2 + y^2 = 44 \end{cases}$
6. $\begin{cases} x^3 + y^2 = 2 \\ x^2 + xy + y^2 - y = 0. \end{cases}$

> *Thông báo của Tòa soạn:* Thể theo yêu cầu bạn đọc, bắt đầu từ số 380 (tháng 2 năm 2009), tạp chí sẽ đăng các chuyên đề môn Vật lí giúp các bạn ôn thi tốt nghiệp THPT và chuẩn bị thi vào các trường Đại học. Rất mong các bạn đọc hưởng ứng và viết bài cho chuyên mục này. — *THTT*
