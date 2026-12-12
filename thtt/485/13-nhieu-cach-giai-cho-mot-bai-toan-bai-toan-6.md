---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 6"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-6
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 485
month: "11"
year: 2017
magazine_pages: "43–44"
pages: [45, 46]
lang: vi
permalink: /thtt/485/13-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-6/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 6.** *Cho nửa đường tròn tâm $O$ đường kính $AB$ và dây $CD$ không là đường kính. Gọi $H$ là giao điểm của các đường thẳng $AC$ và $BD$. Đường thẳng qua $H$ vuông góc với $HO$ cắt $AD, BC$ lần lượt tại $E, F$. Chứng minh: $HE = HF$.*

**Lời giải.** Khi giải bài toán này cần xét hai trường hợp: điểm $H$ nằm trong đường tròn $(O)$ (h.1) và điểm $H$ nằm ngoài đường tròn $(O)$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/figures/hinh-15-nhieu-cach-giai-h1.svg' | relative_url }}" alt="Hình 1 (H nằm trong đường tròn O)">
  <figcaption>Hình 1 — Trường hợp $H$ nằm trong đường tròn $(O)$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/figures/hinh-16-nhieu-cach-giai-h2.svg' | relative_url }}" alt="Hình 2 (H nằm ngoài đường tròn O)">
  <figcaption>Hình 2 — Trường hợp $H$ nằm ngoài đường tròn $(O)$</figcaption>
</figure>

Từ giả thiết của bài toán có:
$$\widehat{ACB} = \widehat{ADB} = \widehat{OHE} = 90^\circ. \quad (1)$$

Giả sử các đường thẳng $AD$ và $BC$ cắt nhau tại điểm $K$ thì $K$ là trực tâm tam giác $ABH$ nên
$$KH \perp AB. \quad (2)$$

Hai tam giác $HAB$ và $HDC$ có $\widehat{CAB} = \widehat{CDH}$ và $\widehat{HBA} = \widehat{HCD}$ nên đồng dạng, suy ra $\dfrac{HA}{HB} = \dfrac{HD}{HC}$ hay là
$$HA \cdot HC = HB \cdot HD. \quad (3)$$

Những điều kiện này sẽ được sử dụng trong các cách giải dưới đây.

### ĐỊNH HƯỚNG 1
*Tìm hai tam giác bằng nhau chứa $HE, HF$ là hai cạnh tương ứng.*

**Cách giải 1.** Trên tia đối của tia $HB$ lấy điểm $G$ sao cho $HG = HB$. Từ đó và $AO = OB$ suy ra $OH$ là đường trung bình của $\triangle ABG$ nên $AG \parallel OH$, mà $OH \perp EH$, do đó $AG \perp EH$. Từ đó và (1) suy ra $EG \perp AH$ nên $EG \parallel BC$.

Hai tam giác $HEG$ và $HFB$ có $\widehat{EHG} = \widehat{FHB}$, $HG = HB$, $\widehat{EGH} = \widehat{FBH}$ nên $\triangle HEG = \triangle HFB$ (g.c.g), suy ra $HE = HF$. $\square$

### ĐỊNH HƯỚNG 2
*Tìm ba đường thẳng đồng quy sao cho chúng cắt hai đường thẳng song song và định ra trên hai đường này những đoạn thẳng bằng nhau, trong đó có $HE = HF$.*

**Cách giải 2.** Ta thấy có ba đường thẳng đồng quy cắt đường thẳng $HE$ tại ba điểm $H, E, F$ là $KE, KH, KF$ nên cần tạo thêm một đường thẳng song song với $HE$. Kẻ đường thẳng $ON$ vuông góc với $BD$ tại $N$ và cắt đường thẳng $HK$ tại $Q$. Từ đó và (2) thì đường thẳng $BQ \perp OH$ và $BQ$ cắt đường thẳng $AD$ tại $P$.

Trong tam giác $ABP$ thì $OQ$ là đường trung bình nên $PQ = QB$. Xét các tam giác đồng dạng ta có
$$\frac{HE}{PQ} = \frac{HK}{KQ} = \frac{HF}{QB},$$
mà $PQ = QB$ nên $HE = HF$. $\square$

### ĐỊNH HƯỚNG 3
*Xét hai tam giác có hai cạnh tương ứng là $HE, HF$ sao cho chúng đồng dạng với hai tam giác khác được tạo ra mà hai tam giác mới này có các cạnh bằng nhau hoặc tỉ lệ với nhau, từ đó so sánh $HE$ với $HF$.*

**Cách giải 3.** Hai tam giác $HEK$ và $OHB$ có $\widehat{HKE} = \widehat{ABH}$ và $\widehat{HEK} = 90^\circ - \widehat{EHD} = \widehat{OHB}$ nên đồng dạng, suy ra
$$\frac{HE}{OH} = \frac{HK}{OB}. \quad (4)$$

Tương tự, hai tam giác $HFK$ và $OHA$ có $\widehat{HKF} = \widehat{BAH}$ và $\widehat{HFK} = 90^\circ - \widehat{FHC} = \widehat{OHC}$ nên đồng dạng, suy ra
$$\frac{HF}{OH} = \frac{HK}{OA}. \quad (5)$$

