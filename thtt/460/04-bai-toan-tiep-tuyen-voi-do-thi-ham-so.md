---
layout: thtt_article
title: "Bài toán tiếp tuyến với đồ thị hàm số"
slug: "04-bai-toan-tiep-tuyen-voi-do-thi-ham-so"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Lê Ngô Nhật Huy"
issue: 460
month: "10"
year: 2015
magazine_pages: "7–8, tiếp tr. 9"
pages: "7–9"
lang: vi
permalink: /thtt/460/04-bai-toan-tiep-tuyen-voi-do-thi-ham-so/
---

*LÊ NGÔ NHẬT HUY (GV THPT Lạc Long Quân, TP. Bến Tre)*

Cho hàm số $y = f(x)$ $(C)$ và điểm $M(x_0; f(x_0)) \in (C)$. Tiếp tuyến với đồ thị $(C)$ tại $M$ có phương trình:

$$y - f(x_0) = f'(x_0)(x - x_0).$$

### Thí dụ 1.
*Cho hàm số $y = x^2 - 4x + 3$ $(C)$. Viết PT tiếp tuyến với $(C)$ tại các giao điểm của $(C)$ với trục hoành.*

**Lời giải.** Hoành độ giao điểm với $Ox$: $x^2 - 4x + 3 = 0 \Leftrightarrow x = 1$ hoặc $x = 3$. Với $y' = 2x - 4$:
- Tại $M(1; 0)$: $y = -2(x - 1) \Leftrightarrow y = -2x + 2$.
- Tại $N(3; 0)$: $y = 2(x - 3) \Leftrightarrow y = 2x - 6$.

## 1. Tiếp tuyến có hệ số góc $k$ cho trước

- **Phương pháp 1:** Giải $f'(x_0) = k$ tìm hoành độ tiếp điểm $x_0$, rồi viết tiếp tuyến tại $M(x_0; f(x_0))$.
- **Phương pháp 2:** Viết $y = g(x) = kx + b$, giải điều kiện tiếp xúc $\begin{cases} f(x_0) = g(x_0) \\ f'(x_0) = g'(x_0) \end{cases}$ để tìm $b$.

### Thí dụ 2.
*Cho $y = \dfrac{2x + 1}{x - 1}$ $(C)$ và $(d): y = -3x + 11$. Viết PT tiếp tuyến với $(C)$ song song với $(d)$.*

**Lời giải.** Ta có $y' = \dfrac{-3}{(x - 1)^2} = -3 \Leftrightarrow (x - 1)^2 = 1 \Leftrightarrow x_0 = 0$ hoặc $x_0 = 2$.
- Với $x_0 = 0 \Rightarrow y_0 = -1$: tiếp tuyến $y = -3x - 1$ (nhận).
- Với $x_0 = 2 \Rightarrow y_0 = 5$: tiếp tuyến $y = -3x + 11$ (loại vì trùng với $(d)$).

Vậy tiếp tuyến cần tìm là $y = -3x - 1$.

