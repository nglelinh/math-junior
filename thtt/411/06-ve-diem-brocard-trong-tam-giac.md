---
layout: thtt_article
title: "Về điểm Brocard trong tam giác"
slug: "06-ve-diem-brocard-trong-tam-giac"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Nguyễn Tiên Tiến (GV THPT Gia Viễn B, Ninh Bình)"
issue: 411
month: "09"
year: 2011
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/411/06-ve-diem-brocard-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/photos/header-toan-so-cap.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

*Trong bài viết này, chúng tôi xin được giới thiệu một số kết quả có tính chất định lượng về điểm Brocard trong tam giác.*

### I. Định nghĩa

Cho tam giác $ABC$. Khi đó có đúng hai điểm $B_1$ và $B_2$ nằm trong tam giác $ABC$ sao cho

$$\widehat{BCB_1} = \widehat{CAB_1} = \widehat{ABB_1} = \omega_1 \quad \text{(h. 1)};$$

$$\widehat{BCB_2} = \widehat{CAB_2} = \widehat{ABB_2} = \omega_2 \quad \text{(đổi hướng xoay)}.$$

Các điểm $B_1$ và $B_2$ được gọi là *điểm Brocard* của tam giác $ABC$. Các góc $\omega_1$ và $\omega_2$ được gọi là *góc Brocard* tương ứng.

Trong bài viết này chúng tôi chỉ trình bày một số kết quả về điểm Brocard $B_1$.

### II. Một số tính chất về góc Brocard

**✦ Tính chất 1.** Giả sử $\omega_1$ là góc Brocard tương ứng với điểm Brocard $B_1$ của tam giác $ABC$ ($BC = a, AC = b, AB = c$). Khi đó

$$\cot\omega_1 = \frac{a^2 + b^2 + c^2}{4S_{ABC}}.$$

**Chứng minh.** (Hình 1). Đặt $AB_1 = x$, $BB_1 = y$, $CB_1 = z$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm Brocard B1 trong tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Áp dụng định lí côsin cho các tam giác $ABB_1$, $BCB_1$, $CAB_1$, ta có

$$c^2 + y^2 - x^2 = 2cy\cos\omega_1 = 4S_{ABB_1}\cot\omega_1;$$

$$a^2 + z^2 - y^2 = 2az\cos\omega_1 = 4S_{BCB_1}\cot\omega_1;$$

$$b^2 + x^2 - z^2 = 2bx\cos\omega_1 = 4S_{CAB_1}\cot\omega_1.$$

Cộng vế theo vế các đẳng thức trên ta được

$$a^2 + b^2 + c^2 = 4S_{ABC}\cot\omega_1 \Leftrightarrow \cot\omega_1 = \frac{a^2 + b^2 + c^2}{4S_{ABC}}.$$

*Nhận xét.* Từ tính chất 1 ta có $\omega_1 = \omega_2$. Vì vậy, ta kí hiệu $\omega$ chung cho cả hai điểm Brocard.

**Hệ quả.** Giả sử $\omega$ là góc Brocard của tam giác $ABC$. Khi đó

1) $\cot\omega = \cot A + \cot B + \cot C$.
2) $\cot\omega = \dfrac{\sin^2 A + \sin^2 B + \sin^2 C}{2\sin A \sin B \sin C}$.

**✦ Tính chất 2.** Giả sử $\omega$ là góc Brocard của tam giác $ABC$. Khi đó

$$\frac{1}{\sin^2\omega} = \frac{1}{\sin^2 A} + \frac{1}{\sin^2 B} + \frac{1}{\sin^2 C}.$$

**Chứng minh.** Đặt $AB_1 = x$, $BB_1 = y$, $CB_1 = z$.

Ta có $\widehat{CAB_1} + \widehat{ACB_1} = \widehat{BCB_1} + \widehat{ACB_1} = \widehat{ACB}$. Xét tam giác $ACB_1$, ta có $\widehat{AB_1C} = 180^\circ - \widehat{ACB}$. Do đó $\sin\widehat{AB_1C} = \sin C$.

Áp dụng định lí sin cho tam giác $AB_1C$, ta có

$$\frac{b}{\sin\widehat{AB_1C}} = \frac{z}{\sin\omega} \Rightarrow z = \frac{b\sin\omega}{\sin C}.$$

Tương tự $x = \dfrac{c\sin\omega}{\sin A}$; $y = \dfrac{a\sin\omega}{\sin B}$.

Mặt khác

$$S_{AB_1C} = \frac{1}{2}zx\sin\widehat{AB_1C} = \frac{1}{2}\cdot\frac{b\sin\omega}{\sin C}\cdot\frac{c\sin\omega}{\sin A}\cdot\sin C = S_{ABC}\cdot\frac{\sin^2\omega}{\sin^2 A}.$$

