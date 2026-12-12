---
layout: thtt_article
title: "Phương trình chứa phần nguyên"
slug: "01-phuong-trinh-chua-phan-nguyen"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hồng Phong (GV THPT Tiên Du 1, Bắc Ninh)"
issue: 449
month: "11"
year: 2014
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/449/01-phuong-trinh-chua-phan-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Khi gặp một phương trình có chứa phần nguyên chúng ta không chỉ thấy cái hay trong thuật toán giải phương trình mà còn thấy ở đó những tính chất thú vị của phần nguyên được sử dụng. Hi vọng bài viết này sẽ đem lại những điều mới lạ và bổ ích cho các bạn.*

## A. Một số tính chất của phần nguyên

Trước tiên xin nhắc lại một vài tính chất (TC) của phần nguyên: Với $x, y, \alpha$ là các số thực, $m, n$ là số nguyên, $\mathbb{Z}$ là tập hợp số nguyên, ta kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$, đọc là phần nguyên của $x$, phần lẻ của $x$ là $\{x\} = x - [x]$. Khi đó ta có các tính chất sau:

### Tính chất

1. $x - 1 < [x] \le x$. Hệ quả: $0 \le \{x\} < 1$.
2. $[x] = n \Leftrightarrow n \le x < n + 1$.
   Đặc biệt $[x] = 0 \Leftrightarrow 0 \le x < 1$.
3. $[x + n] = [x] + n$.
4. Với $x \in \mathbb{Z}$ thì $[-x] = -[x]$.
   Với $x \notin \mathbb{Z}$ thì $[-x] = -[x] - 1$.
5. Với $n \ge 1$ ta có
   $$[x] + \left[x + \frac{1}{n}\right] + \dots + \left[x + \frac{n-1}{n}\right] = [nx].$$
6. Với $x \ge y$ thì $[x] \ge [y]$.
7. Với $n \ge 1$ thì $0 \le [n\{x\}] \le n - 1$.
8. Với $n \ge 1$ ta có: $n[x] \le [nx] \le n[x] + n - 1$.
   - $n[x] = [nx] \Leftrightarrow 0 \le \{x\} < \dfrac{1}{n}$.
   - $[nx] = n[x] + n - 1 \Leftrightarrow \dfrac{n-1}{n} \le \{x\} < 1$.
9. Với $m \ge 1, n \ge 1$ ta có:
   - $m[x] + n[y] \le [mx + ny] \le m[x] + n[y] + m + n - 1$.
   - $m[x] - n[y] - n \le [mx - ny] \le m[x] - n[y] + m - 1$.
10. Với $x_i \in \mathbb{R}$ ta có:
    $$[x_1] + [x_2] + \dots + [x_n] \le [x_1 + x_2 + \dots + x_n] \le [x_1] + [x_2] + \dots + [x_n] + n - 1.$$
    Đẳng thức xảy ra ở BĐT vế trái, vế phải lần lượt là:
    $$[\{x_1\} + \{x_2\} + \dots + \{x_n\}] = 0; \qquad [\{x_1\} + \{x_2\} + \dots + \{x_n\}] = n - 1.$$

- *Hệ quả (của tính chất 8, 9, 10):* Biểu thức
  $$P = [x_1 + x_2 + \dots + x_m - y_1 - y_2 - \dots - y_n] - [x_1] - [x_2] - \dots - [x_m] + [y_1] + [y_2] + \dots + [y_n]$$
  nhận các giá trị nguyên $-n; -n + 1; \dots; m - 1$.

11. a) Nếu $x \ge 0, y \ge 0$ thì $[xy] \ge [x][y]$.
    b) Nếu $x < 0, y < 0$ thì $[xy] \le [x][y]$.
    c) Nếu $x < 0 < y$ thì $[xy] \ge [x][y] + [x]$.
