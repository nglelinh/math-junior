---
layout: thtt_article
title: "Khai thác bài toán Langley"
slug: "01-khai-thac-bai-toan-langley"
section: "Dành cho Trung học cơ sở"
author: "NGƯT Nguyễn Phước (Hiệu trưởng THCS Lê Hồng Phong, Huế)"
issue: 446
month: "08"
year: 2014
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/446/01-khai-thac-bai-toan-langley/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Bài toán Langley (Langley's problem)* do nhà toán học *Edward M. Langley* đề xuất tháng 10 năm 1922, được đăng ở *"The Mathematical Gazette"* của Anh. Bài toán Langley nổi tiếng vì nó là bài toán về "góc ngẫu nhiên", mới trông qua thì thấy rất đơn giản nhưng khi tìm cách giải nó thì không dễ tí nào.

**BÀI TOÁN LANGLEY.** *Cho tam giác $ABC$ cân tại $A$ ($AB = AC$) với $\widehat{BAC} = 20^\circ$. Trên cạnh $AC$ lấy điểm $D$ sao cho $\widehat{DBC} = 50^\circ$. Trên cạnh $AB$ lấy điểm $E$ sao cho $\widehat{ECB} = 60^\circ$. Tính số đo góc $DEC$.*

Trong quá trình bồi dưỡng học sinh giỏi và tham khảo tài liệu trên Internet, tác giả bài viết này đã biên soạn 10 cách giải cho bài toán gốc mà *Edward M. Langley* đề xuất. Sau đây là lời giải vắn tắt của 5 trong 10 cách giải đó.

### Cách giải 1 (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h1.svg' | relative_url }}" alt="Hình 1 - Cách giải 1 bài toán Langley">
  <figcaption>Hình 1</figcaption>
</figure>

Tam giác $ABC$ cân tại $A$ và $\widehat{BAC} = 20^\circ$ nên $\widehat{ABC} = \widehat{BCA} = 80^\circ$. Trên $AB$ lấy điểm $K$ sao cho $\widehat{BKC} = 80^\circ$. Lúc đó $\triangle BKC$ cân tại $C$, suy ra $CK = BC$ và $\widehat{KCB} = 20^\circ$.

Ta có: $\widehat{BEC} = 40^\circ$, $\widehat{KCE} = 40^\circ$. Suy ra $\widehat{BEC} = \widehat{KCE} \implies \triangle KEC$ cân tại $K \implies KE = KC$. $\triangle DBC$ cân tại $C \implies CB = DC$; $\triangle CKD$ đều $\implies CK = CD = KD \implies \triangle EKD$ cân tại $K$.

Lại có: $\widehat{DKE} = 40^\circ$ nên $\widehat{KED} = 70^\circ$. Mà $\widehat{KED} = \widehat{KEC} + \widehat{DEC}$ và $\widehat{KEC} = 40^\circ$, do đó $\widehat{DEC} = 30^\circ$.

### Cách giải 2 (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h2.svg' | relative_url }}" alt="Hình 2 - Cách giải 2 bài toán Langley">
  <figcaption>Hình 2</figcaption>
</figure>

Trên $AC$ lấy $D'$ sao cho $\widehat{CBD'} = 60^\circ$; $BD'$ cắt $EC$ tại $P$. Dễ thấy $\triangle BCP$ và $\triangle EPD'$ là các tam giác đều. Suy ra $BC = BP = CP$ và $PE = ED' = PD'$. $\triangle DBC$ cân tại $C \implies CB = DC \implies \triangle PCD$ cân tại $C \implies \widehat{CPD} = (180^\circ - \widehat{PCD}) : 2 = 80^\circ$.

