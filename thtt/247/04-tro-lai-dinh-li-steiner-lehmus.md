---
layout: thtt_article
title: "Trở lại định lí Steiner-Lehmus"
slug: "04-tro-lai-dinh-li-steiner-lehmus"
section: "Diễn đàn dạy và học toán"
author: "Ngô Văn Thái (Thái Bình)"
issue: 247
month: "01"
year: 1998
magazine_pages: "12"
pages: "12"
lang: vi
permalink: /thtt/247/04-tro-lai-dinh-li-steiner-lehmus/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Định lí **Steiner-Lehmus**: *"Tam giác có hai đường phân giác trong bằng nhau là tam giác cân."* Đây là một điều kiện để nhận biết một tam giác là tam giác cân nhưng tại sao lại không có mặt trong chương trình hình học lớp 7 (có thể dưới dạng bài tập)? Qua nghiên cứu bài giới thiệu về định lí Steiner-Lehmus của tác giả Lê Trường Tùng đăng trên báo *Toán học và Tuổi trẻ* số 1 năm 1987, tôi thấy các cách chứng minh định lí rất đơn giản và gọn, nhưng đều phải sử dụng đến kiến thức về tứ giác hoặc kiến thức về đường tròn. Trong bài viết này tôi xin giới thiệu thêm 2 cách chứng minh khác, tuy rằng các chứng minh đó chưa phải là gọn nhất nhưng nó có thể sử dụng kiến thức lớp 7 (cách 1), lớp 8 (cách 2) để chứng minh.

## Cách chứng minh thứ nhất

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Cách chứng minh thứ nhất định lí Steiner-Lehmus">
  <figcaption>Hình 1</figcaption>
</figure>

Tam giác $ABC$ có 2 đường phân giác trong $BM$ và $CN$ bằng nhau. Giả sử $\widehat{B} > \widehat{C}$, do đó $AC > AB$. Dựng $\triangle A_1BC_1$ và $\triangle A_2BC$ bằng $\triangle ABC$ sao cho $A_1B = A_2B = AC;\ BC_1 = BC;\ \widehat{A_1BC_1} = \widehat{A_2BC} = \widehat{C}$ (hình 1).

Phân giác $BN_1$ của $\widehat{A_1BC_1}$ và phân giác $BN_2$ của $\widehat{A_2BC}$ bằng $CN$. Điểm $N_1, N_2$ nằm cùng phía so với $AC$. Theo cách dựng thì $BM$ là phân giác $\widehat{N_1BN_2}$. Hiển nhiên $BM < BN_1 = BN_2 = CN$, điều này mâu thuẫn giả thiết.

Vậy $\triangle ABC$ cân.

## Cách chứng minh thứ hai

Giả sử $\widehat{B} > \widehat{C}$, hạ đường cao $BH$ *(bản in gốc ghi nhầm là $BI$)*.

- **Nếu $\widehat{A} > \widehat{C}$** thì $\widehat{ABH} < \widehat{HBC}$, dựng $\triangle A_1BC = \triangle ABC$ ($A_1B = AC,\ \widehat{A_1BC} = \widehat{C}$) (hình 2). Phân giác $BN'$ của $\widehat{A_1BC}$ bằng $CN$. Hiển nhiên $BM < BK < BN' = CN$. Mâu thuẫn với giả thiết.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp góc A lớn hơn góc C">
  <figcaption>Hình 2</figcaption>
</figure>

- **Nếu $\widehat{A} < \widehat{C}$** suy ra $\widehat{ABH} > \widehat{HBC}$, vì $\widehat{B} > \widehat{C}$ suy ra $\dfrac{\widehat{B}}{2} > \dfrac{\widehat{C}}{2}$ do đó $\widehat{ANC} > \widehat{AMB}$. Dựng $\triangle ABM'$ có $\widehat{ABM'} = \dfrac{\widehat{C}}{2}$ (hình 3) nên $\triangle ANC \sim \triangle ABM'$, nhưng vì $AC > AB$ suy ra $CN > BM' > BM$; điều này mâu thuẫn giả thiết.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Trường hợp góc A nhỏ hơn góc C">
  <figcaption>Hình 3</figcaption>
</figure>

- **Nếu $\widehat{A} = \widehat{C}$** chứng minh tương tự như trên ta cũng rút ra được $CN > BM$, mâu thuẫn giả thiết.

Vậy $\triangle ABC$ là tam giác cân, trường hợp $\widehat{A} = \widehat{C}$ thì $\triangle ABC$ đều.