12. - Nếu $\alpha > 0$ và $\alpha[x] = [y]$ thì $-1 < \alpha x - y < \alpha$.
    - Nếu $\alpha < 0$ và $\alpha[x] = [y]$ thì $\alpha - 1 < \alpha x - y \le 0$.

*Tổng quát:* Với $\alpha_i; \beta_j; \delta \in \mathbb{R}; \alpha_i > 0; \beta_j > 0$. Nếu
$$\alpha_1[x_1] + \alpha_2[x_2] + \dots + \alpha_m[x_m] = \beta_1[y_1] + \beta_2[y_2] + \dots + \beta_n[y_n] + \delta$$
thì
$$\alpha_1 x_1 + \alpha_2 x_2 + \dots + \alpha_m x_m - \beta_1 y_1 - \beta_2 y_2 - \dots - \beta_n y_n \in (-\beta_1 - \beta_2 - \dots - \beta_n + \delta;\, \alpha_1 + \alpha_2 + \dots + \alpha_m + \delta).$$

### Chứng minh

**3.** Giả sử $[x] = m$ thì theo TC2 ta có:
$$m \le x < m + 1 \Rightarrow m + n \le x + n < m + n + 1 \Rightarrow [x + n] = m + n = [x] + n.$$

**4.**
- Với $x \in \mathbb{Z}$ thì $-x \in \mathbb{Z}$ nên $-x$ là số nguyên lớn nhất không vượt quá $-x$ và $x$ là số nguyên lớn nhất không vượt quá $x$ nên $[x] = x;\, [-x] = -x$, suy ra $[-x] = -x = -[x]$.
- Với $x \notin \mathbb{Z}$ thì theo TC1 ta có:
  $$x - 1 < [x] < x \Rightarrow [x] < x < [x] + 1 \Rightarrow -[x] - 1 < -x < -[x] \Rightarrow [-x] = -[x] - 1.$$

**6.** Theo TC1 có $x < [x] + 1$ và $[y] \le y$. Giả sử $[x] < [y]$ suy ra
$$[x] + 1 \le [y] \Rightarrow x < [x] + 1 \le [y] \le y \Rightarrow x < y$$
mâu thuẫn với giả thiết $x \ge y$.

**7.** Do $0 \le \{x\} < 1$ nên $0 \le n\{x\} < n \Rightarrow 0 \le [n\{x\}] \le n - 1$.

**8.** Do $n[x] \in \mathbb{Z}$ nên theo TC3 có
$$[nx] = [n([x] + \{x\})] = n[x] + [n\{x\}].$$
Mà theo TC7 có $0 \le [n\{x\}] \le n - 1$, suy ra $n[x] \le [nx] \le n[x] + n - 1$.
$$n[x] = [nx] \Leftrightarrow [n\{x\}] = 0 \Leftrightarrow 0 \le n\{x\} < 1 \Leftrightarrow 0 \le \{x\} < \frac{1}{n}.$$
$$[nx] = n[x] + n - 1 \Leftrightarrow [n\{x\}] = n - 1 \Leftrightarrow n - 1 \le n\{x\} < n \Leftrightarrow \frac{n-1}{n} \le \{x\} < 1.$$

**9.**
$$[mx + ny] = [m[x] + m\{x\} + n[y] + n\{y\}] = m[x] + n[y] + [m\{x\} + n\{y\}]$$
$$[mx - ny] = [m[x] + m\{x\} - n[y] - n\{y\}] = m[x] - n[y] + [m\{x\} - n\{y\}].$$
Do $0 \le \{x\}; \{y\} < 1$ nên $0 \le m\{x\} + n\{y\} < m + n$; $-n < m\{x\} - n\{y\} < m$.
Suy ra: $0 \le [m\{x\} + n\{y\}] \le m + n - 1$; $-n \le [m\{x\} - n\{y\}] \le m - 1$.
Do vậy
$$m[x] + n[y] \le [mx + ny] \le m[x] + n[y] + m + n - 1.$$
$$m[x] - n[y] - n \le [mx - ny] \le m[x] - n[y] + m - 1.$$

