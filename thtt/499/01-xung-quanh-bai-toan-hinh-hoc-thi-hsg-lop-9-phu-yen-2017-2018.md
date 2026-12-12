---
layout: thtt_article
title: "Xung quanh bài toán hình học trong kỳ thi chọn học sinh giỏi lớp 9, tỉnh Phú Yên, năm học 2017 – 2018"
slug: 01-xung-quanh-bai-toan-hinh-hoc-thi-hsg-lop-9-phu-yen-2017-2018
section: "Dành cho Trung học Cơ sở"
author: "Đỗ Quang Minh (GV THCS Đinh Tiên Hoàng, An Cư, Tuy An, Phú Yên)"
issue: 499
month: "01"
year: 2019
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/499/01-xung-quanh-bai-toan-hinh-hoc-thi-hsg-lop-9-phu-yen-2017-2018/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Với nhiều năm giảng dạy và trực tiếp bồi dưỡng đội tuyển học sinh giỏi (HSG) môn Toán, chúng tôi nhận thấy rằng: đa số các em thường hay thỏa mãn khi giải ra một bài tập nào đó (đặc biệt là bài Toán thi HSG) mà ít chịu tìm tòi, nghiên cứu, khai thác, ... để tìm ra nhiều điều thú vị còn tiềm ẩn từ bài toán ban đầu. Vì vậy khi dạy cho học sinh (đặc biệt là dạy bồi dưỡng HSG), chúng tôi thường đưa ra nhiều ý tưởng khác nhau xung quanh từ bài toán ban đầu để các em thấy được những kết quả thú vị khác. Chúng ta hãy bắt đầu từ bài toán sau.

**Bài toán** *(Trích đề thi chọn HSG Tỉnh Phú Yên, năm học 2017 – 2018)*. *Cho tam giác $ABC$ vuông cân tại $A$. Điểm $M$ chuyển động trên cạnh $BC$ ($M$ khác $B, C$). Gọi $H, K$ lần lượt là hình chiếu vuông góc của $M$ lên $AB, AC$. Vẽ các đường tròn $(H; HM)$ và $(K; KM)$.*

*a) Chứng minh rằng hai đường tròn $(H)$ và $(K)$ luôn cắt nhau.*

*b) Gọi $N$ là giao điểm thứ hai của hai đường tròn $(H)$ và $(K)$. Chứng minh rằng $MN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-01-phu-yen-cach1.svg' | relative_url }}" alt="Hình vẽ Cách 1 bài toán hình học Phú Yên">
<figcaption>Hình vẽ Cách 1.</figcaption>
</figure>

**Lời giải.** a) Không mất tính tổng quát, giả sử $MK < MH$ (trường hợp $MK > MH$ thì chứng minh tương tự). Xét $\triangle MHK$ có:

$$MH - MK < HK < MH + MK.$$

Suy ra $(H)$ và $(K)$ cắt nhau.

b) **Cách 1.** Qua $B$ kẻ đường thẳng vuông góc với $AB$ cắt $KM$ tại $D$, cắt $NM$ tại $E$.

Xét $\triangle KMH$ và $\triangle EDM$ có: $MH = MD$; $\widehat{KMH} = \widehat{EDM} = 90^\circ$; $\widehat{KHM} = \widehat{EMD} \ (= \widehat{NMK})$.

Suy ra $\triangle KMH = \triangle EDM$ (g.c.g) $\Rightarrow MK = DE \Rightarrow BE = BD + DE = HB + AH = AB$ (không đổi).

Do đó $BE$ không đổi, hay $MN$ luôn đi qua điểm cố định $E$.

**Nhận xét:** Xung quanh bài toán này, chúng tôi nhận thấy có nhiều điều thú vị sau.

### 1. Tìm nhiều lời giải khác nhau

- Câu a) tuy đơn giản nhưng để làm được thì học sinh phải nhớ được bất đẳng thức liên hệ giữa đoạn nối tâm và giá trị tuyệt đối của hiệu hai bán kính, tổng độ dài hai bán kính (có thể các em sẽ quên bất đẳng thức hiệu hai bán kính).
- Từ câu a), ta có $HK \perp MN$. Đến đây thì chúng ta có rất nhiều sự lựa chọn lời giải cho câu b). Cụ thể ta có các cách giải khác nhau sau:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-02-phu-yen-cach2.svg' | relative_url }}" alt="Hình vẽ Cách 2 dựng hình vuông ABEC">
<figcaption>Hình vẽ Cách 2.</figcaption>
</figure>

