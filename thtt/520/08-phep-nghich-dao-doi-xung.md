---
layout: thtt_article
title: "Phép nghịch đảo đối xứng"
slug: "08-phep-nghich-dao-doi-xung"
section: "Bạn đọc tìm tòi"
author: "Lê Anh Dũng (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)"
issue: 520
month: 10
year: 2020
magazine_pages: "36–42"
pages: "36–42"
lang: vi
permalink: /thtt/520/08-phep-nghich-dao-doi-xung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Phép nghịch đảo đối xứng là hợp thành của phép nghịch đảo và phép đối xứng. Nó là một công cụ mạnh để giải quyết các bài toán về đường tròn, đặc biệt có yếu tố phân giác hoặc đối xứng qua phân giác. Thông thường ta xét phép nghịch đảo đối xứng $\omega$ sau: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$ rồi sau đó đối xứng qua đường thẳng $d$ là phân giác trong góc $A$. Ta dễ dàng có các kết quả sau:

Qua phép nghịch đảo đối xứng $\omega$ tâm $A$ phương tích $AB \cdot AC$:

- i) Ảnh của $B$ là $C$, ảnh của $C$ là $B$;
- ii) Ảnh của $BC$ là đường tròn ngoại tiếp tam giác $ABC$.

Do tính chất của các đường thẳng chứa đường cao đỉnh $A$ và đường kính $AF$ đối xứng nhau qua đường phân giác đỉnh $A$ nên:

- iii) Ảnh của $F$ là $F'$.
- iv) Ảnh của $O$ là $O'$ đối xứng với $A$ qua $BC$.

Gọi $I, I_A, I_B, I_C$ lần lượt là tâm đường tròn nội tiếp, bàng tiếp góc $A, B, C$ của tam giác $ABC$. Do hai tam giác $AIB, ACI_A$ đồng dạng; hai tam giác $AI_CB$ và $ACI_B$ đồng dạng nên $AI \cdot AI_A = AB \cdot AC;\; AI_C \cdot AI_B = AB \cdot AC$. Vậy:

- v) Ảnh của $I$ là $I_A$.
- vi) Ảnh của $I_B$ là $I_C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig01-intro.svg' | relative_url }}" alt="Minh họa các tính chất cơ bản của phép nghịch đảo đối xứng">
</figure>

Ta phân tích các bài toán sau:

---

**Bài toán 1 (IMO 2010).** *Cho tam giác $ABC$ với $I$ là tâm đường tròn nội tiếp và $(O)$ là đường tròn ngoại tiếp. $AI$ cắt $(O)$ tại điểm thứ hai $D$. Gọi $E$ là điểm trên cung $\widehat{BDC}$, $F$ là điểm trên đoạn $BC$, sao cho $\widehat{BAF} = \widehat{CAE} < \dfrac{1}{2}\widehat{BAC}$. Gọi $G$ là trung điểm của $IF$, chứng minh rằng giao điểm của $2$ đường thẳng $EI$ và $DG$ nằm trên $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig02-b1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 (IMO 2010)">
</figure>

**Lời giải.** Xét phép biến hình $\omega$: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$, sau đó đối xứng qua đường phân giác trong góc $A$.

Gọi $I_A$ là tâm đường tròn bàng tiếp góc $A$, $L$ là giao điểm của $EI$ và $DG$. Ta đã biết $D$ là trung điểm của $II_A$ suy ra $GD \parallel FI_A$. $I_A$ là ảnh của $I$; $E$ là ảnh của $F$ qua phép biến hình $\omega$. Suy ra:
$$\widehat{IDG} = \widehat{AI_AF} = \widehat{AEI}.$$
Từ đó $A, E, D, L$ cùng thuộc một đường tròn.

---

**Bài toán 2 (Đức TST 2015).** *Cho tam giác nhọn $ABC, \; AB > AC$. Gọi $D, E$ lần lượt là trung điểm của $AB, AC$. Đường tròn ngoại tiếp tam giác $ADE$ cắt đường tròn ngoại tiếp tam giác $BCE$ tại điểm thứ hai $P$. Đường tròn ngoại tiếp tam giác $ADE$ cắt đường tròn ngoại tiếp tam giác $BCD$ tại điểm thứ hai $Q$. Chứng minh rằng $AP = AQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig03-b2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 (Đức TST 2015) trước và sau nghịch đảo">
</figure>

