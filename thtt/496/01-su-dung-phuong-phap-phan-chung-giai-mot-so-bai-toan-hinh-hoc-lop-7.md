---
layout: thtt_article
title: "Sử dụng phương pháp phản chứng giải một số bài toán hình học lớp 7"
slug: 01-su-dung-phuong-phap-phan-chung-giai-mot-so-bai-toan-hinh-hoc-lop-7
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, TP. Hải Phòng)"
issue: 496
month: "10"
year: 2018
magazine_pages: "1–5"
pages: [2, 3, 4, 5, 6]
lang: vi
permalink: /thtt/496/01-su-dung-phuong-phap-phan-chung-giai-mot-so-bai-toan-hinh-hoc-lop-7/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Trong chương trình hình học lớp 7 có một số bài toán mà việc chứng minh trực tiếp dài, phải kẻ thêm hình hoặc không chứng minh được. Do đó dựa vào việc đo đạc, dự đoán sau đó dùng phương pháp phản chứng để giải các bài toán đó. Phương pháp phản chứng là phương pháp chứng minh gián tiếp, giúp cho học sinh có tư duy trong toán học cũng như trong thực tế.

**Các bước của phương pháp phản chứng:**
- **Bước 1** *(Phủ định kết luận)*: Giả sử có điều trái với kết luận bài toán.
- **Bước 2** *(Đưa đến mâu thuẫn)*: Kết hợp điều giả sử với giả thiết bài toán ta suy ra một điều mâu thuẫn với giả thiết hay với các kiến thức đã học.
- **Bước 3** *(Khẳng định kết luận)*: Vậy kết luận của bài toán là đúng.

## I. Dựa vào kết luận của bài toán phủ định kết luận

**Bài toán 1.** *Cho $\triangle ABC$ vuông tại $A$, $AM$ là đường trung tuyến. Chứng minh $AM = \dfrac{1}{2}BC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-01-bai1-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 giải Bài toán 1">
<figcaption>Hình vẽ Bài toán 1 (Cách 1).</figcaption>
</figure>

**Lời giải.**
- **Cách 1.** Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MA = MD$. Khi đó $\triangle MAB = \triangle MDC$ (c.g.c) $\Rightarrow \widehat{MAB} = \widehat{MDC}$. Mà hai góc này ở vị trí so le trong $\Rightarrow AB \parallel CD$, lại có $AB \perp AC \Rightarrow CD \perp AC$. Xét $\triangle ACB$ và $\triangle CAD$ có $AC$ chung, $AB = CD$, $\widehat{BAC} = \widehat{DCA} = 90^\circ \Rightarrow \triangle ACB = \triangle CAD$ (c.g.c). Suy ra $BC = AD = 2AM \Rightarrow AM = \dfrac{1}{2}BC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-02-bai1-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 giải Bài toán 1">
<figcaption>Hình vẽ Bài toán 1 (Cách 2).</figcaption>
</figure>

- **Cách 2.** Gọi $I$ là trung điểm của $AC$. Khi đó $MI$ là đường trung bình $\triangle ABC \Rightarrow MI \parallel AB$, mà $AB \perp AC \Rightarrow MI \perp AC$, $IA = IC$, suy ra $\triangle AMC$ cân tại $M$. Do đó $AM = MC = MB \Rightarrow AM = \dfrac{1}{2}BC$.
- **Cách 3 (Phản chứng).** Giả sử $AM < \dfrac{1}{2}BC \Rightarrow AM < MC = MB$. Trong $\triangle AMC$, $AM < MC \Rightarrow \widehat{C} < \widehat{CAM}$. Trong $\triangle AMB$, $AM < MB \Rightarrow \widehat{B} < \widehat{BAM}$. Do đó $\widehat{B} + \widehat{C} < \widehat{BAC}$, mà $\widehat{B} + \widehat{C} + \widehat{BAC} = 180^\circ \Rightarrow \widehat{BAC} > 90^\circ$ (trái giả thiết). Lập luận tương tự giả sử $AM > \dfrac{1}{2}BC$ ta có $\widehat{BAC} < 90^\circ$ (trái giả thiết). Suy ra $AM = \dfrac{1}{2}BC$.

