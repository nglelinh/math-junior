---
layout: thtt_article
title: "Chứng minh hai đường tròn tiếp xúc nhau"
slug: "chung-minh-hai-duong-tron-tiep-xuc-nhau"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An) – Lê Văn Tuấn (GV THCS Bạch Liêu, H. Yên Thành, Nghệ An)"
issue: 578
month: 8
year: 2025
magazine_pages: "1–8"
pages: "1–8"
lang: vi
permalink: /thtt/578/chung-minh-hai-duong-tron-tiep-xuc-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong chương trình GDPT 2018, hai đường tròn $$(O; R)$$ và $$(O'; r)$$ ($$R > r$$) tiếp xúc ngoài khi $$OO' = R + r$$ và tiếp xúc trong khi $$OO' = R - r$$. Tuy nhiên, trong nhiều bài toán hình học thi học sinh giỏi và tuyển sinh lớp 10 chuyên, việc tính $$OO'$$ trực tiếp rất khó. Ta sử dụng dấu hiệu tiếp tuyến chung sau:

**Bài toán 1.** *Cho hai đường tròn $$(O; R)$$ và $$(O'; r)$$ ($$R > r$$) có chung điểm $$A$$. Nếu tiếp tuyến tại $$A$$ của $$(O; R)$$ cũng là tiếp tuyến tại $$A$$ của $$(O'; r)$$ thì hai đường tròn tiếp xúc nhau tại $$A$$.*

**Chứng minh.** Gọi $$Ax$$ là tiếp tuyến chung tại $$A$$. Khi đó $$OA \perp Ax$$ và $$O'A \perp Ax$$, nên $$O, A, O'$$ thẳng hàng, suy ra $$OO' = R + r$$ hoặc $$OO' = R - r$$.

Ta sử dụng thêm bốn kết quả cơ bản về góc tạo bởi tia tiếp tuyến và dây cung cùng hai dấu hiệu nhận biết tứ giác nội tiếp:
1. Góc $$\widehat{BAx}$$ tạo bởi tia tiếp tuyến $$Ax$$ và dây cung $$AB$$ có số đo bằng nửa số đo cung bị chắn $$\widehat{AnB}$$.
2. Ngược lại, nếu $$\widehat{BAx} = \dfrac{1}{2}\text{sđ}\widehat{AnB}$$ (cung $$AnB$$ nằm trong góc) thì $$Ax$$ là tia tiếp tuyến của đường tròn tại $$A$$.
3. Tứ giác có hai đỉnh kề nhau cùng nhìn cạnh chứa hai đỉnh còn lại dưới hai góc bằng nhau thì nội tiếp.
4. Tứ giác có tổng hai góc đối bằng $$180^\circ$$ thì nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig01.svg' | relative_url }}" alt="Hình 1.1, 1.2, 1.3 — Góc tạo bởi tia tiếp tuyến và dây cung">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig02.svg' | relative_url }}" alt="Hình 2, 3, 4 — Dấu hiệu nhận biết tứ giác nội tiếp">
</figure>

## Một số bài toán áp dụng

**Bài toán 2.** *Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, $$D$$ là chân phân giác trong góc $$A$$. Đường tròn $$(O_1)$$ tiếp xúc với $$DA, DB$$ và tiếp xúc trong với $$(O)$$; đường tròn $$(O_2)$$ tiếp xúc với $$DC, DA$$ và tiếp xúc trong với $$(O)$$. Chứng minh $$(O_1)$$ tiếp xúc với $$(O_2)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig03.svg' | relative_url }}" alt="Hình 5 — Bài toán 2">
</figure>

**Lời giải.** Gọi $$E, F, G$$ lần lượt là tiếp điểm của $$(O_1)$$ với $$AD, BD$$ và $$(O)$$; $$I$$ là giao điểm thứ hai của $$AD$$ với $$(O)$$. Vì $$O, O_1, G$$ thẳng hàng và $$FO_1 \perp BC$$, $$IO \perp BC$$ nên $$\widehat{GO_1F} = \widehat{GOI}$$, suy ra $$\triangle GO_1F \sim \triangle GOI$$, dẫn đến $$G, F, I$$ thẳng hàng.