**Lời giải.** Xét phép biến hình $\omega$: thực hiện phép nghịch đảo tâm $A$, phương tích $AE \cdot AD$, rồi sau đó lấy đối xứng qua đường phân giác trong góc $A$. Kí hiệu $X'$ là ảnh của $X$ qua phép này.

Qua phép này ta được: ảnh của $E$ là $D$; ảnh của $D$ là $E$; ảnh của $B$ là điểm $B'$ là trung điểm của $AE$ (do $AB = 2AD$ và $E$ là ảnh của $D$); ảnh của $C$ là điểm $C'$ là trung điểm của $AD$ (do $AC = 2AE$ và $D$ là ảnh của $E$).

Ảnh của $(AED)$ là $ED$; ảnh của $(BCD)$ là $(B'C'E)$; ảnh của $(BCE)$ là $(B'C'D)$. Do đó, $P'$ là giao điểm thứ hai của $(B'C'D)$ và $ED$; $Q'$ là giao điểm thứ hai của $(B'C'E)$ và $ED$. Ta chỉ cần chứng minh $AP' = AQ'$.

Do $B'C'DP'$; $B'C'Q'E$ là các hình thang nội tiếp đường tròn nên chúng là các hình thang cân. Do đó, $B'E = C'Q'; \; P'Q' = C'D$ và $\widehat{P'B'E} = \widehat{Q'C'D}$ (do tính đối xứng qua trục). Suy ra $\triangle P'B'A = \triangle AC'Q'$, do đó $AP' = AQ'$.

---

**Bài toán 3 (IMO Shortlist 2013 G4).** *Cho tam giác $ABC$ có $AC > AB$. Gọi $P, Q$ là hai điểm khác nhau trên đường thẳng $AC$ sao cho $\widehat{PBA} = \widehat{QBA} = \widehat{ACB}$ và $A$ nằm giữa $P$ và $C$. Giả sử tồn tại một điểm $D$ nằm trên đoạn $QB$ sao cho $PD = PB$. Tia $AD$ cắt đường tròn ngoại tiếp tam giác $ABC$ tại điểm thứ hai $R$. Chứng minh rằng $QB = QR$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig04-b3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 (IMO Shortlist 2013 G4)">
</figure>

**Lời giải.** Xét phép biến hình $\omega$ sau: thực hiện phép nghịch đảo tâm $B$, phương tích $BA \cdot BC$, sau đó đối xứng qua đường phân giác trong góc $B$. Kí hiệu $X'$ nói chung là ảnh của $X$ qua phép biến hình này.

Qua $\omega$ thì $A$ biến thành $C$, $C$ thành $A$ và $AC$ biến thành $(ABC)$ nên $P'$ thuộc $(ABC)$; $R'$ thuộc $AC$; $D'$ thuộc $BQ'$.

Bài toán tương đương với bài toán: $R$ là giao điểm của đường tròn tâm $Q$ bán kính $QB$ và đường tròn $(ABC)$. Chứng minh $A, D, R$ thẳng hàng.

