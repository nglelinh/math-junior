---
layout: thtt_article
title: "Sử dụng kết quả một bài tập hình trong SGK Toán 9 để giải nhiều bài toán khác"
slug: 01-su-dung-ket-qua-mot-bai-tap-hinh-trong-sgk-toan-9-de-giai-nhieu-bai-toan-khac
section: "Dành cho Trung học cơ sở"
author: "Ngô Văn Điềm (GV THCS Lê Ninh, Kinh Môn, Hải Dương)"
issue: 467
month: "05"
year: 2016
magazine_pages: "1–4"
pages: [3, 4, 5, 6]
lang: vi
permalink: /thtt/467/01-su-dung-ket-qua-mot-bai-tap-hinh-trong-sgk-toan-9-de-giai-nhieu-bai-toan-khac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Với nhiều năm trực tiếp giảng dạy học sinh giỏi và học sinh thi vào THPT, tôi thấy rằng lời giải của một số bài tập trong sách giáo khoa tưởng chừng như đơn giản, nhưng sau mỗi lời giải đó đều chứa đựng nhiều điều thú vị, là những "chìa khóa" giúp các em "mở cánh cửa học tốt". Sau đây chúng ta sẽ sử dụng kết quả của một bài tập hình học trong SGK Toán 9 – Tập hai để giải nhiều bài toán khác. Điều này góp phần nâng cao khả năng tư duy hình học cho học sinh lớp 9.*

## I. Cơ sở lí thuyết

**Bài tập 34 (SGK Toán 9, tập hai).** Cho đường tròn $(O)$ và điểm $M$ nằm ngoài đường tròn đó. Qua $M$ kẻ tiếp tuyến $MT$ và cát tuyến $MAB$. Chứng minh $MT^2 = MA \cdot MB$.

**Chứng minh.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-1.svg' | relative_url }}" alt="Hình 1 — Tiếp tuyến MT và cát tuyến MAB">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $\triangle MTA \sim \triangle MBT$ do có chung $\widehat{M}$; $\widehat{MTA} = \widehat{MBT}$ (góc nội tiếp và góc tạo bởi tia tiếp tuyến và dây cung cùng chắn $\overparen{AT}$) suy ra

$$\frac{MT}{MA} = \frac{MB}{MT} \Rightarrow MT^2 = MA \cdot MB.$$

*Nhận xét.* Vì cát tuyến $MAB$ kẻ tùy ý nên đẳng thức $MT^2 = MA \cdot MB$ luôn luôn đúng khi cho cát tuyến $MAB$ quay quanh điểm $M$. Từ đó ta có các tính chất sau:

**Tính chất 1.** (h.2) Cho đường tròn $(O)$ và một điểm $M$ nằm ngoài đường tròn. Qua $M$ kẻ hai cát tuyến khác nhau $MAB$ và $MCD$. Khi đó ta có $MA \cdot MB = MC \cdot MD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-2.svg' | relative_url }}" alt="Hình 2 — Hai cát tuyến MAB và MCD">
  <figcaption>Hình 2</figcaption>
</figure>

**Tính chất 2 (Đảo của bài tập 34 SGK).** Cho đường tròn $(O)$ và điểm $M$ nằm ngoài đường tròn. Qua $M$ kẻ cát tuyến $MAB$. Chứng minh nếu $T$ là một điểm trên $(O)$ và $MT^2 = MA \cdot MB$ thì $MT$ là tiếp tuyến của $(O)$.

**Chứng minh.** (h.1) Ta có $\triangle MTA \sim \triangle MBT$ (do có chung $\widehat{M}$; $MT^2 = MA \cdot MB \Rightarrow \dfrac{MT}{MA} = \dfrac{MB}{MT}$). Suy ra $\widehat{MTA} = \widehat{MBT} \Rightarrow MT$ là tiếp tuyến của $(O)$.

