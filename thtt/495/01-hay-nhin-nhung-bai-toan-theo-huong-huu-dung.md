---
layout: thtt_article
title: "Hãy nhìn những bài toán theo hướng hữu dụng"
slug: 01-hay-nhin-nhung-bai-toan-theo-huong-huu-dung
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)"
issue: 495
month: "09"
year: 2018
magazine_pages: "1–3, 11"
pages: [3, 4, 5, 13]
lang: vi
permalink: /thtt/495/01-hay-nhin-nhung-bai-toan-theo-huong-huu-dung/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Trong học tập, việc kết nối các kiến thức với nhau là rất quan trọng. Việc này giúp cho chúng ta giải quyết các vấn đề nhanh hơn, giúp chúng ta sáng tạo ra những kết quả mới và giúp ta hiểu về một vấn đề nào đó một cách sâu sắc. Mỗi một kết quả đều có tính hữu dụng của nó, người học toán hãy luôn nhìn bài toán theo hướng này. Chắc chắn chúng ta sẽ tìm thấy những ứng dụng thú vị. Bài viết này là một ví dụ minh hoạ. Từ một kết quả trong một bài toán, nếu ta không nhìn nó dưới con mắt động thì kết quả đó không hữu dụng, còn ta kiên nhẫn và nhìn nó dưới sự thay đổi thì nó trở thành một kết quả có nhiều ứng dụng. Sau đây chúng tôi sẽ trình bày một bài toán như vậy.

## I. Bài toán*

*Cho $ABCD$ là hình vuông, $M, N$ lần lượt thuộc các cạnh $AD$ và $DC$. Chứng minh rằng:*

$$NA \perp BM \Leftrightarrow DM = CN.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-01-bai-toan-sao.svg' | relative_url }}" alt="Hình vuông ABCD với M thuộc AD, N thuộc DC sao cho NA vuông góc BM">
<figcaption>Hình vẽ Bài toán*.</figcaption>
</figure>

**Lời giải.** Ta có

$$NA \perp BM \Leftrightarrow \widehat{A_1} = \widehat{B_1} \Leftrightarrow \triangle DNA = \triangle AMB \text{ (g.c.g)} \Leftrightarrow DN = AM \Leftrightarrow DM = CN.$$

**Nhận xét.**
1. $NA \perp BM \Leftrightarrow NA = BM \Leftrightarrow AM = DN$.
2. $DM = CN \Leftrightarrow AM^2 + BN^2 = MN^2 + AB^2$.
3. Thay giả thiết $M, N$ lần lượt thuộc các cạnh $AD$ và $DC$ bằng giả thiết $M, N$ lần lượt thuộc các tia $AD$ và tia $DC$ thì kết quả bài toán vẫn đúng. Tiếp theo là các bài toán ứng dụng của Bài toán*.

## II. Các bài toán ứng dụng

**Bài toán 1.** *Cho hình vuông $ABCD$. Gọi $E$ là trung điểm của $AD$. Qua $E$ vẽ đường thẳng vuông góc với $BE$ cắt $CD$ tại $F$. Tính tỉ số $\dfrac{EF}{EB}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-02-bai-toan-1.svg' | relative_url }}" alt="Hình vuông ABCD với E là trung điểm AD, EF vuông góc EB">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.** Gọi $M$ là trung điểm của $DC$, khi đó ta có $DE = CM$, theo kết quả Bài toán* ta có $AM \perp BE$ và $BE = AM$.

Ta có $FE \perp EB \Rightarrow FE \parallel AM$, mà $E$ là trung điểm của $AD$ nên $EF$ là đường trung bình của tam giác $ADM \Rightarrow \dfrac{EF}{AM} = \dfrac{1}{2} \Rightarrow \dfrac{EF}{EB} = \dfrac{1}{2}$.