Ta có $\widehat{P'BC} = \widehat{PBA} = \widehat{ACB}$ nên $BP' \parallel AC$. Suy ra $ABP'C$ là hình thang cân.

$\widehat{Q'BC} = \widehat{QBA} = \widehat{ACB}$ nên $ABCQ'$ là hình thang cân.

- $D$ nằm trên đường tròn tâm $P$ bán kính $PB$ nên $D'$ nằm trên trung trực của $BP'$. Suy ra $OD'$ là trung trực của $AB$.
- $R$ nằm trên đường tròn tâm $Q$ bán kính $QB$ nên $R'$ nằm trên trung trực của $BQ'$. Suy ra $OR'$ là trung trực của $BQ'$.

Do $AQ'CB$ nhận trung trực của $BC$ làm trục đối xứng nên $D', R'$ đối xứng nhau qua trung trực này. Suy ra $BCD'R'$ là hình thang cân, nên $BCD'R'$ nội tiếp được. Do đó $A, D, R$ thẳng hàng.

---

**Bài toán 4 (TSTST 2015).** *Cho tam giác không đều $ABC$. Gọi $K_a, L_a, M_a$ lần lượt là chân đường phân giác trong, phân giác ngoài của $\widehat{BAC}$ và trung điểm của $BC$. Đường tròn ngoại tiếp tam giác $AK_aL_a$ cắt $AM_a$ tại điểm thứ hai $X_a$. Định nghĩa $X_b, X_c$ một cách tương tự. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $X_aX_bX_c$ nằm trên đường thẳng Euler của tam giác $ABC$.*

**Phân tích.** Gọi $H, G$ lần lượt là trực tâm, trọng tâm tam giác $ABC$, ta nhận thấy $\widehat{AX_aH} = 90^\circ$ hay $\widehat{HX_aG} = 90^\circ$. Tương tự cho $X_b, X_c$. Như vậy, nếu chứng minh được $\widehat{AX_aH} = 90^\circ$ thì tâm đường tròn ngoại tiếp tam giác $X_aX_bX_c$ là trung điểm của $GH$. Ta chứng minh $X_a$ thuộc đường tròn đường kính $AH$. Tức là đường tròn $(AEF)$ với $E, F$ là chân đường cao đỉnh $C, B$ của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig05-b4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 (TSTST 2015)">
</figure>

**Lời giải.** Ta thực hiện phép biến hình $T$ là hợp của phép nghịch đảo $N_A^{AB \cdot AC}$, sau đó đối xứng qua đường thẳng $AK_a$. Kí hiệu $X'$ là ảnh của $X$ qua phép biến hình này.

Khi đó, qua $T$ thì ảnh của $B$ là $C$; ảnh của $C$ là $B$; ảnh của $K_a \in BC$ là giao điểm của $AK_a$ và đường tròn $(ABC)$; ảnh của $L_a \in BC$ là điểm $L'_a$ là giao của $L_aA$ và đường tròn $(ABC)$ cũng là điểm chính giữa cung $\widehat{BAC}$.

Ảnh của $AM_a$ là đường đối trung $d$ của $AM_a$, nên $X'_a = d \cap K'_a L'_a$.

$F$ thuộc $AC$ và $\widehat{AFB} = 90^\circ$ nên $F'$ là điểm thuộc $AC$ mà $\widehat{F'BA} = 90^\circ$; tương tự, $E'$ là điểm thuộc $AB$ mà $\widehat{E'CA} = 90^\circ$. Dễ chứng minh $X'_a$ thuộc $E'F'$ và $X'_a$ là trung điểm của $E'F'$ nên ta có điều phải chứng minh.

---

**Bài toán 5 (VMO 2016 bài 6, ý a).** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ (với tâm $O$) có các góc ở đỉnh $B$ và $C$ đều nhọn. Lấy điểm $M$ trên cung $BC$ không chứa $A$ sao cho $AM$ không vuông góc với $BC$. $AM$ cắt trung trực của $BC$ tại $T$. Đường tròn ngoại tiếp tam giác $AOT$ cắt $(O)$ tại $N$ ($N$ khác $A$). Chứng minh rằng $\widehat{BAM} = \widehat{CAN}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig06-b5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5 (VMO 2016)">
</figure>

**Lời giải.** Chứng minh $\widehat{BAM} = \widehat{CAN}$ tức là ta đi chứng minh $AM$ biến thành $AN$ qua phép biến hình $\omega$ sau: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$ sau đó đối xứng qua $AD$. Kí hiệu $K'$ nói chung là ảnh của $K$ qua phép này.

$\omega$ thay đổi $B, C$ và biến $BC$ thành $(ABC)$. $O'$ là điểm đối xứng với $A$ qua $BC$.

$AM$ cắt $BC$ tại $S$. Theo tính chất về góc qua phép nghịch đảo, ta có:
$$(O'A, O'T') = -(AT, OT) = -(AT, AO').$$
Suy ra $O'T'$ đi qua $S$. Vậy $N$ là giao của $(AOT)$ và $(ABC)$ nên $N'$ là giao của $O'T'$ và $BC$. Suy ra $N' \equiv S \Rightarrow \widehat{BAM} = \widehat{CAN}$.

---

**Bài toán 6 (ELMO 2016).** *Cho tam giác $ABC$ với $AB \ne AC$. Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Đường phân giác trong góc $\widehat{BAC}$ cắt $DE, DF$ lần lượt tại $X, Y$. Gọi $S, T$ là các điểm khác nhau trên $BC$ sao cho $\widehat{XSY} = \widehat{XTY} = 90^\circ$. Gọi $\omega$ là đường tròn ngoại tiếp tam giác $AST$.*

