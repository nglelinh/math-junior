---
layout: thtt_article
title: "Ứng dụng một bài toán hình học trong chứng minh bất đẳng thức"
slug: "ung-dung-mot-bai-toan-hinh-hoc-trong-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Văn Bản (GV THCS Thanh Yên, Điện Biên)"
issue: 574
month: 4
year: 2025
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/574/ung-dung-mot-bai-toan-hinh-hoc-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong quá trình học tập và giảng dạy, chúng ta bắt gặp rất nhiều bài toán mang tính chất cơ bản và cũng từ bài toán cơ bản đó nếu chúng ta chịu khó suy nghĩ và phát triển nó ta sẽ được các bài toán hay hơn, thú vị hơn. Bài viết dưới đây tôi đề cập là một ví dụ nhỏ minh họa cho nhận định đó.

Ta quy ước $(ABC)$ là đường tròn đi qua ba điểm $A, B, C$; $S_{MNP}$ là diện tích của hình $MNP$, ...

**Bài toán 1.** *Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$. $M$ là điểm bất kì trên cung $BC$ (không chứa $A$). Chứng minh rằng $MA = MB + MC$.*

*(Bài toán này khá quen thuộc với các bạn học sinh lớp 9, ta có thể giải nó bằng nhiều cách).*

**Lời giải 1.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Lời giải 1">
</figure>

Trên đoạn $AM$ lấy $N$ sao cho $BM = BN$, kết hợp với giả thiết của bài toán ta suy ra được tam giác $BMN$ là tam giác đều.

Xét $\triangle ABN$ và $\triangle CBM$ có:
$$AB = CB; \quad BN = BM; \quad \widehat{ABN} + \widehat{NBC} = 60^\circ = \widehat{NBC} + \widehat{CBM}$$
$$\Rightarrow \widehat{ABN} = \widehat{CBM} \Rightarrow \triangle ABN = \triangle CBM$$
$$\Rightarrow AN = CM \Rightarrow AM = AN + NM = CM + MB.$$

**Lời giải 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig02.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Lời giải 2">
</figure>

Trên đoạn $AM$ lấy $D$ sao cho $CD = CM$, hoàn toàn tương tự như lời giải 1 ta cũng suy ra được $AM = MB + MC$ (đpcm).

*(Ngoài ra ta còn có thể giải bài toán này bằng một số cách khác nữa bằng cách tạo thêm đoạn thẳng bằng $MB + MC$ sau đó chứng minh nó bằng $MA$, ...).*

**Nhận xét 1.** *Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$. Khi $M$ di chuyển trên cung $BC$ (không chứa $A$) ta luôn có $MB + MC = MA \le 2R$.*

*Từ kết quả này ta có thể giải được các bài toán sau.*

**Bài toán 2.** *Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$. $M$ là điểm bất kì trên cung $BC$ (không chứa $A$). Chứng minh rằng tổng các khoảng cách từ $M$ đến $B$ và $C$ không lớn hơn đường kính của đường tròn.*

*(Trích đề thi chọn HSG toán lớp 9 toàn quốc năm 1981 – 1982).*

**Bài toán 3.** *Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên $(O)$. Xác định vị trí của $M$ để tổng $MA + MB + MC$ đạt giá trị lớn nhất.*

*(Trích đề thi chọn HSG toán lớp 9 TP. Hồ Chí Minh năm 1999 – 2000).*

**Bài toán 4 (IMO 1995).** *Cho $ABCDEF$ là một lục giác lồi có $AB = BC = CD$, $DE = EF = FA$ và $\widehat{BCD} = \widehat{EFA} = 60^\circ$. Cho $G$ và $H$ là hai điểm nằm bên trong lục giác sao cho $\widehat{AGB} = \widehat{DHE} = 120^\circ$. Chứng minh rằng*
$$GA + GB + GH + HD + HE \ge CF.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig03.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 (IMO 1995)">
</figure>

Từ bài ra suy ra: $BA = BC = CD = BD$;
$$DE = EF = FA = EA \Rightarrow EB \perp AD.$$
Trên đường tròn $(B; BA)$ lấy $I$ sao cho tam giác $ABI$ là tam giác đều (hình vẽ). Trên đường tròn $(E; EA)$ lấy $J$ sao cho tam giác $EDJ$ là tam giác đều (hình vẽ). (Mục đích dựng hai điểm $I, J$ là để xác định hai điểm $G, H$). Suy ra $G$ thuộc $(IAB)$; $H$ thuộc $(EDJ)$. Dễ thấy:
$$BF = BJ; \quad EI = EC \Rightarrow BE \perp JF; \quad BE \perp IC.$$
Suy ra tứ giác $CIFJ$ là hình thang cân nên ta được $IJ = CF$. Áp dụng Nhận xét 1 ta có:
$$GA + GB + HE + HD + HG = GI + HJ + HG \ge IJ = CF \quad (\text{đpcm}).$$
Dấu bằng xảy ra khi các điểm $I, G, H, J$ thẳng hàng.

