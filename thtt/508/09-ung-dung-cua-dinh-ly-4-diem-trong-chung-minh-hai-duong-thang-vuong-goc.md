---
layout: thtt_article
title: "Ứng dụng của định lý 4 điểm trong chứng minh hai đường thẳng vuông góc"
issue: 508
section: "Bạn đọc tìm tòi"
author: "Lương Xuân Vinh – Nguyễn Thái Hà (GV Trường Đại học Kinh tế – Tài chính TP. Hồ Chí Minh)"
pages: "33-36, 41"
permalink: /thtt/508/ung-dung-cua-dinh-ly-4-diem-trong-chung-minh-hai-duong-thang-vuong-goc/
---

<figure class="thtt-fig thtt-header">
  <img src="{{ '/public/thtt/508/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi" />
</figure>

## Định lý 4 điểm

**Định lý.** Cho bốn điểm $A, B, C, D$ trong mặt phẳng. Khi đó $AB \perp CD$ khi và chỉ khi:
$$AC^2 - AD^2 = BC^2 - BD^2.$$

*Nhận xét.* Định lý 4 điểm thường giúp chứng minh hai đường thẳng vuông góc thuận lợi hơn khi bài toán cho biết độ dài các đoạn thẳng hoặc có thể gắn với phương tích của một điểm đối với đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-23-dinh-ly-4-diem.svg' | relative_url }}" alt="Chứng minh định lý 4 điểm" />
  <figcaption>Hình minh họa chứng minh định lý 4 điểm.</figcaption>
</figure>

**Chứng minh.**

*Chiều thuận:* Gọi $H = AB \cap CD$. Áp dụng định lý Pythagore cho các tam giác vuông tại $H$, ta có:
$$AC^2 - AD^2 = (AH^2 + HC^2) - (AH^2 + HD^2) = HC^2 - HD^2,$$
$$BC^2 - BD^2 = (BH^2 + HC^2) - (BH^2 + HD^2) = HC^2 - HD^2.$$
Suy ra $AC^2 - AD^2 = BC^2 - BD^2$.

*Chiều đảo:* Kẻ $AA' \perp CD$ và $BB' \perp CD$. Không mất tính tổng quát, giả sử các điểm $C, A', B', D$ nằm theo thứ tự như trên hình vẽ. Theo định lý Pythagore:
$$AC^2 - AD^2 = (AA'^2 + A'C^2) - (AA'^2 + A'D^2) = A'C^2 - A'D^2,$$
$$BC^2 - BD^2 = (BB'^2 + B'C^2) - (BB'^2 + B'D^2) = B'C^2 - B'D^2.$$
Từ giả thiết suy ra $A'C^2 - A'D^2 = B'C^2 - B'D^2$, tức là $(A'C - A'D)CD = (B'C - B'D)CD$, hay:
$$A'C - A'D = B'C - B'D \iff A'C - B'C = A'D - B'D \iff -A'B' = A'B' \iff A'B' = 0.$$
Do đó $A' \equiv B'$, suy ra $AB \perp CD$.

## Các thí dụ minh họa

### Thí dụ 1
Cho tam giác $ABC$ có $AC - AB = 7\text{ cm}$, đường cao $AH$ ($H$ nằm giữa $B$ và $C$). Biết $HB = 6\text{ cm}$ và $HC = 15\text{ cm}$. Tính độ dài $AB$ và $AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-24-thi-du-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1" />
  <figcaption>Minh họa Thí dụ 1.</figcaption>
</figure>

**Hướng dẫn.** Vì $AH \perp BC$, áp dụng định lý 4 điểm ta được:
$$AC^2 - AB^2 = HC^2 - HB^2 = 15^2 - 6^2 = 189.$$
Từ đó $AC + AB = \frac{189}{AC - AB} = \frac{189}{7} = 27$. Kết hợp với $AC - AB = 7$, ta tìm được $AC = 17\text{ cm}$ và $AB = 10\text{ cm}$.

### Thí dụ 2
Cho tam giác $ABC$ có đường cao $AH$ và đường phân giác trong $AD$ thỏa mãn $AC - AB = 36$, $DC - DB = 24$. Tính $HC - HB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-25-thi-du-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2" />
  <figcaption>Minh họa Thí dụ 2.</figcaption>
</figure>

**Hướng dẫn.** Đặt $AB = x$, $DB = y$ ($x, y > 0$). Khi đó $AC = x + 36$, $DC = y + 24$. Do $AD$ là phân giác trong của $\widehat{BAC}$, ta có:
$$\frac{AB}{AC} = \frac{DB}{DC} \implies \frac{x + 36}{x} = \frac{y + 24}{y} \implies \frac{36}{x} = \frac{24}{y} \implies x = \frac{3}{2}y.$$
Mặt khác $AH \perp BC$ nên theo định lý 4 điểm: $AC^2 - AB^2 = HC^2 - HB^2$. Khai triển hai vế:
$$36(2x + 36) = (HC - HB)(2y + 24) \implies 36(3y + 36) = (HC - HB)(2y + 24).$$
Suy ra $HC - HB = 54$.