**Tính chất 3.** Nếu hai cạnh bên $AB$ và $CD$ của tứ giác $ABDC$ cắt nhau tại $M$ sao cho $MA \cdot MB = MC \cdot MD$ thì $ABDC$ là tứ giác nội tiếp.

**Chứng minh.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-3.svg' | relative_url }}" alt="Hình 3 — Tứ giác nội tiếp ABDC">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $\triangle MAC \sim \triangle MDB$ do có chung $\widehat{M}$; $\dfrac{MA}{MC} = \dfrac{MD}{MB}$ (do $MA \cdot MB = MC \cdot MD$). Suy ra $\widehat{MAC} = \widehat{MDB}$. Mà $\widehat{MAC} + \widehat{BAC} = 180^\circ$ (hai góc kề bù) suy ra $\widehat{MDB} + \widehat{BAC} = 180^\circ$. Vậy $ABDC$ là tứ giác nội tiếp.

## II. Một số bài toán minh họa

Sau đây chúng ta sẽ sử dụng kết quả của các bài tập và tính chất trên để giải một số bài toán sau.

### 1. Chứng minh hai đoạn thẳng bằng nhau

**Bài toán 1.** *(Trích Câu 3.c đề thi tuyển sinh vào THPT năm 2004–2005, tỉnh Hải Dương)* Cho hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại $A$ và $B$. Tiếp tuyến chung của hai đường tròn về phía nửa mặt phẳng bờ $O_1O_2$ chứa điểm $B$ có tiếp điểm với $(O_1)$ và $(O_2)$ theo thứ tự là $E$ và $F$. Chứng minh đường thẳng $AB$ đi qua trung điểm của $EF$.

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-4.svg' | relative_url }}" alt="Hình 4 — Đường thẳng AB đi qua trung điểm EF">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $K$ là giao điểm của $AB$ và $EF$. Ta có: $KE$ là tiếp tuyến và $KBA$ là cát tuyến của $(O_1)$, theo kết quả Bài tập 34 SGK, ta có

$$KE^2 = KA \cdot KB \quad (1).$$

Tương tự với $(O_2)$ ta có

$$KF^2 = KA \cdot KB \quad (2).$$

Từ $(1)$ và $(2)$ suy ra điều cần chứng minh.

*Nhận xét.* Đây là một phần khó của bài hình trong đề thi, nếu không sử dụng kết quả của Bài tập 34 SGK thì rất khó khăn cho việc phân tích để đi đến lời giải của bài toán này.

Ta tiếp tục sử dụng kết quả của Bài tập 34 SGK để phân tích, giải các bài toán hay và khó sau:

**Bài toán 2.** *(Trích Câu 4 đề thi Học sinh giỏi tỉnh Hải Dương 2003–2004)* Cho hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại $A$ và $B$. Tiếp tuyến chung của $(O_1)$ và $(O_2)$ về phía nửa mặt phẳng bờ $O_1O_2$ chứa điểm $B$ có tiếp điểm với $(O_1)$ và $(O_2)$ theo thứ tự là $C$ và $D$. Qua $A$ kẻ đường thẳng song song với $CD$ cắt $(O_1)$, $(O_2)$ lần lượt tại $M, N$. Tia $CB$ và tia $DB$ cắt đường thẳng $MN$ lần lượt tại $P, Q$; $MC$ cắt $ND$ tại $E$. Chứng minh:
a) $AE$ vuông góc với $CD$;
b) Tam giác $EPQ$ cân tại $E$.

**Lời giải.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 2">
  <figcaption>Hình 5</figcaption>
</figure>

a) Ta có $CD \parallel MN \Rightarrow \widehat{CDE} = \widehat{ANE}$ (đồng vị), mà $\widehat{CDA} = \widehat{AND}$ (góc nội tiếp và góc tạo bởi tia tiếp tuyến và dây cùng chắn $\overparen{DA}$) $\Rightarrow \widehat{CDE} = \widehat{CDA}$.

