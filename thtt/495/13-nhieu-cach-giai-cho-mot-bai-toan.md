---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 16 & Bài toán 18)"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Đậu Công Nho, Đỗ Trọng Hiển, Lê Mai & Đào Quốc Chung"
issue: 495
month: "09"
year: 2018
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/495/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 16

**Bài toán 16.** *Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M, N$ lần lượt là trung điểm của $AB, AC$. Kẻ $NH \perp CM$ tại $H$. Chứng minh rằng tam giác $ABH$ cân.*

### Định hướng 1: Vận dụng phương pháp chứng minh hai tam giác bằng nhau

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-25-nhieu-cach-giai-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 giải Bài toán 16">
<figcaption>Hình vẽ Cách 1.</figcaption>
</figure>

**Cách 1.** Từ giả thiết suy ra $AM = AN = NC$. Kẻ $AK \perp CM$, khi đó $\triangle AKM = \triangle CHN$ (cạnh huyền – góc nhọn) $\Rightarrow AK = HC$. Lại có $NH \parallel AK$ và $AN = NC \Rightarrow KH = HC \Rightarrow AK = KH \Rightarrow \triangle AKH$ vuông cân tại $K \Rightarrow \widehat{KHA} = 45^\circ \Rightarrow \widehat{AHC} = 135^\circ$.

Ta có $\triangle BKA = \triangle AHC$ (c.g.c) $\Rightarrow \widehat{BKA} = \widehat{AHC} = 135^\circ \Rightarrow \widehat{BKH} = 135^\circ \Rightarrow \triangle BKA = \triangle BKH$ (c.g.c) $\Rightarrow BA = BH$. Vậy $\triangle ABH$ cân tại $B$.

### Định hướng 2: Vận dụng tính chất đường trung tuyến ứng với cạnh huyền trong tam giác vuông

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-26-nhieu-cach-giai-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 giải Bài toán 16">
<figcaption>Hình vẽ Cách 2.</figcaption>
</figure>

**Cách 2.** Dựng hình vuông $ABDC$. Ta có $\triangle AMC = \triangle CND$ (c.g.c) $\Rightarrow \widehat{ACM} = \widehat{CDN}$. Lại có $\widehat{DNC} + \widehat{CDN} = 90^\circ \Rightarrow \widehat{DNC} + \widehat{ACM} = 90^\circ \Rightarrow CM \perp DN$. Mặt khác $NH \perp CM$ suy ra $N, H, D$ thẳng hàng. Gọi $I$ là giao điểm của $CM$ và $BD$ thì $\triangle AMC = \triangle BMI$ (g.c.g) $\Rightarrow BI = AC \Rightarrow BI = BD$. Tam giác $DHI$ vuông tại $H$ có $HB$ là đường trung tuyến ứng với cạnh huyền $DI$, nên $HB = \dfrac{1}{2}DI$ hay $HB = AB$. Vậy $\triangle ABH$ cân tại $B$.

### Định hướng 3: Dựng hình vuông $ABDC$, chứng minh $BH$ bằng cạnh của hình vuông

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-27-nhieu-cach-giai-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 giải Bài toán 16">
<figcaption>Hình vẽ Cách 3.</figcaption>
</figure>

**Cách 3.** Dựng hình vuông $ABDC$. Tương tự Cách 2 ta có $N, H, D$ thẳng hàng. Gọi $K$ là trung điểm của $CD$, $I$ là giao điểm của $BK$ và $DN$. Tứ giác $BKCM$ là hình bình hành, suy ra $BK \parallel MC \Rightarrow BK \perp HD$. Lại do $KD = KC \Rightarrow HI = ID$. Tam giác $BDH$ có $BI$ vừa là đường cao vừa là trung tuyến nên $\triangle BDH$ cân tại $B \Rightarrow BH = BD \Rightarrow BH = BA$. Do đó tam giác $ABH$ cân tại $B$.

*Đậu Công Nho (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)*

### Cách 4: Phương pháp tọa độ *(Đỗ Trọng Hiển, GV THPT Lương Thế Vinh, TX. Điện Bàn, Quảng Nam)*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-28-nhieu-cach-giai-c4.svg' | relative_url }}" alt="Hình vẽ Cách 4 giải Bài toán 16 bằng hệ trục tọa độ">
<figcaption>Hình vẽ Cách 4.</figcaption>
</figure>

Vì tam giác $ABC$ vuông cân tại $A$, ta chọn hệ trục tọa độ $A(0; 0)$, $B(0; a)$, $C(a; 0)$ với $a > 0$. Khi đó $M\!\left(0; \dfrac{a}{2}\right)$ và $N\!\left(\dfrac{a}{2}; 0\right)$.

Ta có $\overrightarrow{MC} = \left(a; -\dfrac{a}{2}\right) \Rightarrow \vec{n} = \left(\dfrac{1}{2}; 1\right)$ là vectơ pháp tuyến của $MC$. Phương trình tổng quát của $MC$: $x + 2y - a = 0$.

Vì $NH \perp MC$ nên phương trình tổng quát của $NH$: $2x - y - a = 0$.

Tọa độ điểm $H$ là nghiệm của hệ $\begin{cases} x + 2y - a = 0 \\ 2x - y - a = 0 \end{cases} \Leftrightarrow H\!\left(\dfrac{3a}{5}; \dfrac{a}{5}\right)$.

Từ đó $BH = \sqrt{\left(\dfrac{3a}{5} - 0\right)^2 + \left(\dfrac{a}{5} - a\right)^2} = \sqrt{\dfrac{9a^2}{25} + \dfrac{16a^2}{25}} = a$. Vậy $AB = BH = a$, suy ra $\triangle ABH$ cân tại $B$.

*Lê Mai (Hà Nội)*

## Bài toán đề nghị kỳ này

**Bài toán 18.** *Cho đường tròn tâm $O$ và dây cung $AB$ không đi qua $O$. Trên dây cung $AB$ lấy các điểm $M, N$ sao cho $AM = MN = NB$. Các tia $OM, ON$ cắt đường tròn $(O)$ theo thứ tự tại $D$ và $E$. Chứng minh rằng $\text{sđ}\wideparen{AD} < \text{sđ}\wideparen{DE}$.*

*(Mời các bạn gửi lời giải Bài toán 18 về Tòa soạn Tạp chí TH&TT trước ngày 31.10.2018).*

*Đào Quốc Chung (GV THCS Diễn Hải, Diễn Châu, Nghệ An)*
