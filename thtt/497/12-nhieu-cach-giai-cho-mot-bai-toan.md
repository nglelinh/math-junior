---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 18 & Bài toán 20)"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Đào Quốc Chung, Lê Mai & Phù Du"
issue: 497
month: "11"
year: 2018
magazine_pages: "44–45"
pages: [52, 53]
lang: vi
permalink: /thtt/497/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

**Bài toán 18.** *Cho đường tròn $(O; R)$ và dây cung $AB$ không đi qua $O$. Trên dây cung $AB$ lấy các điểm $M$ và $N$ sao cho $AM = MN = NB$. Các tia $OM, ON$ cắt đường tròn $(O)$ theo thứ tự tại $D$ và $E$. Chứng minh rằng $\text{sđ}\wideparen{AD} < \text{sđ}\wideparen{DE}$.*

**Phân tích tìm lời giải.** Để so sánh $\text{sđ}\wideparen{AD}$ và $\text{sđ}\wideparen{DE}$ ta nghĩ đến việc so sánh hai góc ở tâm chắn hai cung đó ($\widehat{AOD}$ và $\widehat{DOE}$). Do đó ta nghĩ cách tạo ra hai góc bằng $\widehat{AOD}$ và $\widehat{DOE}$ rồi đưa về so sánh hai góc trong một tam giác. Hơn nữa giả thiết bài toán cho nhiều trung điểm, nên rất tự nhiên ta nghĩ ngay đến tính chất đường trung bình của tam giác.

**Cách 1.** Vẽ $MI \parallel ON$ ($I$ thuộc $OA$). Theo tính chất đường trung bình của tam giác, ta có: $MI = \dfrac{1}{2}ON; \; OI = \dfrac{1}{2}OA$. Mặt khác, vì $M$ và $N$ nằm trong $(O; R)$; $A, B$ nằm trên $(O; R)$ nên $OA > ON \Rightarrow OI > MI$. Do đó $\widehat{IMO} > \widehat{MOI} \Rightarrow \widehat{DOE} > \widehat{DOA} \Rightarrow \text{sđ}\wideparen{DE} > \text{sđ}\wideparen{AD}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-21-bai18-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 18">
<figcaption>Hình vẽ Cách 1.</figcaption>
</figure>

**Cách 2.** Vẽ $MK \parallel OA$ ($K$ thuộc $ON$). Theo tính chất đường trung bình của tam giác, ta có: $OK = \dfrac{1}{2}ON; \; MK = \dfrac{1}{2}OA$. Mà $OA > ON \Rightarrow MK > OK \Rightarrow \widehat{MOK} > \widehat{OMK} \Rightarrow \widehat{DOE} > \widehat{DOA} \Rightarrow \text{sđ}\wideparen{DE} > \text{sđ}\wideparen{DA}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-22-bai18-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 18">
<figcaption>Hình vẽ Cách 2.</figcaption>
</figure>

**Cách 3.** Gọi $Q$ là điểm đối xứng với $N$ qua $O$. Theo tính chất đường trung bình của tam giác ta có $MO \parallel AQ \Rightarrow \widehat{AQO} = \widehat{DOE}; \; \widehat{QAO} = \widehat{AOD}$. Vì $ON < OA$ mà $OQ = ON \Rightarrow OQ < OA \Rightarrow \widehat{AQO} > \widehat{QAO} \Rightarrow \widehat{DOE} > \widehat{AOD} \Rightarrow \text{sđ}\wideparen{DE} > \text{sđ}\wideparen{DA}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-23-bai18-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 18">
<figcaption>Hình vẽ Cách 3.</figcaption>
</figure>

**Cách 4.** Vẽ đường kính $AC$ của $(O; R)$. Suy ra $MO$ là đường trung bình của tam giác $ANC \Rightarrow OM \parallel NC \Rightarrow \widehat{NCA} = \widehat{AOD}$ và $\widehat{ONC} = \widehat{DOE}$. Mà $ON < OC \Rightarrow \widehat{NCA} < \widehat{ONC} \Rightarrow \widehat{AOD} < \widehat{DOE} \Rightarrow \text{sđ}\wideparen{AD} < \text{sđ}\wideparen{DE}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-24-bai18-c4.svg' | relative_url }}" alt="Hình vẽ Cách 4 Bài toán 18">
<figcaption>Hình vẽ Cách 4.</figcaption>
</figure>