*Từ bài toán 2, 3 ta lại đặt ra câu hỏi nếu thay giả thiết tam giác $ABC$ đều bởi tam giác $ABC$ cân thì các bài toán đó còn đúng hay không? Từ đó ta có các bài toán sau.*

**Bài toán 5.** *Cho tam giác $ABC$ cân nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên cung $BC$ (không chứa $A$). Các điểm $D, E$ lần lượt là hình chiếu vuông góc của $M$ trên $AB$ và $AC$. Xác định vị trí của $M$ để tổng $MA + MB + MC + MD + ME$ đạt giá trị lớn nhất.*

*(Trích bài T4/537 – TH&TT tháng 3 năm 2022).*

*Mở rộng thêm một chút ta có bài toán sau.*

**Bài toán 6.** *Cho tam giác $ABC$ cân nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên cung $BC$ (không chứa $A$). Các điểm $D, E, F$ lần lượt là hình chiếu vuông góc của $M$ trên $AB$, $AC$ và $BC$. Xác định vị trí của $M$ để tổng*
$$MA + MB + MC + MD + ME + MF$$
*đạt giá trị lớn nhất.*

**Định hướng:** Nếu gọi $G$ là điểm chính giữa của cung $BC$, $W$ là hình chiếu vuông góc của $G$ trên $BC$ thì dễ thấy $MD \le MB$; $ME \le MC$; $MF \le GW$, từ đó ta dự đoán được khi $M$ trùng với $G$ thì $MA + MB + MC + MD + ME + MF$ đạt giá trị lớn nhất. Do vậy ta chỉ cần chứng minh $MB + MC \le GB + GC$, từ đây ta có các cách giải sau.

**Lời giải 1.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig04.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 — Lời giải 1">
</figure>

Trên tia đối của các tia $MC, GC$ lần lượt lấy các điểm $I, H$ sao cho $IM = MB$; $GH = GB \Rightarrow \triangle BMI$ cân tại $M$; $\triangle CBH$ vuông tại $B$.
$$\Rightarrow \widehat{MBI} + \widehat{BIM} = \widehat{BMC} = \widehat{BGC} = \widehat{GBH} + \widehat{BHG}$$
$$\Leftrightarrow 2\widehat{BIM} = 2\widehat{BHG} \Rightarrow \text{tứ giác } CBIH \text{ nội tiếp đường tròn đường kính } CH$$
$$\Rightarrow MB + MC = MI + MC = IC \le CH = BG + GC$$
$\Rightarrow MB + MC$ nhận giá trị lớn nhất khi $M$ trùng với $G$ — là điểm chính giữa của cung $BC$ (không chứa $A$) và khi đó $MA + MB + MC + MD + ME + MF$ đạt giá trị lớn nhất ($MD \le BM; ME \le MC$).

**Lời giải 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig05.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 — Lời giải 2">
</figure>

Trên tia đối của các tia $MB, GB$ lần lượt lấy các điểm $P, Q$ sao cho $CM = MP$; $GQ = GB \Rightarrow \triangle PCM$ cân tại $M$; $\triangle CBQ$ vuông tại $C$.
$$\Rightarrow \widehat{GQC} + \widehat{QCG} = \widehat{BGC} = \widehat{BMC} = \widehat{MCP} + \widehat{CPM}$$
$$\Leftrightarrow 2\widehat{GQC} = 2\widehat{MPC} \Rightarrow \text{tứ giác } CBPQ \text{ nội tiếp đường tròn đường kính } BQ$$
$$\Rightarrow MB + MC = MB + MP = PB \le BQ = BG + GQ$$
$\Rightarrow MB + MC$ nhận giá trị lớn nhất khi $M$ trùng với $G$ — là điểm chính giữa của cung $BC$ (không chứa $A$) và khi đó $MA + MB + MC + MD + ME + MF$ đạt giá trị lớn nhất ($MD \le BM; ME \le MC$).

**Lời giải 3.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig06.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 — Lời giải 3">
</figure>