Ta có $\widehat{DPD'} = 40^\circ, \widehat{PD'D} = 40^\circ \implies \widehat{DPD'} = \widehat{PD'D} \implies \triangle PD'D$ cân tại $D \implies DP = D'D$. $\triangle PED = \triangle D'ED$ (c.c.c) nên $\widehat{DEC} = \widehat{D'ED} = \widehat{PED'} : 2 = 60^\circ : 2 = 30^\circ$.

### Cách giải 3 (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h3.svg' | relative_url }}" alt="Hình 3 - Cách giải 3 bài toán Langley">
  <figcaption>Hình 3</figcaption>
</figure>

Trên $AC$ lấy $D'$ sao cho $\widehat{CBD'} = 60^\circ$. $BD'$ cắt $EC$ tại $P$. Dễ thấy $\triangle BCP$ và $\triangle EPD'$ là các tam giác đều $\implies BC = BP = CP; PE = ED' = PD'; ED' \parallel BC$. $\triangle DBC$ cân tại $C \implies CB = DC \implies BP = DC$.

Đường thẳng song song với $AB$ kẻ từ $C$ cắt $D'E$ tại $H$. Tứ giác $BCHE$ là hình bình hành. Dễ thấy $\widehat{EBP} = \widehat{ECD} = \widehat{DCH} = 20^\circ$. $\triangle BPE = \triangle CDH$ (c.g.c) $\implies \widehat{DHC} = \widehat{BEP} = 40^\circ$. Mặt khác $\widehat{EHC} = \widehat{ABC} = 80^\circ$ nên $HD$ là phân giác góc $EHC$. Lại có $CD$ là phân giác của góc $ECH \implies ED$ là phân giác của góc $CEH$. Do đó $\widehat{DEC} = \widehat{CEH} : 2 = 30^\circ$.

### Cách giải 4 (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h4.svg' | relative_url }}" alt="Hình 4 - Cách giải 4 bài toán Langley">
  <figcaption>Hình 4</figcaption>
</figure>

Dựng đường tròn $(C; CE)$ cắt tia $CB$ tại $U$ và $AC$ tại $V$. $\triangle EUC$ đều $\implies EU = UC = CE$; $\widehat{UEC} = \widehat{ECU} = 60^\circ$. $\triangle AEC$ cân tại $E \implies AE = EC$. $\triangle ECV$ cân tại $C \implies \widehat{CVE} = \widehat{CEV} = (180^\circ - \widehat{ACE}) : 2 = 80^\circ$.

$\triangle BEU = \triangle VAE$ (c.g.c) $\implies EV = UB$. $\triangle DBC$ cân tại $C \implies CB = DC \implies BU = CU - BC = CV - CD = DV$. Vì thế $\triangle DEV$ cân tại $V$ ($VE = VD$). Cho nên $\widehat{DEV} = (180^\circ - \widehat{EVD}) : 2 = 50^\circ$. Do đó $\widehat{DEC} = \widehat{CEV} - \widehat{VED} = 80^\circ - 50^\circ = 30^\circ$.

### Cách giải 5 *(Bạn đọc tự vẽ hình)*

