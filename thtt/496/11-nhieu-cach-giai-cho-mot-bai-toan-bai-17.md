---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 17 & Bài toán 19)"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-bai-17"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh), Lê Mai (Hà Nội) & Thái Nhật Phượng"
issue: 496
month: 10
year: 2018
magazine_pages: "44"
lang: vi
permalink: /thtt/496/11-nhieu-cach-giai-cho-mot-bai-toan-bai-17/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 17

Cho tam giác nhọn $ABC$, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $K$ là trung điểm của $AH$, $I$ là giao điểm của $EF$ và $AD$. Chứng minh rằng $I$ là trực tâm của tam giác $KBC$.

### Cách giải 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-11-c1.svg' | relative_url }}" alt="Bài toán 17 - Cách giải 1: Điểm M đối xứng với H qua D">
  <figcaption>Hình minh họa Cách giải 1</figcaption>
</figure>

Gọi $M$ là điểm đối xứng của $H$ qua $D$. Ta có $\widehat{BHM} = \widehat{BMH}$, $\widehat{BHM} = \widehat{KHE}$ (đối đỉnh) và $\widehat{KHE} = \widehat{KEH}$ ($KE = KH$).

Do đó $\widehat{BMH} = \widehat{KEB} \Rightarrow$ tứ giác $BMEK$ nội tiếp $\Rightarrow \widehat{KBE} = \widehat{KME} = \widehat{ICE}$ ($MIEC$ là tứ giác nội tiếp). Nên $CI \perp KB$ mà $KD \perp BC$ nên $I$ là trực tâm của tam giác $KBC$.

### Cách giải 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-11-c2.svg' | relative_url }}" alt="Bài toán 17 - Cách giải 2: Đường tròn (J) đường kính BC">
  <figcaption>Hình minh họa Cách giải 2</figcaption>
</figure>

Ta có $KA = KE \Rightarrow \triangle KAE$ cân tại $K \Rightarrow \widehat{KEA} = \widehat{DAC}$, mà $\widehat{BFC} = \widehat{BEC} = 90^\circ$ nên tứ giác $BCEF$ nội tiếp đường tròn tâm $J$ là trung điểm của $BC$, $JE = JC \Rightarrow \triangle JEC$ cân tại $J \Rightarrow \widehat{JEC} = \widehat{ACD} \Rightarrow \widehat{KEA} + \widehat{JEC} = \widehat{DAC} + \widehat{ACD} = 90^\circ \Rightarrow \widehat{KEJ} = 90^\circ$. Từ đó $KE$ là tiếp tuyến của đường tròn $(J)$.

Gọi $N$ là giao điểm của $KC$ và đường tròn $(J)$. Ta có $KE^2 = KN \cdot KC$.

Lại có $\triangle KEI \sim \triangle KDE$ (g.g) $\Rightarrow \dfrac{KE}{KD} = \dfrac{KI}{KE} \Rightarrow KE^2 = KI \cdot KD \Rightarrow KN \cdot KC = KI \cdot KD$ và $\triangle KNI \sim \triangle KDC$ (c.g.c) $\Rightarrow \widehat{KNI} = \widehat{KDC} = 90^\circ \Rightarrow IN \perp KC$.

Mặt khác $\widehat{BNC} = 90^\circ \Rightarrow BN \perp KC$. Ta có $B, I, N$ thẳng hàng. Vậy $I$ là trực tâm của tam giác $KBC$.

### Cách giải 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/496/figures/fig-11-c3.svg' | relative_url }}" alt="Bài toán 17 - Cách giải 3: Chứng minh DI.DK = DB.DC">
  <figcaption>Hình minh họa Cách giải 3</figcaption>
</figure>

Từ $K$ là tâm đường tròn ngoại tiếp tứ giác $AEHF \Rightarrow \widehat{DKE} = 2\widehat{EFH} = \widehat{DFI}$. Suy ra $\triangle DKE \sim \triangle DFI$ (g.g) $\Rightarrow \dfrac{DK}{DF} = \dfrac{DE}{DI} \Rightarrow DI \cdot DK = DE \cdot DF$.

Lại có $\triangle DBF \sim \triangle DEC$ (g.g) $\Rightarrow \dfrac{DB}{DE} = \dfrac{DF}{DC} \Rightarrow DB \cdot DC = DE \cdot DF$.

Từ đó $DI \cdot DK = DB \cdot DC$, suy ra $\triangle DBI \sim \triangle DKC$ (c.g.c) $\Rightarrow \widehat{DBN} = \widehat{DKN}$. Suy ra tứ giác $BDNK$ nội tiếp $\Rightarrow \widehat{BNK} = \widehat{BDK} = 90^\circ \Rightarrow BN \perp KC$. Vậy $I$ là trực tâm của tam giác $KBC$.

## Bài toán tổng quát

Cho tứ giác $AEHF$ nội tiếp đường tròn $(C)$, $B$ là giao điểm của $AF$ và $EH$, $C$ là giao điểm của $AE$ và $FH$, $I$ là giao điểm của $AH$ và $EF$, $K$ là trung điểm của $AH$. Chứng minh rằng $I$ là trực tâm của tam giác $KBC$.

*Nguyễn Đức Tấn (TP. Hồ Chí Minh)*

*Nhận xét.* Ngoài ba cách giải trên của tác giả đề toán Nguyễn Đức Tấn, Tòa soạn không nhận được thêm lời giải nào của các bạn gửi về. — *Lê Mai (Hà Nội)*

---

## Bài toán 19 (Đề ra kỳ này)

*Mời các bạn gửi lời giải Bài toán 19 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.11.2018:*

> **Bài toán 19.** Cho tam giác $ABC$ có $\widehat{ABC} = 45^\circ,\; \widehat{ACB} = 30^\circ$. Gọi $M$ là trung điểm của cạnh $AC$. Tính số đo góc $\widehat{AMB}$.

*Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*
