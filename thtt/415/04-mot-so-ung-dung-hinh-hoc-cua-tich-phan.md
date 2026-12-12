---
layout: thtt_article
title: "Một số ứng dụng hình học của tích phân"
slug: "04-mot-so-ung-dung-hinh-hoc-cua-tich-phan"
section: "Chuẩn bị thi vào đại học"
author: "Lê Hồ Quý (GV THPT Duy Tân, Kon Tum)"
issue: 415
month: "01"
year: 2012
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/415/04-mot-so-ung-dung-hinh-hoc-cua-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

## I. Kiến thức cần nhớ

### 1. Tính diện tích hình phẳng

a) Diện tích hình phẳng giới hạn bởi đồ thị của hàm số $y = f(x)$ liên tục trên đoạn $[a; b]$, trục hoành và hai đường thẳng $x = a$, $x = b$ là:

$$S = \int_a^b |f(x)| \, \mathrm{d}x. \qquad (1)$$

b) Diện tích hình phẳng giới hạn bởi đồ thị các hàm số $y = f(x)$, $y = g(x)$ liên tục trên đoạn $[a; b]$ và hai đường thẳng $x = a$, $x = b$ là:

$$S = \int_a^b |f(x) - g(x)| \, \mathrm{d}x. \qquad (2)$$

### 2. Tính thể tích khối tròn xoay

a) Hình phẳng giới hạn bởi đồ thị hàm số $y = f(x)$ liên tục và không âm trên đoạn $[a; b]$, trục hoành và hai đường thẳng $x = a$, $x = b$, quay quanh trục hoành tạo nên một khối tròn xoay có thể tích là:

$$V = \pi \int_a^b f^2(x) \, \mathrm{d}x. \qquad (3)$$

b) Hình phẳng giới hạn bởi đường cong có phương trình $x = g(y)$ liên tục và không âm trên đoạn $[c; d]$, trục tung và hai đường thẳng $y = c$, $y = d$, quay quanh trục tung tạo nên một khối tròn xoay có thể tích là:

$$V = \pi \int_c^d g^2(y) \, \mathrm{d}y. \qquad (4)$$

## B. Một số dạng toán

### Dạng 1. Tính diện tích hình phẳng

Các bài toán tính diện tích hình phẳng thường có lược đồ chung để giải như sau:
- Tìm tọa độ giao điểm của các đường tạo nên hình phẳng.
- Vẽ minh họa miền cần tính diện tích (nếu thấy cần thiết).
- Sử dụng các công thức (1) hoặc (2) để tính toán.

**Thí dụ 1.** *Tính diện tích của hình phẳng giới hạn bởi các đường $y = \sqrt{4 - \dfrac{x^2}{4}}$ và $y = \dfrac{x^2}{4\sqrt{2}}$.*

*Lời giải.* Hoành độ giao điểm của hai đường trên là nghiệm của PT:

$$\sqrt{4 - \frac{x^2}{4}} = \frac{x^2}{4\sqrt{2}} \Leftrightarrow \frac{x^4}{32} + \frac{x^2}{4} - 4 = 0 \Leftrightarrow x^2 = 8 \Leftrightarrow x = \pm\sqrt{8}.$$

Trên đoạn $[-\sqrt{8}; \sqrt{8}]$ ta có $\dfrac{x^2}{4\sqrt{2}} \le \sqrt{4 - \dfrac{x^2}{4}}$ và do hình nhận trục tung là trục đối xứng (Hình 1) nên:

$$S = \int_{-\sqrt{8}}^{\sqrt{8}} \left(\sqrt{4 - \frac{x^2}{4}} - \frac{x^2}{4\sqrt{2}}\right) \mathrm{d}x = 2 \int_0^{\sqrt{8}} \left(\sqrt{4 - \frac{x^2}{4}} - \frac{x^2}{4\sqrt{2}}\right) \mathrm{d}x = \int_0^{\sqrt{8}} \sqrt{16 - x^2} \, \mathrm{d}x - \frac{1}{2\sqrt{2}} \int_0^{\sqrt{8}} x^2 \, \mathrm{d}x.$$