Từ hai đẳng thức (4), (5) và $OA = OB$ dẫn đến $HE = HF$. $\square$

**Cách giải 4.** Kẻ $OM \perp AC$ tại $M$ và kẻ $ON \perp BD$ tại $N$ thì $OM \parallel BC$ và $BC = 2OM$, còn $ON \parallel AD$ và $AD = 2ON$.

Hai tam giác $HBC$ và $HAD$ có $\widehat{HBC} = \widehat{HAD}$ và $\widehat{BHC} = \widehat{AHD}$ nên đồng dạng, suy ra
$$\frac{HC}{HD} = \frac{BC}{AD} = \frac{OM}{ON}. \quad (6)$$

Hai tam giác vuông $HED$ và $OHN$ có $\widehat{HED} = \widehat{OHN}$ nên đồng dạng, suy ra
$$\frac{HE}{OH} = \frac{HD}{ON}. \quad (7)$$

Tương tự, hai tam giác vuông $HFC$ và $OHM$ có $\widehat{HFC} = \widehat{OHM}$ nên đồng dạng, suy ra
$$\frac{HF}{OH} = \frac{HC}{OM}. \quad (8)$$

Từ (6), (7), (8) có $\dfrac{HE}{HF} = \dfrac{HD \cdot OM}{HC \cdot ON} = 1$ nên $HE = HF$. $\square$

**Cách giải 5.** Kẻ $AT \perp EF$ tại $T$ và kẻ $BV \perp EF$ tại $V$ thì $AT \parallel OH \parallel BV$ mà $AO = OB$ nên $HT = HV$.

Hai tam giác vuông $HED$ và $HBV$ có $\widehat{EHD} = \widehat{BHV}$ nên đồng dạng, suy ra $\dfrac{HE}{HB} = \dfrac{HD}{HV}$ hay là $HE \cdot HV = HB \cdot HD$ (9).

Tương tự, hai tam giác vuông $HFC$ và $HAT$ có $\widehat{FHC} = \widehat{AHT}$ nên đồng dạng, suy ra $\dfrac{HF}{HA} = \dfrac{HC}{HT}$ hay là $HF \cdot HT = HA \cdot HC$ (10).

Từ (3), (9), (10) và $HT = HV$ dẫn đến $HE = HF$. $\square$

### ĐỊNH HƯỚNG 4
*Nếu $HE = HF$ mà $OH \perp EF$ thì $OH$ là đường trung trực của $EF$, do đó ta xét các góc nội tiếp trong các đường tròn đường kính $OE$ và $OF$ để chứng tỏ $\widehat{HOE} = \widehat{HOF}$.*

**Cách giải 6.** Kẻ $OX \perp AD$ tại $X$ và kẻ $OY \perp BC$ tại $Y$ thì $DA = 2DX$ và $CB = 2CY$.

Hai tam giác vuông $HDA$ và $HCB$ có $\widehat{AHD} = \widehat{BHC}$ nên đồng dạng, suy ra $\dfrac{DH}{DA} = \dfrac{CH}{CB}$ do đó $\dfrac{DH}{DX} = \dfrac{CH}{CY}$.

Từ đó hai tam giác vuông $HDX$ và $HCY$ đồng dạng, suy ra $\widehat{HXD} = \widehat{HYC}$.

Xét hai đường tròn đường kính $OE$ và $OF$ có $\widehat{HOE} = \widehat{HXD}$ và $\widehat{HOF} = \widehat{HYC}$. Từ các đẳng thức về góc kể trên suy ra $\widehat{HOE} = \widehat{HOF}$, từ đó và $OH \perp EF$ thì $OH$ là đường trung trực của $EF$ nên $HE = HF$. $\square$

*Nhận xét.*
1. Bài toán 6 đòi hỏi phải chứng minh trong cả hai trường hợp: điểm $H$ nằm trong và nằm ngoài đường tròn tâm $O$. Khi điểm $H$ nằm trong đường tròn tâm $O$ thì bài toán 6 là *Bài toán con bướm*, nhưng bài toán con bướm vẫn đúng khi dây $AB$ không là đường kính. Bạn đọc có thể xem thêm bài toán con bướm trong *Tuyển chọn theo chuyên đề Toán học & Tuổi trẻ*, quyển 3, trang 128–129.
2. Các cách giải 1, 2, 3 của tác giả bài toán 6 là Đậu Công Nho (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An). Cách giải 6 của bạn Trương Quang An (GV xã Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi).

---

**Mời giải Bài toán 8** *(gửi về Toà soạn TH&TT trước ngày 30.12.2017)*:

**Bài toán 8.** Cho $a, b, c$ là các số không âm thỏa mãn $a + b + c = 1$. Chứng minh rằng:
$$0 \le ab + bc + ca - 2abc \le \frac{7}{27}.$$
*NGUYỄN TRỌNG THỌ (GV THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh) & LÊ THỊ HỒNG HÀ (Chuyên Toán, Đại học Vinh)*
