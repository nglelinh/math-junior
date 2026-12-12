---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 92 – Đề bài toán 94)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-92-94"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn – Lê Mai – Trần Minh Vũ"
issue: 572
month: 2
year: 2025
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/572/nhieu-cach-giai-cho-mot-bai-toan-92-94/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 92

**BÀI TOÁN 92.** *Không dùng bảng số, máy tính cầm tay. Tính $\tan 15^\circ$.*

**Lời giải.** *(Nguyễn Đức Tấn — TP. Hồ Chí Minh)*

### Cách 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a10-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 — Bài toán 92">
</figure>

Xét tam giác $ABC$ vuông tại $A$, $\widehat{B} = 30^\circ, AC = 1$. Ta có $AB = AC \cdot \cot B = 1 \cdot \cot 30^\circ = \sqrt{3}$; $BC = \dfrac{AC}{\sin B} = \dfrac{1}{\sin 30^\circ} = 2$.

Vẽ $BD$ là đường phân giác của góc $B$. Ta có $\widehat{ABD} = \dfrac{\widehat{ABC}}{2} = 15^\circ$, $\dfrac{AD}{AB} = \dfrac{CD}{BC} = \dfrac{AD + CD}{AB + BC}$. Suy ra:
$$\frac{AD}{\sqrt{3}} = \frac{1}{\sqrt{3} + 2} \Rightarrow AD = \frac{\sqrt{3}}{\sqrt{3} + 2} = \frac{(2 - \sqrt{3})\sqrt{3}}{2^2 - 3} = 2\sqrt{3} - 3.$$
Vậy $\tan 15^\circ = \tan\widehat{ABD} = \dfrac{AD}{AB} = \dfrac{2\sqrt{3} - 3}{\sqrt{3}} = 2 - \sqrt{3}$.

### Cách 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a10-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 — Bài toán 92">
</figure>

Xét $\triangle ABC$ vuông tại $A$, $\widehat{B} = 30^\circ, AC = 1$. Trên tia đối của tia $BA$ lấy $E$ sao cho $BE = BC$. Tam giác $BCE$ cân tại $B$ do đó $\widehat{BEC} = \widehat{BCE} = \dfrac{\widehat{ABC}}{2} = 15^\circ$. Ta có $BE = BC = 2$, $AB = \sqrt{3}$. Từ đó:
$$\tan 15^\circ = \tan\widehat{AEC} = \frac{AC}{AE} = \frac{1}{2 + \sqrt{3}} = 2 - \sqrt{3}.$$

### Cách 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a10-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 — Bài toán 92">
</figure>

Xét $\triangle ABC$ vuông tại $A$, $\widehat{B} = 15^\circ, BC = 2$. Vẽ $AM, AN$ lần lượt là đường trung tuyến và đường cao của tam giác $ABC$. Ta có $MA = MB = MC = 1$; $\widehat{AMN} = 30^\circ$; $AN = AM \cdot \sin\widehat{AMN} = \dfrac{1}{2}$; $MN = AM \cdot \cos\widehat{AMN} = \dfrac{\sqrt{3}}{2}$. Do đó:
$$\tan 15^\circ = \tan\widehat{ABN} = \frac{AN}{BN} = \frac{1}{2} : \left(1 + \frac{\sqrt{3}}{2}\right) = 2 - \sqrt{3}.$$

### Cách 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a10-c4.svg' | relative_url }}" alt="Hình vẽ Cách 4 — Bài toán 92">
</figure>

Xét $\triangle ABC$ có $\widehat{B} = 60^\circ, \widehat{C} = 45^\circ$; $AH, CK$ là các đường cao của tam giác $ABC$. Giả sử $AH = 1$. Ta có $CH = AH = 1$; $AC = \sqrt{2}$; $BH = AH \cdot \cot B = \dfrac{\sqrt{3}}{3}$; $CK = BC \cdot \sin\widehat{CBK} = \left(1 + \dfrac{\sqrt{3}}{3}\right)\dfrac{\sqrt{3}}{2} = \dfrac{\sqrt{3} + 1}{2}$; $AK^2 = AC^2 - CK^2 = (\sqrt{2})^2 - \left(\dfrac{\sqrt{3} + 1}{2}\right)^2 = \left(\dfrac{\sqrt{3} - 1}{2}\right)^2 \Rightarrow AK = \dfrac{\sqrt{3} - 1}{2}$. Do đó:
$$\tan 15^\circ = \tan\widehat{ACK} = \frac{AK}{CK} = \frac{\sqrt{3} - 1}{2} : \frac{\sqrt{3} + 1}{2} = 2 - \sqrt{3}.$$

### Cách 5

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a10-c5.svg' | relative_url }}" alt="Hình vẽ Cách 5 — Bài toán 92">
</figure>