Tương tự, $\widehat{DCE} = \widehat{DCA}$. Suy ra $\triangle CED = \triangle CAD$ (g.c.g) $\Rightarrow CE = CA$; $DE = DA \Rightarrow CD$ là trung trực của $AE \Rightarrow AE \perp CD$.

b) Gọi $I$ là giao điểm của $AB$ và $CD$, áp dụng Bài tập 34 SGK (kết quả của Bài toán 1 ở trên) ta có

$$IC = ID \quad (1).$$

Do $CD \parallel PQ$ suy ra

$$\frac{ID}{AQ} = \frac{IB}{AB} = \frac{IC}{AP} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $AP = AQ$.

Mặt khác, $PQ \parallel CD$ mà $AE \perp CD \Rightarrow AE \perp PQ$. Do đó $EA$ là đường trung trực của $PQ$, suy ra $\triangle PEQ$ cân tại $E$.

*Nhận xét.* Từ kết quả phần a): $AE \perp CD$ cho ta gợi ý để chứng minh $\triangle PEQ$ cân tại $E$ là cần phải chứng minh $AP = AQ$. Lại thấy $CD \parallel PQ$ nên với $I$ là giao điểm của $AB$ và $CD$ thì cũng phải có $IC = ID$ (định lí Thales). Sẽ thật khó khăn nếu ta không biết sử dụng Bài tập 34 SGK để chứng minh $IC = ID$.

**Bài toán 3.** Từ điểm $A$ ở bên ngoài đường tròn $(O)$ kẻ các tiếp tuyến $AB, AC$ với $(O)$. Gọi $BD$ là dây của $(O)$ song song với $AC$; $E$ là giao điểm của $AD$ (khác $D$) với $(O)$; $I$ là giao điểm của $BE$ và $AC$. Chứng minh $I$ là trung điểm của $AC$.

*Nhận xét.* Để chứng minh $IA = IC$, ta nhận thấy $IC$ là tiếp tuyến và $IEB$ là cát tuyến của $(O)$ nên theo Bài tập 34 SGK thì $IC^2 = IE \cdot IB$. Từ đó có định hướng là ta đi chứng minh $IA^2 = IE \cdot IB$.

