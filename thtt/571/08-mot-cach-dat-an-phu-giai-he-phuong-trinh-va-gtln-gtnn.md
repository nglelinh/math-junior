---
layout: thtt_article
title: "Một cách đặt ẩn phụ để giải hệ phương trình và bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất"
slug: "mot-cach-dat-an-phu-giai-he-phuong-trinh-va-gtln-gtnn"
section: "Phương pháp giải toán"
author: "Lê Huy (Cựu SV Khoa Sư phạm Toán Tin, ĐH Đồng Tháp)"
issue: 571
month: 1
year: 2025
magazine_pages: "30–41"
pages: "30–41"
lang: vi
permalink: /thtt/571/mot-cach-dat-an-phu-giai-he-phuong-trinh-va-gtln-gtnn/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Đặt ẩn phụ là một phương pháp thường dùng khi giải toán. Trong bài viết này, tác giả trình bày cách đặt ẩn phụ dựa trên quan hệ phép nhân giữa các biến thực ($x = ky$ hoặc $y = kx,\ z = lx$) để giải hai dạng toán quen thuộc: hệ phương trình và bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất (GTLN, GTNN).

## 1. CƠ SỞ LÍ THUYẾT

Xét $x, y, z, k, l \in \mathbb{R}$. Ta có hai nhận xét sau:

**Nhận xét 1.** Biểu thị $x = ky$ (1). Các khả năng độc lập:
- $(1.i)$ $k \ne 0,\ x \ne 0,\ y \ne 0$: luôn biểu thị được (1).
- $(1.ii)$ $k \ne 0$, trong $(x; y)$ có đúng một số bằng $0$: không biểu thị được (1).
- $(1.iii)$ $k = 0$: khi đó $x = 0,\ \forall y \in \mathbb{R}$.
- $(1.iv)$ $k \in \mathbb{R},\ (x; y) = (0; 0)$: (1) luôn đúng với mọi $k \in \mathbb{R}$.

**Nhận xét 2.** Biểu thị $\begin{cases} y = kx \\ z = lx \end{cases}$ (2). Các khả năng độc lập:
- $(2.i)$ $k \ne 0,\ l \ne 0,\ x \ne 0,\ y \ne 0,\ z \ne 0$: luôn biểu thị được (2).
- $(2.ii)$ $k \ne 0,\ l \ne 0$, bộ $(x; y; z)$ có một số bằng $0$ và hai số khác $0$, hoặc hai số bằng $0$ và một số khác $0$: không biểu thị được (2).
- $(2.iii)$ $k = l = 0$: khi đó $y = z = 0,\ \forall x \in \mathbb{R}$.
- $(2.iv)$ $k, l \in \mathbb{R},\ (x; y; z) = (0; 0; 0)$: (2) luôn đúng.
- $(2.v)$ Một trong hai số $k, l$ bằng $0$, số còn lại khác $0$: bộ $(x; y; z)$ có một số bằng $0$ và hai số còn lại biểu thị qua nhau bởi hằng số khác $0$.

*Lưu ý:* Trong thực hành giải toán, khi các biến thỏa $(1.i)$ hoặc $(2.i)$ ta đặt ẩn phụ (1) hoặc (2) và xét riêng các trường hợp biên $(1.ii)$–$(1.iv)$ hoặc $(2.ii)$–$(2.v)$ tùy theo giả thiết.

## 2. CÁC BÀI TOÁN VẬN DỤNG

### 2.1. Các bài toán giải hệ phương trình

**Bài toán 1** *(Bài T3/482, TH&TT).* *Giải hệ phương trình*
$$(1^*)\ \begin{cases} 2(y^2 - x^2) = \dfrac{14}{x} - \dfrac{13}{y} & (1.1) \\ 4(x^2 + y^2) = \dfrac{14}{x} + \dfrac{13}{y}. & (1.2) \end{cases}$$

