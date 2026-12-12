---
layout: thtt_article
title: "Vận dụng một tính chất về trực tâm của tam giác vào giải toán"
slug: "van-dung-mot-tinh-chat-ve-truc-tam-cua-tam-giac-vao-giai-toan"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV Trường THCS Hoà Hiếu, Thái Hoà, Nghệ An)"
issue: 584
month: 2
year: 2026
magazine_pages: "1–6"
pages: "1–6"
lang: vi
permalink: /thtt/584/van-dung-mot-tinh-chat-ve-truc-tam-cua-tam-giac-vao-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Có nhiều tính chất liên quan đến trực tâm của tam giác, trong bài viết này tác giả xin trao đổi một tính chất cơ bản về trực tâm của tam giác và ứng dụng của nó trong giải toán.

**Bài toán 1.** *Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Gọi $$K$$ là giao điểm thứ hai của $$AH$$ và $$(O)$$. Chứng minh rằng $$H$$ và $$K$$ đối xứng với nhau qua đường thẳng $$BC$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art01-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Trường hợp tam giác nhọn và tam giác tù">
</figure>

- *Trường hợp 1 ($$\triangle ABC$$ nhọn):* Ta có $$\widehat{KCB} = \widehat{KAB}$$ (cùng chắn cung $$BK$$) và $$\widehat{HCB} = \widehat{KAB}$$ (cùng phụ với $$\widehat{ABC}$$). Suy ra $$\widehat{KCB} = \widehat{HCB}$$, nên $$\triangle DCH = \triangle DCK$$ (g.c.g) $$\Rightarrow HD = KD$$. Vậy $$K$$ đối xứng với $$H$$ qua $$BC$$.
- *Trường hợp 2 ($$\triangle ABC$$ tù, giả sử $$\widehat{BAC} > 90^\circ$$):* $$\widehat{KCB} = \widehat{BAD}$$ (cùng chắn cung $$BK$$), mà tứ giác $$ADCE$$ nội tiếp nên $$\widehat{BAD} = \widehat{HCB}$$. Do đó $$\widehat{KCB} = \widehat{HCB} \Rightarrow \triangle DCH = \triangle DCK \Rightarrow HD = KD$$.
- *Trường hợp 3 ($$\triangle ABC$$ vuông tại $$A$$):* $$A \equiv H \equiv E \equiv F$$, $$K \equiv A$$ (nếu $$AH$$ là đường cao thì $$A$$ là chân đường vuông góc $$H$$ và $$K$$ trùng nhau trên $$(O)$$ theo giới hạn; kết luận hiển nhiên khi $$H$$ đối xứng chính $$K$$).

**Bài toán 2.** *Cho tam giác $$ABC$$ nhọn nội tiếp $$(O, R)$$, trực tâm $$H$$. So sánh bán kính đường tròn ngoại tiếp các tam giác $$ABH, BCH, ACH$$.*

**Lời giải.** Kéo dài $$AH$$ cắt $$(O, R)$$ tại $$K$$. Theo Bài toán 1, $$K$$ đối xứng với $$H$$ qua $$BC$$ nên $$\triangle BHC = \triangle BKC$$. Suy ra bán kính đường tròn ngoại tiếp $$\triangle BHC$$ bằng bán kính đường tròn ngoại tiếp $$\triangle BKC$$, tức bằng $$R$$. Tương tự bán kính đường tròn ngoại tiếp $$\triangle ABH$$ và $$\triangle ACH$$ đều bằng $$R$$.

**Bài toán 3.** *Cho tam giác nhọn $$ABC$$ nội tiếp $$(O)$$. Gọi $$D, M, H$$ lần lượt là chân đường cao hạ từ $$A$$, trung điểm $$BC$$ và trực tâm $$\triangle ABC$$. Đường tròn $$(A; AD)$$ cắt $$(O)$$ tại $$P, Q$$. Đường thẳng $$PQ$$ cắt $$AD, AO$$ lần lượt tại $$F, N$$. Đường kính $$AK$$ của $$(O)$$ cắt $$BC$$ tại $$E$$. Chứng minh:*
a) $$EF \parallel DK$$;
b) $$DO, EF, HK$$ đồng quy.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art01-fig02.svg' | relative_url }}" alt="Hình vẽ Bài toán 3">
</figure>

