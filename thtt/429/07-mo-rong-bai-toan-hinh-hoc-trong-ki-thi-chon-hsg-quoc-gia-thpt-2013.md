---
layout: thtt_article
title: "Mở rộng bài toán Hình học trong Kì thi chọn học sinh giỏi Quốc gia THPT năm 2013"
slug: "07-mo-rong-bai-toan-hinh-hoc-trong-ki-thi-chon-hsg-quoc-gia-thpt-2013"
section: "Bạn đọc tìm tòi"
author: "Trần Quang Hùng (GV THPT chuyên KHTN – ĐHQG Hà Nội)"
issue: 429
month: "03"
year: 2013
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/429/07-mo-rong-bai-toan-hinh-hoc-trong-ki-thi-chon-hsg-quoc-gia-thpt-2013/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong Đề thi chọn học sinh giỏi Quốc gia THPT Việt Nam năm 2013 có một bài toán hình học hay, đề bài có thể viết gọn lại như sau:

**Bài toán 1.** *Cho tam giác $ABC$, đường tròn nội tiếp $(I)$ tiếp xúc $CA, AB$ lần lượt tại $E, F$. Gọi $G, H$ lần lượt là các điểm đối xứng của $E, F$ qua $I$. Đường thẳng $GH$ cắt $IB, IC$ lần lượt tại $P, Q$. Giả sử $B, C$ cố định, $A$ thay đổi sao cho tỉ số $\dfrac{AB}{AC} = k$ (không đổi). Chứng minh rằng đường trung trực của $PQ$ luôn đi qua một điểm cố định.*

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-07-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử $IB, IC$ lần lượt cắt $EF$ tại $K$ và $L$. Chú ý tam giác $AEF$ cân tại $A$ nên

$$\widehat{KEC} = \widehat{AEF} = \frac{180^\circ - \widehat{BAC}}{2} = 180^\circ - \left(90^\circ + \frac{\widehat{BAC}}{2}\right) = 180^\circ - \widehat{BIC} = \widehat{KIC}.$$

Từ đó tứ giác $KEIC$ nội tiếp, suy ra $\widehat{IKC} = \widehat{IEC} = 90^\circ$. Tương tự có $\widehat{ILB} = 90^\circ$. Gọi $M$ là trung điểm $BC$, $J$ là trung điểm $KL$ dễ thấy tam giác $KLM$ cân nên

$$MJ \perp EF. \tag{1}$$

Do $G, H$ lần lượt là các điểm đối xứng của $E, F$ qua $I$ nên đường thẳng $GH$ đối xứng với đường thẳng $EF$ qua $I$. $GH, EF$ lần lượt cắt $IB$ tại $P, K$ suy ra $I$ là trung điểm $PK$, tương tự $I$ là trung điểm $QL$. Vậy hai đoạn $KL$ và $PQ$ đối xứng nhau qua $I$. Từ đó nếu gọi $R$ là trung điểm $PQ$ thì trung điểm $J$ của $KL$ và $R$ đối xứng nhau qua $I$, hay $I$ là trung điểm của $JR$.

Giả sử đường trung trực của $PQ$ cắt $BC$ tại $N$, ta thấy

$$RN \perp PQ,\quad PQ \parallel EF. \tag{2}$$

Từ (1) và (2) suy ra $RN \parallel JM$. Giả sử $IA$ cắt $BC$ tại $D$ thì $ID$ vuông góc với $EF$ nên $ID$ cũng song song với $RN$ và $JM$. Hình thang $RJMN$ có $IR = IJ$ và $ID \parallel RN \parallel JM$ nên $DN = DM$. Tam giác $ABC$ có $AD$ là phân giác nên $\dfrac{DB}{DC} = \dfrac{AB}{AC} = k$ (không đổi) nên điểm $D$ cố định. $M$ là trung điểm $BC$ cố định nên điểm $N$ đối xứng với $M$ qua $D$ cũng cố định. Vậy đường trung trực của $PQ$ luôn đi qua điểm $N$ cố định.

**Nhận xét.** Việc chứng minh $\widehat{IKC} = \widehat{IEC} = 90^\circ$ khá đơn giản vì đó là các bài toán cơ bản liên quan đến đường tròn nội tiếp và các tiếp điểm. Trong bài toán cho giả thiết $\dfrac{AB}{AC} = k$ (không đổi), nhằm mục đích suy ra chân đường phân giác góc $BAC$ là cố định.

Trong phép chứng minh trên, đường tròn đường kính $BC$ và phép đối xứng tâm $I$ có vai trò quan trọng. Dựa vào ý tưởng đó chúng ta có thể mở rộng bài toán này như sau:

**Bài toán 2.** *Cho tam giác $ABC$, đường tròn nội tiếp $(I)$ tiếp xúc với các cạnh $CA, AB$ lần lượt tại $E, F$. Các điểm $G, H$ lần lượt là điểm chia $IE, IF$ theo một tỉ số $m$ không đổi. Đường thẳng $GH$ cắt $IB, IC$ lần lượt tại $P, Q$. Giả sử các điểm $B, C$ cố định, $A$ thay đổi sao cho tỉ số $\dfrac{AB}{AC} = k$ (không đổi). Chứng minh rằng đường trung trực của $PQ$ luôn đi qua một điểm cố định.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-07-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Về cơ bản lời giải hoàn toàn giống lời giải bài toán 1 trong trường hợp $G, H$ đối xứng qua $I$. Ta chú ý rằng nếu $G, H$ chia $IE, IF$ theo tỉ số $m$ nghĩa là đường thẳng $GH$ là ảnh của đường thẳng $EF$ qua phép vị tự tâm $I$ tỉ số $m$. Qua đó một cách hoàn toàn tương tự ta chứng minh được đường trung trực của $PQ$ đi qua $N$ cố định là ảnh vị tự của điểm $M$ qua phép vị tự tâm $D$ tỉ số $m$.

**Nhận xét.** Trong bài toán trên ta vẫn thấy vai trò quan trọng của đường tròn đường kính $BC$. Ta có thể tìm cách thay thế yếu tố đó. Thay đường tròn đường kính $BC$ bằng một đường tròn bất kì đi qua $B, C$. Ta thu được bài toán sau:

**Bài toán 3.** *Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp. Một đường tròn $(M)$ bất kì qua $B, C$; $IB, IC$ lần lượt cắt $(M)$ tại $K, L$ khác $B, C$; $KL$ cắt $CA, AB$ lần lượt tại $E, F$; $G, H$ lần lượt là đối xứng của $E, F$ qua $I$; $GH$ cắt $IB, IC$ lần lượt tại $P, Q$. Giả sử đường tròn $(M)$ và $B, C$ cố định. Điểm $A$ thay đổi sao cho tỉ số $\dfrac{AB}{AC} = k$ (không đổi). Chứng minh rằng đường trung trực của đoạn thẳng $PQ$ luôn đi qua một điểm cố định.*

**Lời giải.** (h.3) Lời giải bài này cũng giống lời giải bài toán 1, nhưng ở đây chỉ khác $E, F$ là giao của $KL$ với $CA$ và $AB$. Ta cố gắng chứng minh $EF$ vuông góc với $AI$ thì bài toán được giải quyết theo ý tưởng bài toán 1. Thật vậy ta thấy $\widehat{EKI} = \widehat{LKB} = \widehat{LCB} = \widehat{ICE}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-07-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

Từ đó tứ giác $EKCI$ nội tiếp, ta suy ra $\widehat{AEF} = \widehat{KEC} = \widehat{KIC}$. Tương tự $\widehat{AFE} = \widehat{LIB}$ mà $\widehat{KIC} = \widehat{LIB}$ nên tam giác $AEF$ cân có $AI$ là phân giác góc $EAF$, suy ra $AI \perp EF$.

Đến đây lời giải hoàn toàn tương tự lời giải bài toán 1 bằng phép đối xứng tâm $I$. Ta chú ý đường trung trực của $PQ$ sẽ đi qua điểm $N$ cố định đối xứng với $M$ qua $D$.

**Nhận xét.** Bài toán 3 tuy tổng quát hơn bài toán 1 song lời giải đạt được dễ dàng hơn do đã xuất hiện đường tròn tâm $M$ trong đề bài. Ta có thể phát biểu lại bài toán trở thành khó hơn như sau:

**Bài toán 4.** *Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp. Các điểm $E, F$ lần lượt thuộc đoạn thẳng $CA, AB$ sao cho $\widehat{IEC} = \widehat{IFB} = \alpha$ (không đổi). Gọi $G, H$ lần lượt là các điểm đối xứng của $E, F$ qua $I$. Đường thẳng $GH$ cắt $IB, IC$ lần lượt tại $P, Q$. Giả sử $B, C$ cố định, $A$ thay đổi sao cho tỉ số $\dfrac{AB}{AC} = k$ (không đổi). Chứng minh rằng đường trung trực của $PQ$ luôn đi qua một điểm cố định.*