**Nhận xét.**
1. $FE \perp EB \Rightarrow \widehat{ABE} = \widehat{EBF}$ (vì $\tan \widehat{ABE} = \tan \widehat{EBF} = \dfrac{1}{2}$).
2. Nếu thay giả thiết $E$ là trung điểm bằng giả thiết $E$ là một điểm bất kì trên đoạn $AD$, ta có $\dfrac{EF}{EB} = \dfrac{ED}{AD}$.

---

**Bài toán 2.** *Cho hình vuông $ABCD$. Gọi $M$ là trung điểm của $AD$, $E$ là điểm thuộc cạnh $DC$ sao cho $\widehat{ABM} = \widehat{MBE}$. Tính tỉ số $\dfrac{DE}{DC}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-03-bai-toan-2.svg' | relative_url }}" alt="Hình vuông ABCD với M là trung điểm AD và góc ABM bằng góc MBE">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải.** Gọi $F$ là giao điểm của $EM$ với $AB$, khi đó ta có $\triangle FAM = \triangle EDM$ (g.c.g) $\Rightarrow MF = ME$.

Ta lại có $\widehat{ABM} = \widehat{MBE}$, từ đó suy ra $ME \perp MB$. (1)

Gọi $N$ là trung điểm của $DC$, theo Bài toán* ta có $AN \perp BM$. (2)

Từ (1) và (2) suy ra $AN \parallel ME$, mà $M$ là trung điểm của $AD$ nên $E$ là trung điểm của $DN \Rightarrow \dfrac{DE}{DC} = \dfrac{1}{4}$.

**Nhận xét.** Từ Bài toán 1 và Bài toán 2 ta có $\widehat{ABM} = \widehat{MBE} \Leftrightarrow ME \perp MB$.

---

**Bài toán 3.** *Cho hình vuông $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AD$ và $DC$, $E$ là trung điểm của $AM$. Chứng minh rằng các đường thẳng $AN, BM$ và $CE$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-04-bai-toan-3.svg' | relative_url }}" alt="Hình vuông ABCD chứng minh AN, BM, CE đồng quy tại I">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.** Gọi $F$ là trung điểm của $DN$. Khi đó, theo Bài toán* ta có $BM \perp AN$, $BF \perp CE$. Từ giả thiết suy ra $MF \parallel AN \Rightarrow MF \perp MB \Rightarrow \widehat{B_1} = \widehat{B_2}$ (theo nhận xét ở Bài toán 2). Mà $\widehat{A_1} = \widehat{B_1} \Rightarrow \widehat{A_1} = \widehat{B_2}$. (1)

Gọi $I, J$ lần lượt là giao điểm của $AN$ với $BM$; $AN$ với $BF$ và $IH$ là đường cao của tam giác $JIB$, khi đó $\widehat{I_2} = \widehat{B_2}$. (2)

Do $E$ là trung điểm $AM$ và tam giác $AIM$ là tam giác vuông nên $\widehat{I_1} = \widehat{A_1}$. (3)

Từ (1), (2) và (3) suy ra $\widehat{I_1} = \widehat{I_2} \Rightarrow$ ba điểm $E, I, H$ thẳng hàng. Ta có $EH \perp BF$ và $CE \perp BF$ nên ba điểm $E, H, C$ thẳng hàng. Vậy các đường $AN, BM$ và $CE$ đồng quy tại $I$.

---

**Bài toán 4.** *Cho hình vuông $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AD$ và $DC$ và $E$ là trung điểm của $DN$. Gọi $J$ là giao điểm của $AN$ và $BE$. Chứng minh rằng $MJ \perp BE$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-05-bai-toan-4.svg' | relative_url }}" alt="Hình vuông ABCD với J là giao điểm AN và BE, chứng minh MJ vuông góc BE">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.** Gọi $I$ là giao điểm của $AN$ và $BM$. Theo Bài toán* ta có $BM \perp AN$. Từ giả thiết của $M$ và $E$ suy ra $ME \parallel AN \Rightarrow ME \perp MB \Rightarrow \widehat{B_1} = \widehat{B_2}$ (theo nhận xét ở Bài toán 2).

