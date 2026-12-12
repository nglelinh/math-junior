---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Bài toán 33"
slug: 11-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-33
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Quang Nam & Lê Mai"
issue: 512
month: "02"
year: 2020
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/512/11-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-33/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/512/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 33.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $D$, $AB = 2a, AD = DC = a, SA = a\sqrt{2}, SA \perp (ABCD)$. Tính côsin của góc giữa hai mặt phẳng $(SBC)$ và $(SCD)$.*

### Cách 1

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-17-bt33-c1.svg' | relative_url }}" alt="Hình chóp S.ABCD mở rộng điểm M = BC giao AD">
<figcaption>Hình 1. Cách 1 – Dựng góc KHD.</figcaption>
</figure>

Gọi $M = BC \cap AD$. Khi đó $\widehat{((SBC), (SCD))} = \widehat{((SCM), (SCD))}$. Chứng minh được $\triangle SCB$ vuông tại $C$. Gọi $H$ là hình chiếu của $D$ lên $SC$, kẻ $HK \parallel MC$ ($K \in SM$). Ta có $\widehat{((SCM), (SCD))} = \widehat{KHD} = \alpha$.

Xét $\triangle SCD$ vuông tại $D$, ta có:

$$\frac{1}{DH^2} = \frac{1}{DC^2} + \frac{1}{DS^2} = \frac{1}{a^2} + \frac{1}{3a^2} = \frac{4}{3a^2} \Rightarrow DH = \frac{a\sqrt{3}}{2}, \qquad HC = \frac{DC^2}{SC} = \frac{a}{2}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-18-bt33-c1-sam.svg' | relative_url }}" alt="Tam giác vuông SAM với các điểm D, J, K">
<figcaption>Hình 2. Thiết diện tam giác vuông SAM.</figcaption>
</figure>

Do $HK \parallel MC$ mà $\dfrac{SH}{SC} = \dfrac{3}{4}$ nên $HK = \dfrac{3}{4}MC = \dfrac{3}{4}a\sqrt{2}$; $KM = \dfrac{1}{4}SM = \dfrac{a\sqrt{6}}{4}$. $J$ là trung điểm của $SM$ thì $K$ là trung điểm của $JM$. Suy ra $KD = KM = \dfrac{a\sqrt{6}}{4}$. Áp dụng định lí côsin cho $\triangle KDH$, ta được:

$$\cos\alpha = \frac{HD^2 + HK^2 - KD^2}{2HK \cdot HD} = \frac{\sqrt{6}}{3}.$$

### Cách 2

*Nhận xét.* Cho ba mặt phẳng $(P), (Q), (R)$ thỏa mãn $(P) \cap (Q) \cap (R) = \Delta, (P) \perp (Q)$. Gọi $\alpha, \beta$ lần lượt là góc tạo bởi các mặt phẳng $(P)$ và $(R)$, $(Q)$ và $(R)$. Khi đó $\alpha + \beta = 90^\circ$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-19-bt33-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 dùng nhận xét hai mặt phẳng vuông góc">
<figcaption>Hình 3. Cách 2.</figcaption>
</figure>

Gọi $K$ là hình chiếu vuông góc của $D$ trên $AC$ thì $K$ là trung điểm của $AC$ và $DK \perp (SAC)$, kẻ $DH \perp SC$ thì góc giữa $(SCD)$ và $(SAC)$ là $\widehat{DHK}$. Ta có $(SAC) \perp (SBM)$, áp dụng nhận xét trên ta được:

$$\cos\widehat{((SCD), (SBC))} = \sin\widehat{DHK} = \frac{DK}{DH} = \frac{\dfrac{a\sqrt{2}}{2}}{\dfrac{a\sqrt{3}}{2}} = \frac{\sqrt{6}}{3}.$$

### Cách 3 (Dựa vào định nghĩa góc giữa hai mặt phẳng)

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-20-bt33-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 dựng AH vuông góc (SBC) và AK vuông góc (SDC)">
<figcaption>Hình 4. Cách 3.</figcaption>
</figure>

Dễ dàng có $BC \perp (SAC)$. Do $\triangle SAC$ vuông cân tại $A$ nên gọi $H$ là trung điểm $SC$ thì $AH \perp SC$ và $AH = \dfrac{1}{2}SC = a \Rightarrow AH \perp (SBC)$. Dựng $AK \perp SD$ thì $AK \perp (SDC)$ và $AK = \dfrac{a\sqrt{6}}{3}$. $\triangle AHK$ vuông tại $K$ nên:

