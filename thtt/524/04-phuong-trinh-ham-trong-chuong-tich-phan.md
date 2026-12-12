---
layout: thtt_article
title: "Các dạng toán thi THPT Quốc gia có vận dụng phương trình hàm trong chương tích phân"
slug: "04-phuong-trinh-ham-trong-chuong-tich-phan"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Nguyễn Đức Trung (GV THPT Núi Thành, Núi Thành, Quảng Nam)"
issue: 524
month: 2
year: 2021
magazine_pages: "12–20, 41"
pages: "12–20, 41"
lang: vi
permalink: /thtt/524/04-phuong-trinh-ham-trong-chuong-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/photos/sec-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Một số bài tính tích phân $\int_a^b f(x)\,dx$ nhưng chưa cho biết hàm số $f(x)$ mà chỉ cho biết $f(x)$ thỏa mãn một phương trình hàm cho trước.

### Phương pháp chung
- **Cách 1.** Sử dụng các kiến thức về phương trình hàm để tìm hàm số $f(x)$.
- **Cách 2.** Biểu diễn hàm $f(x)$ qua hàm $g(x)$ mà ta có thể tính được $\int_a^b g(x)\,dx$.

Đối với dạng toán trên, ta thường gặp các dạng cụ thể dưới đây.

## Dạng 1. Tích phân liên quan đến biểu thức $u(x)\cdot f'(x) + u'(x)\cdot f(x) = g(x)$

**Phương pháp.** Ta có:
$$u(x)\cdot f'(x) + u'(x)\cdot f(x) = g(x) \Leftrightarrow [u(x)\cdot f(x)]' = g(x).$$
Suy ra $u(x)\cdot f(x) = \int g(x)\,dx$. Từ đó tìm được $f(x)$.

**Thí dụ 1.** *Cho hàm số $f(x)$ có đạo hàm liên tục trên đoạn $[0; 1]$. Biết $f(1) = -1$ và $(x + 1)f'(x) + f(x) = 3x^2 - 2x$. Tính tích phân $I = \int_0^1 f(x)\,dx$.*

A. $I = \dfrac{4}{3} - 4\ln 2$. &emsp; B. $I = \dfrac{3}{4} - 4\ln 2$. &emsp; C. $I = \dfrac{4}{3} + 4\ln 2$. &emsp; D. $I = -\dfrac{4}{3} + 4\ln 2$.

**Lời giải.** Ta có $(x + 1)f'(x) + f(x) = 3x^2 - 2x \Leftrightarrow [(x + 1)f(x)]' = 3x^2 - 2x$. Suy ra
$$(x + 1)f(x) = \int (3x^2 - 2x)\,dx = x^3 - x^2 + C.$$

Vì $f(1) = -1$ nên $(1 + 1)f(1) = 1^3 - 1^2 + C$. Suy ra $C = -2$. Do đó $f(x) = \dfrac{x^3 - x^2 - 2}{x + 1}$.

Vậy
$$I = \int_0^1 f(x)\,dx = \int_0^1 \frac{x^3 - x^2 - 2}{x + 1}\,dx = \int_0^1 \left(x^2 - 2x + 2 - \frac{4}{x + 1}\right)dx = \left.\left(\frac{x^3}{3} - x^2 + 2x - 4\ln|x + 1|\right)\right|_0^1 = \frac{4}{3} - 4\ln 2.$$
*(Đáp án A)*

## Dạng 2. Tích phân liên quan đến biểu thức $f'(x) + f(x) = g(x)\ (*)$

**Phương pháp.** Nhân hai vế của $(*)$ với $e^x$ ta được
$$e^x\cdot f'(x) + e^x\cdot f(x) = e^x\cdot g(x) \Leftrightarrow [e^x\cdot f(x)]' = e^x\cdot g(x).$$
Suy ra $e^x\cdot f(x) = \int e^x\cdot g(x)\,dx$. Từ đó tìm được $f(x)$.

**Thí dụ 2.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ và thỏa mãn $f'(x) + f(x) = (2x + 1)e^x,\ \forall x \in \mathbb{R}$ và $f(1) = e$. Tính tích phân $I = \int_0^1 f(x)\,dx$.*

A. $I = 1$. &emsp; B. $I = e$. &emsp; C. $I = 0$. &emsp; D. $I = 2$.

**Lời giải.** Ta có:
$$f'(x) + f(x) = (2x + 1)e^x \Leftrightarrow e^x f(x) + e^x f'(x) = e^x\cdot (2x + 1)e^x \Leftrightarrow [e^x\cdot f(x)]' = (2x + 1)e^{2x}.$$

Suy ra:
$$e^x\cdot f(x) = \int (2x + 1)e^{2x}\,dx = \frac{1}{2}(2x + 1)e^{2x} - \frac{1}{2}e^{2x} + C = x e^{2x} + C.$$

Vì $f(1) = e$ nên $e^1\cdot f(1) = 1\cdot e^2 + C$. Suy ra $C = 0$. Do đó $f(x) = x e^x$. Vậy
$$I = \int_0^1 f(x)\,dx = \int_0^1 x e^x\,dx = \left. x e^x \right|_0^1 - \int_0^1 e^x\,dx = e - \left. e^x \right|_0^1 = 1.$$
*(Đáp án A)*

## Dạng 3. Tích phân liên quan đến biểu thức $f'(x) + p(x)\cdot f(x) = g(x)\ (*)$

**Phương pháp.** Nhân hai vế của $(*)$ với $e^{\int p(x)\,dx}$ ta được
$$f'(x)\cdot e^{\int p(x)\,dx} + p(x)\cdot e^{\int p(x)\,dx}\cdot f(x) = e^{\int p(x)\,dx}\cdot g(x) \Leftrightarrow \left[f(x)\cdot e^{\int p(x)\,dx}\right]' = e^{\int p(x)\,dx}\cdot g(x).$$
Suy ra $f(x)\cdot e^{\int p(x)\,dx} = \int e^{\int p(x)\,dx}\cdot g(x)\,dx$. Từ đó tìm được $f(x)$.

**Thí dụ 3.** *Cho hàm số $f(x)$ có đạo hàm liên tục trên $\mathbb{R}$. Biết $f(0) = -2$ và $(x^2 + 1)f'(x) + x f(x) = -x$. Tính tích phân $I = \int_0^{\sqrt{3}} x f(x)\,dx$.*

A. $I = -\dfrac{5}{2}$. &emsp; B. $I = \dfrac{3}{2}$. &emsp; C. $I = -\dfrac{3}{2}$. &emsp; D. $I = \dfrac{1}{2}$.

