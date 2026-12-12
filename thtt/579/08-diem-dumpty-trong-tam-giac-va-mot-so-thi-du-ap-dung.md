---
layout: thtt_article
title: "Điểm Dumpty trong tam giác và một số thí dụ áp dụng"
slug: "diem-dumpty-trong-tam-giac-va-mot-so-thi-du-ap-dung"
section: "Phương pháp giải toán"
author: "Nguyễn Trường Sơn (GV THPT chuyên Lương Văn Tụy, Ninh Bình)"
issue: 579
month: 9
year: 2025
magazine_pages: "29–38"
pages: "29–38"
lang: vi
permalink: /thtt/579/diem-dumpty-trong-tam-giac-va-mot-so-thi-du-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong hình học tam giác, bên cạnh trọng tâm, trực tâm, tâm đường tròn nội tiếp hay ngoại tiếp, **điểm Dumpty** là một điểm đặc biệt thú vị với nhiều tính chất đẹp và ứng dụng mạnh trong các bài toán thi học sinh giỏi quốc gia và quốc tế.

## I. Định nghĩa về điểm Dumpty trong tam giác

Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Đường đối trung xuất phát từ đỉnh $$A$$ cắt lại đường tròn $$(O)$$ tại điểm $$L$$. Khi đó trung điểm $$Q_A$$ của đoạn thẳng $$AL$$ được gọi là **điểm $$A$$-Dumpty** trong tam giác $$ABC$$. Các điểm $$B$$-Dumpty, $$C$$-Dumpty được định nghĩa tương tự.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig01.svg' | relative_url }}" alt="Định nghĩa điểm A-Dumpty QA trong tam giác ABC">
</figure>

*Nhận xét.* Từ định nghĩa, $$OQ_A \perp AL$$ nên $$Q_A$$ nằm trên đường tròn đường kính $$AO$$.

## II. Một số tính chất liên quan tới điểm Dumpty

Trong phần này, $$\triangle ABC$$ là tam giác không cân có $$D$$ là trung điểm $$BC$$, $$Q_A$$ là điểm $$A$$-Dumpty, $$L$$ là giao điểm thứ hai của $$AQ_A$$ với $$(O)$$ và $$Q = AL \cap BC$$.

**Tính chất 1.** *$$\widehat{Q_A BA} = \widehat{Q_A AC}$$ và $$\widehat{Q_A CA} = \widehat{Q_A AB}$$.*

*Chứng minh.* Gọi $$K$$ là giao điểm hai tiếp tuyến tại $$A, L$$ của $$(O)$$. Vì tứ giác $$ABLC$$ điều hòa nên $$K \in BC$$. Suy ra $$BQ$$ là đường đối trung của $$\triangle ABL$$, nên $$\widehat{Q_A BA} = \widehat{QBL} = \widehat{LAC} = \widehat{Q_A AC}$$. Tương tự $$\widehat{Q_A CA} = \widehat{BCL} = \widehat{LAB} = \widehat{Q_A AB}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig02.svg' | relative_url }}" alt="Tính chất 1 — Điểm Dumpty QA và tứ giác điều hòa ABLC">
</figure>

*Nhận xét.* (1) Đường tròn $$(\varpi_B) = (Q_A AB)$$ tiếp xúc $$AC$$ tại $$A$$, và $$(\varpi_C) = (Q_A AC)$$ tiếp xúc $$AB$$ tại $$A$$. (2) Ba điểm $$Q_A, O, K$$ thẳng hàng. (3) $$Q_A$$ nằm trên đường tròn $$(BOC)$$.

**Tính chất 2.** *Tồn tại phép vị tự quay tâm $$Q_A$$ biến $$BA$$ thành $$AC$$.*

*Chứng minh.* Từ tính chất 1 có $$\triangle Q_A AC \backsim \triangle Q_A BA$$. Suy ra $$Q_A A^2 = Q_A B \cdot Q_A C$$, $$\frac{Q_A C}{Q_A B} = \left(\frac{AC}{AB}\right)^2 = \frac{QC}{QB}$$, do đó $$Q_A A$$ là phân giác $$\widehat{BQ_A C}$$. Đồng thời $$\triangle BLQ_A, \triangle BCA, \triangle LCQ_A$$ đôi một đồng dạng.

