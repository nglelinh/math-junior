---
layout: thtt_article
title: "Bổ đề về hai đường tròn tiếp xúc nhau"
slug: "bo-de-ve-hai-duong-tron-tiep-xuc-nhau"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 585
month: 3
year: 2026
magazine_pages: "34–42"
pages: "34–42"
lang: vi
permalink: /thtt/585/bo-de-ve-hai-duong-tron-tiep-xuc-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>
Trong hình học phẳng, các bài toán về hai đường tròn tiếp xúc nhau thường xuyên xuất hiện trong các kỳ thi học sinh giỏi các cấp. Bài viết này khai thác một bổ đề quen thuộc nhưng rất hiệu quả để chứng minh hai đường tròn tiếp xúc nhau.

**Bổ đề.** *Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Gọi $$M, N$$ là hai điểm bất kì nằm trên hai đường đẳng giác tương ứng góc $$\widehat{BAC}$$ sao cho đường thẳng $$MN$$ song song hoặc trùng với đường thẳng $$BC$$ và $$M, N$$ không thuộc đường tròn $$(O)$$. Khi đó, đường tròn ngoại tiếp tam giác $$AMN$$ tiếp xúc với đường tròn $$(O)$$ tại điểm $$A$$. Đặc biệt, nếu hai đường đẳng giác suy biến trùng với $$AB, AC$$ và $$M' \in AB, N' \in AC$$ sao cho $$M'N' \parallel BC$$ ($$M', N' \notin (O)$$) thì đường tròn ngoại tiếp tam giác $$AM'N'$$ vẫn tiếp xúc với đường tròn $$(O)$$ tại điểm $$A$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ Bổ đề — Đường tròn ngoại tiếp tam giác AMN tiếp xúc với (O) tại A">
</figure>

---

**Bài 1 (Iran MO 2021).** *Cho tam giác $$ABC$$ nhọn không cân có $$AD$$ là đường cao và $$H$$ là trực tâm. Gọi $$E$$ là điểm đối xứng của $$H$$ qua điểm $$A$$. Chọn điểm $$X$$ trên đường tròn ngoại tiếp tam giác $$BDE$$ sao cho $$AC \parallel DX$$ và chọn điểm $$Y$$ trên đường tròn ngoại tiếp tam giác $$CDE$$ sao cho $$AB \parallel DY$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$AXY$$ tiếp xúc với đường tròn ngoại tiếp tam giác $$ABC$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ Bài 1 (Iran MO 2021)">
</figure>

**Lời giải.** Gọi $$N, Q, P$$ lần lượt là giao điểm thứ hai của $$AH, BH, CH$$ với $$(ABC)$$. Dễ thấy $$N, P, Q$$ lần lượt là ảnh đối xứng của $$H$$ qua $$BC, AB, AC$$.

Mặt khác $$\overline{HQ} \cdot \overline{HB} = \overline{HA} \cdot \overline{HN} = \overline{HE} \cdot \overline{HD}$$ nên $$Q \in (EDB)$$. Tương tự $$P \in (EDC)$$.

Suy ra $$\widehat{YPC} = \widehat{YDC} = \widehat{ABC} = \widehat{APC}$$ (do $$AB \parallel DY$$), nên $$P, A, Y$$ thẳng hàng. Tương tự $$Q, A, X$$ thẳng hàng. Do đó $$\overline{AP} \cdot \overline{AY} = \overline{AE} \cdot \overline{AD} = \overline{AX} \cdot \overline{AQ}$$, dẫn đến tứ giác $PQYX$ nội tiếp.

Vì $$AP = AH = AQ$$ nên $$\triangle APQ$$ cân tại $$A$$, suy ra $$\widehat{APQ} = \widehat{AQP} = \widehat{PYX}$$, hay $$XY \parallel PQ$$. Áp dụng bổ đề trên, đường tròn $$(AXY)$$ tiếp xúc với $$(ABC)$$ tại $$A$$.

---