**Lời giải.** Ta có $(x^2 + 1)f'(x) + x f(x) = -x \Leftrightarrow f'(x) + \dfrac{x}{x^2 + 1}\cdot f(x) = \dfrac{-x}{x^2 + 1}\ (1)$.

Nhân hai vế của $(1)$ với
$$e^{\int p(x)\,dx} = e^{\int \frac{x}{x^2 + 1}\,dx} = e^{\frac{1}{2}\int \frac{d(x^2 + 1)}{x^2 + 1}} = \sqrt{x^2 + 1},$$
ta được:
$$\sqrt{x^2 + 1} f'(x) + \frac{x}{\sqrt{x^2 + 1}} f(x) = \frac{-x}{\sqrt{x^2 + 1}} \Leftrightarrow \left[\sqrt{x^2 + 1}\cdot f(x)\right]' = \frac{-x}{\sqrt{x^2 + 1}}.$$

Suy ra:
$$\sqrt{x^2 + 1}\cdot f(x) = \int \frac{-x}{\sqrt{x^2 + 1}}\,dx = -\sqrt{x^2 + 1} + C.$$

Vì $f(0) = -2$ nên $\sqrt{0^2 + 1}\cdot f(0) = -\sqrt{0^2 + 1} + C$. Suy ra $C = -1$. Do đó $f(x) = -1 - \dfrac{1}{\sqrt{x^2 + 1}}$.

Vậy
$$I = \int_0^{\sqrt{3}} x\left(-1 - \frac{1}{\sqrt{x^2 + 1}}\right)dx = -\int_0^{\sqrt{3}} x\,dx - \int_0^{\sqrt{3}} \frac{x\,dx}{\sqrt{x^2 + 1}} = \left.-\frac{x^2}{2}\right|_0^{\sqrt{3}} - \left.\sqrt{x^2 + 1}\right|_0^{\sqrt{3}} = -\frac{5}{2}.$$
*(Đáp án A)*

## Dạng 4. Phương trình hàm hợp

Cho hàm số $f(x)$ thỏa mãn $f(u(x)) = v(x)$, trong đó $u(x)$ là hàm đơn điệu trên $\mathbb{R}$. Tính tích phân $I = \int_a^b f(x)\,dx$.

**Phương pháp.** Đặt $t = u(x) \Rightarrow dt = u'(x)\,dx$ và $f(t) = v(x)$. Đổi cận: $t = a \Rightarrow x = \alpha;\ t = b \Rightarrow x = \beta$ (vì $u(x)$ là hàm đơn điệu trên $\mathbb{R}$).

Do đó $I = \int_a^b f(x)\,dx = \int_a^b f(t)\,dt = \int_\alpha^\beta u'(x)\cdot v(x)\,dx$.

**Thí dụ 4.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ thỏa mãn $f(x^3 + 2x - 2) = 3x - 1$. Tính tích phân $I = \int_1^{10} f(x)\,dx$.*

A. $I = \dfrac{135}{4}$. &emsp; B. $I = \dfrac{87111}{4}$. &emsp; C. $I = \dfrac{133}{4}$. &emsp; D. $I = \dfrac{131}{4}$.

**Lời giải.** Đặt $t = x^3 + 2x - 2 \Rightarrow dt = (3x^2 + 2)\,dx$ và $f(t) = 3x - 1$. Đổi cận: $t = 1 \Rightarrow x = 1;\ t = 10 \Rightarrow x = 2$.

Do đó
$$I = \int_1^{10} f(x)\,dx = \int_1^{10} f(t)\,dt = \int_1^2 (3x - 1)(3x^2 + 2)\,dx = \frac{135}{4}.$$
*(Đáp án A)*

**Thí dụ 5.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R} \setminus \{1\}$ thỏa mãn $f\left(\dfrac{x + 1}{x - 1}\right) = x + 3,\ \forall x \ne 1$. Tính tích phân $I = \int_2^3 f(x)\,dx$.*

A. $I = 4 + 2\ln 2$. &emsp; B. $I = 4 - 2\ln 2$. &emsp; C. $I = -4 + 2\ln 2$. &emsp; D. $I = 4 + 2\ln 3$.

**Lời giải.** Đặt $t = \dfrac{x + 1}{x - 1} \Rightarrow dt = -\dfrac{2}{(x - 1)^2}\,dx$ và $f(t) = x + 3$.

Đổi cận: $t = 2 \Rightarrow x = 3;\ t = 3 \Rightarrow x = 2$. Do đó:
$$I = \int_2^3 f(x)\,dx = \int_2^3 f(t)\,dt = \int_3^2 (x + 3)\frac{-2}{(x - 1)^2}\,dx = 2\int_2^3 \left(\frac{1}{x - 1} + \frac{4}{(x - 1)^2}\right)dx = \left. 2\left(\ln|x - 1| - \frac{4}{x - 1}\right)\right|_2^3 = 4 + 2\ln 2.$$

*Cách khác.* Ta tìm hàm số $f(x)$. Từ $f\left(\dfrac{x + 1}{x - 1}\right) = x + 3,\ \forall x \ne 1\ (1)$, đặt $t = \dfrac{x + 1}{x - 1} \Rightarrow x = \dfrac{t + 1}{t - 1}$. Từ $(1)$ suy ra $f(t) = \dfrac{t + 1}{t - 1} + 3 = \dfrac{4t - 2}{t - 1}$. Do đó $f(x) = \dfrac{4x - 2}{x - 1}$.

Vậy
$$I = \int_2^3 f(x)\,dx = \int_2^3 \left(\frac{4x - 2}{x - 1}\right)dx = \int_2^3 \left(4 + \frac{2}{x - 1}\right)dx = \left.(4x + 2\ln|x - 1|)\right|_2^3 = 4 + 2\ln 2.$$
*(Đáp án A)*

## Dạng 5. Đổi vai trò của biến $x$ và $y$

Cho hàm số $f(x)$ thỏa mãn $x = G(f(x))$, trong đó $G(t)$ là hàm đơn điệu trên $\mathbb{R}$. Tính tích phân $I = \int_a^b f(x)\,dx$.

**Phương pháp.** Đặt $y = f(x) \Rightarrow x = G(y) \Rightarrow dx = G'(y)\,dy$.

Đổi cận: $x = a \Rightarrow G(y) = a \Rightarrow y = \alpha;\ x = b \Rightarrow G(y) = b \Rightarrow y = \beta$.

Do đó $I = \int_a^b f(x)\,dx = \int_\alpha^\beta y\cdot G'(y)\,dy$.

**Thí dụ 6.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ thỏa mãn $f^3(x) + f(x) = x$. Tính $I = \int_0^2 f(x)\,dx$.*

A. $I = \dfrac{5}{4}$. &emsp; B. $I = 14$. &emsp; C. $I = 0$. &emsp; D. $I = \dfrac{3}{4}$.