**Tính chất 3.** *Các đường tròn qua $$A$$ tiếp xúc $$BC$$ tại $$B$$ và $$C$$ cắt nhau tại điểm thứ hai $$P_A$$ (điểm $$A$$-Humpty). Khi đó $$Q_A$$ và $$P_A$$ liên hợp đẳng giác trong $$\triangle ABC$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig03.svg' | relative_url }}" alt="Tính chất 3 và 4 — Điểm Humpty PA và điểm Dumpty QA">
</figure>

*Chứng minh.* Ta có $$\widehat{Q_A BA} = \widehat{Q_A AC} = \widehat{BAP_A} = \widehat{CBP_A}$$ và $$\widehat{Q_A CA} = \widehat{Q_A AB} = \widehat{CAP_A} = \widehat{BCP_A}$$, suy ra $$Q_A, P_A$$ liên hợp đẳng giác.

**Tính chất 4.** *Gọi $$P$$ là hình chiếu của $$A$$ trên $$BC$$; $$D, E, F$$ là trung điểm $$BC, CA, AB$$. Khi đó $$Q_A$$ thuộc các đường tròn $$(BPF), (CEP), (OQD)$$ và $$AFQ_A E$$ là tứ giác điều hòa.*

*Chứng minh.* Bằng biến đổi góc định hướng modulo $$\pi$$:
- $$(Q_A B, Q_A F) \equiv (Q_A B, Q_A O) + (Q_A O, Q_A F) \equiv (CB, CO) + (AO, AF) \equiv (BO, BC) + (BA, BO) \equiv (BA, BC) \equiv (PB, PF) \pmod\pi$$, nên $$B, P, F, Q_A$$ đồng viên.
- Tương tự $$C, P, E, Q_A$$ đồng viên.
- $$(Q_A O, Q_A Q) \equiv \frac{\pi}{2} \equiv (DO, DQ) \pmod\pi$$, nên $$O, D, Q, Q_A$$ đồng viên.
- Tứ giác $$AFQ_A E$$ nội tiếp đường tròn đường kính $$AO$$ và $$AQ_A$$ là đường đối trung của $$\triangle AEF$$ nên $$AFQ_A E$$ là tứ giác điều hòa.

*(Hệ quả thú vị để bạn đọc tự chứng minh: $$Q_A$$ là điểm $$P$$-Humpty của $$\triangle PEF$$; $$(BDL)$$ tiếp xúc $$AB$$ tại $$B$$; $$A, O, D, L, K$$ cùng thuộc đường tròn đường kính $$OK$$; $$(QDL)$$ và $$(ABC)$$ tiếp xúc trong tại $$L$$; $$PQ_A \parallel DL$$...)*

**Tính chất 5.** *Đường tròn $$(\varpi_C)$$, đường tròn $$(CEOD)$$ và trung tuyến $$AD$$ đồng quy tại một điểm $$T$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig04.svg' | relative_url }}" alt="Tính chất 5 — Giao điểm T của trung tuyến AD với (CEOD) và (ϖC)">
</figure>

*Chứng minh.* Gọi $$T$$ là giao điểm thứ hai của $$AD$$ với $$(CEOD)$$. Do $$(CEOD)$$ và $$(AEF)$$ đối xứng nhau qua $$OE$$, ta chỉ cần chỉ ra $$\widehat{OET} = \widehat{OEQ_A}$$. Vì $$A, O, D, L$$ đồng viên nên $$\widehat{OAQ_A} = \widehat{OAL} = \widehat{OLA} = \widehat{ODA} = \widehat{ODT} = \widehat{OET}$$. Mặt khác $$A, O, E, Q_A$$ đồng viên nên $$\widehat{OAQ_A} = \widehat{OEQ_A}$$. Suy ra $$T$$ đối xứng $$Q_A$$ qua $$OE$$ và $$T \in (\varpi_C)$$.

**Tính chất 6.** *Đường tròn ngoại tiếp $$\triangle OTQ_A$$ tiếp xúc với $$(\varpi_B)$$.*

