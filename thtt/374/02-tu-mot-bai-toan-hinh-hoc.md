---
layout: thtt_article
title: "Từ một bài toán hình học"
slug: "02-tu-mot-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Trịnh Khôi (GV THPT chuyên Bắc Ninh)"
issue: 374
month: "08"
year: 2008
magazine_pages: "3–4, 30"
pages: "3–4, 30"
lang: vi
permalink: /thtt/374/02-tu-mot-bai-toan-hinh-hoc/
---

Khi gặp một bài toán mà nhanh chóng tìm được ngay lời giải thì chúng ta thường coi đó là một bài toán dễ và ta ít để tâm đến nó nữa. Tuy nhiên, nếu chịu khó suy nghĩ, tìm tòi thì rất có thể ta sẽ khám phá thêm nhiều cách giải hay cũng như nhiều kết quả mới thú vị. Sau đây là một thí dụ minh họa.

### 1. Bài toán

*Cho $M$ là một điểm bất kì nằm trong tam giác đều $ABC$. Chứng minh rằng từ ba đoạn $MA, MB, MC$ ta có thể dựng được một tam giác.*

**Lời giải.**

**Cách 1.** Không giảm tính tổng quát có thể giả sử $MA = \max\{MA, MB, MC\}$. Ta chỉ cần chứng minh $MA < MB + MC$. Gọi $K$ là giao điểm của $AM$ và $BC$ (Hình 1). Do điểm $M$ nằm trong tam giác $ABC$ nên $MA < MK$ (đúng hơn là $MA < AK$) và $AK < \max\{AB, AC\} = BC$, hay

$$MA < BC. \qquad (1)$$

Mặt khác $BC < MB + MC$. Từ đây và $(1)$ suy ra $MA < MB + MC$. Vậy $MA, MB, MC$ là độ dài ba cạnh của một tam giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Giao điểm K của AM và BC">
  <figcaption>Hình 1</figcaption>
</figure>

**Cách 2.** Trên các cạnh $BC, CA, AB$ theo thứ tự lấy các điểm $P, Q, R$ sao cho $MP \parallel AB$, $MQ \parallel BC$, $MR \parallel CA$ (Hình 2). Dễ thấy tam giác $PQR$ có $PR = MB$, $PQ = MC$ và $QR = MA$, từ đó ta có điều phải chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác PQR với MP // AB, MQ // BC, MR // CA">
  <figcaption>Hình 2</figcaption>
</figure>

**Cách 3.** Gọi $D, E, F$ theo thứ tự là hình chiếu vuông góc của $M$ trên các cạnh $BC, CA, AB$ (Hình 3). Ta có tứ giác $MEAF$ nội tiếp trong đường tròn đường kính $MA$ và

$$\frac{AE}{MA} = \sin\widehat{AME} = \sin\widehat{AFE}; \qquad \frac{EF}{AE} = \frac{\sin\widehat{EAF}}{\sin\widehat{AFE}}.$$

Từ đó

$$\frac{EF}{MA} = \sin\widehat{EAF} = \sin 60^\circ = \frac{\sqrt{3}}{2}.$$

Chứng minh tương tự sẽ thu được

$$\frac{EF}{MA} = \frac{FD}{MB} = \frac{DE}{MC} = \frac{\sqrt{3}}{2}. \qquad (2)$$

Chứng tỏ ba đoạn $MA, MB, MC$ tương ứng tỉ lệ với ba cạnh của tam giác $DEF$, do đó từ ba đoạn này có thể dựng được một tam giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hình chiếu D, E, F của M trên các cạnh tam giác ABC">
  <figcaption>Hình 3</figcaption>
</figure>

**Cách 4.** Dựng tam giác đều $AMN$ (Hình 4). Ta có $MA = MN$. Mặt khác

$$\widehat{CAN} = \widehat{BAM} = 60^\circ - \widehat{MAC}.$$