**Bài 2.** *Cho tam giác $$ABC$$ nhọn có $$AB < AC$$, nội tiếp đường tròn $$(O)$$. Gọi $$I$$ là trung điểm $$BC$$ và $$H$$ là trực tâm $$\triangle ABC$$; $$BH, CH$$ cắt $$AC, AB$$ tại $$E, F$$ tương ứng. Gọi $$D = EF \cap BC$$; $$T$$ là giao điểm thứ hai của $$AD$$ với $$(O)$$; $$M, N$$ là giao điểm của $$EF$$ với $$(IBT)$$ và $$(ICT)$$ sao cho $$M$$ khác phía $$E$$ đối với $$F$$ và $$N$$ khác phía $$F$$ đối với $$E$$. Chứng minh rằng $$(TMN)$$ tiếp xúc với $$(O)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ Bài 2 — Đường tròn ngoại tiếp tam giác TMN tiếp xúc với (O)">
</figure>

**Lời giải.** Kẻ đường kính $$AS$$ của $$(O)$$. Tứ giác $BHCS$ là hình bình hành nên $$S, I, H, T$$ thẳng hàng. Gọi $$K = AH \cap BC$$, $$P = AH \cap (O)$$. Theo tính chất hàng điểm điều hòa, $$(DK, BC) = -1 \Rightarrow A(TP, BC) = -1$$, nên tứ giác $TBPC$ điều hòa.

Mặt khác $$\widehat{EBI} = \widehat{HAC} = \widehat{ETI}$$ nên $TEIB$ nội tiếp, suy ra $$\widehat{MBT} = \widehat{TEM} = \widehat{TAF}$$, tức $$MB$$ là tiếp tuyến của $$(O)$$. Tương tự $$NC$$ là tiếp tuyến của $$(O)$$, nên $$BM, NC, PT$$ đồng quy tại $$U$$.

Gọi $$V$$ là giao điểm thứ hai của $$TN$$ với $$(O)$$. Ta có $$\widehat{TNU} + \widehat{TMU} = \widehat{TIB} + \widehat{TIC} = 180^\circ$$, nên $UMTN$ nội tiếp. Cùng với $AIKT$ nội tiếp đường tròn đường kính $$AI$$, suy ra $$\widehat{TNU} = \widehat{TIB} = \widehat{TAK} = \widehat{TVP}$$, tức $$NU \parallel PV$$. Áp dụng bổ đề trên, $$(TMN)$$ tiếp xúc với $$(O)$$ tại $$T$$.

---

**Bài 3.** *Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$ có trực tâm $$H$$. Gọi $$D = AH \cap BC$$, $$M$$ là trung điểm $$BC$$; tia $$MH$$ cắt $$(O)$$ tại $$Q$$; qua $$H$$ kẻ đường thẳng song song với $$OA$$ cắt $$BC$$ tại $$T$$. Chứng minh rằng $$(QDT)$$ tiếp xúc với $$(O)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig04.svg' | relative_url }}" alt="Hình vẽ Bài 3 — Đường tròn ngoại tiếp tam giác QDT tiếp xúc với (O)">
</figure>