**Cách 5.** Gọi $P$ là điểm đối xứng với $O$ qua $M$ thì tứ giác $APNO$ là hình bình hành $\Rightarrow O, M, D, P$ thẳng hàng, $AP \parallel ON$ và $AP = ON$. Vì $ON < OA$ nên $AP < OA \Rightarrow \widehat{AOD} < \widehat{APO} \Rightarrow \widehat{AOD} < \widehat{DOE} \Rightarrow \text{sđ}\wideparen{AD} < \text{sđ}\wideparen{DE}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-25-bai18-c5.svg' | relative_url }}" alt="Hình vẽ Cách 5 Bài toán 18">
<figcaption>Hình vẽ Cách 5.</figcaption>
</figure>

**Cách 6.** Gọi $J$ là giao điểm của $DE$ và $OA$. Vì $\triangle OAM = \triangle OBN$ (c.g.c) $\Rightarrow OM = ON \Rightarrow \triangle MNO$ cân tại $O$. Mà $\triangle ODE$ cân tại $O \Rightarrow \widehat{OMN} = \widehat{ODE} \Rightarrow MN \parallel DE$. Theo định lí Thales ta có: $\dfrac{AM}{DJ} = \dfrac{MN}{DE} \left(= \dfrac{OM}{OD}\right) \Rightarrow DJ = DE$. Ta lại có $\triangle ADO$ cân tại $O$ nên $\widehat{OAD}$ là góc nhọn $\Rightarrow \widehat{JAD}$ là góc tù $\Rightarrow DJ > DA \Rightarrow DE > AD \Rightarrow \text{sđ}\wideparen{DE} > \text{sđ}\wideparen{DA}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-26-bai18-c6.svg' | relative_url }}" alt="Hình vẽ Cách 6 Bài toán 18">
<figcaption>Hình vẽ Cách 6.</figcaption>
</figure>

*(Đào Quốc Chung — GV THCS Diễn Hải, Diễn Châu, Nghệ An)*

**Cách 7** *(Phùng Chí Tự — GV THPT Anhxtanh, Hà Nội)*. Ta có tam giác $OAB$ cân ở $O$ (vì $OA = OB$) $\Rightarrow \widehat{OAB} = \widehat{OBA}$. Lại có $AM = BN$ (gt); $OA = OB \Rightarrow \triangle OMA = \triangle ONB$ (c.g.c) $\Rightarrow \widehat{AOM} = \widehat{BON}$ và $OM = ON$. Hai góc $\widehat{AOM}$ và $\widehat{BON}$ phải cùng nhọn vì nếu chúng là góc vuông hoặc tù thì $\widehat{AOM} + \widehat{BON} \ge 180^\circ \Rightarrow$ vô lý (vì dây cung $AB$ không đi qua $O$).
- Nếu $\widehat{MON} \ge 90^\circ$ thì $\widehat{MON} > \widehat{AOM} \Rightarrow \widehat{DOE} > \widehat{AOD} \Rightarrow \text{sđ}\wideparen{AD} < \text{sđ}\wideparen{DE}$.
- Nếu $\widehat{MON} < 90^\circ$, xét $S_{AOM} = \dfrac{1}{2}OA\cdot OM\cdot\sin\widehat{AOM}$ và $S_{MON} = \dfrac{1}{2}ON\cdot OM\cdot\sin\widehat{NOM}$. Mà $S_{AOM} = S_{MON}$ nên $OA\sin\widehat{AOM} = ON\sin\widehat{NOM} \Rightarrow \sin\widehat{AOM} < \sin\widehat{NOM}$ (vì $ON < OA$) $\Rightarrow \widehat{NOM} > \widehat{AOM} \Rightarrow \widehat{DOE} > \widehat{AOD} \Rightarrow \text{sđ}\wideparen{AD} < \text{sđ}\wideparen{DE}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-27-bai18-c7.svg' | relative_url }}" alt="Hình vẽ Cách 7 Bài toán 18">
<figcaption>Hình vẽ Cách 7.</figcaption>
</figure>

*(Lê Mai — Hà Nội)*

## Bài toán đề nghị

**Bài toán 20.** *Cho các số dương $a, b, c$. Chứng minh bất đẳng thức:*

$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge a + b + c.$$

*(Phù Du — GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)*