**Lời giải.** Đặt $y = f(x) \Rightarrow y^3 + y = x$ và $dx = (3y^2 + 1)\,dy$.

Đổi cận: $x = 0 \Rightarrow y^3 + y = 0 \Rightarrow y = 0;\ x = 2 \Rightarrow y^3 + y = 2 \Rightarrow y = 1$.

Do đó
$$I = \int_0^2 f(x)\,dx = \int_0^1 y(3y^2 + 1)\,dy = \int_0^1 (3y^3 + y)\,dy = \left.\left(\frac{3y^4}{4} + \frac{y^2}{2}\right)\right|_0^1 = \frac{5}{4}.$$
*(Đáp án A)*

## Dạng 6. Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ và thỏa mãn $f(x) + f(-x) = g(x),\ \forall x \in \mathbb{R}$. Tính tích phân $I = \int_{-a}^a f(x)\,dx\ (a > 0)$

**Phương pháp.** Đặt $x = -t \Rightarrow dx = -dt$. Đổi cận: $x = -a \Rightarrow t = a;\ x = a \Rightarrow t = -a$.

Do đó $I = \int_{-a}^a f(x)\,dx = \int_a^{-a} f(-t)(-dt) = \int_{-a}^a f(-t)\,dt = \int_{-a}^a f(-x)\,dx$.

Suy ra $2I = \int_{-a}^a [f(x) + f(-x)]\,dx = \int_{-a}^a g(x)\,dx$. Vậy $I = \dfrac{1}{2}\int_{-a}^a g(x)\,dx$.

**Thí dụ 7** *(Trích đề minh họa của Bộ GD & ĐT năm 2017).* *Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ và thỏa mãn $f(x) + f(-x) = \sqrt{2 + 2\cos 2x},\ \forall x \in \mathbb{R}$. Tính tích phân $I = \int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} f(x)\,dx$.*

A. $I = -6$. &emsp; B. $I = 0$. &emsp; C. $I = -2$. &emsp; D. $I = 6$.

**Lời giải.** Đặt $x = -t \Rightarrow dx = -dt$. Đổi cận: $x = -\dfrac{3\pi}{2} \Rightarrow t = \dfrac{3\pi}{2};\ x = \dfrac{3\pi}{2} \Rightarrow t = -\dfrac{3\pi}{2}$.

Do đó:
$$I = \int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} f(x)\,dx = \int_{\frac{3\pi}{2}}^{-\frac{3\pi}{2}} f(-t)(-dt) = \int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} f(-t)\,dt = \int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} f(-x)\,dx.$$

Suy ra
$$2I = \int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} (f(x) + f(-x))\,dx = \int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} \sqrt{2 + 2\cos 2x}\,dx = 2\int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} |\cos x|\,dx$$
$$= 2\int_{-\frac{3\pi}{2}}^{-\frac{\pi}{2}} (-\cos x)\,dx + 2\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos x\,dx + 2\int_{\frac{\pi}{2}}^{\frac{3\pi}{2}} (-\cos x)\,dx = \left.-2\sin x\right|_{-\frac{3\pi}{2}}^{-\frac{\pi}{2}} + \left.2\sin x\right|_{-\frac{\pi}{2}}^{\frac{\pi}{2}} - \left.2\sin x\right|_{\frac{\pi}{2}}^{\frac{3\pi}{2}} = 12.$$
Vậy $I = 6$. *(Đáp án D)*

## Dạng 7. Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ và thỏa mãn $f(x) + f(a + b - x) = g(x),\ \forall x \in \mathbb{R}$. Tính tích phân $I = \int_a^b f(x)\,dx$

**Phương pháp.** Đặt $t = a + b - x \Rightarrow dx = -dt$. Đổi cận: $x = a \Rightarrow t = b;\ x = b \Rightarrow t = a$.

Do đó $I = \int_a^b f(x)\,dx = \int_b^a f(a + b - t)(-dt) = \int_a^b f(a + b - t)\,dt = \int_a^b f(a + b - x)\,dx$.

Suy ra $2I = \int_a^b [f(x) + f(a + b - x)]\,dx = \int_a^b g(x)\,dx$. Vậy $I = \dfrac{1}{2}\int_a^b g(x)\,dx$.

**Thí dụ 8.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ và thỏa mãn $f(x) + f\left(\dfrac{\pi}{2} - x\right) = \sin 2x,\ \forall x \in \mathbb{R}$. Tính tích phân $I = \int_0^{\frac{\pi}{2}} f(x)\,dx$.*

A. $I = \dfrac{1}{2}$. &emsp; B. $I = 1$. &emsp; C. $I = 0$. &emsp; D. $I = 2$.

**Lời giải.** Đặt $t = \dfrac{\pi}{2} - x \Rightarrow dx = -dt$. Đổi cận: $x = 0 \Rightarrow t = \dfrac{\pi}{2};\ x = \dfrac{\pi}{2} \Rightarrow t = 0$.

Do đó $I = \int_0^{\frac{\pi}{2}} f(x)\,dx = \int_{\frac{\pi}{2}}^0 f\left(\dfrac{\pi}{2} - t\right)(-dt) = \int_0^{\frac{\pi}{2}} f\left(\dfrac{\pi}{2} - t\right)dt = \int_0^{\frac{\pi}{2}} f\left(\dfrac{\pi}{2} - x\right)dx$.

Suy ra $2I = \int_0^{\frac{\pi}{2}} \left[f(x) + f\left(\dfrac{\pi}{2} - x\right)\right]dx = \int_0^{\frac{\pi}{2}} \sin 2x\,dx = 1$. Vậy $I = \dfrac{1}{2}$. *(Đáp án A)*

## Dạng 8. Kỹ thuật phương trình hàm

**Thí dụ 9.** *Cho hàm số $y = f(x)$ liên tục trên đoạn $[-3; 3]$ và thỏa mãn $3f(x) + 4f(-x) = \dfrac{1}{9 + x^2}$. Tính tích phân $I = \int_{-3}^3 f(x)\,dx$.*

A. $I = \dfrac{\pi}{6}$. &emsp; B. $I = \dfrac{\pi}{40}$. &emsp; C. $I = \dfrac{\pi}{42}$. &emsp; D. $I = \dfrac{\pi}{41}$.

**Lời giải.** Từ giả thiết, thay $x$ bằng $-x$ ta được $3f(-x) + 4f(x) = \dfrac{1}{9 + x^2}$.

