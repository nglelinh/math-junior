---
layout: thtt_article
title: "Khai thác mô hình về cặp tam giác thấu xạ ở dạng đặc biệt"
slug: "10-khai-thac-mo-hinh-cap-tam-giac-thau-xa"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Thành (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long) & Trương Thị Thúy Vân (GV ĐHSP Kỹ thuật Vĩnh Long)"
issue: 529
month: 7
year: 2021
magazine_pages: "37–42"
pages: "37–42"
lang: vi
permalink: /thtt/529/10-khai-thac-mo-hinh-cap-tam-giac-thau-xa/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Như chúng ta đã biết, hai tam giác $ABC$ và $A_1 B_1 C_1$ được gọi là *thấu xạ* nếu các đường thẳng $AA_1,\ BB_1$ và $CC_1$ đồng quy tại một điểm. Điểm đồng quy đó được gọi là *tâm thấu xạ* của hai tam giác. Trong bài viết này, các tác giả xin gửi đến bạn đọc một hướng tiếp cận đặc biệt của mô hình trên: xét cặp tam giác thấu xạ có các cạnh tương ứng song song.

## Bài 1

*Cho tam giác $ABC$ có đường tròn ngoại tiếp là $(O)$. Đường tròn $(I)$ nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ tương ứng tại $D, E$ và $F$. Các đường thẳng $IA, IB, IC$ cắt các cạnh $FE, FD, DE$ lần lượt tại $M, N, P$. Gọi $K$ là tâm của đường tròn ngoại tiếp tam giác $MNP$. Chứng minh rằng $3$ điểm $K, I, O$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-10-1.svg' | relative_url }}" alt="Hình vẽ Bài 1: Đường thẳng K, I, O trong tam giác ABC">
</figure>

**Lời giải.** Gọi $r$ là bán kính của đường tròn $(I)$. Ta có:
$$IE^2 = IF^2 = ID^2 = IM\cdot IA = IN\cdot IB = IP\cdot IC = r^2.$$
Xét phép nghịch đảo cực $I$, phương tích $r^2$ biến $M \leftrightarrow A,\ N \leftrightarrow B,\ P \leftrightarrow C$. Từ đó nó biến đường tròn $(K)$ thành đường tròn $(O)$. Suy ra $3$ điểm $K, I, O$ thẳng hàng.

*Nhận xét 1.* Ta thấy $M, N, P$ lần lượt là trung điểm các cạnh $FE, FD, DE$ nên tam giác $MNP$ và tam giác $DEF$ có các cạnh tương ứng song song và các đường thẳng $DM, EN, FP$ đồng quy tại tâm thấu xạ $G$ (cũng là trọng tâm tam giác $DEF$). Từ đó suy ra các điểm $K, G, I, O$ thẳng hàng, hay $OI$ là đường thẳng Euler của tam giác $DEF$.

## Bài 2 (USA TST 2017)

*Cho tam giác $ABC$ nhọn không cân nội tiếp đường tròn $(O)$, tiếp tuyến của $(O)$ tại $A$ cắt $BC$ tại $T$. Đường tròn đường kính $AT$ cắt đường tròn ngoại tiếp tam giác $OBC$ tại $A_1$ và $A_2$ sao cho $OA_1 < OA_2$. Các điểm $B_1, B_2, C_1, C_2$ được định nghĩa tương tự. Chứng minh rằng các đường thẳng $AA_2,\ BB_2,\ CC_2$ đồng quy tại một điểm và điểm này nằm trên đường thẳng Euler của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-10-2.svg' | relative_url }}" alt="Hình vẽ Bài 2 (USA TST 2017)">
</figure>

**Lời giải.** Kẻ các tiếp tuyến của $(O)$ tại $A, B, C$, chúng cắt nhau tại $X, Y, Z$ như hình vẽ. Đường thẳng $AX$ cắt lại đường tròn ngoại tiếp tam giác $OBC$ và đường tròn $(O)$ lần lượt tại $M, D$. Khi đó do tứ giác $ABDC$ điều hòa nên $TD = TA$. Chú ý rằng $M$ thuộc đường tròn đường kính $OX$ nên $OM \perp AD \Rightarrow MA = MD$. Từ đó $3$ điểm $T, M, O$ thẳng hàng, điểm $M$ nằm trên đường tròn đường kính $AT$ hay $M \equiv A_1$.