**Lời giải.** Kẻ đường kính $$AK$$ của $$(O)$$. Hình bình hành $BHCK$ cho $$K, M, H, Q$$ thẳng hàng. Gọi $$O'$$ là tâm $$(HBC)$$ thì $$O'$$ đối xứng $$O$$ qua $$BC$$, nên $$M$$ là trung điểm $$OO'$$ và $$AH \parallel OO'$$, suy ra $$H(AM, OO') = -1$$ $(1)$.

Theo giả thiết $$HT \parallel AO$$ nên $$H(AK, OT) = -1$$, hay $$H(AM, OT) = -1$$ $(2)$. Từ $(1)$ và $(2)$ suy ra $$H, T, O'$$ thẳng hàng. Do đó $$HD, HT$$ đẳng giác trong $$\widehat{BHC}$$; theo định lý Steiner:

$$\frac{\overline{DB}}{\overline{DC}} \cdot \frac{\overline{TB}}{\overline{TC}} = \frac{HB^2}{HC^2} \quad (3).$$

Mặt khác $$\triangle HFB \backsim \triangle HEC \Rightarrow \dfrac{HB}{HC} = \dfrac{BF}{CE}$$ và $$\triangle QFB \backsim \triangle QEC \Rightarrow \dfrac{BF}{CE} = \dfrac{QB}{QC}$$, nên $$\dfrac{HB^2}{HC^2} = \dfrac{QB^2}{QC^2}$$. Kết hợp với $(3)$ và định lý Steiner đảo, $$QD, QT$$ đẳng giác trong $$\widehat{BQC}$$. Áp dụng bổ đề, $$(QDT)$$ tiếp xúc với $$(O)$$ tại $$Q$$.

---

**Bài 4.** *Cho tam giác nhọn $$ABC$$ không cân. Đường tròn $$(O)$$ đi qua $$B, C$$ cắt $$AB, AC$$ tại $$E, F$$ ($$E, F \ne A$$); $$M, N$$ là trung điểm $$BF, CE$$. Giả sử $$EF \cap BC = D$$; $$MN$$ cắt $$AB, AC$$ tại $$X, Y$$. Chứng minh $$AD$$ là tiếp tuyến chung của $$(AMN)$$ và $$(AXY)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig05.svg' | relative_url }}" alt="Hình vẽ Bài 4 — Đường thẳng Gauss-Newton và tiếp tuyến chung AD">
</figure>

**Lời giải.** Gọi $$G = AD \cap CE$$, $$T = AD \cap BF$$, $$L = EC \cap BF$$, $$K$$ là trung điểm $$AD$$. Theo đường thẳng Gauss–Newton của tứ giác toàn phần $BCFE.AD$, các điểm $$K, M, N, X, Y$$ thẳng hàng và $$(DA, GT) = -1$$, suy ra $$B(CE, GL) = -1$$. Do $$N$$ là trung điểm $$CE$$, theo hệ thức Maclaurin: $$\overline{LN} \cdot \overline{LG} = \overline{LC} \cdot \overline{LE}$$. Tương tự $$\overline{LM} \cdot \overline{LT} = \overline{LB} \cdot \overline{LF}$$.

Vì $$\mathcal{P}_{L/(O)} = \overline{LB} \cdot \overline{LF} = \overline{LE} \cdot \overline{LC}$$ nên $$\overline{LN} \cdot \overline{LG} = \overline{LM} \cdot \overline{LT}$$, tức tứ giác $MNTG$ nội tiếp đường tròn $$(w)$$. Suy ra $$\mathcal{P}_{K/(w)} = \overline{KM} \cdot \overline{KN} = \overline{KG} \cdot \overline{KT}$$. Do $$K$$ là trung điểm $$AD$$, hệ thức Newton cho $$KA^2 = \overline{KG} \cdot \overline{KT} = \overline{KM} \cdot \overline{KN}$$, nên $$KA$$ là tiếp tuyến của $$(AMN)$$ $(1)$.

Lại có $$\triangle ABF \backsim \triangle ACE \Rightarrow \dfrac{BA}{BM} = \dfrac{CA}{CN} \Rightarrow \triangle ABM \backsim \triangle ACN \Rightarrow \widehat{BAM} = \widehat{CAN}$$, tức $$AM, AN$$ đẳng giác trong $$\widehat{XAY}$$. Áp dụng bổ đề, $$(AMN)$$ và $$(AXY)$$ tiếp xúc nhau tại $$A$$ $(2)$. Từ $(1), (2)$ suy ra $$AD$$ là tiếp tuyến chung của $$(AMN)$$ và $$(AXY)$$.

---

**Bài 5 (IMO Shortlist 2020).** *Cho tam giác $$ABC$$ ($$AB < AC$$) có tâm nội tiếp $$I$$ và tâm bàng tiếp $$I_a$$ góc $$\widehat{BAC}$$. Đường tròn $$(I)$$ tiếp xúc $$BC$$ tại $$D$$. Gọi $$E = AD \cap BI_a$$, $$F = AD \cap CI_a$$. Chứng minh rằng $$(AID)$$ và $$(I_a EF)$$ tiếp xúc nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig06.svg' | relative_url }}" alt="Hình vẽ Bài 5 (IMO Shortlist 2020)">
</figure>

**Lời giải.** Gọi $$I_b, I_c$$ là các tâm bàng tiếp góc $$B, C$$; $$S = I_b I_c \cap BC$$; $$G$$ là giao điểm thứ hai của $$IC$$ với $$(AID)$$; $$L$$ là điểm Miquel của tứ giác toàn phần $$DCI_a E.FB$$.

Năm điểm $$I, B, L, I_a, C$$ nằm trên đường tròn đường kính $$II_a$$ nên $$\widehat{AIL} = 180^\circ - \widehat{LII_a} = 180^\circ - \widehat{LBI_a} = 180^\circ - \widehat{LDE} = \widehat{ADL}$$, suy ra $AIDL$ nội tiếp.

Lại có $$\widehat{SAI} = \widehat{SDI} = 90^\circ$$ nên $6$ điểm $$S, A, I, D, L, G$$ cùng thuộc đường tròn đường kính $$SI$$. Suy ra $$\widehat{SLI} + \widehat{ILI_a} = 180^\circ$$, tức $$S, L, I_a$$ thẳng hàng.

Mặt khác $$\widehat{I_a LF} = \widehat{I_a EF} = \widehat{FAI_b} - \widehat{I_a I_c I_b} = \widehat{SLD} - \widehat{SCI_a}$$. Vì $$I_a I_b \parallel SG$$ (cùng vuông góc $$IC$$) nên $$\widehat{SCI_a} = \widehat{GSD} = \widehat{GLD}$$, suy ra $$\widehat{I_a LF} = \widehat{SLG}$$, hay $$F, L, G$$ thẳng hàng. Xét $$\triangle LI_a F$$ và $$\triangle GLS$$ có $$SG \parallel FI_a$$, áp dụng bổ đề ta được $$(AID)$$ và $$(I_a EF)$$ tiếp xúc nhau tại $$L$$.

---

**Bài 6 (India EGMO TST 2022).** *Gọi $$I$$ và $$I_a$$ lần lượt là tâm nội tiếp, tâm bàng tiếp góc $$\widehat{BAC}$$ của tam giác $$ABC$$ không cân. $$A'$$ là điểm đối xứng của $$A$$ qua tâm $$O$$ của $$(ABC)$$ và $$L$$ là điểm chính giữa cung $$\widehat{BAC}$$ của $$(O)$$. Hai đường thẳng $$LB$$ và $$LC$$ cắt $$AI$$ tại $$Y$$ và $$Z$$ tương ứng. Chứng minh rằng $$(LYZ)$$ tiếp xúc với $$(A'II_a)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig07.svg' | relative_url }}" alt="Hình vẽ Bài 6 (India EGMO TST 2022)">
</figure>

