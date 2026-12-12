---
layout: thtt_article
title: "Linh hoạt trong giải toán hình học"
slug: "02-linh-hoat-trong-giai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Lê Bá Hoàng (Phòng GD–ĐT thị xã Hồng Lĩnh, Hà Tĩnh)"
issue: 441
month: "03"
year: 2014
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/441/02-linh-hoat-trong-giai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Đam mê giải toán là tiền đề thiết yếu để học tốt môn Toán. Lòng đam mê sẽ giúp cho người làm toán có được sự kiên trì, phát huy tính sáng tạo và trở nên linh hoạt khi giải toán. Qua bài viết này, tôi muốn cùng với bạn đọc nhận diện sự linh hoạt trong giải toán hình học.

**Bài toán 1.** *(Bài 4 đề thi Toán Quốc tế lần thứ 50)* *Cho tam giác $ABC$ có $AB = AC$, đường cao $AH$ và phân giác $BD$. Gọi $I$ là tâm đường tròn nội tiếp tam giác $AHC$, biết $\widehat{BDI} = 45^\circ$. Tìm số đo của $\widehat{BAC}$ có thể có.*

**Lời giải.** Gọi $O$ là giao điểm của $AH$ và $BD$, ta có $CO$ là phân giác của $\widehat{ACB} \Rightarrow \widehat{ACO} = \widehat{BCO}$. Hạ $OK \perp AC$ ($K \in AC$).

*Trường hợp 1.* Nếu $K$ trùng với $D$ thì $ABC$ là tam giác đều vì có $O$ vừa là trực tâm vừa là tâm đường tròn nội tiếp, suy ra $\widehat{BAC} = 60^\circ$.

*Trường hợp 2.* Nếu $K$ thuộc đoạn $DA$, khác $D$ (hình 1a) thì ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-02-hinh-1a.svg' | relative_url }}" alt="Hình 1a — Bài toán 1">
  <figcaption>Hình 1a</figcaption>
</figure>

Vì $I$ là tâm đường tròn nội tiếp $\triangle AHC$ nên $I \in OC$ và $\widehat{OHI} = \widehat{CHI} = 45^\circ$. Suy ra hai tam giác vuông $OHC$ và $OKC$ bằng nhau

$$\Rightarrow \widehat{OKI} = \widehat{CKI} = 45^\circ \Rightarrow \widehat{OKI} = \widehat{ODI} = 45^\circ$$

$$\Rightarrow OKDI \text{ là tứ giác nội tiếp} \Rightarrow \widehat{COD} = \widehat{CKI} = 45^\circ$$

$$\Rightarrow 2\widehat{COD} = 2(\widehat{OBC} + \widehat{OCB}) = \widehat{ABC} + \widehat{ACB} = 90^\circ \Rightarrow \widehat{BAC} = 90^\circ.$$

*Trường hợp 3.* Nếu $K$ thuộc đoạn $DC$, khác $D$ (hình 1b) thì tương tự như trường hợp 2, ta cũng có $ODKI$ là tứ giác nội tiếp, suy ra

$$\widehat{DOC} = \widehat{CKI} = 45^\circ \Rightarrow \widehat{BAC} = 90^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-02-hinh-1b.svg' | relative_url }}" alt="Hình 1b — Bài toán 1">
  <figcaption>Hình 1b</figcaption>
</figure>

Tuy nhiên, khi đó $\widehat{BDC} > \widehat{BAC} = 90^\circ$, mâu thuẫn với điều kiện đặt ra là $K \in DC$. Vì vậy trường hợp 3 không xảy ra.

\* Khi $ABC$ là tam giác đều hoặc vuông cân tại $A$ ta cũng đều chứng minh được $\widehat{BDI} = 45^\circ$.

Vậy $\widehat{BAC} = 60^\circ$ hoặc $\widehat{BAC} = 90^\circ$.