**Lời giải.** (h.6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 3">
  <figcaption>Hình 6</figcaption>
</figure>

Theo Bài tập 34 SGK ta có $IC^2 = IE \cdot IB$ $(1)$.

$\triangle IAB \sim \triangle IEA$ do có chung $\widehat{I}$ và $\widehat{IBA} = \widehat{IAE}$ $(= \widehat{BDE})$.

Suy ra $\dfrac{IA}{IE} = \dfrac{IB}{IA} \Rightarrow IA^2 = IE \cdot IB$ $(2)$.

Từ $(1)$, $(2)$ suy ra $IA = IC$, $I$ là trung điểm của $AC$.

**Bài toán 4.** Cho hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau ở $A$ và $B$. Trên tia đối của tia $AB$ lấy điểm $M$, gọi $MC$ và $MD$ lần lượt là tiếp tuyến của $(O_1)$ và $(O_2)$. Chứng minh tam giác $MCD$ cân.

*Nhận xét.* Dự đoán $\triangle MCD$ cân tại $M$. Thật vậy với $(O_1)$ ta thấy $MC$ là tiếp tuyến, $MAB$ là cát tuyến nên $MC^2 = MA \cdot MB$ (theo Bài tập 34 SGK). Tương tự với $(O_2)$ ta có $MD^2 = MA \cdot MB$. Từ đó suy ra điều cần chứng minh.

Đến đây ta thấy khá quen thuộc với phương pháp sử dụng kết quả của Bài tập 34 SGK.

**Bài toán 5.** Cho hai đường tròn $(O_1)$ và $(O_2)$ tiếp xúc ngoài tại $K$, có tiếp tuyến chung ngoài $AD$ ($A$ trên $(O_1)$, $D$ trên $(O_2)$). Kẻ đường kính $AB$ của $(O_1)$, từ $B$ kẻ tiếp tuyến $BM$ với $(O_2)$. Chứng minh $AB = BM$.

*Nhận xét.* Đường tròn $(O_2)$ với $BM$ là tiếp tuyến; ta chứng minh được $B, K, D$ thẳng hàng. Áp dụng hệ thức trong $\triangle ADB$ vuông tại $A$ ta được $BA^2 = BK \cdot BD$.

**Lời giải.** (h.7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-7.svg' | relative_url }}" alt="Hình 7 — Bài toán 5">
  <figcaption>Hình 7</figcaption>
</figure>

Kẻ tiếp tuyến chung trong tại $K$ cắt $AD$ tại $E$, ta có $EA = EK = ED \Rightarrow \triangle AKD$ vuông tại $K \Rightarrow \widehat{AKD} = 90^\circ$. Lại có $\widehat{AKB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O_1)$). Suy ra $\widehat{AKD} + \widehat{AKB} = 180^\circ \Rightarrow B, K, D$ thẳng hàng.

Ta có $\triangle ADB$ vuông tại $A$ có đường cao $AK$, theo hệ thức trong tam giác vuông thì $BA^2 = BK \cdot BD$ $(1)$.

Đường tròn $(O_2)$ có tiếp tuyến $BM$, cát tuyến $BKD$, theo Bài tập 34 SGK ta có $BM^2 = BK \cdot BD$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $AB = BM$.

*Nhận xét.* Chỉ sử dụng kết quả của một bài tập (Bài tập 34 SGK), chúng ta đã giải quyết được nhiều bài toán đa dạng. Từ hai đường tròn cắt nhau, tới hai đường tròn tiếp xúc ngoài, tới có một đường tròn. Đến đây ta đã thấy cái hay, cái đẹp và sự phong phú của Toán học.

### 2. Bài toán liên quan đến tứ giác nội tiếp

**Bài toán 6.** Cho đường tròn $(O)$ và một điểm $M$ ở ngoài đường tròn có cát tuyến $MBC$ và tiếp tuyến $MA$ ($A$ là tiếp điểm). Gọi $H$ là hình chiếu vuông góc của $A$ trên $MO$. Chứng minh $BHOC$ là tứ giác nội tiếp.

*Nhận xét.* Hai cạnh $CB$ và $OH$ của tứ giác $BHOC$ cắt nhau tại $M$, để chứng minh tứ giác $BHOC$ nội tiếp ta đi chứng minh $MB \cdot MC = MH \cdot MO$ (Tính chất 3).

**Lời giải.** (h.8)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-8.svg' | relative_url }}" alt="Hình 8 — Bài toán 6">
  <figcaption>Hình 8</figcaption>
</figure>

Ta có $MBC$ là cát tuyến và $MA$ là tiếp tuyến của đường tròn $(O)$, theo Bài tập 34 SGK ta có:

$$MA^2 = MB \cdot MC \quad (1).$$

Ta nhận thấy $\triangle MAO$ vuông tại $A$, đường cao $AH$, áp dụng hệ thức trong tam giác vuông ta có:

$$MA^2 = MH \cdot MO \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $MB \cdot MC = MH \cdot MO \Rightarrow BHOC$ là tứ giác nội tiếp (xem chứng minh Tính chất 3).

**Bài toán 7.** *(Trích đề thi tuyển sinh lớp 10 năm học 2013–2014, tỉnh Hải Phòng)* Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, các đường cao $AD, BE, CF$ cắt nhau tại $H$.
a) Chứng minh các tứ giác $BDHF, BFEC$ nội tiếp.
b) Đường thẳng $EF$ cắt $(O)$ tại $M$ và $N$ ($F$ nằm giữa $M$ và $E$). Chứng minh $\overparen{AM} = \overparen{AN}$.
c) Chứng minh $AM$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $MHD$.

