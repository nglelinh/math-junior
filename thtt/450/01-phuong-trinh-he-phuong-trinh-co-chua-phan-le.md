---
layout: thtt_article
title: "Phương trình, hệ phương trình có chứa phần lẻ"
slug: "01-phuong-trinh-he-phuong-trinh-co-chua-phan-le"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hồng Phong (GV THPT Tiên Du 1, Bắc Ninh)"
issue: 450
month: "12"
year: 2014
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/450/01-phuong-trinh-he-phuong-trinh-co-chua-phan-le/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Để giải được các PT, HPT có chứa phần nguyên, phần lẻ (phần phân) đòi hỏi chúng ta phải nắm vững các tính chất của phần nguyên cũng như phần lẻ. Sau đây, chúng tôi xin giới thiệu tới các bạn một số tính chất của phần lẻ cùng các thí dụ có vận dụng các tính chất này.*

## A. Một số tính chất của phần lẻ

Trước tiên xin nhắc lại một vài tính chất (TC) của phần lẻ: Với $x, y$ là số thực, $m; n$ là các số nguyên, kí hiệu phần nguyên của $x$ là $[x]$, phần lẻ của $x$ là $\{x\} = x - [x]$, $\mathbb{Z}$ là tập hợp các số nguyên.

### Tính chất

1. $0 \le \{x\} < 1$.
2. Với $n \ge 1$ thì $0 \le [n\{x\}] \le n - 1$.
3. $\{n + x\} = \{x\}$.
4. $\{nx\} = \{n\{x\}\}$.
5. Với $x \in \mathbb{Z}$ thì $\{x\} = \{-x\} = 0$.
   Với $x \notin \mathbb{Z}$ thì $\{x\} + \{-x\} = 1$.
6. $\{x\} = \{y\} \Leftrightarrow x - y \in \mathbb{Z}$.

*Mở rộng:* với $m \ge 1;\, n \ge 1$:
- a) Với $k \in \mathbb{Z};\, -n + 1 \le k \le m - 1$ và $m\{x\} - n\{y\} = k$ thì $mx - ny \in \mathbb{Z}$.
  Nếu $mx - ny \in \mathbb{Z}$ thì $m\{x\} - n\{y\} \in \{-n + 1; -n + 2; \dots; m - 1\}$.
- b) Với $k \in \mathbb{Z};\, 0 \le k \le m + n - 1$ và $m\{x\} + n\{y\} = k$ thì $mx + ny \in \mathbb{Z}$.
  Nếu $mx + ny \in \mathbb{Z}$ thì $m\{x\} + n\{y\} \in \{0; 1; \dots; m + n - 1\}$.
- c) Với $k \in \mathbb{Z};\, -n + 1 \le k \le m - 1$ và $\{x_1\} + \{x_2\} + \dots + \{x_m\} - \{y_1\} - \{y_2\} - \dots - \{y_n\} = k$ thì $x_1 + x_2 + \dots + x_m - y_1 - y_2 - \dots - y_n \in \mathbb{Z}$.
  Nếu $x_1 + x_2 + \dots + x_m - y_1 - y_2 - \dots - y_n \in \mathbb{Z}$ thì $\{x_1\} + \dots + \{x_m\} - \{y_1\} - \dots - \{y_n\} \in \{-n + 1; -n + 2; \dots; m - 1\}$.

7. a) $\{x_1\} + \{x_2\} + \dots + \{x_n\} - n + 1 \le \{x_1 + x_2 + \dots + x_n\} \le \{x_1\} + \{x_2\} + \dots + \{x_n\}$.
   Đẳng thức xảy ra ở BĐT vế trái, vế phải lần lượt là $[\{x_1\} + \dots + \{x_n\}] = n - 1$ và $[\{x_1\} + \dots + \{x_n\}] = 0$.
   b) $\{x\} - \{y\} \le \{x - y\} \le \{x\} - \{y\} + 1$.
   Đẳng thức xảy ra ở BĐT vế trái, vế phải lần lượt là $[\{x\} - \{y\}] = 0$ và $[\{x\} - \{y\}] = -1$.
8. Với $n \ge 1$ ta có:
   $$\{x\} + \left\{x + \frac{1}{n}\right\} + \dots + \left\{x + \frac{n - 1}{n}\right\} - \frac{n - 1}{2} = \{nx\}.$$

### Chứng minh

