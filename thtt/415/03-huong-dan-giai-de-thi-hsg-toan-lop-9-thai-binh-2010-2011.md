---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi môn Toán lớp 9 tỉnh Thái Bình năm học 2010 – 2011"
slug: "03-huong-dan-giai-de-thi-hsg-toan-lop-9-thai-binh-2010-2011"
section: "Thi học sinh giỏi"
author: "Nguyễn Khánh Toàn (GV THCS Bắc Hải, Tiền Hải, Thái Bình) sưu tầm và giới thiệu"
issue: 415
month: "01"
year: 2012
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/415/03-huong-dan-giai-de-thi-hsg-toan-lop-9-thai-binh-2010-2011/
---

*(Đề thi đã đăng trên THTT số 414, tháng 12 năm 2011)*

**Câu 1.** Đặt $A = \dfrac{1}{2\sqrt{1}} + \dfrac{1}{3\sqrt{2}} + \dots + \dfrac{1}{2011\sqrt{2010}}$.

Ta có:

$$\frac{1}{(k + 1)\sqrt{k}} = \frac{\sqrt{k}}{(k + 1)k} = \frac{\sqrt{k}}{k} - \frac{\sqrt{k}}{k + 1} > \frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k + 1}}$$

$$\Rightarrow A > \left(\frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}}\right) + \left(\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}}\right) + \dots + \left(\frac{1}{\sqrt{2010}} - \frac{1}{\sqrt{2011}}\right) = 1 - \frac{1}{\sqrt{2011}} > \frac{87}{89}.$$

Lại có:

$$\frac{1}{(k + 1)\sqrt{k}} = \frac{2}{2\sqrt{k + 1}} \cdot \frac{1}{\sqrt{k} \cdot \sqrt{k + 1}} < \frac{2}{\sqrt{k + 1} + \sqrt{k}} \cdot \frac{1}{\sqrt{k} \cdot \sqrt{k + 1}}$$

$$= \frac{2(\sqrt{k + 1} - \sqrt{k})}{\sqrt{k} \cdot \sqrt{k + 1}} = 2\left(\frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k + 1}}\right)$$

$$\Rightarrow A < 2\left[\left(\frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}}\right) + \left(\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}}\right) + \dots + \left(\frac{1}{\sqrt{2010}} - \frac{1}{\sqrt{2011}}\right)\right] = 2\left(1 - \frac{1}{\sqrt{2011}}\right) < \frac{88}{45}.$$

---

**Câu 2.** Phần dư của phép chia đa thức $p(x)$ cho $(x - 1)(x^3 + 1)$ phải có bậc nhỏ hơn $4$. Do đó $p(x)$ có dạng:

$$p(x) = (x - 1)(x^3 + 1)q(x) + ax^3 + bx^2 + cx + d \quad (a, b, c, d \in \mathbb{R})$$

$$= (x^3 + 1)\big((x - 1)q(x) + a\big) + bx^2 + cx + d - a.$$

$\Rightarrow bx^2 + cx + d - a \equiv x^2 + x + 1$ hay $b = 1$; $c = 1$; $d - a = 1$.

Vì $p(x)$ chia cho $x - 1$ dư $1$ nên $p(1) = 1 \Rightarrow a + b + c + d = 1$ hay $a = -1$; $d = 0$.

Vậy phần dư cần tìm là $-x^3 + x^2 + x$.

---

**Câu 3.** Đặt $\sqrt[3]{x + 1} = y - 5 \Rightarrow x = y^3 - 15y^2 + 75y - 126$. Khi đó ta có HPT:

$$\begin{cases} x = y^3 - 15y^2 + 75y - 126 & (1) \\ y = x^3 - 15x^2 + 75x - 126 & (2) \end{cases}$$