Ta có $$\widehat{FBI} = \dfrac{1}{2}\text{sđ}\widehat{IC} = \dfrac{1}{2}\text{sđ}\widehat{IB} = \widehat{BGI}$$, nên $$\triangle IBF \sim \triangle IGB \Rightarrow IB^2 = IF \cdot IG$$. Mặt khác $$\triangle IEF \sim \triangle IGE \Rightarrow IE^2 = IF \cdot IG$$, do đó $$IE^2 = IB^2 = IC^2$$. Gọi $$E'$$ là tiếp điểm của $$(O_2)$$ với $$AD$$; tương tự có $$IE'^2 = IC^2 \Rightarrow E \equiv E'$$. Vậy $$IE$$ là tiếp tuyến chung của $$(O_1)$$ và $$(O_2)$$, nên hai đường tròn tiếp xúc nhau tại $$E$$.

**Bài toán 3** *(TS 10 chuyên Bà Rịa – Vũng Tàu, 2024–2025).* *Cho tam giác nhọn $$ABC$$ ($$AB < AC$$) nội tiếp $$(O)$$, hai đường cao $$BD, CE$$ cắt nhau tại $$H$$. Các tiếp tuyến tại $$B, C$$ của $$(O)$$ cắt nhau tại $$F$$; $$FB, FC$$ lần lượt cắt $$DE$$ tại $$M, N$$; $$I$$ là trung điểm $$BC$$.*
*a) Chứng minh $$ME = MB$$ và $$MI$$ là phân giác $$\widehat{FMN}$$.*
*b) Đường tròn $$(ADE)$$ cắt $$(O)$$ tại $$K \neq A$$. Chứng minh $$H, I, K$$ thẳng hàng.*
*c) Chứng minh $$F, M, N, K$$ cùng thuộc một đường tròn $$(S)$$.*
*d) Chứng minh $$(S)$$ tiếp xúc với $$(O)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig04.svg' | relative_url }}" alt="Hình 6 — Bài toán 3">
</figure>

**Hướng dẫn giải câu c, d.**
c) Do $$ME = MB$$ và $$MI$$ là phân giác $$\widehat{BME}$$ nên $$MI \perp AB \Rightarrow MI \parallel CE \Rightarrow \widehat{BIM} = \widehat{BCH}$$, đồng thời $$\widehat{BHC} = \widehat{MBI}$$. Do đó $$\triangle MBI \sim \triangle BHC \Rightarrow \widehat{BMI} = \widehat{HBC}$$ (1). Lại có $$ID$$ là tiếp tuyến của $$(ADE)$$ nên $$IH \cdot IK = ID^2 = IB^2 \Rightarrow \triangle IBH \sim \triangle IKB \Rightarrow \widehat{IBH} = \widehat{IKB}$$ (2). Từ (1), (2) suy ra $$KMBI$$ nội tiếp, tương tự $$KNCI$$ nội tiếp, nên $$\widehat{KMB} + \widehat{KNC} = 180^\circ$$, tức $$KMFN$$ nội tiếp.

d) Gọi $$X$$ là giao điểm thứ hai của $$FK$$ với $$(O)$$. Từ $$FI \cdot FO = FX \cdot FK$$ suy ra $$OKXI$$ nội tiếp, dẫn đến $$\widehat{CKI} = \widehat{BCX} = \widehat{BKX}$$. Kết hợp $$\widehat{IKC} = \widehat{BKM}$$ suy ra $$KB$$ là phân giác $$\widehat{MKF}$$. Gọi $$T = KM \cap (O)$$, từ $$MB^2 = MT \cdot MK$$ suy ra $$\triangle KTB \sim \triangle KBF \Rightarrow \widehat{TBK} = \widehat{MFK}$$. Kẻ tiếp tuyến $$KP$$ của $$(O)$$ thì $$\widehat{PKT} = \widehat{TBK} = \widehat{MFK}$$, nên $$KP$$ cũng là tiếp tuyến của $$(S)$$. Vậy $$(S)$$ tiếp xúc với $$(O)$$ tại $$K$$.