Xét $\triangle ABC$ có $\widehat{B} = 60^\circ, \widehat{C} = 45^\circ, AB = 2$; $AI, BL$ là các đường cao của tam giác $ABC$. Ta có $AI = AB \cdot \sin\widehat{ABI} = 2\sin 60^\circ = \sqrt{3}$; $BI = AB \cdot \cos\widehat{ABI} = 2\cos 60^\circ = 1$; $CI = AI \cdot \cot\widehat{ACI} = \sqrt{3}\cot 45^\circ = \sqrt{3}$; $BC = BI + CI = 1 + \sqrt{3}$; $BL = BC \cdot \sin\widehat{BCL} = (1 + \sqrt{3})\sin 45^\circ = \dfrac{\sqrt{3} + 1}{\sqrt{2}}$; $AL^2 = AB^2 - BL^2 = 4 - \left(\dfrac{\sqrt{3} + 1}{\sqrt{2}}\right)^2 = \left(\dfrac{\sqrt{3} - 1}{\sqrt{2}}\right)^2 \Rightarrow AL = \dfrac{\sqrt{3} - 1}{\sqrt{2}}$. Từ đó:
$$\tan 15^\circ = \tan\widehat{ABL} = \frac{AL}{BL} = \frac{\sqrt{3} - 1}{\sqrt{2}} : \frac{\sqrt{3} + 1}{\sqrt{2}} = 2 - \sqrt{3}.$$

### Cách 6

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a10-c6.svg' | relative_url }}" alt="Hình vẽ Cách 6 và Cách 7 — Bài toán 92">
</figure>

Xét $\triangle ABC$ vuông tại $A$ có $\widehat{B} = 45^\circ$. $D$ thuộc cạnh $AC$ sao cho $\widehat{ABD} = 15^\circ$. Vẽ $DE \perp BC$ tại $E$. Giả sử $DE = 1$. Ta có $CE = 1, CD = \sqrt{2}$; $BE = DE \cdot \cot\widehat{DBE} = 1 \cdot \cot 30^\circ = \sqrt{3}$; $BC = \sqrt{3} + 1$; $AC = AB = BC \cdot \sin\widehat{ACB} = (1 + \sqrt{3})\sin 45^\circ = \dfrac{\sqrt{3} + 1}{\sqrt{2}}$; $AD = AC - CD = \dfrac{\sqrt{3} + 1}{\sqrt{2}} - \sqrt{2} = \dfrac{\sqrt{3} - 1}{\sqrt{2}}$. Suy ra:
$$\tan 15^\circ = \tan\widehat{ABD} = \frac{AD}{AB} = \frac{\sqrt{3} - 1}{\sqrt{2}} : \frac{\sqrt{3} + 1}{\sqrt{2}} = 2 - \sqrt{3}.$$

### Cách 7

*(Xem hình ở Cách 6).* Xét $\triangle ABC$ vuông tại $A$, có $\widehat{B} = 60^\circ$. $D$ thuộc cạnh $AC$ sao cho $\widehat{ABD} = 15^\circ$. Vẽ $DE \perp BC$ tại $E$. Giả sử $DE = 1$. Ta có $BE = 1, \widehat{C} = 30^\circ$; $CE = DE \cdot \cot\widehat{DCE} = \sqrt{3}$; $CD = \dfrac{DE}{\sin C} = 2$; $AB = BC \cdot \sin C = \dfrac{\sqrt{3} + 1}{2}$; $AC = BC \cdot \cos C = \dfrac{\sqrt{3} + 3}{2}$. Do đó $AD = AC - CD = \dfrac{\sqrt{3} - 1}{2}$, suy ra:
$$\tan 15^\circ = \tan\widehat{ABD} = \frac{AD}{AB} = \frac{\sqrt{3} - 1}{2} : \frac{\sqrt{3} + 1}{2} = 2 - \sqrt{3}.$$

### Cách 8

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a10-c8.svg' | relative_url }}" alt="Hình vẽ Cách 8 — Bài toán 92">
</figure>

Xét hình vuông $ABCD$ cạnh bằng $2$. Điểm $M$ nằm trong hình vuông $ABCD$ sao cho $\widehat{MCD} = \widehat{MDC} = 15^\circ$. Ta chứng minh được tam giác $MAB$ đều nên $MA = 2$. Vẽ $ME \perp CD$ tại $E$, gọi $F$ là giao điểm của $ME$ và $AB$. Ta có $ADEF$ là hình chữ nhật, $EF = AD = 2$; $MF = MA \cdot \sin\widehat{MAF} = 2\sin 60^\circ = \sqrt{3}$. Do đó $DE = 1$, $ME = EF - MF = 2 - \sqrt{3}$:
$$\tan 15^\circ = \tan\widehat{MDE} = \frac{ME}{DE} = 2 - \sqrt{3}.$$

*Nhận xét.* Nhiều bạn ở Long An, TP. Hồ Chí Minh, Mỹ, Lâm Đồng đã đóng góp các cách giải hay. — *Lê Mai (Hà Nội)*

## Đề bài toán 94

*Mời các bạn gửi lời giải BÀI TOÁN 94 về Tòa soạn Tạp chí TH&TT trước ngày 31/3/2025.*

**BÀI TOÁN 94.** Giải phương trình sau trên tập số thực:
$$(1 - x)\sqrt{1 + x} + (1 + x)\sqrt{1 - x} = 2\sqrt{1 + x^2}.$$
— *Trần Minh Vũ (GV THPT chuyên Hùng Vương, Gia Lai)*