Xét đường tròn ngoại tiếp tam giác $XYZ$, gọi $L, P, Q$ lần lượt là điểm chính giữa của cung $\widehat{ZY}$ không chứa $X$, cung $\widehat{YX}$ không chứa $Z$, cung $\widehat{ZX}$ không chứa $Y$. Ta có $\widehat{TA_2 B} = \widehat{TA_2 A_1} - \widehat{BA_2 A_1} = 180^\circ - \widehat{TAX} - \widehat{ZXA} = \widehat{XZA}$. Suy ra tứ giác $TA_2 BZ$ nội tiếp. Dẫn đến $A_2$ là điểm Miquel của tứ giác toàn phần $ZBCYXT$. Mặt khác $\triangle ZBA_2 \sim \triangle YCA_2$ nên $\dfrac{ZA_2}{YA_2} = \dfrac{ZB}{YC} = \dfrac{ZA}{YA}$. Suy ra $A_2 A$ là phân giác của góc $\widehat{ZA_2 Y}$, hay $A, A_2, L$ thẳng hàng. Chứng minh tương tự, $B, B_2, Q$ và $C, C_2, P$ thẳng hàng.

Gọi $W$ là tâm đường tròn ngoại tiếp tam giác $XYZ$. Ta có $LZ = LY = LO$ và $PY = PX = PO$ nên $LP \perp OY$, suy ra $AC \parallel LP$. Chứng minh tương tự dẫn đến tam giác $ABC$ và tam giác $LPQ$ có các cạnh đôi một song song. Suy ra các đường thẳng $AL, BQ, CP$ đồng quy, hay $AA_2, BB_2, CC_2$ đồng quy tại tâm $J$. Theo mô hình bài 1, $3$ điểm $W, O, J$ cùng nằm trên đường thẳng Euler của tam giác $ABC$.

*Nhận xét 2.* Mấu chốt là khi thay đổi vai trò của đường tròn $(O)$ ngoại tiếp tam giác $ABC$ thành đường tròn nội tiếp tam giác $XYZ$ thì mô hình quen thuộc lộ diện.

## Bài 3 (Poland MO 2011)

*Cho đường tròn $(I)$ nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ tương ứng tại $D, E$ và $F$. Các đường thẳng đi qua trung điểm các cạnh $AF$ và $AE$, $BF$ và $BD$, $CE$ và $CD$ cắt nhau tạo thành một tam giác. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác này trùng với tâm đường tròn ngoại tiếp tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-10-3.svg' | relative_url }}" alt="Hình vẽ Bài 3 (Poland MO 2011)">
</figure>

**Lời giải.** Gọi $H, G, J, K, L, M$ lần lượt là trung điểm các cạnh $AE, AF, BF, BD, CD$ và $CE$; $HG \cap KJ = Q;\ HG \cap LM = P;\ ML \cap KJ = N$. Khi đó tam giác $QPN$ và tam giác $DEF$ có các cạnh tương ứng song song nên các đường thẳng $ND, PE, QF$ đồng quy tại tâm $T$. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $PQN$. Khi đó luôn tồn tại phép vị tự tâm $T$ tỉ số $\dfrac{TN}{TD}$ biến đường tròn $(I)$ thành đường tròn $(O)$, từ đó $ID \parallel ON$ $(1)$.

Lại có $KB^2 = KD^2 = JB^2 = JF^2$ và $LC^2 = LD^2 = MC^2 = ME^2$. Suy ra $KJ$ là trục đẳng phương của đường tròn điểm $(B, 0)$ và đường tròn $(I)$; $LM$ là trục đẳng phương của đường tròn điểm $(C, 0)$ và đường tròn $(I)$. Do đó $N$ là tâm đẳng phương của $3$ đường tròn $(B, 0),\ (C, 0)$ và $(I)$, hay $N$ nằm trên đường trung trực của $BC$ $(2)$. Từ $(1)$ và $(2)$ suy ra $OB = OC$. Tương tự $OA = OB = OC$, hay $O$ cũng là tâm đường tròn ngoại tiếp tam giác $ABC$.

*Nhận xét 3.* Trong bài 3, nếu gọi $A_1 = AI \cap EF,\ B_1 = BI \cap DF,\ C_1 = CI \cap ED$ thì $I$ là trực tâm tam giác $A_1 B_1 C_1$. Xét trường hợp tổng quát hơn ta có bài toán sau.

## Bài 4 (Bulgaria MO 2004)

*Cho $(I)$ là đường tròn nội tiếp tam giác $ABC$. Trên các cạnh $IA, IB, IC$ ta lấy các điểm $A_1, B_1, C_1$ tương ứng. Các đường trung trực của các cạnh $AA_1, BB_1, CC_1$ cắt nhau tại $A_2, B_2, C_2$ tương ứng. Chứng minh rằng tâm của đường tròn ngoại tiếp tam giác $A_2 B_2 C_2$ trùng với tâm đường tròn ngoại tiếp tam giác $ABC$ nếu và chỉ nếu $I$ là trực tâm của tam giác $A_1 B_1 C_1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-10-4.svg' | relative_url }}" alt="Hình vẽ Bài 4 (Bulgaria MO 2004)">
</figure>

