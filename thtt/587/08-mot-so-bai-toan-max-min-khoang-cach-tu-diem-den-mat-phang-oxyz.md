---
layout: thtt_article
title: "Một số bài toán max – min liên quan đến khoảng cách từ điểm đến mặt phẳng trong hệ trục tọa độ Oxyz"
slug: "mot-so-bai-toan-max-min-khoang-cach-tu-diem-den-mat-phang-oxyz"
section: "Phương pháp giải toán"
author: "Trịnh Ba (GV THPT chuyên Hoàng Lê Kha, Tây Ninh)"
issue: 587
month: 5
year: 2026
magazine_pages: "35–40"
pages: "35–40"
lang: vi
permalink: /thtt/587/mot-so-bai-toan-max-min-khoang-cach-tu-diem-den-mat-phang-oxyz/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong không gian với hệ trục tọa độ $$Oxyz$$, các bài toán liên quan đến mặt phẳng được khai thác khá nhiều, đặc biệt là bài toán liên quan đến khoảng cách từ điểm đến một mặt phẳng đạt giá trị lớn nhất, hoặc nhỏ nhất, vốn được khai thác nhiều trong các bài toán thi THPTQG. Trong bài viết này ta kí hiệu $$d[N; (P)]$$ để chỉ khoảng cách từ điểm $$N$$ đến mặt phẳng $$(P)$$.

**Bài toán 1.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho hai điểm $$M$$ và $$N$$. Xác định mặt phẳng $$(P)$$ qua $$M$$ sao cho $$d[N; (P)]$$ lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art08-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Khoảng cách từ N đến (P) lớn nhất">
</figure>

**Lời giải.** Gọi $$H$$ là hình chiếu của $$N$$ trên $$(P)$$ thì:

$$d[N; (P)] = NH \le MN \Rightarrow \max d[N; (P)] = MN \Leftrightarrow (P) \perp MN,$$

suy ra $$\overrightarrow{MN}$$ là vectơ pháp tuyến (VTPT) của $$(P)$$.

**Thí dụ 1.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho hai điểm $$M(-1; 2; 4)$$ và $$N(0; 1; 5)$$. Gọi $$(P)$$ là mặt phẳng đi qua $$M$$ sao cho khoảng cách từ $$N$$ đến $$(P)$$ là lớn nhất. Khi đó, khoảng cách $$d$$ từ $$O$$ đến mặt phẳng $$(P)$$ bằng bao nhiêu?*

A. $$d = \dfrac{\sqrt{3}}{3}$$ · B. $$d = \sqrt{3}$$ · C. $$d = \dfrac{1}{3}$$ · D. $$d = -\dfrac{1}{\sqrt{3}}$$.

**Lời giải.** Khoảng cách từ $$N$$ đến $$(P)$$ lớn nhất khi và chỉ khi $$\overrightarrow{MN} = (1; -1; 1)$$ là VTPT của $$(P)$$. Phương trình của $$(P)$$ là $$x - y + z - 1 = 0$$.

Ta có $$d[O; (P)] = \dfrac{\vert-1\vert}{\sqrt{3}} = \dfrac{\sqrt{3}}{3}$$, ta chọn **A**.

*Bài tương tự:*

1. Trong không gian với hệ tọa độ $$Oxyz$$, cho hai điểm $$M(-1; 2; 4)$$ và $$N(0; 1; 5)$$. Viết phương trình mặt phẳng qua $$N$$ sao cho $$d[M; (P)]$$ lớn nhất.
2. Trong không gian với hệ tọa độ $$Oxyz$$, cho hai điểm $$M(-1; 2; 4)$$ và $$N(1; 0; 0)$$. Viết phương trình mặt phẳng qua $$N$$ sao cho $$d[M; (P)]$$ lớn nhất.

**Bài toán 2.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho ba điểm $$M, N$$ và $$Q$$. Xác định mặt phẳng $$(P)$$ qua $$M$$ sao cho $$T = d[N; (P)] + d[Q; (P)]$$ lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art08-fig02.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 — Ba trường hợp vị trí của N và Q đối với mặt phẳng (P)">
</figure>

**Lời giải.** Ta xét các trường hợp:

- **TH1:** Hai điểm $$N$$ và $$Q$$ không thuộc $$(P)$$ và nằm cùng phía với $$(P)$$. Gọi $$F, C$$ lần lượt là hình chiếu vuông góc của $$N, Q$$ trên $$(P)$$ thì $$T = d[N; (P)] + d[Q; (P)] = NF + QC = 2AH$$, với $$A$$ là trung điểm của $$NQ$$ và $$H$$ là hình chiếu vuông góc của $$A$$ trên $$(P)$$. Do đó $$d[N; (P)] + d[Q; (P)] = 2AH \le 2AM \Rightarrow \max T = 2AM \Leftrightarrow H \equiv M$$ hay $$\overrightarrow{MA}$$ là VTPT của $$(P)$$.
- **TH2:** Hai điểm $$N$$ và $$Q$$ không thuộc $$(P)$$ và nằm khác phía với $$(P)$$. Gọi $$F, G$$ lần lượt là hình chiếu vuông góc của $$N, Q$$ trên $$(P)$$ thì $$d[N; (P)] + d[Q; (P)] = NF + QG \le NI + IQ = NQ$$ với $$I$$ là giao điểm của $$NQ$$ và $$(P)$$. Suy ra $$\max T = NQ \Leftrightarrow \begin{cases} F \equiv I \\ G \equiv I \end{cases}$$ hay $$(P) \perp QN$$. Do đó $$\overrightarrow{QN}$$ là VTPT của $$(P)$$.
- **TH3:** Mặt phẳng $$(P)$$ qua $$M$$ và một trong $$2$$ điểm còn lại, chẳng hạn là $$Q$$. Khi đó $$T = NA \le NH$$, trong đó $$A$$ là hình chiếu của $$N$$ trên $$(P)$$ và $$H$$ là hình chiếu vuông góc của $$N$$ lên đường thẳng $$MQ$$. Vậy $$\max T = NH$$. Nhưng $$NH \le NQ$$ ($$NQ = \max T$$ ở trường hợp 2) nên ta không cần xét trường hợp này.
- **TH4:** Mặt phẳng $$(P)$$ qua $$3$$ điểm $$M, N, Q$$. Khi đó $$T = d[N; (P)] + d[Q; (P)] = 0$$.

*Tóm lại:* $$\max T = \max\{2AM; QN\}$$, trong đó $$A$$ là trung điểm của đoạn $$NQ$$.

**Thí dụ 2.** *Trong không gian với hệ tọa độ $$Oxyz$$, cho ba điểm $$M(1; 1; 1)$$, $$N(0; 2; 0)$$ và $$Q(0; 0; 4)$$. Gọi $$(P)$$ là mặt phẳng đi qua $$M$$ sao cho $$T = d[N; (P)] + d[Q; (P)]$$ lớn nhất. Viết phương trình mặt phẳng $$(P)$$.*

**Lời giải.** Gọi $$A$$ là trung điểm của $$NQ$$, suy ra $$A(0; 1; 2)$$, $$2MA = 2\sqrt{2}$$; $$NQ = \sqrt{20} = 2\sqrt{5} > 2MA$$.

Ta thấy $$\max T = 2\sqrt{5}$$ khi $$(P)$$ qua $$M$$ và nhận $$\overrightarrow{NQ} = (0; -2; 4) = -2(0; 1; -2)$$ làm VTPT và phương trình của $$(P)$$ là $$0(x - 1) + 1(y - 1) - 2(z - 1) = 0 \Leftrightarrow y - 2z + 1 = 0$$.

**Thí dụ 3.** *(Trích Đề thi HK2 toán 12, năm học 2017 – 2018, Sở GD&ĐT Tây Ninh).* *Trong không gian $$Oxyz$$, cho $$3$$ điểm $$A(-1; -4; 4)$$, $$B(1; 7; -2)$$, $$C(1; 4; -2)$$. Mặt phẳng $$(P): 2x + by + cz + d = 0$$ qua $$A$$ và thỏa mãn $$T = d[B; (P)] + 2d[C; (P)]$$ đạt giá trị lớn nhất. Tính $$b + c + d$$.*