- **Cách 2.** Dựng hình vuông $ABEC$ thì điểm $E$ cố định. Ta sẽ chứng minh $MN$ đi qua $E$. Thật vậy, gọi $D$ là giao điểm của $KM$ và $BE$. Từ các hình vuông $ABEC, MHBD$ và các hình chữ nhật $AHMK, ABDK$. Ta có

$$MH = MD; \quad MK = DE; \quad \widehat{KMH} = 90^\circ = \widehat{EDM}$$

$$\Rightarrow \triangle KMH = \triangle EDM \text{ (c.g.c)}$$

$$\Rightarrow \widehat{KHM} = \widehat{EMD},$$

kết hợp với $\widehat{KHM} = \widehat{KMN}$ (cùng phụ với $\widehat{NMH}$) $\Rightarrow \widehat{KMN} = \widehat{DME}$. Suy ra ba điểm $N, M, E$ thẳng hàng (do ba điểm $K, M, D$ thẳng hàng). Điều này chứng tỏ đường thẳng $MN$ luôn đi qua điểm cố định $E$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-03-phu-yen-cach3.svg' | relative_url }}" alt="Hình vẽ Cách 3 dựng đường tròn (O) ngoại tiếp tam giác ABC">
<figcaption>Hình vẽ Cách 3.</figcaption>
</figure>

- **Cách 3.** Dựng đường tròn $(O)$ ngoại tiếp $\triangle ABC$ thì đường tròn $(O)$ cố định và có đường kính là cạnh $BC$. Gọi $E$ là giao điểm của $MN$ với $(O)$ ($E$ nằm trên nửa mặt phẳng bờ $BC$ không chứa điểm $N$). Ta sẽ chứng minh điểm $E$ cố định. Thật vậy, dễ thấy các góc $\widehat{MNB}, \widehat{MNC}$ là các góc nhọn nên ta có:

$$\widehat{ENB} = \widehat{MNB} = \frac{1}{2}\widehat{MHB} = 45^\circ;$$

$$\widehat{ENC} = \widehat{MNC} = \frac{1}{2}\widehat{MKC} = 45^\circ$$

$$\Rightarrow \widehat{BNC} = \widehat{ENB} + \widehat{ENC} = 90^\circ.$$

Suy ra điểm $N$ thuộc đường tròn $(O)$ đường kính $BC$. Do đó: $\text{sđ}\wideparen{BE} = 2\widehat{ENB} = 2 \cdot 45^\circ = 90^\circ \Rightarrow E$ là điểm chính giữa cung $\wideparen{BC}$. Suy ra điểm $E$ cố định.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-04-phu-yen-cach4.svg' | relative_url }}" alt="Hình vẽ Cách 4 lấy E đối xứng với A qua BC">
<figcaption>Hình vẽ Cách 4.</figcaption>
</figure>

- **Cách 4.** Gọi $E$ là điểm đối xứng của điểm $A$ qua cạnh $BC$ thì điểm $E$ cố định. Bây giờ ta sẽ chứng minh đường thẳng $MN$ luôn đi qua $E$. Thật vậy, gọi $D$ là giao điểm của đoạn thẳng $HK$ với đường tròn $(K)$. Ta có $D$ là điểm chính giữa của cung $\wideparen{MN}$ đối với đường tròn $(K)$ (vì $HK \perp MN$). Kết hợp với tứ giác $AHMK$ là hình chữ nhật ta có:

$$\widehat{MAB} = \widehat{MKH} = \widehat{MKD} = \text{sđ}\wideparen{MD} = \frac{1}{2}\text{sđ}\wideparen{MDN} = \widehat{MCN}.$$

Lại có: $\widehat{ABM} = 45^\circ = \widehat{MNC}$.

Từ đó suy ra $\widehat{AMB} = \widehat{CMN} \Rightarrow \widehat{BME} = \widehat{CMN}$ (vì $A$ và $E$ đối xứng nhau qua $BC$ nên $\widehat{AMB} = \widehat{BME}$), do đó ba điểm $N, M, E$ thẳng hàng. Vậy đường thẳng $MN$ luôn đi qua điểm cố định $E$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-05-phu-yen-cach5.svg' | relative_url }}" alt="Hình vẽ Cách 5 dùng hệ trục tọa độ xAy">
<figcaption>Hình vẽ Cách 5.</figcaption>
</figure>