**Nhận xét.** Cách 3 không cần vẽ thêm hình mà vẫn lập luận giải được. Dựa vào cách 3, ta chứng minh được: *Cho $\triangle ABC$ với đường trung tuyến $AM$. a) $\widehat{BAC} > 90^\circ \Leftrightarrow AM < \dfrac{1}{2}BC$; b) $\widehat{BAC} < 90^\circ \Leftrightarrow AM > \dfrac{1}{2}BC$.*

---

**Bài toán 2.** *Ở miền trong hình vuông $ABCD$ dựng tam giác $AFB$ cân ở $F$ có góc ở đáy là $15^\circ$. Chứng minh $\triangle CFD$ là tam giác đều.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-03-bai2-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 (phản chứng) cho Bài toán 2">
<figcaption>Hình vẽ Bài toán 2 (Cách 1).</figcaption>
</figure>

**Lời giải.**
- **Cách 1 (Phản chứng).** Ta có $\triangle AFD = \triangle BFC$ (c.g.c) $\Rightarrow FD = FC = b$, $\widehat{AFD} = \widehat{BFC} = \alpha$. Gọi cạnh hình vuông là $a$. Giả sử $a > b$ (1). Trong $\triangle AFD$ có $AD > DF \Rightarrow \alpha > 75^\circ$. Lại có $\widehat{AFB} = 150^\circ$ nên $\widehat{DFC} < 360^\circ - (75^\circ + 75^\circ + 150^\circ) = 60^\circ$. Xét $\triangle DFC$ cân tại $F$ có $\widehat{DFC} < 60^\circ \Rightarrow \widehat{FDC} = \widehat{FCD} > 60^\circ > \widehat{DFC} \Rightarrow CF > CD \Rightarrow b > a$ (2), mâu thuẫn với (1). Tương tự $a < b$ cũng mâu thuẫn. Vậy $a = b \Rightarrow \triangle CFD$ đều.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-04-bai2-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 cho Bài toán 2">
<figcaption>Hình vẽ Bài toán 2 (Cách 2).</figcaption>
</figure>

- **Cách 2.** Vẽ $\triangle AFK$ đều với $D, K$ cùng phía bờ $AF$. Ta có $\widehat{DAF} = 75^\circ \Rightarrow \widehat{DAK} = 15^\circ$. Suy ra $\triangle AKD = \triangle AFB$ (c.g.c) $\Rightarrow \widehat{AKD} = 150^\circ \Rightarrow \widehat{DKF} = 150^\circ \Rightarrow \triangle AKD = \triangle FKD$ (c.g.c) $\Rightarrow DF = AD = CD$, nên $DF = CD = CF \Rightarrow \triangle CFD$ đều.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-05-bai2-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 cho Bài toán 2">
<figcaption>Hình vẽ Bài toán 2 (Cách 3).</figcaption>
</figure>

- **Cách 3.** Vẽ $\triangle ABK$ đều với $K, F$ khác phía bờ $AB$. Khi đó $FK$ là trung trực của $AB$, $\widehat{BFK} = 75^\circ$, $\widehat{KBF} = 75^\circ \Rightarrow \triangle KBF$ cân tại $K \Rightarrow KF = KB = CD$. Lại có $\triangle BFK = \triangle BFC \Rightarrow KF = CF$, nên $DF = CD = CF \Rightarrow \triangle CFD$ đều.

---

**Bài toán 3.** *Tam giác $ABC$ có ba góc nhọn, đường cao $AH$, đường trung tuyến $BI$, đường phân giác $CK$ cắt nhau tại ba điểm phân biệt $D, E, F$. Chứng minh $\triangle DEF$ không thể là tam giác đều.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-06-bai3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 chứng minh tam giác DEF không đều">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.** Giả sử $\triangle DEF$ đều, ta có $\widehat{CDH} = 60^\circ \Rightarrow \widehat{HCD} = 30^\circ$. Vì $CK$ là phân giác $\widehat{ACB}$ nên $\widehat{ACD} = 30^\circ$. Ta có $\widehat{CFI} = \widehat{DFE} = 60^\circ$. Xét $\triangle CFI$ có $\widehat{CFI} = 60^\circ,\ \widehat{FCI} = 30^\circ \Rightarrow \widehat{CIF} = 90^\circ$ hay $BI \perp AC$. Tam giác $ABC$ có $BI$ vừa là đường cao vừa là trung tuyến nên cân tại $B$, mà $\widehat{ACB} = 60^\circ$ nên $\triangle ABC$ đều. Từ đó $AH, BI, CK$ đồng quy hay $D, E, F$ trùng nhau (trái giả thiết). Vậy $\triangle DEF$ không đều.

