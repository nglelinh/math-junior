---
layout: thtt_article
title: "Sử dụng phương pháp phản chứng giải một số bài toán hình học lớp 7"
slug: "01-su-dung-phuong-phap-phan-chung-giai-toan-hinh-hoc-lop-7"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, TP. Hải Phòng)"
issue: 496
month: 10
year: 2018
magazine_pages: "1–5"
lang: vi
permalink: /thtt/496/01-su-dung-phuong-phap-phan-chung-giai-toan-hinh-hoc-lop-7/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong chương trình hình học lớp 7 có một số bài toán mà việc chứng minh trực tiếp dài, phải kẻ thêm hình hoặc không chứng minh được. Do đó dựa vào việc đo đạc, dự đoán sau đó dùng phương pháp phản chứng để giải các bài toán đó. Phương pháp phản chứng là phương pháp chứng minh gián tiếp. Qua phương pháp chứng minh gián tiếp, giúp cho học sinh có tư duy trong toán học cũng như trong thực tế.

### Các bước của phương pháp phản chứng

- **Bước 1 (Phủ định kết luận):** Giả sử có điều trái với kết luận bài toán.
- **Bước 2 (Đưa đến mâu thuẫn):** Kết hợp điều giả sử với giả thiết bài toán ta suy ra một điều mâu thuẫn với giả thiết hay với các kiến thức đã học.
- **Bước 3 (Khẳng định kết luận):** Vậy kết luận của bài toán là đúng.

## I. Dựa vào kết luận của bài toán phủ định kết luận

### Bài toán 1

Cho $\triangle ABC$ vuông tại $A$, $AM$ là đường trung tuyến. Chứng minh $AM = \dfrac{1}{2}BC$.

**Lời giải.**

*Cách 1.* Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MA = MD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b1-c1.svg' | relative_url }}" alt="Bài toán 1 - Cách 1: Tam giác vuông ABC với trung tuyến AM kéo dài đến D">
  <figcaption>Hình minh họa Bài toán 1 (Cách 1)</figcaption>
</figure>

Khi đó $\triangle MAB = \triangle MDC$ (c.g.c) $\Rightarrow \widehat{MAB} = \widehat{MDC}$. Mà hai góc này ở vị trí so le trong $\Rightarrow AB \parallel CD$, lại có $AB \perp AC \Rightarrow CD \perp AC$.

Xét $\triangle ACB$ và $\triangle CAD$ có $AC$ chung, $AB = CD$, $\widehat{BAC} = \widehat{DCA} = 90^\circ \Rightarrow \triangle ACB = \triangle CAD$ (c.g.c).

Suy ra $BC = AD$, mà $AD = 2AM \Rightarrow BC = 2AM$, hay $AM = \dfrac{1}{2}BC$.

*Cách 2.* Gọi $I$ là trung điểm của $AC$. Khi đó $MI$ là đường trung bình của $\triangle ABC \Rightarrow MI \parallel AB$, mà $AB \perp AC \Rightarrow MI \perp AC$, $IA = IC$, suy ra $\triangle AMC$ cân tại đỉnh $M$. Do đó

$$AM = MC = MB \Rightarrow AM = \frac{1}{2}BC.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b1-c2.svg' | relative_url }}" alt="Bài toán 1 - Cách 2: Đường trung bình MI trong tam giác vuông ABC">
  <figcaption>Hình minh họa Bài toán 1 (Cách 2)</figcaption>
</figure>

*Cách 3.* Giả sử $AM < \dfrac{1}{2}BC \Rightarrow AM < MC = MB$.

Trong $\triangle AMC$, $AM < MC \Rightarrow \widehat{C} < \widehat{CAM}$.

Trong $\triangle AMB$, $AM < MB \Rightarrow \widehat{B} < \widehat{BAM}$.

Do đó $\widehat{B} + \widehat{C} < \widehat{CAM} + \widehat{BAM} \Rightarrow \widehat{B} + \widehat{C} < \widehat{BAC}$, mà $\widehat{B} + \widehat{C} + \widehat{BAC} = 180^\circ \Rightarrow \widehat{BAC} > 90^\circ$ (trái giả thiết).