**10.**
$$[x_1 + x_2 + \dots + x_n] = [[x_1] + \{x_1\} + [x_2] + \{x_2\} + \dots + [x_n] + \{x_n\}]$$
$$= [x_1] + [x_2] + \dots + [x_n] + [\{x_1\} + \{x_2\} + \dots + \{x_n\}] \tag{1}$$
Do $0 \le \{x_i\} < 1$ nên $0 \le \{x_1\} + \{x_2\} + \dots + \{x_n\} < n$ suy ra:
$$0 \le [\{x_1\} + \{x_2\} + \dots + \{x_n\}] \le n - 1 \tag{2}$$
Từ (1) và (2) ta có điều phải chứng minh.

*Chứng minh hệ quả:* Biến đổi tương tự TC8, 9, 10 được:
$$P = [\{x_1\} + \{x_2\} + \dots + \{x_m\} - \{y_1\} - \{y_2\} - \dots - \{y_n\}] \in \mathbb{Z} \tag{1}$$
Ta có: $-n < \{x_1\} + \{x_2\} + \dots + \{x_m\} - \{y_1\} - \{y_2\} - \dots - \{y_n\} < m$ nên
$$-n \le [\{x_1\} + \{x_2\} + \dots + \{x_m\} - \{y_1\} - \{y_2\} - \dots - \{y_n\}] \le m - 1 \tag{2}$$
Từ (1) và (2) suy ra $P$ nhận các giá trị nguyên $-n; -n + 1; \dots; m - 1$.

**11.** Do $[x][y] \in \mathbb{Z}$ nên
$$[xy] = [([x] + \{x\})([y] + \{y\})] = [x][y] + [[x]\{y\} + [y]\{x\} + \{x\}\{y\}] = [x][y] + [[x]\{y\} + \{x\}y].$$
a) Với $x, y \ge 0$ thì $[x] \ge 0$ mà $\{x\}; \{y\} \ge 0$ nên $[x]\{y\} \ge 0, \{x\}y \ge 0$, suy ra
$$[x]\{y\} + \{x\}y \ge 0 \Rightarrow [[x]\{y\} + \{x\}y] \ge 0$$
do vậy $[xy] \ge [x][y]$.

b) Với $x, y < 0$ thì $[x] < 0$ mà $\{x\}; \{y\} \ge 0$ nên $[x]\{y\} \le 0, \{x\}y \le 0$, suy ra
$$[x]\{y\} + \{x\}y \le 0 \Rightarrow [[x]\{y\} + \{x\}y] \le 0$$
do vậy $[xy] \le [x][y]$.

c) Với $x < 0 < y$ thì $[x] < 0 < y$ mà $0 \le \{x\}; \{y\} < 1$, suy ra $[x]\{y\} > [x]$ và $\{x\}y \ge 0$, suy ra
$$[x]\{y\} + \{x\}y > [x] \Rightarrow [[x]\{y\} + \{x\}y] \ge [[x]] = [x] \text{ (theo TC6)}$$
do vậy $[xy] \ge [x][y] + [x]$.

