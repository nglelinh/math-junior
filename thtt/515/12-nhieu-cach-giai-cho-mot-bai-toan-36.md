---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 36 & Bài toán 37"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-36"
section: "Nhiều cách giải cho một bài toán"
author: "Nhóm HTS (THPT chuyên Chu Văn An, Bình Định) – Lê Mai – Đoàn Cát Nhơn"
issue: 515
month: 5
year: 2020
magazine_pages: "44–45"
lang: vi
permalink: /thtt/515/12-nhieu-cach-giai-cho-mot-bai-toan-36/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**Bài toán 36.** *Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình thang vuông tại $A$ và $B$, biết $AB = BC = a, \; AD = 2a, \; SA = a\sqrt{3}$ và $SA \perp (ABCD)$. Gọi $M$ và $N$ lần lượt là trung điểm của $SB, SA$. Tính thể tích khối tứ diện $MNCD$ theo $a$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 và Cách 2 Bài toán 36">
  <figcaption>Hình minh họa Cách 1 và Cách 2</figcaption>
</figure>

**Cách 1.** Trong $\triangle NAC$ vuông tại $A$ có $NC^2 = NA^2 + AC^2 = \frac{3a^2}{4} + 2a^2 = \frac{11a^2}{4} \implies NC = \frac{a\sqrt{11}}{2}$.
Do hình thang $ABCD$ có $AB = BC = a, \; AD = 2a$ nên $CD \perp AC$. Mà $CD \perp SA \implies CD \perp (SAC) \implies NC \perp CD$.
Từ đó $S_{NCD} = \frac{1}{2} NC \cdot CD = \frac{a^2\sqrt{22}}{4}$.
Gọi $J = AB \cap CD, \; I = SB \cap NJ$. $I$ là trọng tâm $\triangle SAJ$ nên $\frac{IM}{IS} = \frac{1}{4} \implies d(M; (NCD)) = \frac{1}{4}d(S; (NCD))$.
Gọi $AH$ là đường cao $\triangle ANC$, dễ thấy $d(S; (NCD)) = d(A; (NCD)) = AH = \frac{AN \cdot AC}{NC} = \frac{a\sqrt{66}}{11}$.
Do đó $d(M; (NCD)) = \frac{a\sqrt{66}}{44}$ và $V_{MNCD} = \frac{1}{3} S_{NCD} \cdot d(M; (NCD)) = \frac{a^3\sqrt{3}}{24}$.

**Cách 2.** Tính $V_{NBCD} = \frac{1}{3} NA \cdot S_{BCD} = \frac{a^3\sqrt{3}}{12}$, suy ra $d(B; (NCD)) = \frac{3V_{NBCD}}{S_{NCD}} = \frac{a\sqrt{66}}{22}$. Vì $BM$ cắt $(NCD)$ tại $I$ với $\frac{MI}{BI} = \frac{1}{2}$ nên $d(M; (NCD)) = \frac{1}{2}d(B; (NCD)) = \frac{a\sqrt{66}}{44}$, từ đó $V_{MNCD} = \frac{a^3\sqrt{3}}{24}$.

**Cách 3.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 36">
  <figcaption>Hình minh họa Cách 3</figcaption>
</figure>

Ta có $V_{S.ABCD} = \frac{1}{3} SA \cdot S_{ABCD} = \frac{a^3\sqrt{3}}{2}$. Phân chia khối chóp:
- $V_{C.MNAB} = \frac{1}{3} BC \cdot S_{MNAB} = \frac{a^3\sqrt{3}}{8}$;
- $V_{N.ACD} = \frac{1}{3} AN \cdot S_{ACD} = \frac{a^3\sqrt{3}}{6}$;
- $V_{S.MND} = \frac{1}{4} V_{S.ABD} = \frac{a^3\sqrt{3}}{12}$;
- $V_{S.MCD} = \frac{1}{2} V_{S.BCD} = \frac{a^3\sqrt{3}}{12}$.
Suy ra $V_{MNCD} = V_{S.ABCD} - V_{C.MNAB} - V_{N.ACD} - V_{S.MND} - V_{S.MCD} = \frac{a^3\sqrt{3}}{24}$.

**Cách 4.** Gọi $E$ là trung điểm $AD$, khi đó $ABCE$ là hình vuông nên $CE \perp (SAD) \implies CE \perp NE$. Vì $MN \parallel AB$ và $MN = \frac{a}{2}$ nên $MCNE$ là hình thang vuông tại $N, E$ có $NE = \frac{a\sqrt{7}}{2}$, $S_{MNC} = \frac{1}{2} NE \cdot MN = \frac{a^2\sqrt{7}}{8}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c4a.svg' | relative_url }}" alt="Hình vẽ Cách 4a Bài toán 36">
  <figcaption>Cách 4 (hạ đường cao $DK$)</figcaption>
</figure>

Hạ đường cao $DK$ của $\triangle DNE$: từ $S_{DEN} = \frac{1}{4}S_{SAD} = \frac{a^2\sqrt{3}}{4}$ suy ra $DK = \frac{a\sqrt{21}}{7}$, do đó $V_{MNCD} = \frac{1}{3} S_{MNC} \cdot DK = \frac{a^3\sqrt{3}}{24}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c4b.svg' | relative_url }}" alt="Hình vẽ Cách 4b Bài toán 36">
  <figcaption>Cách 4 (tính khoảng cách qua $AH$)</figcaption>
</figure>

*(Có thể tính gọn hơn: $d(D; (MNEC)) = d(A; (MNEC)) = AH = \frac{a\sqrt{21}}{7}$ với $AH \perp NE$ trong $\triangle ANE$.)*

**Cách 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c5.svg' | relative_url }}" alt="Hình vẽ Cách 5 Bài toán 36">
  <figcaption>Hình minh họa Cách 5</figcaption>
</figure>

Tính $V_{C.NED} = \frac{1}{3} S_{NED} \cdot CE = \frac{a^3\sqrt{3}}{12}$. Vì $S_{MNC} = \frac{1}{2} S_{NCE}$ nên $V_{MNCD} = \frac{1}{2} V_{D.NCE} = \frac{a^3\sqrt{3}}{24}$.

**Cách 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c6.svg' | relative_url }}" alt="Hình vẽ Cách 6 Bài toán 36 (Hệ tọa độ Oxyz)">
  <figcaption>Hình minh họa Cách 6</figcaption>
</figure>

Chọn hệ trục $Oxyz$ với $A(0;0;0), \; B(a;0;0), \; D(0;2a;0), \; C(a;a;0), \; S(0;0;a\sqrt{3})$. Khi đó $N\left(0;0;\frac{a\sqrt{3}}{2}\right), \; M\left(\frac{a}{2};0;\frac{a\sqrt{3}}{2}\right)$. Tính tích có hướng $\overrightarrow{NC} \wedge \overrightarrow{ND}$ được $S_{NCD} = \frac{a^2\sqrt{22}}{4}$ và mặt phẳng $(NCD): \sqrt{3}x + \sqrt{3}y + 4z - 2a\sqrt{3} = 0$, suy ra $d(M, (NCD)) = \frac{a\sqrt{66}}{44}$ và $V_{MNCD} = \frac{a^3\sqrt{3}}{24}$.

*Nhóm HTS (Happy To Succeed, 12 Toán, THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định)*

---

## Mời giải Bài toán 37

**Bài toán 37.** *Cho tam giác $ABC$ nhọn có $AB = AC$. Kẻ $BM$ vuông góc với $AC$. Chứng minh rằng $\frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2$.*

*Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*
