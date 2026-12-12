---
layout: thtt_article
title: "Thể tích khối tròn xoay"
slug: "13-the-tich-khoi-tron-xoay"
section: "Diễn đàn dạy học toán"
author: "Tôn Nữ Thanh Thủy (GV THPT chuyên Lương Thế Vinh, Đồng Nai)"
issue: 397
month: "07"
year: 2010
magazine_pages: "27–29"
pages: "27–29"
lang: vi
permalink: /thtt/397/13-the-tich-khoi-tron-xoay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Một số học sinh thường gặp khó khăn khi tính thể tích khối tròn xoay tạo thành khi quay một hình phẳng quanh trục tung trong trường hợp không rút được $x$ theo $y$ một cách dễ dàng. Bài viết này hướng dẫn phương pháp giải quyết dạng toán đó.

### I. Lí thuyết

#### 1) Thể tích khối tròn xoay tạo thành khi hình phẳng quay quanh trục hoành
Cho hình phẳng $(H)$ giới hạn bởi bốn đường: $(C): y = f(x)$ liên tục trên $[a; b]$, trục hoành $x'Ox$, $(d_1): x = a$ và $(d_2): x = b$. Khi đó thể tích khối tròn xoay $(K)$ (Hình 1) là

$$V_{(K)} = \pi \int_a^b \left(f(x)\right)^2\,\mathrm{d}x = \pi \int_a^b y^2\,\mathrm{d}x.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/13-hinh-1-quay-ox.svg' | relative_url }}" alt="Hình 1 — Khối tròn xoay quay quanh trục hoành">
  <figcaption>Hình 1</figcaption>
</figure>

#### 2) Thể tích khối tròn xoay tạo thành khi hình phẳng quay quanh trục tung
Cho hình phẳng $(H)$ giới hạn bởi bốn đường: $(C): y = f(x)$ liên tục trên $[a; b]$, trục tung $y'Oy$, $(d_1): y = c$ và $(d_2): y = d$ với $c = \min\{f(a), f(b)\}$, $d = \max\{f(a), f(b)\}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/13-hinh-2-quay-oy.svg' | relative_url }}" alt="Hình 2 — Khối tròn xoay quay quanh trục tung">
  <figcaption>Hình 2</figcaption>
</figure>

- **a) Trường hợp 1:** Rút được $x = g(y)$ liên tục trên $[c; d]$. Thể tích khối tròn xoay $(T)$ (Hình 2) là
$$V_{(T)} = \pi \int_c^d \left(g(y)\right)^2\,\mathrm{d}y = \pi \int_c^d x^2\,\mathrm{d}y.$$
- **b) Trường hợp 2:** Không rút được $x$ theo $y$ dễ dàng:
  - Chứng minh $y = f(x)$ liên tục và đơn điệu trên $[a; b]$, suy ra tồn tại hàm ngược $x = g(y)$ liên tục và đơn điệu trên $[c; d]$.
  - Đổi biến $g(y) = x$ và $\mathrm{d}y = f'(x)\,\mathrm{d}x$. Khi đó (với $f$ đồng biến, $f(a)=c, f(b)=d$; trường hợp nghịch biến đổi cận tương ứng):
$$V_{(T)} = \pi \int_c^d \left(g(y)\right)^2\,\mathrm{d}y = \pi \int_a^b x^2 f'(x)\,\mathrm{d}x.$$

### II. Bài tập áp dụng

**Bài toán 1.** *Cho hình phẳng $(H)$ giới hạn bởi các đồ thị $(C): y = xe^x$; $(\Delta): y = x$; $(d): x = 1$.*
*a) Tính thể tích khối tròn xoay $(K)$ tạo thành khi cho $(H)$ quay quanh trục hoành.*
*b) Tính thể tích khối tròn xoay $(T)$ tạo thành khi cho $(H)$ quay quanh trục tung.*

**Lời giải.**
a) Thể tích khối tròn xoay $(K)$ là

$$V_{(K)} = \pi\left(\int_0^1 (xe^x)^2\,\mathrm{d}x - \int_0^1 x^2\,\mathrm{d}x\right).$$

Tính $I = \int_0^1 x^2 e^{2x}\,\mathrm{d}x$ bằng tích phân từng phần hai lần thu được $I = \dfrac{1}{4}(e^2 - 1)$. Vậy

$$V_{(K)} = \frac{\pi}{4}(e^2 - 1) - \frac{\pi}{3} = \frac{\pi}{12}(3e^2 - 7) \quad (\text{đvtt}).$$

b)
- Gọi $(T_1)$ là khối trụ có chiều cao $h = e$, bán kính đáy $R = 1 \Rightarrow V_{(T_1)} = \pi R^2 h = \pi e$ (đvtt).
- Gọi $(T_2)$ là khối tròn xoay sinh ra khi quay quanh trục tung hình phẳng $(H_2)$ giới hạn bởi trục tung, $(C)$ và $(d): y = e$. Vì $y = f(x) = xe^x$ liên tục, tăng trên $[0; 1]$ nên tồn tại hàm ngược $x = g(y)$ liên tục, tăng trên $[0; e]$. Đổi biến $x = g(y)$ với $y = xe^x \Rightarrow \mathrm{d}y = (e^x + xe^x)\,\mathrm{d}x$; cận $y = 0 \Rightarrow x = 0$, $y = e \Rightarrow x = 1$:

$$V_{(T_2)} = \pi \int_0^e g(y)^2\,\mathrm{d}y = \pi \int_0^1 x^2 (e^x + xe^x)\,\mathrm{d}x = \pi \int_0^1 (x^3 + x^2)e^x\,\mathrm{d}x = \pi(4 - e) \quad (\text{đvtt}).$$

- Gọi $(T_3)$ là khối tròn xoay sinh ra khi quay quanh trục tung hình phẳng $(H_3)$ giới hạn bởi $(\Delta)$, trục hoành và $x = 1$:

$$V_{(T_3)} = V_{\text{trụ}} - V_{\text{nón}} = \pi\cdot 1^2\cdot 1 - \frac{1}{3}\pi\cdot 1^2\cdot 1 = \frac{2}{3}\pi \quad (\text{đvtt}).$$

Vậy $V_{(T)} = V_{(T_1)} - V_{(T_2)} - V_{(T_3)} = \pi e - \pi(4 - e) - \dfrac{2}{3}\pi = \pi\left(2e - \dfrac{14}{3}\right)$ (đvtt). $\square$

**Bài toán 2.** *Tính thể tích của khối tròn xoay $\mathcal{H}$ tạo thành khi quay quanh trục tung hình phẳng $(H)$ giới hạn bởi ba đường $(C): y = \cos x$ với $x \in \left[0; \dfrac{\pi}{2}\right]$, trục tung và trục hoành (Hình 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/13-hinh-3-cosx.svg' | relative_url }}" alt="Hình 3 — Hình phẳng giới hạn bởi y = cos x trên [0; pi/2]">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Hàm số $y = \cos x$ liên tục và nghịch biến trên $\left[0; \dfrac{\pi}{2}\right]$ nên $x = g(y)$ liên tục trên $[0; 1]$. Khi $x = 0$ thì $y = 1$; khi $x = \dfrac{\pi}{2}$ thì $y = 0$. Do đó

$$V_{\mathcal{H}} = \pi \int_0^1 \left(g(y)\right)^2\,\mathrm{d}y = \pi \int_{\frac{\pi}{2}}^0 x^2(-\sin x)\,\mathrm{d}x = \pi(\pi - 2) \quad (\text{đvtt})$$

(tính bằng cách tích phân từng phần hai lần). $\square$

**Bài toán 3.** *Quay hình phẳng $(H)$ giới hạn bởi các đường $(C): y = x\ln x$, trục hoành và $(d): x = e$ (Hình 4) một vòng quanh trục tung. Tính thể tích khối tròn xoay $\mathcal{H}$ tạo thành.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/13-hinh-4-xlnx.svg' | relative_url }}" alt="Hình 4 — Hình phẳng giới hạn bởi y = x ln x và x = e">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.**
- Gọi $(H_1)$ là hình phẳng giới hạn bởi $(d): x = e$, trục tung và hai đường thẳng $y = e$, $y = 0$. Khối trụ tròn xoay $\mathcal{T}$ tạo thành có bán kính đáy $R = e$, chiều cao $h = e$, nên $V_{\mathcal{T}} = \pi e^2 \cdot e = \pi e^3$ (đvtt).
- Gọi $(H_2)$ là hình phẳng giới hạn bởi $(C): x = g(y)$ liên tục trên $[0; e]$, trục $y'Oy$, $y = 0, y = e$. Đổi biến $g(y) = x$ với $y = x\ln x \Rightarrow \mathrm{d}y = (\ln x + 1)\,\mathrm{d}x$; cận $y = 0 \Rightarrow x = 1$, $y = e \Rightarrow x = e$:

$$V_{(K)} = \pi \int_0^e \left(g(y)\right)^2\,\mathrm{d}y = \pi \int_1^e x^2(\ln x + 1)\,\mathrm{d}x = \pi\left(\frac{2e^3 + 1}{9}\right) + \frac{\pi}{3}(e^3 - 1) = \frac{\pi}{9}(5e^3 - 2) \quad (\text{đvtt}).$$

Vậy $V_{\mathcal{H}} = V_{\mathcal{T}} - V_{(K)} = \dfrac{4\pi e^3 + 2\pi}{9}$ (đvtt). $\square$

### III. Luyện tập

1. Cho hình phẳng $(H)$ được giới hạn bởi các đường $y = x^3$, trục $x'Ox$ và đường $x = 1$. Tính thể tích khối tròn xoay $(K)$ tạo thành khi quay $(H)$ một vòng quanh trục tung. *(ĐS: $\dfrac{2\pi}{5}$ đvtt).*
2. Cho hình phẳng $(H)$ giới hạn bởi hai đường $(C): y = |x^2 - 2x|$ và $(\Delta): y = x + 4$.
   a) Tính thể tích khối tròn xoay $(K)$ tạo thành khi quay $(H)$ một vòng quanh trục hoành. *(ĐS: $125\pi$ đvtt).*
   b) Tính thể tích khối tròn xoay $(T)$ tạo thành khi quay $(H)$ một vòng quanh trục tung. *(ĐS: $\dfrac{176\pi}{3}$ đvtt).*