**Lời giải.** Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$; $P, Q, R$ lần lượt là điểm chính giữa cung $\widehat{BC}$ không chứa $A$, cung $\widehat{AC}$ không chứa $B$, cung $\widehat{AB}$ không chứa $C$; $Y, Z, T$ lần lượt là tâm đường tròn bàng tiếp các góc $\widehat{A}, \widehat{B}, \widehat{C}$ của tam giác $ABC$.

Giả sử $I$ là trực tâm của tam giác $A_1 B_1 C_1$, ta có $\widehat{IB_1 C_1} = \widehat{IZA} = \widehat{ICB}$, suy ra tứ giác $BB_1 C_1 C$ nội tiếp đường tròn tâm $A_2$, từ đó $A_2 \in OP$. Chứng minh tương tự, $B_2 \in OQ$ và $C_2 \in OR$. Lại có $RI = RB,\ PI = PB$ nên $PR \perp IB$, dẫn đến $PR \parallel A_2 C_2$. Tương tự $RQ \parallel B_2 C_2$ và $PQ \parallel A_2 B_2$. Suy ra tam giác $PQR$ và tam giác $A_2 B_2 C_2$ có các cạnh tương ứng song song và $A_2 P, C_2 R, B_2 Q$ đồng quy tại $O$. Mặt khác $OP = OQ = OR$ nên $OA_2 = OB_2 = OC_2$. Vậy $O$ là tâm đường tròn ngoại tiếp tam giác $A_2 B_2 C_2$. Chiều ngược lại chứng minh tương tự.

*Nhận xét 4.* Trong bài 4 ta bắt gặp $4$ tam giác có các cạnh tương ứng song song nhau.

## Bài 5 (Romania Master in Mathematics 2012)

*Cho tam giác $ABC$ ngoại tiếp đường tròn $(I)$ và nội tiếp đường tròn $(O)$. $w_a$ là đường tròn qua $B, C$ và tiếp xúc với $(I)$; các đường tròn $w_b, w_c$ được định nghĩa tương tự. Đường tròn $w_b$ và $w_c$ cắt nhau tại $A'$ khác $A$; các điểm $B', C'$ định nghĩa tương tự. Chứng minh rằng các đường thẳng $AA', BB', CC'$ đồng quy tại một điểm nằm trên $OI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-10-5.svg' | relative_url }}" alt="Hình vẽ Bài 5 (RMM 2012)">
</figure>

**Lời giải.** Gọi $D, E, F$ là tiếp điểm của $(I)$ với $BC, AC, AB$; $X_A, X_B, X_C$ là tiếp điểm của $w_a, w_b, w_c$ với $(I)$; các đường thẳng $X_A D, X_B E, X_C F$ cắt lại $w_a, w_b, w_c$ tại $Y, Z, T$ tương ứng. Trong $w_a$, $Y$ là điểm chính giữa cung $\widehat{BC}$ không chứa $X_A$ và $\triangle X_A BY \sim \triangle BDY$ nên $YB^2 = YC^2 = YD\cdot YX_A$, suy ra $Y$ là tâm đẳng phương của $(B, 0), (C, 0)$ và $(I)$. Tương tự cho $Z, T$. Theo bài 3, tam giác $DEF$ và tam giác $YZT$ có các cạnh tương ứng song song nên $YD, ZE, TF$ đồng quy tại $K$, đồng thời $O$ là tâm $(YZT)$ và $K, I, O$ thẳng hàng $(1)$.

Theo định lý Thales ta có $\dfrac{KD}{KY} = \dfrac{KE}{KZ}$. Mà $|\mathcal{P}_{K/(I)}| = KX_A\cdot KD = KX_B\cdot KE$, dẫn đến $KX_A\cdot KY = KX_B\cdot KZ$, hay $\mathcal{P}_{K/(w_a)} = \mathcal{P}_{K/(w_b)}$. Suy ra $K \in CC'$. Tương tự $AA', BB', CC'$ đồng quy tại $K$ $(2)$. Từ $(1)$ và $(2)$ suy ra đpcm.

*Nhận xét 5.* (1) Tam giác $YZT$ ở bài 5 chính là tam giác $NPQ$ ở bài 3. (2) Các đường thẳng $X_A D, X_B E, X_C F$ đồng quy tại $K$ (Korea MO 2010), và theo định lý Steinbart thì $AX_A, BX_B, CX_C$ cũng đồng quy.

## Bài 6