### Thí dụ 3
Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn. Kẻ hai tiếp tuyến $AB, AC$ tới $(O)$ ($B, C$ là các tiếp điểm). Gọi $H = OA \cap BC$ và $D$ là điểm đối xứng với $O$ qua $H$.
a) Chứng minh $OA \cdot OH = R^2$ và tứ giác $OBDC$ là hình thoi.
b) $CD$ cắt $AB$ tại $E$. Chứng minh $HE$ tiếp xúc với đường tròn đường kính $AD$.
c) Từ $B$ kẻ hai tiếp tuyến $BP, BQ$ tới đường tròn đường kính $AD$. Chứng minh $P, Q, C$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-26-thi-du-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3" />
  <figcaption>Minh họa Thí dụ 3.</figcaption>
</figure>

**Hướng dẫn.**
a) Vì $AB, AC$ là tiếp tuyến nên $AO$ là phân giác góc $\widehat{BOC}$ của tam giác cân $OBC$, suy ra $OA \perp BC$ và $H$ là trung điểm $BC$. Trong tam giác $ABO$ vuông tại $B$ với đường cao $BH$, ta có $OA \cdot OH = OB^2 = R^2$. Tứ giác $OBDC$ có hai đường chéo cắt nhau tại trung điểm $H$ mỗi đường và $OB = OC$, nên là hình thoi.

b) Gọi $I$ là trung điểm $AD$. Ta cần chứng minh $HE \perp IE$. Do $BDCO$ là hình thoi nên $CD \parallel BO$, kéo theo $CD \perp AB$. Tam giác $BEC$ vuông tại $E$ có trung tuyến $EH$, nên $EH = HC = HB$, suy ra $\triangle HEC$ cân tại $H$ và $\widehat{HEC} = \widehat{HCE}$. Lại có $\widehat{HCE} = \widehat{HBO}$ (so le trong), $\widehat{HBO} = \widehat{BAO}$ và $\widehat{BAO} = \widehat{IEA}$, nên $\widehat{HEC} = \widehat{IEA}$. Cộng thêm $\widehat{IEC}$ vào hai vế, ta thu được $\widehat{HEI} = \widehat{DEA} = 90^\circ$.

c) Tương tự câu a, ta có $PQ \perp IB$. Ta chứng minh $CQ \perp IB$, tức là chứng minh $IC^2 - IQ^2 = BC^2 - BQ^2$:
$$IB^2 - IQ^2 = BC^2 - (IB^2 - IQ^2) \iff 2IB^2 - 2IQ^2 = 4BH^2$$
$$\iff 2(IH^2 - ID^2) + 2BH^2 = 4BH^2 \iff HD \cdot HA = HB \cdot HC \quad (\text{đúng}).$$
Vậy $CQ \perp BI$, suy ra $C, P, Q$ thẳng hàng.

### Thí dụ 4
Cho tam giác $ABC$, $M$ là trung điểm $BC$; $I, O$ lần lượt là tâm đường tròn nội tiếp và ngoại tiếp $\triangle ABC$. Chứng minh rằng $OI \perp AM$ khi và chỉ khi:
$$\frac{2}{BC} = \frac{1}{AB} + \frac{1}{AC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-27-thi-du-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4" />
  <figcaption>Minh họa Thí dụ 4.</figcaption>
</figure>

**Hướng dẫn.** Đặt $BC = a, CA = b, AB = c$; $R, r$ là bán kính ngoại tiếp và nội tiếp $\triangle ABC$. Theo định lý 4 điểm, $AM \perp OI \iff IA^2 - IM^2 = OA^2 - OM^2$.

Gọi $H$ là trực tâm $\triangle ABC$, khi đó $OM = \frac{1}{2}AH = \frac{a}{2\tan A}$. Do đó:
$$OA^2 - OM^2 = R^2 - \frac{4R^2\sin^2 A}{4\tan^2 A} = R^2\sin^2 A = \frac{a^2}{4}.$$
Mặt khác, theo công thức đường trung tuyến:
$$IA^2 - IM^2 = IA^2 - \frac{IB^2 + IC^2}{2} + \frac{a^2}{4}.$$
Đẳng thức tương đương với $2IA^2 = IB^2 + IC^2$. Biểu diễn theo $r$ và các cạnh $a, b, c$:
$$2r^2 + 2\left(\frac{b+c-a}{2}\right)^2 = r^2 + \left(\frac{a+c-b}{2}\right)^2 + r^2 + \left(\frac{a+b-c}{2}\right)^2.$$
Rút gọn thu được $8bc = 4ca + 4ab$, tương đương $\frac{2}{BC} = \frac{1}{AB} + \frac{1}{AC}$.

### Thí dụ 5 (Đề thi vào lớp 10 chuyên Toán TP. Hồ Chí Minh – 2017)
Cho $\triangle ABC$ có $AB < AC < BC$. Lấy $M \in BC$, $N \in AC$ sao cho $AN = AB = BM$. Giao điểm của $AM$ và $BN$ là $K$, hình chiếu của $K$ lên $AB$ là $H$. Chứng minh:
a) Tâm đường tròn nội tiếp $\triangle ABC$ nằm trên đường thẳng $KH$.
b) Các đường tròn nội tiếp $\triangle ACH$ và $\triangle BCH$ tiếp xúc với nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-28-thi-du-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5" />
  <figcaption>Minh họa Thí dụ 5.</figcaption>