**Lời giải.** Gọi $$D = AI \cap BC$$; $$K$$ là giao điểm thứ hai của $$AI$$ với $$(O)$$; $$P$$ là giao điểm thứ hai của $$A'D$$ với $$(O)$$; $$X$$ là giao điểm của $$A'D$$ với đường thẳng qua $$L$$ song song $$BC$$; $$E$$ là giao điểm thứ hai của $$LP$$ với $$(II_a A')$$.

Ta có $$\widehat{BYD} = 180^\circ - \widehat{ADB} - \widehat{LBC} = 90^\circ - \widehat{ACB} = \widehat{BAA'} = \widehat{BPD}$$, suy ra $PYDB$ nội tiếp. Tương tự $PZCD$ nội tiếp. Do đó $$\widehat{LXP} = \widehat{PDB} = \widehat{PYB} = \widehat{PZL}$$, suy ra $5$ điểm $$X, Y, Z, L, P$$ cùng thuộc một đường tròn.

Lại có $$\overline{DP} \cdot \overline{DA'} = \overline{DB} \cdot \overline{DC} = \overline{DI} \cdot \overline{DI_a}$$ nên $$PIA'I_a$$ nội tiếp. Vì $$KI = KI_a$$, $$KA' \perp II_a$$ nên $$\triangle IA'I_a$$ cân tại $$A'$$, kết hợp hình chữ nhật $$ALA'K$$ cho $$A'L$$ là tiếp tuyến của $$(IA'I_a)$$. Do đó $$\widehat{PEA'} = \widehat{PI_a A'} = \widehat{PA'L} = \widehat{PLA} + \widehat{ALX} = \widehat{XLP}$$, suy ra $$A'E \parallel XL$$. Áp dụng bổ đề, $$(LYZ)$$ tiếp xúc với $$(A'II_a)$$ tại $$P$$.

---

**Bài 7 (Chọn Đội tuyển Bắc Giang, năm học 2024–2025).** *Cho tam giác $$ABC$$ không cân. Đường tròn nội tiếp $$(I)$$ tiếp xúc $$BC, CA, AB$$ tại $$D, E, F$$. Gọi $$M = IB \cap DE$$, $$N = IC \cap DF$$; $$S, T$$ là trung điểm $$AB, AC$$.*
*a) Chứng minh bốn điểm $$M, N, S, T$$ thẳng hàng.*
*b) Gọi $$J = MN \cap IA$$. Chứng minh đường tròn $$(J; JA)$$ tiếp xúc với $$(DMN)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig08.svg' | relative_url }}" alt="Hình vẽ Bài 7 (Chọn Đội tuyển Bắc Giang 2024–2025)">
</figure>

**Lời giải.**

a) Do $$AD, BE, CF$$ đồng quy tại điểm Gergonne nên $$M(DF, BA) = -1$$. Vì $$BM$$ là đường trung trực của $$DF$$ nên $$BM$$ là phân giác trong $$\widehat{FMD}$$, suy ra $$AM \perp MB$$. Do đó $$\triangle SMB$$ cân tại $$S$$, nên $$\widehat{SMB} = \widehat{SBM} = \widehat{MBC}$$, hay $$SM \parallel BC$$. Tương tự $$TN \parallel BC$$. Vậy $$M, N, S, T$$ thẳng hàng.

b) Gọi $$H$$ là hình chiếu của $$A$$ lên $$BC$$, $$R = AI \cap BC$$. Sáu điểm $$A, N, F, I, M, E$$ thuộc đường tròn đường kính $$AI$$ nên $$\widehat{DEC} = \widehat{ANM} = \widehat{MNH}$$ (vì $$ST$$ là trung trực của $$AH$$), suy ra $$\widehat{HDM} = 180^\circ - \widehat{MNH}$$, tức $HDMN$ nội tiếp.

