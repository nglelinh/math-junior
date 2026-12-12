---
layout: thtt_article
title: "Hành trình qua bài toán Olympic Toán học Quốc tế năm 2013"
slug: "08-hanh-trinh-qua-bai-toan-olympic-toan-hoc-quoc-te-nam-2013"
section: "Bạn đọc tìm tòi"
author: "Hoàng Văn Cường (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 443
month: "05"
year: 2014
magazine_pages: "12–13, tiếp tr. 15"
pages: "12–13, 15"
lang: vi
permalink: /thtt/443/08-hanh-trinh-qua-bai-toan-olympic-toan-hoc-quoc-te-nam-2013/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/photos/header-timtoi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Bài viết giới thiệu cách phát triển từ một hệ thức hình học cơ bản đến bài toán thi Olympic Toán học Quốc tế (IMO) năm 2013 cùng các mở rộng liên quan.

Xét tam giác nhọn $ABC$ với các đường cao $AD, BE, CF$ đồng quy tại trực tâm $H$. Do các tứ giác $BFHD$ và $CEHD$ nội tiếp, ta có hệ thức phương tích:

$$\overline{AF} \cdot \overline{AB} = \overline{AH} \cdot \overline{AD} = \overline{AE} \cdot \overline{AC} \tag{1}$$

Lấy điểm $K$ tùy ý trên cạnh $BC$ ($K \neq D$) và kẻ $HL \perp AK$ (h. 1). Khi đó tứ giác $DHLK$ nội tiếp, suy ra

$$\overline{AF} \cdot \overline{AB} = \overline{AH} \cdot \overline{AD} = \overline{AL} \cdot \overline{AK} = \overline{AE} \cdot \overline{AC} \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hành trình qua bài toán IMO 2013">
  <figcaption>Hình 1</figcaption>
</figure>

Từ (2) suy ra các tứ giác $BFLK$ và $CELK$ nội tiếp, dẫn tới Bài toán 1:

**Bài toán 1.** *Cho tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$ đồng quy tại $H$. Lấy $K$ tùy ý trên cạnh $BC$ ($K \neq B, C, D$) và gọi $L$ là hình chiếu vuông góc của $H$ lên $AK$. Chứng minh $BFLK$ và $CELK$ là các tứ giác nội tiếp.*

Chú ý rằng $L$ là giao điểm thứ hai (khác $K$) của hai đường tròn $(BFK)$ và $(CEK)$, đồng thời $K, L, A$ thẳng hàng (h. 2). Từ đó ta có phát biểu đảo:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Bài toán 2.** *Cho tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$ cắt nhau tại $H$, điểm $K$ thuộc cạnh $BC$ ($K \neq B, C, D$). Gọi $L$ ($L \neq K$) là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $BFK$ và đường tròn ngoại tiếp tam giác $CEK$. Chứng minh $K, L, A$ thẳng hàng và $HL \perp AK$.*

Tiếp tục, giả sử đường thẳng $HL$ cắt $(BFK)$ tại $M \neq L$ và cắt $(CEK)$ tại $N \neq L$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3 (IMO 2013)">
  <figcaption>Hình 3</figcaption>
</figure>

Vì $\widehat{KLM} = \widehat{KLN} = 90^\circ$ nên $KM$ là đường kính của $(BFK)$ và $KN$ là đường kính của $(CEK)$. Điều này dẫn trực tiếp đến đề thi IMO 2013:

**Bài toán 3 (IMO – 2013).** *Cho tam giác nhọn $ABC$ với các đường cao $AD, BE, CF$ cắt nhau tại $H$. Điểm $K$ tùy ý trên cạnh $BC$ ($K \neq B, C$). Kẻ đường kính $KM$ của đường tròn ngoại tiếp $\triangle BFK$ và đường kính $KN$ của đường tròn ngoại tiếp $\triangle CEK$. Chứng minh ba điểm $M, H, N$ thẳng hàng.*

