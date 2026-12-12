---
layout: thtt_article
title: "Hướng dẫn giải Đề số 1"
slug: "05-huong-dan-giai-de-so-1"
section: "Thử sức trước kì thi"
author: "Trần Quốc Luật (SV Khoa Toán, ĐH Vinh, Nghệ An)"
issue: 401
month: "11"
year: 2010
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/401/05-huong-dan-giai-de-so-1/
---

**Câu I.**
1) Bạn đọc tự giải.
2) ĐK để đồ thị hàm số có cực đại và cực tiểu là $m > 0$. Các điểm cực trị là $A(\sqrt{m}; -2m\sqrt{m} - 3m + 1)$ và $B(-\sqrt{m}; 2m\sqrt{m} - 3m + 1)$. *Đáp số:* $m = \dfrac{1}{3}$.

**Câu II.**
1) Đặt ĐK rồi đưa PT đã cho về dạng $(3 - \cos x)^2 = (2 + \sin x)^2$ suy ra $\cos x + \sin x = 1$. *Đáp số:* $x = k2\pi$ ($k \in \mathbb{Z}$).
2) Đưa HPT về dạng

$$\begin{cases} x^3 = y^3 + 9 \\ x^2 - x = -2y^2 - 4y. \end{cases}$$

Nhân hai vế của PT thứ hai với $3$ rồi trừ theo vế với PT thứ nhất thu được $(x - 1)^3 = (y + 2)^3$ hay $x = y + 3$. *Đáp số:* $(x; y) = (1; -2)$; $(x; y) = (2; -1)$.

**Câu III.** Ta có $I = I_1 + I_2 - I_3$ trong đó

$$I_1 = \int_0^{\frac{\pi}{2}} \ln(1 + \sin x)\,dx; \quad I_2 = \int_0^{\frac{\pi}{2}} \cos x \ln(1 + \sin x)\,dx = 2\ln 2 - 1$$

(chú ý $\cos x\,dx = d(1 + \sin x)$);

$$I_3 = \int_0^{\frac{\pi}{2}} \ln(1 + \cos x)\,dx = I_1 \quad \left(\text{đặt } t = \frac{\pi}{2} - x\right).$$

*Đáp số:* $I = \ln\dfrac{4}{e}$.

**Câu IV.** Gọi $M$ là trung điểm của $BC$, ta có $DM \perp (ABC)$. Tam giác $DBC$ vuông cân tại $D$. Từ đó $BC = 2a$; $DM = a$. Vậy

$$V_{ABCD} = \frac{1}{3}\cdot DM\cdot S_{ABC} = \frac{\sqrt{3}}{6}a^3.$$

**Câu V.** Từ BĐT Cauchy, ta có $xyz \le 1$ và

$$Q = \frac{1}{2xyz} + \frac{4}{(x + y)(y + z)(z + x)} \ge \frac{2\sqrt{2}}{\sqrt{xyz(x + y)(y + z)(z + x)}},$$

mà $\sqrt[3]{(xy + yz)(yz + zx)(zx + xy)} \le \dfrac{2(xy + yz + zx)}{3}$ nên $Q \ge 1 \Rightarrow P \ge Q + \dfrac{1}{2xyz} \ge \dfrac{3}{2}$.

**Câu VI.a.**
1) Tìm được $B(-1; -1)$; $A(-3; 4)$. Gọi $D$ là điểm đối xứng với $B$ qua đường phân giác của góc $\widehat{BAC}$. Suy ra $D(2; 2)$ nằm trên $AC$. Từ đó viết được PT đường thẳng $AC$. *Đáp số:* $C\left(\dfrac{11}{3}; \dfrac{4}{3}\right)$.
2) Giả sử PT đường thẳng cần tìm là $(\Delta): a(x - 1) + b(y - 2) + c(z - 3) = 0$, $M \in (\Delta)$ với $\vec{n}_\Delta = (a, b, c)$. VTCP của $Ox$ và VTPT của mp$(Oxz)$ lần lượt là $\vec{n}_1 = (1; 0; 0)$; $\vec{n}_2 = (0; 1; 0)$.

Từ giả thiết suy ra $|\cos(\vec{n}_\Delta, \vec{n}_1)| = |\cos(\vec{n}_\Delta, \vec{n}_2)| = \dfrac{1}{2}$. Giải PT này, chọn $a = 1$ ta được $b = \pm 1$, $c = \pm\sqrt{2}$. Có $4$ đường thẳng thỏa mãn đề bài.

**Câu VII.a.** ĐK $x > -1$. Xét hàm số $f(x) = e^x - \ln(1 + x) - 1$ trên $(-1; +\infty)$. Ta có

$$f'(x) = e^x - \frac{1}{x + 1}; \quad f''(x) = e^x + \frac{1}{(x + 1)^2} > 0, \quad \forall x \in (-1; +\infty).$$

Suy ra $f'(x)$ đơn điệu tăng. Nhận thấy $f'(0) = 0$, suy ra $f'(x) > 0, \forall x > 0$; $f'(x) < 0, \forall x < 0$. Lập bảng biến thiên hàm $f(x)$ thu được $f(x) \ge 0$ với $\forall x \in (-1; +\infty)$ và $f(x) = 0 \Leftrightarrow x = 0$. *Đáp số:* $x = 0$.

**Câu VI.b.**
1) Gọi $M(x_0^2; x_0) \in (P)$. Yêu cầu bài toán $\Leftrightarrow \left[\begin{array}{l} OM = \sqrt{2} \\ OM = \sqrt{6} \end{array}\right.$. Từ đó $x_0 \in \{\pm 1; \pm\sqrt{2}\}$.
*Đáp số:* $M \in \{M_1(1; 1); M_2(1; -1); M_3(2; \sqrt{2}); M_4(2; -\sqrt{2})\}$.
2) Giả sử $B(x_0; y_0; x_0 + y_0 - 6)$. Giải hệ $\begin{cases} \overrightarrow{AB}\cdot\overrightarrow{CB} = 0 \\ |\overrightarrow{AB}| = |\overrightarrow{CB}| \end{cases}$ được $(x_0; y_0) \in \{(2; 3); (3; 1)\}$. Từ đó $D \in \{D_1(5; 3; -4); D_2(4; 5; -3)\}$.

**Câu VII.b.** ĐK $x \ge -1$. Khi đó PT tương đương với $2\sqrt{x + 1} + x + 2 = \sqrt[3]{x^3 + 2}$. Suy ra

$$x + 2 \le \sqrt[3]{x^3 + 2} \Leftrightarrow 6(x + 1)^2 \le 0 \Rightarrow x = -1.$$

Thử lại, thấy thỏa mãn. *Đáp số:* $x = -1$.