Lập luận tương tự, giả sử $AM > \dfrac{1}{2}BC$ ta có $\widehat{BAC} < 90^\circ$ (trái giả thiết).

Suy ra $AM = \dfrac{1}{2}BC$.

*Nhận xét.* Với cách giải 1 phải vẽ thêm hình, cách giải 2 phải hướng dẫn cho học sinh khá, giỏi về tính chất đường trung bình tam giác. Còn cách giải 3 không cần vẽ thêm hình mà vẫn lập luận giải được. Dựa vào cách 3, chứng minh bằng phản chứng, ta giải được bài toán sau:

> Cho tam giác $ABC$ với đường trung tuyến $AM$. Chứng minh:
> a) $\widehat{BAC} > 90^\circ$ khi và chỉ khi $AM < \dfrac{1}{2}BC$.
> b) $\widehat{BAC} < 90^\circ$ khi và chỉ khi $AM > \dfrac{1}{2}BC$.

### Bài toán 2

Ở miền trong hình vuông $ABCD$ dựng tam giác $AFB$ cân ở $F$ có góc ở đáy là $15^\circ$. Chứng minh $\triangle CFD$ là tam giác đều.

**Lời giải.**

*Cách 1.* Ta có $\triangle AFD = \triangle BFC$ (c.g.c) $\Rightarrow FD = FC = b$, $\widehat{AFD} = \widehat{BFC} = \alpha$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b2-c1.svg' | relative_url }}" alt="Bài toán 2 - Cách 1: Hình vuông ABCD và tam giác cân AFB góc đáy 15 độ">
  <figcaption>Hình minh họa Bài toán 2 (Cách 1)</figcaption>
</figure>

Gọi cạnh hình vuông là $a$. Giả sử $a > b$ (1).

Trong $\triangle AFD$ có $AD > DF \Rightarrow \widehat{AFD} > \widehat{DAF} \Rightarrow \alpha > 75^\circ$, lại có $\widehat{AFB} = 150^\circ$ nên

$$\widehat{DFC} < 360^\circ - (75^\circ + 75^\circ + 150^\circ), \quad \text{hay} \quad \widehat{DFC} < 60^\circ.$$

Xét $\triangle DFC$ cân tại $F$, $\widehat{DFC} < 60^\circ \Rightarrow \widehat{FDC} = \widehat{FCD} > 60^\circ \Rightarrow \widehat{FDC} > \widehat{DFC}$.

Do đó $CF > CD \Rightarrow b > a$ (2).

Từ (1) và (2) ta gặp điều mâu thuẫn. Lập luận tương tự với $a < b$ ta cũng gặp điều mâu thuẫn. Vậy $a = b \Rightarrow \triangle CFD$ là tam giác đều.

*Cách 2.* Vẽ $\triangle AFK$ đều, với $D, K$ cùng nằm trên nửa mặt phẳng bờ $AF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b2-c2.svg' | relative_url }}" alt="Bài toán 2 - Cách 2: Dựng tam giác đều AFK trong hình vuông ABCD">
  <figcaption>Hình minh họa Bài toán 2 (Cách 2)</figcaption>
</figure>

Ta có $\widehat{DAF} = 90^\circ - 15^\circ = 75^\circ \Rightarrow \widehat{DAK} = 75^\circ - 60^\circ = 15^\circ$.

Xét $\triangle AKD$ và $\triangle AFB$ có $AK = AF$, $AD = AB$, $\widehat{DAK} = \widehat{BAF} = 15^\circ \Rightarrow \triangle AKD = \triangle AFB$ (c.g.c) $\Rightarrow \widehat{AKD} = \widehat{AFB} = 150^\circ$.

Có $\widehat{DKF} = 360^\circ - \widehat{AKF} - \widehat{AKD} = 360^\circ - 60^\circ - 150^\circ = 150^\circ$.

