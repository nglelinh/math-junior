---
layout: thtt_article
title: "Vận dụng bất đẳng thức tam giác vào giải toán hình 7"
slug: "02-van-dung-bat-dang-thuc-tam-giac-vao-giai-toan-hinh-7"
section: "Dành cho Trung học cơ sở"
author: "Vũ Thanh Hương (GV THCS Đống Đa, Hà Nội)"
issue: 311
month: "05"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/311/02-van-dung-bat-dang-thuc-tam-giac-vao-giai-toan-hinh-7/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Áp dụng và khai thác bất đẳng thức (BĐT) tạo mầm mống cho sự sáng tạo toán học, đặc biệt ở lớp 7 khi học sinh phải chuyển kĩ năng và tư duy từ dạng đẳng thức sang bất đẳng thức. Bài viết này trình bày việc vận dụng bất đẳng thức tam giác vào giải các bài toán từ đơn giản đến phức tạp mà nếu đòi hỏi giải bài toán không qua các bước trung gian, không biết vẽ thêm hình phụ sẽ khó khăn hơn nhiều.

Bất đẳng thức liên hệ giữa độ dài 3 cạnh tam giác $ABC$ có dạng
$$AB - AC < BC < AB + AC \qquad (1)$$
và gọi là *bất đẳng thức tam giác*.

**Bài toán 1.** *Cho điểm $M$ nằm trong tam giác $ABC$. Chứng minh rằng:*
1) $MB + MC < AB + AC$
2) $\dfrac{1}{2}(AB + BC + CA) < MA + MB + MC < AB + BC + CA$
3) $BM + MN + NC < AB + AC$, trong đó $N$ là điểm nằm trong $\triangle ABC$ sao cho đường thẳng $MN$ cắt hai cạnh $AB, AC$.

**Lời giải.** *(h. 1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

1) Đường thẳng $BM$ cắt $AC$ ở $P$. Áp dụng BĐT (1) có:
$$MB + MC < MB + MP + PC = BP + PC < AB + AP + PC = AB + AC.$$

2) Theo trên có:
$$\begin{aligned}
BC &< MB + MC < AB + AC \\
CA &< MC + MA < AB + BC \\
AB &< MA + MB < AC + BC
\end{aligned}$$
Cộng theo từng vế các BĐT trên dẫn đến điều phải chứng minh.

3) Áp dụng câu 1) có:
$$BM + MN + NC < BE + EM + MN + NF + FC = BE + EF + FC < BE + EA + AF + FC = AB + AC.$$

**Bài toán 2.** *Cho tam giác $ABC$ với $AB \ge AC$. Gọi $AD, AM$ lần lượt là đường phân giác, đường trung tuyến của $\triangle ABC$. Chứng minh rằng:*
$$\frac{AB + AC - BC}{2} < AD \le AM < \frac{AB + AC}{2}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2 (góc ACB không tù)">
  <figcaption>Hình 2</figcaption>
</figure>

1) Kéo dài $AM$ một đoạn $ME = AM$ (h. 2) thì $\triangle AMC = \triangle EMB$ (c.g.c) $\implies AC = BE$. Từ đó $2AM = AE < AB + BE = AB + AC \implies AM < \dfrac{AB + AC}{2}$.

2) Áp dụng BĐT (1) có:
$$AB < AD + BD; \quad AC < AD + DC.$$
Cộng theo từng vế hai BĐT trên có:
$$AB + AC < 2AD + BC \implies \frac{AB + AC - BC}{2} < AD.$$
Chứng minh này vẫn đúng với $D$ là điểm bất kì nằm bên trong đoạn $BC$.

3) Dựng $AH \perp BC$. Với $AB = AC$ thì $AM = AD$. Với $AB > AC$ thì $BH > CH \implies BM < BH \implies M$ thuộc đoạn $BH$, hơn nữa $\widehat{ADB} > \widehat{ADC} \implies \widehat{ADB}$ tù $\implies D$ thuộc đoạn $BH$.

Lấy điểm $P$ trên $AB$ sao cho $AP = AC \implies \triangle ADP = \triangle ADC$ (c.g.c) $\implies DP = DC$, $\widehat{APD} = \widehat{ACD}$.

- Nếu $\widehat{ACB} \le 90^\circ$ (h. 2) thì $\widehat{APD} = \widehat{ACB} \le 90^\circ \implies \widehat{BPD} \ge 90^\circ > \widehat{ACB} > \widehat{PBD} \implies BD > PD = CD \implies BM < BD \implies MH > DH \implies AM > AD$.

- Nếu $\widehat{ACB} > 90^\circ$ (h. 3) thì $\widehat{BPD} = \widehat{ACH} > \widehat{ADC} > \widehat{ABC} \implies BD > PD = CD \implies BM < BD \implies MH > DH \implies AM > AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 2 (góc ACB tù)">
  <figcaption>Hình 3</figcaption>
</figure>

**Bài toán 3.** *Cho $\triangle ABC$ với $AB = AC$. Lấy điểm $D$ (khác $A$) sao cho $AD \parallel BC$. Chứng minh rằng:*
$$DB + DC > AB + AC.$$

**Lời giải.** *(h. 4)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 3">
  <figcaption>Hình 4</figcaption>
