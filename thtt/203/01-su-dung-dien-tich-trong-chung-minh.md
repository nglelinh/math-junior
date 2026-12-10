---
layout: thtt_article
title: "Sử dụng diện tích trong chứng minh"
slug: "01-su-dung-dien-tich-trong-chung-minh"
section: "Dành cho các bạn Trung học cơ sở"
author: "Thái Viết Thảo"
issue: 203
month: 5
year: 1994
magazine_pages: "1–2, 16"
lang: vi
permalink: /thtt/203/01-su-dung-dien-tich-trong-chung-minh/
---

Những bài toán xét dưới đây có thể giải được bằng nhiều cách khác. Ở đây chúng ta bàn đến cách sử dụng các công thức diện tích. Vận dụng nó như một công cụ khác, nhằm làm phong phú cách nhìn, suy luận, và do đó làm cho quá trình giải toán hứng thú, không gò bó.

Ta dựa vào các khẳng định đã biết:

1. Một đa giác chia thành các đa giác không giao nhau thì diện tích đa giác ban đầu bằng tổng diện tích các đa giác được chia ra.
2. Hai tam giác đồng dạng thì tỉ số diện tích bằng bình phương tỉ số đồng dạng.
3. Hai tam giác có chung đáy thì tỉ số diện tích bằng tỉ số $2$ đường cao.
4. Hai tam giác có chung đường cao (đường cao bằng nhau) thì tỉ số diện tích bằng tỉ số hai đáy.

Dưới đây sẽ trình bày một số ứng dụng công thức diện tích vào các vấn đề:

## a) Tỉ số độ dài các đoạn thẳng có thể tính theo tỉ số các diện tích

### Bài toán 1

Trên các cạnh $AC$ và $AB$ của $\triangle ABC$ lấy các điểm $B_1, C_1$ tương ứng. Gọi $O$ là giao điểm của $BB_1$ và $CC_1$. Hãy tính $\dfrac{OB}{OB_1}$ nếu $\dfrac{BC_1}{AC_1} = \alpha$ và $\dfrac{CB_1}{AB_1} = \beta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-01-bt1.svg' | relative_url }}" alt="Hình Bài toán 1: Tam giác ABC với B1 trên AC, C1 trên AB và O là giao điểm của BB1, CC1">
  <figcaption>Hình 1 (Bài toán 1)</figcaption>
</figure>

**Giải.** Ta có $\dfrac{BO}{OB_1} = \dfrac{S_{\triangle BOC}}{S_{\triangle B_1OC}}$.

Xét hai tỉ số: $\dfrac{S_{\triangle AOC}}{S_{\triangle B_1OC}}$ và $\dfrac{S_{\triangle BOC}}{S_{\triangle AOC}}$.

Rõ ràng rằng:

$$\frac{S_{\triangle AOC}}{S_{\triangle B_1OC}} = \frac{AC}{B_1C} = \frac{AB_1 + B_1C}{B_1C} = 1 + \frac{AB_1}{B_1C} = 1 + \frac{1}{\beta}.$$

Vì $\triangle BOC$ và $\triangle AOC$ có $OC$ chung nên tỉ số diện tích bằng tỉ số đường cao hạ tới $OC$, tỉ số đó bằng $\dfrac{BC_1}{AC_1}$; vì vậy $\dfrac{S_{\triangle BOC}}{S_{\triangle AOC}} = \dfrac{BC_1}{AC_1}$. Suy ra:

$$\frac{BO}{B_1O} = \frac{S_{\triangle BOC}}{S_{\triangle B_1OC}} = \frac{S_{\triangle BOC}}{S_{\triangle AOC}} \cdot \frac{S_{\triangle AOC}}{S_{\triangle B_1OC}} = \alpha\left(1 + \frac{1}{\beta}\right).$$

### Bài toán 2 (Định lí Xêva)

Trên các cạnh $AB, BC, CA$ của $\triangle ABC$ lấy các điểm $C_1, A_1, B_1$ tương ứng. Chứng tỏ rằng $AA_1, BB_1, CC_1$ đồng quy khi và chỉ khi

$$\frac{AB_1}{B_1C} \cdot \frac{CA_1}{A_1B} \cdot \frac{BC_1}{C_1A} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-01-bt2.svg' | relative_url }}" alt="Hình Bài toán 2: Định lí Xêva trong tam giác ABC">
  <figcaption>Hình 2 (Bài toán 2 — Định lí Xêva)</figcaption>
</figure>

**Giải.** Giả sử các đường thẳng $AA_1, BB_1, CC_1$ đồng quy tại $O$. Áp dụng các tỉ số diện tích ta nhận được:

$$\frac{CA_1}{A_1B} = \frac{S_{\triangle ACO}}{S_{\triangle ABO}}, \qquad \frac{BC_1}{C_1A} = \frac{S_{\triangle BCO}}{S_{\triangle ACO}}, \qquad \frac{AB_1}{CB_1} = \frac{S_{\triangle ABO}}{S_{\triangle BCO}}.$$

Nhân $3$ đẳng thức lại với nhau ta có:

$$\frac{AB_1}{B_1C} \cdot \frac{CA_1}{A_1B} \cdot \frac{BC_1}{C_1A} = 1.$$

Ta chứng minh điều kiện đủ: nếu $\dfrac{AB_1}{B_1C} \cdot \dfrac{CA_1}{A_1B} \cdot \dfrac{BC_1}{C_1A} = 1$.

Giả sử $O$ là giao của $AA_1$ và $BB_1$. Ta kí hiệu $C_1'$ là giao của $OC$ và $AB$, thế thì từ điều kiện cần ta có:

$$\frac{AB_1}{B_1C} \cdot \frac{CA_1}{A_1B} \cdot \frac{BC_1'}{C_1'A} = 1 = \frac{AB_1}{B_1C} \cdot \frac{CA_1}{A_1B} \cdot \frac{BC_1}{C_1A},$$

do đó $\dfrac{BC_1'}{C_1'A} = \dfrac{BC_1}{C_1A}$. Vì $C_1$ và $C_1'$ là $2$ điểm chia trong $AB$ theo cùng $1$ tỉ số, vì vậy $C_1$ và $C_1'$ trùng nhau. Tức là $AA_1, BB_1, CC_1$ đồng quy. Định lí Xêva vẫn đúng khi $A_1, B_1, C_1$ nằm ngoài các cạnh của $\triangle ABC$.

### Bài toán 3

Cho $\triangle ABC$, $BD$ là phân giác trong của góc $B$, hãy chứng minh:

$$BD = \frac{2ac}{a + c} \cdot \cos\frac{B}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-01-bt3.svg' | relative_url }}" alt="Hình Bài toán 3: Tam giác ABC với đường phân giác trong BD">
  <figcaption>Hình 3 (Bài toán 3)</figcaption>
</figure>

**Giải.** Ta có:

$$\frac{S_{\triangle BAD}}{S_{\triangle BAC}} = \frac{\dfrac{1}{2} AB \cdot BD \cdot \sin\dfrac{B}{2}}{\dfrac{1}{2} AB \cdot BC \cdot \sin B} = \frac{BD}{2BC \cdot \cos\dfrac{B}{2}}.$$

Mặt khác:

$$\frac{S_{\triangle ABD}}{S_{\triangle ABC}} = \frac{AD}{AC} = \frac{c}{a + c} \implies \frac{BD}{2a \cdot \cos\dfrac{B}{2}} = \frac{c}{a + c} \implies BD = \frac{2ac}{a + c} \cdot \cos\frac{B}{2} \quad (\text{đpcm}).$$

## b) Sử dụng tốt mối liên hệ giữa tỉ số diện tích với tỉ số các đường cao, bán kính đường tròn nội tiếp, ngoại tiếp... của tam giác, đa giác

### Bài toán 4

Cho $1$ đa giác lồi ngoại tiếp $1$ đường tròn bán kính $r$. Ta chia đa giác đó thành các tam giác không giao nhau. Chứng minh rằng tổng các bán kính đường tròn nội tiếp trong các tam giác đó lớn hơn $r$.

**Giải.** Kí hiệu các bán kính đường tròn nội tiếp trong các tam giác đó là $r_1, r_2, \ldots, r_n$. Chu vi của chúng là $p_1, p_2, \ldots, p_n$ và $S_1, S_2, \ldots, S_n$ là diện tích của chúng. Gọi chu vi đa giác đầu là $p$ và diện tích là $S$. Ta luôn có $p_i < p\;\forall i = \overline{1, n}$, suy ra:

$$r_1 + r_2 + \ldots + r_n = \frac{2S_1}{p_1} + \frac{2S_2}{p_2} + \ldots + \frac{2S_n}{p_n} > \frac{2S_1}{p} + \frac{2S_2}{p} + \ldots + \frac{2S_n}{p} = \frac{2S}{p} = r \quad (\text{đpcm}).$$

### Bài toán 5 (Bất đẳng thức Ecđôsơ)

Trong tam giác $ABC$ ta lấy $1$ điểm $M$, kí hiệu các khoảng cách từ $M$ tới các đỉnh của tam giác là $R_a, R_b, R_c$, còn khoảng cách tới các cạnh $BC, CA$ và $AB$ là $d_a, d_b, d_c$.

