---
layout: thtt_article
title: "Bài toán cực trị của biểu thức chứa dấu căn"
slug: "01-bai-toan-cuc-tri-cua-bieu-thuc-chua-dau-can"
section: "Dành cho các bạn Trung học cơ sở"
author: "Phan Ngọc Thảo (Trường chuyên Lê Khiết, Quảng Ngãi)"
issue: 247
month: "01"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/247/01-bai-toan-cuc-tri-cua-bieu-thuc-chua-dau-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Chương I là chương khó của Đại số lớp 9, các bài toán tìm giá trị lớn nhất, nhỏ nhất có chứa dấu căn thường hay gặp trong các kỳ thi tuyển sinh vào lớp 10 và các kì thi Học sinh giỏi. Dưới đây là một số dạng toán thường gặp và một số vấn đề mà học sinh hay sai sót.

## A. Cơ sở lí thuyết

### I. Để chứng minh $\min P(x, y) = a$ ($a$ là hằng số)

Ta chứng minh hai phần:

1. $P(x, y) \ge a$ với mọi $x, y$.
2. Có $(x_0, y_0)$ sao cho $P(x_0, y_0) = a$.

Chứng minh tương tự với $\max P(x, y) = a$.

**Các dạng thường gặp:**

a) $P(x, y) = [Q(x, y)]^{2n} + a \ge a \quad (n \in \mathbb{N})$ $(*)$  
Nếu có $(x_0, y_0)$ sao cho $Q(x_0, y_0) = 0$ thì $\min P(x, y) = a$.

b) $P(x, y) = -[Q(x, y)]^{2n} + b \le b$ ($b$ là hằng số) $(**)$  
Nếu có $(x_0, y_0)$ sao cho $Q(x_0, y_0) = 0$ thì $\max P(x, y) = b$.

### II. Vận dụng việc tìm Min, Max vào bài toán có chứa dấu căn

1. Ở công thức $(*)$: nếu $a \ge 0$ thì $\min \sqrt{P(x, y)} = \sqrt{a}$.  
   Ở công thức $(**)$: nếu $P(x, y) \ge 0$ và $b \ge 0$ thì $\max \sqrt{P(x, y)} = \sqrt{b}$.
2. Vận dụng bất đẳng thức $|a| + |b| \ge |a + b|$. Dấu "=" xảy ra khi $ab \ge 0$.
3. Nếu $M > 0$, muốn tìm $\min, \max$ của $M$ ta tìm $\min, \max$ của $M^2$.

## B. Bài tập áp dụng

### Bài 1

Tìm $\min$ các biểu thức:

1. $D = \sqrt{(x - 1996)^2} + \sqrt{(x - 1997)^2}$ *(bản in gốc in nhầm dấu trừ giữa hai căn; lời giải dùng dấu cộng)*
2. $F = -\dfrac{1}{x + \sqrt{x} + 1}$.

**Hướng dẫn:**

**1.** $D = |x - 1996| + |x - 1997|$.

*Cách 1 (Xét các khoảng):*

- $x < 1996$: $D = 1996 - x + 1997 - x = 3993 - 2x > 1$.
- $1996 \le x \le 1997$: $D = 1$.
- $x > 1997$: $D = 2x - 3993 > 1$.

Do đó $D_{\min} = 1$ khi $1996 \le x \le 1997$.

*Cách 2 (Áp dụng bất đẳng thức $|a| + |b| \ge |a + b|$, dấu "=" xảy ra khi $ab \ge 0$):*

$$D = |x - 1996| + |1997 - x| \ge |x - 1996 + 1997 - x| = 1.$$

$D_{\min} = 1$ khi $(x - 1996)(1997 - x) \ge 0 \Leftrightarrow 1996 \le x \le 1997$.

*(Chú ý: $|x - 1997| = |1997 - x|$.)*

**2.** $F = -\dfrac{1}{x + \sqrt{x} + 1}$. Nhận xét: $x \ge 0$.

*Cách 1:* $F < 0$, để $F_{\min}$ thì $|F|_{\max}$, tức là $\dfrac{1}{x + \sqrt{x} + 1}$ đạt $\max \Rightarrow x + \sqrt{x} + 1$ đạt $\min \Rightarrow x$ đạt $\min$, mà $x \ge 0$ nên $x_{\min} = 0$.