Gọi $B'$ là điểm đối xứng với $B$ qua $AC$; $C'$ là điểm đối xứng với $C$ qua $AB$, ta có: $\widehat{ABD} = \widehat{AB'D} = 30^\circ$; $\widehat{BAC'} = \widehat{CAB'} = \widehat{ECA} = \widehat{EC'A} = 20^\circ$; $\widehat{BEC'} = \widehat{BEC} = 40^\circ$; $AC' = AB = AC = AB'$.

$\triangle AB'C'$ đều (vì $AC' = AB'$; $\widehat{C'AB'} = 60^\circ$). Lại có $B'D$ là phân giác của góc $AB'C'$ nên $B'D$ là đường trung trực của đoạn thẳng $AC'$. $\triangle AEC'$ cân tại $E \implies EA = EC'$. Vì thế $E$ nằm trên đường trung trực của đoạn thẳng $AC'$, tức là $E \in B'D$. $B'D$ cắt $AC'$ tại $J$, ta có:

$$\widehat{JEC'} + \widehat{BEC'} + \widehat{BEC} + \widehat{DEC} = 180^\circ \Leftrightarrow 70^\circ + 40^\circ + 40^\circ + \widehat{DEC} = 180^\circ \Leftrightarrow \widehat{DEC} = 30^\circ.$$

---

## 53 biến thể góc nguyên của Bài toán Langley

Trong thư gửi cho ông *Hyacinthists* về *Bài toán Langley*, ông *Nikos Dergiades* đã sử dụng máy tính, gán cho các góc $\widehat{BAC}, \widehat{ABC}, \widehat{ACB}, \widehat{ECB}, \widehat{DBC}$ có số đo là các số nguyên, có tất cả $113564$ trường hợp và đã phát hiện $53$ trường hợp số đo góc $DEC$ là số nguyên. Tác giả bài viết cũng đã dùng phần mềm *GeoGebra* để kiểm tra chính xác $53$ trường hợp là biến thể của *Bài toán Langley* như sau:

| STT | $\widehat{BAC}$ | $\widehat{ABC}=\widehat{ACB}$ | $\widehat{ECB}$ | $\widehat{DBC}$ | $\widehat{DEC}$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 120 | 30 | 24 | 12 | 6 |
| 2 | 120 | 30 | 24 | 18 | 12 |
| 3 | 72 | 54 | 39 | 21 | 12 |
| 4 | 72 | 54 | 39 | 27 | 18 |
| 5 | 72 | 54 | 42 | 24 | 12 |
| 6 | 72 | 54 | 42 | 30 | 18 |
| 7 | 72 | 54 | 48 | 24 | 6 |
| 8 | 72 | 54 | 48 | 42 | 24 |
| 9 | 72 | 54 | 51 | 39 | 9 |
| 10 | 72 | 54 | 51 | 42 | 12 |
| 11 | 56 | 62 | 59 | 31 | 3 |
| 12 | 56 | 62 | 59 | 56 | 28 |
| 13 | 52 | 64 | 58 | 32 | 6 |
| 14 | 52 | 64 | 58 | 52 | 26 |
| 15 | 48 | 66 | 57 | 33 | 9 |
| 16 | 48 | 66 | 57 | 48 | 24 |
| 17 | 44 | 68 | 56 | 34 | 12 |
| 18 | 44 | 68 | 56 | 44 | 22 |
| 19 | 40 | 70 | 55 | 35 | 15 |
| 20 | 40 | 70 | 55 | 40 | 20 |
| 21 | 36 | 72 | 54 | 36 | 18 |
| 22 | 32 | 74 | 53 | 32 | 16 |
| 23 | 32 | 74 | 53 | 37 | 21 |
| 24 | 28 | 76 | 52 | 28 | 14 |
| 25 | 28 | 76 | 52 | 38 | 24 |
| 26 | 24 | 78 | 51 | 24 | 12 |
| 27 | 24 | 78 | 51 | 39 | 27 |
| 28 | 20 | 80 | 50 | 20 | 10 |
| 29 | 20 | 80 | 50 | 40 | 30 |
| 30 | 20 | 80 | 60 | 30 | 10 |
| 31 | 20 | 80 | 60 | 50 | 30 |
| 32 | 20 | 80 | 65 | 25 | 5 |
| 33 | 20 | 80 | 65 | 60 | 40 |
| 34 | 20 | 80 | 70 | 50 | 10 |
| 35 | 20 | 80 | 70 | 60 | 20 |
| 36 | 16 | 82 | 49 | 16 | 8 |
| 37 | 16 | 82 | 49 | 41 | 33 |
| 38 | 12 | 84 | 42 | 18 | 12 |
| 39 | 12 | 84 | 42 | 30 | 24 |
| 40 | 12 | 84 | 48 | 12 | 6 |
| 41 | 12 | 84 | 48 | 42 | 36 |
| 42 | 12 | 84 | 57 | 33 | 15 |
| 43 | 12 | 84 | 57 | 42 | 24 |
| 44 | 12 | 84 | 66 | 42 | 12 |
| 45 | 12 | 84 | 66 | 54 | 24 |
| 46 | 12 | 84 | 69 | 21 | 3 |
| 47 | 12 | 84 | 69 | 66 | 48 |
| 48 | 12 | 84 | 72 | 42 | 6 |
| 49 | 12 | 84 | 72 | 66 | 30 |
| 50 | 8 | 86 | 47 | 8 | 4 |
| 51 | 8 | 86 | 47 | 43 | 39 |
| 52 | 4 | 88 | 46 | 4 | 2 |
| 53 | 4 | 88 | 46 | 44 | 42 |

---

## Cách giải một số trường hợp đặc biệt

Hoàn toàn không dễ để đưa ra đầy đủ cách giải cho các trường hợp trên. Tác giả bài viết cùng các em học sinh trong lớp bồi dưỡng học sinh giỏi Toán của Phòng GD&amp;ĐT Thành phố Huế năm học 2013 – 2014 đã cố gắng đưa ra cách giải cho một số trường hợp sau:

### Trường hợp 28 (h.5): $\widehat{BAC}=20^\circ, \widehat{ABC}=\widehat{ACB}=80^\circ, \widehat{ECB}=50^\circ, \widehat{DBC}=20^\circ$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h5.svg' | relative_url }}" alt="Hình 5 - Trường hợp 28">
  <figcaption>Hình 5</figcaption>
</figure>

Tam giác $EBC$ có $\widehat{BCE} = 50^\circ$, $\widehat{EBC} = 80^\circ$ nên $\widehat{BEC} = 50^\circ$, suy ra $\triangle EBC$ cân tại $B \implies EB = BC$. Tương tự, $\triangle BDC$ cân tại $B \implies BD = BC$. Tam giác $EBD$ có $\widehat{EBD} = \widehat{EBC} - \widehat{DBC} = 60^\circ$ và $BE = BD (= BC)$ nên là tam giác đều. Do đó $\widehat{DEC} = \widehat{BED} - \widehat{BEC} = 60^\circ - 50^\circ = 10^\circ$.

### Trường hợp 29 (h.6): $\widehat{BAC}=20^\circ, \widehat{ABC}=\widehat{ACB}=80^\circ, \widehat{ECB}=50^\circ, \widehat{DBC}=40^\circ$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h6.svg' | relative_url }}" alt="Hình 6 - Trường hợp 29">
  <figcaption>Hình 6</figcaption>
</figure>

Tam giác $BEC$ cân tại $B$ (vì $\widehat{BEC} = \widehat{BCE} = 50^\circ$). Lại có $BD$ là phân giác góc $BEC$ (vì $\widehat{CBD} = \widehat{EBD} = 40^\circ$) nên $BD$ là đường trung trực của đoạn thẳng $EC$. Suy ra $DE = DC \implies \triangle EDC$ cân tại $D$. Vì vậy $\widehat{DEC} = \widehat{DCE} = \widehat{ACB} - \widehat{ECB} = 80^\circ - 50^\circ = 30^\circ$.

### Trường hợp 30 (h.7): $\widehat{BAC}=20^\circ, \widehat{ABC}=\widehat{ACB}=80^\circ, \widehat{ECB}=60^\circ, \widehat{DBC}=30^\circ$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h7.svg' | relative_url }}" alt="Hình 7 - Trường hợp 30">
  <figcaption>Hình 7</figcaption>
</figure>

Trên cạnh $AC$ lấy điểm $F$ sao cho $\widehat{CBF} = 60^\circ$. Gọi $M$ là trung điểm của $BC$, khi đó $AM$ là đường trung trực và là phân giác của tam giác cân $ABC$, $AM$ cắt $FB$ tại $O$. $\triangle BOC$ cân tại $O$ có $\widehat{CBO} = 60^\circ$ nên là tam giác đều. Suy ra $\widehat{BCO} = 60^\circ$. Lại có $\widehat{BCE} = 60^\circ$ nên $O \in EC$.

Dễ thấy $\triangle EOB = \triangle FOC$ (c.g.c) $\implies OE = OF \implies \dfrac{OF}{OC} = \dfrac{OE}{OB} \implies EF \parallel BC$, $\triangle OEF \sim \triangle COB \implies \triangle EOF$ đều. $BD$ là phân giác của tam giác đều $BOC$ nên $BD$ là đường trung trực đoạn thẳng $OC \implies DO = DC \implies \triangle ODC$ cân tại $D \implies \widehat{DOC} = \widehat{DCO} = 20^\circ$. Tam giác $DOF$ cân tại $O \implies DO = OF$. Lại có $OF = OE$ suy ra $OD = OE \implies \triangle EOD$ cân tại $O$. Do đó $\widehat{DEC} = \widehat{DOC} : 2 = 20^\circ : 2 = 10^\circ$.

### Trường hợp 34 (h.8): $\widehat{BAC}=20^\circ, \widehat{ABC}=\widehat{ACB}=80^\circ, \widehat{ECB}=70^\circ, \widehat{DBC}=50^\circ$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/langley-h8.svg' | relative_url }}" alt="Hình 8 - Trường hợp 34">
  <figcaption>Hình 8</figcaption>
</figure>

Tam giác $ABC$ cân tại $A$ và $\widehat{BAC} = 20^\circ$ nên $\widehat{ABC} = \widehat{BCA} = 80^\circ$. Trên $AB$ lấy điểm $K$ sao cho $\widehat{BKC} = 80^\circ$. Lúc đó $\triangle BKC$ cân tại $C \implies CK = BC, \widehat{KCB} = 20^\circ$. $\triangle DBC$ cân tại $C \implies CB = DC$. $\triangle CKD$ đều ($\widehat{KCD} = 60^\circ; CK = CD$) $\implies \widehat{KDC} = 60^\circ$. Từ đó ta có đường tròn tâm $D$ đi qua hai điểm $K$ và $C$ xác định cung $KC$ có số đo là $60^\circ$. Lại có $\widehat{KEC} = 30^\circ$ ($\widehat{EBC} = 80^\circ; \widehat{BCE} = 70^\circ$) nên $E$ nằm trên đường tròn tâm $D$, bán kính $DC$. Suy ra $\triangle DEC$ cân tại $D$. Do đó $\widehat{DEC} = \widehat{DCE} = 10^\circ$.

### Trường hợp 35 *(Bạn đọc tự vẽ hình)*: $\widehat{BAC}=20^\circ, \widehat{ABC}=\widehat{ACB}=80^\circ, \widehat{ECB}=70^\circ, \widehat{DBC}=60^\circ$

Trên $AB$ lấy điểm $F$ sao cho $\widehat{BCF} = 60^\circ$. Gọi $M$ là trung điểm của $BC$, khi đó $AM$ là đường trung trực và là phân giác của $\triangle ABC$, $AM$ cắt $FC$ tại $O$. $\triangle BOC$ cân tại $O$ có $\widehat{BCO} = 60^\circ$ nên là tam giác đều. Suy ra $\widehat{OBC} = 60^\circ$. Từ $\widehat{DBC} = 60^\circ$ nên $O \in BD$. Dễ thấy $\triangle FOB = \triangle DOC$ (g.c.g) $\implies OF = OD \implies \dfrac{OF}{OC} = \dfrac{OD}{OB} \implies FD \parallel BC \implies \triangle OFD \sim \triangle OBC \implies \triangle FOD$ đều. Ta thấy $\triangle AFC$ cân tại $F \implies FA = FC$. Dễ chứng minh $EA = OC$. Vậy $EF = OF$. Mặt khác $OF = FD \implies EF = FD \implies \triangle EFD$ cân tại $F \implies \widehat{DEF} = (180^\circ - \widehat{EFD}) : 2 = 50^\circ$. Do đó $\widehat{DEC} = \widehat{DEF} - \widehat{BEC} = 50^\circ - 30^\circ = 20^\circ$.

Có thể có thêm những trường hợp là biến thể của *Bài toán Langley* mà bài viết chưa đề cập đến, rất mong các bạn chung sức để khai thác nó. Riêng những trường hợp còn lại là những bài tập hay, rất cần sự quan tâm, chia sẻ của các bạn!