</figure>

**Hướng dẫn.**
a) Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Do $\triangle ABN$ cân tại $A$ nên tia phân giác $AI$ cũng là đường cao: $AI \perp BN$. Tương tự $\triangle ABM$ cân tại $B$ nên $BI \perp AM$. Suy ra $I$ là trực tâm $\triangle ABK$. Vì $KH \perp AB$ nên $K, I, H$ thẳng hàng, tức $I \in KH$.

b) Gọi $(J)$ và $(L)$ lần lượt là đường tròn nội tiếp $\triangle ACH$ và $\triangle BCH$, tiếp xúc với $CH$ tại $D$ và $E$. Ta tính:
$$HD - HE = \frac{CH + AH - AC - (CH + HB - BC)}{2} = \frac{AH - AC - HB + BC}{2}$$
$$= \frac{\frac{AB + AC - BC}{2} - AC - \frac{BA + BC - AC}{2} + BC}{2} = 0.$$
Suy ra $D \equiv E$, nên hai đường tròn $(J)$ và $(L)$ tiếp xúc nhau tại điểm này.

### Thí dụ 6 (China MO, 2007)
Cho tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$, trực tâm $H$ và tâm ngoại tiếp $O$. Gọi $N = FD \cap AC$, $M = ED \cap AB$. Chứng minh $OH \perp MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-29-thi-du-6.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6" />
  <figcaption>Minh họa Thí dụ 6.</figcaption>
</figure>

**Hướng dẫn.** Gọi $T$ là trung điểm $OH$. Khi đó $T$ là tâm đường tròn Euler đi qua $D, E, F$. Vì $NF \cdot ND = NA \cdot NC$, phương tích của $N$ đối với $(T)$ và $(O)$ bằng nhau:
$$\mathcal{P}_{N/(T)} = \mathcal{P}_{N/(O)} \implies NT^2 - R_T^2 = NO^2 - R_O^2.$$
Chứng minh tương tự cho $M$: $MT^2 - R_T^2 = MO^2 - R_O^2$. Trừ vế theo vế thu được:
$$MT^2 - NT^2 = MO^2 - NO^2.$$
Theo định lý 4 điểm, $MN \perp OT$. Do $T \in OH$ nên $MN \perp OH$.

### Thí dụ 7 (Spring Mathematical Competition, Kazanlak)
Đường tròn nội tiếp bán kính $r$ của $\triangle ABC$ ($\widehat{B} > 90^\circ$) tiếp xúc với $AB, BC, CA$ tại $C_1, A_1, B_1$. Gọi $N = BC \cap B_1C_1$ và biết $AA_1 = 2A_1N = 2r\sqrt{3}$.
a) Tính độ dài $BN$.
b) Chứng minh $\widehat{ANC} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-30-thi-du-7.svg' | relative_url }}" alt="Hình vẽ Thí dụ 7" />
  <figcaption>Minh họa Thí dụ 7.</figcaption>
</figure>

**Hướng dẫn.** Đặt $BC = a, CA = b, AB = c$, nửa chu vi $p$. Không mất tính tổng quát giả sử $b > c$. Gọi $I$ là tâm nội tiếp $\triangle ABC$. Điều kiện $A_1N = r\sqrt{3}$ cho thấy $\triangle IA_1N$ là nửa tam giác đều.

Nếu chứng minh được $AA_1 \perp IN$ thì $\widehat{AA_1N} = 60^\circ$. Gọi $M$ là trung điểm $AA_1$, vì $AA_1 = 2r\sqrt{3}$ nên $\triangle MNA_1$ đều, kéo theo $\triangle AMN$ cân có góc ngoài bằng $60^\circ$, nên $\widehat{ANM} = \widehat{MAN} = 30^\circ$, suy ra $\widehat{ANC} = 90^\circ$.