### Thí dụ 3.
*Cho $y = \sqrt{x^2 - 2x}$ $(C)$ và $(d): y = 2x + 1$. Viết PT tiếp tuyến $(d')$ với $(C)$ song song với $(d)$.*

**Lời giải.** $(d')$ có dạng $y = 2x + b$ ($b \ne 1$). Điều kiện tiếp xúc:

$$\begin{cases} \sqrt{x^2 - 2x} = 2x + b & (1) \\ \dfrac{x - 1}{\sqrt{x^2 - 2x}} = 2. & (2) \end{cases}$$

Từ (2) suy ra $3x^2 - 6x - 1 = 0$ với $x \ge 1 \Leftrightarrow x = 1 + \dfrac{2}{3}\sqrt{3}$. Thay vào (1) thu được $b = -2 - \sqrt{3} \ne 1$. Vậy tiếp tuyến là $y = 2x - 2 - \sqrt{3}$.

## 2. Tiếp tuyến đi qua điểm $A(\alpha; \beta)$ cho trước (hoặc phải tìm)

- **Phương pháp 1:** Giải $\beta - f(x_0) = f'(x_0)(\alpha - x_0)$ tìm $x_0$.
- **Phương pháp 2:** Viết $y - \beta = k(x - \alpha)$ rồi dùng điều kiện tiếp xúc tìm $k$.

### Thí dụ 4.
*Cho $y = x^2 - 4x + 1$ $(C)$. Viết PT tiếp tuyến $(T)$ với $(C)$ kẻ từ $A(2; -6)$.*

**Lời giải.** $(T): y = kx - 2k - 6$ tiếp xúc $(C)$ khi $\begin{cases} x^2 - 4x + 1 = kx - 2k - 6 \\ 2x - 4 = k. \end{cases}$ Thế $k = 2x - 4$ được $x^2 - 4x + 1 = 0 \Leftrightarrow x = 2 \pm \sqrt{3}$, tương ứng $k = \pm 2\sqrt{3}$. Vậy có hai tiếp tuyến: $y = 2\sqrt{3}x - 4\sqrt{3} - 6$ và $y = -2\sqrt{3}x + 4\sqrt{3} - 6$.

### Thí dụ 5.
*Cho $y = x^2 - 2x + 2$ $(C)$ và $(d): x = 1$. Tìm $A \in (d)$ sao cho từ $A$ kẻ được hai tiếp tuyến vuông góc với nhau đến $(C)$.*

**Lời giải.** Gọi $A(1; a) \in (d)$. Tiếp tuyến tại $x_0$ đi qua $A$ khi $x_0^2 - 2x_0 + a = 0$ $(*)$. Hai tiếp tuyến vuông góc khi $(*)$ có hai nghiệm $x_1, x_2$ thỏa mãn $y'(x_1)y'(x_2) = -1 \Leftrightarrow 4x_1x_2 - 4(x_1 + x_2) + 5 = 0 \Leftrightarrow 4a - 3 = 0 \Leftrightarrow a = \dfrac{3}{4}$. Vậy $A\left(1; \dfrac{3}{4}\right)$.

### Thí dụ 6.
*Cho $y = x^3 - 3x^2 + x + 2$ $(C)$. Tìm $A \in (C)$ sao cho từ $A$ chỉ kẻ được duy nhất một tiếp tuyến đến $(C)$.*

**Lời giải.** Ta có $y' = 3x^2 - 6x + 1,\; y'' = 6x - 6$; điểm uốn $I(1; 1)$. Dời trục về $I$ theo phép tịnh tiến $x = X + 1,\; y = Y + 1$, phương trình trở thành $Y = X^3 - 2X$.

Đặt $A(a; a^3 - 2a) \in (C)$. Tiếp tuyến tại $X_0$ đi qua $A$ khi $(a - X_0)(2X_0^2 - aX_0 - a^2) = 0 \Leftrightarrow X_0 = a$ hoặc $X_0 = -\dfrac{a}{2}$. Để chỉ có duy nhất một tiếp tuyến thì $a = -\dfrac{a}{2} \Leftrightarrow a = 0 \Rightarrow A \equiv I(1; 1)$.

---

### BÀI TẬP LUYỆN TẬP

1. Cho $y = x^3 - x^2 + 2x + 1$ $(C)$. Chứng minh trên $(C)$ không tồn tại hai điểm mà tiếp tuyến tại hai điểm đó vuông góc với nhau.
2. Cho $y = x^4 - 5x^2 - x + 8$ $(C)$. Viết PT tiếp tuyến với $(C)$ tại các giao điểm của $(C)$ với $y = -x + 4$.
3. *(Khối B – 2008)* Cho $y = 4x^3 - 6x^2 + 1$ $(C)$. Viết PT tiếp tuyến với $(C)$ đi qua $M(-1; -9)$.
4. *(Khối B – 2004)* Cho $y = \dfrac{1}{3}x^3 - 2x^2 + 3x$ $(C)$. Viết PT tiếp tuyến $\Delta$ tại điểm uốn và chứng minh $\Delta$ là tiếp tuyến có hệ số góc nhỏ nhất.
5. Cho $y = \dfrac{x^2 + x - 1}{x + 2}$ $(C)$. Viết PT tiếp tuyến với $(C)$ vuông góc với tiệm cận xiên.
6. Cho $y = -x^3 + 3x^2 - 2$ $(C)$. Tìm trên đường thẳng $y = 2$ các điểm kẻ được ba tiếp tuyến đến $(C)$.