**6.** Giả sử $\{x\} = \{y\}$ ta có $x - y = [x] + \{x\} - [y] - \{y\} = [x] - [y] \in \mathbb{Z}$.
Giả sử $x - y \in \mathbb{Z}$ thì $\{x\} - \{y\} = x - y - [x] + [y] \in \mathbb{Z}$ (1).
Do $0 \le \{x\}; \{y\} < 1$ nên $-1 < \{x\} - \{y\} < 1$ (2). Từ (1), (2) suy ra $\{x\} - \{y\} = 0 \Rightarrow \{x\} = \{y\}$.

*Mở rộng a):*
- Với $m\{x\} - n\{y\} = k$ thì $mx - ny = m[x] - n[y] + m\{x\} - n\{y\} = m[x] - n[y] + k \in \mathbb{Z}$.
- Nếu $mx - ny \in \mathbb{Z}$ thì $m\{x\} - n\{y\} = mx - ny - m[x] + n[y] \in \mathbb{Z}$ (1). Do $0 \le \{x\}, \{y\} < 1$ nên $-n < m\{x\} - n\{y\} < m$ (2). Từ (1) và (2) suy ra $m\{x\} - n\{y\} \in \{-n + 1; -n + 2; \dots; m - 1\}$.

**7. a)** Ta có:
$$\{x_1 + \dots + x_n\} = (x_1 + \dots + x_n) - [x_1 + \dots + x_n] = \{x_1\} + \dots + \{x_n\} - [\{x_1\} + \dots + \{x_n\}] \tag{1}$$
Do $0 \le \{x_i\} < 1$ nên $0 \le \{x_1\} + \dots + \{x_n\} < n \Rightarrow 0 \le [\{x_1\} + \dots + \{x_n\}] \le n - 1$ (2).
Từ (1) và (2) suy ra TC7a.

*Nhận xét:* Biểu thức $\{x_1 + \dots + x_n\} - \{x_1\} - \dots - \{x_n\}$ nhận các giá trị $-n + 1; -n + 2; \dots; 0$. Tổng quát, biểu thức $\{x_1 + \dots + x_m - y_1 - \dots - y_n\} - \{x_1\} - \dots - \{x_m\} + \{y_1\} + \dots + \{y_n\}$ nhận các giá trị $-m + 1; -m + 2; \dots; n$.

## B. Một số thí dụ

**Thí dụ 1.** *Giải phương trình*
$$\left(\left\{\frac{x}{3}\right\} + \left\{\frac{x + 1}{3}\right\} + \left\{\frac{x + 2}{3}\right\} - 1\right)[x] + [2x] = 6{,}2.$$

**Lời giải.** Theo TC8 ta có $\left\{\dfrac{x}{3}\right\} + \left\{\dfrac{x}{3} + \dfrac{1}{3}\right\} + \left\{\dfrac{x}{3} + \dfrac{2}{3}\right\} - \dfrac{3 - 1}{2} = \left\{3\cdot\dfrac{x}{3}\right\} = \{x\}$.
PT $\Leftrightarrow \{x\}[x] + [2x] = 6{,}2 \Leftrightarrow \{x\}[x] + 2[x] + [2\{x\}] = 6{,}2$ (1).

- **TH1:** $0 \le \{x\} < \dfrac{1}{2}$ (2) thì $[2\{x\}] = 0$.
  PT(1) $\Leftrightarrow \{x\} = \dfrac{6{,}2 - 2[x]}{[x]}$ (3). Do (2) nên $0 \le \dfrac{6{,}2 - 2[x]}{[x]} < \dfrac{1}{2} \Leftrightarrow 2{,}48 < [x] < 3{,}1 \Leftrightarrow [x] = 3$.
  Thay $[x] = 3$ vào (3) được $\{x\} = \dfrac{0{,}2}{3} \Rightarrow x = 3 + \dfrac{0{,}2}{3} = \dfrac{46}{15}$.
- **TH2:** $\dfrac{1}{2} \le \{x\} < 1$ thì $[2\{x\}] = 1$.
  PT(1) $\Leftrightarrow \{x\} = \dfrac{5{,}2 - 2[x]}{[x]}$. Giải tương tự TH1 ta được $x = 2{,}6$.

Vậy PT có hai nghiệm $x = \dfrac{46}{15}$ và $x = 2{,}6$.

---

**Thí dụ 2.** *Giải phương trình*
$$\{\sqrt{1 + x}\} = \{0{,}5 - \sqrt{3 - x}\} \tag{1}$$