Do đó ta có hệ:
$$\begin{cases} 3f(x) + 4f(-x) = \dfrac{1}{9 + x^2} \\ 3f(-x) + 4f(x) = \dfrac{1}{9 + x^2} \end{cases} \Leftrightarrow \begin{cases} 9f(x) + 12f(-x) = \dfrac{3}{9 + x^2} \\ 16f(x) + 12f(-x) = \dfrac{4}{9 + x^2} \end{cases} \Rightarrow f(x) = \frac{1}{7(9 + x^2)}.$$

Khi đó $I = \int_{-3}^3 f(x)\,dx = \dfrac{1}{7}\int_{-3}^3 \dfrac{1}{9 + x^2}\,dx$. Đặt $x = 3\tan t \Rightarrow dx = \dfrac{3}{\cos^2 t}\,dt$. Đổi cận: $x = -3 \Rightarrow t = -\dfrac{\pi}{4};\ x = 3 \Rightarrow t = \dfrac{\pi}{4}$. Do đó
$$I = \frac{1}{7}\int_{-\frac{\pi}{4}}^{\frac{\pi}{4}} \frac{1}{9 + 9\tan^2 t}\cdot \frac{3}{\cos^2 t}\,dt = \frac{1}{21}\int_{-\frac{\pi}{4}}^{\frac{\pi}{4}} dt = \left.\frac{t}{21}\right|_{-\frac{\pi}{4}}^{\frac{\pi}{4}} = \frac{\pi}{42}.$$

*Cách khác.* Ta có $3f(x) + 4f(-x) = \dfrac{1}{9 + x^2} \Leftrightarrow f(x) = \dfrac{1}{3}\left[\dfrac{1}{9 + x^2} - 4f(-x)\right]$. Khi đó
$$I = \int_{-3}^3 f(x)\,dx = \frac{1}{3}\int_{-3}^3 \left[\frac{1}{9 + x^2} - 4f(-x)\right]dx.$$

Xét $J = \int_{-3}^3 f(-x)\,dx$. Đặt $t = -x \Rightarrow dx = -dt$. Đổi cận: $x = -3 \Rightarrow t = 3;\ x = 3 \Rightarrow t = -3$. Do đó $J = -\int_3^{-3} f(t)\,dt = \int_{-3}^3 f(t)\,dt = \int_{-3}^3 f(x)\,dx = I$.

Vậy $I = \dfrac{1}{3}\left[\int_{-3}^3 \dfrac{dx}{9 + x^2} - 4I\right] \Leftrightarrow I = \dfrac{1}{7}\int_{-3}^3 \dfrac{dx}{9 + x^2} = \dfrac{\pi}{42}$. *(Đáp án C)*

**Thí dụ 10.** *Cho hàm số $f(x)$ liên tục trên $[0; 1]$ và thỏa mãn $2f(x) + 3f(1 - x) = \sqrt{1 - x^2}$. Tính tích phân $I = \int_0^1 f(x)\,dx$.*

A. $I = \dfrac{\pi}{20}$. &emsp; B. $I = \dfrac{\pi}{16}$. &emsp; C. $I = \dfrac{\pi}{6}$. &emsp; D. $I = \dfrac{\pi}{4}$.

**Lời giải.** Từ giả thiết, thay $x$ bằng $1 - x$ ta được $2f(1 - x) + 3f(x) = \sqrt{2x - x^2}$.

Do đó ta có hệ:
$$\begin{cases} 2f(x) + 3f(1 - x) = \sqrt{1 - x^2} \\ 2f(1 - x) + 3f(x) = \sqrt{2x - x^2} \end{cases} \Leftrightarrow \begin{cases} 4f(x) + 6f(1 - x) = 2\sqrt{1 - x^2} \\ 9f(x) + 6f(1 - x) = 3\sqrt{2x - x^2} \end{cases}$$
Suy ra $f(x) = \dfrac{3\sqrt{2x - x^2} - 2\sqrt{1 - x^2}}{5}$.

Vậy $I = \dfrac{1}{5}\int_0^1 \left(3\sqrt{2x - x^2} - 2\sqrt{1 - x^2}\right)dx = \dfrac{\pi}{20}$. *(Bấm máy tính cầm tay)*

*Cách khác.* Từ $2f(x) + 3f(1 - x) = \sqrt{1 - x^2}$, suy ra $f(x) = \dfrac{1}{2}\left[\sqrt{1 - x^2} - 3f(1 - x)\right]$. Khi đó $I = \int_0^1 f(x)\,dx = \dfrac{1}{2}\left[\int_0^1 \sqrt{1 - x^2}\,dx - 3\int_0^1 f(1 - x)\,dx\right]$.

Xét $J = \int_0^1 f(1 - x)\,dx$. Đặt $t = 1 - x \Rightarrow dt = -dx$. Đổi cận: $x = 0 \Rightarrow t = 1;\ x = 1 \Rightarrow t = 0$. Khi đó $J = -\int_1^0 f(t)\,dt = \int_0^1 f(t)\,dt = \int_0^1 f(x)\,dx = I$.

Vậy $I = \dfrac{1}{2}\left[\int_0^1 \sqrt{1 - x^2}\,dx - 3I\right]$. Suy ra $I = \dfrac{1}{5}\int_0^1 \sqrt{1 - x^2}\,dx = \dfrac{\pi}{20}$. *(Đáp án A)*

**Thí dụ 11.** *Cho hàm số $f(x)$ liên tục trên $\left[\dfrac{1}{2}; 2\right]$ và thỏa mãn $f(x) + 2f\left(\dfrac{1}{x}\right) = 3x$. Tính tích phân $I = \int_{\frac{1}{2}}^2 \dfrac{f(x)}{x}\,dx$.*

A. $I = \dfrac{1}{2}$. &emsp; B. $I = \dfrac{3}{2}$. &emsp; C. $I = \dfrac{5}{2}$. &emsp; D. $I = \dfrac{7}{2}$.

**Lời giải.** Từ giả thiết, thay $x$ bằng $\dfrac{1}{x}$ ta được $f\left(\dfrac{1}{x}\right) + 2f(x) = \dfrac{3}{x}$. Do đó ta có hệ:
$$\begin{cases} f(x) + 2f\left(\dfrac{1}{x}\right) = 3x \\ f\left(\dfrac{1}{x}\right) + 2f(x) = \dfrac{3}{x} \end{cases} \Leftrightarrow \begin{cases} f(x) + 2f\left(\dfrac{1}{x}\right) = 3x \\ 4f(x) + 2f\left(\dfrac{1}{x}\right) = \dfrac{6}{x}. \end{cases}$$

Suy ra $f(x) = \dfrac{2}{x} - x$. Khi đó
$$I = \int_{\frac{1}{2}}^2 \frac{f(x)}{x}\,dx = \int_{\frac{1}{2}}^2 \left(\frac{2}{x^2} - 1\right)dx = \left.\left(-\frac{2}{x} - x\right)\right|_{\frac{1}{2}}^2 = \frac{3}{2}.$$

