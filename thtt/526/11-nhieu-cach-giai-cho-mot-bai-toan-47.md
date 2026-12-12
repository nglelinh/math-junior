---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 47 & Đề nghị Bài toán 49)"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-47"
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Cát Nhơn giới thiệu; Lê Mai nhận xét"
issue: 526
month: 4
year: 2021
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/526/11-nhieu-cach-giai-cho-mot-bai-toan-47/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 47

**Đề bài.** Cho tam giác $ABC$, $M$ và $N$ là hai điểm nằm trên phân giác $AD$ thỏa mãn $\widehat{ABN} = \widehat{CBM}$. Chứng minh $\widehat{ACN} = \widehat{BCM}$.

### Cách 1 (Phép đối xứng trục)

Gọi $E, F$ lần lượt là các điểm đối xứng với $N$ qua $AB$ và $AC$; $K$ là điểm đối xứng với $M$ qua $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ Cách 1 bài toán 47">
  <figcaption>Hình vẽ minh họa Cách 1.</figcaption>
</figure>

Theo tính chất đối xứng ta có $BK = BM$, $BN = BE$, $\widehat{KBN} = 2\widehat{CBM} + \widehat{MBN}$ và $\widehat{MBE} = 2\widehat{ABN} + \widehat{MBN}$. Do $\widehat{ABN} = \widehat{CBM}$ nên $\widehat{KBN} = \widehat{MBE}$, suy ra $\triangle KBN = \triangle MBE$ (c.g.c), dẫn tới $KN = ME\ (1)$.

Lại có $\widehat{EAM} = \widehat{FAM} = \widehat{BAC}$ và $AE = AN = AF$ nên $\triangle EAM = \triangle FAM$ (c.g.c), suy ra $ME = MF\ (2)$.

Từ $(1)$ và $(2)$ được $KN = MF$. Kết hợp $KC = MC$ và $NC = FC$ ta có $\triangle KCN = \triangle MCF$ (c.c.c), suy ra $\widehat{KCN} = \widehat{MCF}$, tức là:
$$2\widehat{BCM} + \widehat{MCN} = 2\widehat{ACN} + \widehat{MCN} \Rightarrow \widehat{ACN} = \widehat{BCM} \quad (\text{đpcm}).$$

### Cách 2 (Đường tròn ngoại tiếp và tứ giác nội tiếp)

Kẻ tia $CN$ cắt đường tròn ngoại tiếp tam giác $ABN$ tại $P$, đường thẳng $BM$ cắt đường tròn ngoại tiếp tam giác $ACM$ tại $Q$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-11-2.svg' | relative_url }}" alt="Hình vẽ Cách 2 bài toán 47">
  <figcaption>Hình vẽ minh họa Cách 2.</figcaption>
</figure>

- Tứ giác $AMCQ$ nội tiếp nên $\widehat{MAC} = \widehat{MQC}$;
- Tứ giác $ANBP$ nội tiếp nên $\widehat{NAB} = \widehat{NPB}$.

Vì $AD$ là phân giác góc $\widehat{BAC}$ nên $\widehat{MAC} = \widehat{NAB} \Rightarrow \widehat{MQC} = \widehat{NPB}$, hay $\widehat{BQC} = \widehat{CPB}$, suy ra tứ giác $BPQC$ nội tiếp. Từ đó:
$$\widehat{CPQ} = \widehat{CBQ} = \widehat{NBA} = \widehat{NPA},$$
suy ra ba điểm $P, A, Q$ thẳng hàng. Do đó $\widehat{ACM} = \widehat{AQM} = \widehat{PQB} = \widehat{PCB}$, hay $\widehat{ACN} = \widehat{BCM}$ (đpcm).

### Cách 3 (Tam giác đồng dạng)

