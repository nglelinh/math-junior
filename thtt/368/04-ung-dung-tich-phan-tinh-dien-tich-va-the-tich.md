---
layout: thtt_article
title: "Ứng dụng tích phân để tính diện tích và thể tích"
slug: "04-ung-dung-tich-phan-tinh-dien-tich-va-the-tich"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Ngọc Thảo (Hà Nội)"
issue: 368
month: "02"
year: 2008
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/368/04-ung-dung-tich-phan-tinh-dien-tich-va-the-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*LTS. Từ số báo này, chúng tôi lần lượt trình bày các chủ đề cơ bản nhất, bao gồm các kiến thức cơ bản và các dạng toán, trong chương trình thi tốt nghiệp THPT và tuyển sinh Đại học – Cao đẳng.*

## A. TÍNH DIỆN TÍCH CỦA HÌNH PHẲNG

### I. Tóm tắt lí thuyết

- Nếu hàm số (HS) $y = f(x)$ liên tục trên đoạn $[a;\, b]$ thì diện tích $S$ của hình phẳng giới hạn bởi đồ thị HS $y = f(x)$, trục hoành và hai đường thẳng $x = a$, $x = b$ (h. 1) là

$$S = \int_a^b |f(x)|\,dx \qquad \text{(I)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-04-01.svg' | relative_url }}" alt="Hình 1: Diện tích hình phẳng giới hạn bởi y = f(x), Ox và x = a, x = b">
  <figcaption>Hình 1</figcaption>
</figure>

- Nếu các HS $y = f(x)$ và $y = g(x)$ liên tục trên đoạn $[a;\, b]$ thì diện tích $S$ của hình phẳng giới hạn bởi đồ thị các HS $y = f(x)$, $y = g(x)$, và hai đường thẳng $x = a$, $x = b$ (h. 2) là

$$S = \int_a^b |f(x) - g(x)|\,dx \qquad \text{(II)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-04-02.svg' | relative_url }}" alt="Hình 2: Diện tích hình phẳng giới hạn bởi y = f(x) và y = g(x)">
  <figcaption>Hình 2</figcaption>
</figure>

Thay đổi vai trò của $x$ và $y$ cho nhau, ta được các công thức tương tự với $x$ là HS của $y$.

### II. Các dạng toán

#### 1. Bài toán cho trước cận của tích phân

**Thí dụ 1.** *Cho hình phẳng giới hạn bởi các đường có phương trình (PT): $y = x^2 - x - 2$, $y = 0$, $x = -2$; $x = 0$.*

**Lời giải.** Áp dụng công thức (I) ta có

$$S = \int_{-2}^0 |x^2 - x - 2|\,dx.$$

Ta có $x^2 - x - 2 = 0 \Leftrightarrow \left[\begin{array}{l} x = -1 \\ x = 2. \end{array}\right.$

Lại có $\begin{cases} x^2 - x - 2 \ge 0 \text{ khi } x \in [-2;\, -1] \\ x^2 - x - 2 \le 0 \text{ khi } x \in [-1;\, 0] \end{cases}$ nên

$$S = \int_{-2}^{-1} (x^2 - x - 2)\,dx - \int_{-1}^0 (x^2 - x - 2)\,dx = 3 \text{ (đvdt)}.$$

**Lưu ý 1.** Khi tính tích phân $S = \int_a^b |f(x)|\,dx$, ta làm như sau:
- Giải PT $f(x) = 0$ với $a \le x \le b$.
- Xét dấu của $f(x)$ trên đoạn $[a;\, b]$. Giả sử $\begin{cases} f(x) \ge 0 \text{ khi } x \in [a;\, c] \\ f(x) \le 0 \text{ khi } x \in [c;\, b] \end{cases}$ thì $S = \int_a^c f(x)\,dx - \int_c^b f(x)\,dx$.

#### 2. Bài toán không cho trước cận của tích phân

**Thí dụ 2.** *Tính diện tích của hình phẳng giới hạn bởi hai đường $y^2 = x^3$ và $y^2 = (2 - x)^3$.*

**Lời giải.** Tọa độ giao điểm hai đường trên là nghiệm của hệ PT

$$\begin{cases} y^2 = x^3 & (1) \\ y^2 = (2 - x)^3 & (2) \end{cases}$$

Giải hệ trên ta được $\begin{cases} x = 1 \\ y = -1 \end{cases}$ hoặc $\begin{cases} x = 1 \\ y = 1. \end{cases}$

Ta viết các PT (1), (2) dưới dạng HS của $x$ theo $y$: $x = y^{\frac{2}{3}}$ và $x = 2 - y^{\frac{2}{3}}$ với $y \in [-1;\, 1]$. Từ đó

$$S = \int_{-1}^1 \left|y^{\frac{2}{3}} - \left(2 - y^{\frac{2}{3}}\right)\right| dy = \int_{-1}^1 \left(2 - 2y^{\frac{2}{3}}\right) dy = \frac{8}{5} \text{ (đvdt)}.$$

**Lưu ý 2.** Để tính diện tích của hình phẳng giới hạn bởi hai đường có PT $f(x, y) = 0$ và $g(x, y) = 0$ ta làm như sau:
- Giải hệ $\begin{cases} f(x, y) = 0 \\ g(x, y) = 0 \end{cases}$ tìm tọa độ giao điểm của hai đường.
- Chuyển hai PT về dạng HS (với đối số thích hợp); xác định cận của tích phân.
- Tính diện tích của hình phẳng theo công thức (II).

#### 3. Sử dụng hình vẽ để định cách giải

**Thí dụ 3.** *Trên mặt phẳng với hệ tọa độ Descartes, cho elip có PT $\dfrac{x^2}{4} + y^2 = 1$ $(E)$ và điểm $A\!\left(1;\, \dfrac{\sqrt{3}}{2}\right)$ thuộc $(E)$. Tính diện tích của hình phẳng $(H)$ giới hạn bởi ba đường: elip, tiếp tuyến với elip tại $A$ và trục $Ox$.*

**Lời giải.** PT tiếp tuyến với $(E)$ tại $A$ là $\dfrac{x}{4} + \dfrac{\sqrt{3}}{2} y = 1$ $(d)$. Đường thẳng $(d)$ cắt trục hoành tại $B(4;\, 0)$. Hình phẳng $(H)$ có ba đỉnh $A, B$ và $C(2;\, 0)$.

Kẻ $AK$ vuông góc với trục hoành, thế thì diện tích của hình $(H)$ là $S_H = S_{AKB} - S_{AKC}$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-04-03.svg' | relative_url }}" alt="Hình 3: Elip và tiếp tuyến tại A">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $AK = \dfrac{\sqrt{3}}{2}$; $KB = 3$ nên $S_{AKB} = \dfrac{1}{2} AK \cdot KB = \dfrac{3\sqrt{3}}{4}$.

Những điểm thuộc hình $(H)$ có tung độ $y \ge 0$ nên từ PT $(E)$ suy ra $y = \dfrac{1}{2}\sqrt{4 - x^2}$. Do đó

$$S_{AKC} = \frac{1}{2} \int_1^2 \sqrt{4 - x^2}\,dx.$$

Đặt $x = 2\sin t$, ta tính được

$$S_{AKC} = \int_{\frac{\pi}{6}}^{\frac{\pi}{2}} 2\cos^2 t\,dt = \frac{\pi}{3} - \frac{\sqrt{3}}{4}.$$

Vậy $S_H = S_{AKB} - S_{AKC} = \sqrt{3} - \dfrac{\pi}{3}$ (đvdt).

**Lưu ý 3.** Với một hình phẳng $(H)$ phức tạp, ta phân tích nó thành hợp hoặc hiệu của các hình đơn giản để sử dụng công thức (I), (II).

## B. TÍNH THỂ TÍCH CỦA KHỐI TRÒN XOAY

### I. Tóm tắt lí thuyết

- Cho HS $y = f(x)$ liên tục trên đoạn $[a;\, b]$. Hình phẳng giới hạn bởi đồ thị HS $y = f(x)$, trục hoành và hai đường thẳng $x = a$, $x = b$ (h. 1) quay xung quanh trục hoành tạo nên một khối tròn xoay có thể tích là

$$V = \pi \int_a^b f^2(x)\,dx \qquad \text{(III)}$$

- Cho hai HS $y = f(x)$ và $y = g(x)$ liên tục, cùng dấu trên đoạn $[a;\, b]$. Hình phẳng giới hạn bởi đồ thị của các HS trên và hai đường thẳng $x = a$, $x = b$ (h. 2) quay xung quanh trục hoành tạo nên một khối tròn xoay có thể tích là

$$V = \pi \int_a^b |f^2(x) - g^2(x)|\,dx \qquad \text{(IV)}.$$

Bạn đọc tự viết công thức tính thể tích khối tròn xoay khi quay một hình phẳng xung quanh trục tung.

### II. Các dạng toán

#### 1. Hình phẳng quay xung quanh trục hoành

**Thí dụ 4.** *Trong mặt phẳng với hệ tọa độ Descartes cho hình $(H)$ giới hạn bởi ba đường: $x - y^2 + 4y - 3 = 0$; $x = 0$; $y = 0$. Tính thể tích của khối tròn xoay tạo thành khi quay hình $(H)$ một vòng xung quanh trục hoành.*

**Lời giải.** Tính được tọa độ ba đỉnh của hình $(H)$ là $O(0;\, 0)$, $A(0;\, 1)$ và $B(3;\, 0)$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-04-04.svg' | relative_url }}" alt="Hình 4: Miền H giới hạn bởi parabol và các trục tọa độ">
  <figcaption>Hình 4</figcaption>
</figure>

Ta viết PT $x - y^2 + 4y - 3 = 0$ (1) dưới dạng HS của $y$ theo $x$. Với $x \ge -1$, có

$$(1) \Leftrightarrow y^2 - 4y + 3 - x = 0 \Leftrightarrow \left[\begin{array}{l} y = 2 - \sqrt{x + 1} \le 2 \\ y = 2 + \sqrt{x + 1} \ge 2. \end{array}\right.$$

Phần parabol giới hạn của hình $(H)$ tương ứng với $y < 2$ nên $y = 2 - \sqrt{x + 1}$; $2 - \sqrt{x + 1} = 0 \Leftrightarrow x = 3$.

Do đó

$$V = \pi \int_0^3 (2 - \sqrt{x + 1})^2\,dx = \pi \int_0^3 (x + 5)\,dx - 4\pi \int_0^3 \sqrt{x + 1}\,dx.$$

Tính được $V = \dfrac{5\pi}{6}$ (đvtt).

**Lưu ý 4.** Để tính thể tích của khối tròn xoay khi quay một hình phẳng xung quanh trục hoành, ta làm như sau:
- Tìm tọa độ giao điểm của các đường cho trong đầu bài để suy ra cận của tích phân.
- Viết PT $f(x, y) = 0$ (nếu có) thành HS của $y$ theo $x$.
- Sử dụng công thức (III) hoặc (IV) để tính thể tích của khối tròn xoay được tạo thành.

#### 2. Hình phẳng quay xung quanh trục tung

**Thí dụ 5.** *Tính thể tích của khối tròn xoay tạo thành khi quay hình tròn $(x - 2)^2 + y^2 \le 1$ một vòng xung quanh trục tung.*

**Lời giải.** PT đường tròn ở đề bài có dạng

$$x^2 - 4x + y^2 + 3 = 0 \qquad (1)$$

Gọi $V_1, V_2$ lần lượt là thể tích khối tròn xoay do các hình phẳng $ABCDE$ và $ABCFE$ quay xung quanh trục tung tạo thành (h. 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-04-05.svg' | relative_url }}" alt="Hình 5: Quay hình tròn quanh trục tung">
  <figcaption>Hình 5</figcaption>
</figure>

Thế thì $V = V_1 - V_2$ (2). Để tính $V_1, V_2$ ta viết (1) dưới dạng HS của $x$ theo $y$. Với $-1 \le y \le 1$ ta có

$$(1) \Leftrightarrow \left[\begin{array}{l} x = 2 - \sqrt{1 - y^2} \quad (\text{PT cung } EFC) \\ x = 2 + \sqrt{1 - y^2} \quad (\text{PT cung } EDC). \end{array}\right.$$

Do đó

$$V = \pi \int_{-1}^1 \left(\left(2 + \sqrt{1 - y^2}\right)^2 - \left(2 - \sqrt{1 - y^2}\right)^2\right) dy = 8\pi \int_{-1}^1 \sqrt{1 - y^2}\,dy.$$

Đặt $y = \sin t$, ta tính được

$$V = 8\pi \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos^2 t\,dt = 4\pi^2 \text{ (đvtt)}.$$

**Lưu ý 5.** Việc tính thể tích của khối tròn xoay khi quay một hình phẳng xung quanh trục tung được làm như trong *lưu ý 4*, chuyển PT $f(x, y) = 0$ thành HS của $x$ theo $y$, $x = g(y)$, cận của tích phân là tập xác định của hàm số này.

### BÀI TẬP

1. Cho parabol $y^2 = x$ $(P)$ và hai điểm $A(1;\, -1)$, $B(4;\, 2)$ trên $(P)$. Gọi $(H)$ là hình phẳng giới hạn bởi $(P)$ và dây cung $AB$.
   a) Tính diện tích của $(H)$.
   b) Tính thể tích của khối tròn xoay tạo thành khi quay hình $(H)$ xung quanh trục tung.

2. Cho hình phẳng $(H)$, giới hạn bởi các đường $y = (x - 1)^2$; $y = x + 1$.
   a) Tính diện tích của $(H)$.
   b) Tính thể tích khối tròn xoay tạo thành khi quay $(H)$ xung quanh trục hoành.
   c) Tính thể tích khối tròn xoay tạo thành khi quay $(H)$ xung quanh trục tung.