*Chứng minh.* Ta có $$\widehat{ABQ_A} + \widehat{Q_A TO} = \widehat{ABQ_A} + \widehat{Q_A TA} + \widehat{OTA} = \widehat{ABQ_A} + \widehat{Q_A CA} + \widehat{OCB} = \widehat{BAC} + \widehat{OCB} = 90^\circ = \widehat{AQ_A O}$$, suy ra đpcm.

**Tính chất 7.** *Cho $$\triangle ABC$$ nhọn, $$Q_A$$ là điểm $$A$$-Dumpty. Gọi $$M, N$$ là tâm nội tiếp $$\triangle ABQ_A, \triangle ACQ_A$$; $$R$$ là bán kính đường tròn ngoại tiếp $$\triangle AMN$$. Khi đó:*

$$\frac{1}{R} = \frac{1}{AB} + \frac{1}{AC} + \frac{1}{AQ_A}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig05.svg' | relative_url }}" alt="Tính chất 7 — Tâm nội tiếp M, N và bán kính R của (AMN)">
</figure>

*Chứng minh.* Gọi $$I$$ là giao điểm thứ hai của $$AQ_A$$ với $$(Q_A MN)$$, $$E = IM \cap Q_A B$$, $$F = IN \cap Q_A C$$. Từ $$\triangle AQ_A B \backsim \triangle CQ_A A$$, suy ra $$\widehat{AQ_A M} = \widehat{CQ_A N} = \widehat{AQ_A N}$$ nên $$IM = IN$$. Lại có $$\widehat{MIN} = 180^\circ - \widehat{MQ_A N} = 180^\circ - \widehat{AQ_A C} = \widehat{BAC} = 2\widehat{MAN}$$, suy ra $$I$$ là tâm $$(AMN)$$.

Từ $$\triangle NQ_A M \backsim \triangle CQ_A A$$ suy ra $$AB \parallel IE$$ và $$AC \parallel IF$$. Khi đó $$\triangle IQ_A M \backsim \triangle FQ_A N \Rightarrow \frac{IM}{FN} = \frac{IQ_A}{FQ_A} = \frac{AQ_A}{CQ_A} = \frac{AB}{CA}$$. Vậy:

$$\frac{R}{AB} + \frac{R}{AC} + \frac{R}{AQ_A} = \frac{IM}{AB} + \frac{IN}{AC} + \frac{IA}{AQ_A} = \frac{NF}{AC} + \frac{IN}{AC} + \frac{IA}{AQ_A} = \frac{IF}{AC} + 1 - \frac{IQ_A}{AQ_A} = \frac{IF}{AC} + 1 - \frac{IF}{AC} = 1.$$

**Tính chất 8.** *Gọi $$X = AB \cap (AP_A C)$$, $$Y = AC \cap (AP_A B)$$; $$M, N$$ là giao điểm thứ hai của $$BC$$ với $$(AQ_A B), (AQ_A C)$$; $$S$$ là giao điểm thứ hai của $$(AMN)$$ với $$(O)$$. Khi đó $$AS \parallel XY$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig06.svg' | relative_url }}" alt="Tính chất 8 — Đường thẳng AS song song XY">
</figure>