---

**Bài toán 4.** *Cho $\triangle ABC$ có hai đường phân giác $BB'$ và $CC'$ bằng nhau. Chứng minh $\triangle ABC$ cân.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-07-bai4.svg' | relative_url }}" alt="Hình vẽ định lý Steiner-Lehmus (Bài toán 4)">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.** Từ $C'$ kẻ đường thẳng song song $BB'$, từ $B'$ kẻ đường thẳng song song $AB$, cắt nhau tại $D$. Ta có $BB' = C'D = CC' \Rightarrow \triangle CC'D$ cân tại $C' \Rightarrow \widehat{C_2} + \widehat{C_3} = \widehat{D_1} + \widehat{D_2}$ (1).

Giả sử $\widehat{ABC} > \widehat{ACB} \Rightarrow \widehat{B_2} > \widehat{C_2}$, mà $\widehat{B_2} = \widehat{D_1} \Rightarrow \widehat{D_1} > \widehat{C_2}$ (2). Từ (1) và (2) suy ra $\widehat{C_3} > \widehat{D_2} \Rightarrow CB' < DB' = BC'$. Xét $\triangle BCC'$ và $\triangle CBB'$ có $BC$ chung, $BB' = CC'$, $CB' < BC' \Rightarrow \widehat{B_1} < \widehat{C_1} \Rightarrow \widehat{ABC} < \widehat{ACB}$ (trái giả thiết). Tương tự $\widehat{ABC} < \widehat{ACB}$ cũng vô lý. Vậy $\widehat{ABC} = \widehat{ACB}$, nên $\triangle ABC$ cân tại $A$.

---

**Bài toán 5.** *Cho điểm $O$ nằm trong $\triangle ABC$. Gọi $O_1, O_2, O_3$ thứ tự là giao điểm các đường phân giác trong của các tam giác $OAB, OAC, OBC$. Biết khoảng cách từ $O_1$ và $O_2$ đến $OA$ bằng khoảng cách từ $O_3$ đến $OB$.*
a) Chứng minh nếu $O$ là giao điểm ba đường phân giác của $\triangle ABC$ thì $\triangle ABC$ đều.
b) Kết quả còn đúng khi $O$ là trọng tâm $\triangle ABC$ hoặc $O$ là trực tâm $\triangle ABC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-08-bai5a.svg' | relative_url }}" alt="Hình vẽ Bài toán 5a khi O là tâm nội tiếp">
<figcaption>Hình vẽ Bài toán 5a.</figcaption>
</figure>

**Lời giải.**
a) Hạ $O_1I \perp OA,\ O_2I' \perp OA$. Do $\widehat{O_1AI} = \dfrac{1}{2}\widehat{BAO} = \dfrac{1}{2}\widehat{CAO} = \widehat{O_2AI'}$ và $O_1I = O_2I'$ nên $\triangle O_1AI = \triangle O_2AI' \Rightarrow AI = AI' \Rightarrow I \equiv I'$, suy ra $O_1, I, O_2$ thẳng hàng. Tương tự $O_1, K, O_3$ và $O_2, H, O_3$ thẳng hàng và $\triangle O_1O_2O_3$ đều, kéo theo $\widehat{AOB} = \widehat{AOC} = \widehat{BOC} = 120^\circ \Rightarrow AB = AC = BC \Rightarrow \triangle ABC$ đều.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-09-bai5b-truc-tam.svg' | relative_url }}" alt="Hình vẽ Bài toán 5b khi O là trực tâm">
<figcaption>Hình vẽ Bài toán 5b (trường hợp trực tâm).</figcaption>
</figure>