Vì $$ST$$ là trung trực của $$AH$$ nên $$JA = JR = JH$$, suy ra $$\triangle AHR$$ nội tiếp $$(J)$$. Kẻ $$HN, HM$$ cắt lại $$(J)$$ tại $$Q, P$$. Từ các tứ giác nội tiếp $AMHB$ (tâm $$S$$) và $ANHC$ (tâm $$T$$), tính góc được $$\widehat{PQH} = 90^\circ - \dfrac{\widehat{BCA}}{2} = \widehat{QHB}$$, suy ra $$BC \parallel QP$$, hay $$MN \parallel QP$$. Áp dụng bổ đề, $$(J; JA)$$ tiếp xúc với $$(DMN)$$ tại $$H$$.

---

**Bài 8 (Chọn Đội tuyển Vĩnh Long, năm học 2024–2025).** *Cho tam giác $$ABC$$ nhọn không cân ($$AB < AC$$), đường tròn nội tiếp $$(I)$$ tiếp xúc $$BC, CA, AB$$ tại $$D, E, F$$. Đường thẳng $$AD$$ cắt lại $$(AEF)$$ tại $$M$$. Tiếp tuyến tại $$M$$ của $$(AEF)$$ cắt $$DE, DF$$ tại $$K, G$$. Gọi $$H$$ là trực tâm $$\triangle DKG$$. Chứng minh $$(HGK)$$ tiếp xúc với $$(I)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig09.svg' | relative_url }}" alt="Hình vẽ Bài 8 (Chọn Đội tuyển Vĩnh Long 2024–2025)">
</figure>