**Lời giải.** Điều kiện $x \ne 0,\ y \ne 0$. Cộng và trừ theo vế (1.1) với (1.2) thu được hệ tương đương:
$$\begin{cases} x^3 + 3y^2 x = 14 & (1.3) \\ y^3 + 3x^2 y = 13. & (1.4) \end{cases}$$
Đặt $x = ky$ ($k \ne 0$) thay vào (1.3) và (1.4):
$$\begin{cases} k^3 y^3 + 3k y^3 = 14 \\ y^3(1 + 3k^2) = 13. \end{cases}$$
Rút $y^3 = \dfrac{13}{1 + 3k^2}$ thay vào phương trình đầu:
$$\frac{13k^3 + 39k}{1 + 3k^2} = 14 \iff 13k^3 - 42k^2 + 39k - 14 = 0 \iff (k - 2)\left[13\left(k - \frac{8}{13}\right)^2 + \frac{27}{13}\right] = 0 \iff k = 2.$$
Với $k = 2 \Rightarrow y^3 = 1 \Rightarrow y = 1,\ x = 2$. Thử lại thỏa mãn. Nghiệm duy nhất $(x; y) = (2; 1)$.

**Bài toán 2** *(Bài 6, TTT2 số 236+237).* *Giải hệ phương trình*
$$(2^*)\ \begin{cases} 4x^2 y - 2xy^2 + 3y^3 - 2(x + y) = 0 & (2.1) \\ (2 - xy)(x^2 + y^2) = 4 - 2xy. & (2.2) \end{cases}$$

**Lời giải.** Phương trình $(2.2) \iff (2 - xy)(x^2 + y^2 - 2) = 0 \iff xy = 2$ hoặc $x^2 + y^2 = 2$.
- **TH1:** $xy = 2 \Rightarrow y = \dfrac{2}{x}$ ($x \ne 0$). Thay vào (2.1): $6x^4 - 12x^2 + 24 = 0 \iff 6(x^2 - 1)^2 + 18 = 0$ (vô nghiệm).
- **TH2:** $x^2 + y^2 = 2$. Do $(0; 0)$ không thỏa mãn, đặt $x = ky$ ($k \ne 0$) vào $x^2 + y^2 = 2$ và (2.1):
  $$y^2 = \frac{2}{k^2 + 1},\qquad y\left[y^2(4k^2 - 2k + 3) - 2(k + 1)\right] = 0.$$
  Với $y = 0 \Rightarrow x = 0$ (loại). Với $y \ne 0$, thay $y^2 = \dfrac{2}{k^2 + 1}$:
  $$\frac{2(4k^2 - 2k + 3)}{k^2 + 1} = 2(k + 1) \iff k^3 - 3k^2 + 3k - 2 = 0 \iff (k - 2)\left[\left(k - \frac{1}{2}\right)^2 + \frac{3}{4}\right] = 0 \iff k = 2.$$
  Suy ra $y^2 = \dfrac{2}{5} \Rightarrow y = \pm \dfrac{\sqrt{10} }{5},\ x = \pm \dfrac{2\sqrt{10} }{5}$.

Kết luận: $(x; y) \in \left\{\left(\dfrac{2\sqrt{10} }{5}; \dfrac{\sqrt{10} }{5}\right),\ \left(-\dfrac{2\sqrt{10} }{5}; -\dfrac{\sqrt{10} }{5}\right)\right\}$.

**Bài toán 3** *(Câu 8, Đề khởi động THPTQG 2015).* *Giải hệ phương trình*
$$(3^*)\ \begin{cases} 2x^2 - 5xy - y^2 = 1 & (3.1) \\ y\left(\sqrt{xy - 2y^2} + \sqrt{4y^2 - xy}\right) = 1. & (3.2) \end{cases}$$