*Cách khác.* Từ $f(x) + 2f\left(\dfrac{1}{x}\right) = 3x$ suy ra $f(x) = 3x - 2f\left(\dfrac{1}{x}\right)$. Khi đó
$$I = \int_{\frac{1}{2}}^2 \frac{f(x)}{x}\,dx = \int_{\frac{1}{2}}^2 \left(3 - 2\frac{f\left(\frac{1}{x}\right)}{x}\right)dx = 3\int_{\frac{1}{2}}^2 dx - 2\int_{\frac{1}{2}}^2 \frac{f\left(\frac{1}{x}\right)}{x}\,dx.$$

Xét $J = \int_{\frac{1}{2}}^2 \dfrac{f\left(\frac{1}{x}\right)}{x}\,dx$. Đặt $t = \dfrac{1}{x}$, suy ra $dt = -\dfrac{1}{x^2}\,dx = -t^2\,dx \Rightarrow dx = -\dfrac{1}{t^2}\,dt$.

Đổi cận: $x = \dfrac{1}{2} \Rightarrow t = 2;\ x = 2 \Rightarrow t = \dfrac{1}{2}$. Khi đó
$$J = \int_2^{\frac{1}{2}} t f(t)\left(-\frac{1}{t^2}\right)dt = \int_{\frac{1}{2}}^2 \frac{f(t)}{t}\,dt = \int_{\frac{1}{2}}^2 \frac{f(x)}{x}\,dx = I.$$

Vậy $I = 3\int_{\frac{1}{2}}^2 dx - 2I$. Suy ra $I = \int_{\frac{1}{2}}^2 dx = \dfrac{3}{2}$. *(Đáp án B)*

**Thí dụ 12.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R} \setminus \left\{\dfrac{1}{2}\right\}$ thỏa mãn*
$$f(x - 1) - 3f\left(\frac{x - 1}{1 - 2x}\right) = 1 - 2x,\ \forall x \ne \frac{1}{2}.$$
*Biết $\int_1^2 f(x)\,dx = a + b\ln 3 + c\ln 5$ với $a, b, c$ là các số hữu tỉ. Giá trị của $2a + b + c$ bằng*

A. $\dfrac{1}{2}$. &emsp; B. $1$. &emsp; C. $\dfrac{5}{16}$. &emsp; D. $\dfrac{11}{16}$.

**Lời giải.** Đặt $\dfrac{x - 1}{1 - 2x} = y - 1 \Rightarrow x = \dfrac{y}{2y - 1} \Rightarrow x - 1 = \dfrac{1 - y}{2y - 1}$.

Suy ra $f\left(\dfrac{1 - y}{2y - 1}\right) - 3f(y - 1) = \dfrac{-1}{2y - 1},\ \forall y \ne \dfrac{1}{2}$.

Suy ra $f\left(\dfrac{x - 1}{1 - 2x}\right) - 3f(x - 1) = \dfrac{-1}{2x - 1},\ \forall x \ne \dfrac{1}{2}$.

Do đó
$$\begin{cases} f(x - 1) - 3f\left(\dfrac{x - 1}{1 - 2x}\right) = 1 - 2x,\ \forall x \ne \dfrac{1}{2} \\ f\left(\dfrac{x - 1}{1 - 2x}\right) - 3f(x - 1) = \dfrac{-1}{2x - 1},\ \forall x \ne \dfrac{1}{2}. \end{cases}$$

Suy ra $-8f(x - 1) = 1 - 2x + \dfrac{3}{1 - 2x} \Leftrightarrow f(x - 1) = \dfrac{1}{8}\left(-1 + 2x + \dfrac{3}{2x - 1}\right),\ \forall x \ne \dfrac{1}{2}$.

Suy ra $f(x) = \dfrac{1}{8}\left(1 + 2x + \dfrac{3}{2x + 1}\right),\ \forall x \ne -\dfrac{1}{2}$.

Khi đó
$$I = \int_1^2 f(x)\,dx = \frac{1}{8}\int_1^2 \left(1 + 2x + \frac{3}{2x + 1}\right)dx = \left.\frac{1}{8}\left(x + x^2 + \frac{3}{2}\ln|2x + 1|\right)\right|_1^2 = \frac{1}{2} - \frac{3}{16}\ln 3 + \frac{3}{16}\ln 5.$$

Suy ra $a = \dfrac{1}{2},\ b = -\dfrac{3}{16},\ c = \dfrac{3}{16}$. Vậy $2a + b + c = 1$. *(Đáp án B)*

## Dạng 9. Kỹ thuật biến đổi

**Thí dụ 13.** *Cho hàm số $f(x)$ có đạo hàm liên tục trên $(0; +\infty)$, biết $f'(x) + (2x + 3)f^2(x) = 0$, $f(x) > 0$ với mọi $x > 0$, $f(1) = \dfrac{1}{6}$ và $\int_1^2 f(x)\,dx = a\ln 2 + b\ln 3$ với $a, b$ là các số hữu tỉ. Giá trị của $a + b$ bằng*

A. $1$. &emsp; B. $-1$. &emsp; C. $2$. &emsp; D. $-3$.

**Lời giải.** Ta có: $f'(x) + (2x + 3)f^2(x) = 0 \Leftrightarrow \dfrac{f'(x)}{f^2(x)} = -(2x + 3)$ (do $f(x) > 0$).