a) $$AK \perp PQ$$ nên tứ giác $$FDEN$$ nội tiếp $$\Rightarrow \widehat{NEF} = \widehat{ADN}$$. Mặt khác $$AD^2 = AQ^2 = AN \cdot AK \Rightarrow \triangle ADN \sim \triangle AKD$$ (c.g.c) $$\Rightarrow \widehat{AKD} = \widehat{ADN}$$. Suy ra $$\widehat{NEF} = \widehat{AKD}$$, nên $$DK \parallel EF$$.

b) Gọi $$I = KH \cap DO$$. Áp dụng định lí Menelaus cho $$\triangle ADO$$ với cát tuyến $$H, I, K$$:

$$\frac{DI}{OI} \cdot \frac{OK}{AK} \cdot \frac{AH}{HD} = 1 \Rightarrow \frac{DI}{OI} = \frac{2HD}{AH} \quad (1).$$

Kéo dài $$AD$$ cắt $$(O)$$ tại $$J$$, theo Bài toán 1 có $$DJ = HD$$ và $$JK \parallel DE$$. Theo định lí Thales:

$$\frac{KE}{AK} = \frac{DJ}{AJ} \Rightarrow \frac{KE}{OK} = \frac{2DJ}{AJ} = \frac{HJ}{AJ} \Rightarrow \frac{KE}{OE} = \frac{HJ}{AH} = \frac{2HD}{AH} \quad (2).$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\dfrac{DI}{OI} = \dfrac{KE}{OE} \Rightarrow EI \parallel DK$$. Kết hợp với $$EF \parallel DK$$ suy ra $$E, I, F$$ thẳng hàng, tức $$DO, EF, HK$$ đồng quy.

**Bài toán 4 (Tuyển sinh lớp 10 THPT chuyên Phan Bội Châu, Nghệ An 2024–2025).** *Cho $$\triangle ABC$$ nhọn ($$AB < BC < AC$$) nội tiếp $$(O)$$, hai đường cao $$BE, CF$$ cắt nhau tại $$H$$. $$AH$$ cắt $$(O)$$ tại $$G$$, $$GE$$ cắt $$(O)$$ tại $$I$$. Gọi $$J = BI \cap EF$$, $$K = OA \cap EF$$.*
a) *Chứng minh $$JE = JF$$ và $$DK \parallel HJ$$.*
b) *Gọi $$P, Q$$ lần lượt đối xứng với $$O$$ qua $$CF, BE$$; $$N$$ là trung điểm $$PQ$$. Chứng minh $$NJ \perp EF$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art01-fig03.svg' | relative_url }}" alt="Hình vẽ Bài toán 4">
</figure>

a) Dễ thấy $$\triangle BEF \sim \triangle DEH$$ (g.g) và $$\triangle BFJ \sim \triangle GHE$$ (g.g), với $$GH = 2DH$$:

$$\frac{EF}{EH} = \frac{BF}{DH}, \quad \frac{FJ}{HE} = \frac{BF}{GH} = \frac{1}{2}\frac{BF}{DH} \Rightarrow \frac{FJ}{HE} = \frac{1}{2}\frac{EF}{EH} \Rightarrow JE = JF.$$

Gọi $$M$$ là trực tâm $$\triangle AEF$$, khi đó $$EMFH$$ là hình bình hành nên $$J$$ là trung điểm $$HM$$. Do $$\triangle AEM \sim \triangle ABH$$ và $$\triangle AKE \sim \triangle ADB$$ (vì $$OA \perp EF$$), suy ra $$\dfrac{AM}{AH} = \dfrac{AE}{AB} = \dfrac{AK}{AD} \Rightarrow HM \parallel DK \Rightarrow HJ \parallel DK$$.

b) Gọi $$T, Z$$ là giao điểm thứ hai của $$CF, BE$$ với $$(O)$$; theo Bài toán 1 thì $$AZ = AH = AT$$. Gọi $$X, Y$$ là trung điểm $$AC, AB$$; $$L = OQ \cap BE$$, $$R = OP \cap CF$$. Tứ giác $$OLNR$$ là hình bình hành và $$OLEX$$ là hình chữ nhật nên $$NR = OL = EX$$ và $$NR \parallel EX$$, suy ra $$ENRX$$ là hình bình hành và $$NE = RX = \dfrac{AT}{2}$$. Tương tự $$NF = LY = \dfrac{AZ}{2}$$, suy ra $$NE = NF$$, mà $$J$$ là trung điểm $$EF$$ nên $$NJ \perp EF$$.