**Lời giải.** Điều kiện: $4y \ge x \ge 2y > 0$. Trừ theo vế (3.1) cho (3.2) rồi đặt $x = ky$ ($k \in [2; 4]$):
$$y^2\left(2k^2 - 5k - 1 - \sqrt{4 - k} - \sqrt{k - 2}\right) = 0 \iff 2k^2 - 5k - 3 - (\sqrt{4 - k} - 1) - (\sqrt{k - 2} - 1) = 0$$
$$\iff (k - 3)\left(2k + 1 + \frac{1}{1 + \sqrt{4 - k} } - \frac{1}{\sqrt{k - 2} + 1}\right) = 0 \iff (k - 3)\left(2k + \frac{1}{1 + \sqrt{4 - k} } + \frac{\sqrt{k - 2} }{\sqrt{k - 2} + 1}\right) = 0.$$
Vì biểu thức trong ngoặc luôn dương trên $[2; 4]$ nên $k = 3 \Rightarrow x = 3y$. Thay vào (3.1) được $2y^2 = 1 \Rightarrow y = \dfrac{1}{\sqrt{2} },\ x = \dfrac{3}{\sqrt{2} }$. Nghiệm duy nhất $(x; y) = \left(\dfrac{3}{\sqrt{2} }; \dfrac{1}{\sqrt{2} }\right)$.

*Bình luận:* Dùng bảng TABLE và SOLVE trên máy tính cầm tay Casio fx-580VNX trên $[2; 4]$ giúp dò nghiệm $k_0 = 3$ và tách liên hợp $(\sqrt{4 - k} - 1), (\sqrt{k - 2} - 1)$ chính xác.

**Bài toán 4** *(Câu 9, Đề thi thử THPTQG lần 2, THPT Nông Cống I, Thanh Hóa, 2015).* *Giải hệ phương trình*
$$(4^*)\ \begin{cases} \sqrt{x^2 + xy + 2y^2} + \sqrt{y^2 + xy + 2x^2} = 2(x + y) & (4.1) \\ (8y - 6)\sqrt{x - 1} = (2 + \sqrt{y - 2})(y + 4\sqrt{x - 2} + 3). & (4.2) \end{cases}$$

**Lời giải.** Điều kiện $x \ge 2,\ y \ge 2$. Đặt $x = ky$ ($k > 0$) vào (4.1) và chia hai vế cho $y > 0$:
$$\sqrt{k^2 + k + 2} + \sqrt{2k^2 + k + 1} = 2(k + 1) \quad (4.3).$$
- *Cách 1:* Bình phương hai vế thu gọn được $2\sqrt{(k^2 + k + 2)(2k^2 + k + 1)} = k^2 + 6k + 1$. Tiếp tục bình phương thu được $k^4 - 2k^2 + 1 = 0 \iff k = 1$ (vì $k > 0$).
- *Cách 2:* Dùng liên hợp tiếp tuyến tại nghiệm bội $k_0 = 1$:
  $$\left(\sqrt{k^2 + k + 2} - \frac{3k + 5}{4}\right) + \left(\sqrt{2k^2 + k + 1} - \frac{5k + 3}{4}\right) = 0$$
  $$\iff 7(k - 1)^2 \left(\frac{1}{4\sqrt{k^2 + k + 2} + 3k + 5} + \frac{1}{4\sqrt{2k^2 + k + 1} + 5k + 3}\right) = 0 \iff k = 1.$$

Với $k = 1 \Rightarrow x = y$, thay vào (4.2):
$$(8x - 6)\sqrt{x - 1} = (2 + \sqrt{x - 2})(x + 4\sqrt{x - 2} + 3) \iff (\sqrt{4x - 4})^3 + \sqrt{4x - 4} = (\sqrt{x - 2} + 2)^3 + (\sqrt{x - 2} + 2).$$
Xét hàm đồng biến $f(t) = t^3 + t$ ($t \ge 0$) suy ra $\sqrt{4x - 4} = \sqrt{x - 2} + 2 \iff 3x - 6 = 4\sqrt{x - 2} \iff 9x^2 - 52x + 68 = 0$ ($x \ge 2$), thu được $x = 2$ hoặc $x = \dfrac{34}{9}$.

Kết luận: $(x; y) \in \left\{(2; 2),\ \left(\dfrac{34}{9}; \dfrac{34}{9}\right)\right\}$.

**Bài toán 5** *(Bài T6/496, TH&TT).* *Giải hệ phương trình*
$$(5^*)\ \begin{cases} \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{xyz} & (5.1) \\ x + y + z = xyz + \dfrac{8}{27}(x + y + z)^3. & (5.2) \end{cases}$$