Xét $\triangle AKD$ và $\triangle FKD$ có $DK$ chung, $AK = KF$, $\widehat{AKD} = \widehat{DKF} = 150^\circ \Rightarrow \triangle AKD = \triangle FKD$ (c.g.c) $\Rightarrow DF = AD = CD$.

Lại có $\triangle AFD = \triangle BFC$ (c.g.c) $\Rightarrow DF = CF$. Do đó $DF = CD = CF \Rightarrow \triangle CFD$ đều.

*Cách 3.* Vẽ $\triangle ABK$ đều với $K$ và $F$ nằm trên hai nửa mặt phẳng bờ $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b2-c3.svg' | relative_url }}" alt="Bài toán 2 - Cách 3: Dựng tam giác đều ABK ra ngoài hình vuông ABCD">
  <figcaption>Hình minh họa Bài toán 2 (Cách 3)</figcaption>
</figure>

Từ $FA = FB$, $KA = KB \Rightarrow FK$ là trung trực của đoạn thẳng $AB \Rightarrow FK \perp AB$, $FK$ là tia phân giác $\widehat{AFB}$ mà $\widehat{AFB} = 150^\circ \Rightarrow \widehat{BFK} = 150^\circ : 2 = 75^\circ$.

Lại có $\widehat{KBF} = 60^\circ + 15^\circ = 75^\circ \Rightarrow \triangle KBF$ cân tại $K \Rightarrow KF = KB = CD$.

Xét $\triangle BFK$ và $\triangle BFC$ có chung $BF$, $BC = BK$, $\widehat{KBF} = \widehat{CBF} = 75^\circ \Rightarrow \triangle BFK = \triangle BFC \Rightarrow KF = CF$. Suy ra $CF = CD$ (cùng bằng $KF$).

Lại có $\triangle AFD = \triangle BFC$ (c.g.c) $\Rightarrow DF = CF$. Vậy $DF = CD = CF \Rightarrow \triangle CFD$ đều.

*Nhận xét.* Cách 1 dùng phương pháp phản chứng không cần phải vẽ thêm hình. Còn cách 2, cách 3 chứng minh trực tiếp phải vẽ thêm hình là các tam giác đều. Việc vẽ thêm hình là một việc khó đối với học sinh lớp 7. Do đó phương pháp phản chứng có tính ưu việt là không cần phải vẽ thêm hình.

### Bài toán 3

Tam giác $ABC$ có ba góc nhọn, đường cao $AH$, đường trung tuyến $BI$, đường phân giác $CK$ cắt nhau tại ba điểm phân biệt $D, E, F$. Chứng minh $\triangle DEF$ không thể là tam giác đều.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b3.svg' | relative_url }}" alt="Bài toán 3: Đường cao AH, trung tuyến BI, phân giác CK tạo thành tam giác DEF">
  <figcaption>Hình minh họa Bài toán 3</figcaption>
</figure>

Giả sử $\triangle DEF$ đều, ta có $\widehat{CDH} = 60^\circ \Rightarrow \widehat{HCD} = 30^\circ$.

Từ $CK$ là phân giác của $\widehat{ACB} \Rightarrow \widehat{ACD} = 30^\circ$.

Ta có $\widehat{CFI} = \widehat{DFE} = 60^\circ$. Xét $\triangle CFI$ có $\widehat{CFI} = 60^\circ$, $\widehat{FCI} = 30^\circ \Rightarrow \widehat{CIF} = 90^\circ$ hay $BI \perp AC$.

Tam giác $ABC$ có $BI$ vừa là đường cao vừa là đường trung tuyến. Suy ra $\triangle ABC$ cân tại đỉnh $B$, mà $\widehat{ACB} = 60^\circ$. Do đó $\triangle ABC$ đều. Từ đó $AH, BI, CK$ đồng quy tại một điểm hay $D, E, F$ trùng nhau — trái với giả thiết. Vậy tam giác $DEF$ không đều.