A. $$52$$ · B. $$10$$ · C. $$77$$ · D. $$65$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art08-fig03.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3 — Điểm D đối xứng với A qua C">
</figure>

**Lời giải.** Gọi $$D$$ là điểm đối xứng của $$A$$ qua $$C$$ (tức là $$C$$ là trung điểm của $$AD$$) thì $$D(3; 12; -8)$$. Khi đó $$d[D; (P)] = 2d[C; (P)]$$. Suy ra $$T = d[B; (P)] + 2d[C; (P)] = d[B; (P)] + d[D; (P)]$$.

Gọi $$M$$ là trung điểm của đoạn thẳng $$BD$$ thì $$M\left(2; \dfrac{19}{2}; -5\right)$$ và:

$$2AM = 2\sqrt{3^2 + \left(\frac{19}{2} + 4\right)^2 + 9^2} = 2\sqrt{\frac{1089}{4}} = 33.$$

Vì $$BD = \sqrt{65} < 2AM$$ nên theo bài toán tổng quát ở trên thì $$T$$ đạt max $$\Leftrightarrow (P)$$ nhận $$\overrightarrow{AM} = \left(3; \dfrac{27}{2}; -9\right) = \dfrac{3}{2}(2; 9; -6)$$ làm VTPT. Suy ra phương trình của $$(P)$$ là:

$$2(x + 1) + 9(y + 4) - 6(z - 4) = 0 \Leftrightarrow 2x + 9y - 6z + 62 = 0.$$

Suy ra $$b + c + d = 65$$ nên ta chọn đáp án là **D**.

*Bài tương tự:*

1. Trong không gian với hệ trục tọa độ $$Oxyz$$, cho hai điểm $$A(1; -2; 3)$$, $$B(-1; 4; -5)$$. Viết phương trình mặt phẳng $$(P)$$ đi qua gốc tọa độ $$O$$ sao cho $$T = d[A; (P)] + 3d[B; (P)]$$ lớn nhất.
2. Trong không gian với hệ trục tọa độ $$Oxyz$$, cho hai điểm $$A(1; -2; 3)$$, $$B(-1; 4; -5)$$. Viết phương trình mặt phẳng $$(P)$$ đi qua gốc tọa độ $$O$$ sao cho $$T = 2d[A; (P)] + 3d[B; (P)]$$ lớn nhất.

**Bài toán 3.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho $$4$$ điểm $$A, B, C, D$$. Xác định mặt phẳng $$(P)$$ qua $$A$$ sao cho ba điểm $$B, C, D$$ nằm về cùng một phía với $$(P)$$ và $$T = d[B; (P)] + d[C; (P)] + d[D; (P)]$$ lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art08-fig04.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 và Bài toán 4">
</figure>

**Lời giải.** Gọi $$G$$ là điểm thỏa mãn $$\overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$$ (là trọng tâm $$\triangle BCD$$ nếu $$B, C, D$$ không thẳng hàng). Ta chứng minh được rằng $$T = d[B; (P)] + d[C; (P)] + d[D; (P)] = 3d[G; (P)]$$.

Thật vậy, gọi $$M$$ là trung điểm của $$CD$$ và $$N$$ là trung điểm của $$BG$$ thì $$d[C; (P)] + d[D; (P)] = 2d[M; (P)]$$; $$d[B; (P)] + d[G; (P)] = 2d[N; (P)]$$. Cộng hai đẳng thức trên ta được:

$$T + d[G; (P)] = 2\left(d[M; (P)] + d[N; (P)]\right).$$

Do $$G$$ là trung điểm của $$MN$$ nên $$d[M; (P)] + d[N; (P)] = 2d[G; (P)]$$. Vậy $$T + d[G; (P)] = 4d[G; (P)] \Rightarrow T = 3d[G; (P)]$$. Do đó $$T_{\max} \Leftrightarrow GA \perp (P)$$.

**Thí dụ 4.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho ba điểm $$A(3; 0; 0)$$, $$B(0; 6; 0)$$, $$C(0; 0; 9)$$. Xác định mặt phẳng $$(P)$$ qua $$O$$ sao cho ba điểm $$A, B, C$$ nằm về cùng một phía với $$(P)$$ và $$T = d[A; (P)] + d[B; (P)] + d[C; (P)]$$ lớn nhất.*

