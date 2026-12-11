---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh ĐHQG TP Hồ Chí Minh năm học 1998 (Môn Toán – Khối A)"
slug: "12-huong-dan-giai-de-thi-tuyen-sinh-dhqg-tp-ho-chi-minh-1998"
section: "Các kì thi toán"
author: "Trần Anh Dũng (GV trường chuyên Lương Thế Vinh, Biên Hòa, Đồng Nai)"
issue: 260
month: "02"
year: 1999
magazine_pages: "20–21"
pages: "20–21"
lang: vi
permalink: /thtt/260/12-huong-dan-giai-de-thi-tuyen-sinh-dhqg-tp-ho-chi-minh-1998/
---

*(Xem đề thi đăng tạp chí số 258 (12/1998))*

## Đợt I

### A. Phần bắt buộc

**Câu I.**
1) Bạn đọc tự giải.
2) Phương trình luôn có $3$ nghiệm phân biệt.

**Câu II.**
1) Giải hệ $(1)$ với $m = 5$.

Khi $m = 5$ hệ $(1)$ trở thành:
$$\begin{cases} (3x + 2y)(3x - 2y) = 5 \\ \log_5(3x + 2y) - \log_3(3x - 2y) = 1 \end{cases} \qquad (2)$$

$$(2) \iff \begin{cases} \log_5(3x + 2y) + \log_5(3x - 2y) = 1 \\ \log_5(3x + 2y) - \log_3(3x - 2y) = 1. \end{cases}$$

Đặt $u = 3x + 2y;\; v = 3x - 2y$ (đk: $u > 0;\; v > 0$):
$$(2) \iff \begin{cases} \log_5 u + \log_5 v = 1 \\ \log_5 u - \log_3 v = 1 \end{cases} \iff \begin{cases} \log_5 u + \log_5 v = 1 \\ \log_5 v + \log_3 v = 0 \end{cases} \qquad (3)$$

Hàm $f(v) = \log_5 v + \log_3 v$ đồng biến nên $(3)$ có nghiệm duy nhất $v = 1$. Vậy:
$$(2) \iff \begin{cases} \log_5 u = 1 \\ v = 1 \end{cases} \iff \begin{cases} u = 5 \\ v = 1 \end{cases} \iff \begin{cases} 3x + 2y = 5 \\ 3x - 2y = 1 \end{cases} \iff \begin{cases} x = 1 \\ y = 1. \end{cases}$$

2) Tìm giá trị lớn nhất của $m$.

Tổng quát đặt $\begin{cases} u = 3x + 2y \\ v = 3x - 2y \end{cases}$ với $\begin{cases} 0 < u \le 5 \\ 0 < v. \end{cases}$

Nếu tồn tại $u, v$ thỏa $\begin{cases} uv = 5 \\ \log_m u - \log_3 v = 1 \end{cases}$ thì hệ $(1)$ có nghiệm.

$$\begin{cases} uv = 5 \\ \log_m u - \log_3 v = 1 \end{cases} \iff \begin{cases} \log_3 u + \log_3 v = \log_3 5 \\ \log_m u - \log_3 v = 1 \end{cases} \iff \begin{cases} uv = 5 \\ \log_3 u + \log_m u = 1 + \log_3 5 \end{cases} \qquad (4)$$

Ta tìm điều kiện cần và đủ để $(4)$ có nghiệm $u$ thỏa mãn $0 < u \le 5$. Với điều kiện $0 < m \ne 1$ thì:
$$(4) \iff \log_3 u + \frac{\log_3 u}{\log_3 m} = 1 + \log_3 5 \iff \log_3 u(1 + \log_m 3) = 1 + \log_3 5 \iff \log_3 u = \frac{1 + \log_3 5}{1 + \log_m 3}.$$

$$0 < u \le 5 \iff \log_3 u \le \log_3 5 \iff \frac{1 + \log_3 5}{1 + \log_m 3} \le \log_3 5$$
$$\iff 1 + \log_m 3 < 0 \quad \text{hoặc} \quad \begin{cases} 1 + \log_m 3 > 0 \\ 1 + \log_3 5 \le \log_3 5 + \log_m 5 \end{cases}$$
$$\iff \left[\begin{array}{l} \dfrac{1}{3} < m < 1 \\ 1 < m \le 5. \end{array}\right.$$

Vậy $m = 5$ là giá trị lớn nhất của $m$ để hệ $(1)$ có nghiệm $(x, y)$ thỏa $3x + 2y \le 5$.

**Câu III.**
1) $x = \pm\dfrac{\pi}{4} + k\pi;\; x = \pm\dfrac{\pi}{3} + k\pi\; (k \in \mathbb{Z})$.

2) Giải phương trình $\sin^3\left(x - \dfrac{\pi}{4}\right) = \sqrt{2}\sin x$ $(2)$.