*Nhận xét.* Việc chứng minh trực tiếp $\triangle DEF$ không đều tức là phải chứng minh $\triangle DEF$ không có hai cạnh bằng nhau hoặc có hai góc không bằng nhau là một việc khó. Cho nên học sinh sử dụng phương pháp phản chứng sẽ chứng minh được dễ dàng hơn.

### Bài toán 4

Cho $\triangle ABC$ có hai đường phân giác $BB'$ và $CC'$ bằng nhau. Chứng minh $\triangle ABC$ cân.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b4.svg' | relative_url }}" alt="Bài toán 4: Hai đường phân giác BB' và CC' bằng nhau trong tam giác ABC">
  <figcaption>Hình minh họa Bài toán 4</figcaption>
</figure>

Từ $C'$ kẻ đường thẳng song song $BB'$, từ $B'$ kẻ đường thẳng song song $AB$. Hai đường thẳng trên cắt nhau tại $D$. Ta có

$$BB' = C'D, \quad BB' = CC' \Rightarrow C'D = CC' \Rightarrow \triangle CC'D \text{ cân tại } C' \Rightarrow \widehat{C'CD} = \widehat{C'DC}.$$

Do đó

$$\widehat{C}_2 + \widehat{C}_3 = \widehat{D}_1 + \widehat{D}_2. \tag{1}$$

Giả sử $\widehat{ABC} > \widehat{ACB} \Rightarrow \widehat{B}_2 > \widehat{C}_2$, mà $\widehat{B}_2 = \widehat{D}_1 \Rightarrow \widehat{D}_1 > \widehat{C}_2$ (2).

Từ (1) và (2) $\Rightarrow \widehat{C}_3 > \widehat{D}_2$. Xét $\triangle CB'D$ có $\widehat{C}_3 > \widehat{D}_2 \Rightarrow CB' < DB'$, mà $DB' = BC' \Rightarrow CB' < BC'$.

Xét $\triangle BCC'$ và $\triangle CBB'$ có cạnh $BC$ chung, $BB' = CC'$, $CB' < BC' \Rightarrow \widehat{B}_1 < \widehat{C}_1 \Rightarrow \widehat{ABC} < \widehat{ACB}$, trái với giả sử $\widehat{ABC} > \widehat{ACB}$.

Lập luận tương tự $\widehat{ABC} < \widehat{ACB}$ cũng dẫn tới vô lý. Vậy $\widehat{ABC} = \widehat{ACB}$, nên $\triangle ABC$ cân tại đỉnh $A$.

*Nhận xét.* Khác với bài toán 1, bài toán 2, bài toán 4 không thể dùng cách chứng minh trực tiếp để giải quyết được. Trong bài toán 4 có sử dụng đến mối quan hệ giữa các góc trong hai tam giác có hai cạnh bằng nhau.

### Bài toán 5

Cho điểm $O$ nằm trong $\triangle ABC$. Gọi $O_1, O_2, O_3$ thứ tự là giao điểm các đường phân giác trong của các tam giác $OAB, OAC, OBC$. Biết khoảng cách từ $O_1$ và $O_2$ đến $OA$ bằng khoảng cách từ $O_3$ đến $OB$.

a) Chứng minh nếu $O$ là giao điểm ba đường phân giác của tam giác $ABC$ thì $\triangle ABC$ đều.

b) Kết quả còn đúng khi $O$ là trọng tâm $\triangle ABC$ hoặc $O$ là trực tâm $\triangle ABC$.

**Lời giải.**

**a)** Hạ $O_1I \perp OA$, $O_2I' \perp OA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b5a.svg' | relative_url }}" alt="Bài toán 5a: Điểm O là giao điểm ba đường phân giác và tâm nội tiếp O1, O2, O3">
  <figcaption>Hình minh họa Bài toán 5a</figcaption>
</figure>