Trên đoạn $AM, AG$ lần lượt lấy các điểm $N, P$ sao cho $BN = BM$; $BP = BG$.
$$\Rightarrow \widehat{AMC} = \widehat{BMA} = \widehat{BNM} = \widehat{ANJ} \Rightarrow BJ \parallel CM$$
($J$ là giao điểm của $BN$ với $d$ là đường thẳng qua $C$ và song song với $AM$) suy ra $NJCM$ là hình bình hành, suy ra $NJ = CM \Rightarrow MB + MC = NB + NJ = BJ$.

Gọi $I$ là giao điểm của $BP$ với $d'$ là đường thẳng qua $C$ song song với $AG$.

Từ cách dựng suy ra tam giác $BIC$ vuông tại $C$, suy ra $PC = PI$,
$$\widehat{CIB} = \widehat{BPG} = \widehat{PGB} = \widehat{AMB} = \widehat{AMC} = \widehat{CJN}$$
$\Rightarrow$ tứ giác $BCJI$ là tứ giác nội tiếp đường tròn đường kính $BI$
$$\Rightarrow GB + GC = BP + PC = BI \ge BJ = MB + MC$$
$$\Rightarrow MB + MC \le GB + GC \Rightarrow MB + MC \text{ nhận giá trị lớn nhất khi } M \text{ trùng với } G \text{ — là điểm chính giữa của cung } BC \text{ (không chứa } A\text{)}$$
và khi đó $MA + MB + MC + MD + ME + MF$ đạt giá trị lớn nhất ($MD \le BM; ME \le MC$).

**Lời giải 4.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig07.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 — Lời giải 4">
</figure>

Gọi $H$ là điểm đối xứng của $G$ qua $BC$, dễ thấy tứ giác $BHCG$ là hình thoi.

Trên đoạn $AM$ lấy $I$ sao cho $CI = CM$ suy ra $CI \parallel BM$.

Trên tia $CI$ lấy $J$ sao cho $IJ = BM$ suy ra tứ giác $BMIJ$ là hình bình hành
$$\Rightarrow \widehat{BJC} = \widehat{MIC} = \widehat{AMC} = \widehat{AGC} = \widehat{CHG} = \widehat{BKH}$$
($K$ là đối xứng của $C$ qua $H$ nên tam giác $BKC$ vuông tại $B$, $BK \parallel HG$) suy ra tứ giác $BCJK$ nội tiếp đường tròn đường kính $CK$
$$\Rightarrow GB + GC = HB + HC = CK \ge CJ = JI + IC = MB + MC$$
$\Rightarrow MB + MC$ nhận giá trị lớn nhất khi $M$ trùng với $G$ — là điểm chính giữa của cung $BC$ (không chứa $A$) và khi đó $MA + MB + MC + MD + ME + MF$ đạt giá trị lớn nhất ($MD \le BM; ME \le MC$).

*Từ các lời giải trên, ta ghi nhớ kết quả dưới đây.*

**Nhận xét 2.** *Cho trước đường tròn $(O)$ và dây cung $BC$ cố định. $M$ là điểm di chuyển trên cung nhỏ $BC$, $G$ là điểm chính giữa trên cung nhỏ $BC$, khi đó ta luôn có $MB + MC \le GB + GC$ (trường hợp điểm $M, G$ cùng thuộc cung lớn $BC$ thì bài toán vẫn đúng).*

*Tiếp tục mở rộng các bài toán 5, 6 sang hình vuông, hình thang cân, ta được các bài toán sau.*

**Bài toán 7.** *Cho hình vuông $ABCD$ nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên cung nhỏ $BA$ (không chứa $C, D$). Xác định vị trí của $M$ để tổng $MA + MB + MC + MD$ đạt giá trị lớn nhất.*

**Hướng dẫn giải.** Dựa vào lời giải các bài toán trên ta dễ thấy khi $M$ trùng với $G$ — là điểm chính giữa của cung nhỏ $AB$ thì $MA + MB + MC + MD$ đạt giá trị lớn nhất.

**Bài toán 8.** *Cho hình vuông $ABCD$ nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên cung nhỏ $BA$ (không chứa $C, D$). Gọi $E, F, K$ lần lượt là hình chiếu vuông góc của $M$ trên $AC, BD, AB$. Xác định vị trí của $M$ để tổng*
$$MA + MB + MC + MD + ME + MF + MK$$
*đạt giá trị lớn nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig08.svg' | relative_url }}" alt="Hình vẽ Bài toán 8">
</figure>

Gọi $G$ là điểm chính giữa của cung nhỏ $AB$. Gọi $H, I$ lần lượt là hình chiếu của $G$ trên $AC$ và $BD$. $GH, GI$ cắt $(O)$ lần lượt tại $J$ và $L$.

Không mất tính tổng quát ta xét $M$ chạy trên cung nhỏ $AG$ (trường hợp $M$ chạy trên cung nhỏ $GB$ tương tự).

