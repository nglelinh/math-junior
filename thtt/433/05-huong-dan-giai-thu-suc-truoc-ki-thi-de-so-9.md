---
layout: thtt_article
title: "Thử sức trước kì thi — Hướng dẫn giải Đề số 9"
slug: "05-huong-dan-giai-thu-suc-truoc-ki-thi-de-so-9"
section: "Thử sức trước kì thi"
author: "Đặng Hữu Dân – Từ Hữu Sơn (GV THPT chuyên Hà Tĩnh)"
issue: 433
month: "7"
year: 2013
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/433/05-huong-dan-giai-thu-suc-truoc-ki-thi-de-so-9/
---

**Câu 1.**

1) Bạn đọc tự giải.

2) Gọi $M_0(x_0; y_0)$ là tiếp điểm, ta có PT tiếp tuyến tại $M_0$ là

$$y = \frac{-2}{(x_0 - 1)^2}(x - x_0) + \frac{x_0 + 1}{x_0 - 1}.$$

Tam giác tạo bởi hai đường tiệm cận và tiếp tuyến có các đỉnh $A\left(1; \dfrac{x_0+3}{x_0-1}\right)$, $B(2x_0 - 1; 1)$, $I(1; 1)$. Ta có PT

$$\frac{4}{|x_0 - 1|} + 2|x_0 - 1| + \sqrt{\frac{16}{(x_0-1)^2} + 4(x_0-1)^2} = 6 + 2\sqrt{5}.$$

Đặt $\dfrac{4}{|x_0-1|} + 2|x_0-1| = t$ ($t \ge 4\sqrt{2}$) thì dẫn đến PT $t + \sqrt{t^2 - 16} = 6 + 2\sqrt{5}$.

Giải PT trên ta được $t = 6$. Suy ra $x_0 \in \{0; 2; 3; -1\}$.

PT các tiếp tuyến cần tìm là

$$y = -2x - 1, \quad y = -2x + 7, \quad y = \frac{-x}{2} + \frac{7}{2}, \quad y = \frac{-x}{2} - \frac{1}{2}.$$

**Câu 2.** ĐK $\cos x \ne \dfrac{1}{2} \Leftrightarrow x \ne \pm\dfrac{\pi}{3} + k2\pi$.