- Ta có $\displaystyle\int_0^{\sqrt{8}} x^2 \, \mathrm{d}x = \left.\frac{x^3}{3}\right|_0^{\sqrt{8}} = \frac{16\sqrt{2}}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-04-hinh1.svg' | relative_url }}" alt="Hình 1 — Miền phẳng giới hạn bởi nửa elip và parabol">
  <figcaption>Hình 1</figcaption>
</figure>

- Đặt $x = 4\sin t$, $t \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ thì $\mathrm{d}x = 4\cos t \, \mathrm{d}t$. Khi $x = 0 \Rightarrow t = 0$; khi $x = \sqrt{8} \Rightarrow t = \dfrac{\pi}{4}$. Do đó:

$$\int_0^{\sqrt{8}} \sqrt{16 - x^2} \, \mathrm{d}x = 16 \int_0^{\frac{\pi}{4}} \cos^2 t \, \mathrm{d}t = 8 \int_0^{\frac{\pi}{4}} (1 + \cos 2t) \, \mathrm{d}t = (8t + 4\sin 2t)\Big|_0^{\frac{\pi}{4}} = 2\pi + 4.$$

Vậy $S = 2\pi + \dfrac{4}{3}$ (đvdt). $\square$

---

**Thí dụ 2.** *Tính diện tích hình phẳng giới hạn bởi parabol $(P): y = x^2 - 2x$ và hai tiếp tuyến của $(P)$ đi qua điểm $A(2; -9)$.*

