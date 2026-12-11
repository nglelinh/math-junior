---
layout: thtt_article
title: "Khai thác một định lí hình học ở trường phổ thông"
slug: "09-khai-thac-mot-dinh-li-hinh-hoc-o-truong-pho-thong"
section: "Diễn đàn dạy học toán"
author: "Đào Tam (GV khoa Toán, ĐH Vinh)"
issue: 363
month: "09"
year: 2007
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/363/09-khai-thac-mot-dinh-li-hinh-hoc-o-truong-pho-thong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/photos/banner-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Bài viết trình bày quy trình khai thác sâu định lí Thales ở bậc phổ thông nhằm bồi dưỡng học sinh khá giỏi theo 3 bước: (1) phát hiện thêm dạng toán ứng dụng và xây dựng thuật giải; (2) lựa chọn bài toán gốc khắc sâu thuật giải; (3) phát triển các bài toán nâng cao. Dưới đây là hệ thống vận dụng định lí Thales để **chứng minh ba điểm thẳng hàng**.

## I. Các cách vận dụng định lí Thales để chứng minh ba điểm thẳng hàng

### Cách 1

Để chứng minh ba điểm $A, B, C$ thẳng hàng ta thực hiện các bước:

- Vẽ đường thẳng $a$ đi qua $A$ sao cho $B$ và $C$ thuộc cùng một nửa mặt phẳng bờ $a$.
- Vẽ các đường thẳng $BM$ và $CN$ song song với nhau sao cho $M, N \in a$.
- Chứng tỏ

$$\frac{BM}{CN} = \frac{AM}{AN} \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/thales-hinh-1.svg' | relative_url }}" alt="Hình 1 — Cách 1 chứng minh ba điểm thẳng hàng bằng định lí Thales">
  <figcaption>Hình 1</figcaption>
</figure>

**Kiểm tra tính đúng đắn.** Vẽ đường thẳng $AB$ cắt tia $CN$ tại $C_1$. Vì $BM \parallel C_1N$, theo định lí Thales trong $\triangle AC_1N$ ta có $\dfrac{BM}{C_1N} = \dfrac{AM}{AN}$ (2). Từ (1) và (2) suy ra $\dfrac{BM}{CN} = \dfrac{BM}{C_1N} \Rightarrow CN = C_1N$, nên $C \equiv C_1$.

### Cách 2

Để chứng minh $A, B, C$ thẳng hàng:

- Vẽ đường thẳng $a$ đi qua $B$ sao cho $A$ và $C$ thuộc hai nửa mặt phẳng đối nhau bờ $a$.
- Vẽ $AM \parallel CN$ với $M, N \in a$.
- Chứng minh $\dfrac{AM}{CN} = \dfrac{BM}{BN}$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/thales-hinh-2.svg' | relative_url }}" alt="Hình 2 — Cách 2 chứng minh ba điểm thẳng hàng">
  <figcaption>Hình 2</figcaption>
</figure>

### Cách 3

Để chứng minh $A, B, C$ thẳng hàng:

- Xác định góc $xAy$ sao cho $B, C$ thuộc miền trong của góc đó.
- Vẽ $BE \parallel CF$ ($E, F \in Ax$) và vẽ $BI \parallel CJ$ ($I, J \in Ay$).
- Chứng tỏ $\dfrac{BE}{CF} = \dfrac{BI}{CJ}$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/thales-hinh-3.svg' | relative_url }}" alt="Hình 3 — Cách 3 chứng minh ba điểm thẳng hàng">
  <figcaption>Hình 3</figcaption>
</figure>

## II. Lựa chọn các bài toán gốc nhằm khắc sâu cách giải 1

### Bài toán 1

*Cho tam giác $ABC$. Đường thẳng $MN$ song song với cạnh $BC$ ($M \in AB, N \in AC$). Gọi $I$ và $J$ tương ứng là trung điểm của đoạn $MN$ và cạnh $BC$. Chứng minh ba điểm $A, I, J$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/thales-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 1: Bổ đề hình thang">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Do $I, J$ nằm về một phía đường thẳng $AB$ và $MI \parallel BJ$, theo cách 1 ta chỉ cần chứng tỏ $\dfrac{MI}{BJ} = \dfrac{AM}{AB}$ (h. 4). Thật vậy, vì $MN \parallel BC$, theo định lí Thales trong $\triangle ABC$:

$$\frac{AM}{AB} = \frac{MN}{BC} = \frac{\frac{1}{2}MN}{\frac{1}{2}BC} = \frac{MI}{BJ}. \quad \square$$

*Chú ý.* Đây chính là bổ đề hình thang: với hình thang $MBCN$ có hai cạnh bên cắt nhau tại $A$, hai trung điểm đáy $I, J$ và $A$ thẳng hàng.