Tương tự $S_{CB_1B} = S_{ABC}\cdot\dfrac{\sin^2\omega}{\sin^2 C}$; $S_{BB_1A} = S_{ABC}\cdot\dfrac{\sin^2\omega}{\sin^2 B}$.

Kết hợp với hệ thức $S_{AB_1C} + S_{CB_1B} + S_{BB_1A} = S_{ABC}$ ta có điều phải chứng minh.

*Nhận xét.* Từ tính chất 2, ta có

$$4R^2\sin^2\omega = \frac{a^2 b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2}.$$

**✦ Tính chất 3.** Giả sử $\omega$ là góc Brocard của tam giác $ABC$. Khi đó

$$\frac{1}{2}\min\{A, B, C\} \le \omega \le 30^\circ.$$

**Chứng minh.**

1) *Chứng minh $\omega \le 30^\circ$.*

Hiển nhiên có $\omega < \min\{A, B, C\} \le 60^\circ$. Từ các bất đẳng thức

$$\sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4}; \qquad \frac{1}{\sin^2 A} + \frac{1}{\sin^2 B} + \frac{1}{\sin^2 C} \ge \frac{9}{\sin^2 A + \sin^2 B + \sin^2 C};$$

và tính chất 2, suy ra

$$\sin^2\omega \le \frac{1}{4} \Rightarrow \sin\omega \le \frac{1}{2} \Rightarrow \omega \le 30^\circ.$$

2) *Chứng minh $\dfrac{1}{2}\min\{A, B, C\} \le \omega$.*

Không giảm tính tổng quát giả sử $A \le B \le C$. Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$ và $D$ là giao điểm của $AI$ và $BC$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh bất đẳng thức góc Brocard">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử $\omega < \dfrac{1}{2}A$. Khi đó $\omega = \widehat{CAB_1} < \dfrac{1}{2}A = \widehat{CAI}$ nên tia $AB_1$ nằm trong góc $\widehat{CAI}$; $\omega = \widehat{BCB_1} < \dfrac{1}{2}C = \widehat{BCI}$ nên tia $CB_1$ nằm trong góc $\widehat{BCI}$.

Vậy điểm $B_1$ nằm trong tam giác $ICD$ và nằm ngoài tam giác $IAB$, do đó

$$\omega = \widehat{ABB_1} > \widehat{ABI} = \frac{1}{2}B \ge \frac{1}{2}A.$$

Điều này mâu thuẫn. Vậy $\omega \ge \dfrac{1}{2}A$ hay $\dfrac{1}{2}\min\{A, B, C\} \le \omega$.

### III. Hệ thức vectơ liên quan đến điểm Brocard

Giả sử $AB_1, CB_1$ kéo dài cắt các cạnh $BC$ và $BA$ lần lượt tại $M$ và $N$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/06-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hệ thức vectơ của điểm Brocard">
  <figcaption>Hình 3</figcaption>
</figure>

Khi đó ta có

$$\frac{BM}{CM} = \frac{S_{ABM}}{S_{ACM}} = \frac{c\sin(A - \omega)}{b\sin\omega} = \frac{c}{b}\cdot\frac{\sin A\cos\omega - \cos A\sin\omega}{\sin\omega} \Leftrightarrow \frac{BM}{MC} = \frac{c}{b}(\sin A\cot\omega - \cos A).$$

Áp dụng hệ thức $\cot\omega = \cot A + \cot B + \cot C$, ta được

$$\frac{BM}{MC} = \frac{c}{b}\cdot\sin A\cdot(\cot B + \cot C) = \frac{c}{b}\cdot\frac{\sin^2 A}{\sin B\sin C} = \frac{a^2}{b^2}.$$

Tương tự, ta cũng có $\dfrac{AN}{NB} = \dfrac{c^2}{a^2}$.

Áp dụng định lí Menelaus cho tam giác $ABM$ với cát tuyến $NB_1C$ ta được

$$\frac{AN}{NB}\cdot\frac{BC}{CM}\cdot\frac{MB_1}{B_1A} = 1 \Rightarrow \frac{MB_1}{B_1A} = \frac{a^2 b^2}{c^2(a^2 + b^2)},$$

suy ra $a^2 b^2 \overrightarrow{B_1A} = -c^2(a^2 + b^2)\overrightarrow{B_1M}$.