*Cho tam giác $ABC$ có $O$ là tâm đường tròn ngoại tiếp. Gọi $M, N, P$ lần lượt là trung điểm các cạnh $BC, CA, AB$. $\Omega_a$ là đường tròn đi qua $N, P$ và tiếp xúc với đường tròn $(O)$ tại $T_a$. Định nghĩa tương tự cho $\Omega_b, \Omega_c, T_b, T_c$. Chứng minh rằng các đường thẳng $AT_a, BT_b, CT_c$ đồng quy tại một điểm nằm trên đường thẳng Euler của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-10-6.svg' | relative_url }}" alt="Hình vẽ Bài 6: Đường tròn Omega_a và điểm T_a">
</figure>

**Lời giải.** Gọi $A_1, B_1, C_1$ là giao điểm của $3$ tiếp tuyến của $(O)$ tại $A, B, C$. Kẻ tiếp tuyến chung của $\Omega_a$ và $(O)$ cắt $B_1 C_1$ tại $S$. Khi đó $SA, ST_a$ và $NP$ là trục đẳng phương của $\Omega_a, (O)$ và $(APN)$ nên $S, N, P$ thẳng hàng. Lại có $OP\cdot OC_1 = OA^2 = ON\cdot OB_1$, suy ra tứ giác $C_1 B_1 NP$ nội tiếp. Dẫn đến $ST_a^2 = SP\cdot SN = SB_1\cdot SC_1$, hay đường tròn ngoại tiếp tam giác $B_1 C_1 T_a$ tiếp xúc $(O)$ tại $T_a$. Tương tự cho $T_b, T_c$. Theo bài 5, $AT_a, BT_b, CT_c$ đồng quy tại điểm $K$ nằm trên đường thẳng Euler của tam giác $ABC$.

*Nhận xét 6.* Khi thay đổi vai trò $(O)$ ngoại tiếp $\triangle ABC$ thành nội tiếp $\triangle A_1 B_1 C_1$, mô hình bài 5 lộ diện (liên hệ IMO Shortlist 2011, Vietnam MO 2018).

## Bài 7 (Vietnam TST 2003)

*Cho tam giác $ABC$ có $O$ là tâm đường tròn ngoại tiếp. Gọi $H, K, L$ lần lượt là chân đường vuông góc kẻ từ các đỉnh $A, B, C$ của tam giác $ABC$. Gọi $A_0, B_0, C_0$ lần lượt là trung điểm các đường cao $AH, BK, CL$. Đường tròn nội tiếp tâm $I$ của tam giác $ABC$ tiếp xúc với các đoạn $BC, CA, AB$ lần lượt tại $D, E, F$. Chứng minh rằng $A_0 D, B_0 E, C_0 F$ cùng đi qua một điểm và nó nằm trên đường thẳng $OI$. (Nếu $O$ trùng $I$ thì coi $OI$ là đường thẳng tùy ý qua $O$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-10-7.svg' | relative_url }}" alt="Hình vẽ Bài 7 (Vietnam TST 2003)">
</figure>

**Lời giải.** Gọi $A_1, B_1, C_1$ lần lượt là tâm đường tròn bàng tiếp các góc $\widehat{A}, \widehat{B}, \widehat{C}$ của tam giác $ABC$. Trước tiên chứng minh $A_1, D, A_0$ thẳng hàng: gọi $A' = DA_1 \cap AH;\ X = AA_1 \cap BC$. Do $BI, BA_1$ là phân giác trong và ngoài góc $\widehat{ABC}$ nên $D(AX, IA_1) = -1 \Rightarrow D(AH, IA') = -1$. Mà $AH \parallel DI$ dẫn đến $A'$ là trung điểm $AH$, hay $A' \equiv A_0$. Tương tự $B_1, E, B_0$ và $C_1, F, C_0$ thẳng hàng.

Lại có $\triangle DEF$ và $\triangle A_1 B_1 C_1$ có các cạnh tương ứng song song nên $A_1 D, B_1 E, C_1 F$ đồng quy tại tâm $J$, tức tồn tại phép vị tự tâm $J$ tỉ số $\dfrac{JA_1}{JD}$ biến đường tròn $(DEF)$ thành $(A_1 B_1 C_1)$, dẫn đến $I, J, O'$ thẳng hàng (với $O'$ là tâm $(A_1 B_1 C_1)$). Mặt khác $O$ là tâm đường tròn Euler của $\triangle A_1 B_1 C_1$ và $I$ là trực tâm $\triangle A_1 B_1 C_1$ nên $I, O, O'$ thẳng hàng. Do đó $I, J, O', O$ thẳng hàng hay $J \in OI$. Khi $I \equiv O$ thì $\triangle ABC$ đều, kết quả vẫn đúng.

*Nhận xét 7.* Kết hợp bài 5 và bài 7 ta thấy $X_A, J, D, A_1, A_0$ là $5$ điểm thẳng hàng (liên hệ bài G7, IMO Shortlist 2002).