**Bài toán 4** *(TS 10 chuyên Lạng Sơn, 2024–2025).* *Từ điểm $$A$$ ngoài $$(O)$$ kẻ tiếp tuyến $$AB$$ ($$B$$ là tiếp điểm) và cát tuyến $$d$$ cắt $$(O)$$ tại $$M, N$$ ($$M$$ nằm giữa $$A, N$$; $$O, B$$ khác phía so với $$d$$). Kẻ $$BH \perp AO$$ ($$H \in AO$$). Đường tròn $$(OMN)$$ cắt $$AB$$ tại $$P, Q$$ và cắt $$HB$$ tại $$D \neq H$$. Gọi $$R$$ là trung điểm $$BD$$. Chứng minh $$(PQR)$$ tiếp xúc với $$(O)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig05.svg' | relative_url }}" alt="Hình 7 — Bài toán 4">
</figure>

**Lời giải.** Kéo dài $$BH$$ cắt $$(O)$$ tại $$C$$, thì $$AC$$ là tiếp tuyến của $$(O)$$. Từ $$AH \cdot AO = AB^2 = AM \cdot AN$$ suy ra $$HONM$$ nội tiếp, nên $$D, Q, N, O, H, M, P$$ cùng thuộc một đường tròn. Suy ra $$BH \cdot BD = BQ \cdot BP$$, mà $$BD = 2BR$$ và $$2BH = BC$$ nên $$BR \cdot BC = BQ \cdot BP \Rightarrow \triangle RBP \sim \triangle QBC$$, do đó $$PRQC$$ nội tiếp. Mặt khác $$AP \cdot AQ = AH \cdot AO = AC^2 \Rightarrow \triangle PAC \sim \triangle CAQ \Rightarrow \widehat{ACP} = \widehat{AQC}$$, nên $$AC$$ là tiếp tuyến của $$(PQC) \equiv (PQR)$$. Vậy $$(PQR)$$ và $$(O)$$ có chung tiếp tuyến $$AC$$ tại $$C$$, nên tiếp xúc nhau.

**Bài toán 5** *(TS 10 chuyên KHTN Hà Nội, vòng 2, 2022).* *Cho tam giác $$ABC$$ nhọn, không cân, nội tiếp $$(O)$$. Điểm $$P$$ nằm trong tam giác; $$E, F$$ là hình chiếu của $$P$$ lên $$CA, AB$$. Giả sử $$BCEF$$ nội tiếp đường tròn $$(K)$$.*
*a) Chứng minh $$AP \perp BC$$.*
*b) Chứng minh $$AP = 2OK$$.*
*c) Đường thẳng qua $$P$$ vuông góc với $$AP$$ cắt $$(O)$$ tại $$Q, R$$. Chứng minh đường tròn $$(A; AP)$$ tiếp xúc với đường tròn $$(KQR)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig06.svg' | relative_url }}" alt="Hình 8 — Bài toán 5">
</figure>

**Lời giải.**
a) Vì $$BCEF$$ và $$AEPF$$ nội tiếp nên $$\widehat{FAP} + \widehat{ABC} = \widehat{FEP} + \widehat{AEF} = 90^\circ \Rightarrow AP \perp BC$$.

b) Gọi $$I$$ là trung điểm $$AP$$, $$AX$$ là đường kính $$(O)$$. Ta có $$IK \perp EF$$ và $$OA \perp EF \Rightarrow IK \parallel OA$$, lại có $$OK \parallel AI$$ nên $$AIKO$$ là hình bình hành, suy ra $$2OK = 2AI = AP$$.