Tiếp theo, giả sử $\triangle ABC$ không cân tại $A$ (chẳng hạn $AB < AC$) để đường thẳng $EF$ cắt $BC$ tại $S$ (h. 4). Xét bài toán tìm vị trí của $K$ trên $BC$ sao cho $HL$ đi qua $S$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-08-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

Nếu $HL$ đi qua $S$, do tứ giác $DHLK$ nội tiếp và năm điểm $A, F, H, L, E$ cùng nằm trên đường tròn đường kính $AH$, ta có $\overline{SD} \cdot \overline{SK} = \overline{SH} \cdot \overline{SL} = \overline{SE} \cdot \overline{SF}$, tức là

$$\overline{SD} \cdot \overline{SK} = \overline{SE} \cdot \overline{SF} \tag{3}$$

Hệ thức (3) tương đương tứ giác $DFEK$ nội tiếp. Vì $D, E, F$ là chân các đường cao nên đường tròn $(DEF)$ chính là đường tròn Euler của $\triangle ABC$, suy ra $K$ phải là trung điểm của cạnh $BC$.

Ngược lại, khi $K$ là trung điểm của $BC$, tứ giác $DFEK$ nội tiếp nên $\overline{SD} \cdot \overline{SK} = \overline{SE} \cdot \overline{SF}$, chứng tỏ $S$ có cùng phương tích với hai đường tròn $(DHLK)$ và $(AFHLE)$, do đó $S$ thuộc trục đẳng phương $HL$. Ta được Bài toán 4:

**Bài toán 4.** *Cho tam giác nhọn $ABC$ ($AB < AC$) với các đường cao $AD, BE, CF$ đồng quy tại $H$, điểm $K$ thuộc cạnh $BC$ ($K \neq B, C, D$). Gọi $L \neq K$ là giao điểm thứ hai của $(BFK)$ và $(CEK)$. Tìm vị trí điểm $K$ để ba đường thẳng $BC, HL, EF$ đồng quy.*

Với $K$ là trung điểm $BC$, ba đường thẳng $BC, HL, EF$ đồng quy tại $S$. Trong $\triangle ASK$, các đường thẳng $AD$ và $SL$ là đường cao nên $H$ là trực tâm $\triangle ASK$, suy ra $KH \perp AS$ tại $T$. Hơn nữa $\overline{ST} \cdot \overline{SA} = \overline{SE} \cdot \overline{SF} = \overline{SB} \cdot \overline{SC}$, nên $T$ thuộc đường tròn ngoại tiếp $\triangle ABC$ (h. 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/figures/fig-08-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

**Bài toán 5.** *Cho tam giác nhọn $ABC$ ($AB < AC$) có các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $S = BC \cap EF$, $K$ là trung điểm của $BC$, $T = KH \cap AS$. Chứng minh $KT \perp AS$ và điểm $T$ nằm trên đường tròn ngoại tiếp tam giác $ABC$.*

Cuối cùng, nhận xét rằng toàn bộ lập luận trên vẫn đúng nếu thay trực tâm $H$ bởi một điểm $H$ bất kì trên đoạn $AD$ ($H \neq A, D$) và lấy $E, F$ lần lượt là hình chiếu của $H$ trên $AC, AB$:

**Bài toán 6.** *Cho tam giác nhọn $ABC$ ($AB < AC$), đường cao $AD$. Lấy điểm $H$ thuộc đoạn $AD$ ($H \neq A, D$) và gọi $E, F$ lần lượt là hình chiếu của $H$ trên $AC, AB$. Trên cạnh $BC$ lấy điểm $K$ khác $B, C, D$; gọi $L$ là hình chiếu của $H$ trên $AK$.*

1) *Chứng minh các tứ giác $BFLK$ và $CELK$ nội tiếp.*
2) *Kẻ đường kính $KM$ của $(BFK)$ và đường kính $KN$ của $(CEK)$. Chứng minh $M, H, N$ thẳng hàng.*
3) *Tìm vị trí của $K$ trên $BC$ để ba đường thẳng $BC, HL, EF$ đồng quy.*
