---
layout: thtt_article
title: "Vận dụng hệ thức lượng trong đường tròn để chứng minh hình học"
slug: "03-van-dung-he-thuc-luong-trong-duong-tron-de-chung-minh-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Hà Văn Nhân (GV THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: 392
month: "02"
year: 2010
magazine_pages: "2–3, 31"
pages: "2–3, 31"
lang: vi
permalink: /thtt/392/03-van-dung-he-thuc-luong-trong-duong-tron-de-chung-minh-hinh-hoc/
---

Trong các kì thi học sinh giỏi, thi vào lớp 10 THPT ta thường gặp các bài toán chứng minh tứ giác nội tiếp, chứng minh đường thẳng là tiếp tuyến của đường tròn,... Bài viết này giới thiệu cùng bạn đọc cách vận dụng các hệ thức giữa các đoạn cát tuyến và các đoạn tiếp tuyến, làm cho lời giải bài toán trở nên đơn giản, ngắn gọn hơn.

Trước hết, ta nhắc lại các hệ thức sau đây:

- **Mệnh đề 1.** *Nếu hai cát tuyến $AB$ và $CD$ của một đường tròn cắt nhau tại một điểm $M$ ($M$ nằm trong hoặc ngoài đường tròn) thì ta có $MA \cdot MB = MC \cdot MD$.*
- **Mệnh đề 2 (Mệnh đề đảo của mệnh đề 1).** *Nếu hai đường thẳng $AB$ và $CD$ cắt nhau tại $M$ và có $MA \cdot MB = MC \cdot MD$ (trong đó $M$ cùng nằm trong hoặc cùng nằm ngoài hai đoạn thẳng $AB, CD$) thì bốn điểm $A, B, C, D$ cùng thuộc một đường tròn.*
- **Mệnh đề 3.** *Cho đường tròn $(O)$ và điểm $M$ nằm bên ngoài đường tròn đó. Qua điểm $M$ kẻ tiếp tuyến $MT$ ($T$ là tiếp điểm) và cát tuyến $MAB$ ($A, B \in (O)$). Khi đó ta có $MT^2 = MA \cdot MB$.*
- **Mệnh đề 4 (Mệnh đề đảo của mệnh đề 3).** *Cho góc $xMy$ khác góc bẹt. Trên tia $Mx$ lấy hai điểm $A, B$. Trên tia $My$ lấy điểm $T$. Khi đó nếu $MT^2 = MA \cdot MB$ thì $MT$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $ABT$.*

Việc chứng minh các mệnh đề trên khá đơn giản, xin dành cho bạn đọc. Sau đây ta xét một số bài toán áp dụng các mệnh đề trên.

### Bài toán 1

*Cho tam giác $ABC$ có hai góc $\widehat{ABC}$ và $\widehat{ACB}$ nhọn. Các đường cao $BD, CE$ của tam giác cắt nhau tại $H$. Chứng minh rằng*

$$BH \cdot BD + CH \cdot CE = BC^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/03-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với hai đường cao BD, CE cắt nhau tại H">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** (h. 1). Kẻ $HK \perp BC$. Dễ thấy tứ giác $CDHK$ nội tiếp nên theo Mệnh đề 1 ta có:

$$BH \cdot BD = BK \cdot BC \qquad (1)$$

Tương tự, vì tứ giác $BEHK$ nội tiếp nên theo Mệnh đề 1 ta có:

$$CH \cdot CE = CK \cdot CB \qquad (2)$$

Cộng theo vế hai đẳng thức $(1)$ và $(2)$ ta có:

$$BH \cdot BD + CH \cdot CE = BC(BK + CK) = BC^2. \quad \blacksquare$$

**Nhận xét.**
- Nếu góc $\widehat{ABC} > 90^\circ$ thì ta được hệ thức $CH \cdot CE - BH \cdot BD = BC^2$.
- Nếu góc $\widehat{ACB} > 90^\circ$ thì ta được hệ thức $BH \cdot BD - CH \cdot CE = BC^2$.

### Bài toán 2

