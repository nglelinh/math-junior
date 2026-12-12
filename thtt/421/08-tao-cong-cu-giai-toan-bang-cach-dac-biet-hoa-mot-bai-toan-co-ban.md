---
layout: thtt_article
title: "Tạo công cụ giải toán bằng cách đặc biệt hóa một bài toán cơ bản"
slug: "08-tao-cong-cu-giai-toan-bang-cach-dac-biet-hoa-mot-bai-toan-co-ban"
section: "Diễn đàn dạy học toán"
author: "Phạm Đức Hạnh (GV THPT Hoàng Mai, Quỳnh Lưu, Nghệ An)"
issue: 421
month: "07"
year: 2012
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/421/08-tao-cong-cu-giai-toan-bang-cach-dac-biet-hoa-mot-bai-toan-co-ban/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Khi giải toán nhiều học sinh chỉ lưu tâm tới bài toán, rồi vận dụng kết quả hoặc phương pháp giải để giải bài toán khác. Trong bài viết này xin giới thiệu phương pháp "Đặc biệt hóa" một số đối tượng trong bài toán để từ công thức đã chứng minh hình thành công thức mới, nhờ những công thức đó ta sẽ giải được một số dạng toán khác.

## I. BÀI TOÁN CƠ BẢN

*Cho tam giác $ABC$, $M$ là trung điểm của cạnh $BC$. Một đường thẳng $d$ cắt cạnh $AB, AC$ và $AM$ lần lượt tại $B', C'$ và $M'$. Chứng minh rằng*

