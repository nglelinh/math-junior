---
layout: thtt_article
title: "Hướng dẫn giải Đề số 8"
slug: "07-huong-dan-giai-de-so-8"
section: "Thử sức trước kì thi"
author: "Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Yên Trung, Bắc Ninh)"
issue: 443
month: "05"
year: 2014
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/443/07-huong-dan-giai-de-so-8/
---

**Câu 1.** 2) PT hoành độ giao điểm của $(C)$ và $\Delta$ là $x^3 - 3x^2 = k(x - 2) - 4$

$$\Leftrightarrow \left[\begin{aligned} x &= 2 \\ x^2 - x - 2 - k &= 0 \quad (1) \end{aligned}\right.$$

Đường thẳng $\Delta$ cắt $(C)$ tại ba điểm $A, B, D$ phân biệt khi và chỉ khi PT (1) có hai nghiệm phân biệt khác $2 \Leftrightarrow k > -\dfrac{9}{4}$ và $k \neq 0$.

Do $A(2; -4)$, nên hoành độ của $B, D$ là nghiệm của PT (1). Giả sử $B(x_1; k(x_1 - 2) - 4)$; $D(x_2; k(x_2 - 2) - 4)$ với $x_1, x_2$ là hai nghiệm của PT (1). Ta có $BD = \sqrt{(1 + k^2)(4k + 9)}$.

Gọi $H$ là hình chiếu của $M$ trên $BD$. Ta thấy $MH = d(M, BD) = d(M, \Delta) = \dfrac{|k + 6|}{\sqrt{k^2 + 1}}$.

$$S_{MBD} = 2 \Leftrightarrow MH \cdot BD = 4 \Leftrightarrow |k + 6|\sqrt{4k + 9} = 4 \Leftrightarrow k = -2.$$

**Câu 2.** PT đã cho tương đương với

$$\sin^2 x - \frac{\sqrt{2}}{2}\sin x - \frac{1}{4} = 0 \Leftrightarrow \sin x = \frac{\sqrt{2} \pm \sqrt{6}}{4} \Leftrightarrow \sin x = \sin\frac{5\pi}{12} \text{ hoặc } \sin x = \sin\frac{-\pi}{12}.$$

*Đáp số:* $x = \dfrac{5\pi}{12} + 2k\pi$; $x = \dfrac{7\pi}{12} + 2k\pi$; $x = -\dfrac{\pi}{12} + 2k\pi$; $x = \dfrac{13\pi}{12} + 2k\pi$ ($k \in \mathbb{Z}$).

**Câu 3.** Hệ đã cho tương đương với

$$\begin{cases} (x + y)^3 + (x + y) = 27y^3 + 3y & (1) \\ x^2(x^2 - 2) = 2(1 + 4y) & (2) \end{cases}$$

Xét hàm số $f(t) = t^3 + t$, $f(t)$ đồng biến trên $\mathbb{R}$ vì $f'(t) > 0$. Từ đó PT (1) trở thành

$$f(x + y) = f(3y) \Leftrightarrow x + y = 3y.$$

Thế vào PT (2) ta được $x^4 = 2x^2 + 4x + 2$.

Hệ có hai nghiệm $(x; y)$ là

$$\left(\frac{\sqrt{2} + \sqrt{2 + 4\sqrt{2}}}{2}; \frac{\sqrt{2} + \sqrt{2 + 4\sqrt{2}}}{4}\right), \qquad \left(\frac{\sqrt{2} - \sqrt{2 + 4\sqrt{2}}}{2}; \frac{\sqrt{2} - \sqrt{2 + 4\sqrt{2}}}{4}\right).$$

**Câu 4.** Ta có

$$I = \int_e^{e^2} 3x^2 \ln x\,\mathrm{d}x - \int_e^{e^2} \frac{\sqrt[3]{\ln x - 1}}{x}\,\mathrm{d}x.$$

Tính $I_1 = \displaystyle\int_e^{e^2} 3x^2 \ln x\,\mathrm{d}x$ bằng cách đặt

$$\begin{cases} u = \ln x \\ \mathrm{d}v = 3x^2\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{\mathrm{d}x}{x} \\ v = x^3 \end{cases}$$

Tìm được $I_1 = \dfrac{5e^6 - 2e^3}{3}$.

Tính $I_2 = \displaystyle\int_e^{e^2} \frac{\sqrt[3]{\ln x - 1}}{x}\,\mathrm{d}x$ bằng cách đặt $\sqrt[3]{\ln x - 1} = t \Rightarrow \ln x = t^3 + 1 \Rightarrow \dfrac{\mathrm{d}x}{x} = 3t^2\,\mathrm{d}t$.

Từ đó $I_2 = \displaystyle\int_0^1 3t^3\,\mathrm{d}t = \frac{3}{4}$.

Vậy $I = I_1 - I_2 = \dfrac{20e^6 - 8e^3 - 9}{12}$.

**Câu 5.** Gọi $x$ là độ dài cạnh bên của lăng trụ; $O$ là tâm $\triangle ABC$; $I, M$ lần lượt là trung điểm của $BC$ và $B'C'$. Khi đó $\varphi = \widehat{A'IM}$ hoặc $\varphi = 180^\circ - \widehat{A'IM}$.

- *Trường hợp 1.* $\varphi = \widehat{A'IM}$. Từ định lí côsin cho $\triangle A'IM$ ta thấy $x = a$.
  $$V_{A'.BCC'B'} = 2V_{A'.ABC} = \frac{2}{3}A'O \cdot S_{ABC} = \frac{a^3\sqrt{2}}{6}.$$
  Từ đó tìm được $a = \sqrt{2}$.
- *Trường hợp 2.* $\varphi = 180^\circ - \widehat{A'IM}$. Từ định lí côsin cho $\triangle A'IM$ ta thấy $x = \dfrac{a\sqrt{6}}{4}$.
  $$V_{A'.BCC'B'} = 2V_{A'.ABC} = \frac{2}{3}A'O \cdot S_{ABC} = \frac{a^3\sqrt{2}}{24}.$$
  Từ giả thiết ta được $a = 2\sqrt[6]{2} > 2$ (không thoả mãn $0 < a < 2$). Tóm lại: $a = \sqrt{2}$.

**Câu 6.** Vì $a > 0, b > 0, \dfrac{1}{a} + \dfrac{1}{b} = 1$ nên $a > 1, b > 1$.

Xét hàm $f(x) = x^b - b(x - 1) - 1$ ($x \ge 1; b > 1$) có $f'(x) > 0$ khi $x > 1$, $f'(x) = 0$ khi $x = 1$, nên $f(x)$ đồng biến trên $[1; +\infty)$.

Do đó $f(a) > f(1) = 0, \forall a > 1$. Như vậy $a^b > ab - b + 1, \forall a > 1, \forall b > 1$.

Tương tự $b^a > ab - a + 1, \forall a > 1, \forall b > 1$.

Suy ra $a^b + b^a > 2ab - (a + b) + 2 = ab + 2$. Lại có $ab = a + b \ge 2\sqrt{ab} \Rightarrow ab \ge 4$. Vậy $a^b + b^a > 6$.

**Câu 7.a.** Đường tròn $(ABC)$ có PT $x^2 + y^2 = 1$ $(T')$. Đường tròn $(T)$ cắt $(T')$ tại $M, N$ thì $MN \perp OD$ ($O(0; 0)$), hay $MN \perp Ox$. $(T')$ có bán kính $R' = 1$, mà $MN = 2$ nên $MN$ là đường kính của $(T') \Rightarrow M, N$ nằm trên $Oy$. Vậy $(T)$ là đường tròn tâm $D$ đi qua hai điểm $(0; 1)$ và $(0; -1)$.

Phương trình $(T): (x - 2)^2 + y^2 = 5$.

**Câu 8.a.** Có hai đường thẳng thoả mãn đề bài với PT tham số là

$$\Delta'_1: \begin{cases} x = 1 - (4 - 2\sqrt{3})t \\ y = t \\ z = -1 + (7 - 4\sqrt{3})t \end{cases} (t \in \mathbb{R}); \qquad \Delta'_2: \begin{cases} x = 1 - (4 + 2\sqrt{3})t \\ y = t \\ z = -1 + (7 + 4\sqrt{3})t \end{cases} (t \in \mathbb{R}).$$

**Câu 9.a.** Từ $A_n^3 + 4C_n^2 = 100 \Rightarrow n = 5$. Ta có

$$(2 - 3x)^{10} = \sum_{k=0}^{10} C_{10}^k \cdot 2^{10 - k} \cdot 3^k (-1)^k x^k = \sum_{k=0}^{10} a_k x^k.$$

Để tìm hệ số nhỏ nhất trong khai triển ta chỉ cần xét hệ số ứng với $x$ có số mũ lẻ. Đó là $a_7 = -2099520$.

**Câu 7.b.** Gọi $H'$ là điểm đối xứng của $H$ qua $BC$, tìm được $H'(3; 3)$. PT đường tròn ngoại tiếp $\triangle ABC$ (đi qua $M, N, H'$) là $x^2 + y^2 - 10x - 8y + 36 = 0$ $(C)$. Từ đó tính được $BC = 3\sqrt{2}$.

$$S_{ABC} = \frac{1}{2} d(A, BC) \cdot BC = 6 \text{ (đvdt)}.$$

**Câu 8.b.** *Đáp số:* $M\left(\dfrac{\sqrt{7} - 13}{9}; \dfrac{4 - \sqrt{7}}{9}; \dfrac{44 - 2\sqrt{7}}{9}\right)$.

**Câu 9.b.** Ta có $C_n^0 + C_n^1 + \dots + C_n^n = 2^n$ (1).

Đặt $z = \cos\dfrac{2\pi}{3} + i\sin\dfrac{2\pi}{3}$ thì $z^3 = 1$, $1 + z + z^2 = 0$,

$$1 + z = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}; \qquad 1 + z^2 = \cos\frac{\pi}{3} - i\sin\frac{\pi}{3}.$$

Ta thấy

$$(1 + z)^n = C_n^0 + zC_n^1 + z^2C_n^2 + z^3C_n^3 + \dots + z^n C_n^n = C_n^0 + zC_n^1 + z^2C_n^2 + C_n^3 + zC_n^4 + z^2C_n^5 + \dots \tag{2}$$

$$(1 + z^2)^n = C_n^0 + z^2C_n^1 + z^4C_n^2 + z^6C_n^3 + \dots + z^{2n} C_n^n = C_n^0 + z^2C_n^1 + zC_n^2 + C_n^3 + z^2C_n^4 + zC_n^5 + \dots \tag{3}$$

Từ (1), (2), (3) suy ra

$$3(C_n^0 + C_n^3 + C_n^6 + \dots) = 2^n + (1 + z)^n + (1 + z^2)^n = 2^n + 2\cos\frac{n\pi}{3}$$

$$C_n^3 + C_n^6 + C_n^9 + \dots = \frac{1}{3}\left(2^n + 2\cos\frac{n\pi}{3}\right) - 1$$

($n$ nguyên dương). Cho $n = 2014$ ta được

$$C_{2014}^3 + C_{2014}^6 + C_{2014}^9 + \dots + C_{2014}^{2013} = \frac{1}{3}\left(2^{2014} + 2\cos\frac{2014\pi}{3}\right) - 1 = \frac{2^{2014} - 4}{3}.$$