$$\text{PT} \Leftrightarrow \left[\begin{aligned} &2\cos x + 1 = 0 \\ &\sin x - \sqrt{3}\cos 2x = \sin x(2\cos x - 1) \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = \pm\frac{2\pi}{3} + k2\pi \\ &\sin\left(2x + \frac{\pi}{3}\right) = \sin x \end{aligned}\right.$$

Giải ra đối chiếu ĐK ta tìm được

$$x = \pm\frac{2\pi}{3} + k2\pi; \quad x = \frac{2\pi}{9} + k\frac{2\pi}{3}; \quad k \in \mathbb{Z}.$$

**Câu 3.** Từ PT thứ nhất nhân và chia với biểu thức $\sqrt{x^2+1} - x$ ở vế trái PT này được $y = -x$. Thay vào PT thứ hai và giải (đặt ẩn phụ hoặc bình phương) ta có $\left[\begin{aligned} &x = 1 \\ &x = 2 - \sqrt{2}. \end{aligned}\right.$

*Đáp số:* $(x; y) = (1; -1)$, $(x; y) = (2 - \sqrt{2}; \sqrt{2} - 2)$.

**Câu 4.**

$$I = \int_1^e \frac{x^2 e^{\sqrt{\ln x}} + 1}{x^3}\,dx = \int_1^e \frac{dx}{x^3} + \int_1^e e^{\sqrt{\ln x}}\,d(\ln x) = \frac{1}{2} - \frac{1}{2e^2} + \int_0^1 e^{\sqrt{y}}\,dy.$$

Đặt $t = \sqrt{y}$, sau đó sử dụng tích phân từng phần ta được $I = \dfrac{5}{2} - \dfrac{1}{2e^2}$.

**Câu 5.**
- Từ giả thiết có $SA = a\sqrt{2}$, $\dfrac{NC}{NA} = \dfrac{1}{2}$, $S_{ABMN} = S_{ABC} - S_{MNC} = \dfrac{5a^2}{6}$. Vậy $V_{S.ABMN} = \dfrac{5a^3\sqrt{2}}{18}$ (đvtt).
- Ta có $\dfrac{SH}{SB} = \dfrac{2}{3}$. Tính $d(H, (SMD))$ bằng cách tính $d(B, (SMD))$. Sử dụng công thức thể tích khối $S.BMD$ để tìm $d(B, (SMD))$.

*Đáp số:* $d = \dfrac{a}{3}$.

**Câu 6.** Theo BĐT Bunyakovsky ta có $(a^2 + b + c)(1 + b + c) \ge (a + b + c)^2 \Rightarrow \dfrac{a}{\sqrt{a^2+b+c}} \le \dfrac{\sqrt{a}\sqrt{a+ab+ac}}{a+b+c}$. Do đó

$$F \le \sum \frac{\sqrt{a}\sqrt{a+ab+ac}}{a+b+c} \le \frac{\sqrt{(a+b+c)(a+b+c+2ab+2bc+2ca)}}{a+b+c}.$$

Vì $a^2 + b^2 + c^2 = 3$ nên $a + b + c \le a^2 + b^2 + c^2$, suy ra

$$F \le \frac{\sqrt{(a+b+c)(a+b+c)^2}}{a+b+c} = \sqrt{a+b+c} \le \sqrt{3}.$$

$\max F = \sqrt{3}$ đạt được khi $a = b = c = 1$.

**Câu 7a.** Tìm được $B(3; 0)$, $C(4; 3)$.

Vì đường thẳng $\Delta$ có hệ số góc dương nên các điểm $B$ và $C$ nằm cùng phía đối với $\Delta$. Gọi $M$ là trung điểm $BC$; $H, I, K$ lần lượt là hình chiếu của $B, M, C$ lên $\Delta$. Tổng khoảng cách từ $B$ và $C$ đến $\Delta$ là $BH + CK = 2MI \le 2MA$.

Đẳng thức xảy ra khi và chỉ khi $I \equiv A$. Vậy đường thẳng cần tìm đi qua $A$, nhận $\overrightarrow{MA}$ làm VTPT. Ta có $A(-1; 3)$, $\overrightarrow{MA} = \left(-\dfrac{9}{2}; \dfrac{3}{2}\right)$ suy ra PT đường thẳng cần tìm là $3x - y + 6 = 0$.

**Câu 8a.** Ta thấy $I(1; 1; 1)$ là giao điểm $\Delta$ và $\Delta'$ và $\overrightarrow{IM} \cdot [\overrightarrow{u_\Delta}; \overrightarrow{u_{\Delta'}}] = 0$ suy ra $\Delta, \Delta'$ và $M$ nằm trong cùng một mặt phẳng.

Gọi $A(1-t; 1+2t; 1+t)$ thuộc $\Delta$, $B$ thỏa mãn $\overrightarrow{MA} + 2\overrightarrow{MB} = \vec{0}$ có tọa độ $B\left(\dfrac{1+t}{2}; 2-t; \dfrac{7-t}{2}\right)$. Vì $B$ thuộc $\Delta'$ nên $\dfrac{1+t}{2} = \dfrac{2-t-3}{-2} = \dfrac{7-t-8}{-6} \Leftrightarrow t = -1$.

Vậy $A(2; -1; 0)$ và $B(0; 3; 4)$. Đường thẳng cần tìm qua $A, B$ có phương trình $\dfrac{x-2}{1} = \dfrac{y+1}{-2} = \dfrac{z}{-2}$.