**Lời giải.** Gọi $$P, Q$$ là giao điểm thứ hai của $$ME, MF$$ với $$(I)$$; $$PG$$ cắt lại $$(I)$$ tại $$J$$; $$K' = JQ \cap DE$$. Áp dụng định lý Pascal cho $6$ điểm $$\begin{pmatrix} D & P & Q \\ J & F & E \end{pmatrix}$$ ta được $$K', G, M$$ thẳng hàng, suy ra $$K' \equiv K$$, tức $$J, K, Q$$ thẳng hàng.

Ta có:

$$\widehat{GJK} = 180^\circ - \widehat{PDQ} = 180^\circ - (\widehat{FEP} + \widehat{EFQ}) - \widehat{EDF} = 2\widehat{AFE} - \widehat{EDF} = \widehat{EDF} = 180^\circ - \widehat{GHK},$$

dẫn đến tứ giác $JKHG$ nội tiếp. Mặt khác $$\widehat{GMF} = \widehat{FEP} = \widehat{PQF}$$ nên $$PQ \parallel GK$$. Áp dụng bổ đề, $$(HGK)$$ tiếp xúc với $$(I)$$ tại $$J$$.

---

**Bài 9 (IMOC 2021).** *Gọi $$I$$ là tâm nội tiếp (đề in nhầm là ngoại tiếp) tam giác $$ABC$$ và $$I_a$$ là tâm bàng tiếp góc $$\widehat{BAC}$$; $$E = BI \cap AC$$, $$F = CI \cap AB$$; điểm đối xứng của $$I$$ qua $$EF, FI_a, EI_a$$ lần lượt là $$X, Z, Y$$. Chứng minh $$(XYZ)$$ tiếp xúc với $$(ABC)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art07-fig10.svg' | relative_url }}" alt="Hình vẽ Bài 9 (IMOC 2021)">
</figure>

**Lời giải.** Gọi $$L$$ là điểm chính giữa cung $$\widehat{BAC}$$ của $$(O) = (ABC)$$; $$P$$ là giao điểm thứ hai của $$LI$$ với $$(O)$$; $$T, V$$ là giao điểm thứ hai của $$PZ, PY$$ với $$(O)$$; $$X', Y', Z'$$ là trung điểm $$IX, IY, IZ$$; $$I_b, I_c$$ là tâm bàng tiếp góc $$B, C$$.

Do $$I, Y$$ đối xứng qua $$EI_a$$ nên $$\widehat{EYI_a} = \widehat{EII_a} = 180^\circ - \widehat{BII_a} = 90^\circ + \dfrac{\widehat{ACB}}{2} = \widehat{ECI_a}$$, suy ra $$EYCI_a$$ nội tiếp. Từ $6$ điểm $$I_a, B, Z', I, Y', C$$ thuộc đường tròn đường kính $$II_a$$ suy ra $$\widehat{IYC} = 180^\circ - \widehat{IPC}$$, nên $PIYC$ nội tiếp; tương tự $PIZB$ nội tiếp.