**Lời giải.** Do $\widehat{IEC} = \widehat{IFB} = \alpha$ (không đổi) ta dễ chứng minh tam giác $AEF$ cân, từ đó nếu $IB, IC$ lần lượt cắt $EF$ tại $K, L$ thì $B, C, K, L$ nằm trên đường tròn $(M)$ cố định. Chân đường phân giác góc $BAC$ là điểm $D$ cố định. Khi đó đường trung trực của $PQ$ sẽ đi qua điểm $N$ đối xứng với $M$ qua điểm $D$ cố định (h.4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-07-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Nhận xét.** Với ý tưởng mở rộng qua phép vị tự tương tự bài toán 2, ta đề xuất bài toán sau, lời giải kết hợp với bài toán 2 và bài toán 3, 4.

**Bài toán 5.** *Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp. Các điểm $E, F$ lần lượt thuộc đoạn thẳng $CA, AB$ sao cho $\widehat{IEC} = \widehat{IFB} = \alpha$ (không đổi). Gọi $G, H$ lần lượt là các điểm chia $IE, IF$ theo tỉ số $m$ (không đổi). $GH$ cắt $IB, IC$ lần lượt tại $P, Q$. Giả sử $B, C$ cố định, $A$ thay đổi sao cho tỉ số $\dfrac{AB}{AC} = k$ (không đổi). Chứng minh rằng đường trung trực của $PQ$ luôn đi qua một điểm cố định.*

**Nhận xét.** Chúng ta bắt đầu có thể nhận thấy vai trò của đường tròn nội tiếp tâm $I$ có thể thay thế được. Tuy vậy, khi đó yếu tố chân đường phân giác cố định sẽ không còn được giữ nguyên.

**Bài toán 6.** *Cho tam giác $ABC$, $P$ là một điểm bất kì. Đường tròn $(M)$ bất kì đi qua $B, C$. Giả sử $BP, CP$ lần lượt cắt $(M)$ tại $K, L$. $KL$ cắt $CA, AB$ tại $E, F$. Gọi $G, H$ lần lượt là các điểm đối xứng của $E, F$ qua $P$; $GH$ cắt $PB, PC$ lần lượt tại $Y, Z$. Giả sử $B, C$ và $(M)$ cố định, $A$ và $P$ thay đổi sao cho đường nối $P$ và tâm đường tròn ngoại tiếp tam giác $PBC$ luôn đi qua một điểm cố định trên $BC$. Chứng minh rằng đường trung trực của $YZ$ luôn đi qua một điểm cố định.*

**Lời giải.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-07-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 6">
  <figcaption>Hình 5</figcaption>
</figure>

Về cơ bản lời giải hoàn toàn tương tự các bài toán trên. Gọi $X$ là tâm đường tròn ngoại tiếp tam giác $PBC$ ta dễ chứng minh được $XP \perp EF$. Chú ý rằng với giả thiết thì $XP$ đi qua điểm $D$ cố định thuộc $BC$. Tương tự ta chứng minh được đường trung trực của $YZ$ đi qua điểm $N$ đối xứng với $M$ qua điểm $D$ cố định.

**Nhận xét.** Tuy rằng bài toán 6 tổng quát hơn các bài trước song ta dễ dàng thu được lời giải hơn nhờ các yếu tố cố định đã cho sẵn. Chúng ta hoàn toàn có thể tổng quát hơn một chút bằng cách thay các điểm chia $PE, PF$ theo tỉ số $m$ không đổi. Thực ra với bài toán tổng quát và $P$ bất kì ta có thể khai thác được rất nhiều tính chất mới từ bài toán này, xin dành cho bạn đọc tiếp tục tìm tòi.

Cuối cùng chúng tôi xin nêu ra một thí dụ ứng dụng bài toán tổng quát khi $P$ là trực tâm, lời giải nó xin dành cho bạn đọc.

**Bài toán 7.** *Cho đoạn thẳng $BC$ và điểm $D$ thuộc $BC$ cố định. Đường tròn $(O)$ thay đổi đi qua $B, C$. $M$ là điểm đối xứng với $O$ qua $BC$. Đường thẳng qua $O$ song song với $MD$ cắt $(O)$ tại $A$ sao cho $A$ và $M$ nằm khác phía đối với $BC$. Một đường tròn $(K)$ cố định đi qua $B, C$; $MD$ cắt đường thẳng qua $A$ vuông góc $BC$ tại $H$; $HB, HC$ lần lượt cắt $(K)$ tại $E, F$ khác $B, C$; $Y, Z$ lần lượt là các điểm đối xứng của $E, F$ qua $H$. Chứng minh rằng đường trung trực của đoạn $YZ$ luôn đi qua một điểm cố định khi đường tròn $(O)$ di chuyển.*