**12.** Với $\alpha[x] = [y]$ thì $\alpha x - y = \alpha([x] + \{x\}) - ([y] + \{y\}) = \alpha\{x\} - \{y\}$.
- Khi $\alpha > 0$ có $-1 < \alpha\{x\} - \{y\} < \alpha \Rightarrow -1 < \alpha x - y < \alpha$.
- Khi $\alpha < 0$ có $\alpha - 1 < \alpha\{x\} - \{y\} \le 0 \Rightarrow \alpha - 1 < \alpha x - y \le 0$.
- Ta có:
  $$\alpha_1 x_1 + \alpha_2 x_2 + \dots + \alpha_m x_m - \beta_1 y_1 - \beta_2 y_2 - \dots - \beta_n y_n$$
  $$= \alpha_1[x_1] + \alpha_2[x_2] + \dots + \alpha_m[x_m] - \beta_1[y_1] - \beta_2[y_2] - \dots - \beta_n[y_n] + \alpha_1\{x_1\} + \alpha_2\{x_2\} + \dots + \alpha_m\{x_m\} - \beta_1\{y_1\} - \beta_2\{y_2\} - \dots - \beta_n\{y_n\}$$
  $$= \delta + \alpha_1\{x_1\} + \alpha_2\{x_2\} + \dots + \alpha_m\{x_m\} - \beta_1\{y_1\} - \beta_2\{y_2\} - \dots - \beta_n\{y_n\} \tag{1}$$
  Do $0 \le \{x_i\}; \{y_j\} < 1$ nên $\delta + \alpha_1\{x_1\} + \alpha_2\{x_2\} + \dots + \alpha_m\{x_m\} - \beta_1\{y_1\} - \beta_2\{y_2\} - \dots - \beta_n\{y_n\}$ thuộc khoảng
  $$(-\beta_1 - \beta_2 - \dots - \beta_n + \delta;\, \alpha_1 + \alpha_2 + \dots + \alpha_m + \delta) \tag{2}$$
  Từ (1) và (2) ta có đpcm.

*(Bạn đọc tự chứng minh các tính chất còn lại).*

## B. Một số thí dụ

**Thí dụ 1.** *Giải phương trình*
$$\left[\frac{x+1}{16}\right] + \left[\frac{x+3}{16}\right] + \dots + \left[\frac{x+15}{16}\right] = \frac{22}{3} + \{x\} \tag{1}$$

**Lời giải.** Theo TC5 ta có:
$$\text{VT}(1) = \left[\frac{x+1}{16}\right] + \left[\frac{x+1}{16} + \frac{1}{8}\right] + \dots + \left[\frac{x+1}{16} + \frac{7}{8}\right] = \left[8 \cdot \frac{x+1}{16}\right] = \left[\frac{x+1}{2}\right].$$
Do $0 \le \{x\} < 1$ nên $\dfrac{22}{3} \le \text{VP}(1) = \dfrac{22}{3} + \{x\} < \dfrac{25}{3}$.
Lại có $\text{VT}(1) \in \mathbb{Z}$ nên $\text{VT}(1) = \text{VP}(1) = 8$.
$$\text{VT}(1) = 8 \Leftrightarrow \left[\frac{x+1}{2}\right] = 8 \Leftrightarrow 8 \le \frac{x+1}{2} < 9 \Leftrightarrow 15 \le x < 17 \Leftrightarrow [x] = 15 \text{ hoặc } [x] = 16.$$
$\text{VP}(1) = 8 \Leftrightarrow \{x\} = \dfrac{2}{3}$. Mà $x = [x] + \{x\}$ nên PT(1) có 2 nghiệm $x = \dfrac{47}{3}$ và $x = \dfrac{50}{3}$.

---

**Thí dụ 2.** *Giải phương trình*
$$3\left[\frac{11x - 17}{9}\right] = \left[\frac{5x - 2}{3}\right] \tag{*}$$

**Lời giải.** Theo TC12, từ PT(*) suy ra
$$-1 < 3 \cdot \frac{11x - 17}{9} - \frac{5x - 2}{3} < 3 \Leftrightarrow 2 < x < 4$$
$$\Rightarrow \frac{8}{3} < \frac{5x - 2}{3} < 6 \Rightarrow 2 \le \left[\frac{5x - 2}{3}\right] = \text{VP}(*) \le 5.$$
Mà $\text{VT}(*)$ là số nguyên chia hết cho 3 nên $\text{VT}(*) = \text{VP}(*) = 3$, suy ra
$$\text{PT}(*) \Leftrightarrow \begin{cases} \left[\dfrac{11x - 17}{9}\right] = 1 \\ \left[\dfrac{5x - 2}{3}\right] = 3 \end{cases} \Leftrightarrow \begin{cases} 1 \le \dfrac{11x - 17}{9} < 2 \\ 3 \le \dfrac{5x - 2}{3} < 4 \end{cases} \Leftrightarrow \begin{cases} \dfrac{26}{11} \le x < \dfrac{35}{11} \\ \dfrac{11}{5} \le x < \dfrac{14}{5} \end{cases} \Leftrightarrow \frac{26}{11} \le x < \frac{14}{5}.$$
Vậy tập nghiệm của PT(*) là $T = \left[\dfrac{26}{11}; \dfrac{14}{5}\right)$.