c) Vì $$AP = 2OK$$, $$AP \parallel OK$$, $$AO = OX$$ nên $$K$$ là trung điểm $$PX$$. Gọi $$H$$ là giao điểm $$(O)$$ và đường tròn đường kính $$AP$$ thì $$H, P, X$$ thẳng hàng. Lấy $$T$$ đối xứng $$P$$ qua $$H$$ thì $$AP = AT$$. Kẻ tiếp tuyến tại $$T$$ của $$(A; AP)$$ cắt $$QR$$ tại $$S$$. Ta có $$PR \cdot PQ = PX \cdot PH = PK \cdot PT$$, nên $$TRKQ$$ nội tiếp. Đồng thời $$SR \cdot SQ = SH \cdot SA = ST^2 \Rightarrow \widehat{STR} = \widehat{SQT}$$, nên $$ST$$ cũng là tiếp tuyến của $$(KQR)$$. Vậy $$(A; AP)$$ và $$(KQR)$$ tiếp xúc nhau tại $$T$$.

**Bài toán 6.** *Cho tam giác nhọn $$ABC$$ ngoại tiếp $$(I)$$ với các tiếp điểm $$D, E, F$$ trên $$BC, CA, AB$$. Đường cao $$AH$$ có trung điểm $$K$$; $$DK$$ cắt $$(I)$$ tại $$L$$. Các phân giác ngoài góc $$B, C$$ cắt nhau tại $$J$$. Chứng minh $$(I)$$ tiếp xúc với $$(BLC)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig07.svg' | relative_url }}" alt="Hình 9 — Bài toán 6">
</figure>

**Lời giải.** Gọi $$K' = JD \cap AH$$, $$P = AJ \cap BC$$. Áp dụng định lý Menelaus cho $$\triangle AHP$$ kết hợp $$\dfrac{IP}{AI} = \dfrac{JP}{JA}$$ và $$\dfrac{HD}{PD} = \dfrac{AI}{IP}$$ suy ra $$AK' = HK'$$, tức $$K \equiv K'$$ ($$K, D, J$$ thẳng hàng).

Vì $$\widehat{IBJ} = \widehat{ICJ} = 90^\circ$$ nên $$BICJ$$ nội tiếp. Lấy $$T \in BC$$ sao cho $$TL$$ là tiếp tuyến của $$(I)$$, gọi $$N = IT \cap LD$$. Do $$TI$$ là trung trực $$LD$$ nên $$\widehat{INJ} = 90^\circ \Rightarrow BNIJ$$ và $$BNIC$$ nội tiếp, suy ra $$TN \cdot TI = TB \cdot TC$$. Mà $$TL^2 = TN \cdot TI$$ nên $$TL^2 = TB \cdot TC$$, suy ra $$TL$$ cũng là tiếp tuyến của $$(BLC)$$. Vậy $$(I)$$ tiếp xúc với $$(BLC)$$ tại $$L$$.

**Bài toán 7.** *Cho tam giác nhọn $$ABC$$ ($$AB < AC$$) nội tiếp $$(O)$$, các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$, $$M$$ là trung điểm $$BC$$. Đường tròn $$(J) = (AEF)$$ cắt $$(O)$$ tại $$K \neq A$$; $$AM$$ cắt $$(J)$$ tại $$Q \neq A$$; $$EF \cap AD = P$$; đoạn $$PM$$ cắt $$(J)$$ tại $$N$$.*
*a) Chứng minh $$KF, EQ, BC$$ đồng quy và $$K, P, Q$$ thẳng hàng.*
*b) Chứng minh $$(DMN)$$ và $$(BNC)$$ tiếp xúc nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig08.svg' | relative_url }}" alt="Hình 10 & 11 — Bài toán 7">
</figure>