**Nhận xét.** Bài toán này thực chất là không khó, chỉ cần kiến thức THCS. Việc dựng $OK$ vuông góc với $AC$ cũng xuất phát từ ý nghĩ nếu tam giác $ABC$ đều thì $\widehat{BDI} = 45^\circ$, đây chính là "chìa khóa" để tìm ra lời giải đơn giản cho bài toán.

**Bài toán 2.** *Cho tam giác $ABC$ có phân giác $AD$; $O$ là điểm bất kì trên $AD$ ($O$ khác $A$ và $D$). Tia $BO$ cắt cạnh $AC$ tại $E$, tia $CO$ cắt cạnh $AB$ tại $F$. Chứng minh rằng tam giác $ABC$ cân tại $A$ nếu*

$$\frac{1}{AB^2} + \frac{1}{AE^2} = \frac{1}{AC^2} + \frac{1}{AF^2}.$$

**Lời giải.** Qua $O$ kẻ $OM \parallel AB$; $ON \parallel AC$ ($M \in AC$; $N \in AB$ – xem hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Do $AD$ là phân giác, ta chứng minh được $AMON$ là hình thoi, suy ra $OM = ON$ ($= x$). Áp dụng định lí Thalès vào tam giác $ABE$, ta có

$$\frac{OM}{AB} + \frac{ON}{AE} = \frac{OE}{BE} + \frac{OB}{BE} = \frac{BE}{BE} = 1 \Rightarrow \frac{1}{AB} + \frac{1}{AE} = \frac{1}{OM} = \frac{1}{x}. \tag{1}$$

Tương tự ta có

$$\frac{1}{AC} + \frac{1}{AF} = \frac{1}{x}. \tag{2}$$

Từ (1) và (2) suy ra

$$\frac{1}{AB} + \frac{1}{AE} = \frac{1}{AC} + \frac{1}{AF} \Rightarrow \frac{2}{AB \cdot AE} = \frac{2}{AC \cdot AF}$$

(do giả thiết $\frac{1}{AB^2} + \frac{1}{AE^2} = \frac{1}{AC^2} + \frac{1}{AF^2}$)

$$\Rightarrow AB \cdot AE = AC \cdot AF \ (= P)$$

$$\Rightarrow AB + AE = AC + AF \ (= S).$$

Theo định lí Viète ta có $AB, AE$; $AF, AC$ là nghiệm của phương trình $t^2 - St + P = 0$. Vì $AE < AC$ nên $AE = AF$, $AB = AC$, suy ra tam giác $ABC$ cân tại $A$.

**Nhận xét.** Giả thiết $\frac{1}{AB^2} + \frac{1}{AE^2} = \frac{1}{AC^2} + \frac{1}{AF^2}$ dễ làm cho người giải bài toán này liên hệ đến hệ thức về cạnh và đường cao của tam giác vuông, từ đó hướng suy nghĩ để tạo ra các đường phụ làm xuất hiện các tam giác vuông với các cặp cạnh vuông góc $(AB; AE)$, $(AC; AF)$. Các hướng vẽ đường phụ như vậy đều không khả quan, cần linh hoạt đặt ra các hướng giải quyết khác.

**Bài toán 3.** *Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$, trung tuyến $BM$ và phân giác $CD$ đồng quy tại $O$.*

*a) Chứng minh $\dfrac{BC}{AC} = \dfrac{BH}{CH}$.*

*b) Tính tỉ số $\dfrac{AB}{AC}$.*

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

a) *Cách 1.* Tam giác $ABC$ có ba đường thẳng $AH, CD, BM$ đồng quy tại $O$. Theo định lí Ceva ta có

$$\frac{BH}{HC} \cdot \frac{CM}{MA} \cdot \frac{AD}{DB} = 1.$$

Mà $AM = CM$ nên $\frac{CM}{MA} = 1$. Ta lại có $\frac{BD}{AD} = \frac{BC}{AC}$ (tính chất phân giác) suy ra

$$\frac{BH}{CH} = \frac{BD}{AD} = \frac{BC}{AC}.$$

*Cách 2.* Hạ $MI \perp HC$, vì $AH \perp HC$ nên $MI \parallel AH$. Mà $MA = MC$ nên $HI = CI$, suy ra $2HI = CH$. Suy ra

