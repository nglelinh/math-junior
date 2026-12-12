---
layout: thtt_article
title: "Tìm hiểu sâu hơn về một bài toán Hình học"
slug: "01-tim-hieu-sau-hon-ve-mot-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Ngọc Giang (TP. Hồ Chí Minh)"
issue: 424
month: "10"
year: 2012
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/424/01-tim-hieu-sau-hon-ve-mot-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Có bài toán mà lời giải không hề đơn giản bởi lời giải của nó phải trải qua nhiều khâu trung gian. Tuy vậy, đôi lúc bài toán đó lại đem đến cho chúng ta nhiều điều thật thú vị. Những mối quan hệ ẩn tàng và mối quan hệ tường minh làm cho ta khá bất ngờ. Chúng ta hãy thử khám phá những điều vừa nói qua bài toán sau.

**Bài toán 1.** *(T4/285 – TH&amp;TT)* *Cho tam giác $ABC$ với điểm $M$ nằm trong tam giác. Các tia $AM, BM, CM$ cắt các cạnh $BC, CA, AB$ tương ứng tại $D, E, F$. Gọi $K$ là giao điểm của $DE$ và $CM$, $H$ là giao điểm của $DF$ và $BM$. Chứng minh rằng các đường thẳng $AD, BK, CH$ đồng quy.*