Ta có $\sin\left(x - \dfrac{\pi}{4}\right) = \dfrac{\sqrt{2}}{2}(\sin x - \cos x) \Rightarrow \sin^3\left(x - \dfrac{\pi}{4}\right) = \dfrac{\sqrt{2}}{4}(\sin x - \cos x)^3$.

$$(2) \iff \frac{\sqrt{2}}{4}(\sin x - \cos x)^3 = \sqrt{2}\sin x$$
$$\iff \sin^3 x - 3\sin^2 x\cos x + 3\sin x\cos^2 x - \cos^3 x - 4\sin x = 0 \qquad (3)$$

Hiển nhiên $\sin x = 0$ không thỏa phương trình trên, vậy chia $2$ vế của $(3)$ cho $\sin^3 x$ ta được:
$$\cotg^3 x + \cotg^2 x + 3\cotg x + 3 = 0 \iff \cotg^2 x(1 + \cotg x) + 3(1 + \cotg x) = 0$$
$$\iff (1 + \cotg x)(3 + \cotg^2 x) = 0 \iff 1 + \cotg x = 0 \iff \cotg x = -1 \iff x = -\frac{\pi}{4} + k\pi\; (k \in \mathbb{Z}).$$

**Câu IV.**
1) Tính $I = \displaystyle\int_0^{\pi/2} \frac{\sin 2x}{1 + \sin^4 x}\,dx$.

Đặt $t = \sin^2 x \Rightarrow dt = 2\sin x\cos x\,dx = \sin 2x\,dx$. Với $x = 0 \Rightarrow t = 0;\; x = \frac{\pi}{2} \Rightarrow t = 1$:
$$I = \int_0^1 \frac{dt}{1 + t^2} = \left.\operatorname{arctg} t\right|_0^1 = \frac{\pi}{4}.$$

2) Tính $J = \displaystyle\int_0^{\pi/2} \frac{\sin 2x\,dx}{1 + \cos^4 x}$.

Đặt $t = \cos^2 x$ dẫn đến $J = I = \dfrac{\pi}{4}$.

- *Chứng minh* $\displaystyle\int_0^{\pi/2} \frac{\cos x\sin x\,dx}{(1 + \sin^4 x)(1 + \cos^4 x)} > \frac{\pi}{12}$:

Ta có:
$$I + J = \int_0^{\pi/2}\left(\frac{\sin 2x}{1 + \cos^4 x} + \frac{\sin 2x}{1 + \sin^4 x}\right)dx = \frac{\pi}{2}$$
Suy ra:
$$\int_0^{\pi/2} \frac{2\sin x\cos x(2 + \sin^4 x + \cos^4 x)}{(1 + \cos^4 x)(1 + \sin^4 x)}\,dx = \frac{\pi}{2} \Rightarrow \int_0^{\pi/2} \frac{\sin x\cos x(2 + \sin^4 x + \cos^4 x)}{(1 + \cos^4 x)(1 + \sin^4 x)}\,dx = \frac{\pi}{4}.$$

Mà $2 + \sin^4 x + \cos^4 x < 2 + \sin^2 x + \cos^2 x = 3\; \forall x \in \left(0, \frac{\pi}{2}\right)$ nên:
$$\frac{\pi}{4} = \int_0^{\pi/2} \frac{\sin x\cos x(2 + \sin^4 x + \cos^4 x)}{(1 + \cos^4 x)(1 + \sin^4 x)}\,dx < \int_0^{\pi/2} \frac{3\sin x\cos x\,dx}{(1 + \cos^4 x)(1 + \sin^4 x)}.$$
Suy ra:
$$\frac{\pi}{12} < \int_0^{\pi/2} \frac{\sin x\cos x\,dx}{(1 + \cos^4 x)(1 + \sin^4 x)} \quad (\text{đpcm}).$$

### B. Phần tự chọn

**Câu Va.** 1) $(P) : x + z - 1 = 0$. 2) $I(1;\; -2;\; 0)$.

**Câu Vb.** 1) Bạn đọc tự giải. 2) $M$ trùng $D$.

---

## Đợt II

### A. Phần bắt buộc

**Câu I.**
1) Bạn đọc tự giải.
2) Đường tròn tâm $I(1;\; 2)$, bán kính $R = 2$, trừ các điểm nằm trên hai đường tiệm cận của đồ thị.

**Câu II.**
1) Hệ có $4$ nghiệm:
$$\left(\frac{\sqrt{33}}{3};\; -\frac{2\sqrt{33}}{3}\right);\quad \left(-\frac{\sqrt{33}}{3};\; \frac{2\sqrt{33}}{3}\right);\quad \left(-\frac{4\sqrt{3}}{3};\; \frac{5\sqrt{3}}{3}\right);\quad \left(\frac{4\sqrt{3}}{3};\; -\frac{5\sqrt{3}}{3}\right).$$