Gọi $N$ là giao điểm của $GH$ và $MF$. Dễ thấy tam giác $MNG$ luôn vuông tại $N$,
$$JG = GL, \quad EM = HN, \quad NF = GI.$$
Xét tam giác vuông $MNG$ có:
$$\widehat{NGM} = \frac{1}{2}\text{sđ}\widehat{JM} \le \frac{1}{2}\text{sđ}\widehat{JG} = \frac{1}{2}\text{sđ}\widehat{GL} \le \frac{1}{2}\text{sđ}\widehat{ML} \le \widehat{GMN} \Rightarrow MN \le NG$$
suy ra:
$$ME + MF = ME + MN + NF \le HN + NG + GI = GH + GI.$$
Kết hợp bài toán 6 ta thấy khi $M$ trùng với $G$ thì $MA + MB + MC + MD + ME + MF + MK$ đạt giá trị lớn nhất.

**Bài toán 9.** *Cho hình thang $ABCD$ ($AB < CD$) nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên cung $CD$ (không chứa hai điểm $A, B$). Xác định vị trí của $M$ để tổng $MA + MB + MC + MD$ đạt giá trị lớn nhất.*

**Hướng dẫn giải.** Dựa vào lời giải các bài toán trên ta dễ thấy khi $M$ trùng với $G$ — là điểm chính giữa của cung $CD$ (không chứa hai điểm $A, B$) thì $MA + MB + MC + MD$ đạt giá trị lớn nhất.

**Bài toán 10.** *Cho hình thang $ABCD$ ($AB < CD$) nội tiếp đường tròn $(O)$. $M$ là điểm di động trên cung $CD$ (không chứa $A, B$). Gọi $E, F, K$ lần lượt là hình chiếu vuông góc của $M$ trên $AC, BD, CD$. Xác định vị trí của $M$ để tổng $MA + MB + MC + MD + ME + MF + MK$ đạt giá trị lớn nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig09.svg' | relative_url }}" alt="Hình vẽ Bài toán 10">
</figure>

Gọi $G$ là điểm chính giữa của cung $CD$ (hình vẽ), gọi $H$ là giao điểm của $GD$ và $MC$; gọi $L$ là giao điểm của $BD$ và $AC$. Gọi $E', F'$ lần lượt là hình chiếu của $G$ trên $AC, BD$. Ta dễ thấy rằng:
$$S_{MDC} \le S_{GDC} \Rightarrow S_{MDH} \le S_{GCH} \Rightarrow S_{MDLC} \le S_{GDLC}$$
$$\Leftrightarrow \frac{1}{2}MF \cdot DL + \frac{1}{2}ME \cdot LC \le \frac{1}{2}GF' \cdot LD + \frac{1}{2}GE' \cdot LC$$
(do $LD = LC$) $\Rightarrow ME + MF \le GF' + GE'$.

Vậy khi $M$ trùng với $G$ thì $ME + MF$ và $MK$ đạt giá trị lớn nhất, kết hợp bài toán 9 ta thấy khi $M$ trùng với $G$ thì tổng
$$MA + MB + MC + MD + ME + MF + MK$$
đạt giá trị lớn nhất.

*Hoàn toàn tương tự, ta có thể giải được bài toán 11 dưới đây.*

**Bài toán 11.** *Cho hình thang $ABCD$ ($AB < CD$) nội tiếp đường tròn $(O; R)$. Xác định vị trí của điểm $M$ trên cung nhỏ $DC$ để tổng các khoảng cách từ $M$ tới các đỉnh, các cạnh và các đường chéo của nó đạt giá trị lớn nhất?*

**Bài toán 12.** *Cho hình thang $ABCD$ ($AB > CD$) nội tiếp đường tròn $(O; R)$. Xác định vị trí của điểm $I$ trên cung $DC$ (không chứa $A, B$) để tổng các khoảng cách từ $I$ tới các đỉnh, các cạnh và các đường chéo của nó đạt giá trị lớn nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig10.svg' | relative_url }}" alt="Hình vẽ Bài toán 12">
</figure>

Gọi $J, K, L, X, S, T$ lần lượt là hình chiếu của $I$ trên $AD, BC, BD, AC, DC, AB$.

Gọi $F$ là điểm chính giữa của cung nhỏ $DC$, $AD$ cắt $BC$ tại $E$, $AC$ cắt $BD$ tại $Y$. Gọi $H, G, Q, M, N, Z$ lần lượt là hình chiếu của $F$ trên $AD, BC, BD, AC, DC, AB$.

