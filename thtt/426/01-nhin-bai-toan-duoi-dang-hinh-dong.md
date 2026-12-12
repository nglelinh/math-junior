---
layout: thtt_article
title: "Nhìn bài toán dưới dạng hình động"
slug: "01-nhin-bai-toan-duoi-dang-hinh-dong"
section: "Dành cho Trung học cơ sở"
author: "Phan Đình Ánh (GV THCS Thạch Kim, Lộc Hà, Hà Tĩnh)"
issue: 426
month: "12"
year: 2012
magazine_pages: "1–3, tiếp tr. 27"
pages: "1–3, 27"
lang: vi
permalink: /thtt/426/01-nhin-bai-toan-duoi-dang-hinh-dong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Giải được một bài toán là chúng ta đã tìm được một niềm vui, nhưng sẽ thật là đáng tiếc nếu chúng ta chỉ dừng lại ở kết quả của bài toán. Bởi đằng sau kết quả của mỗi bài toán còn chứa đựng bao điều thú vị. Chúng ta có thể khai thác bài toán bằng nhiều cách như: đặc biệt hóa, tổng quát hóa,... Ở đây, chúng tôi xin trao đổi với bạn đọc về một bài toán quen thuộc mà ta có thể nhìn nó ở nhiều góc độ khác nhau khi xét một điểm "động".

**Bài toán xuất phát.** *Xét hình bình hành $BEFP$ nội tiếp tam giác $ABC$ ($E \in AB, F \in AC, P \in BC$). Đặt $S_{AEF} = a$, $S_{CFP} = b$.*

*a) Tính $S_{ABC}$ theo $a$ và $b$.*

*b) Xác định vị trí điểm $E$ trên $AB$, $F$ trên $AC$ sao cho diện tích của hình bình hành $BEFP$ lớn nhất.*

*c) Chứng minh rằng $S_{ABC} = \dfrac{AB}{AE} \cdot a + \dfrac{BC}{CP} \cdot b$.*

**Lời giải.** (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán xuất phát">
  <figcaption>Hình 1</figcaption>
</figure>

Trong bài này chúng ta sẽ sử dụng kết quả: Tỉ số diện tích của hai tam giác đồng dạng bằng bình phương tỉ số đồng dạng.

a) Ta có $\triangle AEF \sim \triangle ABC$ và $\triangle CFP \sim \triangle CAB$ nên

$$\sqrt{\frac{S_{AEF}}{S_{ABC}}} = \frac{EF}{BC} = \frac{BP}{BC}; \qquad \sqrt{\frac{S_{CFP}}{S_{ABC}}} = \frac{CP}{BC}.$$

Từ đó $\sqrt{\dfrac{S_{AEF}}{S_{ABC}}} + \sqrt{\dfrac{S_{CFP}}{S_{ABC}}} = 1$, hay $S_{ABC} = (\sqrt{a} + \sqrt{b})^2$.

b) Ta thấy $S_{BEFP} = S_{ABC} - S_{AEF} - S_{FPC} = 2\sqrt{ab}$. Mặt khác vì $2\sqrt{ab} \le a + b$ nên $4\sqrt{ab} \le a + b + 2\sqrt{ab} = (\sqrt{a} + \sqrt{b})^2$. Từ đó $2S_{BEFP} \le S_{ABC} \Leftrightarrow S_{BEFP} \le \dfrac{1}{2} S_{ABC}$.

Vậy $\max S_{BEFP} = \dfrac{1}{2} S_{ABC} \Leftrightarrow a = b \Leftrightarrow F$ là trung điểm của $AC$, $E$ là trung điểm của $AB$.

c) Từ kết quả $S_{ABC} = (\sqrt{a} + \sqrt{b})^2$ ta có

$$\sqrt{S_{ABC}} = \sqrt{a} + \sqrt{b} \Leftrightarrow S_{ABC} = \sqrt{\frac{S_{ABC}}{a}} \cdot a + \sqrt{\frac{S_{ABC}}{b}} \cdot b \Leftrightarrow S_{ABC} = \frac{AB}{AE} \cdot a + \frac{BC}{PC} \cdot b \quad (\text{đpcm}). \quad \square$$