Để chứng minh $AA_1 \perp IN$, ta kiểm tra $AI^2 - IA_1^2 = AN^2 - A_1N^2$. Áp dụng định lý côsin cho $\triangle ANB$:
$$AN^2 = c^2 + BN^2 + 2c \cdot BN \cos\widehat{ABN} = c^2 + BN^2 + 2c \cdot BN \cdot \frac{a^2 + c^2 - b^2}{2ac}.$$
Áp dụng định lý Menelaus cho $\triangle ABC$ với cát tuyến $B_1C_1N$:
$$\frac{C_1A}{C_1B} \cdot \frac{NB}{NC} \cdot \frac{B_1C}{B_1A} = 1 \iff \frac{p-c}{p-b} \cdot \frac{BN}{BN+a} = 1 \iff BN = \frac{a(p-b)}{b-c}.$$
Chú ý $A_1N = BN + p - b$, ta tính:
$$AN^2 - A_1N^2 = c^2 - (p-b)^2 + BN \cdot \frac{a^2 + c^2 - b^2 - a^2 - ac + ab}{a}$$
$$= c^2 - (p-b)^2 - \frac{a(p-b)}{b-c} \cdot \frac{2(b-c)(p-a)}{a}$$
$$= c^2 - (p-b)^2 - 2(p-a)(p-b) = (p-a)^2 = AI^2 - IC_1^2 = AI^2 - IA_1^2.$$
Suy ra $AA_1 \perp IN$, hoàn tất chứng minh.

## Bài tập áp dụng

1. Cho tứ giác $ABCD$ có $AB = AD$ và $\widehat{B} = \widehat{D} = 90^\circ$. Hai điểm $E, F$ thay đổi lần lượt trên $CD, BC$ sao cho $AE \perp DF$. Chứng minh $AF \perp BE$.
2. Dựng ra phía ngoài $\triangle ABC$ các tam giác $\triangle BCD, \triangle CAE, \triangle ABF$ lần lượt cân tại $D, E, F$. Chứng minh các đường thẳng qua $A, B, C$ tương ứng vuông góc với $EF, FD, DE$ đồng quy.
3. Cho $\triangle ABC$ cân tại $A$ có $\widehat{A} < 90^\circ$. $T$ là trung điểm cung nhỏ $BC$ của đường tròn ngoại tiếp $\triangle ABC$, $P$ thuộc tia đối tia $CB$. Lấy $X \in AB, Y \in AC$ sao cho $AXPY$ là hình bình hành. Chứng minh $XY \perp PT$.
4. Cho $\triangle ABC$ có trực tâm $H$ thỏa mãn $AH \cdot BH \cdot CH = 3$ và $AH^2 + BH^2 + CH^2 = 7$.
   a) Tìm bán kính đường tròn ngoại tiếp $\triangle ABC$.
   b) Tìm giá trị lớn nhất của diện tích $\triangle ABC$.
5. Cho $\triangle ABC$ nội tiếp $(O)$ đường kính $BK$. Trên tia đối các tia $BA, BC$ lần lượt lấy $M, N$ sao cho $AM = CN = p$ ($p$ là nửa chu vi $\triangle ABC$). Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Chứng minh $KI \perp MN$.
6. Cho $\triangle ABC$ có trực tâm $H$ và điểm $P$ nằm trong tam giác. Gọi $L, M, N$ lần lượt là chân đường vuông góc hạ từ $H$ xuống $PA, PB, PC$. Giả sử $X, Y, Z$ theo thứ tự là giao điểm của $HL, HM, HN$ với $BC, CA, AB$. Chứng minh $X, Y, Z$ thẳng hàng.
7. Từ điểm $A$ ngoài $(O)$ kẻ hai tiếp tuyến $AB, AC$ ($B, C$ là tiếp điểm). Gọi $H = AO \cap BC$. Lấy điểm $M$ bất kỳ trên đoạn $BH$, đường thẳng qua $M$ vuông góc $MO$ cắt $AC, AB$ tại $P, Q$.
   a) Chứng minh $\triangle OPQ$ cân.
   b) Lấy $R \in CH$ sao cho $PR \parallel OA$. Chứng minh $CR = HM$.
   c) Kẻ đường kính $CD$ của $(O)$. Gọi $K$ đối xứng với $H$ qua $B$, đường thẳng qua $B$ song song $AD$ cắt $AK$ tại $N$. Chứng minh tứ giác $ACDK$ nội tiếp.
   d) Đường thẳng qua $B$ vuông góc $OC$ cắt $AH$ tại $E$. Chứng minh $NB$ là phân giác trong góc $\widehat{KNE}$.
