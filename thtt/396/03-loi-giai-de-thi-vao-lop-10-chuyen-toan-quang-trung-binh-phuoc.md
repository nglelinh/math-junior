---
layout: thtt_article
title: "Lời giải Đề thi vào lớp 10 chuyên Toán trường THPT chuyên Quang Trung, Bình Phước năm học 2009 – 2010"
slug: "03-loi-giai-de-thi-vao-lop-10-chuyen-toan-quang-trung-binh-phuoc"
section: "Tuyển sinh vào lớp 10"
author: "Trần Minh Hiền (GV THPT chuyên Quang Trung, Bình Phước) giới thiệu"
issue: 396
month: "06"
year: 2010
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/396/03-loi-giai-de-thi-vao-lop-10-chuyen-toan-quang-trung-binh-phuoc/
---

*(Đề thi đã đăng trên THTT số 395, tháng 5 năm 2010)*

**Bài 1.**

1) Từ PT đã cho suy ra
$$\frac{x^2}{4} + \sqrt{x^2 - 4} = (8 - x^2)^2 \Rightarrow x^2 - 4 = \left(x^4 - \frac{65}{4}x^2 + 64\right)^2$$
$$\Leftrightarrow \frac{1}{16}(2x + 5)(2x - 5)(4x^2 - 41)(x^2 - 8)^2 = 0.$$
Thử lại ta có PT đã cho có nghiệm $x = \pm\dfrac{5}{2}$.

2) Biến đổi HPT đã cho thành $\begin{cases} (x + y) + xy = 71 \\ (x + y)xy = 880. \end{cases}$

Vậy $x + y$ và $xy$ là hai nghiệm của PT $X^2 - 71X + 880 = 0 \Leftrightarrow X = 55$ hoặc $X = 16$.
- Với $x + y = 55$ và $xy = 16$, ta có $x$ và $y$ là nghiệm của PT $T^2 - 55T + 16 = 0$. PT này không có nghiệm nguyên (loại).
- Với $x + y = 16$ và $xy = 55$, có hai giá trị $(x; y)$ thỏa mãn là $(11; 5)$ và $(5; 11)$. Khi đó ta có $B = 146$.

**Bài 2.**

1) Gọi vận tốc của gió là $x$ (km/h). Thời gian bay từ $A$ đến $B$ là $\dfrac{960}{280 - x}$ (h), thời gian bay từ $B$ đến $A$ là $\dfrac{960}{280 + x}$ (h). Theo giả thiết
$$\frac{960}{280 - x} - 1 = \frac{960}{280 + x} \Leftrightarrow x = -1960 \text{ (loại)} \quad \text{hoặc} \quad x = 40.$$
Vậy vận tốc của gió là $40\text{ km/h}$.

2) Phương trình hoành độ giao điểm của parabol $(P)$ và đường thẳng $(d)$ là
$$-\frac{x^2}{4} = m(x - 1) - 2 \Leftrightarrow x^2 + 4mx - 4(m + 2) = 0 \quad (1)$$
Vì $\Delta' = 4m^2 + 4(m + 2) = (2m + 1)^2 + 7 > 0$ với mọi $m$ nên PT(1) luôn có hai nghiệm phân biệt. Vậy $(P)$ và $(d)$ luôn cắt nhau tại hai điểm phân biệt $A, B$. Theo định lí Viète ta có
$$x_A^2x_B + x_Ax_B^2 = x_Ax_B(x_A + x_B) = -4(m + 2)(-4m) = 16(m^2 + 2m) = 16(m + 1)^2 - 16 \ge -16.$$
Vậy $\min(x_A^2x_B + x_Ax_B^2) = -16$ đạt được khi và chỉ khi $m = -1$.

**Bài 3.**

1) Vì $y \ge 0 \Rightarrow x^2 = y^2 + \sqrt{y + 1} > y^2 \quad (1)$.

Lại vì $y \ge 0$ nên $y + 1 \ge 1 \Rightarrow \sqrt{y + 1} \le y + 1$. Suy ra $x^2 = y^2 + \sqrt{y + 1} \le y^2 + 2y + 1 = (y + 1)^2 \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $x^2 = (y + 1)^2 \Leftrightarrow \sqrt{y + 1} = 2y + 1 \Leftrightarrow y(4y + 3) = 0 \Leftrightarrow y = 0$ (do $y \ge 0$). Từ đó tìm được duy nhất cặp $(x; y) = (1; 0)$ thỏa mãn bài toán.