a) Chứng minh rằng: $a \cdot R_a \ge c \cdot d_c + b \cdot d_b$.

b) $R_a + R_b + R_c \ge 2(d_a + d_b + d_c)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-01-bt5.svg' | relative_url }}" alt="Hình Bài toán 5: Bất đẳng thức Ecđôsơ với đường vuông góc BK và CL xuống MA">
  <figcaption>Hình 4 (Bài toán 5)</figcaption>
</figure>

**Giải.** a) Hạ từ $B$ và $C$ các đường vuông góc $BK$ và $CL$ trên đường thẳng $MA$ (hình trên). Kí hiệu $a_1 = BK,\; a_2 = CL$. Rõ ràng $a_1 + a_2 \le a$, suy ra:

$$\frac{1}{2} a \cdot R_a \ge \frac{1}{2} a_1 \cdot R_a + \frac{1}{2} a_2 \cdot R_a = S_{\triangle ABM} + S_{\triangle ACM} = \frac{1}{2} b \cdot d_b + \frac{1}{2} c \cdot d_c.$$

Bất đẳng thức đúng nếu $M$ thuộc miền trong góc $BAC$, không đúng khi $M$ ở ngoài.

b) Biến đổi bất đẳng thức câu a), và bằng việc lấy đối xứng của $M$ qua phân giác góc $A$ ta có:

$$R_a \ge \frac{c}{a} \cdot d_b + \frac{b}{a} \cdot d_c.$$

Tương tự:

$$R_b \ge \frac{c}{b} \cdot d_a + \frac{a}{b} \cdot d_c, \qquad R_c \ge \frac{b}{c} \cdot d_a + \frac{a}{c} \cdot d_b.$$

Từ đó suy ra:

$$R_a + R_b + R_c \ge \left(\frac{b}{c} + \frac{c}{b}\right) d_a + \left(\frac{c}{a} + \frac{a}{c}\right) d_b + \left(\frac{b}{a} + \frac{a}{b}\right) d_c \ge 2(d_a + d_b + d_c)$$

(sử dụng bất đẳng thức $\dfrac{x}{y} + \dfrac{y}{x} \ge 2\;\forall x, y > 0$).

### Bài toán 6 (Vô địch toán quốc tế lần thứ 25, 1984)

Giả sử $ABCD$ là $1$ tứ giác lồi sao cho đường thẳng $CD$ tiếp xúc với đường tròn đường kính $AB$. Chứng minh rằng điều kiện cần và đủ để đường thẳng $AB$ tiếp xúc với đường tròn đường kính $CD$ là các đường thẳng $BC$ và $AD$ song song với nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-01-bt6.svg' | relative_url }}" alt="Hình Bài toán 6 (IMO 1984): Tứ giác lồi ABCD với trung điểm M, N và hình chiếu M1, N1">
  <figcaption>Hình 5 (Bài toán 6)</figcaption>
</figure>

**Giải.** Gọi $M$ là trung điểm của $AB$, $N$ là trung điểm của $CD$, $M_1$ là hình chiếu của $M$ trên $CD$, $N_1$ là hình chiếu của $N$ trên $AB$.

Từ giả thiết ta có $MM_1 = \dfrac{AB}{2}$. Ta lại có:

$$S_{\triangle NAM} = S_{\triangle NBM} = \frac{1}{2} \cdot \frac{AB}{2} \cdot NN_1 = \frac{AB \cdot NN_1}{4},$$

$$S_{\triangle MCN} = S_{\triangle MND} = \frac{1}{2} MM_1 \cdot \frac{CD}{2} = \frac{AB \cdot CD}{8}.$$

Như vậy:

$$\begin{aligned}
AD \parallel BC &\iff BC \parallel MN \text{ và } AD \parallel MN \\
&\iff S_{\triangle BMN} = S_{\triangle CMN} \text{ và } S_{\triangle AMN} = S_{\triangle DMN} \\
&\iff \frac{AB \cdot NN_1}{4} = \frac{AB \cdot CD}{8} \\
&\iff NN_1 = \frac{CD}{2}
\end{aligned}$$

$\iff$ Đường tròn đường kính $CD$ có điểm chung duy nhất với $AB$ tại $N_1$. Điều phải chứng minh.

### Bài toán 7

Cho điểm $M$ trong $\triangle ABC$. Qua $M$ vẽ các đường thẳng $AM, BM, CM$ cắt các cạnh tam giác tương ứng tại các điểm $A_1, B_1, C_1$. Chứng minh rằng:

a) $\dfrac{AM}{A_1M} + \dfrac{BM}{B_1M} + \dfrac{CM}{C_1M} \ge 6$;

b) $\dfrac{AM}{A_1M} \cdot \dfrac{BM}{B_1M} \cdot \dfrac{CM}{C_1M} \ge 8$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-01-bt7.svg' | relative_url }}" alt="Hình Bài toán 7: Tam giác ABC với điểm M bên trong và các đường đồng quy AA1, BB1, CC1">
  <figcaption>Hình 6 (Bài toán 7)</figcaption>
</figure>

**Giải.** Kí hiệu $S_1 = S_{\triangle MBC}$, $S_2 = S_{\triangle MAC}$, $S_3 = S_{\triangle MAB}$. Ta có:

$$\frac{AA_1}{A_1M} = \frac{S_{\triangle ABC}}{S_{\triangle MBC}} = \frac{S_1 + S_2 + S_3}{S_1} \implies \frac{AA_1 - MA_1}{MA_1} = \frac{S_2 + S_3}{S_1} \implies \frac{MA}{MA_1} = \frac{S_2}{S_1} + \frac{S_3}{S_1}.$$

Tương tự ta có:

$$\frac{MB}{MB_1} = \frac{S_3 + S_1}{S_2} = \frac{S_3}{S_2} + \frac{S_1}{S_2}, \qquad \frac{MC}{MC_1} = \frac{S_1}{S_3} + \frac{S_2}{S_3}.$$

a) Suy ra:

$$\frac{MA}{MA_1} + \frac{MB}{MB_1} + \frac{MC}{MC_1} = \left(\frac{S_1}{S_2} + \frac{S_2}{S_1}\right) + \left(\frac{S_2}{S_3} + \frac{S_3}{S_2}\right) + \left(\frac{S_1}{S_3} + \frac{S_3}{S_1}\right) \ge 2 + 2 + 2 = 6.$$

Dấu $=$ xảy ra khi $S_1 = S_2 = S_3$.

b) Nhân theo từng vế $3$ bất đẳng thức trên ta được:

$$\frac{AM}{A_1M} \cdot \frac{BM}{B_1M} \cdot \frac{CM}{C_1M} = \frac{(S_2 + S_3)(S_3 + S_1)(S_1 + S_2)}{S_1 \cdot S_2 \cdot S_3}.$$

Vì $(a + b)^2 \ge 4ab$, suy ra:

$$\left(\frac{AM}{A_1M}\right)^2 \cdot \left(\frac{BM}{B_1M}\right)^2 \cdot \left(\frac{CM}{C_1M}\right)^2 \ge \frac{4S_2S_3 \cdot 4S_3S_1 \cdot 4S_1S_2}{S_1^2 S_2^2 S_3^2} = 64 \implies \frac{AM}{A_1M} \cdot \frac{BM}{B_1M} \cdot \frac{CM}{C_1M} \ge 8.$$

Dấu "$=$" xảy ra khi $M$ là trọng tâm $\triangle ABC$.

## Bài tập tự luyện

Bằng phương pháp trình bày trên, các bạn có thể giải các bài tập sau:

1. Cho tam giác đều $ABC$, điểm $O$ ở trong tam giác. Gọi $A', B', C'$ là các hình chiếu của $O$ trên các đường cao $AA_1, BB_1$ và $CC_1$. Chứng minh rằng $AA' + BB' + CC'$ không đổi.
2. Trên cạnh $AC$ của $\triangle ABC$ ta lấy điểm $D$. Chứng tỏ rằng tổng các bán kính đường tròn nội tiếp các tam giác $ABD$ và $BCD$ lớn hơn bán kính vòng tròn nội tiếp $\triangle ABC$.
3. Qua điểm $M$ nằm trong hình bình hành $ABCD$ ta vẽ các đường thẳng $PR$ và $QS$ song song với các cạnh $BC$ và $AB$ (các điểm $P, Q, R, S$ nằm trên $AB, BC, CD, DA$). Chứng tỏ rằng các đường thẳng $BS, PD$ và $MC$ đồng quy.
4. Cho tam giác cân $ABC$ ($AB = AC$). Gọi $A_1, B_1, C_1$ là chân các đường phân giác tương ứng đỉnh $A, B, C$. Kí hiệu $S_1 = S_{\triangle A_1B_1C_1}$, $S = S_{\triangle ABC}$, $k = \dfrac{BC}{AC}$. Hãy chứng minh:

$$\frac{S}{S_1} = \left(\sqrt{k} + \frac{1}{\sqrt{k}}\right)^2.$$
