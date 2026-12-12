---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 36 & Bài 38)"
slug: 13-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 507
month: "09"
year: 2019
magazine_pages: "46"
pages: [50]
lang: vi
permalink: /thtt/507/13-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 505, T7.2019.

## Bài 36 *(Vô địch Mỹ, 1979)*

*Cho tam giác $ABC$ nội tiếp trong đường tròn $(O)$. $M$ là một điểm thuộc cung $\wideparen{BC}$ của đường tròn $(O)$ không chứa $A$. Gọi $D, E, H$ lần lượt là hình chiếu của $M$ trên các cạnh $BC, CA, AB$. Chứng minh rằng*

$$\frac{BC}{MD} = \frac{CA}{ME} + \frac{AB}{MH}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-16-du-lich-simson.svg' | relative_url }}" alt="Hình vẽ Bài 36 với đường thẳng Simson H, D, E">
<figcaption>Hình vẽ Bài 36 (Đường thẳng Simson).</figcaption>
</figure>

**Lời giải.** Ta có $\begin{cases} MD \perp BC \\ ME \perp AC \end{cases} \Rightarrow$ tứ giác $MDEC$ nội tiếp $\Rightarrow \widehat{EMC} = \widehat{EDC}$.

Ta có $\begin{cases} MH \perp AB \\ MD \perp BC \end{cases} \Rightarrow$ tứ giác $MHBD$ nội tiếp $\Rightarrow \widehat{HMB} = \widehat{HDB}$. Lại có tứ giác $ABMC$ nội tiếp, do đó $\widehat{MBH} = \widehat{MCA}$.

Ta có $\widehat{HMB} + \widehat{MBH} = \widehat{MCA} + \widehat{EMC} = 90^\circ \Rightarrow \widehat{EMC} = \widehat{HMB} \Rightarrow \widehat{HDB} = \widehat{EDC} \Rightarrow H, D, E$ thẳng hàng (Đường thẳng Simson).

Do các tứ giác $MHBD$ và $MDEC$ nội tiếp nên

$$\begin{cases} \widehat{MEH} = \widehat{MCB} \\ \widehat{MHE} = \widehat{MBC} \end{cases} \Rightarrow \triangle MEH \backsim \triangle MCB \text{ (g.g)}.$$

Kẻ $MI \perp HE \Rightarrow \dfrac{BC}{MD} = \dfrac{HE}{MI}$.

Lại có $\begin{cases} \widehat{MHD} = \widehat{MBC} = \widehat{MAC} \\ \widehat{MDH} = \widehat{MBH} = \widehat{MCA} \end{cases} \Rightarrow \triangle MHD \backsim \triangle MAC \text{ (g.g)} \Rightarrow \dfrac{AC}{ME} = \dfrac{HD}{MI}$.

Ta có $\widehat{MDE} + \widehat{MCA} = \widehat{MCA} + \widehat{MBA} = 180^\circ \Rightarrow \widehat{MDE} = \widehat{MBA}$. Mà $\widehat{MED} = \widehat{MCB} = \widehat{MAB}$

$$\Rightarrow \triangle MED \backsim \triangle MAB \text{ (g.g)} \Rightarrow \frac{AB}{MH} = \frac{ED}{MI}.$$

Từ đó $\dfrac{AC}{ME} + \dfrac{AB}{MH} = \dfrac{HD}{MI} + \dfrac{DE}{MI} = \dfrac{HE}{MI} = \dfrac{BC}{MD}$ (đpcm).

*Nhận xét.* Hoan nghênh các bạn ở Quảng Ngãi, Hà Nội, Nghệ An đã sớm gửi lời giải về Tòa soạn (đặc biệt bạn Đậu Công Nho, GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An đã đưa ra 4 cách giải đều đúng). — *Như Hoàng (Hà Nội)*

## Bài tập đề nghị *(Gửi lời giải trước ngày 31.10.2019)*

**Bài 38.** *Tìm hai chữ số tận cùng của số $2^{2016} + 2^{2017}$.*

*Khánh Hữu (Hà Nội)*
