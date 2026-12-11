---
layout: thtt_article
title: "Phép chứng minh khác của định lí Brianchon"
slug: "05-phep-chung-minh-khac-cua-dinh-li-brianchon"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà (GV ĐHSP Hà Nội)"
issue: 360
month: "06"
year: 2007
magazine_pages: "7, tiếp tr. 4"
pages: "7, 4"
lang: vi
permalink: /thtt/360/05-phep-chung-minh-khac-cua-dinh-li-brianchon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/photos/banner-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong bài báo này, chúng tôi sẽ đưa ra một chứng minh khác cho định lí Brianchon. Tác giả của phép chứng minh này là Đào Thu Hà, một học sinh cũ của tôi, Huy chương Đồng IMO lần thứ 39. Để cho thuận tiện, ta chỉ phát biểu và chứng minh định lí đối với lục giác ngoại tiếp một đường tròn.

**Định lí.** *Nếu lục giác $ABCDEF$ ngoại tiếp một đường tròn thì $AD, CF, EB$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/brianchon-hinh-1.svg' | relative_url }}" alt="Hình 1 — Lục giác ngoại tiếp ABCDEF với các tiếp điểm M, N, P, Q, R, S">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Gọi $M, N, P, Q, R, S$ tương ứng là tiếp điểm của đường tròn nội tiếp với các cạnh $AB, BC, CD, DE, EF, FA$ của lục giác. Gọi $K$ là giao điểm của $AD$ và $MQ$; $K'$ là giao điểm của $AD$ và $SP$ (h. 1). Qua $A$, dựng đường thẳng song song với $DE$, cắt $MQ$ tại $L$.

Ta có $\widehat{AML} = \dfrac{1}{2}\text{sđ}\wideparen{MSRQ} = \widehat{EQM} = \widehat{ALM}$, vì $AL \parallel DE$. Từ đó suy ra tam giác $AML$ cân với $AM = AL$. Áp dụng định lí Thalès, ta có:

$$\frac{AK}{DK} = \frac{AL}{DQ} = \frac{AM}{DQ} \qquad (1).$$

Tương tự:

$$\frac{AK'}{DK'} = \frac{AS}{DP} \qquad (2).$$

Từ (1) và (2) với chú ý rằng $AM = AS$; $DQ = DP$, ta có $\dfrac{AK}{DK} = \dfrac{AK'}{DK'}$. Từ đó $K \equiv K'$. Vậy $AD, MQ, SP$ đồng quy.

Tương tự, ta cũng chứng minh được $CF, PS, NR$ đồng quy; $EB, QM, RN$ đồng quy. Có hai trường hợp cần xem xét:

- **Trường hợp 1.** $MQ, PS, NR$ đồng quy. Bởi lập luận trên, ta nhận thấy rằng $AD, BE, CF$ đồng quy tại điểm đồng quy của $MQ, PS, NR$.
- **Trường hợp 2.** $MQ, PS, NR$ không đồng quy. Gọi $K$ là điểm đồng quy của $AD, MQ, SP$; $H$ là điểm đồng quy của $CF, PS, NR$; $G$ là điểm đồng quy của $EB, QM, NR$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/brianchon-hinh-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp 2: Ba đường thẳng MQ, PS, NR tạo thành tam giác KHG">
  <figcaption>Hình 2</figcaption>
</figure>

Theo định lí sin ta có:

$$\frac{\sin K_1}{\sin K_2} \cdot \frac{\sin H_1}{\sin H_2} \cdot \frac{\sin G_1}{\sin G_2} = \frac{\sin K_1}{\sin P_1} \cdot \frac{\sin Q_1}{\sin K_2} \cdot \frac{\sin H_1}{\sin R_1} \cdot \frac{\sin S_1}{\sin H_2} \cdot \frac{\sin G_1}{\sin M_1} \cdot \frac{\sin N_1}{\sin G_2}$$

(vì $\widehat{P_1} = \widehat{S_1}$; $\widehat{Q_1} = \widehat{M_1}$; $\widehat{R_1} = \widehat{N_1}$)

$$= \frac{DP}{DK} \cdot \frac{DK}{DQ} \cdot \frac{FR}{FH} \cdot \frac{FH}{FS} \cdot \frac{BM}{BG} \cdot \frac{BG}{BN} = 1.$$

Áp dụng định lí Céva dạng sin cho tam giác $KHG$, ta có $AD, CF, EB$ đồng quy. Định lí đã được chứng minh. $\square$