Tia $AD$ cắt đường tròn ngoại tiếp tam giác $BCM$ tại điểm thứ hai $E\ (E \ne M)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-11-3.svg' | relative_url }}" alt="Hình vẽ Cách 3 bài toán 47">
  <figcaption>Hình vẽ minh họa Cách 3.</figcaption>
</figure>

Khi đó $\widehat{ABN} = \widehat{MBC} = \widehat{MCE}$ và $\widehat{BAN} = \widehat{EAC}$, suy ra $\triangle ABN \sim \triangle AEC$ (g.g), dẫn tới $\dfrac{AB}{AE} = \dfrac{AN}{AC}$. Kết hợp $\widehat{BAE} = \widehat{NAC}$ suy ra $\triangle ABE \sim \triangle ANC$ (c.g.c), nên $\widehat{AEB} = \widehat{ACN}$. Mặt khác $\widehat{MCB} = \widehat{AEB}$ (cùng chắn cung $BM$), do đó $\widehat{ACN} = \widehat{BCM}$.

### Cách 4 (Bổ đề đường đẳng giác)

**Bổ đề.** Cho tam giác $ABC$ và $M, N$ là hai điểm trên cạnh $BC$. Khi đó $\widehat{MAB} = \widehat{NAC}$ khi và chỉ khi:
$$\frac{MB \cdot NB}{MC \cdot NC} = \left(\frac{AB}{AC}\right)^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-11-4.svg' | relative_url }}" alt="Hình vẽ Bổ đề Cách 4">
  <figcaption>Hình vẽ chứng minh Bổ đề đẳng giác.</figcaption>
</figure>

*Chứng minh phần thuận:* Đường tròn ngoại tiếp $\triangle AMN$ cắt $AB, AC$ tại $E, F$. Vì $\widehat{MAB} = \widehat{NAC}$ nên $ME = NF$, suy ra $MEFN$ là hình thang cân và $EF \parallel BC$. Theo phương tích điểm $B, C$ đối với $(AMN)$:
$$\frac{BM \cdot BN}{CM \cdot CN} = \frac{BE \cdot BA}{CF \cdot CA} = \left(\frac{BA}{CA}\right)^2 \quad (\text{vì } EF \parallel BC \Rightarrow \frac{BE}{CF} = \frac{BA}{CA}).$$
*(Phần đảo chứng minh tương tự bằng cách lấy điểm $N'$ đẳng giác.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-11-5.svg' | relative_url }}" alt="Áp dụng Bổ đề cho bài toán 47">
  <figcaption>Áp dụng Bổ đề vào tam giác $ABD$ và $ACD$.</figcaption>
</figure>

*Trở lại bài toán:* Xét $\triangle ABD$ có $\widehat{ABN} = \widehat{DBM}$, áp dụng Bổ đề thu được $\dfrac{DM \cdot DN}{AN \cdot AM} = \left(\dfrac{BA}{BD}\right)^2$. Do $AD$ là phân giác $\widehat{BAC}$ nên $\dfrac{AB}{BD} = \dfrac{AC}{DC}$, suy ra $\dfrac{DM \cdot DN}{AN \cdot AM} = \left(\dfrac{AC}{DC}\right)^2$. Theo chiều đảo của Bổ đề cho $\triangle ACD$, ta kết luận $\widehat{ACN} = \widehat{BCM}$ (đpcm).

*Nhận xét (Lê Mai, Hà Nội):* Ngoài 4 cách giải trên của thầy Đoàn Cát Nhơn (Bình Định), các bạn từ Quảng Ngãi và Quảng Bình cũng gửi lời giải tương tự Cách 1.

---

## Bài toán 49 (Đề nghị bạn đọc giải)

*(Gửi lời giải về Tòa soạn trước ngày 31-5-2021.)*

Giải phương trình:
$$2x^2 - 14x - 5(x - 4)\sqrt{x - 1} + 30 = 0.$$
*— Nguyễn Đức Trung (GV THPT Núi Thành, H. Núi Thành, Quảng Nam).*