Nếu điểm $F$ không thuộc đoạn thẳng $AC$, chẳng hạn $F$ thuộc tia đối của tia $CA$ thì kết quả sẽ thay đổi như thế nào?

**Bài toán 1.** *Cho tam giác $ABC$. Điểm $F$ thuộc tia đối của tia $CA$. Kẻ $FE \parallel BC$; $FP \parallel AB$ ($E \in AB; P \in BC$). Đặt $S_{AEF} = a$; $S_{FPC} = b$.*

*a) Tính $S_{ABC}$ và $S_{BEFP}$ theo $a$ và $b$.*

*b) Chứng minh rằng $S_{ABC} = \dfrac{AB}{AE} \cdot a - \dfrac{BC}{CP} \cdot b$.*

**Lời giải.** (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 1">
  <figcaption>Hình 2</figcaption>
</figure>

a) Ta nhận thấy $\triangle AEF \sim \triangle ABC$ và $\triangle FPC \sim \triangle ABC$. Từ đó

$$\sqrt{\frac{S_{AEF}}{S_{ABC}}} = \frac{EF}{BC}; \qquad \sqrt{\frac{S_{FPC}}{S_{ABC}}} = \frac{CP}{BC}.$$

Suy ra $\sqrt{\dfrac{S_{AEF}}{S_{ABC}}} - \sqrt{\dfrac{S_{FPC}}{S_{ABC}}} = \dfrac{EF - PC}{BC} = 1$. Hay $S_{ABC} = (\sqrt{a} - \sqrt{b})^2$.

Ta có $S_{BEFP} = S_{AEF} + S_{FPC} - S_{ABC} = a + b - (a + b - 2\sqrt{ab}) \Rightarrow S_{BEFP} = 2\sqrt{ab}$.

b) Từ kết quả $S_{ABC} = (\sqrt{a} - \sqrt{b})^2$ ta có

$$\sqrt{S_{ABC}} = \sqrt{a} - \sqrt{b} \Leftrightarrow S_{ABC} = \sqrt{\frac{S_{ABC}}{a}} \cdot a - \sqrt{\frac{S_{ABC}}{b}} \cdot b \Leftrightarrow S_{ABC} = \frac{AB}{AE} \cdot a - \frac{BC}{PC} \cdot b \quad (\text{đpcm}). \quad \square$$

Nếu điểm $F$ nằm trong tam giác $ABC$ thì kết quả sẽ thay đổi như thế nào?

**Bài toán 2.** *Cho tam giác $ABC$. Điểm $F$ nằm trong tam giác $ABC$. Qua $F$ kẻ $MN \parallel BC$; $PQ \parallel AB$; $IK \parallel AC$ ($I, M \in AB;\; P, N \in AC;\; Q, K \in BC$). Đặt $S_{FQK} = a; S_{PFN} = b; S_{IMF} = c$.*

*a) Tính $S_{ABC}$ theo $a, b$ và $c$.*

*b) Xác định vị trí của điểm $F$ để tổng $T = S_{APFI} + S_{MBQF} + S_{NCKF}$ lớn nhất.*

*c) Chứng minh rằng $S_{ABC} = \dfrac{AB}{FQ} \cdot a + \dfrac{BC}{FN} \cdot b + \dfrac{AC}{FI} \cdot c$.*

**Lời giải.** (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 2">
  <figcaption>Hình 3</figcaption>
</figure>

a) Dễ thấy $\triangle FQK \sim \triangle ABC$, $\triangle PFN \sim \triangle ABC$ và $\triangle IMF \sim \triangle ABC$ nên ta có

$$\sqrt{\frac{S_{FQK}}{S_{ABC}}} + \sqrt{\frac{S_{PFN}}{S_{ABC}}} + \sqrt{\frac{S_{IMF}}{S_{ABC}}} = \frac{QK}{BC} + \frac{FN}{BC} + \frac{MF}{BC} = \frac{QK}{BC} + \frac{KC}{BC} + \frac{BQ}{BC} = 1.$$

