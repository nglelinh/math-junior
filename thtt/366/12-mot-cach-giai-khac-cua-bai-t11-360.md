---
layout: thtt_article
title: "Một cách giải khác của bài T11/360"
slug: "12-mot-cach-giai-khac-cua-bai-t11-360"
section: "Bạn đọc tìm tòi"
author: "Đào Phúc Quang Trí (11T, THPT chuyên Thăng Long, Đà Lạt, Lâm Đồng)"
issue: 366
month: "12"
year: 2007
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/366/12-mot-cach-giai-khac-cua-bai-t11-360/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/banner-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

*LTS: Sau khi đăng lời giải bài toán hình học T11/360, tòa soạn đã nhận được lời giải không sử dụng phép nghịch đảo của bạn Đào Phúc Quang Trí, 11T, THPT chuyên Thăng Long, Đà Lạt, Lâm Đồng. Rất hoan nghênh bạn Trí và xin giới thiệu lời giải này đến bạn đọc. Đề bài T11/360 xem trong số 364 (10/2007).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/tim-toi-t11-360.svg' | relative_url }}" alt="Hình vẽ lời giải khác của bài T11/360">
</figure>

Gọi $E$ và $F$ lần lượt là trung điểm của $AC$ và $BD$.

- Ta có $Z$ và $T$ cùng thuộc hai đường tròn $\left(E; \dfrac{1}{2}AC\right)$ và $\left(F; \dfrac{1}{2}BD\right)$. Suy ra

$$\frac{ZE}{ZF} = \frac{TE}{TF} = \frac{AC}{BD}. \qquad (1)$$

- Do các tứ giác $OABX$ và $ODCX$ nội tiếp nên

$$\widehat{XAC} = \widehat{XAO} = \widehat{XBO} = \widehat{XBD}; \qquad \widehat{XCA} = \widehat{XCO} = \widehat{XDO} = \widehat{XDB}.$$

Suy ra $\triangle XAC \sim \triangle XBD$ (g.g). Vì $XE$ và $XF$ lần lượt là trung tuyến của $\triangle XAC$ và $\triangle XBD$ ứng với cạnh $AC$ và $BD$ nên

$$\frac{XE}{XF} = \frac{AC}{BD}. \qquad (2)$$

Chứng minh tương tự cũng có

$$\frac{YE}{YF} = \frac{AC}{BD}. \qquad (3)$$

- Từ (1), (2) và (3) suy ra

$$\frac{XE}{XF} = \frac{YE}{YF} = \frac{ZE}{ZF} = \frac{TE}{TF} = \frac{AC}{BD} = k.$$

Vậy khi $AC = BD$ (hay $k = 1$) thì bốn điểm $X, Y, Z, T$ cùng nằm trên đường trung trực của đoạn thẳng $EF$; khi $AC \ne BD$ (hay $k \ne 1$) thì bốn điểm $X, Y, Z, T$ cùng nằm trên đường tròn Apollonius chia đoạn $EF$ theo tỉ số $k = \dfrac{AC}{BD}$. $\square$