**Lời giải.** (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Áp dụng định lí Menelaus cho tam giác $AMC$ (với bộ ba điểm thẳng hàng $E, K, D$) và tam giác $BMC$ (với bộ ba điểm thẳng hàng $F, H, D$) ta có

$$\frac{KM}{KC} \cdot \frac{EC}{EA} \cdot \frac{DA}{DM} = 1; \qquad \frac{BH}{HM} \cdot \frac{DM}{DA} \cdot \frac{FA}{FB} = 1.$$

Suy ra

$$\frac{KM}{KC} = \frac{EA}{EC} \cdot \frac{DM}{DA}; \qquad \frac{BH}{HM} = \frac{FB}{FA} \cdot \frac{DA}{DM}. \tag{1}$$

Sử dụng định lí Ceva thuận cho tam giác $ABC$ với bộ ba đường thẳng đồng quy $AD, BE, CF$ ta có

$$\frac{CD}{BD} \cdot \frac{BF}{FA} \cdot \frac{AE}{EC} = 1.$$

Từ đó

$$\frac{CD}{BD} = \frac{FA}{BF} \cdot \frac{EC}{AE}. \tag{2}$$

Từ (1) và (2) ta có

$$\frac{KM}{KC} \cdot \frac{BH}{HM} \cdot \frac{CD}{BD} = 1.$$

Theo định lí Ceva đảo ta thấy $BK, CH, MD$ đồng quy. Vậy $AD, BK, CH$ đồng quy. $\blacksquare$

Bài toán này là một bài toán tương đối khó vì phép chứng minh của nó sử dụng hai lần định lí Menelaus và một lần định lí Ceva. Bây giờ ta sẽ đi tìm hiểu những ẩn chứa bên trong bài toán, đó là đi tìm ứng dụng thực tế của bài toán. Chúng ta biết rằng đi tìm ứng dụng thực tế của bài toán luôn là một việc làm vô cùng quan trọng nhưng không phải lúc nào ta cũng làm được điều này. Xét (h. 1), gọi $I$ là điểm đồng quy của ba đường thẳng $AM, CH, BK$. Ta có các bộ ba điểm thẳng hàng là $AFB$; $AID$; $AEC$; $FKC$; $FHD$; $BHE$; $BIK$; $BDC$; $DKE$; $CIH$. Nghĩa là với 9 điểm như hình 1 ta có 10 bộ ba điểm thẳng hàng. Từ đây ta đề xuất được bài toán thực tế như sau.

**Bài toán 2.** *Trong một vườn cây ăn quả có 9 cây. Hãy trồng cây thành 10 hàng, mỗi hàng có 3 cây.*

Chúng ta đã có một ứng dụng thực tế của bài toán 1, đó là ứng dụng trong việc trồng cây thẳng hàng (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2: Trồng 9 cây thành 10 hàng, mỗi hàng 3 cây">
  <figcaption>Hình 2</figcaption>
</figure>

Từ (h. 2) ta thấy hình lục giác $AFHIKE$ thỏa mãn điều kiện ba đường chéo $AI, EH, FK$ đồng quy tại điểm $M$ đồng thời các đường thẳng $AF, EH, KI$ đồng quy tại $B$; các đường thẳng $HI, FK, AE$ đồng quy tại $C$; các đường thẳng $FH, AI, EK$ đồng quy tại $D$. Tức là ta đã chứng minh được bài toán sau.

**Bài toán 3.** *(T9/245 – TH&amp;TT)* *Tồn tại một hình lục giác $ABCDEF$ sao cho ba đường chéo $AD, BE, CF$ đồng quy, đồng thời các đường thẳng $AD, BC, FE$ đồng quy tại điểm $I$; các đường thẳng $BE, CD, AF$ đồng quy tại điểm $J$; các đường thẳng $CF, DE, BA$ đồng quy tại điểm $K$ sao cho ba điểm $I, J, K$ thẳng hàng không? Tại sao?*

Sau đây là bài toán tổng quát của Bài toán 1.

**Bài toán 4.** *(Tổng quát của Bài toán 1)* *Cho tam giác $ABC$. $D$ là điểm bất kì không thuộc các đường thẳng $AB, AC$. $M$ là điểm thuộc $AD$ ($M$ khác $A$, $M$ khác $D$). $BM, CM$ lần lượt cắt $AC$ và $AB$ tại $E$ và $F$. $DE, DF$ lần lượt cắt $CM, BM$ tại $K$ và $H$. Chứng minh rằng các đường thẳng $CH, AD, BK$ đồng quy.*

**Lời giải.** Gọi $G$ là giao điểm của $BC$ với $AD$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 4">
  <figcaption>Hình 3</figcaption>
</figure>

Áp dụng định lí Menelaus cho tam giác $AMB$ với bộ ba điểm thẳng hàng $F, H, D$, ta có

$$\frac{DM}{DA} \cdot \frac{FA}{FB} \cdot \frac{HB}{HM} = 1. \tag{1}$$

Sử dụng định lí Menelaus cho tam giác $AMC$ với bộ ba điểm thẳng hàng $E, K, D$, ta có

$$\frac{DM}{DA} \cdot \frac{EA}{EC} \cdot \frac{KC}{KM} = 1. \tag{2}$$

Chia (1) cho (2) theo vế ta được

$$\frac{EC}{EA} \cdot \frac{FA}{FB} = \frac{KC}{KM} \cdot \frac{HM}{HB}. \tag{3}$$

Vì ba đường thẳng $AG, BE, CF$ đồng quy nên

$$\frac{GB}{GC} \cdot \frac{EC}{EA} \cdot \frac{FA}{FB} = 1.$$

Hay

$$\frac{EC}{EA} \cdot \frac{FA}{FB} = \frac{GC}{GB}. \tag{4}$$

Thay (4) vào (3) ta có

$$\frac{GC}{GB} = \frac{KC}{KM} \cdot \frac{HM}{HB} \Rightarrow \frac{GB}{GC} \cdot \frac{KC}{KM} \cdot \frac{HM}{HB} = 1.$$

Theo định lí Ceva đảo thì ba đường thẳng $CH, AD, BK$ đồng quy. $\blacksquare$

Phải chăng, Bài toán 1 tổng quát như thế đã là mức cao nhất? Câu trả lời là chưa. Ta có bài toán tổng quát của Bài toán 3 như sau.

**Bài toán 5.** *(Tổng quát của Bài toán 3)* *Cho tam giác $ABC$. $D$ là điểm bất kì không thuộc các đường thẳng $AB, AC$. $M$ là điểm thuộc $AD$ ($M$ khác $A$, $M$ khác $D$). Gọi $I$ là điểm thuộc $AD$ ($I$ khác $A, D$ và khác giao điểm của $AD$ với $BC$). $BI, CI$ lần lượt cắt $AC$ và $AB$ tại $E$ và $F$. $DE, DF$ lần lượt cắt $CM, BM$ tại $K$ và $H$. Chứng minh rằng các đường thẳng $CH, AD, BK$ đồng quy.*

**Lời giải.** Gọi $G$ là giao điểm của $BC$ với $AD$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 5">
  <figcaption>Hình 4</figcaption>
</figure>

Áp dụng định lí Menelaus cho tam giác $AMB$ với bộ ba điểm thẳng hàng $F, H, D$, ta có

$$\frac{DM}{DA} \cdot \frac{FA}{FB} \cdot \frac{HB}{HM} = 1. \tag{1}$$

Áp dụng định lí Menelaus cho tam giác $AMC$ với bộ ba điểm thẳng hàng $E, K, D$, ta có

$$\frac{DM}{DA} \cdot \frac{EA}{EC} \cdot \frac{KC}{KM} = 1. \tag{2}$$

Chia (1) cho (2) theo vế ta được

$$\frac{EC}{EA} \cdot \frac{FA}{FB} = \frac{KC}{KM} \cdot \frac{HM}{HB}. \tag{3}$$

Theo giả thiết $AG, BE, CF$ đồng quy nên

$$\frac{GB}{GC} \cdot \frac{EC}{EA} \cdot \frac{FA}{FB} = 1.$$

Hay

$$\frac{EC}{EA} \cdot \frac{FA}{FB} = \frac{GC}{GB}. \tag{4}$$

Thay (4) vào (3) ta có

$$\frac{GC}{GB} = \frac{KC}{KM} \cdot \frac{HM}{HB} \Rightarrow \frac{GB}{GC} \cdot \frac{KC}{KM} \cdot \frac{HM}{HB} = 1.$$

Theo định lí Ceva đảo ta có ba đường thẳng $CH, AD, BK$ đồng quy. $\blacksquare$

**Chú ý.** Khi $M$ trùng với $I$ thì Bài toán 4 trở thành Bài toán 3.

Chúng ta đã có những khám phá thú vị xoay quanh một bài toán. Ẩn chứa trong bài toán là những kết quả khá bất ngờ. Chúng ta đã tìm được mối quan hệ giữa bài toán thực tế và bài toán hình học, cũng như bài toán mở rộng của bài toán ban đầu. Bài viết này cần có gì trao đổi thêm? Mong được sự chia sẻ của bạn đọc.

## Bài tập

1. Cho tam giác $ABC$. $D$ là điểm bất kì không thuộc các đường thẳng $AB, AC$ và $BC$. $M$ là điểm thuộc $AD$ ($M$ khác $A$, $M$ khác $D$). Gọi $I$ là điểm thuộc $AD$ ($I$ khác $A, D$ và khác giao điểm của $AD$ với $BC$). $BI, CI$ lần lượt cắt $AC$ và $AB$ tại $E$ và $F$. $DE, DF$ lần lượt cắt $CM, BM$ tại $K$ và $H$. $AH$ và $AK$ lần lượt cắt $DB$ và $DC$ tại $P$ và $Q$. Chứng minh rằng ba đường thẳng $CP, AD, BQ$ đồng quy.

2. Cho hai tam giác chung đáy $AB$ là $APB$ và $AP_1B$. $M, N, N_1, M_1$ lần lượt là các điểm trên $AP, BP, BP_1, AP_1$ sao cho $MN, AB, M_1N_1$ đồng quy tại $C$. Biết $AN$ cắt $BM$ tại $Q$; $AN_1$ cắt $BM_1$ tại $Q_1$. Chứng minh rằng giao điểm $D$ của hai đường chéo $PQ$ và $P_1Q_1$ cũng nằm trên $AB$.

3. Cho tam giác $ABC$, $D$ là điểm bất kì không thuộc $AB$ hay $AC$, $M$ là điểm trên đường thẳng $AD$ ($M$ khác $A$, $M$ khác $D$). Gọi $I, K$ là các điểm tương ứng trên $MB, MC$ ($I$ khác $M$ và $B$; $K$ khác $M$ và $C$). Gọi $P, Q$ là các giao điểm tương ứng của các tia $DI, DK$ với các cạnh $AB, AC$. Chứng minh rằng ba đường thẳng $PQ, IK$ và $BC$ đôi một song song hoặc đồng quy.

> **Nhắn tin:** Các bạn được nêu tên trên chuyên mục *Sai lầm ở đâu?* số 423 (9/2012) và các bạn có bài viết đăng trên *Tuyển chọn theo chuyên đề Toán học và Tuổi trẻ Quyển 6* gửi địa chỉ mới về Tòa soạn để nhận sách biếu. *(THTT)*