Suy ra $\sqrt{S_{FQK}} + \sqrt{S_{PFN}} + \sqrt{S_{IMF}} = \sqrt{S_{ABC}} \Rightarrow S_{ABC} = (\sqrt{a} + \sqrt{b} + \sqrt{c})^2$.

b) Ta có

$$S_{APFI} + S_{MBQF} + S_{NCKF} = S_{ABC} - (a + b + c) = (\sqrt{a} + \sqrt{b} + \sqrt{c})^2 - (a + b + c) = 2\sqrt{ab} + 2\sqrt{ac} + 2\sqrt{bc} \le 2(a + b + c).$$

Từ đó $3(S_{APFI} + S_{MBQF} + S_{NCKF}) \le 2(a + b + c) + 2(S_{APFI} + S_{MBQF} + S_{NCKF}) = 2S_{ABC}$. Vậy $T \le \dfrac{2}{3} S_{ABC}$.

Do đó $\max T = \dfrac{2}{3} S_{ABC} \Leftrightarrow a = b = c \Leftrightarrow F$ là trọng tâm tam giác $ABC$.

c) Từ $S_{ABC} = (\sqrt{S_{FQK}} + \sqrt{S_{PFN}} + \sqrt{S_{IMF}})^2$ suy ra

$$S_{ABC} = \sqrt{\frac{S_{ABC}}{S_{FQK}}} S_{FQK} + \sqrt{\frac{S_{ABC}}{S_{PFN}}} S_{PFN} + \sqrt{\frac{S_{ABC}}{S_{IMF}}} S_{IMF} = \frac{AB}{FQ}\cdot a + \frac{BC}{FN}\cdot b + \frac{AC}{FI}\cdot c. \quad \square$$

Ta tiếp tục thay đổi vị trí điểm $F$. Chẳng hạn cho điểm $F$ ở ngoài tam giác $ABC$ và thuộc góc $BAC$. Thế thì chúng ta có:

**Bài toán 3.** *Cho tam giác $ABC$. Điểm $F$ thuộc góc $BAC$ và nằm ngoài tam giác $ABC$. Qua $F$ kẻ $PQ \parallel BC$, $EN \parallel AB$, $MD \parallel AC$ ($D, P \in AB; E, Q \in AC; M, N \in BC$). Đặt $S_{FNM} = a; S_{DPF} = b; S_{EFQ} = c$.*

*a) Tính $S_{ABC}$ theo $a, b$ và $c$.*

*b) Chứng minh rằng $S_{ABC} = \dfrac{AB}{PD}\cdot b + \dfrac{AC}{EQ}\cdot c - \dfrac{BC}{MN}\cdot a$.*

**Lời giải.** (h. 4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 3">
  <figcaption>Hình 4</figcaption>
</figure>

a) Dễ thấy $\triangle FNM \sim \triangle ABC$; $\triangle DPF \sim \triangle ABC$ và $\triangle EFQ \sim \triangle ABC$ nên

$$\sqrt{\frac{S_{DPF}}{S_{ABC}}} + \sqrt{\frac{S_{EFQ}}{S_{ABC}}} - \sqrt{\frac{S_{FNM}}{S_{ABC}}} = \frac{PF}{BC} + \frac{FQ}{BC} - \frac{MN}{BC} = \frac{MN + BM}{BC} + \frac{MN + NC}{BC} - \frac{MN}{BC} = 1.$$

Suy ra $\sqrt{S_{ABC}} = \sqrt{S_{DPF}} + \sqrt{S_{EFQ}} - \sqrt{S_{FNM}}$, hay $S_{ABC} = (\sqrt{b} + \sqrt{c} - \sqrt{a})^2$.

b) Nhân hai vế $\sqrt{S_{ABC}} = \sqrt{b} + \sqrt{c} - \sqrt{a}$ với $\sqrt{S_{ABC}}$ ta được

$$S_{ABC} = \sqrt{\frac{S_{ABC}}{b}}\cdot b + \sqrt{\frac{S_{ABC}}{c}}\cdot c - \sqrt{\frac{S_{ABC}}{a}}\cdot a = \frac{AB}{PD}\cdot b + \frac{AC}{EQ}\cdot c - \frac{BC}{MN}\cdot a. \quad \square$$