**Lời giải.** ĐK: $-1 \le x \le 3$. Theo TC6 thì PT(1) $\Leftrightarrow A = \sqrt{x + 1} + \sqrt{3 - x} - 0{,}5 \in \mathbb{Z}$.
Có $(\sqrt{x + 1} + \sqrt{3 - x})^2 = 4 + 2\sqrt{(x + 1)(3 - x)}$. Theo BĐT Cauchy thì $0 \le 2\sqrt{(x + 1)(3 - x)} \le 4$.
Suy ra $4 \le (\sqrt{x + 1} + \sqrt{3 - x})^2 \le 8 \Rightarrow 2 \le \sqrt{x + 1} + \sqrt{3 - x} \le 2\sqrt{2} \Rightarrow 1{,}5 \le A \le 2\sqrt{2} - 0{,}5 \approx 2{,}3$.
Do vậy $\sqrt{x + 1} + \sqrt{3 - x} - 0{,}5 = 2 \Leftrightarrow \sqrt{x + 1} + \sqrt{3 - x} = \dfrac{5}{2} \Leftrightarrow x = 1 \pm \dfrac{5\sqrt{7}}{8}$.
Vậy PT(1) có hai nghiệm $x = 1 \pm \dfrac{5\sqrt{7}}{8}$.

---

**Thí dụ 3.** *Giải phương trình*
$$\frac{\{x\} + \{4x\}}{\{4x\} + \{6x\} + 2} = \frac{[x]^2 - 2[x] + 3}{[x]^2 + 2} \tag{1}$$

**Lời giải.** Dễ thấy $\{4x\} + \{6x\} + 2 > 0$. Theo TC4 có $\{4x\} = \{4\{x\}\} = 4\{x\} - [4\{x\}]$.
Theo TC7 có $\{6x\} = \{x + x + 4x\} \ge \{x\} + \{x\} + \{4x\} - 2 \Rightarrow \{4x\} + \{6x\} + 2 \ge 2(\{x\} + \{4x\})$.
Suy ra $\text{VT}(1) = \dfrac{\{x\} + \{4x\}}{\{4x\} + \{6x\} + 2} \le \dfrac{1}{2}$ (2).
Dấu bằng xảy ra $\Leftrightarrow [\{x\} + \{x\} + \{4x\}] = 2 \Leftrightarrow 2 \le 2\{x\} + \{4x\} < 3 \Leftrightarrow 2 \le 6\{x\} - [4\{x\}] < 3$ $(*)$.
Xét 4 khoảng của $\{x\}$:
- $0 \le \{x\} < \dfrac{1}{4}$: $[4\{x\}] = 0 \Rightarrow \dfrac{1}{3} \le \{x\} < \dfrac{1}{2}$ (loại).
- $\dfrac{1}{4} \le \{x\} < \dfrac{1}{2}$: $[4\{x\}] = 1 \Rightarrow \dfrac{1}{2} \le \{x\} < \dfrac{2}{3}$ (loại).
- $\dfrac{1}{2} \le \{x\} < \dfrac{3}{4}$: $[4\{x\}] = 2 \Rightarrow \dfrac{2}{3} \le \{x\} < \dfrac{3}{4}$.
- $\dfrac{3}{4} \le \{x\} < 1$: $[4\{x\}] = 3 \Rightarrow \dfrac{5}{6} \le \{x\} < 1$.
Vậy BPT$(*) \Leftrightarrow \{x\} \in \left[\dfrac{2}{3}; \dfrac{3}{4}\right) \cup \left[\dfrac{5}{6}; 1\right)$.

Mặt khác, $([x] - 2)^2 \ge 0 \Rightarrow \text{VP}(1) = \dfrac{[x]^2 - 2[x] + 3}{[x]^2 + 2} \ge \dfrac{1}{2}$ (3), đẳng thức $\Leftrightarrow [x] = 2$.
Từ (2), (3) suy ra tập nghiệm PT(1) là $T = \left[\dfrac{8}{3}; \dfrac{11}{4}\right) \cup \left[\dfrac{17}{6}; 3\right)$.

---

**Thí dụ 4.** *Giải hệ phương trình*
$$\begin{cases} \left\{\sqrt{2 + \dfrac{x}{y}}\right\} + 2\left\{\sqrt{2 - \dfrac{x}{y}}\right\} = 1 \qquad (*) \\ [xy]^2 + ([-xy] + 7)^2 + \dfrac{1}{\{xy\}\{-xy\}} = 22 \qquad (**) \end{cases}$$