Suy ra: $\int \dfrac{f'(x)}{f^2(x)}\,dx = -\int (2x + 3)\,dx \Leftrightarrow -\dfrac{1}{f(x)} = -x^2 - 3x + C$.

Suy ra $f(x) = \dfrac{1}{x^2 + 3x - C}$. Vì $f(1) = \dfrac{1}{6}$ nên $C = -2$. Suy ra: $f(x) = \dfrac{1}{x^2 + 3x + 2} = \dfrac{1}{x + 1} - \dfrac{1}{x + 2}$.

Do đó $I = \int_1^2 f(x)\,dx = \int_1^2 \left(\dfrac{1}{x + 1} - \dfrac{1}{x + 2}\right)dx = \left.(\ln|x + 1| - \ln|x + 2|)\right|_1^2 = -3\ln 2 + 2\ln 3 = a\ln 2 + b\ln 3$.

Suy ra $a = -3;\ b = 2$. Vậy $a + b = -1$. *(Đáp án B)*

**Thí dụ 14.** *Cho hàm số $f(x)$ liên tục trên $[0; 6]$ thỏa mãn $f(x) > -1$, $f(0) = 0$ và $f'(x)\sqrt{x^2 + 1} = 2x\sqrt{f(x) + 1}$. Khi đó $\int_0^6 f(x)\,dx$ bằng*

A. $9$. &emsp; B. $72$. &emsp; C. $78$. &emsp; D. $66$.

**Lời giải.** Từ giả thiết suy ra $\dfrac{f'(x)}{\sqrt{f(x) + 1}} = \dfrac{2x}{\sqrt{x^2 + 1}}$.

Suy ra: $\int \dfrac{f'(x)}{\sqrt{f(x) + 1}}\,dx = \int \dfrac{2x}{\sqrt{x^2 + 1}}\,dx \Leftrightarrow 2\sqrt{f(x) + 1} = 2\sqrt{x^2 + 1} + C$.

Vì $f(0) = 0$ nên $C = 0$. Suy ra $f(x) = x^2$. Vậy $\int_0^6 f(x)\,dx = \int_0^6 x^2\,dx = \left.\dfrac{x^3}{3}\right|_0^6 = 72$. *(Đáp án B)*

**Thí dụ 15.** *Cho hàm số $f(x)$ có đạo hàm và liên tục trên $[1; 4]$, đồng biến trên $[1; 4]$, thoả mãn $x + 2x f(x) = [f'(x)]^2$ với mọi $x \in [1; 4]$. Biết rằng $f(1) = \dfrac{3}{2}$, tính tích phân $I = \int_1^4 f(x)\,dx$.*

A. $I = \dfrac{1186}{45}$. &emsp; B. $I = \dfrac{1187}{45}$. &emsp; C. $I = \dfrac{1188}{45}$. &emsp; D. $I = \dfrac{9}{2}$.

**Lời giải.** Nhận xét: Do $f(x)$ đồng biến trên $[1; 4]$ nên $f'(x) \ge 0,\ \forall x \in [1; 4]$.

Từ giả thiết ta có $x[1 + 2f(x)] = [f'(x)]^2$. Suy ra $f'(x) = \sqrt{x}\cdot \sqrt{1 + 2f(x)},\ \forall x \in [1; 4]$. Suy ra
$$\frac{2f'(x)}{2\sqrt{1 + 2f(x)}} = \sqrt{x} \Rightarrow \int \frac{2f'(x)}{2\sqrt{1 + 2f(x)}}\,dx = \int \sqrt{x}\,dx.$$

Do đó $\sqrt{1 + 2f(x)} = \dfrac{2}{3}x\sqrt{x} + C$. Vì $f(1) = \dfrac{3}{2}$ nên $C = \dfrac{4}{3}$. Suy ra
$$f(x) = \frac{\left(\frac{2}{3}x\sqrt{x} + \frac{4}{3}\right)^2 - 1}{2} = \frac{2}{9}x^3 + \frac{8}{9}x\sqrt{x} + \frac{7}{18}.$$

Vậy $\int_1^4 f(x)\,dx = \int_1^4 \left(\dfrac{2}{9}x^3 + \dfrac{8}{9}x\sqrt{x} + \dfrac{7}{18}\right)dx = \dfrac{1186}{45}$. *(Đáp án A)*

**Thí dụ 16.** *Cho hàm số $y = f(x)$ có đạo hàm trên $[0; 3]$, thỏa mãn $\begin{cases} f(3 - x)\cdot f(x) = 1 \\ f(x) \ne -1 \end{cases}$ với mọi $x \in [0; 3]$ và $f(0) = \dfrac{1}{2}$. Tính tích phân*
$$I = \int_0^3 \frac{x f'(x)}{[1 + f(3 - x)]^2 \cdot f^2(x)}\,dx.$$

A. $I = \dfrac{1}{2}$. &emsp; B. $I = 1$. &emsp; C. $I = \dfrac{3}{2}$. &emsp; D. $I = \dfrac{5}{2}$.

**Lời giải.** Từ giả thiết $f(3 - x)\cdot f(x) = 1$ và $f(0) = \dfrac{1}{2}$ suy ra $f(3) = 2$. Ta có: $[1 + f(3 - x)]^2\cdot f^2(x) = [1 + f(x)]^2$ (vì $f(3 - x)\cdot f(x) = 1$). Do đó:
$$I = \int_0^3 \frac{x f'(x)}{[1 + f(x)]^2}\,dx = -\int_0^3 x\,d\left(\frac{1}{1 + f(x)}\right) = \left.-\frac{x}{1 + f(x)}\right|_0^3 + \int_0^3 \frac{1}{1 + f(x)}\,dx = -1 + J.$$

Tính $J = \int_0^3 \dfrac{1}{1 + f(x)}\,dx \overset{t = 3 - x}{=} -\int_3^0 \dfrac{1}{1 + f(3 - t)}\,dt = \int_0^3 \dfrac{1}{1 + f(3 - t)}\,dt = \int_0^3 \dfrac{1}{1 + f(3 - x)}\,dx$.

Suy ra
$$2J = \int_0^3 \frac{1}{1 + f(x)}\,dx + \int_0^3 \frac{1}{1 + f(3 - x)}\,dx = \int_0^3 1\,dx = 3$$
(vì $f(3 - x)\cdot f(x) = 1$). Suy ra $J = \dfrac{3}{2}$. Vậy $I = \dfrac{1}{2}$. *(Đáp án A)*

## Dạng 10. Một vài dạng khác

**Thí dụ 17** *(Trích đề tham khảo của Bộ GD & ĐT năm 2018).* *Cho hàm số $f(x)$ có đạo hàm liên tục trên đoạn $[0; 1]$ thỏa mãn $f(1) = 0$, $\int_0^1 [f'(x)]^2\,dx = 7$ và $\int_0^1 x^2 f(x)\,dx = \dfrac{1}{3}$. Tích phân $\int_0^1 f(x)\,dx$ bằng*

A. $\dfrac{7}{5}$. &emsp; B. $1$. &emsp; C. $\dfrac{7}{4}$. &emsp; D. $4$.

**Lời giải.** Xét tích phân $\int_0^1 x^2 f(x)\,dx$. Đặt $\begin{cases} u = f(x) \\ dv = x^2\,dx \end{cases} \Rightarrow \begin{cases} du = f'(x)\,dx \\ v = \dfrac{x^3}{3}. \end{cases}$ Khi đó:
$$\frac{1}{3} = \int_0^1 x^2 f(x)\,dx = \left.\frac{x^3 f(x)}{3}\right|_0^1 - \int_0^1 \frac{x^3}{3} f'(x)\,dx = -\frac{1}{3}\int_0^1 x^3 f'(x)\,dx \quad (\text{do } f(1) = 0).$$

Suy ra $\int_0^1 x^3 f'(x)\,dx = -1$. Tìm $k$ sao cho $\int_0^1 [f'(x) - k x^3]^2\,dx = 0$. Ta có:
$$\int_0^1 [f'(x) - k x^3]^2\,dx = \int_0^1 (f'(x))^2\,dx - 2k\int_0^1 x^3 f'(x)\,dx + k^2\int_0^1 x^6\,dx = 7 - 2k\cdot (-1) + k^2\cdot \frac{1}{7} = 0 \Leftrightarrow k = -7.$$

Do đó $\int_0^1 [f'(x) + 7x^3]^2\,dx = 0 \Leftrightarrow f'(x) + 7x^3 = 0 \Leftrightarrow f'(x) = -7x^3$. Suy ra $f(x) = -\dfrac{7}{4}x^4 + C$.

Vì $f(1) = 0$ nên $C = \dfrac{7}{4}$. Do đó $f(x) = -\dfrac{7}{4}x^4 + \dfrac{7}{4}$.

Vậy $\int_0^1 f(x)\,dx = \int_0^1 \left(-\dfrac{7}{4}x^4 + \dfrac{7}{4}\right)dx = \left.\left(-\dfrac{7}{20}x^5 + \dfrac{7}{4}x\right)\right|_0^1 = \dfrac{7}{5}$.

*Cách khác.* Ta có $\int_0^1 x^3 f'(x)\,dx = -1$. Áp dụng bất đẳng thức Hölder ta có:
$$7 = 7\cdot (-1)^2 = 7\left(\int_0^1 x^3 f'(x)\,dx\right)^2 \le 7\int_0^1 (x^3)^2\,dx \cdot \int_0^1 (f'(x))^2\,dx = 7\cdot \frac{1}{7}\cdot \int_0^1 (f'(x))^2\,dx = \int_0^1 (f'(x))^2\,dx.$$

Đẳng thức xảy ra $\Leftrightarrow f'(x) = k x^3$ với $k \in \mathbb{R}$. Ta có $-1 = \int_0^1 x^3 f'(x)\,dx = \int_0^1 x^3\cdot k x^3\,dx = k\int_0^1 x^6\,dx = \left.\dfrac{k x^7}{7}\right|_0^1 = \dfrac{k}{7}$. Suy ra $k = -7$.

Do đó $f'(x) = -7x^3$. Suy ra $f(x) = -\dfrac{7}{4}x^4 + C$. Vì $f(1) = 0$ nên $C = \dfrac{7}{4}$. Do đó $f(x) = -\dfrac{7}{4}x^4 + \dfrac{7}{4}$.

Vậy $\int_0^1 f(x)\,dx = \int_0^1 \left(-\dfrac{7}{4}x^4 + \dfrac{7}{4}\right)dx = \left.\left(-\dfrac{7}{20}x^5 + \dfrac{7}{4}x\right)\right|_0^1 = \dfrac{7}{5}$. *(Đáp án A)*

*Chú ý. Bất đẳng thức Hölder:* Cho hai hàm số $f(x)$ và $g(x)$ liên tục trên đoạn $[a; b]$. Khi đó
$$\left[\int_a^b f(x)\cdot g(x)\,dx\right]^2 \le \int_a^b f^2(x)\,dx \cdot \int_a^b g^2(x)\,dx.$$
Đẳng thức xảy ra $\Leftrightarrow f(x) = k g(x),\ k \in \mathbb{R}$.

**Thí dụ 18** *(Trích đề minh họa của Bộ GD & ĐT năm 2017).* *Cho hàm số $f(x)$ thỏa mãn $\int_0^1 (x + 1)f'(x)\,dx = 10$ và $2f(1) - f(0) = 2$. Tính $I = \int_0^1 f(x)\,dx$.*

A. $I = -12$. &emsp; B. $I = 8$. &emsp; C. $I = 12$. &emsp; D. $I = -8$.

**Lời giải.** Xét tích phân $\int_0^1 (x + 1)f'(x)\,dx$. Đặt $\begin{cases} u = x + 1 \\ dv = f'(x)\,dx \end{cases} \Rightarrow \begin{cases} du = dx \\ v = f(x). \end{cases}$ Khi đó
$$10 = \int_0^1 (x + 1)f'(x)\,dx = \left.(x + 1)f(x)\right|_0^1 - \int_0^1 f(x)\,dx = 2f(1) - f(0) - \int_0^1 f(x)\,dx = 2 - \int_0^1 f(x)\,dx.$$
Suy ra $\int_0^1 f(x)\,dx = -8$. *(Đáp án D)*

*Nhận xét.* Nếu trong bài toán có xuất hiện tích phân dạng $\int_a^b g(x)\cdot f'(x)\,dx$ ta nghĩ ngay đến việc áp dụng công thức tích phân từng phần với cách đặt $u = g(x);\ dv = f'(x)\,dx$.

**Thí dụ 19.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ và thỏa mãn $\int_0^{\frac{\pi}{4}} \tan x\cdot f(\cos^2 x)\,dx = 1$, $\int_e^{e^2} \dfrac{f(\ln^2 x)}{x\ln x}\,dx = 1$. Tính tích phân $I = \int_{\frac{1}{4}}^2 \dfrac{f(2x)}{x}\,dx$.*

A. $I = 1$. &emsp; B. $I = 2$. &emsp; C. $I = 3$. &emsp; D. $I = 4$.

**Lời giải.** Xét $A = \int_0^{\frac{\pi}{4}} \tan x\cdot f(\cos^2 x)\,dx = 1$.

Đặt $t = \cos^2 x$. Suy ra $dt = -2\sin x\cos x\,dx = -2\cos^2 x\tan x\,dx = -2t\cdot \tan x\,dx \Rightarrow \tan x\,dx = -\dfrac{dt}{2t}$.

Đổi cận: $x = 0 \Rightarrow t = 1;\ x = \dfrac{\pi}{4} \Rightarrow t = \dfrac{1}{2}$. Khi đó
$$1 = A = -\frac{1}{2}\int_1^{\frac{1}{2}} \frac{f(t)}{t}\,dt = \frac{1}{2}\int_{\frac{1}{2}}^1 \frac{f(t)}{t}\,dt = \frac{1}{2}\int_{\frac{1}{2}}^1 \frac{f(x)}{x}\,dx.$$
Suy ra $\int_{\frac{1}{2}}^1 \dfrac{f(x)}{x}\,dx = 2$.

Xét $B = \int_e^{e^2} \dfrac{f(\ln^2 x)}{x\ln x}\,dx = 1$. Đặt $u = \ln^2 x$. Suy ra $du = \dfrac{2\ln x}{x}\,dx = \dfrac{2\ln^2 x}{x\ln x}\,dx = \dfrac{2u}{x\ln x}\,dx \Rightarrow \dfrac{dx}{x\ln x} = \dfrac{du}{2u}$.

Đổi cận: $x = e \Rightarrow u = 1;\ x = e^2 \Rightarrow u = 4$. Khi đó $1 = B = \dfrac{1}{2}\int_1^4 \dfrac{f(u)}{u}\,du = \dfrac{1}{2}\int_1^4 \dfrac{f(x)}{x}\,dx$. Suy ra $\int_1^4 \dfrac{f(x)}{x}\,dx = 2$.

Xét tích phân cần tính $I = \int_{\frac{1}{4}}^2 \dfrac{f(2x)}{x}\,dx$. Đặt $v = 2x$, suy ra $dx = \dfrac{1}{2}\,dv,\ x = \dfrac{v}{2}$.

Đổi cận: $x = \dfrac{1}{4} \Rightarrow v = \dfrac{1}{2};\ x = 2 \Rightarrow v = 4$. Khi đó
$$I = \int_{\frac{1}{2}}^4 \frac{f(v)}{v}\,dv = \int_{\frac{1}{2}}^4 \frac{f(x)}{x}\,dx = \int_{\frac{1}{2}}^1 \frac{f(x)}{x}\,dx + \int_1^4 \frac{f(x)}{x}\,dx = 2 + 2 = 4.$$
*(Đáp án D)*

## Bài tập tự luyện

**Bài 1.** Cho hàm số $f(x)$ xác định và liên tục trên đoạn $\left[\dfrac{1}{2}; 2\right]$ và thỏa mãn $f(x) + f\left(\dfrac{1}{x}\right) = x^2 + \dfrac{1}{x^2} + 2$. Khi đó $\int_{\frac{1}{2}}^2 \dfrac{f(x)}{x^2 + 1}\,dx$ bằng:
A. $\dfrac{3}{2}$. &emsp; B. $2$. &emsp; C. $\dfrac{5}{2}$. &emsp; D. $3$.

**Bài 2.** Cho hàm số $f(x)$ có đạo hàm liên tục trên đoạn $[0; 1]$, thỏa mãn $\int_1^2 f(x - 1)\,dx = 3$ và $f(1) = 4$. Khi đó $\int_0^1 x^3 f'(x^2)\,dx$ bằng:
A. $\dfrac{1}{2}$. &emsp; B. $-\dfrac{1}{2}$. &emsp; C. $-1$. &emsp; D. $1$.

**Bài 3.** Cho hàm số $f(x)$ chẵn và liên tục trên đoạn $[-1; 1]$ và thỏa mãn $\int_0^1 f(x)\,dx = 2020$. Khi đó $\int_{-1}^1 \dfrac{f(x)}{2019^x + 1}\,dx$ bằng:
A. $2020$. &emsp; B. $0$. &emsp; C. $\dfrac{1}{2020}$. &emsp; D. $4040$.

**Bài 4.** Cho hàm số $f(x)$ liên tục trên đoạn $[3; 7]$, thỏa mãn $f(x) = f(10 - x)$ và $\int_3^7 f(x)\,dx = 4$. Khi đó $\int_3^7 x f(x)\,dx$ bằng:
A. $20$. &emsp; B. $30$. &emsp; C. $40$. &emsp; D. $50$.

**Bài 5.** Cho hàm số $f(x)$ có đạo hàm liên tục trên đoạn $\left[0; \dfrac{\pi}{2}\right]$, thỏa mãn $\int_0^{\frac{\pi}{2}} f'(x)\cos^2 x\,dx = \dfrac{\pi}{4}$ và $f(0) = 1$. Biết $\int_0^{\frac{\pi}{2}} f(x)\sin 2x\,dx = a\pi + b$ với $a, b$ là các số hữu tỷ. Mệnh đề nào dưới đây đúng?
A. $4a = b$. &emsp; B. $a = 4b$. &emsp; C. $4a = -b$. &emsp; D. $a = -4b$.

**Bài 6.** Cho hàm số $f(x)$ có đạo hàm liên tục trên đoạn $[0; 1]$, thỏa mãn $\int_0^1 f'(x)\sin(\pi x)\,dx = \pi$ và $\int_0^1 (f(x))^2\,dx = 2$. Khi đó $\int_0^1 f\left(\dfrac{x}{2}\right)dx$ bằng:
A. $-\dfrac{4}{\pi}$. &emsp; B. $-\dfrac{6}{\pi}$. &emsp; C. $\dfrac{4}{\pi}$. &emsp; D. $\dfrac{6}{\pi}$.

**Bài 7.** Cho hàm số $f(x)$ có đạo hàm liên tục trên đoạn $[0; 1]$, thỏa mãn $3f(x) + x f'(x) = x^{2019},\ \forall x \in [0; 1]$. Khi đó $\int_0^1 f(x)\,dx$ bằng:
A. $\dfrac{1}{4084440}$. &emsp; B. $\dfrac{1}{4082418}$. &emsp; C. $\dfrac{1}{4082420}$. &emsp; D. $\dfrac{1}{4078380}$.

**Bài 8.** Cho hàm số $f(x)$ xác định và liên tục trên $\mathbb{R}$ và thỏa mãn $2f(x) + f(1 - x) = x^2,\ \forall x \in \mathbb{R}$. Khi đó $\int_{-1}^2 f(x)\,dx$ bằng:
A. $1$. &emsp; B. $\dfrac{7}{3}$. &emsp; C. $\dfrac{1}{2}$. &emsp; D. $\dfrac{1}{9}$.

**Bài 9.** Cho hàm số $f(x)$ có đạo hàm, liên tục trên $\mathbb{R}$ và thỏa mãn $2^{f(x)} + f(x) = x + 1,\ \forall x \in \mathbb{R}$. Khi đó $\int_0^2 f(x)\,dx$ bằng:
A. $\dfrac{7}{2} - \dfrac{1}{\ln 2}$. &emsp; B. $\dfrac{5}{2} - \dfrac{3}{\ln 2}$. &emsp; C. $\dfrac{7}{2} - \ln 2$. &emsp; D. $\dfrac{5}{2} + \ln 2$.

**Bài 10.** Cho hàm số $f(x)$ thỏa mãn $f(2) = -\dfrac{1}{3}$ và $f'(x) = 2x[f(x)]^2$ với mọi $x \in \mathbb{R}$. Giá trị của $\int_2^3 f(x)\,dx$ bằng:
A. $\dfrac{1}{2} - \ln\dfrac{3}{2}$. &emsp; B. $-\dfrac{1}{2} + \ln\dfrac{3}{2}$. &emsp; C. $\dfrac{1}{2} - \ln\dfrac{2}{3}$. &emsp; D. $\dfrac{1}{2} + \ln\dfrac{3}{2}$.