2) Định $m$ để hệ có nghiệm:

Khi $y = 0$ hệ vô nghiệm. Với $y \ne 0$, đặt $x = ky$, hệ trở thành:
$$\begin{cases} 3k^2 y^2 + 2ky^2 + y^2 = 11 & (1) \\ k^2 y^2 + 2ky^2 + 3y^2 = 17 + m & \end{cases} \qquad \text{(II)}$$

Do $y \ne 0$ từ hệ (II) suy ra:
$$\frac{3k^2 + 2k + 1}{k^2 + 2k + 3} = \frac{11}{17 + m} \qquad (6)$$

Ta định $m$ để $(6)$ có nghiệm. Xét hàm số $f(k) = \dfrac{3k^2 + 2k + 1}{k^2 + 2k + 3}$ ($k \in \mathbb{R}$):
$$f'(k) = \frac{4(k^2 + 4k + 1)}{(k^2 + 2k + 3)^2}.$$

Bảng biến thiên của $f(k)$:

| $k$ | $-\infty$ | | $-2-\sqrt{3}$ | | $-2+\sqrt{3}$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $f'(k)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | | $+$ | |
| $f(k)$ | $3$ | $\nearrow$ | $2+\sqrt{3}$ | $\searrow$ | $2-\sqrt{3}$ | $\nearrow$ | $1/3$ | $\nearrow$ | $3$ |

Vậy $\max f(k) = 2 + \sqrt{3}$ và $\min f(k) = 2 - \sqrt{3}$.

$$(6)\text{ có nghiệm} \iff 2 - \sqrt{3} \le \frac{11}{17 + m} \le 2 + \sqrt{3} \iff \frac{11}{2 + \sqrt{3}} \le 17 + m \le \frac{11}{2 - \sqrt{3}} \iff 5 - 11\sqrt{3} \le m \le 5 + 11\sqrt{3}.$$

Với $m$ thỏa điều kiện trên thì $(6)$ có nghiệm $k_0 \ne 0$ (khi $\frac{11}{17 + m} = \frac{1}{3}$, $(6)$ có $1$ nghiệm bằng $0$ và $1$ nghiệm khác $0$). Thay $x = k_0 y$ vào $(1)$, ta có:
$$(3k_0^2 + 2k_0 + 1)y^2 = 11 \quad \text{hay} \quad y = \pm\frac{\sqrt{11}}{\sqrt{3k_0^2 + 2k_0 + 1}} \quad (\text{vì } 3k_0^2 + 2k_0 + 1 > 0\; \forall k_0).$$

**Kết luận:** Hệ có nghiệm $\iff 5 - 11\sqrt{3} \le m \le 5 + 11\sqrt{3}$.

**Câu III.** Kết quả: $\left(0;\; \dfrac{1}{2}\right) \cup \left(1;\; \dfrac{3}{2}\right) \cup (5;\; +\infty)$.

**Câu IV.** Chứng minh các bất đẳng thức trong tam giác:

1) $a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \ge 0$, suy ra bđt ban đầu là đúng.

2) $\dfrac{1}{\sin^2\frac{A}{2}} + \dfrac{1}{\sin^2\frac{B}{2}} + \dfrac{1}{\sin^2\frac{C}{2}} \ge 12 \iff \cotg^2\dfrac{A}{2} + \cotg^2\dfrac{B}{2} + \cotg^2\dfrac{C}{2} \ge 9$.

Đặt $x = \cotg\dfrac{A}{2};\; y = \cotg\dfrac{B}{2};\; z = \cotg\dfrac{C}{2}$ ($x > 0,\; y > 0,\; z > 0$). Ta cần chứng minh rằng $x^2 + y^2 + z^2 \ge 9$.

$$\frac{A}{2} + \frac{B}{2} + \frac{C}{2} = \frac{\pi}{2} \Rightarrow \cotg\frac{A}{2} = \tg\left(\frac{B}{2} + \frac{C}{2}\right) \Rightarrow x = \frac{\dfrac{1}{y} + \dfrac{1}{z}}{1 - \dfrac{1}{yz}} \Rightarrow x + y + z = xyz.$$

Áp dụng bđt Côsi: $\dfrac{x + y + z}{3} \ge \sqrt[3]{xyz} = \sqrt[3]{x + y + z}$, suy ra $x + y + z \ge 3\sqrt{3}$.

Áp dụng bđt Bunhiacôpxki:
$$3\sqrt{3} \le x + y + z \le \sqrt{(1 + 1 + 1)(x^2 + y^2 + z^2)} \quad \text{hay} \quad 27 \le 3(x^2 + y^2 + z^2) \quad (\text{đpcm}).$$

### B. Phần tự chọn
*(Học sinh tự giải).*