**Lời giải.** (h.9)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-9.svg' | relative_url }}" alt="Hình 9 — Bài toán 7">
  <figcaption>Hình 9</figcaption>
</figure>

a) *(HS tự giải)*

b) Qua $A$ kẻ tiếp tuyến $Ax$ với $(O)$ ta có $\widehat{xAF} = \widehat{ACB}$ (cùng chắn $\overparen{BC}$). Tứ giác $BFEC$ nội tiếp nên $\widehat{AFE} = \widehat{ACB}$. Suy ra $\widehat{xAF} = \widehat{AFE} \Rightarrow Ax \parallel MN$. Mà $AO \perp Ax \Rightarrow AO \perp MN \Rightarrow AO$ là trung trực của $MN \Rightarrow AM = AN \Rightarrow \overparen{AM} = \overparen{AN}$.

*Nhận xét.* Để chứng minh $AM$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle MHD$, theo Tính chất 2 ta cần chứng minh $AM^2 = AH \cdot AD$. Hai cạnh bên $BF, DH$ của tứ giác nội tiếp $BDHF$ cắt nhau tại $A$ nên theo Tính chất 1 ta có $AH \cdot AD = AF \cdot AB$, ta cần chứng minh $AM^2 = AF \cdot AB$. Điều này có được do $\triangle AMF \sim \triangle ABM$ (g.g).

c) *(HS hoàn thiện lời giải dựa vào nhận xét trên).*

**Bài toán 8.** *(Trích đề thi tuyển sinh lớp 10 năm học 2011–2012, TP. Hồ Chí Minh)* Cho đường tròn $(O)$ có đường kính $BC$, một điểm $A$ trên $(O)$ sao cho $AB > AC$. Từ $A$ vẽ $AH$ vuông góc với $BC$ ($H$ thuộc $BC$). Từ $H$ vẽ $HE$ vuông góc với $AB$ và $HF$ vuông góc với $AC$ ($E$ thuộc $AB$, $F$ thuộc $AC$).
a) Chứng minh $AEHF$ là hình chữ nhật và $OA$ vuông góc với $EF$.
b) Đường thẳng $EF$ cắt $(O)$ tại $P, Q$ ($E$ nằm giữa $F$ và $P$). Chứng minh $AP^2 = AE \cdot AB$. Từ đó suy ra $APH$ là tam giác cân.
c) Gọi $D$ là giao điểm của $PQ$ và $BC$; $K$ là giao điểm của $AD$ và $(O)$ ($K$ khác $A$). Chứng minh $AEFK$ là tứ giác nội tiếp.
d) Gọi $I$ là giao điểm của $KF$ và $BC$. Chứng minh $IH^2 = IC \cdot ID$.

**Lời giải.** (h.10)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/hinh-01-10.svg' | relative_url }}" alt="Hình 10 — Bài toán 8">
  <figcaption>Hình 10</figcaption>
</figure>

a), b) *(HS tự giải)*

c) Hai dây $AK$ và $BC$ của $(O)$ cắt nhau tại $D$ nên theo Tính chất 1 ta có $DK \cdot DA = DC \cdot DB$ $(1)$.

Ta thấy $\widehat{AFE} = \widehat{ABC} \Rightarrow BEFC$ là tứ giác nội tiếp. Hai cạnh $EF$ và $BC$ cắt nhau tại $D$ nên theo Tính chất 1 ta có $DE \cdot DF = DC \cdot DB$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $DE \cdot DF = DK \cdot DA$. Từ đó theo Tính chất 3 ta có $AEFK$ là tứ giác nội tiếp.

d) Do $AEHF$ là hình chữ nhật và $AEFK$ là tứ giác nội tiếp suy ra $A, E, H, F, K$ nằm trên cùng một đường tròn $\Rightarrow \widehat{AKH} = \widehat{AFH} = 90^\circ$.

