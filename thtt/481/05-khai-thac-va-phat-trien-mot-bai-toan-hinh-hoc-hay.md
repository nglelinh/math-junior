---
layout: thtt_article
title: "Khai thác và phát triển một bài toán hình học hay"
slug: 05-khai-thac-va-phat-trien-mot-bai-toan-hinh-hoc-hay
section: "Diễn đàn dạy học toán"
author: "Đặng Thành Trung (Hà Nội)"
issue: 481
month: "07"
year: 2017
magazine_pages: "12–14"
pages: [14, 15, 16]
lang: vi
permalink: /thtt/481/05-khai-thac-va-phat-trien-mot-bai-toan-hinh-hoc-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Bài viết xuất phát từ một bài toán hình học phẳng (không cho sẵn số đo góc cụ thể) được gửi từ Peru, cùng hai bài toán liên quan có chung cấu trúc tam giác cân góc ở đỉnh $20^\circ$ (xuất xứ từ tạp chí *Kvant* và các đề sưu tầm). Từ bài toán mở đầu, ta rút ra nhiều bài toán hệ quả và lời giải bằng cách dựng tam giác đều phụ.

## Bài toán 1 (Mở đầu)

Cho tam giác $ABC$ cân tại $A$ có $\widehat{A} = 20^\circ$. Trên cạnh $AB$ lấy điểm $D$ sao cho $AD = BC$. Tính số đo góc $\widehat{ACD}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-02-tam-giac-can-20-do-cach-1.svg' | relative_url }}" alt="Tam giác cân ABC có góc A = 20 độ, dựng tam giác đều BMC">
  <figcaption>Cách 1: Dựng tam giác đều $BMC$ trong tam giác $ABC$</figcaption>
</figure>

**Cách 1.** Lấy điểm $M$ nằm trong tam giác $ABC$ sao cho $\triangle BMC$ đều. Dễ thấy $\triangle MCA = \triangle DAC$ (c.g.c) $\Rightarrow \widehat{MAC} = \widehat{DCA}$. Mặt khác $AM$ là trung trực đồng thời là phân giác của $\triangle ABC$ nên $\widehat{MAC} = \widehat{ACD} = 10^\circ$.

**Cách 2.** Trên nửa mặt phẳng bờ $AC$ chứa $B$ dựng tam giác đều $HAC$. Gọi $I$ là giao điểm của $HC$ và $AB$. Ta có $\triangle CAD = \triangle HCB$ (c.g.c) $\Rightarrow \widehat{ACD} = \widehat{CHB} = \alpha$. Lại có $\widehat{ABH} = 180^\circ - \widehat{IHB} - \widehat{HIB} = 180^\circ - \alpha - 100^\circ = 80^\circ - \alpha$, nên $\widehat{AHB} = 80^\circ - \alpha$. Từ $\widehat{AHB} - \widehat{IHB} = \widehat{AHC}$ ta được $(80^\circ - \alpha) - \alpha = 60^\circ \Rightarrow \alpha = 10^\circ$. Vậy $\widehat{ACD} = 10^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-03-tam-giac-can-20-do-cach-2.svg' | relative_url }}" alt="Dựng tam giác đều HAC trên bờ AC">
  <figcaption>Cách 2: Dựng tam giác đều $HAC$</figcaption>
</figure>

### Các bài toán mở rộng từ Bài toán 1

- **1.1.** Cho $\triangle ABC$ cân tại $A$ có $\widehat{A} = 20^\circ$, dựng tam giác đều $BMC$ nằm trong $\triangle ABC$. Tia phân giác góc $\widehat{ACM}$ cắt $AB$ tại $D$. Chứng minh $AD = BC$.
- **1.2.** Cho $\triangle ABC$ cân tại $A$ có $\widehat{A} = 20^\circ$, lấy $D \in AB$ sao cho $AD = BC$, dựng tam giác đều $BMC$ trong $\triangle ABC$. Chứng minh $CD$ là tia phân giác góc $\widehat{ACM}$.
- **1.3.** Cho $\triangle ABC$ cân tại $A$ có $\widehat{A} = 20^\circ$, lấy $D \in AB$ sao cho $AD = BC$, vẽ tia $Cy$ sao cho $\widehat{ACy} = 40^\circ$, cắt $AB$ tại $P$. Chứng minh $\triangle PCD$ cân.
- **1.4.** Cho $\triangle ABC$ cân tại $A$ có $\widehat{A} = 40^\circ$, trên nửa mặt phẳng bờ $AB$ chứa $C$ dựng tam giác đều $ABD$, điểm $E \in AC$ sao cho $AE = CD$. Tính $\widehat{ADE}$.

## Bài toán 2 (Bài toán từ người bạn Peru)

Cho tam giác $ABC$ có $D \in AB$ sao cho $AD = BC$, $\widehat{BAC} = 36^\circ - 8x$, $\widehat{ACD} = 5x$, $\widehat{BCD} = 36^\circ + 7x$. Tìm $x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-04-bai-toan-peru.svg' | relative_url }}" alt="Tam giác ABC với các góc theo x và dựng tam giác đều ACH">
  <figcaption>Bài toán 2: Kéo dài $AB$ lấy $E$ sao cho $AC = AE$ và dựng tam giác đều $ACH$</figcaption>