*Từ điểm $A$ nằm ngoài đường tròn $(O)$, kẻ các tiếp tuyến $AB, AC$ tới đường tròn ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$. $EF$ là một dây cung đi qua $H$. Chứng minh rằng:*

*a) $AEOF$ là tứ giác nội tiếp.*

*b) $AO$ là tia phân giác của góc $\widehat{EAF}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/03-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tiếp tuyến AB, AC và dây cung EF qua H">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** (h. 2).

a) Ta có $OB \perp AB$, $OC \perp AC$ nên tứ giác $ABOC$ nội tiếp, do đó theo Mệnh đề 1 ta có $AH \cdot OH = BH \cdot HC$. Mặt khác, cũng theo Mệnh đề 1 ta có $HB \cdot HC = HE \cdot HF$. Suy ra $AH \cdot OH = EH \cdot HF$. Theo Mệnh đề 2 suy ra tứ giác $AEOF$ nội tiếp.

b) Xét đường tròn ngoại tiếp tứ giác $AEOF$. Ta có $OE = OF$, suy ra $\widehat{EAO} = \widehat{FAO}$ (góc chắn các cung bằng nhau). Do đó $AO$ là tia phân giác của góc $\widehat{EAF}$. $\blacksquare$

### Bài toán 3

*Cho tam giác $ABC$ cân tại $A$ có $AB = \dfrac{2}{3}BC$ và đường cao $AE$. Đường tròn tâm $O$ nội tiếp tam giác $ABC$ tiếp xúc với $AC$ tại $F$.*

*a) Chứng minh rằng tứ giác $OECF$ nội tiếp và $BF$ là tiếp tuyến của đường tròn ngoại tiếp tứ giác đó.*

*b) Gọi $M$ là giao điểm thứ hai của $BF$ với đường tròn $(O)$. Chứng minh rằng tứ giác $BMOC$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/03-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tam giác cân ABC và đường tròn nội tiếp (O)">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải** (h. 3).

a) Đặt $BC = 6a$. Ta có $BE = CE = CF = 3a$, $AB = AC = 4a$. Suy ra $AF = AC - CF = a$. Vì $OE \perp CE$ và $OF \perp CF$ nên tứ giác $OECF$ nội tiếp.

Kẻ $FH \perp BC$ ($H \in BC$) thì $FH \parallel AE$. Sử dụng định lí Thales ta có $\dfrac{CH}{CE} = \dfrac{CF}{CA} = \dfrac{3}{4}$. Suy ra $CH = \dfrac{3}{4}CE = \dfrac{9}{4}a \Rightarrow BH = BC - HC = \dfrac{15}{4}a$.

Áp dụng định lí Pythagore cho các tam giác vuông $BHF$ và $CHF$, ta có:

$$BF^2 - BH^2 = FH^2 = FC^2 - CH^2 \Rightarrow BF^2 - \frac{15^2}{4^2}a^2 = (3a)^2 - \frac{9^2}{4^2}a^2 \Rightarrow BF^2 = 18a^2 \qquad (1)$$

Mặt khác, ta có $BE \cdot BC = 3a \cdot 6a = 18a^2$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $BF^2 = BE \cdot BC$. Theo Mệnh đề 4 suy ra $BF$ là tiếp tuyến của đường tròn ngoại tiếp tứ giác $OECF$.

b) Theo câu a) ta có $\widehat{OFB} = \widehat{OCF} = \widehat{OCB}$. Lại có $\widehat{OFB} = \widehat{OMF}$ nên $\widehat{OCB} = \widehat{OMF}$. Từ đó suy ra tứ giác $BMOC$ nội tiếp. $\blacksquare$

### Bài toán 4

*Cho đường tròn tâm $O$ đường kính $AB$. Vẽ đường tròn tâm $A$ cắt đường tròn $(O)$ tại $C$ và $D$. Kẻ dây cung $BN$ của đường tròn $(O)$ cắt đường tròn $(A)$ tại điểm $E$. Chứng minh rằng $NE^2 = NC \cdot ND$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/03-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường tròn (O) đường kính AB và đường tròn (A)">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải** (h. 4). Gọi $F$ là giao điểm thứ hai của $BN$ và đường tròn $(A)$. Do $AN \perp EF$ nên $N$ là trung điểm của $EF$. Gọi $M$ là giao điểm thứ hai của $DN$ với đường tròn $(A)$.