**Bài toán 5 (KSCL lần 2 THPT chuyên Hà Nội – Amsterdam 2023–2024).** *Cho $$\triangle ABC$$ nhọn ($$AB < AC$$) nội tiếp $$(O)$$, trực tâm $$H$$. $$AH$$ cắt $$BC, (O)$$ tại $$D, P$$ ($$P \ne A$$); $$M$$ là trung điểm $$BC$$; đường kính $$AK$$; tiếp tuyến tại $$A$$ của $$(O)$$ cắt $$BC$$ tại $$S$$. Gọi $$Q = OD \cap SK$$, $$N = PQ \cap SC$$. Chứng minh $$SA \parallel NH$$ và $$PQ$$ là tiếp tuyến của $$(O)$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art01-fig04.svg' | relative_url }}" alt="Hình vẽ Bài toán 5">
</figure>

Ta có $$BHCK$$ là hình bình hành nên $$AH = 2OM$$. Vì $$DH = DP$$ (Bài toán 1) và $$MH = MK$$ nên $$PK = 2DM$$. Để chứng minh $$NH \parallel SA$$, ta cần $$\dfrac{SN}{ND} = \dfrac{AH}{HD} \Leftrightarrow \dfrac{SN}{ND} = \dfrac{2OM}{DP}$$ $$(*)$$.

Gọi $$I = KP \cap OD$$. Do $$PK \parallel SD$$ nên $$\triangle NQS \sim \triangle PQK \Rightarrow \dfrac{NQ}{PQ} = \dfrac{NS}{PK}$$, và theo Thales trong $$\triangle NQD$$ có $$\dfrac{NQ}{PQ} = \dfrac{ND}{IP}$$. Suy ra $$\dfrac{SN}{ND} = \dfrac{PK}{IP} = \dfrac{2DM}{IP}$$. Do đó $$(*) \Leftrightarrow \dfrac{OM}{DP} = \dfrac{DM}{IP} \Leftrightarrow \triangle OMD \sim \triangle DPI$$ (đúng).

Vậy $$NH \parallel SA$$, suy ra $$\widehat{SAP} = \widehat{NHP} = \widehat{NPH}$$ (vì $$\triangle NHP$$ cân tại $$N$$ do $$ND \perp HP$$ tại trung điểm $$D$$). Do đó $$\widehat{NPH} = \dfrac{1}{2}\operatorname{sđ}\overset{\frown}{AP}$$, nên $$PQ$$ tiếp xúc với $$(O)$$.

**Bài toán 6 (Tuyển sinh lớp 10 chuyên Toán PTNK TP. Hồ Chí Minh 2024–2025).** *Cho tứ giác $$ABCD$$ nội tiếp $$(O)$$ có $$\triangle ABD$$ nhọn, đường kính $$AC$$. Gọi $$I$$ là trung điểm $$BD$$, $$H$$ là trực tâm $$\triangle ABD$$, $$E$$ là giao điểm thứ hai của $$AI$$ với $$(O)$$, $$K$$ là hình chiếu của $$H$$ lên $$AI$$.*
a) *Chứng minh $$CEHK$$ là hình bình hành và $$IB^2 = ID^2 = IA \cdot IK$$.*
b) *Lấy $$F$$ trên cung nhỏ $$BD$$ sao cho $$\widehat{BAF} = \widehat{DAI}$$. Chứng minh $$K, F$$ đối xứng qua $$BD$$.*
c) *Chứng minh phân giác trong $$\widehat{BAD}$$ và $$\widehat{BKD}$$ cắt nhau trên $$BD$$.*
d) *Trên đường thẳng qua $$H$$ song song $$AC$$ lấy $$T$$ sao cho $$TH = TK$$. Chứng minh $$O, K, F, T$$ đồng viên.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art01-fig05.svg' | relative_url }}" alt="Hình vẽ Bài toán 6">
</figure>

a) $$DHBC$$ là hình bình hành nên $$I$$ là trung điểm $$HC$$. Do $$HK \parallel CE$$ (cùng vuông góc $$AE$$) nên $$\triangle KHI = \triangle ECI \Rightarrow IK = IE$$, vậy $$CEHK$$ là hình bình hành. Kéo dài $$AH, BH, DH$$ cắt $$BD, AD, AB$$ tại $$G, M, L$$. Từ tứ giác $$GHKI, GHLB$$ nội tiếp có $$AI \cdot AK = AH \cdot AG = AL \cdot AB$$, suy ra $$IKLB$$ nội tiếp $$\Rightarrow \widehat{IKB} = \widehat{ILB} = \widehat{IBL}$$, do đó $$\triangle IKB \sim \triangle IBA \Rightarrow IB^2 = ID^2 = IK \cdot IA$$.