2) Biến đổi vế trái (VT) BĐT cần chứng minh và áp dụng BĐT Cauchy cho các số dương ta có
$$\text{VT} = (x - y) + \frac{y + 1}{2} + \frac{y + 1}{2} + \frac{4}{(x - y)(y + 1)^2} - 1 \ge 4\sqrt[4]{(x - y)\cdot\frac{(y + 1)^2}{4}\cdot\frac{4}{(x - y)(y + 1)^2}} - 1 = 3.$$
Đẳng thức xảy ra khi $x = 2$ và $y = 1$.

**Bài 4.** *(h. 1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/03-hinh-1.svg' | relative_url }}" alt="Hình 1 — Lời giải Bài 4 đề thi chuyên Quang Trung Bình Phước">
  <figcaption>Hình 1</figcaption>
</figure>

1) Gọi $K$ và $T$ lần lượt là giao điểm thứ hai của $My, Mx$ với đường tròn đường kính $AB$. Khi đó các tam giác $MEK$ và $MFT$ đều. Ta có
$$S_{EE'F'F} = \frac{1}{2}(EE' + FF')\cdot E'F' = \frac{1}{2}\left(\frac{1}{2}MK + \frac{1}{2}MF\right)\cdot(ME' + MF') = \frac{1}{4}KF\cdot\left(MK\cdot\frac{\sqrt{3}}{2} + MF\cdot\frac{\sqrt{3}}{2}\right) = \frac{\sqrt{3}}{8}KF^2.$$

Kẻ $OH \perp My$ thì $H$ là trung điểm của $KF$, ta có $OH = OM\sin 30^\circ = \dfrac{a}{4}$, suy ra
$$KF^2 = 4HF^2 = 4(OF^2 - OH^2) = \frac{15a^2}{4}.$$
Vậy $S_{EE'F'F} = \dfrac{15\sqrt{3}a^2}{32}$ (đvdt).

2) Ta có $120^\circ = \widehat{EMF} = \widehat{MEK} + \widehat{MKE}$ *(chú ý góc có đỉnh bên trong đường tròn)* $= \dfrac{1}{2}\left(\text{sđ}\overset{\frown}{EF} + \text{sđ}\overset{\frown}{KT}\right) = \text{sđ}\overset{\frown}{EF} = \widehat{EOF}$.

Kẻ $OI \perp EF$ thì $OI = OF\cdot\cos 60^\circ = \dfrac{a}{2}$ (không đổi). Vì $EF \perp OI$ suy ra $EF$ luôn tiếp xúc với đường tròn tâm $O$ bán kính $OI = \dfrac{a}{2}$ (không đổi).

**Bài 5.** *(h. 2)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/03-hinh-2.svg' | relative_url }}" alt="Hình 2 — Lời giải Bài 5 đề thi chuyên Quang Trung Bình Phước">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có
$$\frac{AN}{NE} = \frac{S_{AIN}}{S_{EIN}} = \frac{AI\cdot NI\cdot\sin\widehat{AIN}}{EI\cdot NI\cdot\sin\widehat{EIN}} = \frac{AI\cdot\sin\widehat{BIM}}{EI\cdot\sin\widehat{FIM}} \quad (1)$$

Mặt khác $\dfrac{S_{BIM}}{S_{FIM}} = 1 \Rightarrow \dfrac{BI\cdot MI\cdot\sin\widehat{BIM}}{FI\cdot MI\cdot\sin\widehat{FIM}} = 1 \Rightarrow \dfrac{\sin\widehat{BIM}}{\sin\widehat{FIM}} = \dfrac{FI}{BI} \quad (2)$.

Lại có $\triangle AIE \sim \triangle FIB$, suy ra $\dfrac{FI}{BI} = \dfrac{AI}{EI} \quad (3)$.

Từ $(1)$, $(2)$ và $(3)$ suy ra $\dfrac{AN}{NE} = \dfrac{AI^2}{EI^2}$ (đpcm). $\blacksquare$