**Lời giải.**
a) Gọi $$L = AK \cap BC$$ và đường kính $$AG$$ của $$(O)$$. Ta có $$K, H, M, G$$ thẳng hàng và $$H$$ là trực tâm $$\triangle ALM$$, suy ra $$L, H, Q$$ thẳng hàng. Gọi $$I = KF \cap BC$$, từ $$\triangle IFB \sim \triangle ILK$$ và $$\triangle IMK \sim \triangle IFC$$ suy ra $$\dfrac{IM}{IL} = \dfrac{MB}{LC}$$. Tương tự với $$I' = EQ \cap BC$$ ta cũng được $$\dfrac{I'M}{I'L} = \dfrac{MB}{LC}$$, nên $$I \equiv I'$$. Tiếp theo, gọi $$P' = KQ \cap AD$$: do $$QH, QA$$ là phân giác trong và ngoài của $$\triangle DQP'$$ nên $$\dfrac{HP'}{AP'} = \dfrac{HD}{AD} = \dfrac{HP}{AP}$$, suy ra $$P \equiv P'$$.

b) Gọi $$Y = EF \cap JM$$, $$S = JL \cap MN$$. Ta có $$JN^2 = JE^2 = JY \cdot JM = JP \cdot JD = JS \cdot JL \Rightarrow JN \perp LN$$, nên $$LN$$ là tiếp tuyến của $$(J)$$. Do đó $$LN^2 = LK \cdot LA = LD \cdot LM = LB \cdot LC$$, suy ra $$LN$$ là tiếp tuyến chung của $$(DMN)$$ và $$(BNC)$$.

**Bài toán 8.** *Cho tam giác nhọn $$ABC$$ nội tiếp $$(O)$$ với tâm nội tiếp $$I$$. Đường tròn $$(O_1)$$ qua $$C$$ tiếp xúc $$AI$$ tại $$I$$, cắt $$AC$$ tại $$E$$ và cắt $$(O)$$ tại $$H$$ ($$E, H \neq C$$).*
*a) Chứng minh $$EH$$ đi qua trung điểm của $$AI$$.*
*b) Đường tròn $$(O_2)$$ qua $$B$$ tiếp xúc $$AI$$ tại $$I$$, cắt $$AB$$ tại $$F$$ và cắt $$(O)$$ tại $$G$$ ($$G, F \neq B$$). Chứng minh $$(EIF)$$ và $$(GHI)$$ tiếp xúc nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art01-fig09.svg' | relative_url }}" alt="Hình 12 — Bài toán 8">
</figure>

**Lời giải.**
a) Gọi $$K = AI \cap (O)$$ ($$K \neq A$$) thì $$KI = KB = KC$$, suy ra $$KC$$ là tiếp tuyến của $$(O_1)$$. Gọi $$D = HK \cap (O_1)$$ thì $$D \in BC$$. Gọi $$M = EH \cap AI$$: ta có $$\triangle MEA \sim \triangle MAH \Rightarrow MA^2 = MH \cdot ME$$ và $$\triangle MIE \sim \triangle MHI \Rightarrow MI^2 = MH \cdot ME$$, suy ra $$MA = MI$$.

b) Tương tự $$GF$$ đi qua trung điểm $$M$$ của $$AI$$. Ta có $$AE \cdot AC = AI^2 = AF \cdot AB \Rightarrow BFEC$$ nội tiếp, suy ra $$\widehat{EFI} = \dfrac{\widehat{BAC} + \widehat{ABC}}{2}$$. Kẻ tiếp tuyến $$Ix$$ của $$(GHI)$$ thì biến đổi góc cho $$\widehat{EIx} = \dfrac{\widehat{BAC} + \widehat{ABC}}{2} = \widehat{EFI}$$, suy ra $$Ix$$ là tiếp tuyến chung của $$(EIF)$$ và $$(GHI)$$.

## Bài tập vận dụng