b) Từ $$\widehat{BAF} = \widehat{DAI} \Rightarrow \overset{\frown}{BF} = \overset{\frown}{DE} \Rightarrow \triangle DIF = \triangle BIE \Rightarrow \widehat{DIF} = \widehat{DIK}$$. Hơn nữa $$\triangle IDK \sim \triangle IAD \Rightarrow \widehat{IDK} = \widehat{IAD} = \widehat{IDF}$$, suy ra $$K, F$$ đối xứng qua $$BD$$.

c) Năm điểm $$A, L, K, H, M$$ đồng viên nên $$\triangle LDK \sim \triangle MBK \Rightarrow \dfrac{DK}{BK} = \dfrac{LD}{MB} = \dfrac{AD}{AB}$$. Do đó chân phân giác trong $$J$$ của $$\widehat{BAD}$$ trên $$BD$$ cũng là chân phân giác trong của $$\widehat{BKD}$$.

d) Lấy $$T'$$ đối xứng với $$O$$ qua $$BD$$. Khi đó $$OT' \parallel AH$$ và $$OT' = 2OI = AH$$, nên $$OAHT'$$ là hình bình hành và $$HT' = AO = OD = OB = DT' = BT'$$. Suy ra $$T'$$ là tâm đường tròn ngoại tiếp $$\triangle DHB$$. Vì $$DHKB$$ nội tiếp (do $$K, F$$ đối xứng qua $$BD$$ và $$F \in (O)$$) nên $$KT' = HT'$$, suy ra $$T \equiv T'$$. Khi đó $$OKFT$$ là hình thang cân nên $$O, K, F, T$$ cùng thuộc một đường tròn.

**Bài toán 7 (Tuyển sinh lớp 10 chuyên Toán Vĩnh Phúc 2024–2025).** *Cho $$\triangle ABC$$ nhọn, không cân, nội tiếp $$(O)$$, $$\widehat{BAC} = 60^\circ$$. Các đường thẳng qua $$C, B$$ song song $$AO$$ cắt $$(O)$$ tại $$E, F$$. Gọi $$H$$ là trực tâm $$\triangle ABC$$; $$BH, CH$$ cắt $$(O)$$ tại $$X, Y$$.*
a) *Chứng minh $$\triangle AEF \sim \triangle HBC$$.*
b) *Gọi $$M = XF \cap AC$$, $$N = YE \cap AB$$. Chứng minh $$MN \parallel BC$$.*
c) *Chứng minh $$MN, XY, FE$$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art01-fig06.svg' | relative_url }}" alt="Hình vẽ Bài toán 7">
</figure>

a) Ta có $$\widehat{AFE} = \widehat{ECA} = \widehat{OAC} = 90^\circ - \widehat{ABC} = \widehat{BCH}$$; tương tự $$\widehat{AEF} = \widehat{CBH}$$, nên $$\triangle AEF \sim \triangle HBC$$ (g.g).

b) $$BCEF$$ là hình thang cân và $$\overset{\frown}{AE} = \overset{\frown}{BY}$$, $$\overset{\frown}{CX} = \overset{\frown}{AF}$$, suy ra $$AEBY, AFCX$$ là các hình thang cân. Vì $$AX = AH = AY$$ (Bài toán 1), theo Thales ta có $$\dfrac{AM}{CM} = \dfrac{AX}{CF} = \dfrac{AY}{BE} = \dfrac{AN}{BN} \Rightarrow MN \parallel BC$$.

c) Do $$\widehat{BHC} = \widehat{BOC} = 120^\circ$$ nên $$BHOC$$ nội tiếp và $$\widehat{OCH} = \widehat{OBH}$$. Tính góc cung suy ra $$\widehat{FCY} = \widehat{OBH} = \widehat{OCH} = \widehat{EBX}$$, nên $$BX \parallel EF$$ (hay theo định lí Thales với $$D = XY \cap MN$$: $$\dfrac{ND}{DM} = \dfrac{YN}{XM} = \dfrac{NE}{MF} \Rightarrow \triangle DNE \sim \triangle DMF$$), kéo theo $$E, D, F$$ thẳng hàng, tức $$MN, XY, FE$$ đồng quy.