$$\frac{BH}{CH} = \frac{BH}{2HI} = \frac{BO}{2OM} = \frac{BC}{2CM} = \frac{BC}{AC}$$

(định lí Thalès và tính chất phân giác).

b) Đặt $k = \dfrac{AB}{AC} > 0 \Rightarrow k^2 = \dfrac{AB^2}{AC^2} = \dfrac{HB \cdot BC}{HC \cdot BC} = \dfrac{HB}{HC} = \dfrac{BC}{AC} = \sqrt{\dfrac{AB^2 + AC^2}{AC^2}} = \sqrt{k^2 + 1}$

$$\Leftrightarrow k^4 = k^2 + 1 \Leftrightarrow k^4 - k^2 + \frac{1}{4} = \frac{5}{4} \Leftrightarrow k^2 = \frac{\sqrt{5} + 1}{2} \Leftrightarrow k = \sqrt{\frac{\sqrt{5} + 1}{2}} \quad (\text{do } k > 0).$$

**Nhận xét.** Câu a) có nhiều cách giải khác nhau, trong bài chỉ nêu 2 cách. Cách 1 vận dụng các định lí đã biết trong hình học; Cách 2 là khả năng linh hoạt trong cách tạo ra đường phụ. Đây là điều cần thiết trong giải toán hình học của học sinh. Câu b) cần đến khả năng nhìn nhận bài toán dưới dạng đại số và mối quan hệ với câu a).

**Bài toán 4.** *Cho tam giác $ABC$. Trên cạnh $BC$ lấy hai điểm $M, N$ sao cho $\widehat{MAB} = \widehat{NAC}$. Chứng minh rằng*

$$\frac{MB \cdot NB}{MC \cdot NC} = \left(\frac{AB}{AC}\right)^2.$$

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

Vẽ đường tròn ngoại tiếp tam giác $AMN$. Gọi $E, F$ lần lượt là các giao điểm thứ hai của $AB, AC$ với đường tròn này. Theo giả thiết ta có $\widehat{MAB} = \widehat{NAC}$ nên $ME = NF$. Suy ra $MNFE$ là hình thang cân có $MN \parallel EF$ hay $EF \parallel BC$. Ta có

$$\frac{AB}{AC} = \frac{BE}{CF}. \tag{1}$$

Ta có $\triangle BMA \sim \triangle BEN$; $\triangle CNA \sim \triangle CFM$ (g–g)

$$\Rightarrow \frac{MB}{EB} = \frac{AB}{NB}; \quad \frac{MC}{FC} = \frac{AC}{NC} \Rightarrow MB \cdot NB = AB \cdot EB; \quad MC \cdot NC = AC \cdot FC$$

$$\Rightarrow \frac{MB \cdot NB}{MC \cdot NC} = \frac{AB \cdot EB}{AC \cdot FC}. \tag{2}$$

Từ (1) và (2) suy ra đpcm.

**Nhận xét.** Vì $\widehat{MAB} = \widehat{NAC}$ và đẳng thức cần chứng minh có dạng tỉ số của tích các đoạn thẳng nên ta vẽ thêm đường tròn ngoại tiếp tam giác $AMN$. Khi giải toán hình học, học sinh cần được luyện tập nhiều cách vẽ đường phụ khác nhau, qua đó sẽ tích lũy được kinh nghiệm trong giải toán hình học.

**Bài toán 5.** *Cho tam giác $ABC$ có phân giác trong $AD$ ($D \in BC$). Trên $AD$ lấy hai điểm $M, N$ sao cho $\widehat{ABM} = \widehat{CBN}$ ($M$ nằm giữa $A$ và $N$). Chứng minh $\widehat{ACM} = \widehat{BCN}$.*

**Lời giải.**

*Cách 1.* (h.5a)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-02-hinh-5a.svg' | relative_url }}" alt="Hình 5a — Bài toán 5 (Cách 1)">
  <figcaption>Hình 5a</figcaption>
