---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 59 & Đề bài toán 61"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-59"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Bản, Lê Mai & Trần Thanh Hưng"
issue: 539
month: 5
year: 2022
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/539/10-nhieu-cach-giai-cho-mot-bai-toan-59/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 59 (IMO 2018)

**Bài toán 59.** *Cho $(O)$ là đường tròn ngoại tiếp $\triangle ABC$. Các điểm $D, E$ lần lượt nằm trong các đoạn thẳng $AB$ và $AC$ sao cho $AD = AE$. Các đường trung trực của $BD$ và $CE$ cắt các cung nhỏ $AB$ và $AC$ của $(O)$ tại các điểm $F, G$. Chứng minh rằng $DE$ song song với $FG$.*

### Cách 1

Ta xét hai bổ đề nhỏ sau đây:
- **Bổ đề 1.** *Cho $\triangle ABC$ nội tiếp $(O)$. Gọi $M, N$ là trung điểm $AB, AC$. Đường trung trực $AB, AC$ lần lượt cắt cung nhỏ $AB, AC$ tại $P, Q$; $PQ$ cắt $AB, AC$ tại $I, J$. Chứng minh $\triangle AIJ$ cân tại $A$.*
  *Chứng minh.* Do $\triangle OQP$ cân tại $O$ nên $\widehat{OPQ} = \widehat{OQP} \Rightarrow \widehat{AIJ} = \widehat{AJI}$.
- **Bổ đề 2.** *Cho đường tròn $(O)$ và điểm $O'$ sao cho $OA \parallel O'D$, $OB \parallel O'C$ (với $A, B, C, D \in (O)$) và khoảng cách từ $OA, OB$ lần lượt tới $O'D, O'C$ bằng nhau. Khi đó $AB \parallel CD$.*
  *(Gợi ý: kéo dài $OA, OB$ cắt $O'C, O'D$ tại $K, E$ thì $EOKO'$ là hình thoi, suy ra $OO'$ là phân giác của $\widehat{AOB}$ và $\widehat{DO'C}$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-10-c1.svg' | relative_url }}" alt="Hình vẽ Bổ đề 1, Bổ đề 2 và Cách 1 Bài toán 59">
</figure>

Quay trở lại Bài toán 59: Gọi $I, L, M, J, K, P, N$ lần lượt là trung điểm của $AD, AB, BD, AE, AC, CE, DE$. Gọi $O' = FM \cap GP$; $OL, OK$ cắt cung nhỏ $AB, AC$ tại $F', G'$.
Ta có $MN \parallel BE$, $LJ \parallel BE$ và $MN = \dfrac{BE}{2} = LJ \Rightarrow MLJN$ là hình bình hành $\Rightarrow LM = NJ = \dfrac{AD}{2}$.
Tương tự $NPKI$ là hình bình hành $\Rightarrow PK = NI = \dfrac{AE}{2} = \dfrac{AD}{2}$, nên $PK = LM$.
Áp dụng Bổ đề 2 suy ra $FG \parallel F'G'$. Theo Bổ đề 1 suy ra $F'G' \parallel DE$, vậy $FG \parallel DE$ (hoặc trùng $DE$).

### Cách 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-10-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 59">
</figure>

Gọi $M, N$ lần lượt là điểm đối xứng của $D, E$ qua $AF$ và $AG$. Khi đó $FM = FD = FB$, $\widehat{MAF} = \widehat{BAF}$ và $\widehat{AMF} = \widehat{ADF}$. Vì $\widehat{ADF} + \widehat{BDF} = 180^\circ$ và $\widehat{BDF} = \widehat{FBD}$ nên $\widehat{FBD} + \widehat{AMF} = 180^\circ \Rightarrow ABFM$ nội tiếp $(O) \Rightarrow M \in (O)$. Tương tự $N \in (O)$.
Suy ra $AM = AD = AE = AN$, nên $MDEN$ nội tiếp đường tròn tâm $A$, do đó $\widehat{MND} = \widehat{MED}$.
Mặt khác $\widehat{EGA} = \widehat{AGN} = \widehat{AGM} \Rightarrow G, E, M$ thẳng hàng, suy ra $\widehat{MNF} = \widehat{MGF} = \widehat{MND} = \widehat{MED}$, hay $DE \parallel FG$ (hoặc trùng $FG$).

### Cách 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-10-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 59">
</figure>

Gọi $I, J$ lần lượt thuộc cung nhỏ $AG$ và $AF$ sao cho $GI = GC$, $FB = FJ$; gọi $H, K$ là giao điểm của $AB, AC$ với $GF$.
Dễ thấy $\triangle AJF = \triangle ADF$ (do $ABFJ$ nội tiếp nên $\widehat{FBA} + \widehat{AJF} = 180^\circ \Rightarrow \widehat{ADF} = \widehat{AJF}$, $\widehat{JAF} = \widehat{FAD}$, $FJ = FB = FD$) $\Rightarrow AJ = AD$. Tương tự $AI = AE \Rightarrow AJ = AI$.
Lại có $\widehat{AHK} = \dfrac{1}{2}(\text{sđ}\widehat{BF} + \text{sđ}\widehat{IG} + \text{sđ}\widehat{IA})$ và $\widehat{AKH} = \dfrac{1}{2}(\text{sđ}\widehat{CG} + \text{sđ}\widehat{FJ} + \text{sđ}\widehat{AJ})$. Vì $BF = FJ, CG = GI, IA = AJ$ nên $\widehat{AHK} = \widehat{AKH} \Rightarrow \triangle AHK$ cân tại $A \Rightarrow DE \parallel FG$ (hoặc trùng $FG$).

### Cách 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-10-c4.svg' | relative_url }}" alt="Hình vẽ Cách 4 Bài toán 59">
</figure>

Gọi $M, N$ lần lượt là giao điểm của $GE, FD$ với $(O)$. Ta có $\triangle BFD$ cân tại $F$ nên $\widehat{FBD} = \widehat{FDB} = \widehat{ADN} = \widehat{ANF} \Rightarrow \triangle ADN$ cân tại $A \Rightarrow AD = AN$. Tương tự $AM = AE$, nên $MDEN$ nội tiếp đường tròn tâm $A$ bán kính $AD$. Suy ra $\widehat{MND} = \widehat{MED}$, mà $\widehat{MND} = \widehat{MNF} = \widehat{MGF} = \widehat{EGF}$, suy ra $\widehat{EGF} = \widehat{MED} \Rightarrow DE \parallel FG$ (hoặc trùng $FG$).

*NGUYỄN VĂN BẢN (GV THCS Thanh Yên, huyện Điện Biên, Điện Biên)*
*Nhận xét:* Ghi nhận bạn Trương Quang An (Quảng Ngãi) có lời giải tương tự Cách 4. — *LÊ MAI (Hà Nội)*

## Đề bài mới — Bài toán 61

Mời các bạn gửi lời giải Bài toán 61 về Tòa soạn trước ngày 30.6.2022.

**Bài toán 61.** *Cho tam giác $ABC$ cân tại $A$, nội tiếp đường tròn $(O)$. $D$ và $E$ lần lượt là trung điểm của $AB$ và $AC$. $G$ là trọng tâm tam giác $ADC$. Chứng minh $GO$ vuông góc với $DC$.*

*TRẦN THANH HƯNG (GV THCS Võ Trứ, Tuy An, Phú Yên)*