Gọi $U$ là điểm đối xứng với $I$ qua $OE$, $IU$ cắt $OE$ tại $V$.

*) Ta chứng minh
$$IJ + IK + IS + IT \le FH + FG + FN + FZ.$$
Thật vậy:
$$S_{CDE} = S_{DFC} + S_{CEF} + S_{DEF} = S_{DIC} + S_{CIE} + S_{DIE}$$
$$\Rightarrow FN \cdot DC + DE(FG + FH) = DC \cdot IS + DE(IJ + IK)$$
$$\Rightarrow DE\left[(FH + FG) - (IJ + IK)\right] = DC(IS - FN) = DC \cdot (-FV)$$
$$\Rightarrow (FH + FG) - (IJ + IK) = \frac{DC \cdot (-FV)}{DE} = \frac{2DN \cdot (-FV)}{DE} = -2FV \cdot \sin \widehat{DEN} \le 0.$$
Do đó $FH + FG \le IJ + IK$ (khác với trường hợp $DC > AB$ nên bài toán trở nên khó hơn).

Lại có: $(FN + FZ) - (IS + IT) = 2FV$
$$\Rightarrow (FH + FG) + (FN + FZ) - (IJ + IK) - (IS + IT) = 2FV - 2FV \cdot \sin\widehat{DEN} \ge 0 \quad (0 \le \sin\widehat{DEN} \le 1)$$
$$\Rightarrow (IJ + IK) + (IS + IT) \le (FH + FG) + (FN + FZ).$$
Dấu bằng xảy ra khi $I$ trùng với $F$ ($FV = 0$).

Áp dụng các bài toán trên ta có:
$$IA + IB + IC + ID \le FA + FB + FC + FD.$$
Hoàn toàn tương tự như bài 10, ta cũng chứng minh được $IL + IX \le FQ + FM$. Vậy khi $I$ trùng với $F$ thì tổng các khoảng cách từ $I$ tới các đỉnh, các cạnh và các đường chéo của hình thang $ABCD$ là lớn nhất.

**Nhận xét.** Bài toán này khó hơn bài 11. Một phiên bản mạnh hơn của bài toán này là bài toán dưới đây:

**Bài toán 13.** *Cho hình thang cân $ABCD$ ($AB > CD$) nội tiếp đường tròn $(O; R)$. Xác định vị trí của điểm $I$ trên cung $DC$ (không chứa $A, B$) để tổng các khoảng cách từ $I$ tới các đỉnh và hai cạnh bên của nó đạt giá trị lớn nhất? (Điểm $I$ cần tìm nằm ở chính giữa của cung nhỏ $DC$).*

*Tiếp tục mở rộng bài toán 12 sang hình ngũ giác đều ta có bài toán dưới đây.*

**Bài toán 14.** *Cho ngũ giác đều $ABCDE$ nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên cung nhỏ $BA$. Tìm vị trí của $M$ để tổng các khoảng cách từ $M$ tới các đỉnh, các cạnh và các đường chéo của nó đạt giá trị lớn nhất.*

**Nhận xét.** Nếu bài toán này đứng độc lập thì việc tìm lời giải cho nó sẽ không hề dễ dàng! Để giải quyết bài toán này ta sẽ dựa vào các cách giải của các bài toán trên!

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig11.svg' | relative_url }}" alt="Hình vẽ Bài toán 14">
</figure>

Ta chia ngũ giác đã cho thành hai phần:

Phần thứ nhất là tam giác cân $CDE$, phần thứ hai là hình thang cân $ABCE$. Áp dụng bài toán 6 và bài toán 12 (lưu ý rằng tổng khoảng cách hình chiếu của $M$ lên hai cạnh $AD$ và $BD$ là lớn nhất khi $M$ trùng với $G$ — điểm chính giữa của cung nhỏ $AB$, đây cũng chính là việc áp dụng bài toán 6) ta tìm được vị trí của điểm $M$ chính là $G$ — điểm chính giữa của cung nhỏ $AB$.

*(Nếu thay giả thiết ngũ giác đều bởi lục giác đều của bài toán trên thì cách giải trên vẫn áp dụng được).*

*Từ việc giải các bài toán trên, ta có thể giải được hai bài toán dưới đây.*

### Bài toán tổng quát

**Bài toán 15.** *Cho đa giác đều $A_1 A_2 A_3 \dots A_n$ ($n \ge 3, n \in \mathbb{N}^*$). $M$ là điểm di động trên cung nhỏ $A_1 A_2$. Xác định vị trí của điểm $M$ để tổng $\displaystyle\sum_{i=1}^{n} MA_i$ đạt giá trị lớn nhất.*