Suy ra $\triangle MAB = \triangle NAC$ (c.g.c), dẫn đến $MB = NC$. Rõ ràng tam giác $MCN$ có các cạnh tương ứng bằng $MA, MB, MC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Dựng tam giác đều AMN">
  <figcaption>Hình 4</figcaption>
</figure>

### 2. Nhìn nhận kết quả

- Gọi tam giác có ba cạnh tương ứng bằng $MA, MB, MC$ là tam giác $T$. Đặt $\widehat{BMC} = \alpha$, $\widehat{CMA} = \beta$, $\widehat{AMB} = \gamma$, ta có $60^\circ < \alpha, \beta, \gamma < 180^\circ$ và $\alpha + \beta + \gamma = 360^\circ$.

  Xét tam giác $MCN$ (Hình 4) ta có

  $$\widehat{MCN} = \alpha - 60^\circ; \qquad \widehat{CMN} = \beta - 60^\circ; \qquad \widehat{MNC} = \gamma - 60^\circ.$$

  Như vậy các góc của tam giác $T$ đối diện với các cạnh có độ dài $MA, MB, MC$ tương ứng bằng $\alpha - 60^\circ$; $\beta - 60^\circ$; $\gamma - 60^\circ$.

- Giả sử tam giác đều $ABC$ có cạnh bằng $a$ và $O$ là tâm của nó. Suy ra bán kính đường tròn ngoại tiếp $R = \dfrac{\sqrt{3}}{3}a$. Kí hiệu $S$ là diện tích tam giác $T$ và $MO = d$. Ta có công thức sau:

  $$S = \frac{\sqrt{3}}{12}(a^2 - 3d^2).$$

  Thật vậy, theo $(2)$ ở cách 3 suy ra

  $$\frac{S_{DEF}}{S} = \frac{3}{4} \quad \text{hay} \quad S = \frac{4}{3}S_{DEF}. \qquad (3)$$

  Kéo dài $AM$ cắt đường tròn ngoại tiếp $\triangle ABC$ tại $K$; qua $M$ vẽ đường kính $PQ$ (Hình 5). Theo tính chất tứ giác nội tiếp, ta có $\widehat{DBM} = \widehat{DFM}$ và $\widehat{KBC} = \widehat{KAC} = \widehat{MFE}$. Từ đó $\widehat{KBM} = \widehat{DFE}$.

  <figure class="thtt-fig">
    <img src="{{ '/public/thtt/374/figures/02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Đường tròn ngoại tiếp tam giác đều ABC, điểm K, đường kính PQ và MH vuông góc KB">
    <figcaption>Hình 5</figcaption>
  </figure>

  Có thể giả sử góc $DFE$ là góc nhọn, theo $(2)$ ta có

  $$S_{DEF} = \frac{1}{2}DF \cdot FE \cdot \sin\widehat{DFE} = \frac{3}{8}MA \cdot MB \cdot \sin\widehat{DFE} = \frac{3}{8}MA \cdot MB \cdot \sin\widehat{MBK}. \qquad (4)$$

  Kẻ $MH \perp KB$ ($H \in KB$). Ta có

  $$MH = MB \cdot \sin\widehat{MBK} = MK \cdot \sin\widehat{MKB} = MK \cdot \sin\widehat{BCA} = \frac{\sqrt{3}}{2}MK.$$

  Kết hợp với $(4)$ suy ra

  $$S_{DEF} = \frac{3\sqrt{3}}{16}MA \cdot MK. \qquad (5)$$

  Mặt khác từ $\triangle AMQ \sim \triangle PMK$, ta có $\dfrac{MA}{MQ} = \dfrac{MP}{MK}$ hay

  $$MA \cdot MK = (R - d)(R + d) = R^2 - d^2 = \frac{1}{3}a^2 - d^2. \qquad (6)$$

  Từ $(5)$ và $(6)$ suy ra $S_{DEF} = \dfrac{\sqrt{3}}{16}(a^2 - 3d^2)$. Kết hợp với $(3)$ ta có điều phải chứng minh.