*a) Chứng minh rằng $\omega$ tiếp xúc với đường tròn ngoại tiếp tam giác $ABC$.*

*b) Chứng minh rằng $\omega$ tiếp xúc với đường tròn nội tiếp tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig07-b6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 (ELMO 2016)">
</figure>

**Lời giải.**

a) Quan sát, ta thấy $CY, BX \perp AI$. Đây là cơ sở cho phép dựng ảnh qua phép nghịch đảo. Ta chứng minh điều này.

Do $\widehat{FDX} = \dfrac{1}{2}\widehat{FIE} = \widehat{FIA}$ nên $4$ điểm $F, I, X, D$ nằm trên đường tròn. Từ đó $5$ điểm $F, I, X, D, B$ nằm trên đường tròn đường kính $BI$. Suy ra $BX \perp AI$, tương tự $CY \perp AI$.

Ta thực hiện phép biến hình $f$ là hợp của phép nghịch đảo $N_A^{AB \cdot AC}$, sau đó đối xứng qua đường thẳng $AI$. Kí hiệu $K'$ là ảnh của $K$ qua phép biến hình này.

Khi đó, qua $f$ thì ảnh của $B$ là $C$; ảnh của $C$ là $B$. $X$ thuộc $AI$ và $\widehat{AXB} = 90^\circ$ nên $X'$ thuộc $AI$ và $\widehat{X'CA} = 90^\circ$. Tương tự thì $Y'$ thuộc $AI$ và $\widehat{Y'BA} = 90^\circ$.

$S', T'$ là giao điểm của đường tròn đường kính $X'Y'$ và $(ABC)$. Để chứng minh $\omega$ tiếp xúc với $(ABC)$ ta chỉ cần chứng minh $BC \parallel S'T'$. Để chứng minh điều này, ta chứng minh trung điểm của $X'Y'$ là điểm chính giữa cung $BC$ (vì khi đó $S'T' \perp OQ$).

Gọi $M = BY' \cap CX'$, $Q$ là giao điểm thứ hai của $AI$ và $(ABC)$. Dễ thấy $AM$ là đường kính của đường tròn $(O)$ nên $\widehat{AQM} = 90^\circ$, $\widehat{BMX'} = \widehat{BAC}; \; \widehat{Y'MQ} = \widehat{BAQ} = \dfrac{1}{2}\widehat{BAC} = \dfrac{1}{2}\widehat{Y'MX'}$. Suy ra tam giác $MX'Y'$ cân tại $M$ và $Q$ là trung điểm $X'Y'$.

b) Theo câu a thì $S'T' \parallel BC$ do đó $AI$ là phân giác của $\widehat{S'AT'}$, cũng là phân giác của góc $\widehat{SAT}$. Suy ra đường tròn $(SAT)$ đi qua trung điểm $J$ của $XY$.

Xét phép nghịch đảo $N_J^{JT^2}$, ảnh của $(SAT)$ là $ST$. Mà $ST$ tiếp xúc với $(I)$ nên ta chỉ cần chứng minh qua phép nghịch đảo này thì $(I)$ giữ nguyên. Điều này tương đương với việc chứng minh $(I)$ trực giao với $(XY)$ hay chứng minh $IX \cdot IY = r^2 = ID^2$. Ta chỉ cần chỉ ra hai tam giác $IXD, IDY$ đồng dạng. Điều này là rõ ràng vì $5$ điểm $B, F, I, X, D$ cùng thuộc đường tròn đường kính $BI$.

---

**Bài toán 7 (ELMO 2014).** *Cho tam giác nhọn $ABC$ có tâm đường tròn ngoại tiếp là $O$, trực tâm là $H$. Gọi $\omega_1, \omega_2$ lần lượt là đường tròn ngoại tiếp tam giác $BOC, BHC$. Giả sử đường tròn đường kính $AO$ cắt $\omega_1$ tại điểm thứ hai $M$, đường thẳng $AM$ cắt $\omega_1$ tại điểm thứ hai $X$. Tương tự, đường tròn đường kính $AH$ cắt $\omega_2$ tại điểm thứ hai $N$, đường thẳng $AN$ cắt $\omega_2$ tại điểm thứ hai $Y$. Chứng minh $MN \parallel XY$.*

