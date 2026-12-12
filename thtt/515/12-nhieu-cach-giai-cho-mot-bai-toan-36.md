---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 36 & Đề bài toán 37"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-36"
section: "Nhiều cách giải cho một bài toán"
author: "Nhóm HTS (Happy To Succeed), Lê Mai & Đoàn Cát Nhơn"
issue: 515
month: 5
year: 2020
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/515/12-nhieu-cach-giai-cho-mot-bai-toan-36/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 36

**Bài toán 36.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $B$, biết $AB = BC = a,\; AD = 2a,\; SA = a\sqrt{3}$ và $SA \perp (ABCD)$. Gọi $M, N$ lần lượt là trung điểm của $SB, SA$. Tính thể tích khối tứ diện $MNCD$ theo $a$.*

*Lời giải (Nhóm HTS — Happy To Succeed, 12 Toán, THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định):*

### Cách 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 và Cách 2 Bài toán 36">
  <figcaption>Hình vẽ Cách 1 và Cách 2</figcaption>
</figure>

Trong $\triangle NAC$ vuông tại $A$:
$$NC^2 = NA^2 + AC^2 = \left(\frac{a\sqrt{3}}{2}\right)^2 + (a\sqrt{2})^2 = \frac{11a^2}{4} \implies NC = \frac{a\sqrt{11}}{2}.$$
Từ giả thiết hình thang vuông có $CD \perp AC$, mà $CD \perp SA$ nên $CD \perp (SAC) \Rightarrow NC \perp CD$. Do đó:
$$S_{NCD} = \frac{1}{2}NC \cdot CD = \frac{1}{2} \cdot \frac{a\sqrt{11}}{2} \cdot a\sqrt{2} = \frac{a^2\sqrt{22}}{4}.$$
Gọi $J = AB \cap CD,\; I = SB \cap NJ$. Ta thấy $I$ là trọng tâm $\triangle SAJ$, nên $\frac{IM}{IS} = \frac{1}{4} \Rightarrow d(M; (NCD)) = \frac{1}{4}d(S; (NCD))$.

Gọi $AH$ là đường cao $\triangle ANC$: do $CD \perp (SAC)$ nên $AH \perp CD$, suy ra $AH \perp (NCD)$ hay $d(A; (NCD)) = AH = \frac{AN \cdot AC}{NC} = \frac{a\sqrt{66}}{11}$. Vì $N$ là trung điểm $SA$ nên $d(S; (NCD)) = d(A; (NCD)) = \frac{a\sqrt{66}}{11}$, suy ra $d(M; (NCD)) = \frac{a\sqrt{66}}{44}$.

Vậy $V_{MNCD} = \frac{1}{3}S_{NCD} \cdot d(M; (NCD)) = \frac{a^3\sqrt{3}}{24}$.

### Cách 2

Từ Hình của Cách 1, ta có $S_{NCD} = \frac{a^2\sqrt{22}}{4}$ và $V_{NBCD} = \frac{1}{3}NA \cdot S_{BCD} = \frac{1}{3} \cdot \frac{1}{2}SA \cdot \frac{1}{2}AB \cdot BC = \frac{a^3\sqrt{3}}{12}$, suy ra:
$$d(B; (NCD)) = \frac{3V_{NBCD}}{S_{NCD}} = \frac{a\sqrt{66}}{22}.$$
Do $BM \cap (NCD) = I$ và $\frac{MI}{BI} = \frac{\frac{1}{6}SB}{\frac{1}{3}SB} = \frac{1}{2}$ nên $d(M; (NCD)) = \frac{1}{2}d(B; (NCD)) = \frac{a\sqrt{66}}{44}$.

Vậy $V_{MNCD} = \frac{1}{3}S_{NCD} \cdot d(M; (NCD)) = \frac{a^3\sqrt{3}}{24}$.

### Cách 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 36">
  <figcaption>Hình vẽ Cách 3</figcaption>
</figure>

Ta tính bằng phương pháp trừ thể tích:
- $V_{S.ABCD} = \frac{1}{3}SA \cdot S_{ABCD} = \frac{1}{3}SA \cdot AB \cdot \frac{AD + BC}{2} = \frac{a^3\sqrt{3}}{2}$.
- Vì $BC \perp (SAB)$: $V_{C.MNAB} = \frac{1}{3}BC \cdot S_{MNAB} = \frac{1}{3}BC \cdot \frac{MN + AB}{2} \cdot AN = \frac{a^3\sqrt{3}}{8}$.
- $V_{N.ACD} = \frac{1}{3}AN \cdot S_{ACD} = \frac{1}{3}AN \cdot \frac{1}{2}AB \cdot AD = \frac{a^3\sqrt{3}}{6}$.
- $V_{S.MND} = \frac{1}{4}V_{S.ABD} = \frac{a^3\sqrt{3}}{12}$ và $V_{S.MCD} = \frac{1}{2}V_{S.BCD} = \frac{a^3\sqrt{3}}{12}$.

Suy ra $V_{MNCD} = V_{S.ABCD} - V_{C.MNAB} - V_{N.ACD} - V_{S.MND} - V_{S.MCD} = \frac{a^3\sqrt{3}}{24}$.