- *Từ cách 3 cho ta kết quả sau:*

  *Cho hai đường thẳng $d$ và $d'$ cắt nhau tại $O$. $M$ là một điểm bất kì khác $O$. Gọi $E$ và $F$ theo thứ tự là hình chiếu của $M$ trên hai đường thẳng $d$ và $d'$. Khi đó tỉ số $\dfrac{EF}{MO}$ là một hằng số.*

### 3. Đặt ra các bài toán khác

Từ các kết quả thu được, ta có thể giải được các bài toán sau. Xin dành cho bạn đọc tự giải.

**Bài 1.** Giả sử $M$ là một điểm nằm trong tam giác đều $ABC$ sao cho $\widehat{AMB} = 113^\circ$, $\widehat{BMC} = 123^\circ$. Hãy tính các góc của tam giác có độ dài ba cạnh tương ứng là $MA, MB, MC$.

**Bài 2.** Cho $M$ là một điểm nằm trong tam giác đều $ABC$ và nhìn hai đỉnh $B$ và $C$ của tam giác này một góc $150^\circ$. Chứng minh rằng ba đoạn $MA, MB, MC$ là độ dài các cạnh của một tam giác vuông.

**Bài 3.** Các điểm $P, Q$ và $R$ theo thứ tự nằm trên các cạnh $BC, CA$ và $AB$ còn $M$ là một điểm nằm trong tam giác đều $ABC$ sao cho $\widehat{AMB} = 105^\circ$ và $MP \parallel AB$, $MQ \parallel BC$, $MR \parallel CA$. Chứng minh hệ thức

$$\frac{QR}{PR + PQ} = \frac{PQ - PR}{QR - PR\sqrt{2}}.$$

**Bài 4.** Cho tam giác đều $ABC$, $M$ là một điểm nằm trong tam giác.

a) Biết $AM = 1$, $BM = \sqrt{3}$ và $CM = 2$. Tính độ dài $AB$ và số đo các góc $\widehat{AMB}$, $\widehat{BMC}$.

b) Biết $AM = 1$, $BM = \sqrt{2}$ và $\widehat{AMB} = 135^\circ$. Tính độ dài $CM$ và số đo của góc $\widehat{BMC}$.

**Bài 5.** Cho $M$ là một điểm nằm trong tam giác đều $ABC$ và $D, E, F$ theo thứ tự là hình chiếu của $M$ trên các cạnh $BC, CA, AB$. Đặt $AM : BM : CM = a : b : c$. Biết rằng $a^2 = b^2 + c^2$. Tính số đo của góc $\widehat{EDF}$.

**Bài 6.** Cho $M$ là một điểm nằm trong tam giác đều $ABC$ và $D, E, F$ theo thứ tự là hình chiếu của $M$ trên các cạnh $BC, CA, AB$. Các điểm $P, Q, R$ theo thứ tự nằm trên các cạnh $BC, CA, AB$ sao cho $MP \parallel AB$, $MQ \parallel BC$, $MR \parallel CA$. Kí hiệu $S, S_1, S_2$ theo thứ tự là diện tích tam giác $ABC, PQR, DEF$.

a) Chứng minh rằng $\dfrac{S_2}{S_1}$ là hằng số;

b) Tìm tập hợp điểm $M$, biết rằng $S_2 = \dfrac{15}{64}S$.

**Bài 7.** Cho hai đường thẳng $d$ và $d'$ cắt nhau tại $O$. $E$ và $F$ theo thứ tự chạy trên các đường thẳng $d$ và $d'$ sao cho $EF = a$ cho trước. Các đường thẳng vuông góc với $d$ tại $E$ và vuông góc với $d'$ tại $F$ cắt nhau tại $M$. Tìm tập hợp các điểm $M$.