- **Cách 5** *(Dùng phương pháp đại số)*. Vì $MH + MK = AB = a$ (không đổi), nên ta lập hệ trục tọa độ vuông góc $xAy$ có trục hoành chứa $Ax$ và trục tung chứa $Ay$. Không mất tính tổng quát, giả sử $a = 1$. Đặt tọa độ các điểm $B(1; 0), C(0; 1)$. Do đó, nếu $H(m; 0)$ thì $K(0; 1-m)$; $M(m; 1-m)$, với $m \ne 0$ và $m \ne 1$.

Khi đó phương trình đường thẳng $HK$ có dạng:

$$y = -\frac{1-m}{m}x + 1 - m.$$

$\Rightarrow$ PT đường thẳng $MN$ (đường thẳng $(\Delta_m)$ đi qua $M$ và vuông góc với đường thẳng $HK$) là:

$$y = \frac{m}{1-m}x + \frac{1-2m}{1-m} \Leftrightarrow m(x+y-2) + (1-y) = 0, \quad \text{với } m \ne 0; m \ne 1.$$

Vậy họ đường thẳng $(\Delta_m)$ đi qua $M$ và vuông góc với đường thẳng $HK$ luôn đi qua điểm cố định $E$ có tọa độ là nghiệm của hệ PT

$$\begin{cases} x + y - 2 = 0 \\ 1 - y = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1. \end{cases}$$

*Chú ý.* Khi vận dụng phương pháp này, chúng ta cần biết rằng:
- Phương trình họ đường thẳng $(\Delta_m)$ có dạng $m \cdot f(x, y) + h(x, y) = 0$. Khi đó họ đường thẳng $(\Delta_m)$ luôn đi qua điểm cố định có tọa độ là nghiệm của hệ PT $\begin{cases} f(x, y) = 0 \\ h(x, y) = 0. \end{cases}$
- Hai đường thẳng $(d): y = ax + b$, $(d'): y = a'x + b'$ vuông góc với nhau $\Leftrightarrow a \cdot a' = -1$.

### 2. Khai thác bài toán ban đầu

Mỗi cách giải có một hướng phát triển bài toán. Bởi lẽ đằng sau những cách giải khác nhau thì chúng ta sẽ tìm thấy nhiều kết quả thú vị đang tiềm ẩn từ bài toán ban đầu. Chẳng hạn, từ bài toán đã cho ta còn có các bài toán sau:

**1.** Khi $M$ chuyển động trên cạnh $BC$. Chứng minh rằng:
a) $AN \parallel HK$.
b) Điểm $N$ luôn chuyển động trên một đường cố định.
c) Các tiếp tuyến tại $B, C$ (của các đường tròn $(H), (K)$) và đường thẳng $MN$ đồng quy tại một điểm.
d) Tích $EM \cdot EN$ không đổi (với $E$ là điểm cố định mà đường thẳng $MN$ luôn đi qua).
e) Các đường thẳng $HN, KN$ lần lượt là tiếp tuyến của các đường tròn $(K; KM), (H; HM)$.

**2.** Tìm vị trí của điểm $M$ trên cạnh $BC$ để độ dài các đoạn thẳng $MN$ lớn nhất, $HK$ nhỏ nhất?

**3.** Tính số đo góc $\widehat{ANB}$?

**4.** Gọi $(O)$ là đường tròn ngoại tiếp tam giác $ABC$. Chứng minh rằng các đường tròn $(O), (K; KM), (H; HM)$ cùng đi qua một điểm.

**5.** Gọi $I$ là giao điểm của $HK$ và $MN$. Tìm quỹ tích của điểm $I$ khi $M$ chuyển động trên cạnh $BC$.

*Gợi ý.*
- Từ cách 3, ta có lời giải cho các câu: 1a, 1b, 1e, 2, 3, 4.
- Từ cách 1, ta có lời giải cho các câu: 1c, 1d.
- Từ cách 4, ta có lời giải cho câu 5.

### 3. Xây dựng các bài toán khác nhau từ bài toán ban đầu

Ta nhận thấy rằng chu vi hình chữ nhật $AHMK$ bằng $2AB$ (không đổi) và $MN \perp HK$. Từ đó ta có các bài toán sau:

**Bài 1.** *Cho góc vuông $xAy$. Một hình chữ nhật $AHMK$ có chu vi không đổi, còn các cạnh $AH, AK$ thay đổi nhưng luôn nằm trên các tia $Ax, Ay$. Chứng minh rằng đường thẳng đi qua $M$ và vuông góc với $HK$ luôn đi qua một điểm cố định.*

*Gợi ý.* Đặt $AH + AK = a$ (không đổi). Dựng hình vuông $ABEC$ có cạnh bằng $a$ và hai đỉnh $B, C$ lần lượt thuộc hai tia $Ax, Ay$. Suy ra các đỉnh $A, B, C$ cố định. Từ đó suy ra điểm $E$ cố định. Tương tự như bài toán ban đầu, ta dễ dàng chứng minh đường thẳng đi qua $M$ và vuông góc với $HK$ luôn đi qua điểm cố định $E$.

**Bài 2.** *Cho góc vuông $xAy$. Các điểm $H, K$ theo thứ tự chuyển động trên các tia $Ax, Ay$ sao cho $AH + AK = a$ ($a$ là hằng số dương cho trước). Dựng các đường tròn $(H; AK)$ và $(K; AH)$.*

*a) Chứng minh hai đường tròn $(H)$ và $(K)$ luôn cắt nhau.*

*b) Gọi $M, N$ là các giao điểm của hai đường tròn $(H)$ và $(K)$. Chứng minh rằng đường thẳng $MN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-06-phu-yen-bai2.svg' | relative_url }}" alt="Hình vẽ hướng dẫn Bài 2">
<figcaption>Hình vẽ Bài 2.</figcaption>
</figure>

*Hướng dẫn.* a) Chứng minh tương tự như câu a) của bài toán ban đầu.

b) Gọi $B$ là giao điểm của đường tròn $(H)$ và tia $Ax$. Ta có $AB = AH + HB = a$ (không đổi). Suy ra điểm $B$ cố định. Dựng đường thẳng vuông góc với $AB$ tại $B$, cắt $MN, KM$ lần lượt tại $E, D$. Chứng minh tương tự như bài toán ban đầu, ta được $BE = AB = a$ (không đổi). Do đó $BE$ không đổi, suy ra điểm $E$ cố định. Vậy $MN$ luôn đi qua điểm cố định $E$.

**Bài 3.** *Cho góc vuông $xOy$ và hai điểm $A, B$ lần lượt chuyển động trên hai tia $Ox, Oy$ sao cho $OA + OB = a$ ($a$ là hằng số dương cho trước). Chứng minh rằng đường trung trực của đoạn thẳng $AB$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/figures/hinh-07-phu-yen-bai3.svg' | relative_url }}" alt="Hình vẽ hướng dẫn Bài 3 dựng hình vuông OMEN">
<figcaption>Hình vẽ Bài 3.</figcaption>
</figure>

*Hướng dẫn.* Trên các tia $Ox, Oy$ lần lượt lấy các điểm $M, N$ sao cho $OM = ON = \dfrac{a}{2}$. Khi đó các điểm $M, N$ cố định. Dựng hình vuông $OMEN$, ta có điểm $E$ cố định. Hơn nữa, từ $OA + OB = a$ và kết hợp với hình vuông $OMEN$ ta có $AM = BN$. Từ đó

$$\triangle AME = \triangle BNE \text{ (c.g.c)} \Rightarrow EA = EB.$$

Vậy đường trung trực của đoạn thẳng $AB$ luôn đi qua điểm cố định $E$.

### 4. Đưa ra bài toán để khai thác

Các bạn hãy giải bài toán sau với những ý tưởng: giải bằng nhiều cách, khai thác bài toán, xây dựng các bài toán khác nhau từ bài toán ban đầu.

**Bài toán.** *Cho tam giác $ABC$ vuông cân tại $B$, $M$ là trung điểm $AC$. Qua $C$ kẻ đường thẳng $d$ vuông góc với $BC$. Gọi $Cx$ là tia đối của tia $CB$, $N$ là điểm bất kỳ thuộc $Cx$. Gọi $E$ là giao điểm của $d$ và $AN$, $F$ là giao điểm của $BE$ và $MN$. Chứng minh rằng khi $N$ chuyển động trên $Cx$ thì $F$ luôn thuộc một đường cố định.*