Từ $\dfrac{BM}{MC} = \dfrac{a^2}{b^2} \Rightarrow b^2\overrightarrow{BM} = a^2\overrightarrow{MC} \Rightarrow b^2\overrightarrow{B_1B} + a^2\overrightarrow{B_1C} = (a^2 + b^2)\overrightarrow{B_1M}$.

Vậy ta có hệ thức

$$a^2 b^2\overrightarrow{B_1A} + b^2 c^2\overrightarrow{B_1B} + c^2 a^2\overrightarrow{B_1C} = \vec{0}.$$

### IV. Khoảng cách từ điểm Brocard đến các điểm đặc biệt trong tam giác

Từ hệ thức vectơ trên, với mọi điểm $M$ ta có

$$(a^2 b^2 + b^2 c^2 + c^2 a^2)\overrightarrow{MB_1} = a^2 b^2\overrightarrow{MA} + b^2 c^2\overrightarrow{MB} + c^2 a^2\overrightarrow{MC}.$$

Bình phương hai vế và khai triển, ta được

$$MB_1^2 = \frac{(a^2 b^2 MA^2 + b^2 c^2 MB^2 + c^2 a^2 MC^2) - a^2 b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2} \quad (*).$$

**1. Khoảng cách từ điểm Brocard đến đỉnh của tam giác**

Lần lượt cho $M \equiv A$; $M \equiv B$; $M \equiv C$, ta được

$$AB_1^2 = \frac{b^2 c^4}{a^2 b^2 + b^2 c^2 + c^2 a^2}; \qquad BB_1^2 = \frac{c^2 a^4}{a^2 b^2 + b^2 c^2 + c^2 a^2}; \qquad CB_1^2 = \frac{a^2 b^4}{a^2 b^2 + b^2 c^2 + c^2 a^2}.$$

**2. Khoảng cách từ điểm Brocard đến tâm $O$ đường tròn ngoại tiếp**

Do $OA = OB = OC = R$ nên khi $M \equiv O$, từ $(*)$ ta có

$$OB_1^2 = R^2 - \frac{a^2 b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2} = R^2(1 - 4\sin^2\omega).$$

**3. Khoảng cách từ điểm Brocard đến tâm $I$ đường tròn nội tiếp**

Do $IA^2 = bc - 4Rr$; $IB^2 = ca - 4Rr$; $IC^2 = ab - 4Rr$ nên khi $M \equiv I$, từ $(*)$ ta có

$$IB_1^2 = \frac{(a^2 b^2 IA^2 + b^2 c^2 IB^2 + c^2 a^2 IC^2) - a^2 b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2} = \frac{abc(ab^2 + b^2 c + c^2 a - abc)}{a^2 b^2 + b^2 c^2 + c^2 a^2} - 4Rr.$$

**4. Khoảng cách từ điểm Brocard đến trọng tâm $G$**

Do $GA^2 = \dfrac{2(b^2 + c^2) - a^2}{9}$; $GB^2 = \dfrac{2(c^2 + a^2) - b^2}{9}$; $GC^2 = \dfrac{2(a^2 + b^2) - c^2}{9}$ nên khi $M \equiv G$, ta có

$$GB_1^2 = \frac{(a^2 b^2 GA^2 + b^2 c^2 GB^2 + c^2 a^2 GC^2) - a^2 b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2} = \frac{2}{9}(a^2 + b^2 + c^2) - \frac{3(abc)^2 - (a^4 b^2 + b^4 c^2 + c^4 a^2)}{3(a^2 b^2 + b^2 c^2 + c^2 a^2)}.$$

**5. Khoảng cách từ điểm Brocard đến trực tâm $H$**

Do $HA^2 = 4R^2 - a^2$; $HB^2 = 4R^2 - b^2$; $HC^2 = 4R^2 - c^2$ nên khi $M \equiv H$, từ $(*)$ ta có

$$HB_1^2 = \frac{(a^2 b^2 HA^2 + b^2 c^2 HB^2 + c^2 a^2 HC^2) - a^2 b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2} = 4R^2 - \frac{(abc)^2 - (a^4 b^2 + b^4 c^2 + c^4 a^2)}{a^2 b^2 + b^2 c^2 + c^2 a^2}.$$

### V. Bài tập đề nghị

Chứng minh rằng với $\omega$ là góc Brocard của tam giác $ABC$ ta có các kết quả sau:

1. $\sin\omega \ge 2\left(\dfrac{r}{R}\right)^2$.
2. $\omega^3 \le (A - \omega)(B - \omega)(C - \omega)$.

Trên đây là một số kết quả về điểm Brocard $B_1$. Tương tự ta cũng có các kết quả về điểm Brocard $B_2$. Rất mong được sự trao đổi của các bạn cùng quan tâm đến vấn đề này.