Suy ra $I$ là trung điểm của $AJ \Rightarrow \widehat{A_1} = \widehat{J_1}$. Mà $\widehat{A_1} = \widehat{B_1}$ nên $\widehat{J_1} = \widehat{A_1} = \widehat{B_1} = \widehat{B_2}$. (1)

Gọi $IH$ là đường cao của tam giác vuông $JIB$, khi đó ta có $\widehat{I_1} = \widehat{B_2}$. (2) Từ (1) và (2) suy ra $\widehat{J_1} = \widehat{I_1} \Rightarrow MJ \parallel IH \Rightarrow MJ \perp BE$.

**Nhận xét.** Có thể thay yêu cầu chứng minh $MJ \perp BE$ bằng yêu cầu chứng minh tứ giác $AMJB$ nội tiếp đường tròn.

---

**Bài toán 5.** *Cho hình vuông $ABCD$. Gọi $M, N$ là các điểm lần lượt thuộc $AD$ và $DC$, $E, F$ lần lượt thuộc $DC$ và $BC$ sao cho $DM = DN = CE = CF$. Chứng minh rằng nếu các đường $AE, AF, BM, BN$ tạo thành một tứ giác thì tứ giác đó có hai đường chéo vuông góc.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-06-bai-toan-5.svg' | relative_url }}" alt="Hình vuông ABCD với các đường AE, AF, BM, BN tạo thành tứ giác IJPQ có IP vuông góc JQ">
<figcaption>Hình vẽ Bài toán 5.</figcaption>
</figure>

**Lời giải.** Theo Bài toán* ta có $BM \perp AE, BN \perp AF$. Giả sử $BM$ cắt $AF, AE$ lần lượt tại $I$ và $J$, $BN$ cắt $AE, AF$ lần lượt tại $P$ và $Q$. Ta chứng minh $IP \perp JQ$. Thật vậy, từ giả thiết $DM = CF$, suy ra $I$ là trung điểm của $BM$ và $AF$ và $IA = IB$.

Từ giả thiết $DM = DN = CE = CF$, suy ra $AE = AF = BN = BM$. Lúc này, ta chứng minh được $\triangle AIJ = \triangle BIQ$ (g.c.g)

$$\Rightarrow IJ = IQ \Rightarrow \frac{IJ}{IB} = \frac{IQ}{IA} \Rightarrow JQ \parallel AB. \quad (1)$$

Từ giả thiết $DN = CE$ dễ suy ra $PA = PB$. Kết hợp với $IA = IB$, suy ra $IP$ là đường trung trực của $AB$, dẫn đến $IP \perp AB$. (2)

Từ (1) và (2) ta suy ra $IP \perp JQ$.

---

**Bài toán 6.** *Cho hình vuông $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AD$ và $BC$. Tứ giác $MENF$ là hình thoi có $E, F$ nằm bên trong hình vuông. Đường thẳng đi qua $A$ vuông góc với $MF$ và đường thẳng đi qua $D$ vuông góc với $ME$ cắt nhau tại $P$. Đường thẳng đi qua $B$ vuông góc với $NF$ và đường thẳng đi qua $C$ vuông góc với $NE$ cắt nhau tại $Q$. Chứng minh tứ giác $PEQF$ là hình thoi.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-07-bai-toan-6.svg' | relative_url }}" alt="Hình vuông ABCD và hình thoi MENF, chứng minh PEQF là hình thoi">
<figcaption>Hình vẽ Bài toán 6.</figcaption>
</figure>

**Lời giải.** Gọi $O$ là tâm hình vuông $ABCD$. Do $EMFN$ là hình thoi nên $O$ là trung điểm của $FE$ và $FE \perp MN$. Ta chứng minh $P, Q$ thuộc $MN$. Thật vậy:

Gọi $H, K$ lần lượt là trung điểm của $AB$ và $DC$. Gọi $G$ là giao điểm của $AP$ và $MN$. Áp dụng Bài toán* cho hình vuông $AMOH$ ta có $MG = OF$. Gọi $J$ là giao điểm của $DP$ và $MN$. Áp dụng kết quả Bài toán* cho hình vuông $DMOK$ ta có $MJ = OE$, mà $OE = OF$ nên $MG = MJ = OE = OF \Rightarrow G \equiv J \Rightarrow P$ thuộc cạnh $MN$.