**Bài toán 16 (Mở rộng hơn bài 15).** *Cho đa giác đều $A_1 A_2 A_3 \dots A_n$ ($n \ge 3, n \in \mathbb{N}^*$), $M$ là điểm di động trên cung nhỏ $A_1 A_2$. Xác định vị trí của điểm $M$ để tổng các khoảng cách từ $M$ đến các đỉnh, các cạnh và các đường chéo của đa giác là lớn nhất?*

*(Nếu thay giả thiết đa giác đều $A_1 A_2 A_3 \dots A_n$ ($n \ge 3, n \in \mathbb{N}^*$) bởi giả thiết đa giác $A_1 A_2 A_3 \dots A_n$ nội tiếp đường tròn và có ít nhất một trục đối xứng thì bài toán vẫn đúng).*

*Nối một nhịp cầu sang bất đẳng thức đại số ta có được một số bài toán sau.*

**Bài toán 17.** *Cho các số thực $x_i, y_i$ ($i = \overline{1, n}$, $n$ nguyên dương) thỏa mãn điều kiện*
$$\begin{cases} x_i^2 + y_i^2 = 4 \\ x_i \in [-\sqrt{3}; \sqrt{3}] \\ y_i \in [-2; -1] \end{cases}$$
*Chứng minh rằng*
$$\sum_{i=1}^{n} \left( \sqrt{8 + 2(x_i\sqrt{3} + y_i)} + \sqrt{8 - 2(x_i\sqrt{3} - y_i)} \right) \le 4n.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig12.svg' | relative_url }}" alt="Hình vẽ Bài toán 17">
</figure>

Trên mặt phẳng tọa độ $Oxy$ ta vẽ đường tròn $(O; 2)$, có phương trình $x^2 + y^2 = 4$.

Từ điều kiện bài toán cho, ta có thể chọn các điểm $M_i(x_i; y_i)$, $i = \overline{1, n}$ (hình vẽ). Khi đó ta có $x_i^2 + y_i^2 = 4$. Trên đường tròn ta lấy các điểm $B(-\sqrt{3}; -1)$; $C(\sqrt{3}; -1)$; $G(0; -2)$; khi đó các điểm $M_i$ ($i = \overline{1, n}$) nằm trên cung nhỏ $BC$ thỏa mãn điều kiện:
$$\begin{cases} x_i^2 + y_i^2 = 4 \\ x_i \in [-\sqrt{3}; \sqrt{3}] \\ y_i \in [-2; -1] \end{cases}$$
Dễ thấy:
$$M_i B = \sqrt{(x_i + \sqrt{3})^2 + (y_i + 1)^2} = \sqrt{x_i^2 + 3 + 2x_i\sqrt{3} + y_i^2 + 2y_i + 1} = \sqrt{8 + 2(x_i\sqrt{3} + y_i)} \quad (i = \overline{1, n}).$$
Tương tự ta có:
$$M_i C = \sqrt{8 - 2(x_i\sqrt{3} - y_i)} \quad (i = \overline{1, n}); \qquad GB = 2; \quad GC = 2.$$
Áp dụng Nhận xét 2 ta có:
$$\sum_{i=1}^{n} (M_i B + M_i C) \le n(GB + GC)$$
$$\Leftrightarrow \sum_{i=1}^{n} \left( \sqrt{8 + 2(x_i\sqrt{3} + y_i)} + \sqrt{8 - 2(x_i\sqrt{3} - y_i)} \right) \le 4n.$$

**Lưu ý.** $BC = 2\sqrt{3}$ chính là độ dài cạnh của tam giác đều nội tiếp đường tròn $(O; 2)$ nên nếu áp dụng Nhận xét 1 ta cũng có được điều cần chứng minh. Dấu bằng xảy ra khi các điểm $M_i$ ($i = \overline{1, n}$) trùng với $G$, khi đó $x_i = 0; y_i = -2$ ($i = \overline{1, n}$).

*Hoàn toàn tương tự ta giải được bài toán dưới đây:*

**Bài toán 18 (Tổng quát của bài toán 17).** *Với $k$ là số thực dương cho trước và các số thực $x_i, y_i$ ($i = \overline{1, n}$, $n$ nguyên dương) thỏa mãn điều kiện*
$$\begin{cases} x_i^2 + y_i^2 = k^2; \; x_i \in \left[\dfrac{-k\sqrt{3}}{2}; \dfrac{k\sqrt{3}}{2}\right] \\ y_i \in \left[-k; \dfrac{-k}{2}\right] \end{cases}$$
*Chứng minh rằng*
$$\sum_{i=1}^{n} \left( \sqrt{2k^2 + k(x_i\sqrt{3} + y_i)} + \sqrt{2k^2 - k(x_i\sqrt{3} - y_i)} \right) \le 2kn.$$