**Lời giải.** Điều kiện $x, y, z \ne 0$. Đặt $y = kx,\ z = lx$ ($k, l \ne 0$) thay vào (5.1), (5.2) thu được $x^2 = \dfrac{1}{kl + k + l}$ (với $kl + k + l > 0$) và
$$27kl + 8(1 + k + l)^3 = 27(1 + k + l)(kl + k + l).$$
Đặt $S = k + l,\ P = kl$ (điều kiện $S^2 - 4P \ge 0,\ S + P > 0$), phương trình rút gọn thành $27SP = 8S^3 - 3S^2 - 3S + 8$ (5.6).
- $S = 0$: vô nghiệm.
- $S \ne 0$: $P = \dfrac{(S + 1)\left[8\left(S - \frac{11}{16}\right)^2 + \frac{135}{32}\right]}{27S}$.
  - Nếu $S > 0$: $S^2 - 4P \ge 0 \iff \dfrac{-(S - 2)^2(5S + 8)}{27S} \ge 0 \iff S = 2 \Rightarrow P = 1 \Rightarrow k = l = 1 \Rightarrow x = y = z = \pm \dfrac{1}{\sqrt{3} }$.
  - Nếu $S = -1$: $P = 0$ (loại vì $k, l \ne 0$).
  - Nếu $-1 < S < 0$: $P < 0 \Rightarrow S + P < 0$ (loại).
  - Nếu $S < -1$: $S + P > 0 \Rightarrow P > 1$, kết hợp $S^2 \ge 4P \Rightarrow |S| \ge 2\sqrt{P}$ dẫn đến mâu thuẫn với $S < -1$ và $P > 1$ (loại).

Kết luận: $(x; y; z) \in \left\{\left(\dfrac{1}{\sqrt{3} }; \dfrac{1}{\sqrt{3} }; \dfrac{1}{\sqrt{3} }\right),\ \left(-\dfrac{1}{\sqrt{3} }; -\dfrac{1}{\sqrt{3} }; -\dfrac{1}{\sqrt{3} }\right)\right\}$.

### 2.2. Các bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất

**Bài toán 6** *(Bài T9/544, TH&TT).* *Cho $x, y > 0$. Tìm GTLN của biểu thức*
$$A = \frac{xy}{\left(x + \sqrt{x^2 + y^2}\right)^2}.$$

**Lời giải.** Đặt $x = ky$ ($k > 0$), ta có:
$$A = \frac{k}{\left(k + \sqrt{k^2 + 1}\right)^2} = k\left(\sqrt{k^2 + 1} - k\right)^2 = 2k^3 + k - 2k^2\sqrt{k^2 + 1} = f(k).$$
Đạo hàm:
$$f'(k) = 6k^2 + 1 - \frac{6k^3 + 4k}{\sqrt{k^2 + 1} },\qquad f''(k) = 12k - \frac{12k^4 + 18k^2 + 4}{\left(\sqrt{k^2 + 1}\right)^3}.$$
Giải $f'(k) = 0$ ($k > 0$) được $3k^2 = 1 \iff k_0 = \dfrac{1}{\sqrt{3} }$. Có $f''\left(\dfrac{1}{\sqrt{3} }\right) = -\dfrac{\sqrt{3} }{4} < 0$, $f(0) = 0$, $\lim_{k \to +\infty} f(k) = 0$ và $f\left(\dfrac{1}{\sqrt{3} }\right) = \dfrac{\sqrt{3} }{9}$.

Vậy $\max A = \dfrac{\sqrt{3} }{9}$ khi $x = \dfrac{1}{\sqrt{3} } y$ ($y > 0$).

**Bài toán 7** *(Bài T9/514, TH&TT).* *Cho $x, y > 0$ thỏa mãn $x < \sqrt{2}\,y$ và $x\sqrt{y^2 - \dfrac{x^2}{2} } = 2\sqrt{y^2 - \dfrac{x^2}{4} } + x$. Tìm GTNN của $B = x^2\sqrt{y^2 - \dfrac{x^2}{2} }$.*

