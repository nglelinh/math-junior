---
layout: thtt_article
title: "Một bài toán có nhiều cách giải (IMO 2013 – Bài 4)"
slug: 06-mot-bai-toan-co-nhieu-cach-giai
section: "Bạn đọc tìm tòi"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 492
month: "06"
year: 2018
magazine_pages: "14–16"
pages: [16, 17, 18]
lang: vi
permalink: /thtt/492/06-mot-bai-toan-co-nhieu-cach-giai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

### Bài toán 1 *(Bài toán 4 – IMO 2013 tại Colombia)*
Cho tam giác nhọn $ABC$ với trực tâm $H$. Cho $W$ là một điểm tùy ý trên cạnh $BC$ ($W \neq B, C$). Các điểm $M, N$ tương ứng là chân các đường cao kẻ từ $B, C$. Kí hiệu $(\omega_1)$ là đường tròn ngoại tiếp $\triangle BWN$ và $X \in (\omega_1)$ sao cho $WX$ là đường kính của $(\omega_1)$. Tương tự, $(\omega_2)$ là đường tròn ngoại tiếp $\triangle CWM$ và $WY$ là đường kính của $(\omega_2)$. Chứng minh $X, Y, H$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-11-imo2013-b4.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 (IMO 2013 Bài 4): X, Y, H thẳng hàng">
</figure>

Dưới đây là 5 lời giải chỉ dùng kiến thức THCS:

- **Lời giải 1 (Tam giác đồng dạng & Thales):** Gọi $D = AH \cap BC$. Vì $WX$ là đường kính $(\omega_1)$ nên $\widehat{XBW} = \widehat{XNW} = 90^\circ$. Từ đó $\triangle BNX \backsim \triangle CNW \Rightarrow CW = \dfrac{BX \cdot CN}{BN}$, tương tự $BW = \dfrac{CY \cdot BM}{CM}$. Kết hợp $\dfrac{CN}{BN} = \dfrac{AD}{BD}$ và $\dfrac{BM}{CM} = \dfrac{AD}{CD}$, ta có $BC = \dfrac{AD(BX \cdot CD + CY \cdot BD)}{BD \cdot CD}$. Gọi $E = XD \cap CY$, theo Thales $CE = \dfrac{BX \cdot CD}{BD} \Rightarrow YE = \dfrac{BC \cdot CD}{AD}$. Vì $AD \cdot HD = BD \cdot CD$ nên $\dfrac{YE}{HD} = \dfrac{BC}{BD} = \dfrac{XE}{XD}$, suy ra $\triangle XEY \backsim \triangle XDH \Rightarrow X, Y, H$ thẳng hàng.

- **Lời giải 2:** Gọi $E = BX \cap CN, F = CY \cap BM$. Chứng minh $\triangle NEX \backsim \triangle NBW \Rightarrow EX = \dfrac{BW \cdot BE}{BC}$, tương tự $FY = \dfrac{CW \cdot CF}{BC} \Rightarrow CY = \dfrac{BW \cdot CF}{BC}$. Suy ra $\dfrac{EX}{CY} = \dfrac{BE}{CF} = \dfrac{EH}{HC}$ (do $BE \parallel CF$), dẫn tới $\triangle EHX \backsim \triangle CHY \Rightarrow X, H, Y$ thẳng hàng.

- **Lời giải 3 (Đường vuông góc hạ từ $H$ xuống $AW$):** Gọi $D = AH \cap BC$, kẻ $HK \perp AW$ ($K \in AW$). Ta có $\triangle AKH \backsim \triangle ADW \Rightarrow AK \cdot AW = AH \cdot AD = AN \cdot AB \Rightarrow \triangle AKN \backsim \triangle ABW \Rightarrow BNKW$ nội tiếp, suy ra $K \in (\omega_1) \Rightarrow XK \perp KW \Rightarrow X, H, K$ thẳng hàng. Tương tự $K \in (\omega_2) \Rightarrow KY \perp KW$, vậy $X, Y, H$ thẳng hàng.

- **Lời giải 4 (Đảo chiều giao điểm $K = AW \cap (\omega_1)$):** Gọi $K$ là giao điểm thứ hai của $AW$ với $(\omega_1)$. Ta có $AH \cdot AD = AN \cdot AB = AK \cdot AW \Rightarrow HKWD$ nội tiếp $\Rightarrow HK \perp KW$, mà $XK \perp KW \Rightarrow X, H, K$ thẳng hàng. Tương tự $AM \cdot AC = AK \cdot AW \Rightarrow K \in (\omega_2) \Rightarrow KY \perp KW$, suy ra $X, Y, H$ thẳng hàng.

- **Lời giải 5 (Đường tròn đường kính $BH$):** Gọi $K$ là chân đường cao từ $A$ xuống $BC$, kẻ đường kính $KD$ của đường tròn đường kính $BH$ (khi đó $B, X, D$ thẳng hàng). Chứng minh $\triangle NDX \backsim \triangle NKW$ và $\triangle NDK \backsim \triangle KBA \Rightarrow \dfrac{DX}{KW} = \dfrac{DH}{AK} \Rightarrow \triangle HDX \backsim \triangle KAW \Rightarrow HX \perp AW$. Tương tự $HY \perp AW$, nên $X, Y, H$ thẳng hàng.

### Bài toán 2 *(HSG lớp 9 tỉnh Vĩnh Phúc, 2010–2011)*
Cho tam giác nhọn $ABC$ có trực tâm $H$. Đường vuông góc $BC$ tại $C$ cắt $BH$ tại $D$; đường vuông góc $BC$ tại $B$ cắt $CH$ tại $E$. Gọi $M, N$ là trung điểm $BE, CD$.
1. Chứng minh $M, H, N$ thẳng hàng.
2. Gọi $K$ là trung điểm $BC$, $P = MN \cap AK$. Chứng minh $(ABP)$ tiếp xúc với $BC$.

### Bài toán 3 *(Tổng quát của Bài toán 1 — mời bạn đọc giải)*
Cho tam giác nhọn $ABC$. Một đường tròn qua $B, C$ cắt $AB, AC$ tại $N, M$. Lấy $D \in BC$ ($D \neq B, C$), gọi $H$ là giao điểm thứ hai của $(BND)$ và $(CMD)$. Lấy $W \in BC$, đặt $(\omega_1) = (BWN)$, $(\omega_2) = (CWM)$; $X \in (\omega_1)$ sao cho $BX \parallel AD$, $Y \in (\omega_2)$ sao cho $CY \parallel AD$. Chứng minh $X, Y, H$ thẳng hàng.