**Bài toán 19.** *Với $k$ là số thực dương cho trước và các số thực $a, b, c, d$ thỏa mãn điều kiện*
$$\begin{cases} a^2 + b^2 = c^2 + d^2 = k^2; \; a \in \left[\dfrac{-k\sqrt{3}}{2}; \dfrac{k\sqrt{3}}{2}\right] \\ b \in \left[-k; \dfrac{-k}{2}\right]; \; c \in \left[\dfrac{-k\sqrt{15}}{4}; \dfrac{k\sqrt{15}}{4}\right]; \; d \in \left[-k; \dfrac{-k}{4}\right] \end{cases}$$
*Chứng minh rằng:*
$$\sqrt{4k^2 + 2k(a\sqrt{3} + b)} + \sqrt{4k^2 - 2k(a\sqrt{3} - b)} + \sqrt{4k^2 + k(c\sqrt{15} + d)} + \sqrt{4k^2 - k(c\sqrt{15} - d)} \le 2k(\sqrt{2} + \sqrt{3}).$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig13.svg' | relative_url }}" alt="Hình vẽ Bài toán 19">
</figure>

Trên mặt phẳng tọa độ $Oxy$ ta vẽ đường tròn $(O; k)$, có phương trình $x^2 + y^2 = k^2$. Từ điều kiện bài toán cho, ta có thể chọn các điểm $M(a; b)$; $I(c; d)$ trên đường tròn (hình vẽ) thỏa mãn $a^2 + b^2 = c^2 + d^2 = k^2$. Trên đường tròn ta lấy các điểm:
$$B\left(\frac{-k\sqrt{3}}{2}; \frac{-k}{2}\right); \quad C\left(\frac{k\sqrt{3}}{2}; \frac{-k}{2}\right); \quad E\left(\frac{-k\sqrt{15}}{4}; \frac{-k}{4}\right); \quad F\left(\frac{k\sqrt{15}}{4}; \frac{-k}{4}\right); \quad G(0; -k).$$
Khi đó các điểm $M, I$ lần lượt nằm trên các cung nhỏ $BC, EF$ thỏa mãn điều kiện:
$$\begin{cases} a^2 + b^2 = c^2 + d^2 = k^2; \; a \in \left[\dfrac{-k\sqrt{3}}{2}; \dfrac{k\sqrt{3}}{2}\right] \\ b \in \left[-k; \dfrac{-k}{2}\right]; \; c \in \left[\dfrac{-k\sqrt{15}}{4}; \dfrac{k\sqrt{15}}{4}\right]; \; d \in \left[-k; \dfrac{-k}{4}\right] \end{cases}$$
Dễ thấy:
$$MB = \sqrt{\left(a + \frac{k\sqrt{3}}{2}\right)^2 + \left(b + \frac{k}{2}\right)^2} = \sqrt{a^2 + b^2 + k(a\sqrt{3} + b) + k^2} = \sqrt{2k^2 + k(a\sqrt{3} + b)}.$$
Tương tự ta có:
$$MC = \sqrt{2k^2 - k(a\sqrt{3} - b)}; \quad IE = \sqrt{2k^2 + \frac{k}{2}(c\sqrt{15} + d)}; \quad IF = \sqrt{2k^2 - \frac{k}{2}(c\sqrt{15} - d)};$$
$$GB = k; \quad GC = k; \quad GF = GE = \frac{k\sqrt{6}}{2}.$$
Áp dụng Nhận xét 2 ta có:
$$MB + MC + IE + IF \le GB + GC + GE + GF$$
$$\Leftrightarrow \sqrt{2k^2 + k(a\sqrt{3} + b)} + \sqrt{2k^2 - k(a\sqrt{3} - b)} + \sqrt{2k^2 + \frac{k}{2}(c\sqrt{15} + d)} + \sqrt{2k^2 - \frac{k}{2}(c\sqrt{15} - d)} \le k(2 + \sqrt{6})$$
$$\Leftrightarrow \sqrt{4k^2 + 2k(a\sqrt{3} + b)} + \sqrt{4k^2 - 2k(a\sqrt{3} - b)} + \sqrt{4k^2 + k(c\sqrt{15} + d)} + \sqrt{4k^2 - k(c\sqrt{15} - d)} \le 2k(\sqrt{2} + \sqrt{3}) \quad (\text{đpcm}).$$