**Phân tích.** Chứng minh $MN \parallel XY$, ta có thể dùng hợp của hai phép nghịch đảo tâm $A$ và phép đối xứng qua đường phân giác góc $A$ (biến $M$ thành $Y$ và $N$ thành $X$). Ta tìm hiểu cấu trúc của $M, X$; các đường tròn qua $M$ để tìm ảnh của $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig08-b7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7 (ELMO 2014)">
</figure>

**Lời giải.** Do $\widehat{AMO} = 90^\circ$ nên $MX$ là đường kính của $(OBC)$. Suy ra $\widehat{OCX} = \widehat{OBX} = 90^\circ$, do đó $X$ là giao điểm của hai tiếp tuyến với $(O)$ tại $B, C$. Vậy $AX$ là đường đối trung đỉnh $A$ của tam giác $ABC$.

Theo giả thiết $\widehat{HNY} = 90^\circ$ nên $HY$ là đường kính của $(BHC)$. Do đó $HC \perp CY$, suy ra $AB \parallel CY$. Tương tự, $BY \parallel AC$. Vậy $ABYC$ là hình bình hành và do đó $AY$ là đường trung tuyến của tam giác $ABC$. Mà do $AX$ là đường đối trung nên $AX$ và $AY$ đối xứng nhau qua đường phân giác góc $\widehat{BAC}$.

Đang cần chứng minh $M$ biến thành $Y$, mà $Y$ là giao của hai đường thẳng $CY \parallel AB$ và $BY \parallel AC$ nên $M$ là giao điểm của hai đường tròn $(AMB)$ tiếp xúc $AC$; $(ACM)$ tiếp xúc $AB$ và $C$ biến thành $B$. Điều này cho ta biết phép biến hình và phải chứng minh $(ABM)$ tiếp xúc $AC$; $(ACM)$ tiếp xúc $AB$. Lập luận tương tự, ta cũng phải chứng minh $(ANC)$ tiếp xúc với $BC$ và $(ANB)$ tiếp xúc với $BC$.

Ta có:
$$\widehat{MBA} = \widehat{ABC} - \widehat{MBC} = \widehat{ABC} - \widehat{MXC} = \widehat{ABC} - (180^\circ - \widehat{MAC} - 90^\circ - \widehat{OCA}) = \widehat{MAC} + \widehat{ABC} + \widehat{OCA} - 90^\circ = \widehat{MAC}.$$
Vậy $(ABM)$ tiếp xúc với $AC$. Tương tự đường tròn $(AMC)$ tiếp xúc với $AB$.

Ta có $\widehat{NAC} = \widehat{NHE} = \widehat{NCB}$ (do $AHNE, BHNC$ nội tiếp). Vậy $(ANC)$ tiếp xúc với $BC$. Tương tự $(ANB)$ tiếp xúc với $BC$.

Xét phép biến hình $\varphi$: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$ sau đó đối xứng qua đường phân giác $d$. Qua $\varphi$: $B$ biến thành $C$, $(ABM)$ tiếp xúc với $AC$ biến thành đường thẳng qua $C$ và song song với $AB$; $(ACM)$ tiếp xúc với $AB$ biến thành đường thẳng qua $B$ và song song với $AC$. Do đó $M$ biến thành $Y$.

Qua $\varphi$: $BC$ biến thành $(ABC)$; $(ANC)$ tiếp xúc với $BC$ biến thành đường thẳng qua $B$ và tiếp xúc với $(ABC)$; $(ANB)$ tiếp xúc với $BC$ biến thành đường thẳng qua $C$ và tiếp xúc với $(ABC)$. Suy ra $N$ biến thành $X$.

Vậy qua $\varphi$, thì $M$ biến thành $Y$, $N$ biến thành $X$ nên $AM \cdot AY = AN \cdot AX$ hay $\dfrac{AM}{AX} = \dfrac{AN}{AY}$. Suy ra $NM \parallel XY$.

---

**Bài toán 8 (Iran TST 2015 ngày 1).** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $I_B, M$ lần lượt là tâm đường tròn bàng tiếp góc $B$, điểm chính giữa cung $BC$ của $(O)$ (không chứa $A$). Đường thẳng $MI_B$ cắt $(O)$ tại điểm thứ hai $T$ khác $M$. Chứng minh rằng $TB \cdot TC = I_BT^2$.*