Dễ thấy $\overparen{BC} = \overparen{BD}$, suy ra $\widehat{CNB} = \widehat{BND} = \widehat{MNF}$. Do đó $\widehat{ANC} = \widehat{ANM}$, suy ra $C$ và $M$ đối xứng nhau qua đường $AN$ nên $NC = NM$. Từ đó ta có $NC \cdot ND = NM \cdot ND = NE \cdot NF$ (theo Mệnh đề 1). Vậy $NC \cdot ND = NE^2$ (đpcm). $\blacksquare$

### Bài toán 5

*Cho nửa đường tròn tâm $O$ đường kính $AB$. Điểm $C$ thuộc bán kính $OA$. Đường thẳng vuông góc với $AB$ tại $C$ cắt nửa đường tròn tại $D$. Đường tròn tâm $I$ tiếp xúc với nửa đường tròn và tiếp xúc với các đoạn thẳng $CA, CD$. Gọi $E$ là tiếp điểm của $AC$ với đường tròn $(I)$. Chứng minh rằng $BD = BE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/03-hinh-5.svg' | relative_url }}" alt="Hình 5 — Nửa đường tròn (O) đường kính AB và đường tròn (I)">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải** (h. 5). Vì $AB$ là đường kính nên $\triangle ADB$ vuông tại $D$. Suy ra:

$$BD^2 = BC \cdot BA \qquad (1)$$

Gọi $K, H$ lần lượt là tiếp điểm của đường tròn $(I)$ với đường tròn $(O)$ và $CD$ (h. 5). Các tam giác cân $IKH$ và $OKB$ có $\widehat{KOB} = \widehat{KIH}$ (đồng vị) nên $\widehat{IKH} = \widehat{OKB}$. Suy ra $K, H, B$ thẳng hàng. Theo Mệnh đề 3, ta có:

$$BE^2 = BH \cdot BK \qquad (2)$$

Tứ giác $AKHC$ nội tiếp. Theo Mệnh đề 1 ta có:

$$BH \cdot BK = BC \cdot BA \qquad (3)$$

Từ $(1)$, $(2)$ và $(3)$ suy ra $BD = BE$. $\blacksquare$

### Bài tập tự luyện

1. Cho điểm $C$ thuộc nửa đường tròn có đường kính $AB$, $E$ thuộc nửa đường tròn sao cho $HC$ là tia phân giác của góc $\widehat{DHE}$ (với $H \in AB$, $D$ là giao điểm tương ứng). Chứng minh rằng $HC^2 = HD \cdot HE$.
2. Từ điểm $A$ ở ngoài đường tròn tâm $O$, vẽ các tiếp tuyến $AB, AC$ với đường tròn ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$. Kẻ dây cung $EF$ bất kì qua $H$. Chứng minh rằng $AO$ là tia phân giác của góc $\widehat{EAF}$.
3. Cho hình vuông $ABCD$ có cạnh dài $2\text{ cm}$. Tính bán kính của đường tròn đi qua $A$ và $B$, biết rằng tiếp tuyến từ $D$ đến đường tròn bằng $4\text{ cm}$.
4. Cho hai đường tròn $(O; R)$ và $(O'; r)$ tiếp xúc ngoài nhau tại $D$. Từ điểm $A$ trên đường tròn $(O)$ kẻ tiếp tuyến $AA'$ với đường tròn $(O')$. Tính độ dài $AA'$ theo $AD, R, r$.
5. Cho tam giác $ABC$ có trung tuyến $AM$, phân giác $AD$. Đường tròn ngoại tiếp tam giác $ADM$ cắt $AB, AC$ theo thứ tự ở $E$ và $F$. Chứng minh rằng $BE = CF$.