$$\Rightarrow (x - y)\big(x^2 + xy + y^2 - 15(x + y) + 76\big) = 0 \Leftrightarrow \left[\begin{array}{l} x = y \\ x^2 + xy + y^2 - 15(x + y) + 76 = 0. \end{array}\right.$$

- Nếu $x = y$, thì thay vào PT (2) ta có:

$$x^3 - 15x^2 + 74x - 126 = 0 \Leftrightarrow (x - 7)(x^2 - 8x + 18) = 0 \Leftrightarrow x = 7.$$

- Nếu $x^2 + xy + y^2 - 15(x + y) + 76 = 0$ thì $x^2 + (y - 15)x + y^2 - 15y + 76 = 0$.

$$\Delta_x = y^2 - 30y + 225 - 4y^2 + 60y - 304 = -3y^2 + 30y - 79 < 0, \quad \forall y.$$

Vậy PT có nghiệm duy nhất $x = 7$.

---

**Câu 4.** Áp dụng BĐT Bunyakovsky ta có:

$$\left(\sqrt{\frac{a}{b + c + 2a}} + \sqrt{\frac{b}{c + a + 2b}} + \sqrt{\frac{c}{a + b + 2c}}\right)^2 \le 3\left(\frac{a}{b + c + 2a} + \frac{b}{c + a + 2b} + \frac{c}{a + b + 2c}\right). \quad (1)$$

Đặt $\begin{cases} b + c + 2a = 4x \\ c + a + 2b = 4y \\ a + b + 2c = 4z. \end{cases}$

Khi đó:

$$\frac{a}{b + c + 2a} + \frac{b}{c + a + 2b} + \frac{c}{a + b + 2c} = \frac{3x - y - z}{4x} + \frac{3y - z - x}{4y} + \frac{3z - x - y}{4z}$$

$$= \frac{9}{4} - \frac{1}{4}\left(\frac{y}{x} + \frac{z}{x} + \frac{z}{y} + \frac{x}{y} + \frac{x}{z} + \frac{y}{z}\right).$$

Mà $\left(\dfrac{y}{x} + \dfrac{z}{x} + \dfrac{z}{y} + \dfrac{x}{y} + \dfrac{x}{z} + \dfrac{y}{z}\right) \ge 6$, nên

$$\frac{a}{b + c + 2a} + \frac{b}{c + a + 2b} + \frac{c}{a + b + 2c} \le \frac{9}{4} - \frac{6}{4} = \frac{3}{4}. \qquad (2)$$

Từ (1) và (2) suy ra điều phải chứng minh.

---

**Câu 5.** Vì $\widehat{C} = 2\widehat{A} + \widehat{B} \Rightarrow \widehat{C} > \widehat{B} \Rightarrow AB > AC$.

Gọi $D$ là điểm trên cạnh $AB$ sao cho $AD = AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-03-cau5.svg' | relative_url }}" alt="Hình vẽ Câu 5 — Tam giác ABC và điểm D trên AB">
</figure>

Ta có $\widehat{C} = \widehat{BCD} + \widehat{DCA} = \widehat{BCD} + \widehat{CDA} = \widehat{BCD} + \widehat{B} + \widehat{BCD} = 2\widehat{BCD} + \widehat{B}$.

Mà $\widehat{C} = 2\widehat{A} + \widehat{B}$ suy ra $\widehat{BCD} = \widehat{A}$.

$$\Rightarrow \triangle BCD \sim \triangle BAC \Rightarrow \frac{BC}{BA} = \frac{BD}{BC} \Rightarrow BC^2 = BA \cdot BD = AB(AB - AD) = AB^2 - AB \cdot AC,$$

hay $c^2 = a^2 + bc \le a^2 + \dfrac{b^2 + c^2}{2} \Rightarrow c^2 \le 2a^2 + b^2$.

Dấu bằng xảy ra khi và chỉ khi $b = c \Leftrightarrow \widehat{B} = \widehat{C}$. Suy ra $\widehat{A} = 0$ (vô lí). Vậy $c^2 < 2a^2 + b^2$.

---

**Câu 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-03-cau6.svg' | relative_url }}" alt="Hình vẽ Câu 6 — Đường thẳng Simson và định lí Ptolemy">
</figure>

a) Vì các tứ giác $MA'B'C$; $MC'BA'$ và $ABMC$ nội tiếp đường tròn nên có $\widehat{MA'B'} + \widehat{MCB'} = 180^\circ$; $\widehat{MA'C'} = \widehat{MBC'}$; $\widehat{MBC'} = \widehat{MCA}$.

Suy ra $\widehat{MA'B'} + \widehat{MA'C'} = \widehat{MA'B'} + \widehat{MCB'} = 180^\circ$, do đó $A', B', C'$ thẳng hàng.

b) Gọi $D$ là điểm đối xứng của $C$ qua $O$, ta có $\triangle DMC \sim \triangle BA'M$ (vì $\widehat{MBC} = \widehat{MDC}$; $\widehat{DMC} = \widehat{MA'B} = 90^\circ$).

Suy ra $\dfrac{MC}{MA'} = \dfrac{CD}{MB} \Leftrightarrow MA' = \dfrac{MB \cdot MC}{2R}$.

Tương tự, ta có $MB' = \dfrac{MC \cdot MA}{2R}$; $MC' = \dfrac{MA \cdot MB}{2R}$.

Vậy

$$\frac{BC}{MA'} = \frac{CA}{MB'} + \frac{AB}{MC'} \Leftrightarrow \frac{BC \cdot 2R}{MB \cdot MC} = \frac{CA \cdot 2R}{MC \cdot MA} + \frac{AB \cdot 2R}{MA \cdot MB}$$

$$\Leftrightarrow AC \cdot MB + AB \cdot MC = BC \cdot MA \quad \text{(định lí Ptolemy)}.$$

---

**Câu 7.** Gọi $d$ là đường thẳng bất kì trong số $n$ đường thẳng đã cho. Gọi $M, N, P, Q$ lần lượt là trung điểm của các cạnh $AB, AD, DC, CB$. Giả sử $d$ cắt $AB$ tại $E$, $d$ cắt $DC$ tại $F$. Gọi $I$ là giao điểm của $d$ và $NQ$, $h$ là khoảng cách giữa hai đường thẳng $AB$ và $CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-03-cau7.svg' | relative_url }}" alt="Hình vẽ Câu 7 — Hình bình hành ABCD và các điểm cố định I, J, K, L">
</figure>

Ta có:

$$\frac{S_{AEFD}}{S_{EBCF}} = m \Leftrightarrow \frac{AE + DF}{2} \cdot h = m \cdot \frac{BE + CF}{2} \cdot h \Leftrightarrow NI = m \cdot IQ \Leftrightarrow NI = \frac{m}{m + 1} \cdot NQ,$$

suy ra điểm $I$ cố định (vì $m$ cho trước).

Tương tự ta tìm được ba điểm $J, K, L$ cố định mà $n = 4k + 1$ đường thẳng đã cho đi qua chúng.

Theo nguyên lí Dirichlet tồn tại một điểm mà có ít nhất $k + 1$ đường thẳng đi qua.
