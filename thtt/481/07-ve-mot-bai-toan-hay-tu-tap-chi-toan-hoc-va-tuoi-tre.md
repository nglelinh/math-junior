---
layout: thtt_article
title: "Về một bài toán hay từ Tạp chí Toán học và Tuổi trẻ"
slug: 07-ve-mot-bai-toan-hay-tu-tap-chi-toan-hoc-va-tuoi-tre
section: "Bạn đọc tìm tòi"
author: "Trần Quang Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 481
month: "07"
year: 2017
magazine_pages: "19–22"
pages: [21, 22, 23, 24]
lang: vi
permalink: /thtt/481/07-ve-mot-bai-toan-hay-tu-tap-chi-toan-hoc-va-tuoi-tre/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Bài viết trình bày nhiều cách giải bằng hình học thuần túy, hàng điểm điều hòa và phép nghịch đảo cho bài toán T12/471 (của thầy Nguyễn Xuân Hùng, đáp án đăng trên TH&TT số 475), đồng thời mở rộng thành các bài toán mới.

## Bài toán 1

Cho tam giác $ABC$ có tâm nội tiếp $I$. Gọi $AP, AQ$ lần lượt là đường kính của các đường tròn $(AIB), (AIC)$. Lấy $M, N \in BC$ sao cho $PM \parallel QN \parallel AI$. Chứng minh $\widehat{MAB} = \widehat{NAC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-09-tqh-hinh1.svg' | relative_url }}" alt="Hình 1 — Lời giải thứ nhất Bài toán 1">
  <figcaption>Hình 1: Dùng các tâm bàng tiếp $J, K, L$ và định lí Ceva</figcaption>
</figure>

**Lời giải thứ nhất (Hình 1).** Gọi $J, K, L$ lần lượt là tâm bàng tiếp góc $A, B, C$ của $\triangle ABC$ và $D = AI \cap BC$. Dễ thấy $L, P, M$ thẳng hàng và $K, Q, N$ thẳng hàng. Ta có
$$\frac{LM}{KN} = \frac{LM}{DJ} \cdot \frac{DJ}{KN} = \frac{BL}{BJ} \cdot \frac{CJ}{CK} = \frac{AL}{AK}$$
(đẳng thức cuối theo định lí Ceva). Suy ra $\triangle ALM \sim \triangle AKN \Rightarrow \widehat{MAL} = \widehat{NAK}$, hay $\widehat{MAB} = \widehat{NAC}$.

**Lời giải thứ hai (Hình 2).** Gọi $K, L$ là tâm bàng tiếp góc $B, C$; $D = AI \cap BC$ và $G = KL \cap BC$. Do $CK, LB, AD$ đồng quy nên $(KL, AG) = -1$. Chiếu song song xuống $BC$ thu được $(MN, DG) = -1$. Vì $AD \perp AG$ nên $AD$ là phân giác $\widehat{MAN}$, suy ra $\widehat{MAB} = \widehat{NAC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-10-tqh-hinh2.svg' | relative_url }}" alt="Hình 2 — Lời giải thứ hai dùng hàng điểm điều hòa">
  <figcaption>Hình 2: Chiếu song song hàng điểm điều hòa $(KL, AG) = -1$ xuống $BC$</figcaption>
</figure>

**Lời giải thứ ba (Hình 3, theo ý tưởng Hoàng Nhật Tuấn).** Giả sử $AB, AC$ cắt $MP, NQ$ tại $K, L$. Gọi $U, V$ là hình chiếu của $B, C$ lên $P, Q$ (đường thẳng $AP, AQ$ tương ứng). Dễ thấy $\triangle BPV \sim \triangle CQU$. Gọi $H$ là hình chiếu của $I$ lên $BC$, tứ giác $IHCU$ nội tiếp nên $HU \parallel BI \Rightarrow S_{IBU} = S_{IBH}$, tương tự $S_{IVC} = S_{ICH}$. Suy ra $\dfrac{MK}{NL} = \dfrac{HB}{HC}$ và $\dfrac{KA}{LA} = \dfrac{HB}{HC}$, dẫn tới $\triangle MKA \sim \triangle NLA$, do đó $\widehat{MAK} = \widehat{NAL}$.

## Bài toán 2 (Mở rộng bằng hàng điểm điều hòa)

Cho $\triangle ABC$ và điểm $P$ nằm trong tam giác sao cho nếu $D, E, F$ là hình chiếu của $P$ lên $BC, CA, AB$ thì $AD, BE, CF$ đồng quy. Gọi $AQ, AR$ là đường kính của $(APB), (APC)$. Lấy $M, N \in BC$ sao cho $QM \parallel RN \parallel AP$. Chứng minh $\widehat{PAM} = \widehat{PAN}$.

**Lời giải (theo Trương Trần Minh Trí).** Các đường thẳng qua $A, B, C$ vuông góc với $PA, PB, PC$ cắt nhau tạo thành $\triangle XYZ$. Gọi $H$ là hình chiếu của $X$ trên $BC$. Từ $\triangle PBD \sim \triangle BXH$ và $\triangle PCD \sim \triangle CXH$ suy ra $\dfrac{XC}{XB} = \dfrac{DB}{DC}$; tương tự $\dfrac{ZB}{ZA} = \dfrac{FA}{FB}$, $\dfrac{YA}{YC} = \dfrac{EC}{EA}$. Vì $AD, BE, CF$ đồng quy nên $\dfrac{XC}{XB}\cdot\dfrac{ZB}{ZA}\cdot\dfrac{YA}{YC} = 1$, suy ra $AX, BY, CZ$ đồng quy. Gọi $G = YZ \cap BC$, ta có $(YZ, AG) = -1$. Chiếu song song xuống $BC$ được $(MN, LG) = -1$ với $L = AP \cap BC$. Vì $AG \perp AL$ nên $AL$ là phân giác $\widehat{MAN}$.

## Bài toán 3

Cho $\triangle ABC$ nội tiếp $(O)$, tâm nội tiếp $I$ và điểm $P$ trên cung $BC$ không chứa $A$. $PB, PC$ cắt $(AIB), (AIC)$ lần lượt tại $M, N$ khác $B, C$. Lấy $Q, R \in BC$ sao cho $MQ, NR \perp MN$. Chứng minh tâm đường tròn $(AQR)$ nằm trên $PO$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-11-tqh-hinh6.svg' | relative_url }}" alt="Hình 6 — Bài toán 3 và tỉ số phương tích">
  <figcaption>Hình 6: Ba đường tròn $(AMN), (AQR), (ABC)$ đồng trục nên tâm $P, K, O$ thẳng hàng</figcaption>
</figure>

**Lời giải thứ nhất (Nguyễn Đức Bảo).** Dễ thấy $M, I, N$ thẳng hàng và $\triangle MPA, \triangle NPA$ cân tại $P$, nên $P$ là tâm ngoại tiếp $\triangle AMN$. Gọi $E = AP \cap (AIB)$, $F = AP \cap (AIC)$ và $S, T$ là giao của $PB, PC$ với đường qua $A$ vuông góc $PO$. Dùng định lí Thales và Menelaus cho $\triangle SPT$ với cát tuyến $M, N, X$ ($X = MN \cap ST$), kết hợp tứ giác nội tiếp $KBCL$ và $KLRQ$ ($K, L$ là giao của $MQ, NR$ với $ST$; $Z = ST \cap BC$) ta được $\overline{ZB}\cdot\overline{ZC} = \overline{ZK}\cdot\overline{ZL} = \overline{ZQ}\cdot\overline{ZR}$. Do đó $AZ$ là trục đẳng phương của $(O)$ và $(AQR)$, suy ra tâm $(AQR)$ thuộc $OP$ (vì $OP \perp AZ$).

**Lời giải thứ hai (Hoàng Trung Dũng).** Gọi $K$ là tâm $(AQR)$ và $ME, NF$ là đường kính của $(P)$. Tính tỉ số phương tích:
$$\frac{\mathcal{P}_{Q/(AMN)}}{\mathcal{P}_{R/(AMN)}} = \frac{\overline{QM}\cdot\overline{QF}}{\overline{RN}\cdot\overline{RE}} = \frac{\overline{BQ}\cdot\overline{CQ}}{\overline{BR}\cdot\overline{CR}} = \frac{\mathcal{P}_{Q/(ABC)}}{\mathcal{P}_{R/(ABC)}}.$$
Do ba đường tròn $(AMN), (AQR), (ABC)$ cùng đi qua $A$ nên chúng đồng trục, suy ra $P, K, O$ thẳng hàng.

## Bài toán 4 (Nghịch đảo Bài toán 3 theo cực $A$)

Cho $\triangle ABC$ có tâm ngoại tiếp $O$, tâm nội tiếp $I$, $D \in BC$. $IB, IC$ cắt trung trực $AD$ tại $M, N$; $K$ là tâm $(AMN)$. Trung trực $AN, AM$ cắt đường thẳng qua $A$ vuông góc $AK$ tại $Q, R$. Lấy $S, T$ đối xứng $A$ qua $OQ, OR$; $ST$ cắt $BC$ tại $P$. Chứng minh $PA = PD$.

**Lời giải (Trương Mạnh Tuấn).** Gọi $E, F$ là giao điểm thứ hai của $IB, IC$ với $(O)$. Các tứ giác $ABDM, ACDN$ nội tiếp và $Q$ là tâm $(ANS)$. Khi đó $\widehat{ASN} = \widehat{AQK} = 90^\circ - \widehat{NMA} = \widehat{MAD} = \widehat{ASE}$, suy ra $S, N, E$ thẳng hàng; tương tự $T, M, F$ thẳng hàng. Áp dụng định lí Pascal cho lục giác nội tiếp $\binom{S\;B\;F}{C\;T\;E}$ suy ra $P, M, N$ thẳng hàng. Vì $MN$ là trung trực $AD$ nên $PA = PD$.

## Bài toán 5 (Mở rộng Bài toán 3)

Cho $\triangle ABC$ và $P$ bất kì. Gọi $(K), (L)$ là đường tròn ngoại tiếp $\triangle PCA, \triangle PAB$; $(KCA)$ và $(LAB)$ cắt nhau tại $D \neq A$. $DC, DB$ cắt $(K), (L)$ tại $N, M$ khác $C, B$. Lấy $Q, R \in BC$ sao cho $MQ, NR \perp MN$. Gọi $J$ là tâm $(AQR)$. Chứng minh $DJ$ luôn đi qua điểm cố định $O$ (tâm $(ABC)$) khi $P$ thay đổi.

**Lời giải.** Ta có $\widehat{ADB} = 180^\circ - \widehat{ALB} = 180^\circ - 2\widehat{AMB}$, nên $\triangle DAM$ cân tại $D$; tương tự $DA = DN$, suy ra $D$ là tâm $(AMN)$. Dựng đường kính $ME, NF$ của $(D)$ thì $E \in RN, F \in QM$. Bằng tỉ số phương tích giống Bài toán 3, suy ra $(AMN), (AQR), (ABC)$ đồng trục nên $D, J, O$ thẳng hàng.

## Bài tập luyện tập

- **Bài toán 6.** Cho $\triangle ABC$ và điểm $P$ bất kì. $E, F$ đối xứng $A$ qua $PB, PC$; $D = BE \cap CF$. $PB, PC$ cắt $(DAB), (DCA)$ tại $M, N$ khác $B, C$. Tiếp tuyến tại $A$ của $(AMN)$ cắt trung trực $AM, AN$ tại $Q, R$. $S, T$ đối xứng $A$ qua $OR, OQ$. Chứng minh $MN, ST, BC$ đồng quy.
- **Bài toán 7.** Cho $\triangle ABC$ nhọn ($AB < AC$), tâm nội tiếp $I$, phân giác trong $AD$, trực tâm $H$, $P$ đối xứng $H$ qua $BC$. Trên $AP$ lấy $Q$ sao cho $\widehat{PQI} = \widehat{ADB}$. Gọi $K, L$ là tâm bàng tiếp góc $B, C$; $M, N \in BC$ sao cho $KN, LM \perp QI$; $R$ là tâm $(PMN)$. Chứng minh $\widehat{RHC} = \widehat{PHB}$.