$$\cos\widehat{((SBC), (SCD))} = \cos\widehat{(AH, AK)} = \cos\widehat{KAH} = \frac{AK}{AH} = \frac{\sqrt{6}}{3}$$

*(bản in ghi nhầm $AH/AK$)*.

### Cách 4 (Sử dụng phương pháp tọa độ)

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-21-bt33-c4.svg' | relative_url }}" alt="Hệ trục tọa độ Oxyz gắn với hình chóp S.ABCD">
<figcaption>Hình 5. Cách 4 – Gắn hệ trục tọa độ.</figcaption>
</figure>

Chọn hệ trục tọa độ như hình vẽ: $A(0; 0; 0)$, $D(a; 0; 0)$, $B(0; 2a; 0)$, $E(0; a; 0)$, $C(a; a; 0)$, $S(0; 0; a\sqrt{2})$.

Ta có $\overrightarrow{SC} = (a; a; -a\sqrt{2})$, $\overrightarrow{SB} = (0; 2a; -a\sqrt{2})$, $\overrightarrow{SD} = (a; 0; -a\sqrt{2})$.
- Vector pháp tuyến của mặt phẳng $(SBC)$ là $\overrightarrow{n}_1 = -a^2\sqrt{2}(1; 1; \sqrt{2})$.
- Vector pháp tuyến của mặt phẳng $(SCD)$ là $\overrightarrow{n}_2 = -a^2(\sqrt{2}; 0; 1)$.

Gọi $\varphi$ là góc giữa $(SBC)$ và $(SCD)$ thì:

$$\cos\varphi = \frac{|\overrightarrow{n}_1 \cdot \overrightarrow{n}_2|}{|\overrightarrow{n}_1| \cdot |\overrightarrow{n}_2|} = \frac{\sqrt{6}}{3}.$$

### Cách 5 (Sử dụng công thức diện tích hình chiếu)

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-22-bt33-c5.svg' | relative_url }}" alt="Hình vẽ Cách 5 dùng diện tích hình chiếu tam giác SHC">
<figcaption>Hình 6. Cách 5.</figcaption>
</figure>

Gọi $M = AD \cap CB$, $I, J$ lần lượt là trung điểm của $SM$ và $MC$. Từ $\begin{cases} (SAC) \perp (SMB) \\ (DIJ) \parallel (SAC) \end{cases} \Rightarrow (DIJ) \perp (SMB)$. Gọi $H$ là hình chiếu vuông góc của $D$ trên $IJ$ thì $H$ là trung điểm của $IJ$ (vì $ID = DJ = \dfrac{a\sqrt{2}}{2}$) và $H$ là hình chiếu vuông góc của $D$ trên $(SMC)$. Ta có:

$$S_{\triangle SDC} = \frac{1}{2} SD \cdot DC = \frac{a^2\sqrt{3}}{2}, \qquad S_{\triangle SMC} = \frac{1}{2} SC \cdot MC = a^2\sqrt{2}, \qquad S_{\triangle SHC} = \frac{1}{2} S_{\triangle SMC} = \frac{a^2\sqrt{2}}{2}.$$

Áp dụng công thức diện tích hình chiếu ta có:

$$\cos\varphi = \frac{S_{\triangle SHC}}{S_{\triangle SDC}} = \frac{\sqrt{6}}{3}.$$

*(Nguyễn Quang Nam – GV THPT Quỳ Hợp, Nghệ An; Nhận xét & tổng hợp bởi Lê Mai, Hà Nội).*

---

### Bài toán đề nghị: Bài toán 35

*Mời các bạn gửi lời giải Bài toán 35 về Tòa soạn TH&TT trước ngày 31.3.2020 (bản in ghi nhầm 31.3.2010):*

**BÀI TOÁN 35.** *Chứng minh rằng với mọi tam giác nhọn $ABC$ ta có:*

$$(\cos A + \cos B + \cos C)^2 \le \sin^2 A + \sin^2 B + \sin^2 C.$$

*(Phạm Duy Khánh – GV THPT Quỳ Châu, Quỳ Châu, Nghệ An)*