</figure>

**Lời giải.** Điều kiện góc dương là $36^\circ - 8x > 0^\circ \Rightarrow 0^\circ < x < \dfrac{9^\circ}{2}$. Trên tia $AB$ kéo dài lấy $E$ sao cho $\triangle ACE$ cân tại $A$. Khi đó:
$$\widehat{AEC} = \frac{180^\circ - (36^\circ - 8x)}{2} = 72^\circ + 4x, \quad \widehat{EBC} = \widehat{BAC} + \widehat{BCA} = (36^\circ - 8x) + 5x + (36^\circ + 7x) = 72^\circ + 4x.$$
Suy ra $\triangle CBE$ cân tại $C$, nên $CE = BC = AD$. Trên nửa mặt phẳng bờ $AC$ chứa $B$ dựng tam giác đều $ACH$. Ta có $\triangle HCE = \triangle ACD$ (c.g.c) $\Rightarrow \widehat{CHE} = \widehat{ACD} = 5x$. Lại có
$$\widehat{HEA} = 180^\circ - \widehat{HBE} - \widehat{EHB} = 180^\circ - (180^\circ - 72^\circ - 4x) - 5x = 72^\circ - x.$$
Suy ra $\widehat{AHB} = (72^\circ - x) - 5x$, tức $60^\circ = 72^\circ - 6x \Rightarrow x = 2^\circ$.

## Bài toán 3 (Đến từ cô giáo ở Vĩnh Phúc)

Cho tứ giác $ABCD$ có $AC$ cắt $BD$ tại $I$, biết $\triangle BDC$ cân tại $B$, $\widehat{BDC} = 50^\circ$, $\widehat{ADB} = \widehat{ACD} = 30^\circ$. Chứng minh $\triangle AIB$ cân.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-05-bai-toan-vinh-phuc.svg' | relative_url }}" alt="Tứ giác ABCD với tam giác BDC cân tại B và điểm K trên IC">
  <figcaption>Bài toán 3: Lấy điểm $K \in IC$ sao cho $KC = IB$</figcaption>
</figure>

**Lời giải.** Dễ thấy $\triangle BIC$ cân tại $C$ và $\widehat{BCI} = 20^\circ$. Lấy $K \in IC$ sao cho $KC = IB$. Theo Bài toán 1, ta có $\widehat{CBK} = 10^\circ$, suy ra $\widehat{IKB} = \widehat{CBK} + \widehat{KCB} = 30^\circ = \widehat{IDA}$. Vì $BD = BC = CI$ và $IB = KC$ nên $DI = IK$. Xét $\triangle AID$ và $\triangle BIK$ có $ID = IK$, $\widehat{ADI} = \widehat{BKI} = 30^\circ$, $\widehat{AID} = \widehat{BIK}$ (đối đỉnh) $\Rightarrow \triangle AID = \triangle BIK$ (g.c.g). Vậy $IA = IB$, hay $\triangle IAB$ cân tại $I$.

## Bài toán 4 (Sưu tầm)

Cho tam giác cân $ABC$ ($AB = AC$, $\widehat{A} = 20^\circ$). Trên nửa mặt phẳng bờ $AC$ không chứa $B$ lấy $D$ sao cho $DA = DC$ và $\widehat{ADC} = 100^\circ$. Chứng minh $AB = BC + CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-06-bai-toan-4.svg' | relative_url }}" alt="Tam giác cân ABC và điểm D sao cho DA = DC, góc ADC = 100 độ">
  <figcaption>Bài toán 4: Lấy $E \in AB$ sao cho $AE = DA$</figcaption>
</figure>

**Lời giải.** Nhận thấy $\widehat{DAB} = 60^\circ$, lấy điểm $E \in AB$ sao cho $AE = DA$ (thực hiện được do $AD < AC = AB$). Khi đó $\triangle DEA$ đều nên $DE = DC$, hay $\triangle DEC$ cân tại $D$ với $\widehat{EDC} = 40^\circ \Rightarrow \widehat{DEC} = \widehat{ECD} = 70^\circ$. Suy ra $\widehat{BEC} = 180^\circ - 60^\circ - 70^\circ = 50^\circ$ và $\widehat{ECB} = \widehat{BCD} - \widehat{ECD} = 120^\circ - 70^\circ = 50^\circ$. Do đó $\triangle ECB$ cân tại $B \Rightarrow BE = BC$. Vậy $CD + BC = AE + EB = AB$.

### Khai thác từ Bài toán 4

- **4.1.** Cho $\triangle ABC$ cân tại $A$ ($\widehat{A} = 20^\circ$). Trên nửa mặt phẳng bờ $AC$ chứa $B$ lấy $D$ sao cho $DA = DC$ và $\widehat{ADC} = 100^\circ$. Chứng minh $AB = BC + CD$.
- **4.2.** Với giả thiết như 4.1, lấy $F \in AC$ sao cho $AF = BC$. Chứng minh $\triangle CFD$ cân.
- **4.3.** Với giả thiết như 4.1, lấy $F \in AB$ sao cho $AF = BC$. Chứng minh tứ giác $DBCF$ là hình thang cân.