Vậy $F_{\min} = -1$ khi $x = 0$.

*Cách 2:* $\dfrac{1}{x + \sqrt{x} + 1} \le 1$ vì $x \ge 0 \Rightarrow -\dfrac{1}{x + \sqrt{x} + 1} \ge -1$.

Vậy $F_{\min} = -1$ khi $x = 0$.

### Bài 2

Tìm $\max$ của biểu thức:

$$L = \frac{yz\sqrt{x - 1} + xz\sqrt{y - 2} + xy\sqrt{z - 3}}{xyz}.$$

**Hướng dẫn:**

Ta viết $L = \dfrac{\sqrt{x - 1}}{x} + \dfrac{\sqrt{y - 2}}{y} + \dfrac{\sqrt{z - 3}}{z}$ với điều kiện $x \ge 1, y \ge 2, z \ge 3$.

Áp dụng bất đẳng thức Cauchy cho hai số không âm $\left(\dfrac{a + b}{2} \ge \sqrt{ab};\ a \ge 0, b \ge 0;\ \text{dấu } = \text{ xảy ra khi } a = b\right)$:

$$\sqrt{x - 1} = \sqrt{1(x - 1)} \le \frac{1 + x - 1}{2} = \frac{x}{2},$$

$$\sqrt{y - 2} = \frac{1}{\sqrt{2}}\sqrt{2(y - 2)} \le \frac{1}{\sqrt{2}} \cdot \frac{2 + y - 2}{2} = \frac{y}{2\sqrt{2}},$$

$$\sqrt{z - 3} = \frac{1}{\sqrt{3}}\sqrt{3(z - 3)} \le \frac{1}{\sqrt{3}} \cdot \frac{3 + z - 3}{2} = \frac{z}{2\sqrt{3}}.$$

Do đó:

$$L \le \frac{x}{2x} + \frac{y}{2\sqrt{2}\,y} + \frac{z}{2\sqrt{3}\,z} = \frac{1}{2} + \frac{1}{2\sqrt{2}} + \frac{1}{2\sqrt{3}} = \frac{1}{2}\left(1 + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}}\right).$$

Vậy $L_{\max} = \dfrac{1}{2}\left(1 + \dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{3}}\right)$ khi $\begin{cases} x = 2 \\ y = 4 \\ z = 6. \end{cases}$

### Bài 3

Xét biểu thức:

$$P = \frac{1}{2(1 + \sqrt{a})} + \frac{1}{2(1 - \sqrt{a})} - \frac{a^2 + 2}{1 - a^3}.$$

a) Rút gọn $P$.  
b) Tìm $\min$ của $P$.

**Hướng dẫn:** Điều kiện $a \ge 0,\ a \ne 1$.

a) $P = -\dfrac{1}{a^2 + a + 1}$.

b) Rõ ràng $P < 0$, vậy $P_{\min}$ khi $|P|_{\max}$, tức là $a^2 + a + 1$ nhỏ nhất; mà $a \ge 0$ nên $\min(a^2 + a + 1) = 1$ khi $a = 0$.

Kết luận: $P_{\min} = -1$ khi $a = 0$.

*Chú ý:* Một số học sinh nhầm lẫn, quên điều kiện $a \ge 0$ nên đã giải:

$$P = -\frac{1}{\left(a + \frac{1}{2}\right)^2 + \frac{3}{4}} \ge -\frac{4}{3} \Rightarrow P_{\min} = -\frac{4}{3} \text{ khi } a = -\frac{1}{2} \quad \text{(sai!)}.$$

### Bài 4

Tìm $\min$ của các biểu thức:

a) $H = \dfrac{5 - 3x}{\sqrt{1 - x^2}}$  
b) $y = \sqrt{x + 2(1 + \sqrt{x + 1})} + \sqrt{x + 2(1 - \sqrt{x + 1})}$.

**Hướng dẫn:**

a) $H = \dfrac{5 - 3x}{\sqrt{1 - x^2}}$ xác định khi $-1 < x < 1 \Rightarrow H > 0$.

Ta có:

$$H^2 = \left(\frac{5 - 3x}{\sqrt{1 - x^2}}\right)^2 = \frac{25 - 30x + 9x^2}{1 - x^2} = \frac{9 - 30x + 25x^2 + 16 - 16x^2}{1 - x^2} = \frac{(3 - 5x)^2}{1 - x^2} + 16 \ge 16$$