</figure>

Áp dụng Bài toán 4 vào $\triangle ABD$ ta có

$$\frac{AM \cdot AN}{DM \cdot DN} = \left(\frac{AB}{DB}\right)^2. \tag{1}$$

Gọi $N'$ là điểm trên $AD$ sao cho $\widehat{ACM} = \widehat{BCN'}$. Tương tự $\triangle ACD$ ta có

$$\frac{AM \cdot AN'}{DM \cdot DN'} = \left(\frac{AC}{DC}\right)^2. \tag{2}$$

Ta có $AD$ là phân giác trong của tam giác $ABC$ nên $\dfrac{AB}{DB} = \dfrac{AC}{DC}$, kết hợp với (1) và (2) suy ra $\dfrac{AN}{DN} = \dfrac{AN'}{DN'}$. Do $N$ và $N'$ cùng thuộc $AD$ nên $N \equiv N'$, suy ra $\widehat{ACM} = \widehat{BCN}$ (đpcm).

*Cách 2.* (h.5b) Vẽ đường tròn ngoại tiếp $\triangle BNC$, cắt đường thẳng $AD$ tại $K$ (khác $N$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-02-hinh-5b.svg' | relative_url }}" alt="Hình 5b — Bài toán 5 (Cách 2)">
  <figcaption>Hình 5b</figcaption>
</figure>

Tứ giác nội tiếp $BKCN$ có $\widehat{CBN} = \widehat{CKN}$, mà $\widehat{ABM} = \widehat{CBN}$ (giả thiết)

$$\Rightarrow \widehat{CKN} = \widehat{ABM} \Rightarrow \triangle ABM \sim \triangle AKC \text{ (g.g)} \Rightarrow \frac{AB}{AK} = \frac{AM}{AC}.$$

Mặt khác $\widehat{BAD} = \widehat{CAD}$ (giả thiết) suy ra $\triangle ABK \sim \triangle AMC$ (c.g.c) $\Rightarrow \widehat{BKN} = \widehat{ACM}$. Trong tứ giác nội tiếp $BKCN$ cũng có $\widehat{BKN} = \widehat{BCN}$ suy ra $\widehat{ACM} = \widehat{BCN}$ (đpcm).

**Nhận xét.** Lời giải ở cách 1 có được nhờ vận dụng Bài toán 4. Lời giải ở cách 2 thật lợi hại khi vẽ thêm đường tròn ngoại tiếp $\triangle BNC$.

## Bài tập

**Bài tập 1.** Đường tròn tâm $I$ nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, AB, AC$ lần lượt tại $D, E, F$. Qua $E$ kẻ đường thẳng song song với $BC$ cắt $AD, DF$ lần lượt tại $M$ và $N$. Chứng minh $M$ là trung điểm của $NE$.

**Bài tập 2.** Cho hình thoi $ABCD$ cạnh $a$. Gọi $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp các tam giác $ABD$ và $ABC$. Chứng minh rằng $\dfrac{1}{R^2} + \dfrac{1}{r^2} = \dfrac{4}{a^2}$.

**Bài tập 3.** Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với $AB, AC$ lần lượt tại $D, E$ và $CM$ cắt $DE$ tại $I$. Chứng minh rằng $\dfrac{IM}{IC} = \dfrac{DM}{CE}$.

**Bài tập 4.** Tam giác $ABC$ ngoại tiếp đường tròn tâm $O$, cạnh $BC$ tiếp xúc với $(O)$ tại $D$. Gọi $M$ là trung điểm của $BC$. Chứng minh $OM$ đi qua trung điểm của $AD$.

---

**Đính chính.** Bài T3/440 – TH&amp;TT tháng 2/2014 có in thiếu một đoạn. Xin đọc lại như sau:

Chứng minh rằng $n^4 - 5n^3 - 2n^2 - 10n + 4$ không chia hết cho $49$ với mỗi số tự nhiên $n$ không có dư $3$ trong phép chia cho $7$ và chia hết cho $49$ trong trường hợp còn lại.