*Chứng minh.* Gọi $$O'$$ là tâm $$(AMN)$$, $$K = AB \cap (O')$$, $$H = AC \cap (O')$$. Vì $$OO' \perp AS$$, điều kiện $$AS \parallel XY$$ tương đương $$OO' \perp XY \Leftrightarrow \mathcal{P}_{X/(O')} - \mathcal{P}_{Y/(O')} = \mathcal{P}_{X/(O)} - \mathcal{P}_{Y/(O)} \Leftrightarrow \overline{XA} \cdot \overline{BK} = \overline{YA} \cdot \overline{CH}$$.

Đặt $$BC = a, CA = b, AB = c$$. Dùng phương tích của các tiếp tuyến: $$\overline{XA} = \frac{c^2 - a^2}{\overline{BA}}$$, $$\overline{YA} = \frac{b^2 - a^2}{\overline{CA}}$$, $$\overline{BM} = \frac{b^2 - a^2}{\overline{CB}}$$, $$\overline{CN} = \frac{a^2 - c^2}{\overline{CB}}$$. Từ $$\overline{BK} \cdot \overline{BA} = \overline{BM} \cdot \overline{BN}$$ và $$\overline{CH} \cdot \overline{CA} = \overline{CM} \cdot \overline{CN}$$, tính được:

$$\overline{XA} \cdot \overline{BK} = -\frac{(c^2 - a^2)(b^2 - a^2)}{a^2} = \overline{YA} \cdot \overline{CH}.$$

Suy ra $$AS \parallel XY$$.

**Tính chất 9.** *Gọi $$P_A, Q_A, G, T$$ lần lượt là điểm $$A$$-Humpty, $$A$$-Dumpty, trọng tâm và điểm Lemoine của $$\triangle ABC$$; $$M$$ là trung điểm $$P_A Q_A$$. Khi đó $$M, G, T$$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig07.svg' | relative_url }}" alt="Tính chất 9 — Ba điểm M, G, T thẳng hàng">
</figure>

*Chứng minh.* Gọi $$L$$ đối xứng $$P_A$$ qua $$BC$$, suy ra $$L \in (O)$$ và $$L \in AQ_A$$. Ta có $$\triangle BQ_A L \backsim \triangle BAC \Rightarrow \frac{BQ_A}{BP_A} = \frac{BQ_A}{BL} = \frac{BA}{BC} = \frac{\sin\widehat{GBC}}{\sin\widehat{GBA}}$$. Khi đó trong $$\triangle AP_A Q_A$$:

$$\frac{TQ_A}{TA} \cdot \frac{GA}{GP_A} \cdot \frac{MP_A}{MQ_A} = \frac{BQ_A \sin\widehat{TBQ_A}}{BA \sin\widehat{TBA}} \cdot \frac{BA \sin\widehat{GBA}}{BP_A \sin\widehat{GBP_A}} = \frac{\sin\widehat{GBC}}{\sin\widehat{GBA}} \cdot \frac{\sin\widehat{GBA}}{\sin\widehat{TBA}} \cdot \frac{\sin\widehat{TBQ_A}}{\sin\widehat{GBP_A}} = 1.$$

Theo định lý Menelaus đảo, $$M, G, T$$ thẳng hàng.

## III. Một số thí dụ áp dụng

**Thí dụ 1 (Chọn ĐT HSG QG TP. Hà Nội, 2016–2017).** *Cho $$\triangle ABC$$ nhọn ($$AB < AC$$), trung tuyến $$AM$$ cắt $$(O)$$ tại $$D$$. Gọi $$E = AB \cap CD$$, $$F = AC \cap BD$$; $$(ABF)$$ cắt $$(ACE)$$ tại $$A$$ và $$P$$. Gọi $$(S_1)$$ qua $$B$$ tiếp xúc $$AC$$ tại $$A$$, $$(S_2)$$ qua $$C$$ tiếp xúc $$AB$$ tại $$A$$, $$Q$$ là giao điểm thứ hai của $$(S_1), (S_2)$$. Chứng minh:*

*a) $$A, Q, P$$ thẳng hàng. $$\qquad$$ b) $$\triangle OPQ$$ vuông.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig08.svg' | relative_url }}" alt="Thí dụ 1 — Điểm Dumpty Q và tam giác vuông OPQ">
</figure>

*Lời giải.* a) $$P$$ là điểm Miquel của tứ giác toàn phần $$ABCDEF$$. Theo định lý Brocard, $$OM \perp EF$$. Hơn nữa $$E, P, F$$ thẳng hàng và $$OF^2 - OE^2 = PF^2 - PE^2$$, nên $$OP \perp EF$$. Suy ra $$O, M, P$$ thẳng hàng và $$BC \parallel EF$$. Do đó $$PB, PC$$ là tiếp tuyến của $$(O)$$, tức $$AP$$ là đường đối trung. Mặt khác $$\triangle BAQ \backsim \triangle ACQ$$ nên $$AQ$$ cũng là đường đối trung, vậy $$A, Q, P$$ thẳng hàng.

b) Tứ giác $$OBPC$$ nội tiếp đường tròn đường kính $$OP$$. Tính góc được $$\widehat{BQC} = 360^\circ - \widehat{AQB} - \widehat{AQC} = 2\widehat{CAB} = \widehat{BOC}$$, nên $$Q \in (OBPC)$$, suy ra $$OQ \perp QP$$. *(Lưu ý: $$Q$$ chính là điểm $$A$$-Dumpty của $$\triangle ABC$$.)*