Biến đổi góc qua các tứ giác nội tiếp $$AI_c BI, AI_b CI, FX'IZ', EX'IY'$$ cho $$\widehat{TPV} = 180^\circ - \widehat{Z'X'Y'} = 180^\circ - \widehat{ZXY}$$, suy ra $PZXY$ nội tiếp.

Lại có $$\widehat{CBV} = \widehat{CPV} = \widehat{CIY} = \widehat{CBY'}$$ nên $$B, Y', V$$ thẳng hàng; tương tự $$C, Z', T$$ thẳng hàng. Từ đó $$\widehat{Z'Y'B} = \widehat{Z'CB} = \widehat{TVB} \Rightarrow TV \parallel Z'Y' \parallel ZY$$. Áp dụng bổ đề, $$(XYZ)$$ tiếp xúc với $$(O)$$ tại $$P$$.

## Bài tập tự rèn luyện

**Bài 1 (Romania TST 2018).** Cho tam giác $$ABC$$ có $$(w)$$ là đường tròn bàng tiếp góc $$\widehat{BAC}$$, tiếp xúc $$BC, CA, AB$$ tại $$D, E, F$$. Đường tròn $$(AEF)$$ cắt $$BC$$ tại $$P, Q$$. Gọi $$M$$ là trung điểm $$AD$$. Chứng minh $$(MPQ)$$ tiếp xúc với $$(w)$$.

**Bài 2 (Olympic 30/4 lớp 11 năm 2024).** Cho tam giác $$ABC$$ nhọn ($$AB < AC$$) nội tiếp $$(O)$$, trực tâm $$H$$, $$M$$ là trung điểm $$BC$$. Đường tròn $$(HBC)$$ cắt $$AM$$ tại $$K$$; tiếp tuyến tại $$A$$ của $$(O)$$ cắt $$BC$$ tại $$S$$.
a) Chứng minh $$MK \cdot MA = MB^2$$ và $$SA = SK$$.
b) Đường thẳng $$SK$$ cắt $$AB, AC$$ tại $$P, Q$$. Gọi $$T$$ là tâm $$(APQ)$$. Chứng minh $$(TPQ)$$ tiếp xúc với $$(O)$$.

**Bài 3 (Chọn Đội tuyển Kiên Giang, năm học 2024–2025).** Cho tam giác $$ABC$$ có tâm ngoại tiếp $$O$$, tâm nội tiếp $$I$$, $$(I)$$ tiếp xúc $$BC$$ tại $$D$$, đường cao $$AH$$, tâm bàng tiếp $$I_a$$ góc $$A$$, $$J$$ là trung điểm cung $$BC$$ không chứa $$A$$ của $$(O)$$, $$X$$ đối xứng $$J$$ qua $$O$$, $$I_a N \perp BC$$ ($$N \in BC$$), $$(JDN)$$ cắt $$AJ$$ tại $$K$$ ($$K \ne J$$).
a) Gọi $$Q$$ đối xứng $$I$$ qua $$BC$$. Chứng minh $$H, Q, I_a$$ thẳng hàng và $$HK \perp AJ$$.
b) Tia $$JH, JN$$ cắt $$(O)$$ tại $$R, F$$; $$AJ$$ cắt $$XR, BC$$ tại $$E, L$$. Chứng minh $$(JLN)$$ và $$(JEF)$$ tiếp xúc nhau.

**Bài 4 (Chọn Đội tuyển Cần Thơ, năm học 2024–2025).** Cho hai đường tròn $$(O)$$ và $$(O')$$ tiếp xúc ngoài tại $$D$$. Từ điểm $$A \in (O)$$ kẻ hai tiếp tuyến $$AB, AC$$ đến $$(O')$$ ($$B, C \in (O')$$). Gọi $$I = AD \cap BC$$, $$M$$ là trung điểm $$BC$$. Đường tròn đường kính $$AI$$ cắt lại $$(O)$$ tại $$P$$ ($$P \ne A$$).
a) Chứng minh $$AP, IM$$ và tiếp tuyến tại $$D$$ của $$(O)$$ đồng quy.
b) Gọi $$G = PD \cap BC$$. Chứng minh $$(GPM)$$ tiếp xúc với $$(O)$$.