(vì $1 - x^2 > 0$). Suy ra $H_{\min} = 4$ khi $x = \dfrac{3}{5}$.

b) $y = \sqrt{(\sqrt{x + 1} + 1)^2} + \sqrt{(\sqrt{x + 1} - 1)^2}$, điều kiện $x \ge -1$:

$$y = |\sqrt{x + 1} + 1| + |\sqrt{x + 1} - 1| = |\sqrt{x + 1} + 1| + |1 - \sqrt{x + 1}| \ge |\sqrt{x + 1} + 1 + 1 - \sqrt{x + 1}| = 2.$$

$$y_{\min} = 2 \Leftrightarrow (\sqrt{x + 1} + 1)(1 - \sqrt{x + 1}) \ge 0.$$

Vì $\sqrt{x + 1} + 1 > 0 \Rightarrow 1 - \sqrt{x + 1} \ge 0 \Leftrightarrow x \le 0$.

Vậy $y_{\min} = 2$ khi $-1 \le x \le 0$.

### Bài 5

a) $a$ và $b$ là 2 số cho trước với $a < b$ và $x$ là 1 số bất kì. Tìm $\min$ của:

$$S = |x - a| + |x - b|.$$

b) $a_1, a_2, \dots, a_n$ là $n$ số cho trước với $a_1 \le a_2 \le \dots \le a_n$ và $x$ là một số bất kì. Tìm $\min$ của:

$$S_n = |x - a_1| + |x - a_2| + \dots + |x - a_n|.$$

**Hướng dẫn:**

a) Ta phân biệt 3 trường hợp:

- Nếu $x < a$ ta có $S = a - x + b - x = b - a + 2(a - x) > b - a$ vì $a - x > 0$.
- Nếu $a \le x \le b$ ta có $S = x - a + b - x = b - a$.
- Nếu $x > b$ ta có $S = b - a + 2(x - b) > b - a$ vì $x - b > 0$.

Vậy $S_{\min} = b - a$ khi $a \le x \le b$.

b) Ta chia làm 2 trường hợp:

**Trường hợp $n = 2p$ (chẵn, $p \in \mathbb{N}^*$):**

Ta viết:

$$S_{2p} = \bigl(|x - a_1| + |x - a_{2p}|\bigr) + \bigl(|x - a_2| + |x - a_{2p - 1}|\bigr) + \dots + \bigl(|x - a_p| + |x - a_{p + 1}|\bigr).$$

Theo câu a), ta có:

- $\min(|x - a_1| + |x - a_{2p}|) = a_{2p} - a_1$ khi $a_1 \le x \le a_{2p}$,
- $\min(|x - a_2| + |x - a_{2p - 1}|) = a_{2p - 1} - a_2$ khi $a_2 \le x \le a_{2p - 1}$,
- $\dots$
- $\min(|x - a_p| + |x - a_{p + 1}|) = a_{p + 1} - a_p$ khi $a_p \le x \le a_{p + 1}$.

Vậy khi $x \in [a_p; a_{p + 1}] \subset \dots \subset [a_2; a_{2p - 1}] \subset [a_1; a_{2p}]$ thì:

$$\min S_{2p} = (a_{2p} - a_1) + (a_{2p - 1} - a_2) + \dots + (a_{p + 1} - a_p) = (a_{2p} + a_{2p - 1} + \dots + a_{p + 1}) - (a_1 + a_2 + \dots + a_p).$$

**Trường hợp $n = 2p + 1$ (lẻ):**

Tương tự như trên, ta viết:

$$S_{2p + 1} = \bigl(|x - a_1| + |x - a_{2p + 1}|\bigr) + \bigl(|x - a_2| + |x - a_{2p}|\bigr) + \dots + \bigl(|x - a_p| + |x - a_{p + 2}|\bigr) + |x - a_{p + 1}|,$$

và:

$$\min S_{2p + 1} = (a_{2p + 1} + a_{2p} + \dots + a_{p + 2}) - (a_1 + a_2 + \dots + a_p)$$

khi $x = a_{p + 1}$ ($a_{p + 1}$ là số hạng đứng giữa).

*Người viết bài này hy vọng làm sáng tỏ một phần nào những thắc mắc về các bài toán cực trị vốn rất phong phú và phức tạp.*