A. $$\dfrac{x}{3} + \dfrac{y}{6} + \dfrac{z}{9} = 1$$ · B. $$x + 2y + 3z = 0$$ · C. $$2x + y + 3z = 0$$ · D. $$3x + 2y + z = 0$$.

**Lời giải.** Vì $$A, B, C$$ không thẳng hàng nên gọi $$G$$ là trọng tâm của $$\triangle ABC$$ thì $$G(1; 2; 3)$$. Khi đó $$\max T = d[A; (P)] + d[B; (P)] + d[C; (P)] = 3d[G; (P)] \Leftrightarrow \overrightarrow{OG} = (1; 2; 3)$$ là VTPT của $$(P)$$. Suy ra mặt phẳng $$(P)$$ có phương trình là $$x + 2y + 3z = 0$$. Ta chọn đáp án **B**.

*Bài tương tự:*

1. Trong không gian với hệ trục tọa độ $$Oxyz$$, cho ba điểm $$A(3; 0; 0)$$, $$B(0; 6; 0)$$, $$C(0; 0; 9)$$. Xác định mặt phẳng $$(P)$$ qua $$O$$ sao cho ba điểm $$A, B, C$$ nằm về cùng một phía với $$(P)$$ và $$T = d[A; (P)] + 2d[B; (P)] + 3d[C; (P)]$$ lớn nhất.
2. Trong không gian với hệ trục tọa độ $$Oxyz$$, cho ba điểm $$A(3; 0; 0)$$, $$B(0; 6; 0)$$, $$C(0; 0; 9)$$. Xác định mặt phẳng $$(P)$$ qua $$A$$ sao cho ba điểm $$O, B, C$$ nằm về cùng một phía với $$(P)$$ và $$T = d[O; (P)] + d[B; (P)] + d[C; (P)]$$ lớn nhất.

**Bài toán 4.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho trước đường thẳng $$d$$ và một điểm $$A$$ không thuộc $$d$$. Viết phương trình mặt phẳng $$(P)$$ chứa $$d$$ sao cho $$d[A; (P)]$$ lớn nhất.*

**Lời giải.** Gọi $$H, B$$ lần lượt là hình chiếu vuông góc của $$A$$ trên $$(P)$$ và $$d$$. Khi đó $$d[A; (P)] = AH \le AB$$ nên $$d[A; (P)]_{\max} = AB \Leftrightarrow AB \perp (P)$$. Vậy $$(P)$$ qua $$B$$, vuông góc với $$AB$$.

**Thí dụ 5.** *(Trích đề thi HK2, năm học 2016 – 2017 của Sở GD&ĐT Vĩnh Long).* *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho $$(\alpha)$$ là mặt phẳng chứa trục $$Oy$$ và cách $$A(1; 3; 5)$$ một đoạn dài nhất. Phương trình mặt phẳng $$(\alpha)$$ là:*

A. $$x + 5z - 18 = 0$$ · B. $$x + 5z = 0$$ · C. $$3x + 4z = 0$$ · D. $$x + 5y = 0$$.

**Lời giải.**

*Cách 1 (Áp dụng bài toán 4):* Gọi $$B$$ là hình chiếu vuông góc của $$A$$ trên $$Oy$$, thì $$B(0; 3; 0)$$ và $$\overrightarrow{BA} = (1; 0; 5)$$. Mặt phẳng $$(\alpha)$$ cần tìm đi qua $$B$$, nhận $$\overrightarrow{BA} = (1; 0; 5)$$ làm VTPT nên có phương trình $$x + 5z = 0$$. Vậy ta chọn **B**.

*Cách 2 (Dùng cách kiểm tra điều kiện và loại trừ):* Kiểm tra mặt phẳng chứa $$Oy$$, tức là chứa $$O(0; 0; 0)$$, $$M(0; 1; 0)$$ ta loại các phương án A, D. Tính khoảng cách từ $$A$$ đến mặt phẳng $$(\alpha)$$ ở phương án B, C và so sánh ta có:

$$d[A; (\alpha)] = \frac{|1 + 5 \cdot 5|}{\sqrt{1^2 + 5^2}} = \frac{26}{\sqrt{26}} = \sqrt{26}; \qquad d[A; (\alpha)] = \frac{|3 \cdot 1 + 4 \cdot 5|}{\sqrt{3^2 + 4^2}} = \frac{23}{5} < \sqrt{26}.$$

Vậy ta chọn **B**.

*Bài tương tự:*

1. Trong không gian với hệ trục tọa độ $$Oxyz$$, cho điểm $$A(1; 3; 5)$$ và $$(\alpha)$$ là mặt phẳng thay đổi luôn đi qua trục $$Ox$$. Tính $$\max d[A; (\alpha)]$$.
2. Trong không gian với hệ trục tọa độ $$Oxyz$$, cho điểm $$A(1; 3; 5)$$ và $$(\alpha)$$ là mặt phẳng thay đổi luôn đi qua trục $$Oz$$. Tìm tọa độ điểm $$B$$ sao cho $$AB = \max d[A; (\alpha)]$$.

**Bài toán 5.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho mặt phẳng $$(P)$$ và hai điểm $$A, B$$. Một điểm $$M$$ thay đổi trên $$(P)$$.*

1. *Tìm $$\min\vert\overrightarrow{MA} + \overrightarrow{MB}\vert$$.*
2. *Tìm $$\min\vert m\overrightarrow{MA} + n\overrightarrow{MB}\vert$$, $$m, n \in \mathbb{R}$$.*
3. *Tìm $$\min(MA + MB)$$.*
4. *Tìm $$\max\vert MA - MB\vert$$, với $$d[A; (P)] \ne d[B; (P)]$$.*
5. *Tìm $$\min(mMA^2 + nMB^2)$$, $$m, n \ge 0$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art08-fig05.svg' | relative_url }}" alt="Hình vẽ Bài toán 5 — Các trường hợp cực trị tổng và hiệu khoảng cách MA, MB">
</figure>

**Lời giải.**

1. Chú ý rằng $$\vert\overrightarrow{MA} + \overrightarrow{MB}\vert = \vert2\overrightarrow{MI}\vert = 2MI \ge 2d[I; (P)]$$, với $$I$$ là trung điểm $$AB$$. Suy ra $$\vert\overrightarrow{MA} + \overrightarrow{MB}\vert_{\min} = 2d[I; (P)]$$.
2. Ta có $$\vert m\overrightarrow{MA} + n\overrightarrow{MB}\vert = \vert m(\overrightarrow{MI} + \overrightarrow{IA}) + n(\overrightarrow{MI} + \overrightarrow{IB})\vert = \vert(m + n)\overrightarrow{MI} + (m\overrightarrow{IA} + n\overrightarrow{IB})\vert$$. Ta tìm điểm $$I$$ sao cho $$m\overrightarrow{IA} + n\overrightarrow{IB} = \vec{0}$$ (với $$m + n \ne 0$$) thì:

$$|m\overrightarrow{MA} + n\overrightarrow{MB}| = |(m + n)\overrightarrow{MI}| = |m + n|MI \ge |m + n|d[I; (P)].$$

Suy ra $$\min\vert m\overrightarrow{MA} + n\overrightarrow{MB}\vert = \vert m + n\vert d[I; (P)]$$ khi $$M \equiv H$$ là hình chiếu của $$I$$ lên $$(P)$$.

3. Ta xét $$2$$ trường hợp:
   - *TH1:* $$A, B$$ nằm khác phía so với mặt phẳng $$(P)$$. Vì $$MA + MB \ge AB = \text{const}$$ nên $$\min(MA + MB) = AB$$ khi $$M = AB \cap (P)$$.
   - *TH2:* $$A, B$$ nằm cùng phía so với mặt phẳng $$(P)$$. Gọi $$B'$$ là điểm đối xứng của $$B$$ qua mặt phẳng $$(P)$$. Khi đó $$MA + MB = MA + MB' \ge AB'$$. Vậy $$\min(MA + MB) = AB'$$ khi $$M = AB' \cap (P)$$.