Nếu điểm $F$ thuộc góc đối đỉnh với góc $BAC$ thì ta được kết quả thế nào?

**Bài toán 4.** *Cho tam giác $ABC$. Điểm $F$ thuộc góc đối đỉnh với góc $BAC$ và nằm ngoài tam giác $ABC$. Qua $F$ kẻ $PQ \parallel BC$; $EM \parallel AB$; $DN \parallel AC$ ($D, P \in AB; E, Q \in AC; M, N \in BC$). Đặt $S_{FMN} = a, S_{DPF} = b, S_{EFQ} = c$. Chứng minh rằng $S_{ABC} = \dfrac{AB}{PD}\cdot a - \dfrac{AC}{EQ}\cdot b - \dfrac{BC}{MN}\cdot c$.*

**Lời giải.** (h. 5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 4">
  <figcaption>Hình 5</figcaption>
</figure>

Làm tương tự Bài toán 3 ta có kết quả $S_{ABC} = (\sqrt{a} - \sqrt{b} - \sqrt{c})^2$. Từ đó suy ra đẳng thức cần chứng minh. $\square$

Trở lại Bài toán 2. Nếu $MN, PQ, IK$ không đồng quy tại $F$ mà đôi một cắt nhau. Thế thì chúng ta có bài toán sau.

**Bài toán 5.** *Cho hình 6 dưới đây. Biết $MN \parallel AC$, $PQ \parallel AB$, $EF \parallel BC$. Đặt $S_{IKH} = S_0$, $S_{MEH} = S_1$, $S_{PKF} = S_2$, $S_{IQN} = S_3$. Tính $S_{ABC}$ theo $S_0, S_1, S_2, S_3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-01-hinh-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 5">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** (h. 7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-01-hinh-7.svg' | relative_url }}" alt="Hình 7 — Lời giải Bài toán 5">
  <figcaption>Hình 7</figcaption>
</figure>

Kẻ $HE' \parallel PQ$ ($E' \in BC$, trên hình 7 kí hiệu là điểm $E$ thuộc $BC$). Nhận xét thấy $\triangle IKH \sim \triangle ABC$, $\triangle MEH \sim \triangle ABC$, $\triangle PKF \sim \triangle ABC$ và $\triangle IQN \sim \triangle ABC$ nên

$$\sqrt{\frac{S_{IKH}}{S_{ABC}}} = \frac{KH}{BC} = \frac{QE'}{BC}; \quad \sqrt{\frac{S_{MEH}}{S_{ABC}}} = \frac{EH}{BC} = \frac{BE'}{BC}; \quad \sqrt{\frac{S_{PKF}}{S_{ABC}}} = \frac{KF}{BC}; \quad \sqrt{\frac{S_{IQN}}{S_{ABC}}} = \frac{QN}{BC}.$$

Cộng theo vế của các đẳng thức trên ta có

$$\sqrt{\frac{S_{IKH}}{S_{ABC}}} + \sqrt{\frac{S_{MEH}}{S_{ABC}}} + \sqrt{\frac{S_{PKF}}{S_{ABC}}} + \sqrt{\frac{S_{IQN}}{S_{ABC}}} = \frac{QE' + BE' + KF + QN}{BC} = \frac{3QE' + BC}{BC} = 3\sqrt{\frac{S_{IKH}}{S_{ABC}}} + 1.$$

Hay

$$\sqrt{\frac{S_{MEH}}{S_{ABC}}} + \sqrt{\frac{S_{PKF}}{S_{ABC}}} + \sqrt{\frac{S_{IQN}}{S_{ABC}}} - 2\sqrt{\frac{S_{IKH}}{S_{ABC}}} = 1 \Leftrightarrow S_{ABC} = \left(\sqrt{S_1} + \sqrt{S_2} + \sqrt{S_3} - 2\sqrt{S_0}\right)^2. \quad \square$$

Như vậy từ kết quả của bài toán xuất phát nếu cho điểm $F$ "động" thì sẽ cho ta những bài toán mới mà kết quả thu được là rất thú vị. Mong các bạn tiếp tục bổ sung những điều còn bí ẩn xung quanh bài toán xuất phát ở trên.