Ta có $\widehat{O_1AI} = \dfrac{1}{2}\widehat{BAO} = \dfrac{1}{2}\widehat{CAO} = \widehat{O_2AI'}$.

Xét $\triangle O_1AI$ và $\triangle O_2AI'$ có $O_1I = O_2I'$, $\widehat{O_1AI} = \widehat{O_2AI'}$, $\widehat{O_1IA} = \widehat{O_2I'A} = 90^\circ \Rightarrow \triangle O_1AI = \triangle O_2AI' \Rightarrow AI = AI' \Rightarrow I \equiv I'$. Suy ra $O_1, I, O_2$ thẳng hàng.

Ta có khoảng cách từ $O_1$ đến các cạnh của $\triangle OAB$ bằng khoảng cách từ $O_2$ đến các cạnh $\triangle OAC$ bằng khoảng cách từ $O_3$ đến các cạnh $\triangle OBC$. Hạ $O_1K \perp OB$, $O_2H \perp OC$. Lập luận tương tự có $O_1, K, O_3$ thẳng hàng, $O_2, H, O_3$ thẳng hàng và $O_1O_2 = O_2O_3 = O_1O_3 \Rightarrow \triangle O_1O_2O_3$ đều. Do đó

$$\widehat{IO_1K} = \widehat{IO_2H} = \widehat{HO_3K} = 60^\circ \Rightarrow \widehat{AOB} = \widehat{AOC} = \widehat{BOC} = 120^\circ.$$

Từ đó $\triangle AOB = \triangle AOC$ (g.c.g) $\Rightarrow AB = AC$, và $\triangle AOB = \triangle COB \Rightarrow AB = BC$. Suy ra $AB = AC = BC \Rightarrow \triangle ABC$ đều.

**b)** *Trường hợp $O$ là trực tâm $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b5b1.svg' | relative_url }}" alt="Bài toán 5b: Trường hợp O là trực tâm tam giác ABC">
  <figcaption>Hình minh họa Bài toán 5b (O là trực tâm)</figcaption>
</figure>

Hạ $O_1E \perp AB$, $O_2F \perp AC$. Ta có $\widehat{ABO} = \widehat{ACO}$ (góc có cạnh tương ứng vuông góc) $\Rightarrow \widehat{EBO_1} = \widehat{FCO_2}$, $O_1E = O_2F$.

Suy ra $\triangle BEO_1 = \triangle CFO_2 \Rightarrow BE = CF$ (1).

Giả sử $AB < AC$ (2). Xét $\triangle AEO_1$ và $\triangle AFO_2$ có $O_1E = O_2F$. Do $BE = CF \Rightarrow AE < AF$, $\widehat{AEO_1} = \widehat{AFO_2} = 90^\circ$.

Suy ra $\widehat{EAO_1} > \widehat{FAO_2} \Rightarrow \widehat{BAO} > \widehat{CAO}$.

Từ $AO \perp BC \Rightarrow \widehat{ABC} < \widehat{ACB} \Rightarrow AC < AB$ (3).

Ta thấy (2) và (3) mâu thuẫn với nhau, điều giả sử không xảy ra. Lập luận tương tự $AB > AC$ không xảy ra. Do đó $AB = AC$. Chứng minh tương tự có $AB = BC$. Vậy $AB = AC = BC \Rightarrow \triangle ABC$ đều.

*Trường hợp $O$ là trọng tâm $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b5b2.svg' | relative_url }}" alt="Bài toán 5b: Trường hợp O là trọng tâm tam giác ABC">
  <figcaption>Hình minh họa Bài toán 5b (O là trọng tâm)</figcaption>
</figure>

Giả sử $AO$ cắt $BC$ tại $M$ thì $AM$ là đường trung tuyến $\triangle ABC$. Ta có

$$S_{OBM} = S_{OCM}, \quad S_{ABM} = S_{ACM} \Rightarrow S_{ABM} - S_{OBM} = S_{ACM} - S_{OCM} \Rightarrow S_{AOB} = S_{AOC} = S_{BOC} = \frac{1}{3}S_{ABC}.$$

Gọi khoảng cách từ $O_1$ đến các cạnh $\triangle OAB$ bằng khoảng cách từ $O_2$ đến các cạnh $\triangle OAC$ bằng khoảng cách từ $O_3$ đến các cạnh $\triangle OBC$ là $r$. Ta có $S_{OAB} = S_{OAC} = S_{OBC}$, suy ra