### Bài toán 2

*Cho tam giác $ABC$. Gọi $O$ là giao điểm các đường phân giác trong; $O_1$ là giao của $AO$ với phân giác ngoài góc $B$. Giả sử $H$ và $K$ lần lượt là hình chiếu của $O_1$ và $O$ lên $BC$. Điểm $I$ là điểm đối xứng của $K$ qua $O$. Chứng minh rằng $A, I, H$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/thales-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 2: Tâm nội tiếp và tâm bàng tiếp">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Do $I, H$ nằm về một phía đường thẳng $AO$ và $OI \parallel O_1H$, theo cách 1 ta cần chứng tỏ $\dfrac{OI}{O_1H} = \dfrac{AO}{AO_1}$.

Gọi $M, N$ là hình chiếu của $O, O_1$ lên $AB$. Áp dụng định lí Thales cho $\triangle AO_1N$ và tính chất đường phân giác ta có (h. 5):

$$\frac{AO}{AO_1} = \frac{AM}{AN} = \frac{OM}{O_1N} = \frac{OK}{O_1H} = \frac{OI}{O_1H}. \quad \square$$

## III. Các bài toán nâng cao nhờ vận dụng cách 1 và các bài toán gốc

### Bài toán 3

*Cho tam giác $ABC$ nhọn. $M$ là điểm di động trên cạnh $BC$. Các điểm $P, Q$ lần lượt là hình chiếu của $M$ lên $AB, AC$. Tìm quỹ tích trung điểm của đoạn $PQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/figures/thales-hinh-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 3: Quỹ tích trung điểm đoạn PQ">
  <figcaption>Hình 6</figcaption>
</figure>

**Chỉ dẫn.** Gọi $O$ là trung điểm $PQ$, còn $B_1, C_1$ là chân đường cao từ $B, C$. Khi $M \equiv B$ hoặc $M \equiv C$ thì $O$ trùng với trung điểm $E$ của $BB_1$ hoặc trung điểm $F$ của $CC_1$. Phần thuận quy về chứng minh $O, E, F$ thẳng hàng (h. 6).

Gọi $K = MQ \cap CE$ và $I = MP \cap BF$. Theo bài toán 1 (bổ đề hình thang), các bộ ba $(B, I, F)$ và $(C, K, E)$ thẳng hàng, đồng thời $I$ là trung điểm $PM$, $K$ là trung điểm $MQ$. Để chứng minh $E, O, F$ thẳng hàng theo cách 1, ta chứng minh $OI \parallel EB$ và $\dfrac{OI}{EB} = \dfrac{FI}{FB}$.

Thật vậy, $OI$ là đường trung bình của $\triangle PMQ$ và $KM = KQ$ nên $OIMK$ là hình bình hành. Từ $OI \parallel MK$ suy ra $OI \parallel EB$. Lại có:

$$\frac{OI}{EB} = \frac{MK}{EB} = \frac{CM}{CB} = \frac{FI}{FB}. \quad \square$$

### Bài toán 4

*Cho tam giác nhọn $ABC$. Hình chữ nhật $MNPQ$ nội tiếp trong tam giác đó sao cho $M \in AB, N \in AC$, còn $P, Q \in BC$. Tìm quỹ tích tâm $O$ của hình chữ nhật $MNPQ$ khi $M$ chạy trên cạnh $AB$.*

**Chỉ dẫn.** Gọi $E, F, I$ lần lượt là trung điểm của $MN, PQ, BC$. Khi $M \equiv A$ thì hình chữ nhật suy biến thành đường cao $AH$ nên $O$ trùng trung điểm $K$ của $AH$; khi $M \equiv B$ thì $O \equiv I$. Chứng minh $E, O, F$ thẳng hàng theo cách 1, suy ra $A, E, I$ thẳng hàng và $O$ thuộc đoạn $IK$.

### Bài tập tự giải (vận dụng cách 1, 2, 3)

- **Bài toán 5.** Cho $\triangle ABC$ có các trung tuyến $BB_1, CC_1$. $M$ di động trên $BC$. Các đường thẳng $MP, MQ$ lần lượt song song với $CC_1, BB_1$ ($P \in AB, Q \in AC$). Tìm quỹ tích điểm $S$ sao cho $MPSQ$ là hình bình hành.
- **Bài toán 6.** Chứng minh rằng trong một tam giác thì trực tâm, trọng tâm và tâm đường tròn ngoại tiếp thẳng hàng.
- **Bài toán 7.** Tứ giác $ABCD$ vừa nội tiếp đường tròn tâm $O$ vừa ngoại tiếp đường tròn tâm $I$, có hai đường chéo cắt nhau tại $P$. Chứng minh $P, O, I$ thẳng hàng.
