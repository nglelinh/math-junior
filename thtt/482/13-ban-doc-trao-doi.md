---
layout: thtt_article
title: "Bạn đọc trao đổi: Bổ sung chặt chẽ lời giải bài toán hình học (Số 481)"
slug: 13-ban-doc-trao-doi
section: "Bạn đọc trao đổi"
author: "Hoàng Nguyễn (Nghệ An)"
issue: 482
month: "08"
year: 2017
magazine_pages: "44"
pages: [46]
lang: vi
permalink: /thtt/482/13-ban-doc-trao-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-ban-doc-trao-doi.webp' | relative_url }}" alt="Mục Bạn đọc trao đổi — THTT Số 482">
  <figcaption>Mục Bạn đọc trao đổi — Số 482 (08/2017)</figcaption>
</figure>

Trong bài viết *Khai thác và phát triển một bài toán hình học hay* đăng trên THTT Số 481 (tháng 7/2017, tr. 13, phần cuối cột phải), khi dựng tam giác đều $ACH$, tác giả đã mặc nhiên thừa nhận ba điểm $C, H, B$ thẳng hàng. Để lập luận chặt chẽ hơn, có thể trình bày lại như sau:

Trên nửa mặt phẳng bờ $AC$ chứa điểm $B$, trên tia $CB$ lấy điểm $H$ sao cho $CH = AC = AE$.

Khi đó $CE = AD$ và:
$$\widehat{HCE} = \widehat{BCE} = 180^\circ - \widehat{BEC} - \widehat{EBC} = 180^\circ - 2(72^\circ + 4x) = 36^\circ - 8x = \widehat{CAD}.$$

Suy ra $\triangle HCE = \triangle CAD$ (c.g.c), do đó $\widehat{CHE} = \widehat{ACD} = 5x$. Từ đây tính được:
$$\widehat{HEA} = \widehat{HEC} - \widehat{AEC} = \widehat{CDA} - \widehat{AEC} = 180^\circ - \widehat{CAD} - \widehat{ACD} - \widehat{AEC}$$
$$= 180^\circ - (36^\circ - 8x) - 5x - (72^\circ + 4x) = 72^\circ - x.$$

Mặt khác, vì $CA = CH$ nên $\triangle ACH$ cân tại $C$, suy ra:
$$2\widehat{AHC} = 180^\circ - \widehat{ACH} = 180^\circ - \widehat{ACB} = 180^\circ - (36^\circ + 7x + 5x) = 144^\circ - 12x,$$
do đó $\widehat{AHC} = 72^\circ - 6x$. Suy ra:
$$\widehat{AHE} = \widehat{AHC} + \widehat{CHE} = 72^\circ - 6x + 5x = 72^\circ - x = \widehat{HEA}.$$

Vậy $\triangle AHE$ cân tại $A$, tức $AH = AE = AC = CH$, kéo theo $\triangle AHC$ đều. Do đó $72^\circ - 6x = \widehat{AHC} = 60^\circ$, suy ra $x = 2^\circ$.