4. Ta xét $$2$$ trường hợp:
   - *TH1:* $$A, B$$ nằm cùng phía so với mặt phẳng $$(P)$$; $$AB$$ không song song $$(P)$$. Vì $$\vert MA - MB\vert \le AB = \text{const}$$ nên $$\max\vert MA - MB\vert = AB$$ khi $$M = AB \cap (P)$$.
   - *TH2:* $$A, B$$ nằm khác phía so với mặt phẳng $$(P)$$ và $$d[A; (P)] \ne d[B; (P)]$$. Gọi $$B'$$ là điểm đối xứng của $$B$$ qua mặt phẳng $$(P)$$. Khi đó $$\vert MA - MB\vert = \vert MA - MB'\vert \le AB' = \text{const}$$. Vậy $$\max\vert MA - MB\vert = AB'$$ khi $$M = AB' \cap (P)$$.
5. Ta có:

$$mMA^2 + nMB^2 = m\overrightarrow{MA}^2 + n\overrightarrow{MB}^2 = m(\overrightarrow{MI} + \overrightarrow{IA})^2 + n(\overrightarrow{MI} + \overrightarrow{IB})^2 = (m + n)MI^2 + 2\overrightarrow{MI}(m\overrightarrow{IA} + n\overrightarrow{IB}) + mIA^2 + nIB^2.$$

Ta chọn $$I$$ là điểm thỏa mãn $$m\overrightarrow{IA} + n\overrightarrow{IB} = \vec{0}$$ thì:

$$mMA^2 + nMB^2 = (m + n)MI^2 + mIA^2 + nIB^2 \ge (m + n)(d[I; (P)])^2 + mIA^2 + nIB^2 = \text{const}.$$

Vậy $$\min(mMA^2 + nMB^2) = (m + n)(d[I; (P)])^2 + mIA^2 + nIB^2$$ khi $$M$$ trùng với hình chiếu của điểm $$I$$ trên mặt phẳng $$(P)$$.

**Thí dụ 6.** *Trong không gian với hệ trục tọa độ $$Oxyz$$, cho mặt phẳng $$(P): x - y + 3z - 4 = 0$$ và hai điểm $$A(1; 0; 0)$$, $$B(-1; 2; 0)$$. $$M$$ là điểm thay đổi trong mặt phẳng $$(P)$$. Tính:*

a) $$\min\vert\overrightarrow{MA} + \overrightarrow{MB}\vert$$. · b) $$\min\vert\overrightarrow{MA} - 2\overrightarrow{MB}\vert$$. · c) $$\min(MA + MB)$$. · d) $$\max\vert MA - MB\vert$$. · e) $$\min(2MA^2 + 3MB^2)$$.

**Lời giải.**

a) Gọi $$I$$ là trung điểm của đoạn $$AB$$ thì $$I(0; 1; 0)$$. Khi đó $$\vert\overrightarrow{MA} + \overrightarrow{MB}\vert = \vert2\overrightarrow{MI}\vert = 2MI \ge 2d[I; (P)]$$. Vậy $$\min\vert\overrightarrow{MA} + \overrightarrow{MB}\vert = 2d[I; (P)] = 2 \cdot \dfrac{\vert-5\vert}{\sqrt{11}} = \dfrac{10\sqrt{11}}{11}$$.

b) Ta tìm điểm $$I(x; y; z)$$ sao cho $$\overrightarrow{IA} - 2\overrightarrow{IB} = \vec{0} \Leftrightarrow (1 - x; -y; -z) - 2(-1 - x; 2 - y; -z) = (0; 0; 0) \Rightarrow I(-3; 4; 0)$$. Khi đó $$\overrightarrow{MA} - 2\overrightarrow{MB} = -\overrightarrow{MI} + (\overrightarrow{IA} - 2\overrightarrow{IB}) = \overrightarrow{IM}$$. Do đó:

$$\min|\overrightarrow{MA} - 2\overrightarrow{MB}| = \min|\overrightarrow{IM}| = d[I; (P)] = \frac{|-3 - 4 + 3 \cdot 0 - 4|}{\sqrt{1^2 + (-1)^2 + 3^2}} = \sqrt{11}.$$