### Cách 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c4a.svg' | relative_url }}" alt="Hình vẽ Cách 4a Bài toán 36">
  <figcaption>Hình vẽ Cách 4 (tính qua đường cao $DK$)</figcaption>
</figure>

Gọi $E$ là trung điểm $AD$, khi đó $ABCE$ là hình vuông nên $CE \perp (SAD) \Rightarrow CE \perp NE$. Vì $MN \parallel AB,\; MN = \frac{a}{2}$ nên $MCNE$ là hình thang vuông tại $N, E$. Trong $\triangle SAD$ vuông tại $A$ có $SD = a\sqrt{7} \Rightarrow NE = \frac{a\sqrt{7}}{2}$, suy ra $S_{MNC} = \frac{1}{2}NE \cdot MN = \frac{a^2\sqrt{7}}{8}$.

Kẻ đường cao $DK$ của $\triangle DNE$: do $CE \perp (SAD)$ nên $DK \perp (CENM)$, tức $d(D; (MNC)) = DK$. Từ $S_{DEN} = \frac{1}{4}S_{SAD} = \frac{a^2\sqrt{3}}{4} = \frac{1}{2}DK \cdot NE$ suy ra $DK = \frac{a\sqrt{21}}{7}$. Vậy $V_{MNCD} = \frac{1}{3}S_{MNC} \cdot DK = \frac{a^3\sqrt{3}}{24}$.

*Biến thể tính $d(D; (MNEC))$ gọn hơn:* Kẻ đường cao $AH$ của $\triangle ANE$, ta có $AH \perp (MNEC)$ và
$$\frac{1}{AH^2} = \frac{1}{AN^2} + \frac{1}{AE^2} = \frac{4}{3a^2} + \frac{1}{a^2} = \frac{7}{3a^2} \implies AH = \frac{a\sqrt{21}}{7}.$$
Vì $E$ là trung điểm $AD$ nên $d(D; (MNEC)) = d(A; (MNEC)) = AH = \frac{a\sqrt{21}}{7}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c4b.svg' | relative_url }}" alt="Hình vẽ Cách 4b Bài toán 36">
  <figcaption>Hình vẽ Cách 4 (tính qua đường cao $AH$)</figcaption>
</figure>

### Cách 5

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c5.svg' | relative_url }}" alt="Hình vẽ Cách 5 Bài toán 36">
  <figcaption>Hình vẽ Cách 5</figcaption>
</figure>

Vẫn gọi $E$ là trung điểm $AD$, ta có $CE \perp (SAD)$ và $MCEN$ là hình thang vuông tại $N, E$ với $MN = \frac{1}{2}CE$, nên $S_{MNC} = \frac{1}{2}S_{NCE}$. Từ $S_{DEN} = \frac{1}{4}S_{SAD} = \frac{a^2\sqrt{3}}{4}$ suy ra $V_{C.NED} = \frac{1}{3}S_{NED} \cdot CE = \frac{a^3\sqrt{3}}{12}$, do đó:
$$V_{MNCD} = \frac{1}{2}V_{D.NCE} = \frac{a^3\sqrt{3}}{24}.$$

### Cách 6 (Tọa độ hóa)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-12-c6.svg' | relative_url }}" alt="Hình vẽ Cách 6 Bài toán 36">
  <figcaption>Hình vẽ Cách 6</figcaption>
</figure>

Chọn hệ trục $Oxyz$ với $A \equiv O(0; 0; 0),\; B(a; 0; 0),\; D(0; 2a; 0),\; C(a; a; 0),\; S(0; 0; a\sqrt{3})$. Khi đó $N\left(0; 0; \frac{a\sqrt{3}}{2}\right),\; M\left(\frac{a}{2}; 0; \frac{a\sqrt{3}}{2}\right)$, và:
$$\overrightarrow{NC} = \left(a; a; -\frac{a\sqrt{3}}{2}\right), \qquad \overrightarrow{ND} = \left(0; 2a; -\frac{a\sqrt{3}}{2}\right).$$
Suy ra $S_{NCD} = \frac{1}{2}\left|\overrightarrow{NC} \wedge \overrightarrow{ND}\right| = \frac{a^2\sqrt{22}}{4}$ và mặt phẳng $(NCD)$ có phương trình $\sqrt{3}x + \sqrt{3}y + 4z - 2a\sqrt{3} = 0$, nên $d(M; (NCD)) = \frac{a\sqrt{66}}{44}$. Vậy:
$$V_{MNCD} = \frac{1}{3}S_{NCD} \cdot d(M; (NCD)) = \frac{a^3\sqrt{3}}{24}.$$

*Nhận xét (Lê Mai):* Ngoài 6 cách giải của nhóm HTS, Tòa soạn còn nhận được các cách giải tương tự của bạn Đỗ Thị Phương (12A1, THPT Nguyễn Huệ, Đại Từ, Thái Nguyên).

---

## Đề Bài toán 37

*(Mời bạn đọc gửi lời giải về Tòa soạn trước ngày 31/6/2020)*

**Bài toán 37.** *Cho tam giác $ABC$ nhọn có $AB = AC$. Kẻ $BM \perp AC$. Chứng minh rằng:*
$$\frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2.$$
*(Đoàn Cát Nhơn — GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*