Áp dụng hệ thức trong $\triangle AHC$ vuông tại $H$, có $HF$ là đường cao, ta có $AF \cdot AC = AH^2$.

Áp dụng hệ thức trong $\triangle AHD$ vuông tại $H$, có $HK$ là đường cao, ta có $AK \cdot AD = AH^2$.

Suy ra $AK \cdot AD = AF \cdot AC$. Theo Tính chất 3 thì $KFCD$ là tứ giác nội tiếp. Mà $KF$ cắt $CD$ tại $I$ nên theo Tính chất 1 ta có

$$IC \cdot ID = IF \cdot IK \quad (3).$$

Ta có $\widehat{IHF} = \widehat{HAF}$ (cùng phụ với $\widehat{HCF}$); $\widehat{IKH} = \widehat{HAF}$ (cùng chắn $\overparen{HF}$ của đường tròn $(A, E, H, F, K)$) $\Rightarrow \widehat{IHF} = \widehat{IKH} \Rightarrow \triangle IHF \sim \triangle IKH$ (có chung $\widehat{HIF}$ và $\widehat{IHF} = \widehat{IKH}$)

$$\Rightarrow \frac{IH}{IF} = \frac{IK}{IH} \Rightarrow IH^2 = IF \cdot IK \quad (4).$$

Từ $(3)$ và $(4)$ suy ra $IH^2 = IC \cdot ID$ (đpcm).

## III. Bài tập cùng loại

**1.** *(Trích đề thi tuyển sinh THPT chuyên năm 2013, trường ĐHSP Hà Nội)* Cho tam giác nhọn $ABC$, không cân, nội tiếp đường tròn $(O)$. Các đường cao $AA_1; BB_1; CC_1$ của tam giác $ABC$ cắt nhau tại $H$, các đường thẳng $A_1C_1$ và $AC$ cắt nhau tại $D$. Gọi $X$ là giao điểm thứ hai của đường thẳng $BD$ với $(O)$.
a) Chứng minh rằng $DX \cdot DB = DC_1 \cdot DA_1$.
b) Gọi $M$ là trung điểm của $AC$. Chứng minh $DH$ vuông góc với $BM$.

**2.** Cho hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại $A$ và $B$. Lấy một điểm $M$ trên $(O_1)$. Qua $M$ kẻ tiếp tuyến $MD$ với $(O_2)$. Chứng minh biểu thức $\dfrac{MD^2}{MA \cdot MB}$ không phụ thuộc vào vị trí của điểm $M$ trên $(O_1)$.

**3.** Cho đường tròn $(O; R)$ có đường kính $AB$. Gọi $d$ là đường trung trực của $OB$; $M$ và $N$ là hai điểm phân biệt thuộc $d$. Trên các tia $OM, ON$ lần lượt lấy các điểm $M', N'$ sao cho $OM' \cdot OM = ON' \cdot ON = R^2$. Chứng minh rằng $M, N, M', N'$ cùng thuộc một đường tròn.

**4.** *(Trích đề thi tuyển sinh vào THPT năm học 2005–2006, tỉnh Hải Dương)* Cho các điểm $A, B, C$ thẳng hàng (theo thứ tự ấy). Gọi $(O)$ là đường tròn đi qua $B$ và $C$. Từ $A$ vẽ các tiếp tuyến $AE$ và $AF$ với $(O)$. Gọi $I$ là trung điểm của $BC$.
a) Chứng minh năm điểm $A, E, O, I, F$ nằm trên cùng một đường tròn.
b) Đường thẳng $FI$ cắt $(O)$ tại $G$. Chứng minh $EG \parallel AB$.
c) Nối $EF$ cắt $AC$ tại $K$. Chứng minh $AK \cdot AI = AB \cdot AC$.