c) Khi thay tọa độ $$A, B$$ vào vế trái của phương trình của $$(P): x - y + 3z - 4 = 0$$ ta được kết quả là hai số cùng âm nên $$2$$ điểm $$A, B$$ nằm cùng phía với $$(P)$$. Gọi $$d$$ là đường thẳng qua $$A$$ và vuông góc với $$(P)$$ thì $$d$$ có phương trình tham số $$\begin{cases} x = 1 + t \\ y = -t \\ z = 3t \end{cases}$$ ($$t \in \mathbb{R}$$). Gọi $$H$$ là giao điểm của $$d$$ và $$(P)$$ thì $$H\left(\dfrac{14}{11}; \dfrac{-3}{11}; \dfrac{9}{11}\right)$$. Gọi $$A'$$ là điểm đối xứng của $$A$$ qua $$(P)$$ thì $$H$$ là trung điểm của $$AA'$$ nên $$A'\left(\dfrac{17}{11}; \dfrac{-6}{11}; \dfrac{18}{11}\right)$$. Khi đó $$A'$$ và $$B$$ nằm khác phía so với $$(P)$$ và $$MA + MB = MA' + MB \ge A'B$$. Do đó $$\min(MA + MB) = A'B = \dfrac{2\sqrt{473}}{11}$$ khi $$M = A'B \cap (P)$$.

d) Theo câu c) thì $$A, B$$ nằm cùng phía so với $$(P)$$ nên $$\vert MA - MB\vert \le AB$$, đẳng thức xảy ra khi $$M = AB \cap (P)$$. Do đó $$\max\vert MA - MB\vert = AB = \sqrt{8}$$.

e) Gọi $$K(x; y; z)$$ là điểm thỏa mãn $$2\overrightarrow{KA} + 3\overrightarrow{KB} = \vec{0} \Rightarrow K\left(\dfrac{-1}{5}; \dfrac{6}{5}; 0\right)$$. Khi đó:

$$2MA^2 + 3MB^2 = 5MK^2 + 2KA^2 + 3KB^2 \ge 5(d[K; (P)])^2 + 2KA^2 + 3KB^2.$$

Với $$d[K; (P)] = \dfrac{\left\vert\frac{-1}{5} - \frac{6}{5} + 3 \cdot 0 - 4\right\vert}{\sqrt{11}} = \dfrac{27\sqrt{11}}{55}$$; $$KA^2 = \dfrac{72}{25}$$; $$KB^2 = \dfrac{32}{25}$$, ta có:

$$\min(2MA^2 + 3MB^2) = 5\left(\frac{27\sqrt{11}}{55}\right)^2 + 2 \cdot \frac{72}{25} + 3 \cdot \frac{32}{25} = \frac{1257}{55}.$$

**Bài toán 6.** *Trong không gian với hệ trục tọa độ $$Oxyz$$ cho mặt phẳng $$(P)$$ và ba điểm $$A, B, C$$, các số $$m, n, p \in \mathbb{R}$$, điểm $$M$$ thay đổi trên $$(P)$$.*

1. *Tìm $$\min\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert$$.*
2. *Tìm $$\min\vert m\overrightarrow{MA} + n\overrightarrow{MB} + p\overrightarrow{MC}\vert$$.*

**Lời giải.**

1. Gọi $$G$$ là điểm thỏa mãn $$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$$ (nếu $$A, B, C$$ không thẳng hàng thì $$G$$ là trọng tâm của $$\triangle ABC$$). Khi đó $$\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert = \vert3\overrightarrow{MG}\vert \ge 3d[G; (P)] = 3GH$$. Biểu thức đạt GTNN khi $$M$$ trùng với hình chiếu $$H$$ của $$G$$ trên $$(P)$$.
2. Gọi $$G$$ là điểm thỏa mãn $$m\overrightarrow{GA} + n\overrightarrow{GB} + p\overrightarrow{GC} = \vec{0}$$ (với $$m + n + p \ne 0$$). Khi đó:

$$|m\overrightarrow{MA} + n\overrightarrow{MB} + p\overrightarrow{MC}| = |(m + n + p)\overrightarrow{MG}| \ge |m + n + p|d[G; (P)] = |m + n + p|GH,$$

với hình chiếu $$H$$ của $$G$$ trên $$(P)$$. Vậy $$\min\vert m\overrightarrow{MA} + n\overrightarrow{MB} + p\overrightarrow{MC}\vert = \vert m + n + p\vert d[G; (P)]$$.