**Phân tích.** $TM$ là phân giác góc $\widehat{BTC}$, do đó chứng minh $TB \cdot TC = I_BT^2$ tương đương chứng minh $I_B$ biến thành chính nó qua phép biến hình $\omega$: thực hiện phép nghịch đảo tâm $T$, phương tích $TB \cdot TC$ sau đó đối xứng qua phân giác góc $\widehat{BTC}$. Tức là chứng minh đường tròn $(BCI_B)$ cố định qua phép biến hình $\omega$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig09-b8.svg' | relative_url }}" alt="Hình vẽ Bài toán 8 (Iran TST 2015)">
</figure>

**Lời giải.** Ta xét cấu trúc của đường tròn $(BCI_B)$. Như đã biết thì $B, C, I_B, I_C$ nằm trên đường tròn đường kính $I_CI_B$ tâm $N$ là điểm chính giữa cung $BC$ chứa $A$.

Qua $\omega$ thì $B, C$ thay đổi cho nhau, đường thẳng $TN$ biến thành chính nó; đường tròn tâm $N$ đi qua $B, C$ biến thành đường tròn tâm thuộc $TN$ và đi qua $B, C$. Đường tròn này cũng có tâm $N$. Vậy đường tròn $(BCI_B)$ cố định qua $\omega$. Suy ra $TB \cdot TC = I_BT^2$.

---

**Bài toán 9 (IMO Shortlist 2012 G4).** *Cho tam giác $ABC$ có $AB \ne AC$ và tâm đường tròn ngoại tiếp tam giác là $O$. Đường phân giác góc $\widehat{BAC}$ cắt $BC$ tại $D$. Gọi $E$ là điểm đối xứng của $D$ qua trung điểm $M$ của $BC$. Đường thẳng qua $D$ vuông góc $BC$ cắt $AO$ tại $X$; đường thẳng qua $E$ và vuông góc $BC$ cắt $AD$ tại $Y$. Chứng minh rằng tứ giác $BXCY$ nội tiếp.*

**Phân tích.** Đường tròn $(BCX)$ cắt đoạn $AD$ tại $N$, ta cần chứng minh $Y$ thuộc $(BNXC)$ hay chứng minh $DN \cdot DY = DB \cdot DC = DA \cdot DG$ ($G$ là giao điểm của $AD$ với $(O)$, $G \ne A$). Mà $DG = \dfrac{1}{2}DY$ (do $MG \parallel EY$) nên ta chứng minh $AN = \dfrac{1}{2}AD$. Vậy ta sẽ chứng minh: trung điểm $N$ của $AD$, $B, C, X$ cùng thuộc đường tròn. Xét phép biến hình $\omega$: thực hiện phép nghịch đảo tâm $A$, phương tích $AB \cdot AC$ sau đó đối xứng qua $AD$ là phù hợp. Kí hiệu $K'$ là ảnh của $K$ qua phép này.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art08-fig10-b9.svg' | relative_url }}" alt="Hình vẽ Bài toán 9 (IMO Shortlist 2012 G4)">
</figure>

**Lời giải.** Qua $\omega$, ảnh của $B$ là $C$; ảnh của $D$ là $G$, do đó ảnh của trung điểm $N$ của $AD$ là $N'$ đối xứng với $A$ qua $G$. Ảnh của $AO$ là đường cao đỉnh $A$. Ảnh của $X$ là điểm nào? Ta không thể sử dụng $XD$ vuông góc $BC$ để dựng ảnh, nên ta dùng góc với tâm và một điểm biết ảnh rồi. Quan sát thì rõ ràng tam giác $AXD$ cân tại $X$: $\widehat{XDA} = \widehat{HAD}$ (so le trong) $= \widehat{DAX}$ (do $AO, AH$ đối xứng nhau qua phân giác góc $A$). Do đó $\widehat{ANX} = 90^\circ$, suy ra $\widehat{AX'N'} = 90^\circ$.