b) - *Trường hợp $O$ là trực tâm $\triangle ABC$:* Hạ $O_1E \perp AB,\ O_2F \perp AC$. Ta có $\widehat{ABO} = \widehat{ACO} \Rightarrow \widehat{EBO_1} = \widehat{FCO_2}$ và $O_1E = O_2F \Rightarrow BE = CF$. Giả sử $AB < AC \Rightarrow AE < AF \Rightarrow \widehat{EAO_1} > \widehat{FAO_2} \Rightarrow \widehat{BAO} > \widehat{CAO}$. Vì $AO \perp BC$ nên $\widehat{ABC} < \widehat{ACB} \Rightarrow AC < AB$ (mâu thuẫn). Tương tự $AB > AC$ vô lý, nên $AB = AC$. Tương tự $AB = BC$, vậy $\triangle ABC$ đều.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-10-bai5b-trong-tam.svg' | relative_url }}" alt="Hình vẽ Bài toán 5b khi O là trọng tâm">
<figcaption>Hình vẽ Bài toán 5b (trường hợp trọng tâm).</figcaption>
</figure>

- *Trường hợp $O$ là trọng tâm $\triangle ABC$:* Khi đó $S_{AOB} = S_{AOC} = S_{BOC} = \dfrac{1}{3}S_{ABC}$. Vì bán kính đường tròn nội tiếp ba tam giác này bằng nhau ($= r$) nên chu vi của chúng bằng nhau: $OA + OB + AB = OA + OC + AC = OB + OC + BC$ (1). Nếu $AB < AC$ thì $\widehat{M_1} < \widehat{M_2} \Rightarrow OB < OC$, suy ra $OA + OB + AB < OA + OC + AC$ (mâu thuẫn với (1)). Tương tự $AB > AC$ vô lý, nên $AB = AC = BC \Rightarrow \triangle ABC$ đều.

## II. Dự đoán kết quả bài toán, sau đó sử dụng phương pháp phản chứng

**Bài toán 6.** *Cho $\triangle ABC$ đều với đường cao $AH$. Trên tia $HC$ lấy điểm $D$ sao cho $HD = HA$. Trên nửa mặt phẳng bờ $BD$ không chứa $A$, vẽ tia $Dx$ sao cho $\widehat{BDx} = 15^\circ$, tia $Dx$ cắt tia $AB$ ở $E$. So sánh độ dài hai đoạn thẳng $HD$ và $HE$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-11-bai6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6">
<figcaption>Hình vẽ Bài toán 6.</figcaption>
</figure>

**Lời giải.** Ta có $\widehat{EBD} = 120^\circ,\ \widehat{BDE} = 15^\circ \Rightarrow \widehat{BED} = 45^\circ$ (1). Giả sử $HD < HE \Rightarrow \widehat{HED} < \widehat{HDE} = 15^\circ$. Do $HD = HA$ nên $HA < HE \Rightarrow \widehat{HEA} < \widehat{HAE} = 30^\circ$. Cộng lại được $\widehat{BED} < 45^\circ$ (2), mâu thuẫn với (1). Tương tự $HD > HE$ cũng mâu thuẫn. Vậy $HD = HE$.

---

**Bài toán 7.** *Cho $\triangle ABC$ có $\widehat{BAC} = 90^\circ,\ \widehat{ABC} = 50^\circ$. Dựng $\triangle BCD$ với $\widehat{DCB} = \widehat{DBC} = 30^\circ$ sao cho điểm $D$ nằm ngoài $\triangle ABC$. Hai đường thẳng $AB$ và $CD$ cắt nhau tại $E$. Hai đường thẳng $AC$ và $BD$ cắt nhau tại $F$. Tính số đo các góc $\widehat{AEF}$ và $\widehat{AFE}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-12-bai7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7">
<figcaption>Hình vẽ Bài toán 7.</figcaption>
</figure>

**Lời giải.** Trong $\triangle DEF$ kẻ phân giác các góc $E, F$ cắt nhau tại $H$, thì $DH$ là phân giác $\widehat{EDF}$. Tính góc được $\widehat{AEC} = 20^\circ,\ \widehat{AFB} = 10^\circ,\ \widehat{D_1} = \widehat{D_2} = \widehat{D_3} = \widehat{D_4} = 60^\circ$. Giả sử $DH > DB$: suy ra $\widehat{DEH} > \widehat{DEB} = 20^\circ \Rightarrow \widehat{AEF} > 60^\circ$ và $\widehat{DFH} > \widehat{DFC} = 10^\circ \Rightarrow \widehat{AFE} > 30^\circ$, dẫn đến $\widehat{AEF} + \widehat{AFE} > 90^\circ$ (vô lí). Tương tự $DH < DB$ cũng vô lí. Vậy $DH = DB = DC \Rightarrow \widehat{AEF} = 60^\circ,\ \widehat{AFE} = 30^\circ$.