**Thí dụ 2 (USAMO 2008).** *Cho $$\triangle ABC$$ nhọn không cân nội tiếp $$(O)$$. Đường trung trực $$AB, AC$$ cắt trung tuyến $$AM$$ tại $$D, E$$. Gọi $$F = BD \cap CE$$; $$N, P$$ là trung điểm $$AB, AC$$. Chứng minh $$N, F, O, P$$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig09.svg' | relative_url }}" alt="Thí dụ 2 (USAMO 2008) — Bốn điểm N, F, O, P đồng viên">
</figure>

*Lời giải.* Gọi $$Q$$ là điểm $$A$$-Dumpty của $$\triangle ABC$$; $$D' = BQ \cap AM$$, $$E' = CQ \cap AM$$. Ta có $$\widehat{ABQ} = \widehat{QAC} = \widehat{BAD'}$$, nên $$\triangle D'BA$$ cân tại $$D'$$, tức $$D' \equiv D$$. Tương tự $$E' \equiv E$$. Vậy $$F \equiv Q$$, mà điểm $$A$$-Dumpty nằm trên đường tròn đường kính $$AO$$ đi qua $$N, P$$, nên $$N, F, O, P$$ đồng viên.

**Thí dụ 3 (USA TST 2008).** *Cho $$\triangle ABC$$ có trọng tâm $$G$$, $$P$$ di động trên $$BC$$. Lấy $$Q \in AC, R \in AB$$ sao cho $$PQ \parallel AB, PR \parallel AC$$. Chứng minh $$(AQR)$$ luôn đi qua một điểm $$X$$ cố định thỏa mãn $$\widehat{BAG} = \widehat{CAX}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig10.svg' | relative_url }}" alt="Thí dụ 3 (USA TST 2008) — Điểm cố định X là điểm A-Dumpty">
</figure>

*Lời giải.* Chọn $$X$$ là điểm $$A$$-Dumpty của $$\triangle ABC$$. Ta có $$\frac{XB}{XA} = \frac{AB}{CA} = \frac{BR}{AQ}$$ (do $$PQ \parallel AB, PR \parallel AC$$) và $$\widehat{ABX} = \widehat{QAX}$$, suy ra $$\triangle AQX \backsim \triangle BRX$$. Do đó $$\widehat{RXQ} = \widehat{AXB} = 180^\circ - \widehat{RAQ}$$, nên $$AQXR$$ nội tiếp.

**Thí dụ 4 (2013 All-Russian Olympiad).** *Dựng ra ngoài $$\triangle ABC$$ nhọn các hình vuông $$CAKL, CBMN$$. Gọi $$X = CN \cap AK$$, $$Y = CL \cap BM$$; $$P$$ là giao điểm nằm trong $$\triangle ABC$$ của $$(KXN)$$ và $$(LYM)$$; $$S$$ là trung điểm $$AB$$. Chứng minh $$\widehat{ACS} = \widehat{BCP}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig11.svg' | relative_url }}" alt="Thí dụ 4 (All-Russian 2013) — Điểm P là điểm C-Dumpty">
</figure>

*Lời giải.* Gọi $$D = KL \cap MN$$, dễ thấy $$D \in (KXN) \cap (LYM)$$ nên $$DP$$ là trục đẳng phương của hai đường tròn này. Vì $$\triangle ACX \backsim \triangle BCY$$ nên $$CX \cdot CN = CY \cdot CL$$, suy ra $$C$$ thuộc trục đẳng phương $$DP$$. Lại có $$\frac{d(D, AC)}{d(D, BC)} = \frac{AC}{BC}$$ nên $$DP$$ là đường đối trung đỉnh $$C$$, tức $$\widehat{ACS} = \widehat{BCP}$$ (và $$P$$ chính là điểm $$C$$-Dumpty).

**Thí dụ 5 (HSGNB 2018–2019).** *Cho $$\triangle ABC$$ nội tiếp $$(O)$$. Dựng phía ngoài các hình bình hành $$ABMN, ACPQ$$ sao cho $$\triangle ABN \backsim \triangle CAP$$. Gọi $$G = AQ \cap BM$$, $$H = AN \cap CP$$; $$(GMQ)$$ và $$(HNP)$$ cắt nhau tại $$E, F$$ ($$E$$ nằm trong $$(O)$$). Chứng minh: (a) $$E, F, A$$ thẳng hàng; (b) $$B, C, O, E$$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig12.svg' | relative_url }}" alt="Thí dụ 5 (HSGNB 2018–2019) — Điểm E là điểm A-Dumpty">
</figure>

*Lời giải.* a) Đặt $$D = BM \cap CP$$, ta có $$AGDH$$ là hình bình hành và $$ABDC$$ nội tiếp $$(O)$$. Từ $$\triangle ABC \backsim \triangle GAD$$ và $$\triangle ABN \backsim \triangle CAP$$ suy ra $$GA \cdot AQ = AH \cdot AN$$, tức $$A$$ có cùng phương tích với $$(GMQ)$$ và $$(HNP)$$, vậy $$E, F, A$$ thẳng hàng.