**Bài 1** *(TS 10 chuyên Kiên Giang, 2013–2014).* Cho đường tròn $$(O)$$ đường kính $$AB$$, điểm $$M \in \widehat{AB}$$, $$I \in OA$$. Trên nửa mặt phẳng bờ $$AB$$ chứa $$M$$ kẻ hai tia tiếp tuyến $$Ax, By$$. Đường thẳng qua $$M$$ vuông góc $$IM$$ cắt $$Ax$$ tại $$C$$; đường thẳng qua $$I$$ vuông góc $$IC$$ cắt $$By$$ tại $$D$$. Gọi $$E = AM \cap CI$$, $$F = ID \cap MB$$. Chứng minh: a) $$ACMI, MEIF$$ nội tiếp; b) $$EF \parallel AB$$; c) $$C, M, D$$ thẳng hàng; d) $$(CME)$$ và $$(MFD)$$ tiếp xúc nhau tại $$M$$.

**Bài 2** *(TS 10 chuyên KHTN Hà Nội, vòng 1, 2022).* Cho hình chữ nhật $$ABCD$$ ($$AB < AD$$) nội tiếp $$(O)$$. Trên cạnh $$AD$$ lấy $$E, F$$ ($$E$$ giữa $$A, F$$) sao cho $$\widehat{ABE} + \widehat{DCF} = \dfrac{1}{2}\widehat{BOC}$$.
a) Chứng minh $$BE, CF$$ cắt nhau tại một điểm trên $$(O)$$.
b) Đường thẳng qua $$O$$ song song $$BC$$ cắt $$BE, CF$$ tại $$M, N$$. Chứng minh $$\widehat{DAM} + \widehat{ADN} + \dfrac{1}{2}\widehat{AOD} = 180^\circ$$.
c) Dựng hình chữ nhật $$MNPQ$$ sao cho $$NQ \parallel BD$$, $$MP \parallel AC$$. Chứng minh đường tròn ngoại tiếp $$MNPQ$$ tiếp xúc với $$(O)$$.

**Bài 3** *(TS 10 chuyên KHTN Hà Nội, vòng 1, 2020).* Cho tam giác $$ABC$$ cân tại $$A$$ ($$\widehat{BAC} < 90^\circ$$), $$P$$ là giao điểm của $$BE$$ (với $$E$$ trên cạnh) với trung trực $$BC$$, $$K$$ là hình chiếu của $$P$$ lên $$AB$$, $$Q$$ là hình chiếu của $$E$$ lên $$AP$$, $$F = EQ \cap PK$$.
1) Chứng minh $$A, E, P, F$$ cùng thuộc một đường tròn.
2) Gọi $$L = KQ \cap PE$$; chứng minh $$LA \perp LE$$.
3) Gọi $$S = FL \cap AB$$, $$T = KE \cap AL$$, $$R$$ đối xứng $$A$$ qua $$L$$. Chứng minh $$(AST)$$ và $$(BPR)$$ tiếp xúc nhau.

**Bài 4** *(TS 10 chuyên KHTN Hà Nội, vòng 2, 2018).* Cho ngũ giác lồi $$ABCDE$$ nội tiếp $$(O)$$ có $$CD \parallel BE$$, $$P = CE \cap BD$$. Điểm $$M \in BE$$ thỏa $$\widehat{MAB} = \widehat{PAE}$$; $$K \in AC$$ sao cho $$MK \parallel AD$$; $$L \in AD$$ sao cho $$ML \parallel AC$$. Đường tròn $$(KBC)$$ cắt $$BD, CE$$ tại $$Q, S$$.
a) Chứng minh $$K, M, Q$$ thẳng hàng.
b) Đường tròn $$(LDE)$$ cắt $$BD, CE$$ tại $$T, R$$. Chứng minh $$M, S, Q, R, T$$ cùng thuộc một đường tròn.
c) Chứng minh $$(PQR)$$ tiếp xúc với $$(O)$$.