---

**Thí dụ 3.** *Giải phương trình*
$$\left[x^2[x^2]\right] + \{x^4 - x^2\} = \frac{65x^2 - 81}{25} \tag{1}$$

**Lời giải.** Theo TC1 có $[x^2] > x^2 - 1$ nên $x^2[x^2] \ge x^2(x^2 - 1) = x^4 - x^2$.
Theo TC6 suy ra $[x^2[x^2]] \ge [x^4 - x^2]$. Ta có
$$\text{VT}(1) \ge [x^4 - x^2] + \{x^4 - x^2\} = x^4 - x^2 \tag{2}$$
Mà $\left(x^2 - \dfrac{9}{5}\right)^2 \ge 0 \Leftrightarrow x^4 - x^2 \ge \dfrac{65x^2 - 81}{25}$ (3).
Từ (2) và (3) suy ra $\text{VT}(1) \ge \text{VP}(1)$. Vậy $\text{VT}(1) = \text{VP}(1) \Leftrightarrow$ dấu "=" xảy ra tại (2) và (3).
Vậy
$$(1) \Leftrightarrow \begin{cases} [x^2[x^2]] = [x^4 - x^2] \\ \left(x^2 - \dfrac{9}{5}\right)^2 = 0 \end{cases} \Leftrightarrow x = \pm\sqrt{\frac{9}{5}}.$$
PT(1) có 2 nghiệm $x = \sqrt{\dfrac{9}{5}};\, x = -\sqrt{\dfrac{9}{5}}$.

---

**Thí dụ 4.** *Giải phương trình*
$$4\left[\frac{5x+1}{3}\right] - 5\left[x + \frac{1}{6}\right] + \left\{\frac{10x+3}{6}\right\} = \frac{25x^2 - 130x + 229}{6} \tag{1}$$

**Lời giải.** Áp dụng TC9 ta có
$$\text{VT}(1) \le \left[4 \cdot \frac{5x+1}{3} - 5 \cdot \left(x + \frac{1}{6}\right)\right] + 5 + \left\{\frac{10x+3}{6}\right\}$$
$$= \left[\frac{10x+3}{6}\right] + \left\{\frac{10x+3}{6}\right\} + 5 = \frac{10x+3}{6} + 5 = \frac{10x+33}{6} \tag{2}$$
Mà $(5x - 14)^2 \ge 0 \Leftrightarrow \dfrac{10x+33}{6} \le \dfrac{25x^2 - 130x + 229}{6}$ (3), nên từ (2) và (3) suy ra $\text{VT}(1) \le \text{VP}(1)$. Vậy $\text{VT}(1) = \text{VP}(1) \Leftrightarrow$ dấu "=" xảy ra tại (2) và (3):
$$\Leftrightarrow \begin{cases} 4\left[\dfrac{5x+1}{3}\right] - 5\left[x + \dfrac{1}{6}\right] = \left[\dfrac{10x+3}{6}\right] + 5 \\ (5x - 14)^2 = 0. \end{cases}$$
Vậy PT(1) có nghiệm $x = 2{,}8$.

---

**Thí dụ 5.** *Giải phương trình*
$$\frac{[2x^2]}{2} + \frac{[3x^2]}{3} + \frac{[4x^2]}{4} + \frac{[5x^2]}{5} = 6[x^2] + \frac{163}{60} \tag{*}$$