**Lời giải.** Đặt $y = kx$ ($k > \dfrac{1}{\sqrt{2} }$), từ giả thiết rút ra $x = \dfrac{2\sqrt{k^2 - \frac{1}{4} } + 1}{\sqrt{k^2 - \frac{1}{2} } }$, suy ra:
$$B = x^3\sqrt{k^2 - \frac{1}{2} } = \frac{\left(2\sqrt{k^2 - \frac{1}{4} } + 1\right)^3}{k^2 - \frac{1}{2} }.$$
Đặt $t = \sqrt{k^2 - \dfrac{1}{4} } > \dfrac{1}{2}$, khi đó $k^2 - \dfrac{1}{2} = t^2 - \dfrac{1}{4} = \dfrac{4t^2 - 1}{4}$, nên:
$$B = \frac{4(2t + 1)^3}{4t^2 - 1} = \frac{4(2t + 1)^2}{2t - 1} = 4\left[(2t - 1) + \frac{4}{2t - 1} + 4\right] \ge 4(4 + 4) = 32.$$
Dấu "=" xảy ra khi $2t - 1 = 2 \iff t = \dfrac{3}{2} \iff k = \dfrac{\sqrt{10} }{2} \iff (x; y) = (2\sqrt{2}; 2\sqrt{5})$. Vậy $\min B = 32$.

**Bài toán 8** *(Câu V, Đề tuyển sinh ĐH khối A, 2009).* *Chứng minh rằng với mọi $x, y, z > 0$ thỏa mãn $x(x + y + z) = 3yz$ ta có:*
$$C = (x + y)^3 + (x + z)^3 + 3(x + y)(y + z)(z + x) - 5(y + z)^3 \le 0.$$

**Lời giải.** Đặt $y = kx,\ z = lx$ ($k, l > 0$). Giả thiết trở thành $1 + k + l = 3kl$ (8.2). Theo AM–GM: $3kl = 1 + k + l \ge 2\sqrt{kl} + 1 \Rightarrow kl \ge 1$.

Chia hai vế $C \le 0$ cho $x^3(k + l)^3 > 0$ và rút gọn theo $t = kl \ge 1$:
$$C(k; l) = \left(\frac{1 + 3kl}{3kl - 1}\right)^3 - \frac{24kl}{(3kl - 1)^3} - 5 = \left(\frac{1 + 3t}{3t - 1}\right)^3 - \frac{24t}{(3t - 1)^3} - 5 = f(t).$$
Đạo hàm: $f'(t) = \dfrac{-6(9t + 1)}{(3t - 1)^3} < 0,\ \forall t \ge 1$. Do đó $f(t) \le f(1) = 0$. Dấu "=" xảy ra khi và chỉ khi $x = y = z > 0$.

**Bài toán 9** *(Bài T9/483, TH&TT).* *Cho $x, y, z > 0$ thỏa mãn $x^2 + y^2 - 2z^2 + 2xy + yz + zx \le 0$. Tìm GTNN của*
$$D = \frac{x^4 + y^4}{z^4} + \frac{y^4 + z^4}{x^4} + \frac{z^4 + x^4}{y^4}.$$

**Lời giải.** Giả thiết tương đương $(x + y + 2z)(x + y - z) \le 0 \iff x + y \le z$. Đặt $x = kz,\ y = lz$ ($k, l > 0$) thì $0 < k + l \le 1$. Khi đó:
$$D(k; l) = (k^4 + l^4) + \left(\frac{1}{k^4} + \frac{1}{l^4}\right) + \left(\frac{l^4}{k^4} + \frac{k^4}{l^4}\right).$$
Áp dụng BĐT Cauchy:
- $\dfrac{l^4}{k^4} + \dfrac{k^4}{l^4} \ge 2$;
- $\dfrac{1}{k^4} + \dfrac{1}{l^4} \ge \dfrac{2}{(kl)^2} \ge \dfrac{32}{(k + l)^4}$;
- $k^4 + l^4 = \left(k^4 + \dfrac{1}{16} + \dfrac{1}{16} + \dfrac{1}{16}\right) + \left(l^4 + \dfrac{1}{16} + \dfrac{1}{16} + \dfrac{1}{16}\right) - \dfrac{3}{8} \ge \dfrac{k + l}{2} - \dfrac{3}{8}$.

