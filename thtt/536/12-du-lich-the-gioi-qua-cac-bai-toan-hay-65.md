---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 65 & Đề bài toán 67"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-65"
section: "Du lịch thế giới qua các bài toán hay"
author: "Trần Văn Quân – Trần Thị Thanh Thư – Như Hoàng – Khánh Hữu"
issue: 536
month: 2
year: 2022
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/536/12-du-lich-the-gioi-qua-cac-bai-toan-hay-65/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay — Số 536">
</figure>

## Bài toán 65 (Vô địch Toán Quốc gia Hungary, 1997)

*Gọi $AB$ và $CD$ là hai dây cung không cắt nhau của một đường tròn, cho $K$ là điểm nằm trên dây $CD$. Chỉ bằng thước và compa, hãy dựng một điểm $P$ trên đường tròn sao cho $K$ là trung điểm của phần đoạn thẳng nằm trong tam giác $ABP$ của dây $CD$.*

### Lời giải

**Cách 1** *(theo bạn Trần Văn Quân, 12 Toán, THPT chuyên Hưng Yên, Hưng Yên).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-12-1.svg' | relative_url }}" alt="Hình minh họa Cách 1 Bài toán 65">
  <figcaption>Hình 1 — Cách 1: dựng đường tròn $(O'; O'A)$ cắt $CD$ tại $I$.</figcaption>
</figure>

Lấy $A', B'$ lần lượt đối xứng với $A, B$ qua $K$. Vẽ phân giác $Ax$ của góc $\widehat{B'AO}$. Gọi $O'$ là giao điểm đường trung trực của đoạn $AB'$ với $AB''$ (trong đó $B''$ đối xứng với $B$ qua $Ax$).

Dựng đường tròn tâm $O'$ bán kính $O'A$. Đường tròn này cắt $CD$ tại $I$ ($I$ nằm trong đường tròn $(O)$). Khi đó $AI$ sẽ cắt đường tròn $(O)$ tại điểm $P$ cần tìm.

Thật vậy, do $Ax$ là phân giác của $\widehat{B'AO}$ và $B, B''$ đối xứng với nhau qua $Ax$ nên $\widehat{O'AB'} = \widehat{OAB}$. Do đó hai tam giác cân $AO'B'$ và $AOB$ có hai góc ở đỉnh bằng nhau: $\widehat{AO'B'} = \widehat{AOB}$.

Ta có:

$$\widehat{AIB'} = \frac{1}{2}\operatorname{sđ}\wideparen{AmB'} = \frac{1}{2}\left(360^\circ - \operatorname{sđ}\wideparen{AnB'}\right) = 180^\circ - \frac{1}{2}\widehat{AO'B'} \implies \widehat{AO'B'} + 2\widehat{AIB'} = 180^\circ.$$

Mặt khác, $\widehat{AO'B'} = \widehat{AOB} = 2\widehat{APB}$. Do đó:

$$2\widehat{APB} + 2\widehat{AIB'} = 180^\circ \iff \widehat{APB} + \widehat{AIB'} = 180^\circ \implies \widehat{APB} = \widehat{B'IP} \implies B'I \parallel PB.$$

Gọi $J$ là giao điểm của $BP$ và $CD$, ta có $\dfrac{KI}{KJ} = \dfrac{KB'}{KB} = 1 \iff KI = KJ$.

**Cách 2** *(của bạn Trần Thị Thanh Thư, 11T1, THPT chuyên Quốc học Huế, Thừa Thiên Huế).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-12-2.svg' | relative_url }}" alt="Hình minh họa Cách 2 Bài toán 65">
  <figcaption>Hình 2 — Cách 2: phân tích bằng phép đối xứng tâm $K$ và cung chứa góc $\alpha$.</figcaption>
</figure>

*Phân tích.* Giả sử điểm $P$ đã dựng được. Gọi $E = PA \cap CD$, $F = PB \cap CD$, $A' = \text{Đ}_K(A)$, suy ra $AEA'F$ là hình bình hành. Ta có:

$$\widehat{A'FB} = \widehat{A'FD} + \widehat{DFB} = \widehat{PEF} + \widehat{EFB} = 180^\circ - \widehat{APB} = 180^\circ - \widehat{ADB} = \alpha \quad \text{(không đổi)}.$$

Do đó $F$ là giao điểm của đoạn $CD$ và cung chứa góc $\alpha$ dựng trên đoạn $A'B$. Từ đó ta tìm được điểm $P$. *(Phần cách dựng, chứng minh và biện luận dành cho bạn đọc).*

*Nhận xét (Như Hoàng):* Chỉ có hai bạn Quân và Thanh Thư tham gia giải bài này và cách giải của hai bạn khác với đáp án của kỳ thi. Xin hoan nghênh hai bạn.

---

## Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/3/2022.*

**Bài toán 67.** *Tìm tất cả các cặp số nguyên dương $m, n$ sao cho $\dfrac{n^3 + 1}{mn - 1}$ là số nguyên.*

*Khánh Hữu (Hà Nội).*