*Lời giải.* (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-04-hinh2.svg' | relative_url }}" alt="Hình 2 — Parabol và hai tiếp tuyến đi qua A(2; -9)">
  <figcaption>Hình 2</figcaption>
</figure>

PT của hai tiếp tuyến với $(P)$ đi qua điểm $A(2; -9)$ là $d_1: y = -4x - 1$; $d_2: y = 8x - 25$.

$d_1$ tiếp xúc với $(P)$ tại điểm $B(-1; 3)$ và $d_2$ tiếp xúc với $(P)$ tại điểm $C(5; 15)$. Diện tích hình phẳng phải tìm là:

$$S = \int_{-1}^2 \big(x^2 - 2x - (-4x - 1)\big) \, \mathrm{d}x + \int_2^5 \big(x^2 - 2x - (8x - 25)\big) \, \mathrm{d}x = \int_{-1}^2 (x + 1)^2 \, \mathrm{d}x + \int_2^5 (x - 5)^2 \, \mathrm{d}x = 18 \text{ (đvdt).} \quad \square$$

*Lưu ý.* Trong thực hành, nếu miền đang xét là miền không quen thuộc hoặc khó có thể vẽ minh họa được thì cách tốt nhất khi tính diện tích $S$ là dùng công thức $S = \displaystyle\int_a^b |f(x) - g(x)| \, \mathrm{d}x$, và xử lí theo cách tính tích phân các hàm chứa dấu giá trị tuyệt đối.

---

**Thí dụ 3.** *Tính diện tích hình phẳng giới hạn bởi đồ thị hàm số $y = \dfrac{x\ln^2(x^2 + 1)}{x^2 + 1}$, trục tung, trục hoành và đường thẳng $x = \sqrt{\mathrm{e} - 1}$.*

*Lời giải.* Gọi $S$ là diện tích cần tìm. Vì $\dfrac{x\ln^2(x^2 + 1)}{x^2 + 1} \ge 0, \; \forall x \in [0; \sqrt{\mathrm{e} - 1}]$ nên

$$S = \int_0^{\sqrt{\mathrm{e} - 1}} \frac{x\ln^2(x^2 + 1)}{x^2 + 1} \, \mathrm{d}x.$$

Đặt $t = \ln(x^2 + 1) \Rightarrow \mathrm{d}t = \dfrac{2x \, \mathrm{d}x}{x^2 + 1}$. Khi $x = 0 \Rightarrow t = 0$; khi $x = \sqrt{\mathrm{e} - 1} \Rightarrow t = 1$.

Vì vậy $S = \dfrac{1}{2} \displaystyle\int_0^1 t^2 \, \mathrm{d}t = \dfrac{1}{6}$ (đvdt). $\square$

---

**Thí dụ 4.** *Tính diện tích hình phẳng giới hạn bởi các đường $y = (\mathrm{e} + 1)x$, $y = (1 + \mathrm{e}^x)x$.*

*Lời giải.* Hoành độ giao điểm của hai đường trên là nghiệm của PT $(\mathrm{e} + 1)x = (1 + \mathrm{e}^x)x \Leftrightarrow x(\mathrm{e}^x - \mathrm{e}) = 0 \Leftrightarrow x = 0$ hoặc $x = 1$.

Gọi $S$ là diện tích cần tìm. Khi $0 < x < 1$ thì $\mathrm{e}^x - \mathrm{e} < 0$ nên ta có:

$$S = \int_0^1 |x(\mathrm{e}^x - \mathrm{e})| \, \mathrm{d}x = \int_0^1 x(\mathrm{e} - \mathrm{e}^x) \, \mathrm{d}x = \mathrm{e} \int_0^1 x \, \mathrm{d}x - \int_0^1 x\mathrm{e}^x \, \mathrm{d}x.$$

Ta có $\displaystyle\int_0^1 x \, \mathrm{d}x = \dfrac{1}{2}$. Từ công thức tích phân từng phần, ta có:

$$\int_0^1 x\mathrm{e}^x \, \mathrm{d}x = \left.x\mathrm{e}^x\right|_0^1 - \int_0^1 \mathrm{e}^x \, \mathrm{d}x = \mathrm{e} - \left.\mathrm{e}^x\right|_0^1 = 1.$$

Vậy $S = \dfrac{\mathrm{e}}{2} - 1$ (đvdt). $\square$

---

### Dạng 2. Tính thể tích vật thể tròn xoay

Để tính thể tích của khối tròn xoay khi quay một hình phẳng xung quanh một trục tọa độ, ta làm như sau:
- Tìm tọa độ giao điểm của các đường tạo nên hình phẳng.
- Viết PT $h(x, y) = 0$ (nếu có) thành $y = f(x)$ hoặc $x = g(y)$.
- Sử dụng công thức (3) hoặc (4) để tính toán.

**Thí dụ 5.** *Cho hình phẳng $H$ giới hạn bởi các đường $y = x\ln x$, $y = 0$, $x = \mathrm{e}$. Tính thể tích của khối tròn xoay tạo thành khi quay hình $H$ quanh trục $Ox$.*

*Lời giải.* PT hoành độ giao điểm của các đường $y = x\ln x$ và $y = 0$ là $x\ln x = 0 \Leftrightarrow \ln x = 0$ (do $x > 0$) $\Leftrightarrow x = 1$.

Thể tích khối tròn xoay phải tìm là:

$$V = \pi \int_1^{\mathrm{e}} y^2 \, \mathrm{d}x = \pi \int_1^{\mathrm{e}} (x\ln x)^2 \, \mathrm{d}x = \pi \int_1^{\mathrm{e}} x^2 \ln^2 x \, \mathrm{d}x.$$

Đặt $\begin{cases} u = \ln^2 x \\ \mathrm{d}v = x^2 \, \mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{2\ln x}{x} \, \mathrm{d}x \\ v = \dfrac{x^3}{3} \end{cases}$

$$\Rightarrow \int_1^{\mathrm{e}} x^2 \ln^2 x \, \mathrm{d}x = \left.\frac{x^3}{3}\ln^2 x\right|_1^{\mathrm{e}} - \frac{2}{3} \int_1^{\mathrm{e}} x^2 \ln x \, \mathrm{d}x = \frac{\mathrm{e}^3}{3} - \frac{2}{3} \int_1^{\mathrm{e}} x^2 \ln x \, \mathrm{d}x.$$

Đặt $\begin{cases} u = \ln x \\ \mathrm{d}v = x^2 \, \mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{\mathrm{d}x}{x} \\ v = \dfrac{x^3}{3} \end{cases}$

$$\Rightarrow \int_1^{\mathrm{e}} x^2 \ln x \, \mathrm{d}x = \left.\frac{x^3}{3}\ln x\right|_1^{\mathrm{e}} - \frac{1}{3} \int_1^{\mathrm{e}} x^2 \, \mathrm{d}x = \frac{2\mathrm{e}^3 + 1}{9}.$$

Vậy $V = \dfrac{\pi(5\mathrm{e}^3 - 2)}{27}$ (đvtt). $\square$

---

**Thí dụ 6.** *Tính thể tích của vật thể tròn xoay sinh ra khi quay hình phẳng $(H)$ giới hạn bởi đường thẳng $y = 4$ và parabol $y = (x - 2)^2$ quanh trục $Oy$.*

*Lời giải.* (Hình 3). Ta có $y = (x - 2)^2 \Leftrightarrow x = 2 \pm \sqrt{y}$, và khi $x \in [0; 4]$ thì $y \in [0; 4]$. Do đó parabol gồm hai nhánh: nhánh thứ nhất có phương trình $x = 2 + \sqrt{y}$; nhánh thứ hai có phương trình $x = 2 - \sqrt{y}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-04-hinh3.svg' | relative_url }}" alt="Hình 3 — Hình phẳng H giới hạn bởi y = (x-2)^2 và y = 4">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $V_1$ là thể tích vật thể tròn xoay sinh ra bởi hình phẳng giới hạn bởi $x = 2 + \sqrt{y}$, trục $Oy$ và hai đường thẳng $y = 0$, $y = 4$ quay xung quanh trục $Oy$; $V_2$ là thể tích vật thể tròn xoay sinh ra bởi hình phẳng giới hạn bởi $x = 2 - \sqrt{y}$, trục $Oy$ và hai đường thẳng $y = 0$, $y = 4$ quay xung quanh trục $Oy$.

Vậy thể tích khối tròn xoay phải tìm là:

$$V = V_1 - V_2 = \pi \int_0^4 (2 + \sqrt{y})^2 \, \mathrm{d}y - \pi \int_0^4 (2 - \sqrt{y})^2 \, \mathrm{d}y = \pi \int_0^4 \big((2 + \sqrt{y})^2 - (2 - \sqrt{y})^2\big) \, \mathrm{d}y = \pi \int_0^4 8\sqrt{y} \, \mathrm{d}y = \frac{128\pi}{3} \text{ (đvtt).} \quad \square$$

---

## Bài tập

**1.** Tính diện tích hình phẳng giới hạn bởi các đường:
- a) $y = -\sqrt{4 - x^2}$, $x^2 + 3y = 0$.
- b) $y = x^2$, $y = \dfrac{x^2}{8}$, $y = \dfrac{8}{x}$.
- c) $y^2 = x^3$, $y^2 = (2 - x)^3$.
- d) $y = -x^3 + 3x + 1$, $y = x^2 + x + 1$, $x = 2$.
- e) $y = |x^2 - 4x + 3|$, $y = x + 3$.
- f) $y = (x + 1)(\mathrm{e}^{2x} + 3)$, $y = 0$, $x = 0$, $x = 1$.
- g) $y = \dfrac{\sin x}{\sin x + \cos x}$, $y = 0$, $x = 0$, $x = \dfrac{\pi}{2}$.
- h) Parabol $(P): y = -x^2 + 4x - 3$ và các tiếp tuyến của $(P)$ tại các điểm $A(0; -3)$ và $B(3; 0)$.