</figure>

Dựng $CE$ nhận $AD$ làm đường trung trực. Ta có:
$$DB + DC = DB + DE > BE = AB + AE = AB + AC.$$

**Bài toán 4.** *Cho $\triangle ABC$ với $AB = AC$. Lấy các điểm $E, F$ (khác $B, C$) trên đường thẳng $BC$ sao cho $\widehat{BAC} = \widehat{EAF}$. Chứng minh rằng:*
$$AE + AF > AB + AC. \qquad (2)$$

**Lời giải.**
- Nếu $E, F$ đều nằm ngoài hoặc có 1 điểm ở đầu mút đoạn $BC$ thì (2) đúng.
- Nếu $E$ nằm trong đoạn $BC$ (các bạn tự vẽ hình với điểm $E$ hoặc gần $B$ hoặc gần $C$). Lấy điểm $H, P$ trên $BC$ sao cho $AH \perp BC$, $HE = HP \implies \widehat{EAH} = \widehat{PAH}$. Dễ thấy rằng $AC$ là tia phân giác của góc $\widehat{PAF}$. Gọi $M$ là trung điểm của $PF$. Theo bài toán 2 ta có:
$$AB + AC = 2AC \le 2AM < AP + AF = AE + AF.$$

**Bài toán 5.** *Cho $\triangle ABC$ với $AB = AC$. Lấy điểm $M$ thuộc cạnh $AB$.*
1) *Kéo dài $AC$ một đoạn $CN = BM$. Chứng minh rằng $AM + MN + NA > AB + BC + CA$.*
2) *Dựng đường thẳng $BP \parallel CM$, cắt tia $AC$ tại $P$. Chứng minh rằng $AM + MP + PA > AB + BC + CA$.*

**Lời giải.** *(h. 5)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

1) Dựng $MH \perp BC$ và $NK \perp BC$. Dễ thấy $\triangle MBH = \triangle NCK \implies BH = CK \implies BC = HK$. Ta có $MN = ME + EN > HE + EK = HK$. Từ đó $AM + AN + MN > AB + AC + BC$.

2) Dựng $\triangle CSP$ với $CS \parallel AB$ còn $PS \parallel BC$ thì $CS = CP$ và $PB$ cắt đoạn thẳng $CS$ tại $Q$. Ta có $BM = CQ < CS = CP$. Mặt khác $CN = CQ < CP$ nên $MN < MP$. Từ đó:
$$AM + MP + PA > AM + MN + AC + CN > AB + BC + CA.$$

**Bài toán 6.** *Cho $\triangle ABC$ với $AB > AC$. Điểm $M$ (khác $A$) thuộc đường phân giác trong và điểm $N$ (khác $A$) thuộc đường phân giác ngoài của góc $A$. Chứng minh rằng:*
1) $AB - AC > MB - MC$
2) $AB + AC < NB + NC$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/thcs-hinh-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 6">
  <figcaption>Hình 6</figcaption>
</figure>

Trên đường thẳng $AB$ dựng $AD = AC = AE$ như ở hình 6. Suy ra $MD = MC$ và $NE = NC$. Ta có:
$$AB - AC = AB - AD = BD < MB - MD = MB - MC$$
*(Chú ý: theo BĐT tam giác $BD > MB - MD$, từ đó $AB - AC > MB - MC$)* và
$$AB + AC = AB + AE = BE < NB + NE = NB + NC.$$

Mời các bạn hãy sử dụng, khai thác bất đẳng thức tam giác cho các bài toán khác.

## Bài tập

1) Gọi $AM, BN, CP$ là ba đường trung tuyến của $\triangle ABC$. Chứng minh rằng:
$$\frac{3}{4}(AB + BC + CA) < AM + BN + CP < AB + BC + CA.$$

2) Trên hình 9 đặt:
$$\begin{aligned}
s &= AM + MB + BN + NC + CP + PD + DQ + QE + ER + RA \\
u &= AB + BC + CD + DE + EA \\
v &= MN + NP + PQ + QR + RM
\end{aligned}$$
Chứng minh rằng: $u < s < 2u - v$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/thcs-hinh-9.svg' | relative_url }}" alt="Hình 9 — Bài tập 2">
  <figcaption>Hình 9</figcaption>
</figure>

3) Cho $\triangle ABC$. Lấy các điểm $D, E, F$ lần lượt trên các cạnh $AB, BC, CA$ sao cho $\dfrac{AD}{AB} = \dfrac{BE}{BC} = \dfrac{CF}{CA} = \dfrac{1}{3}$. Chứng minh rằng:
$$\frac{1}{3}(AB + BC + CA) < DE + EF + FD < \frac{2}{3}(AB + BC + CA).$$

4) Cho tứ giác $ABCD$ có hai đường chéo $AC$ và $BD$ cắt nhau.
- a) Giả sử $N$ là một điểm nằm bên trong $ABCD$. Chứng minh rằng $NA + NB + NC + ND \ge AC + BD$.
- b) Qua trung điểm $M$ của $AC$ kẻ $PQ \parallel BD$ sao cho $PM = MQ = \dfrac{BD}{2}$. Chứng minh rằng:
$$AP + PC + CQ + QA \le AB + BC + CD + DA.$$