**Lời giải.** Ta có $\{xy\}\{-xy\} \ne 0 \Leftrightarrow xy \notin \mathbb{Z}$. ĐK: $-2 \le \dfrac{x}{y} \le 2;\, xy \notin \mathbb{Z}$. Đặt $\dfrac{x}{y} = a$ ($-2 \le a \le 2$).
PT$(*)$ trở thành $\{\sqrt{2 + a}\} + 2\{\sqrt{2 - a}\} = 1$ (1).
Theo TC6b, $L = \sqrt{2 + a} + 2\sqrt{2 - a} \in \mathbb{Z}$.
Ta có $L^2 = 10 - 3a + 4\sqrt{4 - a^2} = 4 + 3(2 - a) + 4\sqrt{4 - a^2} \ge 4$.
Theo BĐT Cauchy: $L^2 = 10 - 3a + 2\sqrt{(8 + 4a)(2 - a)} \le 10 - 3a + 8 + 4a + 2 - a = 20$.
Vậy $4 \le L^2 \le 20 \Rightarrow L \in \{2; 3; 4\}$:
- $L = 2 \Rightarrow a = 2$ (thay vào (1) không thỏa mãn).
- $L = 3 \Rightarrow a = \dfrac{3 + 12\sqrt{11}}{25}$ (thay vào VT(1) cho kết quả bằng $2$, loại).
- $L = 4 \Rightarrow a = -2$ (loại) hoặc $a = \dfrac{14}{25}$ (thỏa mãn).

Do $xy \notin \mathbb{Z}$ nên $[xy] + [-xy] = -1$ và $\{xy\} + \{-xy\} = 1$. Áp dụng $m^2 + n^2 \ge \dfrac{1}{2}(m + n)^2$ và $mn \le \dfrac{1}{4}(m + n)^2$:
$$\text{VT}(**) \ge \frac{1}{2}([xy] + [-xy] + 7)^2 + \frac{4}{(\{xy\} + \{-xy\})^2} = 22 = \text{VP}(**).$$
Dấu bằng xảy ra $\Leftrightarrow \begin{cases} [xy] = [-xy] + 7 \\ [xy] + [-xy] = -1 \\ \{xy\} = \{-xy\} = \dfrac{1}{2} \end{cases} \Rightarrow [xy] = 3,\, \{xy\} = \dfrac{1}{2} \Rightarrow xy = \dfrac{7}{2}$.
Kết hợp $\dfrac{x}{y} = \dfrac{14}{25}$ và $xy = \dfrac{7}{2}$, HPT có hai nghiệm $(x; y) \in \left\{\left(\dfrac{7}{5}; \dfrac{5}{2}\right);\, \left(\dfrac{-7}{5}; \dfrac{-5}{2}\right)\right\}$.

## BÀI TẬP

**1. Giải các phương trình sau:**
a) $1 - x^2 = 6\{x\}x^2$.
b) $\{x\{x\}\} + [x] = 2{,}24$.
c) $[x]\left[x + \dfrac{1}{3}\right] + 2\{2x\} = \dfrac{40}{3}$.
d) $x[x] + \dfrac{\{x\} + \{2x\}}{\{3x\}} = 1 + x\left[\dfrac{7x}{10}\right]$.
e) $[x] + \left[x + \dfrac{1}{2}\right] + 2\{2x\} = 8 + 4\{4x\}$.
f) $\left\{\dfrac{x}{2} + \dfrac{1}{2}\right\} + \left\{\dfrac{x}{2^2} + \dfrac{1}{2}\right\} + \dots + \left\{\dfrac{x}{2^8} + \dfrac{1}{2}\right\} = [x] - \left[\dfrac{255x}{256}\right]$.
g) $\left\{\dfrac{x + 1}{45}\right\} + \left\{\dfrac{x + 4}{45}\right\} + \left\{\dfrac{x + 7}{45}\right\} + \dots + \left\{\dfrac{x + 43}{45}\right\} = \dfrac{88}{3} + [x]$.

**2. Giải các hệ phương trình sau:**
a) $\begin{cases} \{\sqrt{x + y}\} = \{\sqrt{x - y}\} \\ \{x - \sqrt{x^2 - y^2}\} = x + y + 0{,}5 \end{cases}$
b) $\begin{cases} \{x\} + [y] = \{y\} + [x] \\ 1 + x[x] = y[2y] + \dfrac{\{3y\} + 1}{\{y\} + \{2y\}} \end{cases}$
c) $\begin{cases} 3\{x\} + [3\{y\}] + [y] = 6 \\ 3\{y\} + [3\{x\}] + [x] = 6. \end{cases}$