*Đáp số.* a) $\dfrac{4\pi + \sqrt{3}}{3}$; b) $8\ln 2$; c) $\dfrac{8}{5}$; d) $\dfrac{37}{6}$; e) $\dfrac{109}{6}$; f) $\dfrac{3\mathrm{e}^2 + 17}{4}$; g) $\dfrac{\pi}{4}$; h) $\dfrac{9}{4}$.

**2.** Tính thể tích của khối tròn xoay sinh ra bởi các hình phẳng giới hạn bởi các đường:
- a) $y = 2x - x^2$, $y = 0$ khi nó quay xung quanh: (i) Trục $Ox$; (ii) Trục $Oy$.
- b) $y = \sqrt{\cos^6 x + \sin^6 x}$, $y = 0$, $x = 0$, $x = \dfrac{\pi}{2}$ khi nó quay quanh trục $Ox$.
- c) $y = \dfrac{1}{x^2 + 1}$, $y = 0$, $x = 0$, $x = 1$ khi nó quay quanh trục $Oy$.

*Đáp số.* a) $\dfrac{16\pi}{15}$ (quanh $Ox$) và $\dfrac{8\pi}{3}$ (quanh $Oy$); b) $\dfrac{3\pi^2}{16}$; c) $\pi\ln 2$.

**3.** Tính thể tích của khối tròn xoay tạo thành khi quay hình tròn $(x - 2)^2 + y^2 \le 1$ quanh trục $Oy$.

*Đáp số.* $4\pi^2$.