Tương tự, ta cũng chứng minh được $Q$ thuộc cạnh $MN$ và ta có kết quả $NQ = MP = OF \Rightarrow OP = OQ$. Khi đó, hai đường chéo $EF$ và $PQ$ của tứ giác $PEQF$ vuông góc với nhau và cắt nhau tại trung điểm $O$ của mỗi đường suy ra $PEQF$ là hình thoi.

**Nhận xét.** $PEQF$ là hình vuông khi $FE = \dfrac{1}{2}AB$.

---

**Bài toán 7.** *Cho hình vuông $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AD$ và $DC$, $I$ là giao điểm của $AN$ và $BM$. Chứng minh $CI = CD$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-08-bai-toan-7.svg' | relative_url }}" alt="Hình vuông ABCD với I là giao điểm AN và BM, chứng minh CI bằng CD">
<figcaption>Hình vẽ Bài toán 7.</figcaption>
</figure>

**Lời giải.** Gọi $E$ là trung điểm của $AB$, $H$ là giao điểm của $CE$ và $BM$. Theo Bài toán* ta có $AN$ và $CE$ cùng vuông góc với $BM \Rightarrow EH \parallel AI$. Mà $E$ là trung điểm của $AB$, nên $H$ là trung điểm của $BI$. Tam giác $CIB$ có $CH$ vuông góc với $BI$ tại trung điểm $H$ của $BI \Rightarrow \triangle CBI$ cân tại $C \Rightarrow CI = CB \Rightarrow CI = CD$.

**Nhận xét.** Bài toán trên có thể phát biểu như sau: *Cho hình vuông $ABCD$. Gọi $M$ là trung điểm của $AD$ và $AI$ là đường cao của tam giác $AMB$. Chứng minh $\triangle CIB$ cân.*

---

**Bài toán 8.** *Cho hình vuông $ABCD$. Trên cạnh $AB, AD$ lần lượt lấy các điểm $M, N$ sao cho $AM = AN$. Gọi $AH$ là đường cao của tam giác $AMD$. Chứng minh $CH \perp HN$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-09-bai-toan-8.svg' | relative_url }}" alt="Hình vuông ABCD với AM bằng AN, AH vuông góc MD, chứng minh CH vuông góc HN">
<figcaption>Hình vẽ Bài toán 8.</figcaption>
</figure>

**Lời giải.** Gọi $E$ là giao điểm của $AH$ với $CB$. Theo Bài toán* ta suy ra $DCEN$ là hình chữ nhật. Gọi $I$ là giao điểm của $DE$ và $CN$, khi đó ta có $IN = IE = IC = ID$.

Ta lại có tam giác $DHE$ vuông tại $H \Rightarrow IH = IE = ID \Rightarrow IN = IH = IC \Rightarrow \triangle NHC$ vuông tại $H \Rightarrow NH \perp HC$.

---

**Bài toán 9.** *Cho hình thang vuông $ABCD$, có đường cao $AB = 2a$, đáy lớn $BC = 3a$ và đáy nhỏ $AD = a$. Gọi $I$ là trung điểm của $DC$. Chứng minh $AI \perp BD$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-10-bai-toan-9.svg' | relative_url }}" alt="Hình thang vuông ABCD chứng minh AI vuông góc BD">
<figcaption>Hình vẽ Bài toán 9.</figcaption>
</figure>

**Lời giải.** Từ $I$ dựng đường thẳng song song với $AB$ cắt $AD$ tại $E$, $BC$ tại $M$. Do $I$ là trung điểm của $DC$ nên $I$ là trung điểm của $ME$. Từ $D$ dựng đường thẳng song song với $AB$ cắt $BC$ tại $N$. Ta có $IM \parallel DN$ và $I$ là trung điểm của $DC$ nên $M$ là trung điểm của $NC$. Do $BN = AD = a$, $BC = 3a \Rightarrow MN = MC = a \Rightarrow ABME$ là hình vuông và $D$ là trung điểm của $AE$. Theo Bài toán* ta có $AI \perp BD$.