**Thí dụ 7.** *(Trích đề thi thử THPT chuyên Nguyễn Quang Diêu – Đồng Tháp – lần II, 2017).* *Trong không gian $$Oxyz$$, cho $$3$$ điểm $$A(0; 1; 2)$$, $$B(1; 1; 1)$$, $$C(2; -2; 3)$$ và mặt phẳng $$(P): x - y + z + 3 = 0$$. Tìm điểm $$M$$ trên $$(P)$$ sao cho $$\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert$$ đạt giá trị nhỏ nhất.*

A. $$M(1; 0; 2)$$ · B. $$M(0; 1; 1)$$ · C. $$M(-1; 2; 0)$$ · D. $$M(-3; 1; 1)$$.

**Lời giải.**

*Cách 1 (Thử và loại):* Kiểm tra tọa độ $$M$$ thuộc $$(P)$$ ta loại được phương án A và B. Tính $$\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert$$ cho cả $$2$$ phương án còn lại và so sánh, ta có bảng sau:

| Tọa độ $$M$$ | $$M(-1; 2; 0)$$ | $$M(-3; 1; 1)$$ |
|---|:---:|:---:|
| $$\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}$$ | $$(6; -6; 6)$$ | $$(12; -3; 3)$$ |
| $$\lvert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\rvert$$ | $$6\sqrt{3}$$ | $$9\sqrt{2}$$ |

Ta thấy phương án **C** là câu trả lời đúng.

*Cách 2 (Tìm điểm $$M$$):* Gọi $$G$$ là điểm thỏa mãn $$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$$. Khi đó $$\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert = \vert3\overrightarrow{MG}\vert \ge 3d[G; (P)] = 3GH$$. Biểu thức đạt GTNN khi $$M$$ trùng với hình chiếu $$H$$ của $$G$$ lên $$(P)$$. Ta có $$G(1; 0; 2)$$. Đường thẳng $$d$$ qua $$G$$, vuông góc với $$(P)$$ có phương trình tham số $$\begin{cases} x = 1 + t \\ y = -t \\ z = 2 + t. \end{cases}$$ Giải hệ gồm phương trình của $$(P)$$ và $$d$$ ta có $$t = -2$$, suy ra $$H(-1; 2; 0)$$ nên ta chọn **C**.

*Cách 3 (Tìm điểm $$M$$):* Gọi $$M(x; y; z)$$, ta có $$\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = (3 - 3x; -3y; 6 - 3z)$$, suy ra $$\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert = \sqrt{(3 - 3x)^2 + (-3y)^2 + (6 - 3z)^2}$$. Mặt khác $$M \in (P) \Rightarrow x - y + z = -3$$. Áp dụng BĐT Bunyakovsky ta có:

$$\left[(3x - 3)^2 + (3y)^2 + (3z - 6)^2\right]\left[1^2 + (-1)^2 + 1^2\right] \ge [1(3x - 3) - 1 \cdot 3y + 1(3z - 6)]^2 = [3(x - y + z) - 9]^2 = 18^2.$$

Suy ra $$\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert \ge 6\sqrt{3}$$. Dấu đẳng thức xảy ra khi $$\begin{cases} \dfrac{3x - 3}{1} = \dfrac{3y}{-1} = \dfrac{3z - 6}{1} \\ x - y + z + 3 = 0 \end{cases} \Leftrightarrow x = -1, y = 2, z = 0$$. Vậy $$M(-1; 2; 0)$$ là điểm cần tìm.

*Bài tương tự:* Trong không gian $$Oxyz$$, cho mặt phẳng $$(P): x - y + z + 3 = 0$$ và ba điểm $$A(1; 0; 0)$$, $$B(0; 2; 0)$$, $$C(0; 0; -3)$$.

a) Tìm điểm $$M$$ trên $$(P)$$ sao cho $$\vert\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC}\vert$$ đạt giá trị nhỏ nhất.
b) Tìm $$\min|3\overrightarrow{MA} + 2\overrightarrow{MB} - \overrightarrow{MC}|$$ với $$M$$ là điểm di động trên $$(P)$$.