$$\frac{1}{2}(OA + OB + AB)r = \frac{1}{2}(OA + OC + AC)r = \frac{1}{2}(OB + OC + BC)r$$
$$\Rightarrow OA + OB + AB = OA + OC + AC = OB + OC + BC. \tag{1}$$

Giả sử $AB < AC \Rightarrow \widehat{M}_1 < \widehat{M}_2$. Xét $\triangle OBM$ và $\triangle OCM$ có $BM = CM$, $OM$ chung, $\widehat{M}_1 < \widehat{M}_2 \Rightarrow OB < OC$. Kết hợp $AB < AC$, $OA$ chung $\Rightarrow OA + OB + AB < OA + OC + AC$ (mâu thuẫn với (1)).

Nếu $AB > AC$, lập luận tương tự cũng dẫn tới mâu thuẫn. Do đó $AB = AC$. Chứng minh tương tự $AB = BC$. Vậy $AB = AC = BC \Rightarrow \triangle ABC$ đều.

*Nhận xét.* Trong bài toán 5 phần a) có thể sử dụng phương pháp chứng minh gián tiếp là chứng minh $I \equiv I'$. Trong bài toán 5 phần b) sử dụng phương pháp phản chứng để chứng minh, có sử dụng đến quan hệ giữa các cạnh, góc của hai tam giác và diện tích của hai tam giác.

## II. Dự đoán kết quả bài toán, sau đó sử dụng phương pháp phản chứng

### Bài toán 6

Cho $\triangle ABC$ đều với đường cao $AH$. Trên tia $HC$ lấy điểm $D$ sao cho $HD = HA$. Trên nửa mặt phẳng bờ $BD$ không chứa $A$, vẽ tia $Dx$ sao cho $\widehat{BDx} = 15^\circ$, tia $Dx$ cắt tia $AB$ ở $E$. So sánh độ dài hai đoạn thẳng $HD$ và $HE$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b6.svg' | relative_url }}" alt="Bài toán 6: Tam giác đều ABC với đường cao AH, HD=HA và góc BDE=15 độ">
  <figcaption>Hình minh họa Bài toán 6</figcaption>
</figure>

Ta có $HB = HC$, $\widehat{ABC} = \widehat{ACB} = 60^\circ \Rightarrow \widehat{EBD} = 120^\circ$.

Xét $\triangle BDE$ có $\widehat{EBD} = 120^\circ$, $\widehat{BDE} = 15^\circ$. Suy ra $\widehat{BED} = 45^\circ$ (1).

Giả sử $HD < HE$. Xét $\triangle HDE$ có $HD < HE \Rightarrow \widehat{HED} < \widehat{HDE} = 15^\circ$.

Do $HD = HA$ nên $HA < HE$. Xét $\triangle HAE$ có $HA < HE$ suy ra $\widehat{HEA} < \widehat{HAE} = 30^\circ$.

Từ đó $\widehat{HEA} + \widehat{HED} < 30^\circ + 15^\circ \Rightarrow \widehat{BED} < 45^\circ$ (2).

Ta có (1) và (2) mâu thuẫn. Lập luận tương tự cho trường hợp $HD > HE$ ta cũng có mâu thuẫn. Vậy $HD = HE$.

*Nhận xét.* Đo đạc, dự đoán $HD = HE$. Bài toán trên là bài toán ngược của bài toán: *"Cho $\triangle ABC$ đều với đường cao $AH$. Trên tia $HC$ lấy điểm $D$ sao cho $HD = HA$. Trên tia đối của tia $BA$ lấy điểm $E$ sao cho $HA = HE$. Chứng minh rằng $\widehat{BDE} = 15^\circ$."*

### Bài toán 7