Cấu trúc của $BX'N'C$ bây giờ là hình thang, để chứng minh nó nội tiếp ta chỉ cần chứng minh nó cân. Do tam giác $GX'N'$ cân tại $G$ (do $G$ là trung điểm $AN'$) nên $MG$ là trung trực của $X'N'$ và $BC$. Vậy $BX'N'C$ là hình thang cân nên nó nội tiếp được.

---

## Bài tập tự luyện

**Bài 1 (USA TST 2016).** Cho tam giác $ABC$ không đều, nội tiếp đường tròn $(O)$. Đường tròn nội tiếp tam giác $ABC$, tiếp xúc với $BC$ tại $D$. Đường phân giác trong góc $A$ cắt $BC$ và $(O)$ lần lượt tại $E, F$. Đường tròn ngoại tiếp tam giác $DEF$ cắt đường tròn bàng tiếp góc $A$ lần lượt tại $S_1, S_2$ và cắt $(O)$ tại $T$ khác $F$. Chứng minh rằng $AT$ đi qua $S_1$ hoặc $S_2$.

**Bài 2 (IMO Shortlist 2014 G7).** Cho tam giác $ABC$ nội tiếp đường tròn $(T)$ và ngoại tiếp đường tròn tâm $I$. Một đường thẳng qua $I$ và vuông góc với $CI$ cắt đoạn $BC$ và cung $BC$ (không chứa $A$) của $(T)$ lần lượt tại $U, V$. Đường thẳng qua $U$ và song song với $AI$ cắt $AV$ tại $X$, và đường thẳng qua $V$ và song song với $AI$ cắt $AB$ tại $Y$. Gọi $W, Z$ lần lượt là trung điểm của $AX, BC$. Chứng minh rằng nếu $I, X, Y$ thẳng hàng thì $I, W$ và $Z$ cũng thẳng hàng.

**Bài 3 (Iran 2014 vòng 2).** Điểm $D$ di động trên cạnh $BC$ của tam giác $ABC$. Gọi $I, I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABC, ABD, ACD$. Gọi $M, N$ (khác $A$) lần lượt là giao điểm của đường tròn ngoại tiếp tam giác $(ABC)$ và các đường tròn ngoại tiếp tam giác $IAI_1, IAI_2$. Chứng minh rằng, khi $D$ thay đổi thì $MN$ luôn đi qua một điểm cố định.

**Bài 4 (TST Việt Nam 2016).** Cho tam giác nhọn $ABC$ có $\widehat{ACB} < \widehat{ABC} < \widehat{ACB} + \dfrac{\widehat{BAC}}{2}$. Lấy $D$ thuộc cạnh $BC$ sao cho $\widehat{ADC} = \widehat{ACB} + \dfrac{1}{2}\widehat{BAC}$. Trên phân giác ngoài của $\widehat{BAC}$ và trên tia $AC$ lần lượt lấy các điểm $K$ và $M$ sao cho $KB = KD = KM$, trên phân giác ngoài của $\widehat{BAC}$ và trên tia $AB$ lần lượt lấy các điểm $L$ và $N$ sao cho $LC = LD = LN$. Đường tròn đi qua $M, N$ và trung điểm $I$ của $BC$ cắt $BC$ tại $P \; (P \ne I)$. Chứng minh rằng $BM, CN, AP$ đồng quy.

**Bài 5 (TST Việt Nam 2016 bài 3, ý a).** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có $B, C$ cố định, $A$ chuyển động trên cung $BC$ của $(O)$. Các phân giác $AD, BE, CF$ giao nhau tại $I$. Đường tròn qua $D$ tiếp xúc với $OA$ tại $A$ cắt $(O)$ tại $G$. $GE, GF$ giao $(O)$ lần thứ hai tại $M, N$. $BM$ cắt $CN$ tại $H$. Chứng minh $AH$ luôn đi qua một điểm cố định.

**Bài 6 (USA MO 2016).** Cho tam giác nhọn $ABC$. Gọi $I_B, I_C, O$ lần lượt là tâm đường tròn bàng tiếp góc $B, C$ và tâm đường tròn ngoại tiếp tam giác $ABC$. Gọi $E, Y$ lần lượt là chân đường cao, chân đường phân giác trong đỉnh $B$ của tam giác $ABC$. Gọi $F, X$ lần lượt là chân đường cao, chân đường phân giác trong đỉnh $C$ của tam giác $ABC$. Đường thẳng $I_BF$ cắt đường thẳng $I_CE$ tại $P$. Chứng minh $OP \perp XY$.