**Lời giải.** Theo TC8 ta có
$$\frac{[2x^2]}{2} \le \frac{2[x^2]+1}{2} \text{ (1)}; \quad \frac{[3x^2]}{3} \le \frac{3[x^2]+2}{3} \text{ (2)};$$
$$\frac{[4x^2]}{4} \le \frac{4[x^2]+3}{4} \text{ (3)}; \quad \frac{[5x^2]}{5} \le \frac{5[x^2]+4}{5} \text{ (4)}.$$
Cộng vế với vế (1), (2), (3), (4) ta được
$$\text{VT}(*) \le 4[x^2] + \frac{163}{60} \tag{5}$$
Mà $x^2 \ge 0$ nên $[x^2] \ge 0$ suy ra
$$4[x^2] + \frac{163}{60} \le 6[x^2] + \frac{163}{60} \tag{6}$$
Từ (5) và (6) suy ra $\text{VT}(*) \le \text{VP}(*)$.
$\text{VT}(*) = \text{VP}(*) \Leftrightarrow$ dấu "=" xảy ra tại (1), (2), (3), (4), (5), (6). Do đó
$$\text{PT}(*) \Leftrightarrow \begin{cases} \dfrac{1}{2} \le \{x^2\} < 1 \\ \dfrac{2}{3} \le \{x^2\} < 1 \\ \dfrac{3}{4} \le \{x^2\} < 1 \\ \dfrac{4}{5} \le \{x^2\} < 1 \\ [x^2] = 0 \end{cases} \Leftrightarrow \frac{4}{5} \le x^2 = \{x^2\} < 1 \Leftrightarrow \left[\begin{array}{l} \dfrac{2}{\sqrt{5}} \le x < 1 \\ -1 < x \le -\dfrac{2}{\sqrt{5}}. \end{array}\right.$$
Vậy tập nghiệm của PT(*) là $T = \left(-1; \dfrac{-2}{\sqrt{5}}\right] \cup \left[\dfrac{2}{\sqrt{5}}; 1\right)$.

## BÀI TẬP

Giải các phương trình sau:

1. $[x[x]] = \dfrac{2x+1}{3} + 3$
2. $[x][-x] + 5\{x^2\} + 4 = 0$
3. $\left[2x^2 - \dfrac{x}{3} + \dfrac{1}{3}\right] = \left[\dfrac{2x+1}{3}\right]$
4. $2\left[\dfrac{11x - 23}{12}\right] + \left[\dfrac{5x + 1}{6}\right] = 0$
5. $[x] + [10x] + \dfrac{1}{[x]} + \dfrac{1}{[10x]} = \dfrac{121}{10}$
6. $\dfrac{2[3\sqrt{x}] + [6\sqrt{x}]}{[\sqrt{x}] + [3\sqrt{x}] + 1} = \dfrac{7 - 4[\sqrt{x}][2 - \sqrt{x}]}{[\sqrt{x}]^2 + 1}$
7. $\left[\dfrac{x}{2} + \dfrac{1}{2}\right] + \left[\dfrac{x}{2^2} + \dfrac{1}{2}\right] + \dots + \left[\dfrac{x}{2^8} + \dfrac{1}{2}\right] = 9$
8. $\dfrac{3[x^2 + 0{,}8] + [3x + 0{,}8]}{15x - \{3x^2 + 3x + 0{,}2\} - 11{,}8} = 1$
9. $2[3\{x\}] = \dfrac{12[x^2] + 12}{[3x^2] + 1} + ([x] + 2)^2$
10. $\dfrac{4x^6 - 13x^4 + 7x^2 + 25{,}25}{[x^2 + 0{,}5][3x^2 + 0{,}5] + \{3x^4 + 2x^2 - 0{,}75\}} = 1$
11. $\dfrac{[7x^2]}{[x^2] + [2x^2] + [4x^2] + 2} = \left[x^2 + \dfrac{6}{7}\right]$.