$$\frac{AB}{AB'} + \frac{AC}{AC'} = \frac{2AM}{AM'}. \qquad (1^*)$$

**Lời giải.** (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/08-dac-biet-hoa-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán cơ bản">
  <figcaption>Hình 1</figcaption>
</figure>

Kẻ các tia $Bx, Cy$ song song với $AM$ cắt $d$ lần lượt tại $I, F$.

Dễ thấy tứ giác $IFCB$ là hình thang và

$$BI + CF = 2MM' \qquad (1)$$

Theo hệ quả của định lí Thales ta có

$$\frac{BB'}{AB'} = \frac{BI}{AM'} \Rightarrow \frac{AB}{AB'} = \frac{AM' + BI}{AM'} \qquad (2)$$

$$\frac{CC'}{AC'} = \frac{CF}{AM'} \Rightarrow \frac{AC}{AC'} = \frac{AM' + CF}{AM'} \qquad (3)$$

Từ (1), (2) và (3) suy ra

$$\frac{AB}{AB'} + \frac{AC}{AC'} = \frac{2(AM' + MM')}{AM'} = \frac{2AM}{AM'}. \quad (\text{đpcm}). \blacksquare$$

## II. HÌNH THÀNH CÁC CÔNG THỨC MỚI

- *Khi đường thẳng $d$ đi qua trọng tâm của tam giác $ABC$* thì $M'$ là trọng tâm của tam giác và hệ thức $(1^*)$ trở thành

$$\frac{AB}{AB'} + \frac{AC}{AC'} = 3 \qquad (1.1^*)$$

- *Khi đường thẳng $d$ đi qua đỉnh $B$ và cắt cạnh $AC$ tại $C'$, hoặc $d$ đi qua đỉnh $C$ và cắt cạnh $AB$ tại $B'$*, thì hệ thức $(1^*)$ trở thành

$$\frac{AC}{AC'} + 1 = \frac{2AM}{AM'} \quad \text{hoặc} \quad \frac{AB}{AB'} + 1 = \frac{2AM}{AM'} \qquad (1.2^*)$$

- *Khi đường thẳng $d$ đi qua trung điểm $M$ của cạnh $BC$* thì hệ thức $(1^*)$ trở thành

$$\frac{AB}{AB'} + \frac{AC}{AC'} = 2 \qquad (1.3^*)$$

## III. VẬN DỤNG

### 1. Các bài tính toán, chứng minh

**Thí dụ 1.** *Cho tam giác $ABC$ vuông tại $A$, có $AD$ là đường phân giác góc $BAC$. Chứng minh rằng* $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{\sqrt{2}}{AD}$.

**Lời giải.** (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/08-dac-biet-hoa-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

Dựng $CE \perp AD$ tại $E$ và cắt $AB$ tại $F$. Khi đó tam giác $ACF$ vuông cân và $EC = EF$.

Áp dụng $(1.2^*)$ ta có $1 + \dfrac{AF}{AB} = \dfrac{2AE}{AD}$.

Lại có $AF = AC$; $AE = \dfrac{AC}{\sqrt{2}}$ nên

$$1 + \frac{AC}{AB} = \frac{2AC}{\sqrt{2}AD} \Leftrightarrow \frac{1}{AB} + \frac{1}{AC} = \frac{\sqrt{2}}{AD} \quad (\text{đpcm}). \blacksquare$$

**Thí dụ 2.** *Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$, trung tuyến $BM$, phân giác $CD$ đồng quy. Tính tỉ số $\dfrac{AB}{AC}$.* *(T5/376 – TH&amp;TT)*

**Lời giải.** (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/08-dac-biet-hoa-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

Tam giác $ABC$ có $MA = MC$, áp dụng hệ thức $(1.2^*)$ ta có

$$\frac{BC}{BH} + 1 = \frac{2BM}{BG} \quad \text{và} \quad \frac{BA}{BD} + 1 = \frac{2BM}{BG} \quad \text{suy ra} \quad \frac{BC}{BH} = \frac{BA}{BD} \qquad (1)$$

Theo định lí Thales đảo ta có $DH \parallel AC$. Do đó $\widehat{HDC} = \widehat{DCA} = \widehat{HCD}$, nên tam giác $HCD$ cân tại $H$, suy ra $HD = HC$. Do đó $\triangle BDH = \triangle AHC$ suy ra $BD = AH$.

$$\frac{BH^2}{BD^2} = \frac{BH^2}{AH^2} = \frac{AB^2}{AC^2} \qquad (2)$$

Từ (1) suy ra

$$\frac{BC^2}{BA^2} = \frac{BH^2}{BD^2} \Leftrightarrow \frac{AC^2 + AB^2}{AB^2} = \frac{BH^2}{BD^2} \qquad (3)$$

Đặt $\dfrac{AB}{AC} = x$ ($x > 0$). Từ (2) và (3) ta có $\dfrac{1}{x^2} + 1 = x^2 \Leftrightarrow x^4 - x^2 - 1 = 0$.

Tìm được $x = \sqrt{\dfrac{1 + \sqrt{5}}{2}}$. Vậy $\dfrac{AB}{AC} = \sqrt{\dfrac{1 + \sqrt{5}}{2}}$. $\blacksquare$

**Thí dụ 3.** *Cho tứ giác lồi $ABCD$. Gọi $O$ là trung điểm của cạnh $BC$, $E$ là điểm đối xứng với $D$ qua $O$. Một điểm $M$ di động trên cạnh $AD$, đường thẳng $ME$ cắt $OA$ tại $I$. Qua $I$ kẻ đường thẳng song song với $BC$ cắt $AB, AC$ lần lượt tại $K$ và $H$. Chứng minh rằng*

$$\frac{AB}{AK} + \frac{AC}{AH} - \frac{AD}{AM} \text{ không đổi.}$$

*(T5/325 – TH&amp;TT)*

**Lời giải.** (h. 4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/08-dac-biet-hoa-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

Tam giác $ADE$ có $O$ là trung điểm của $DE$, áp dụng hệ thức $(1.2^*)$ ta có

$$1 + \frac{AD}{AM} = \frac{2AO}{AI} \qquad (1)$$

Tam giác $ACB$ có $KH \parallel BC$ nên

$$\frac{AB}{AK} = \frac{AO}{AI} = \frac{AC}{AH} \Rightarrow \frac{2AO}{AI} = \frac{AB}{AK} + \frac{AC}{AH}.$$

Thay vào (1) ta có $\dfrac{AB}{AK} + \dfrac{AC}{AH} - \dfrac{AD}{AM} = 1$ (không đổi). $\blacksquare$

### 2. Các bài toán bất đẳng thức, tìm GTLN, GTNN

**Thí dụ 4.** *Một đường thẳng đi qua trọng tâm $G$ của tam giác $ABC$ cắt cạnh $AB, AC$ lần lượt tại $P, Q$. Chứng minh rằng* $\dfrac{PB}{PA} \cdot \dfrac{QC}{QA} \le \dfrac{1}{4}$.

*(Câu 3 trong đề thi Olympic Toán của Tây Ban Nha 2/1995)*

**Lời giải.** (h. 5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/08-dac-biet-hoa-h5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 4">
  <figcaption>Hình 5</figcaption>
</figure>

Nối $AG$ cắt $BC$ tại $M$ thì $MB = MC$. Áp dụng hệ thức $(1.1^*)$ vào tam giác $ABC$ ta có

$$\frac{AB}{AP} + \frac{AC}{AQ} = 3 \Leftrightarrow \frac{BP}{AP} + \frac{CQ}{AQ} = 1.$$

Mặt khác, áp dụng BĐT Cauchy cho hai số dương ta có $\dfrac{BP}{AP} + \dfrac{CQ}{AQ} \ge 2\sqrt{\dfrac{BP}{AP} \cdot \dfrac{CQ}{AQ}}$.

Từ đó suy ra $\dfrac{PB}{PA} \cdot \dfrac{QC}{QA} \le \dfrac{1}{4}$.

Đẳng thức xảy ra khi và chỉ khi $\dfrac{BP}{AP} = \dfrac{CQ}{AQ} \Leftrightarrow PQ \parallel BC$. $\blacksquare$

**Thí dụ 5.** *Cho tứ giác lồi $ABCD$. Gọi $E, F$ theo thứ tự là trung điểm của $AD, BC$; $AF$ cắt $BE$ tại $M$; $CE$ cắt $DF$ tại $N$. Tìm giá trị nhỏ nhất của tổng*

$$S = \frac{MA}{MF} + \frac{MB}{ME} + \frac{NC}{NE} + \frac{ND}{NF}.$$

*(T6/352 – TH&amp;TT)*

**Lời giải.** (h. 6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/08-dac-biet-hoa-h6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 5">
  <figcaption>Hình 6</figcaption>
</figure>

Theo giả thiết $ED = EA$, $FC = FB$. Áp dụng hệ thức $(1^*)$ vào các tam giác $FDA$ và $EBC$ ta có

$$\frac{2FE}{FI} = \frac{FD}{FN} + \frac{FA}{FM} \Rightarrow \frac{2IE}{IF} = \frac{ND}{NF} + \frac{MA}{MF} \qquad (1)$$

$$\frac{2EF}{EI} = \frac{EC}{EN} + \frac{EB}{EM} \Rightarrow \frac{2IF}{IE} = \frac{NC}{NE} + \frac{MB}{ME} \qquad (2)$$

Từ (1) và (2) suy ra $S = 2\left(\dfrac{IE}{IF} + \dfrac{IF}{IE}\right) \ge 4$ (BĐT Cauchy). Từ đó $\min S = 4$ khi và chỉ khi $I$ là trung điểm $EF$, tức là tứ giác $ABCD$ là hình bình hành. $\blacksquare$

**Thí dụ 6.** *Cho tam giác nhọn $ABC$ có các đường cao $AH, BI, CK$ và các đường trung tuyến $AL, BM, CN$. Gọi $P = AL \cap BI$; $Q = BM \cap CK$; $R = CN \cap AH$. Chứng minh rằng*

$$\frac{PA}{PL} + \frac{QB}{QM} + \frac{RC}{RN} \ge 6.$$

**Lời giải.** (h. 7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/08-dac-biet-hoa-h7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 6">
  <figcaption>Hình 7</figcaption>
</figure>

Áp dụng hệ thức $(1.2^*)$ ta có

$$1 + \frac{AC}{AI} = \frac{2AL}{AP} \Leftrightarrow \frac{IC}{IA} = \frac{2PL}{PA} \Leftrightarrow \frac{PA}{PL} = \frac{2IA}{IC} \qquad (1)$$

Tương tự có

$$\frac{QB}{QM} = \frac{2KB}{KA} \qquad (2), \qquad \frac{RC}{RN} = \frac{2HC}{HB} \qquad (3)$$

Cộng theo vế của (1), (2) và (3) ta có

$$\frac{PA}{PL} + \frac{QB}{QM} + \frac{RC}{RN} = 2\left(\frac{IA}{IC} + \frac{KB}{KA} + \frac{HC}{HB}\right).$$

Do $AH, BI, CK$ đồng quy nên theo định lí Ceva thì $\dfrac{IA}{IC} \cdot \dfrac{KB}{KA} \cdot \dfrac{HC}{HB} = 1$.

Áp dụng BĐT Cauchy, ta có

$$\frac{IA}{IC} + \frac{KB}{KA} + \frac{HC}{HB} \ge 3\sqrt[3]{\frac{IA}{IC} \cdot \frac{KB}{KA} \cdot \frac{HC}{HB}} = 3.$$

Từ đó suy ra $\dfrac{PA}{PL} + \dfrac{QB}{QM} + \dfrac{RC}{RN} \ge 6$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\blacksquare$

## BÀI TẬP

**1.** Một đường thẳng đi qua trọng tâm $G$ của tam giác $ABC$ cắt các cạnh $AB, AC$ lần lượt tại $E$ và $F$. Xác định vị trí của $E$ sao cho tổng $AE + AF$ đạt giá trị nhỏ nhất.

**2.** Cho tứ giác lồi $ABCD$. Gọi $I, J$ lần lượt là trung điểm của $AB, CD$; $P$ là điểm bất kì của đoạn thẳng $IJ$. Một đường thẳng qua $P$ cắt các đoạn thẳng $AD, AC, BD, BC$ lần lượt tại $M, N, R, S$. Chứng minh rằng

$$\frac{MA}{MD} + \frac{NA}{NC} + \frac{RB}{RD} + \frac{SB}{SC} \ge 4 \cdot \frac{PI}{PJ}.$$

**3.** Cho tam giác $ABC$, $M$ là trung điểm của cạnh $BC$. Trên các đường thẳng $AB, AC, AM$ lần lượt lấy các điểm $B', C', M'$ sao cho $\overrightarrow{AB'} = \alpha\overrightarrow{AB}$, $\overrightarrow{AC'} = \beta\overrightarrow{AC}$, $\overrightarrow{AM'} = \gamma\overrightarrow{AM}$ ($\alpha\beta\gamma \ne 0$). Chứng minh rằng $B', C', M'$ thẳng hàng khi và chỉ khi $\dfrac{1}{\alpha} + \dfrac{1}{\beta} = \dfrac{2}{\gamma}$.

**4.** Cho tam giác $ABC$, điểm $M$ trên đường thẳng $BC$ sao cho $\overrightarrow{MB} = k\overrightarrow{MC}$ ($k \ne 1$). Lấy các điểm $B', C', M'$ lần lượt trên các đường thẳng $AB, AC, AM$ sao cho $\overrightarrow{AB'} = \alpha\overrightarrow{AB}$, $\overrightarrow{AC'} = \beta\overrightarrow{AC}$, $\overrightarrow{AM'} = \gamma\overrightarrow{AM}$ với ($\alpha\beta\gamma \ne 0$). Chứng minh rằng ba điểm $B', C', M'$ thẳng hàng khi và chỉ khi $\dfrac{1 - k}{\gamma} = \dfrac{1}{\alpha} - \dfrac{k}{\beta}$.
