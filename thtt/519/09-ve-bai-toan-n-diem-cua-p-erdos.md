---
layout: thtt_article
title: "Về bài toán n điểm của P. Erdős"
slug: "09-ve-bai-toan-n-diem-cua-p-erdos"
section: "Bạn có biết"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 519
month: 9
year: 2020
magazine_pages: "40–41, 44"
pages: "40–41, 44"
lang: vi
permalink: /thtt/519/09-ve-bai-toan-n-diem-cua-p-erdos/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết">
</figure>

Năm 1983, nhà toán học Paul Erdős đặt ra bài toán sau: *Với những giá trị nào của $n$ thì tồn tại tập hợp $n$ điểm trên mặt phẳng thỏa mãn đồng thời bốn điều kiện:*
- a) Không có ba điểm nào thẳng hàng.
- b) Không có bốn điểm nào cùng nằm trên một đường tròn.
- c) Xác định đúng $n - 1$ khoảng cách đôi một khác nhau.
- d) Có thể đánh số $n - 1$ khoảng cách đó từ $1$ đến $n - 1$ sao cho khoảng cách thứ $i$ xuất hiện đúng $i$ lần ($1 \le i \le n - 1$).

Một cấu hình như vậy được gọi là **hệ $n$ điểm được sắp hoàn chỉnh**.

### Các trường hợp nhỏ ($n = 1, 2, 3, 4, 5, 6$)

- Với $n = 1, 2$: hiển nhiên tồn tại.
- Với $n = 3$: ba đỉnh của một tam giác cân (không đều) $ABC$ với $AB = AC \neq BC$ tạo thành hệ $3$ điểm được sắp hoàn chỉnh.
- Với $n = 4$: xét Hình 1 gồm tam giác đều $P_1P_2P_4$ nằm trong tam giác cân (không đều) $P_3P_1P_2$ ($P_3P_1 = P_3P_2 \neq P_1P_2$). Khi đó có $3$ khoảng cách xuất hiện $3, 2, 1$ lần.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-09-erdos-4pts.svg' | relative_url }}" alt="Hệ 4 điểm được sắp hoàn chỉnh (Hình 1)">
  <figcaption>Hình 1 — Hệ $4$ điểm được sắp hoàn chỉnh.</figcaption>
</figure>

- Với $n = 5$: xét Hình 2, trong đó $\triangle ABC$ đều, $AD \perp BC$, $CE \perp AB$, đồng thời $AD = AB$ và $CE = CD$. Cấu hình $5$ điểm $A, B, C, D, E$ là hệ $5$ điểm được sắp hoàn chỉnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-09-erdos-5pts.svg' | relative_url }}" alt="Hệ 5 điểm được sắp hoàn chỉnh (Hình 2)">
  <figcaption>Hình 2 — Hệ $5$ điểm được sắp hoàn chỉnh.</figcaption>
</figure>

- Với $n = 6$: xét Hình 3, trong đó $\triangle ABD$ và $\triangle BCD$ đều, $DE \perp AD$, $BF \perp AD$, và $AE = CF = AC$. Đây là hệ $6$ điểm được sắp hoàn chỉnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-09-erdos-6pts.svg' | relative_url }}" alt="Hệ 6 điểm được sắp hoàn chỉnh (Hình 3)">
  <figcaption>Hình 3 — Hệ $6$ điểm được sắp hoàn chỉnh.</figcaption>
</figure>

### Trường hợp $n = 7$ (Andy Liu, 1985)

P. Erdős từng băn khoăn liệu hệ $7$ điểm có tồn tại hay không. Năm 1985, Andy Liu đã dựng được hệ $7$ điểm như Hình 4: $\triangle AFG$ và $\triangle EFG$ là các tam giác đều; $BG \perp AG$, $DE \perp EG$ với $AB = DG = 2BG$; cuối cùng $\triangle CDG$ cũng là tam giác đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-09-erdos-7pts.svg' | relative_url }}" alt="Hệ 7 điểm của Andy Liu (Hình 4)">
  <figcaption>Hình 4 — Hệ $7$ điểm được sắp hoàn chỉnh của Andy Liu (1985).</figcaption>
</figure>