Cộng lại, đặt $t = k + l \in (0; 1]$:
$$D(k; l) \ge \frac{32}{t^4} + \frac{t}{2} + \frac{13}{8} = f(t).$$
Vì $f'(t) = \dfrac{1}{2} - \dfrac{128}{t^5} < 0$ trên $(0; 1]$ nên $f(t) \ge f(1) = \dfrac{273}{8}$. Dấu "=" xảy ra khi $k = l = \dfrac{1}{2}$, tức $x = y = \dfrac{z}{2} > 0$. Vậy $\min D = \dfrac{273}{8}$.

## BÀI TẬP RÈN LUYỆN

**1. Giải các hệ phương trình trên $\mathbb{R}$:**
a) $\begin{cases} 2x^2 - 6y^2 = xy \\ 3x^2 + 2y = xy + x \end{cases}$ *(Thi vào lớp 10 chuyên Hoàng Văn Thụ, Hòa Bình, 2022)*
b) $\begin{cases} x^3 - y^3 = 37 \\ 4x^2 - 3y^2 = 16x - 9y \end{cases}$ *(Thi vào lớp 10 chuyên Bến Tre, 2022)*
c) $\begin{cases} 6y^2 - 4x^2 = 1 \\ x^3 + xy^2 + y = 0 \end{cases}$ *(Thi HSG lớp 11 Vĩnh Phúc, 2021)*
d) $\begin{cases} 3x^3 - y^3 = \dfrac{1}{x + y} \\ x^2 + y^2 = 1 \end{cases}$ *(Bài T4/344, TH&TT)*
e) $\begin{cases} 5x^2 y - 4xy^2 + 3y^3 - 2(x + y) = 0 \\ xy(x^2 + y^2) + 2 = (x + y)^2 \end{cases}$ *(Câu II.2, ĐH khối A, 2011)*
f) $\begin{cases} x^3 + y^3 = xy\sqrt{2(x^2 + y^2)} \\ 4\sqrt{x + \sqrt{x^2 - 1} } = 9(y - 1)\sqrt{2x - 2} \end{cases}$ *(Câu 8, Đề số 2 khởi động THPTQG 2015)*
g) $\begin{cases} x^3 + y^3 + 7(x + y)xy = 8xy\sqrt{2(x^2 + y^2)} \\ \sqrt{2x - 2} - \sqrt{6y - 9} = 16x^2 - 48y + 35 \end{cases}$ *(Bài tập tự luyện, TH&TT số 477)*

**2. Tìm GTLN, GTNN:**
a) Cho $x, y > 0$. Tìm GTNN của $A = \dfrac{\left(x + \sqrt{x^2 + y^2}\right)^3}{xy^2}$.
b) Cho $x > 0,\ y \in \mathbb{R}$. Tìm GTLN, GTNN của $B = \dfrac{xy^2}{(x^2 + 3y^2)\left(x + \sqrt{x^2 + 12y^2}\right)}$.
c) Cho $x, y \in \mathbb{R}$ thỏa mãn $x^2 + xy + y^2 = 1$. Tìm GTNN, GTLN của $C = x^2 - xy + y^2$.
d) Cho $x, y \ne 0$ thỏa mãn $(x + y)xy = x^2 + y^2 - xy$. Tìm GTLN của $D = \dfrac{1}{x^3} + \dfrac{1}{y^3}$ *(Câu IV.2, ĐH khối A, 2006)*.
e) Cho $x, y \in \mathbb{R}$ thỏa mãn $x^2 + y^2 = 1$. Tìm GTNN, GTLN của $E = \dfrac{2(x^2 + 6xy)}{1 + 2xy + 2y^2}$.
f) Cho $x, y > 0$ thỏa mãn $3x + y \le 1$. Tìm GTNN của $F = \dfrac{1}{x} + \dfrac{1}{\sqrt{xy} }$.
g) Cho $x, y, z > 0$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{16}{x + y + z}$. Tìm GTNN của $G = \dfrac{x}{y} + \dfrac{y}{z} + \dfrac{z}{x}$ *(Bài T9/484, TH&TT)*.
