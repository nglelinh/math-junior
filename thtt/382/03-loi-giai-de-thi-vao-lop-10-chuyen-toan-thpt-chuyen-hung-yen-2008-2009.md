---
layout: thtt_article
title: "Lời giải đề thi vào lớp 10 chuyên Toán trường THPT chuyên Hưng Yên, năm học 2008 – 2009"
slug: "03-loi-giai-de-thi-vao-lop-10-chuyen-toan-thpt-chuyen-hung-yen-2008-2009"
section: "Đề thi vào lớp 10"
author: "Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên) giới thiệu"
issue: 382
month: "04"
year: 2009
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/382/03-loi-giai-de-thi-vao-lop-10-chuyen-toan-thpt-chuyen-hung-yen-2008-2009/
---

*(Đề thi đã đăng trên THTT số 381, tháng 3 năm 2009)*

### Câu 1

Ta có $a_k = \dfrac{(k + 1)^2 - k^2}{k^2(k + 1)^2} = \dfrac{1}{k^2} - \dfrac{1}{(k + 1)^2}$. Từ đó suy ra

$$S_{2008} = \left(\frac{1}{1^2} - \frac{1}{2^2}\right) + \left(\frac{1}{2^2} - \frac{1}{3^2}\right) + \dots + \left(\frac{1}{2008^2} - \frac{1}{2009^2}\right) = 1 - \frac{1}{2009^2} = \frac{2009^2 - 1}{2009^2} = \frac{4036080}{4036081}.$$

### Câu 2

**1)** Đặt $y = x^2 - 4$, ta có hệ phương trình $\begin{cases} x^2 - y = 4 \\ y^2 + x = 4. \end{cases}$ Trừ theo vế hai phương trình của hệ ta được $(x^2 - y^2) - (x + y) = 0 \iff (x + y)(x - y - 1) = 0$.

- Nếu $x + y = 0 \iff y = -x$, thay vào PT thứ nhất giải được $x = \dfrac{-1 \pm \sqrt{17}}{2}$.
- Nếu $x - y - 1 = 0 \iff y = x - 1$, thay vào PT thứ nhất giải được $x = \dfrac{1 \pm \sqrt{13}}{2}$.

Vậy tập nghiệm của phương trình là $\left\{\dfrac{-1 \pm \sqrt{17}}{2};\; \dfrac{1 \pm \sqrt{13}}{2}\right\}$.

**2)** Hệ phương trình đã cho tương đương với

$$\begin{cases}
(3x - 1)(3y - 1) = 10 \\
(3y - 1)(3z - 1) = 40 \\
(3z - 1)(3x - 1) = 16.
\end{cases} \qquad (1)$$

Nhân theo vế ba phương trình của $(1)$ ta được $(3x - 1)^2(3y - 1)^2(3z - 1)^2 = 6400 \iff |(3x - 1)(3y - 1)(3z - 1)| = 80$.

- Nếu $(3x - 1)(3y - 1)(3z - 1) = 80$, kết hợp với $(1)$ tìm được $(x; y; z) = (1; 2; 3)$.
- Nếu $(3x - 1)(3y - 1)(3z - 1) = -80$, kết hợp với $(1)$ tìm được $(x; y; z) = \left(-\dfrac{1}{3}; -\dfrac{4}{3}; -\dfrac{7}{3}\right)$.

### Câu 3

Giả sử đa thức $f(x) = ax^3 + bx^2 + cx + d$ ($a \neq 0;\; a, b, c, d \in \mathbb{Z}$) nhận $3 - \sqrt{2}$ là nghiệm, ta có

$$a(3 - \sqrt{2})^3 + b(3 - \sqrt{2})^2 + c(3 - \sqrt{2}) + d = 0 \iff 45a + 11b + 3c + d = (29a + 6b + c)\sqrt{2}.$$

Do $\sqrt{2}$ là số vô tỉ, suy ra $45a + 11b + 3c + d = 29a + 6b + c = 0$. Từ đó ta có