---

**Bài toán 8.** *Tam giác $ABC$ có đường trung tuyến $BM$ và phân giác $CD$ cắt nhau tại $K$ sao cho $KB = KC$, biết $\widehat{BAC} = 105^\circ$. Tính số đo $\widehat{ABC}$ và $\widehat{ACB}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/figures/hinh-13-bai8.svg' | relative_url }}" alt="Hình vẽ Bài toán 8">
<figcaption>Hình vẽ Bài toán 8.</figcaption>
</figure>

**Lời giải.** Dựng $AH \perp BC$, nối $H$ với $M$ thì $MH = MA = MC$. Khi đó $\widehat{MHC} = \widehat{MCH} = 2\widehat{BCK} = 2\widehat{KBC}$ (vì $KB = KC$). Mặt khác $\widehat{MHC} = \widehat{KBC} + \widehat{HMB} \Rightarrow \widehat{KBC} = \widehat{HMB} \Rightarrow \triangle HBM$ cân tại $H \Rightarrow MH = HB$.

Giả sử $HA > HB \Rightarrow \widehat{BAH} < 45^\circ \Rightarrow \widehat{CAH} > 60^\circ$. Vì $\triangle AHM$ cân tại $M$ nên $\widehat{AMH} < 60^\circ \Rightarrow HA < MH = HB$ (mâu thuẫn). Tương tự $HA < HB$ cũng mâu thuẫn. Vậy $HA = HB \Rightarrow \triangle AHB$ vuông cân tại $H$, suy ra $\widehat{ABC} = 45^\circ,\ \widehat{ACB} = 30^\circ$.

## III. Một số bài toán tương tự

- **Bài toán 9.** Cho $\triangle ABC$ vuông tại $A$, có $\widehat{ABC} = 75^\circ$. Trên cạnh $AC$ lấy điểm $D$ sao cho đường thẳng đi qua $D$ vuông góc với $BD$ cắt cạnh $BC$ tại $E$ thỏa mãn $DE = 2DA$. Tính số đo $\widehat{ADB}$.
- **Bài toán 10.** Cho $\triangle ABC$ có $\widehat{B} = 45^\circ,\ \widehat{C} = 60^\circ$. Trên cạnh $AB$ lấy điểm $E$ sao cho $\widehat{ACE} = 45^\circ$. Chứng minh rằng $EA = 2EB$.
- **Bài toán 11.** Cho $\triangle ABC$ cân tại $A$. Điểm $M$ nằm bên trong tam giác sao cho $\widehat{AMB} < \widehat{AMC}$, điểm $N$ nằm giữa $A$ và $M$. Chứng minh rằng $\widehat{ANB} < \widehat{ANC}$.
- **Bài toán 12.** Tam giác $ABC$ có ba góc nhọn, các đường phân giác $AD$, trung tuyến $BM$ và đường cao $CH$ đồng quy. Chứng minh rằng $\widehat{BAC} > 45^\circ$.
- **Bài toán 13.** Cho $\triangle ABC$ có $\widehat{A} = 80^\circ,\ AB = AC$. Lấy điểm $D$ ở trong $\triangle ABC$ sao cho $\widehat{DBC} = 20^\circ,\ \widehat{DCB} = 40^\circ$. Qua $D$ kẻ đường thẳng vuông góc với $AC$ cắt $BC$ tại $F$. Lấy điểm $E$ sao cho $BD$ là trung trực của $EF$. Chứng minh rằng $\triangle ADE$ đều.
- **Bài toán 14.** Cho $\triangle ABC$ có ba cạnh $a, b, c$ thỏa mãn $a^2 + b^2 > 5c^2$. Chứng minh rằng $c$ là cạnh nhỏ nhất của tam giác.