---

**Bài toán 10.** *Cho hình chữ nhật $ABCD$. Trên tia $AD$ và $BC$ lần lượt lấy hai điểm $F$ và $E$ sao cho $DF = CE = DC$. Trên tia đối của tia $CD$ lấy điểm $H$ sao cho $CH = CB$. Chứng minh $AE \perp FH$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-11-bai-toan-10.svg' | relative_url }}" alt="Hình chữ nhật ABCD dựng hình vuông DCEF và điểm H, chứng minh AE vuông góc FH">
<figcaption>Hình vẽ Bài toán 10.</figcaption>
</figure>

**Lời giải.** Ta có $DF = CE = DC$, suy ra $DCEF$ là hình vuông $\Rightarrow FE = FD$ và $CH = CB$; $FA = DH$. Từ đó suy ra $\triangle FAE = \triangle DHF \Rightarrow \widehat{H_1} = \widehat{A_1} \Rightarrow \triangle ADI = \triangle HCJ$ (g.c.g) $\Rightarrow DI = CJ$. Khi đó theo Bài toán* ta có $EI \perp FJ$ hay $AE \perp FH$.

## III. Bài tập

1. Cho hình vuông $ABCD$, điểm $M$ thuộc đoạn thẳng $AC$ sao cho $AM = \dfrac{1}{4}AC$, $N$ là trung điểm đoạn thẳng $DC$. Chứng minh rằng $BMN$ là tam giác vuông cân.
2. Cho hình chữ nhật $ABCD$ có $AB = 2a, BC = 3a$. Lấy điểm $E$ trên $AD$ sao cho $EA = a$. Gọi $I$ là trung điểm của $CE$. Chứng minh $BE \perp AI$.
3. Cho hình chữ nhật $ABCD$. Gọi $K$ là hình chiếu vuông góc của $B$ trên $AC$. $M, N$ lần lượt là trung điểm của $AK$ và $DC$. Chứng minh rằng $BM \perp MN$.
4. *(T4/289 TH&TT).* Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M$ là trung điểm của $BC$, $G$ là điểm trên cạnh $AB$ sao cho $GB = 2GA$. Các đường thẳng $GM$ và $CA$ cắt nhau tại $D$. Đường thẳng qua $M$ vuông góc với $CG$ tại $E$ và cắt $AC$ tại $K$. Gọi $P$ là giao điểm của $DE$ và $GK$. Chứng minh rằng:
   a) $DE = BC$; b) $PG = PE$.
5. *(T2/335 TH&TT).* Cho tam giác $ABC$ vuông cân với đáy $BC$. Gọi $M$ và $N$ lần lượt là trung điểm của $AB$ và $AC$. Kẻ $NH$ vuông góc với $CM$ tại $H$. Kẻ $HE$ vuông góc với $AB$ tại $E$. Chứng minh rằng tam giác $ABH$ cân và $HM$ là phân giác của góc $BHE$.
6. *(T4/410 TH&TT).* Cho tam giác $ABC$ vuông cân ở $A$. Gọi $M, N, O$ lần lượt là trung điểm của $AB, AC, BC$. Đường vuông góc với $CM$ kẻ từ $O$ cắt $MN$ tại $G$. So sánh độ dài hai đoạn thẳng $GM$ và $GN$.
7. *(Bài toán 16, Nhiều cách giải cho một bài toán trên TH&TT, chính là Bài toán 7 ở trên).* Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $AC$. Kẻ $NH$ vuông góc với $CM$ ($H \in CM$). Chứng minh rằng tam giác $ABH$ cân.

Chúng tôi hy vọng sẽ cùng được trao đổi với các bạn thêm nhiều ứng dụng hơn nữa của Bài toán*.