Ta kiểm tra các điều kiện:
- Tính chất (a) và (b) (không có $3$ điểm thẳng hàng, không có $4$ điểm đồng viên): chẳng hạn xét tứ giác lồi $ACDF$, có $\widehat{AFD} = 120^\circ - \widehat{DFE}$ và $\widehat{ACD} = 60^\circ + \widehat{ACG}$. Nếu $\widehat{DFE} = \widehat{ACG}$ thì $\triangle DFE \sim \triangle ACG$ (do $\widehat{DEF} = 150^\circ = \widehat{AGC}$), nhưng $\dfrac{AG}{GC} = \dfrac{\sqrt{3}}{2} \neq \dfrac{1}{2} = \dfrac{DE}{EF}$, suy ra $\widehat{AFD} + \widehat{ACD} \neq 180^\circ$.
- Tính chất (c) và (d): $21$ đoạn thẳng chia thành $6$ lớp khoảng cách theo thứ tự số lần xuất hiện từ $1$ đến $6$:
  1. $AE$ ($1$ lần);
  2. $BG = DE$ ($2$ lần — từ cách dựng);
  3. $AC = AD = CF$ ($3$ lần — do $AG$ phân giác $\widehat{CGD}$ và $CG$ phân giác $\widehat{AGF}$);
  4. $AB = CD = CG = DG$ ($4$ lần);
  5. $BD = BE = BF = CE = DF$ ($5$ lần — từ $\triangle FGB = \triangle FED$ (c.g.c) suy ra $FB = FD$ và $\widehat{BFD} = 60^\circ$ nên $\triangle BDF$ đều; lại có $BG$ phân giác $\widehat{EGF}$ nên $BF = BE$ và $BCEF$ là hình bình hành nên $BF = CE$);
  6. $AF = AG = BC = EF = EG = FG$ ($6$ lần — do $ABCG$ là hình bình hành nên $BC = AG$).

Kiểm tra tính đôi một khác nhau: $DE < EG < DG < DF < AE < AD$ (suy ra trực tiếp từ $\triangle DEG$ và $\triangle ADE$). Vậy cấu hình $7$ điểm thỏa mãn trọn vẹn.

### Trường hợp $n = 8$ (I. Palásti, 1989) và bài toán mở

Năm 1989, nhà toán học Hungary Ilona Palásti đã chỉ ra một hệ $8$ điểm được sắp hoàn chỉnh nằm trên lưới tam giác đều cạnh $1$, với tọa độ Descartes (Hình 5):
$$P_1(0; 1),\quad P_2(\sqrt{3}; 1),\quad P_3(2\sqrt{3}; 0),\quad P_4\!\left(\frac{5\sqrt{3}}{2}; \frac{5}{2}\right),$$
$$P_5\!\left(\frac{3\sqrt{3}}{2}; \frac{9}{2}\right),\quad P_6\!\left(\frac{\sqrt{3}}{2}; \frac{7}{2}\right),\quad P_7\!\left(\frac{3\sqrt{3}}{2}; \frac{7}{2}\right),\quad P_8(\sqrt{3}; 2).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-09-erdos-8pts.svg' | relative_url }}" alt="Hệ 8 điểm của I. Palásti trên lưới tam giác đều (Hình 5)">
  <figcaption>Hình 5 — Hệ $8$ điểm được sắp hoàn chỉnh của I. Palásti (1989).</figcaption>
</figure>

Tính trực tiếp các khoảng cách bằng định lý Pythagore, $28$ đoạn thẳng phân thành $7$ lớp khoảng cách khác nhau:
- **7 lần ($\sqrt{13}$):** $P_1P_3 = P_1P_7 = P_2P_4 = P_2P_6 = P_2P_7 = P_3P_7 = P_4P_6 = \sqrt{13}$.
- **6 lần ($\sqrt{7}$):** $P_1P_6 = P_3P_4 = P_3P_8 = P_4P_5 = P_4P_8 = P_5P_8 = \sqrt{7}$.
- **5 lần ($2$):** $P_1P_2 = P_1P_8 = P_2P_8 = P_4P_7 = P_5P_6 = 2$.
- **4 lần ($\sqrt{3}$):** $P_2P_3 = P_6P_7 = P_6P_8 = P_7P_8 = \sqrt{3}$.
- **3 lần ($\sqrt{21}$):** $P_1P_4 = P_2P_5 = P_3P_5 = \sqrt{21}$.
- **2 lần ($\sqrt{19}$):** $P_1P_5 = P_3P_6 = \sqrt{19}$.
- **1 lần ($1$):** $P_5P_7 = 1$.

Năm 2016, Amir Jafari và Amin Najafi Amin (Iran) đã công bố phân loại đầy đủ mọi nghiệm cho $2 \le n \le 8$. Với $n \ge 9$, sự tồn tại của hệ $n$ điểm được sắp hoàn chỉnh (cũng như phiên bản trong không gian) vẫn là bài toán mở.