$$f(3 + \sqrt{2}) = (45a + 11b + 3c + d) + (29a + 6b + c)\sqrt{2} = 0.$$

Vậy $3 + \sqrt{2}$ cũng là một nghiệm của $f(x)$.

### Câu 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/03-hinh-cau4.svg' | relative_url }}" alt="Hình vẽ Câu 4 — Tam giác ABC ngoại tiếp đường tròn (I) với các tiếp tuyến song song ba cạnh">
  <figcaption>Hình vẽ Câu 4</figcaption>
</figure>

**1)** Gọi $G, J$ thứ tự là tiếp điểm của đường tròn $(I)$ với các cạnh $AB$ và $AC$. Đặt $BC = a, CA = b, AB = c$, $a + b + c = 2p$. Theo tính chất tiếp tuyến ta có $AG = AJ = p - a$, $BG = BD = p - b$, $CD = CJ = p - c$ và $EK = EG$, $FK = FJ$.

Gọi $H'$ là giao điểm của $AK$ với $BC$. Vì $EF \parallel BC$ nên $\dfrac{AE}{AB} = \dfrac{EK}{BH'} = \dfrac{KF}{CH'} = \dfrac{AF}{AC}$. Theo tính chất tỉ lệ thức:

$$\frac{AG}{AB + BH'} = \frac{AE + EK}{AB + BH'} = \frac{AF + KF}{AC + CH'} = \frac{AJ}{AC + CH'}.$$

Mặt khác $AJ = AG$, suy ra $AB + BH' = AC + CH' \Rightarrow AB + BC = AC + 2CH' \Rightarrow CH' = p - b = BD$. Do đó $H' \equiv H$ hay $A, K, H$ thẳng hàng.

**2)** Do $EF \parallel BC$ nên theo định lí Thalès ta có

$$\frac{EF}{BC} = \frac{KF}{CH} = \frac{AF}{AC} = \frac{AJ}{AC + CH} \implies EF = \frac{BC \cdot AJ}{AC + CH} = \frac{a(p - a)}{p}.$$

Tương tự có $MN = \dfrac{b(p - b)}{p}$, $PQ = \dfrac{c(p - c)}{p}$. Cộng theo vế ba đẳng thức:

$$EF + MN + PQ = 2p - \frac{a^2 + b^2 + c^2}{p} \le 2p - \frac{4p}{3} = \frac{2p}{3}$$

(vì $a^2 + b^2 + c^2 \ge \dfrac{1}{3}(a + b + c)^2 = \dfrac{4}{3}p^2$). Đạt giá trị lớn nhất $\dfrac{2p}{3}$ khi và chỉ khi $\triangle ABC$ đều.

### Câu 5

**1)** Với hai số thực dương $x, y$ ta có $\dfrac{1}{xy} \ge \dfrac{4}{(x + y)^2}$ và $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$. Từ đó với $a + b = 1$:

$$\frac{1}{2ab} \ge \frac{2}{(a + b)^2} = 2; \qquad \frac{3}{2ab} + \frac{3}{a^2 + b^2} \ge 3 \cdot \frac{4}{2ab + a^2 + b^2} = 12.$$

Cộng theo vế hai BĐT trên ta có $\dfrac{2}{ab} + \dfrac{3}{a^2 + b^2} \ge 14$. Đẳng thức xảy ra khi và chỉ khi $a = b = \dfrac{1}{2}$.

**2)** Sau mỗi lần thực hiện, tổng số dấu trên bảng giảm đi $1$ và số dấu trừ hoặc giữ nguyên hoặc giảm đi $2$. Do ban đầu có $2009$ dấu trừ (số lẻ) nên số dấu trừ trên bảng luôn lẻ. Sau $4016$ lần thực hiện từ $2008 + 2009 = 4017$ dấu, trên bảng còn đúng $1$ dấu, và dấu đó phải là **dấu trừ**.