**Bài toán 20.** *Với $k$ là số thực dương cho trước và các số thực $a, b, c, d$ thỏa mãn điều kiện*
$$\begin{cases} a^2 + b^2 = c^2 + d^2 = k^2; \; a, d \in \left[\dfrac{-k\sqrt{3}}{2}; \dfrac{k\sqrt{3}}{2}\right] \\ b, c \in \left[-k; \dfrac{-k}{2}\right] \end{cases}$$
*Chứng minh rằng:*
$$\sqrt{2k^2 + k(a\sqrt{3} + b)} + \sqrt{2k^2 - k(a\sqrt{3} - b)} + \sqrt{2k^2 + k(c + d\sqrt{3})} + \sqrt{2k^2 + k(c - d\sqrt{3})} \le 4k.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art01-fig14.svg' | relative_url }}" alt="Hình vẽ Bài toán 20">
</figure>

Trên mặt phẳng tọa độ $Oxy$ ta vẽ đường tròn $(O; k)$, có phương trình $x^2 + y^2 = k^2$. Từ điều kiện bài toán cho, ta có thể chọn các điểm $M(a; b)$; $P(c; d)$ trên đường tròn (hình vẽ) thỏa mãn $a^2 + b^2 = c^2 + d^2 = k^2$. Trên đường tròn ta lấy các điểm:
$$B\left(\frac{-k\sqrt{3}}{2}; \frac{-k}{2}\right); \quad C\left(\frac{k\sqrt{3}}{2}; \frac{-k}{2}\right); \quad E\left(\frac{-k}{2}; \frac{-k\sqrt{3}}{2}\right); \quad F\left(\frac{-k}{2}; \frac{k\sqrt{3}}{2}\right); \quad G(0; -k); \quad N(-k; 0).$$
Khi đó các điểm $M, P$ lần lượt nằm trên các cung nhỏ $BC, EF$ thỏa mãn điều kiện:
$$\begin{cases} a^2 + b^2 = c^2 + d^2 = k^2; \; a, d \in \left[\dfrac{-k\sqrt{3}}{2}; \dfrac{k\sqrt{3}}{2}\right] \\ b, c \in \left[-k; \dfrac{-k}{2}\right] \end{cases}$$
Dễ thấy:
$$MB = \sqrt{\left(a + \frac{k\sqrt{3}}{2}\right)^2 + \left(b + \frac{k}{2}\right)^2} = \sqrt{a^2 + b^2 + k(a\sqrt{3} + b) + k^2} = \sqrt{2k^2 + k(a\sqrt{3} + b)}.$$
Tương tự ta có:
$$MC = \sqrt{2k^2 - k(a\sqrt{3} - b)}; \quad PE = \sqrt{2k^2 + k(c + d\sqrt{3})}; \quad PF = \sqrt{2k^2 + k(c - d\sqrt{3})};$$
$$GB = GC = NF = NE = k.$$
Áp dụng Nhận xét 2 ta có:
$$MB + MC + PE + PF \le GB + GC + NE + NF$$
$$\Leftrightarrow \sqrt{2k^2 + k(a\sqrt{3} + b)} + \sqrt{2k^2 - k(a\sqrt{3} - b)} + \sqrt{2k^2 + k(c + d\sqrt{3})} + \sqrt{2k^2 + k(c - d\sqrt{3})} \le 4k.$$

**Lời kết.** Vì khuôn khổ của bài viết là có hạn nên tác giả xin dừng lại ở đây. Vẫn còn đó những chân trời rộng mở dành cho bạn đọc khai thác và phát triển thêm bài viết này! Chẳng hạn: Trong bất đẳng thức hình học ta có thể gắn Nhận xét 1, Nhận xét 2 với một số hình có cùng tính chất để được những bài toán đẹp hơn, phức tạp hơn. Trong bất đẳng thức đại số ta có thể gắn Nhận xét 1, Nhận xét 2 với một số cung tròn trên một đường tròn hoặc nhiều đường tròn thì ta cũng có được nhiều bài toán thú vị hơn! Và cũng vẫn còn đó những trăn trở của tác giả bài viết: như một lẽ thường tình, nếu ta thay giả thiết của các bài toán trên là các đa giác không đều thì tôi tin chắc rằng vẫn tồn tại vị trí của các điểm $M, I$ để tổng các khoảng cách của nó tới các đỉnh, các cạnh, các đường chéo của đa giác là lớn nhất, dẫu biết rằng điểm cần xác định không còn là điểm chính giữa của cung mà nó chạy trên đó nữa! Bài toán này thực sự không dễ với bản thân tôi, hy vọng rằng bạn đọc trên TH&TT sẽ sớm giải quyết được nó!

*(Các bài toán không trích dẫn là do người viết tự sáng tác, trừ bài toán mở đầu).*