b) Giao điểm $$F' = MN \cap PQ$$ thuộc cả hai đường tròn nên $$F' \equiv F$$. Khi đó $$G, H, E$$ thẳng hàng và $$AEBG, AECH$$ nội tiếp, suy ra $$\widehat{BAE} = \widehat{BGE} = \widehat{AHG} = \widehat{ACE}$$. Vậy $$AB$$ tiếp xúc $$(AEC)$$ và $$AC$$ tiếp xúc $$(ABE)$$, nên $$E$$ là điểm $$A$$-Dumpty, suy ra $$B, C, O, E$$ đồng viên.

**Thí dụ 6 (USA TST 2017).** *Cho $$\triangle ABC$$ nhọn không cân nội tiếp $$(O)$$. Tiếp tuyến tại $$A$$ cắt $$BC$$ tại $$T$$. Đường tròn đường kính $$AT$$ cắt $$(OBC)$$ tại $$A_1, A_2$$ ($$OA_1 < OA_2$$). Định nghĩa tương tự $$B_1, C_1$$. Chứng minh $$AA_1, BB_1, CC_1$$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig13.svg' | relative_url }}" alt="Thí dụ 6 (USA TST 2017) — Đồng quy tại điểm Lemoine">
</figure>

*Lời giải.* Kẻ tiếp tuyến tại $$A, B, C$$ cắt nhau tại $$X, Y, Z$$; đường đối trung $$AX$$ cắt $$(O)$$ tại $$D$$, gọi $$M$$ là trung điểm $$AD$$ (điểm $$A$$-Dumpty), $$K$$ là điểm Miquel của tứ giác toàn phần $$ZBCYXT$$. Do $$ABDC$$ điều hòa nên $$O, M, T$$ thẳng hàng, $$M$$ thuộc đường tròn đường kính $$AT$$ và $$TM \cdot TO = TA^2 = TB \cdot TC$$ nên $$M \in (OBC)$$. Tương tự $$K$$ cũng thuộc cả hai đường tròn. Suy ra $$M \equiv A_1, K \equiv A_2$$. Vậy $$AA_1$$ là đường đối trung, nên $$AA_1, BB_1, CC_1$$ đồng quy tại điểm Lemoine.

**Thí dụ 7 (Iran TST 2017).** *Cho điểm $$P$$ nằm trong tứ giác $$ABCD$$ thỏa mãn $$\widehat{BPC} = 2\widehat{BAC}$$, $$\widehat{PCA} = \widehat{PAD}$$, $$\widehat{PDA} = \widehat{PAC}$$. Chứng minh $$\widehat{PBD} = \lvert \widehat{PCA} - \widehat{BCA} \rvert$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig14.svg' | relative_url }}" alt="Thí dụ 7 (Iran TST 2017) — Điểm P là điểm A-Dumpty của tam giác ADC">
</figure>

*Lời giải.* Gọi $$(\omega_1) = (APC), (\omega_2) = (APD)$$, $$Q = PB \cap (\omega_1)$$, $$X = DB \cap (\omega_2)$$, $$Y = DB \cap AQ$$, $$Z = AB \cap (\omega_1)$$. Đặt $$\beta = \widehat{PCA} = \widehat{PAD}$$, $$\theta = \widehat{PDA} = \widehat{PAC}$$.