Cho $\triangle ABC$ có $\widehat{BAC} = 90^\circ$, $\widehat{ABC} = 50^\circ$. Dựng $\triangle BCD$ với $\widehat{DCB} = \widehat{DBC} = 30^\circ$ sao cho điểm $D$ nằm ngoài $\triangle ABC$. Hai đường thẳng $AB$ và $CD$ cắt nhau tại $E$. Hai đường thẳng $AC$ và $BD$ cắt nhau tại $F$. Tính số đo các góc $\widehat{AEF}$ và $\widehat{AFE}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b7.svg' | relative_url }}" alt="Bài toán 7: Tam giác vuông ABC với B=50 độ và điểm D ngoài tam giác">
  <figcaption>Hình minh họa Bài toán 7</figcaption>
</figure>

Trong $\triangle DEF$ kẻ phân giác của các góc $\widehat{E}, \widehat{F}$ chúng cắt nhau tại $H$. Ta có $DH$ là phân giác của $\widehat{EDF}$. Lại có:

$$\begin{aligned}
\widehat{ACE} &= 40^\circ + 30^\circ = 70^\circ \Rightarrow \widehat{AEC} = 20^\circ, \\
\widehat{ABF} &= 50^\circ + 30^\circ = 80^\circ \Rightarrow \widehat{AFB} = 10^\circ, \\
\widehat{EDF} &= \widehat{BDC} = 180^\circ - (30^\circ + 30^\circ) = 120^\circ \Rightarrow \widehat{D}_1 = \widehat{D}_2 = \widehat{D}_3 = \widehat{D}_4 = 60^\circ.
\end{aligned}$$

Giả sử $DH > DB$. Lấy $B' \in DH$ sao cho $DB' = DB$, mà $\widehat{D}_1 = \widehat{D}_3$, suy ra $\widehat{DEH} > \widehat{DEB} = 20^\circ \Rightarrow \widehat{DEF} > 40^\circ \Rightarrow \widehat{AEF} > 60^\circ$ (1).

Vì $DB = DC \Rightarrow DH > DC$, suy ra $\widehat{DFH} > \widehat{DFC} = 10^\circ \Rightarrow \widehat{DFE} > 20^\circ \Rightarrow \widehat{AFE} > 30^\circ$ (2).

Từ (1) và (2) suy ra $\widehat{AEF} + \widehat{AFE} > 90^\circ$ (vô lí). Nếu $DH < DB$, lập luận tương tự ta được $\widehat{AEF} + \widehat{AFE} < 90^\circ$ (vô lí).

Vậy phải có $DH = DB = DC$. Suy ra $\triangle DEH = \triangle DEB \Rightarrow \widehat{DEH} = \widehat{DEB} = 20^\circ$. Từ đó $\widehat{AEF} = 60^\circ$, $\widehat{AFE} = 30^\circ$.

*Nhận xét.* Trong quá trình vẽ hình – đo đạc đúng, dự đoán $\widehat{AEF} = 60^\circ$, từ đó chứng minh $\widehat{DEF} = 40^\circ$. Bài toán trên là bài toán đảo của bài toán: *"Cho $\triangle AFE$ vuông tại $A$, $\widehat{AEF} = 60^\circ$, lấy điểm $C, B$ thứ tự thuộc cạnh $AF, AE$ sao cho $\widehat{AEC} = 20^\circ$, $\widehat{AFB} = 10^\circ$. Tính các góc của $\triangle ABC$."*

### Bài toán 8

Tam giác $ABC$ có đường trung tuyến $BM$ và phân giác $CD$ cắt nhau tại $K$ sao cho $KB = KC$, biết $\widehat{BAC} = 105^\circ$. Tính số đo $\widehat{ABC}$ và $\widehat{ACB}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-01-b8.svg' | relative_url }}" alt="Bài toán 8: Tam giác ABC có BAC=105 độ, trung tuyến BM và phân giác CD cắt nhau tại K">
  <figcaption>Hình minh họa Bài toán 8</figcaption>
</figure>

Dựng $AH \perp BC$, nối $H$ với $M$ thì $MH = MA = MC$. Khi đó $\widehat{MHC} = \widehat{MCH} = 2\widehat{BCK}$. Theo giả thiết $KB = KC \Rightarrow \widehat{KBC} = \widehat{KCB}$, do đó có