**Câu 9a.** Số cách chọn $7$ bi là $C_{20}^7$. Số cách chọn ra $k$ bi đỏ ($k = 0; 1; 2$) trong số $7$ bi đã chọn là $C_{12}^k \cdot C_8^{7-k}$. Xác suất chọn ra $k$ bi đỏ ($k = 0; 1; 2$) là $P_k = \dfrac{C_{12}^k \cdot C_8^{7-k}}{C_{20}^7}$.

Xác suất cần tính $P = P_0 + P_1 + P_2 = \dfrac{101}{1938}$.

**Câu 7b.**
- Đường tròn $(C)$ có tâm $I(2; 2)$, bán kính $R = 2$. Đường thẳng $\Delta$ qua $M(4; 8)$ nên có PT $ax + by - (4a + 8b) = 0$ ($a^2 + b^2 > 0$). $\Delta$ tiếp xúc với $(C) \Leftrightarrow d(I; \Delta) = R$. Từ đó tính được $b = 0$; $b = \dfrac{-3}{4}a$. Suy ra có hai tiếp tuyến $x - 4 = 0$ ($d_1$) và $4x - 3y + 8 = 0$ ($d_2$).
- Ta có $S_{MAIB} = S_1 = 12$. Đặt $\alpha = \widehat{AIM}$, suy ra $\cos\alpha = \dfrac{1}{\sqrt{10}} \Rightarrow \alpha = \arccos\dfrac{1}{\sqrt{10}}$.

Diện tích hình quạt góc $AIB$ là $S_2 = 2 \cdot \dfrac{\alpha \cdot \pi R^2}{2\pi} = 4\alpha = 4\arccos\dfrac{1}{\sqrt{10}}$.

Vậy diện tích cần tính là $S = S_1 - S_2 = 12 - 4\arccos\dfrac{1}{\sqrt{10}}$ (đvdt).

**Câu 8b.** Tìm được $M(2; 3; 3)$ thuộc $\Delta$ và $IM \perp \Delta$.

Giả sử $(P)$ là mặt phẳng qua $I$ và song song $\Delta$, $H$ là hình chiếu $M$ lên $(P)$, khi đó $d(\Delta; (P)) = MH \le MI$, đẳng thức xảy ra khi và chỉ khi $H \equiv I$. Vậy $(P)$ qua $I$ nhận $\overrightarrow{IM}$ làm VTPT (lúc đó hiển nhiên $\Delta // (P)$).

PT $(P)$ là $x + y - z - 5 = 0$.

Gọi $\varphi$ là góc giữa $(P)$ và $\Delta'$, ta có $\sin\varphi = \dfrac{6}{\sqrt{42}}$. Vậy $\varphi = \arcsin\dfrac{6}{\sqrt{42}}$.

**Câu 9b.** Xét khai triển

$$(x-1)^n = C_n^0 x^n - C_n^1 x^{n-1} + C_n^2 x^{n-2} - \dots + (-1)^n C_n^n.$$

Lấy tích phân cận từ $0$ đến $1$ hai vế được

$$-\frac{1}{2014} = \frac{1}{n+1} C_n^0 - \frac{1}{n} C_n^1 + \frac{1}{n-1} C_n^2 - \dots + (-1)^n C_n^n = \frac{(-1)^n}{n+1}$$

suy ra $n = 2013$.

$$P(x) = (1+x)^{2013} \cdot (1+x^3)^{2013}$$

$$(1+x)^{2013} = C_{2013}^0 + C_{2013}^1 x + C_{2013}^2 x^2 + \dots + C_{2013}^{2013} x^{2013}$$

$$(1+x^3)^{2013} = C_{2013}^0 + C_{2013}^1 x^3 + C_{2013}^2 x^6 + \dots + C_{2013}^{2013} x^{6039}$$

nên $P(x) = (C_{2013}^0 \cdot C_{2013}^1 + C_{2013}^0 \cdot C_{2013}^3)x^3 + Q(x)$, với $Q(x)$ không chứa $x^3$.

Vậy hệ số $x^3$ là $C_{2013}^1 + C_{2013}^3$.