Ta có $$\widehat{PQA} = \widehat{PCA} = \widehat{PAD} = \widehat{PXD}$$ nên $$PXQY$$ nội tiếp, dẫn đến $$BX \cdot BY = BP \cdot BQ = BZ \cdot BA$$, suy ra $$AXZY$$ nội tiếp. Tính góc được $$\widehat{AZY} = \beta + \theta = \widehat{AZC}$$ và $$\widehat{ZAC} = \widehat{ZAY}$$, nên $$\triangle AZC = \triangle AZY \Rightarrow AC = AY$$, từ đó $$\triangle BAC = \triangle BAY \Rightarrow \widehat{ACB} = \widehat{AYB}$$. Suy ra:

$$\widehat{PBD} = \widehat{QBY} = \lvert \widehat{BQA} - \widehat{BYA} \rvert = \lvert \widehat{PCA} - \widehat{BCA} \rvert.$$

*(Nhận xét: $$P$$ là điểm $$A$$-Dumpty của $$\triangle ADC$$.)*

**Thí dụ 8.** *Cho $$\triangle ABC$$ với $$Z$$ là điểm $$A$$-Dumpty. Gọi $$D, E, F$$ là điểm đối xứng của $$Z$$ qua $$BC, CA, AB$$. Đường tròn Euler của $$\triangle ABC$$ và $$\triangle DEF$$ cắt nhau tại $$X, Y$$. Chứng minh $$A, Z, X, Y$$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art08-fig15.svg' | relative_url }}" alt="Thí dụ 8 — Giao điểm hai đường tròn Euler và điểm Dumpty Z">
</figure>

*Lời giải.* Gọi $$X$$ là trung điểm $$EF$$, $$A_1$$ là trung điểm $$BC$$, $$I$$ là trực tâm $$\triangle DEF$$, $$Y = DI \cap BC$$. Bằng biến đổi góc thấy $$Z$$ là điểm $$D$$-Humpty của $$\triangle DEF$$, nên $$D, Z, X$$ thẳng hàng và $$IZ \perp ZD \Rightarrow IZ \parallel BC$$, suy ra $$Y$$ là trung điểm $$ID$$ thuộc đường tròn Euler của $$\triangle DEF$$. Hơn nữa $$AY$$ là trung trực $$ZI$$ nên $$BC \perp AY$$, suy ra $$Y$$ cũng thuộc đường tròn Euler của $$\triangle ABC$$. Tương tự chứng minh $$X$$ nằm trên đường tròn Euler của $$\triangle ABC$$ (với $$\widehat{HXA} = 90^\circ$$, $$H$$ là trung điểm $$AH'$$). Cuối cùng $$\widehat{ZYA} = \widehat{YZD} = \widehat{ZDY} = 180^\circ - \widehat{ZXA}$$, nên $$AXZY$$ nội tiếp.

## IV. Bài tập tự luyện

1. Cho $$\triangle ABC$$ có tâm nội tiếp $$I$$, tâm ngoại tiếp $$O$$. Lấy $$M \in BC, N \in CA, P \in AB$$ sao cho $$BP = BM = CM = CN$$. Gọi $$X, Y$$ là điểm $$M$$-Humpty và $$M$$-Dumpty của $$\triangle MNP$$. Chứng minh $$IO \parallel XY$$.
2. Cho $$\triangle ABC$$. Gọi $$M_A$$ là trung điểm đoạn nối điểm $$A$$-Humpty và $$A$$-Dumpty; tương tự $$M_B, M_C$$. Chứng minh $$M_A, M_B, M_C$$ thẳng hàng.
3. Cho $$\triangle ABC$$ có các điểm Humpty $$P_A, P_B, P_C$$, các điểm Dumpty $$Q_A, Q_B, Q_C$$, và tâm đường tròn Euler $$N$$. Chứng minh đường tròn ngoại tiếp tam giác tạo bởi ba đường thẳng $$P_A Q_A, P_B Q_B, P_C Q_C$$ đi qua $$N$$.