$$\widehat{MHC} = 2\widehat{KBC}. \tag{1}$$

Mặt khác

$$\widehat{MHC} = \widehat{KBC} + \widehat{HMB}. \tag{2}$$

Từ (1) và (2) $\Rightarrow \widehat{KBC} = \widehat{HMB}$, hay $\triangle HBM$ cân tại $H \Rightarrow MH = HB$.

Giả sử $HA > HB$, lúc đó $\widehat{ABH} > \widehat{BAH} \Rightarrow \widehat{BAH} < 45^\circ$, $\widehat{ABH} > 45^\circ$.

Vì $\widehat{BAH} + \widehat{CAH} = 105^\circ$ nên $\widehat{CAH} > 60^\circ$.

Có $\triangle AHM$ cân tại đỉnh $M \Rightarrow \widehat{AHM} = \widehat{HAM} > 60^\circ$. Suy ra $\widehat{AMH} < 60^\circ$. Do đó $HA < MH = HB$ (mâu thuẫn). Lập luận tương tự nếu $HA < HB$ ta cũng dẫn tới mâu thuẫn.

Vậy $HA = HB \Rightarrow \triangle AHB$ vuông cân tại $H$. Suy ra $\widehat{ABC} = 45^\circ$, $\widehat{ACB} = 30^\circ$.

*Nhận xét.* Trong quá trình vẽ hình – đo đạc – dự đoán $\widehat{ABC} = 45^\circ$, $\widehat{ACB} = 30^\circ$, nên sẽ có tam giác vuông cân và tam giác vuông có góc nhọn $30^\circ$. Bài toán trên là bài toán đảo của bài toán: *"Cho $\triangle ABC$, $\widehat{BAC} = 105^\circ$, $\widehat{ABC} = 45^\circ$, đường trung tuyến $BM$ và phân giác $CD$ cắt nhau tại $K$. Chứng minh $KB = KC$."*

## III. Một số bài toán tương tự

- **Bài toán 9.** Cho $\triangle ABC$ vuông tại $A$, có $\widehat{ABC} = 75^\circ$. Trên cạnh $AC$ lấy điểm $D$ sao cho đường thẳng đi qua $D$ vuông góc với $BD$ cắt cạnh $BC$ tại $E$ thỏa mãn $DE = 2DA$. Tính số đo $\widehat{ADB}$.
- **Bài toán 10.** Cho $\triangle ABC$ có $\widehat{B} = 45^\circ$, $\widehat{C} = 60^\circ$. Trên cạnh $AB$ lấy điểm $E$ sao cho $\widehat{ACE} = 45^\circ$. Chứng minh rằng $EA = 2EB$.
- **Bài toán 11.** Cho $\triangle ABC$ cân tại $A$. Điểm $M$ nằm bên trong tam giác sao cho $\widehat{AMB} < \widehat{AMC}$, điểm $N$ nằm giữa $A$ và $M$. Chứng minh rằng $\widehat{ANB} < \widehat{ANC}$.
- **Bài toán 12.** Tam giác $ABC$ có ba góc nhọn, các đường phân giác $AD$, trung tuyến $BM$ và đường cao $CH$ đồng quy. Chứng minh rằng $\widehat{BAC} > 45^\circ$.
- **Bài toán 13.** Cho $\triangle ABC$ có $\widehat{A} = 80^\circ$, $AB = AC$. Lấy điểm $D$ ở trong $\triangle ABC$ sao cho $\widehat{DBC} = 20^\circ$, $\widehat{DCB} = 40^\circ$. Qua điểm $D$ kẻ đường thẳng vuông góc với $AC$ cắt $BC$ tại $F$. Lấy điểm $E$ sao cho $BD$ là trung trực của $EF$. Chứng minh rằng $\triangle ADE$ đều.
- **Bài toán 14.** Cho $\triangle ABC$ có ba cạnh là $a, b, c$ thỏa mãn $a^2 + b^2 > 5c^2$. Chứng minh rằng $c$ là cạnh nhỏ nhất của tam giác.
