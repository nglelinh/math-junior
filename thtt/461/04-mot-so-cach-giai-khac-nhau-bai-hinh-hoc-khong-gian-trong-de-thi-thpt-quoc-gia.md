---
layout: thtt_article
title: "Một số cách giải khác nhau bài hình học không gian trong đề thi THPT Quốc gia"
slug: "04-mot-so-cach-giai-khac-nhau-bai-hinh-hoc-khong-gian-trong-de-thi-thpt-quoc-gia"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Nguyễn Chí Thanh (GV PTLC Vinschool, Hà Nội)"
issue: 461
month: "11"
year: 2015
magazine_pages: "9–12"
pages: "9–12"
lang: vi
permalink: /thtt/461/04-mot-so-cach-giai-khac-nhau-bai-hinh-hoc-khong-gian-trong-de-thi-thpt-quoc-gia/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/photos/header-thpt-qg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Để giúp các bạn học sinh chuẩn bị tốt kiến thức hình học không gian cho kỳ thi THPT Quốc gia, chúng tôi xin đưa ra một số cách giải khác nhau qua $2$ thí dụ là $2$ câu trong đề thi những năm vừa qua, qua đó hy vọng sẽ giúp ích được cho các em trong quá trình ôn tập để đạt kết quả cao trong các kì thi THPT Quốc gia.

## Thí dụ 1 (THPT QG – 2015)

*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA$ vuông góc với mặt phẳng $(ABCD)$, góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$ bằng $45^\circ$. Tính theo $a$ thể tích khối chóp $S.ABCD$ và khoảng cách giữa hai đường thẳng $SB, AC$.*

### Cách 1 (Dùng kiến thức hình học không gian thuần túy)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h01.svg' | relative_url }}" alt="Hình 1">
  <figcaption>Hình 1</figcaption>
</figure>

- *Tính thể tích khối chóp $S.ABCD$:* Từ giả thiết, ta có $\widehat{SCA} = 45^\circ$ và $AC = SA = a\sqrt{2}$. Suy ra thể tích của khối chóp $S.ABCD$ là:

$$V_{S.ABCD} = \frac{1}{3} S_{ABCD} \cdot SA = \frac{1}{3} \cdot a^2 \cdot a\sqrt{2} = \frac{a^3\sqrt{2}}{3}.$$

- *Tính khoảng cách giữa hai đường thẳng $SB$ và $AC$:* Kẻ $BE \parallel AC$ và lấy $BE = AC \Rightarrow AC \parallel (SBE) \Rightarrow d(AC, SB) = d(AC, (SBE)) = d(A, (SBE))$.

Kẻ $AM \perp BE$, do $SA \perp BE \Rightarrow BE \perp (SAM)$ $(1)$. Kẻ $AH \perp SM$ kết hợp với $(1) \Rightarrow BE \perp AH$. Suy ra $AH \perp (SBE) \Leftrightarrow d(A, (SBE)) = AH$.

Từ cách vẽ, ta có $\triangle EAB$ cân tại $A$, suy ra:

$$AM = \sqrt{AB^2 - BM^2} = \sqrt{a^2 - \left(\frac{a\sqrt{2}}{2}\right)^2} = \frac{a\sqrt{2}}{2}.$$

$\triangle SAM$ vuông tại $A$, nên:

$$\frac{1}{AH^2} = \frac{1}{SA^2} + \frac{1}{AM^2} \Rightarrow AH = \frac{SA \cdot AM}{\sqrt{SA^2 + AM^2}} = \frac{a\sqrt{2} \cdot \dfrac{a\sqrt{2}}{2}}{\sqrt{(a\sqrt{2})^2 + \left(\dfrac{a\sqrt{2}}{2}\right)^2}} = \frac{a\sqrt{10}}{5}.$$

Suy ra $d(AC, SB) = \dfrac{a\sqrt{10}}{5}$.

### Cách 2 (Tính khoảng cách qua công thức thể tích)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h02.svg' | relative_url }}" alt="Hình 2">
  <figcaption>Hình 2</figcaption>
</figure>

- Tính thể tích khối chóp $S.ABCD$ như cách 1.
- Kẻ $BE \parallel AC$ và lấy $BE = AC$, suy ra $AE = AB = a \Rightarrow SE = SB = \sqrt{SA^2 + AB^2} = a\sqrt{3}$.

Kẻ $SM \perp BE$, suy ra:

$$SM = \sqrt{SB^2 - MB^2} = \sqrt{(a\sqrt{3})^2 - \left(\frac{a\sqrt{2}}{2}\right)^2} = \frac{a\sqrt{10}}{2}.$$

Do đó $S_{SBE} = \dfrac{1}{2} SM \cdot BE = \dfrac{1}{2} \cdot \dfrac{a\sqrt{10}}{2} \cdot a\sqrt{2} = \dfrac{a^2\sqrt{5}}{2}$. Ta có $V_{S.ABE} = \dfrac{1}{2} V_{S.ABCD} = \dfrac{a^3\sqrt{2}}{6}$

$$\Rightarrow d(A, (SBE)) = \frac{3V_{S.ABE}}{S_{SBE}} = \frac{3 \cdot \dfrac{a^3\sqrt{2}}{6}}{\dfrac{a^2\sqrt{5}}{2}} = \frac{a\sqrt{10}}{5}.$$

### Cách 3 (Dùng phương pháp tọa độ trong không gian)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h03.svg' | relative_url }}" alt="Hình 3">
  <figcaption>Hình 3</figcaption>
</figure>

Từ giả thiết ta có $\widehat{SCA} = 45^\circ \Rightarrow SA = AC = a\sqrt{2}$. Chọn hệ trục tọa độ $Oxyz$ như Hình 3, ta có:

$$O \equiv A(0; 0; 0),\; S(0; 0; a\sqrt{2}),\; C(a; a; 0),\; B(a; 0; 0)$$

$$\Rightarrow \overrightarrow{AS}(0; 0; a\sqrt{2}),\; \overrightarrow{AC}(a; a; 0),\; \overrightarrow{AB}(a; 0; 0) \Rightarrow V_{S.ABCD} = 2V_{S.ABC} = 2 \cdot \frac{1}{6}\left|\left[\overrightarrow{AB}, \overrightarrow{AC}\right] \cdot \overrightarrow{AS}\right| = \frac{a^3\sqrt{2}}{3}.$$

Ta có $\overrightarrow{BS}(-a; 0; a\sqrt{2}) \Rightarrow d(SB, AC) = \dfrac{\left|\left[\overrightarrow{BS}, \overrightarrow{AC}\right] \cdot \overrightarrow{AB}\right|}{\left|\left[\overrightarrow{BS}, \overrightarrow{AC}\right]\right|} = \dfrac{a\sqrt{10}}{5}$.

### Cách 4 (Dùng tính chất của tứ diện vuông để tính khoảng cách)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h04.svg' | relative_url }}" alt="Hình 4">
  <figcaption>Hình 4</figcaption>
</figure>

Cho tứ diện vuông $SABC$ vuông tại $S$, với $SH \perp (ABC)$, ta có:

$$\frac{1}{SH^2} = \frac{1}{SA^2} + \frac{1}{SB^2} + \frac{1}{SC^2}.$$

*Áp dụng vào bài toán:* Kẻ $BE \parallel AC$ và lấy $BE = AC \Rightarrow \triangle ABE$ vuông cân tại $A$. Từ giả thiết ta có:

$$\frac{1}{d^2(A, (SBE))} = \frac{1}{AS^2} + \frac{1}{AB^2} + \frac{1}{AE^2} = \frac{1}{(a\sqrt{2})^2} + \frac{1}{a^2} + \frac{1}{a^2} \Rightarrow d(A, (SBE)) = \frac{a\sqrt{10}}{5} = d(AC, SB).$$

### Cách 5 (Tính khoảng cách bằng cách dùng công thức Heron)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h05.svg' | relative_url }}" alt="Hình 5">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $O = AC \cap BD$ và $N$ là trung điểm của $SD \Rightarrow SB \parallel ON \Rightarrow SB \parallel (ANC) \Rightarrow d(SB, AC) = d(SB, (ANC)) = d(S, (ANC))$.

Ta có $V_{S.ANC} = \dfrac{SN}{SD} \cdot V_{S.ADC} = \dfrac{SN}{SD} \cdot \dfrac{1}{2} V_{S.ABCD} = \dfrac{1}{2} \cdot \dfrac{1}{2} \cdot \dfrac{a^3\sqrt{2}}{3} = \dfrac{a^3\sqrt{2}}{12}$.

Gọi $p$ là nửa chu vi $\triangle ANC$, ta có: $AN = \dfrac{1}{2} SD = \dfrac{a\sqrt{3}}{2}$, $CN = \sqrt{ND^2 + DC^2} = \dfrac{a\sqrt{7}}{2}$, $AC = a\sqrt{2}$. Do đó:

$$p = \frac{AN + CN + AC}{2} = \frac{\sqrt{3} + \sqrt{7} + 2\sqrt{2}}{4}a \Rightarrow S_{ACN} = \sqrt{p(p - AN)(p - AC)(p - CN)} = \frac{a^2\sqrt{5}}{4}.$$

Suy ra $d(S, (ANC)) = \dfrac{3V_{S.ANC}}{S_{ANC}} = \dfrac{3 \cdot \dfrac{a^3\sqrt{2}}{12}}{\dfrac{a^2\sqrt{5}}{4}} = \dfrac{a\sqrt{10}}{5} = d(SB, AC)$.

### Cách 6 (Mở rộng: xác định và tính độ dài đoạn vuông góc chung)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h06.svg' | relative_url }}" alt="Hình 6">
  <figcaption>Hình 6</figcaption>
</figure>

Sau khi dựng $AH$, ta dựng đoạn vuông góc chung $PQ$ của $SB$ và $AC$ như sau: Từ $H$, kẻ $HQ \parallel BM$ ($Q \in SB$), từ $Q$, kẻ $QP \parallel HA$ ($P \in AC$). Khi đó $AH \perp SB,\; AH \perp AC,\; PQ \parallel AH$ suy ra $PQ$ chính là đoạn vuông góc chung của $SB$ và $AC$. Để tính độ dài $PQ$, ta sẽ tính $AH$ và tìm được:

$$d(SB, AC) = PQ = \frac{a\sqrt{10}}{5}.$$

*Nhận xét.* Thay vì tính khoảng cách từ $SB$ đến $AC$ thì ta có thể tính khoảng cách từ $SD$ đến $AC$.

## Thí dụ 2 (A – 2013)

*Cho hình chóp $S.ABC$ có đáy là tam giác vuông tại $A$, $\widehat{ABC} = 30^\circ$, $SBC$ là tam giác đều cạnh $a$ và mặt bên $SBC$ vuông góc với đáy. Tính theo $a$ thể tích của khối chóp $S.ABC$ và khoảng cách từ $C$ đến mặt phẳng $(SAB)$.*

### Cách 1 (Dùng hình học không gian thuần túy)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h07.svg' | relative_url }}" alt="Hình 7">
  <figcaption>Hình 7</figcaption>
</figure>

Kẻ $SH \perp BC$, do $(SBC) \perp (ABC)$ nên $SH \perp (ABC)$. Gọi $I, J$ lần lượt là trung điểm của $AC, AB$. Suy ra $HI \perp AC,\; HJ \perp AB$.

- Ta có $V_{S.ABC} = \dfrac{1}{3} S_{ABC} \cdot SH = \dfrac{1}{3} \cdot \dfrac{1}{2} \cdot AB \cdot AC \cdot SH = \dfrac{1}{3} \cdot \dfrac{1}{2} \cdot \dfrac{\sqrt{3}}{2}a \cdot \dfrac{a}{2} \cdot \dfrac{a\sqrt{3}}{2} = \dfrac{a^3}{16}$.
- Mặt khác $V_{S.ABC} = \dfrac{1}{3} S_{SAB} \cdot d(C; (SAB))$. Suy ra:

$$d(C; (SAB)) = \frac{3V_{S.ABC}}{S_{SAB}} = \frac{3 \cdot \dfrac{a^3}{16}}{\dfrac{1}{2} SJ \cdot AB} = \frac{3 \cdot \dfrac{a^3}{16}}{\dfrac{1}{2} \cdot \dfrac{a\sqrt{13}}{4} \cdot \dfrac{a\sqrt{3}}{2}} = \frac{a\sqrt{39}}{13}.$$

### Cách 2 (Dùng phương pháp tọa độ trong không gian)

Chọn hệ trục tọa độ $Oxyz$ như Hình 7, ta có:

$$O \equiv H(0; 0; 0),\; S\left(0; 0; \frac{a\sqrt{3}}{2}\right),\; A\left(\frac{a}{4}; \frac{a\sqrt{3}}{4}; 0\right),\; B\left(\frac{a}{4}; -\frac{a\sqrt{3}}{4}; 0\right),\; C\left(-\frac{a}{4}; \frac{a\sqrt{3}}{4}; 0\right).$$

Thể tích khối chóp $S.ABC$ là $V_{S.ABC} = \dfrac{1}{6}\left|\left[\overrightarrow{SB}, \overrightarrow{SA}\right] \cdot \overrightarrow{SC}\right| = \dfrac{a^3}{16}$.

Khoảng cách từ $C$ đến mặt phẳng $(SAB)$ là:

$$d(C; (SAB)) = \frac{3V_{S.ABC}}{S_{SAB}} = \frac{3 \cdot \dfrac{a^3}{16}}{\dfrac{1}{2}\left|\left[\overrightarrow{SB}, \overrightarrow{SA}\right]\right|} = \frac{a\sqrt{39}}{13}.$$

### Cách 3 (Kết hợp giữa cách 1 và cách 2)

Như cách 1, ta có $V_{S.ABC} = \dfrac{a^3}{16}$ (đvtt). Xét hệ trục tọa độ như Hình 7 và ta xác định tọa độ các điểm như cách 2. Phương trình mặt phẳng $(SAB)$ đi qua điểm $S\left(0; 0; \dfrac{a\sqrt{3}}{2}\right)$ và có vectơ pháp tuyến $\vec{n} = \left[\overrightarrow{SB}, \overrightarrow{SA}\right] = \left(\dfrac{3a^2}{4}; 0; \dfrac{a^2\sqrt{3}}{8}\right)$ là: $12x + 2\sqrt{3}z - 3a = 0$.

Khoảng cách từ $C$ đến mặt phẳng $(SAB)$ là:

$$d(C; (SAB)) = \frac{\left|12\left(-\dfrac{a}{4}\right) + 2\sqrt{3}\cdot 0 - 3a\right|}{\sqrt{12^2 + (2\sqrt{3})^2}} = \frac{a\sqrt{39}}{13}.$$

### Cách 4 (Sử dụng định lý Thales để tìm khoảng cách)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h08.svg' | relative_url }}" alt="Hình 8">
  <figcaption>Hình 8</figcaption>
</figure>

Kẻ $HK \perp SJ$, ta có $HK$ chính là khoảng cách từ $H$ đến mặt phẳng $(SAB)$, do đó:

$$d(C; (SAB)) = 2d(H; (SAB)) = 2HK = 2 \cdot \frac{SH \cdot HJ}{\sqrt{SH^2 + HJ^2}} = 2 \cdot \frac{\dfrac{a\sqrt{3}}{2} \cdot \dfrac{a}{4}}{\sqrt{\left(\dfrac{a\sqrt{3}}{2}\right)^2 + \left(\dfrac{a}{4}\right)^2}} = \frac{a\sqrt{39}}{13}.$$

### Cách 5

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h09.svg' | relative_url }}" alt="Hình 9">
  <figcaption>Hình 9</figcaption>
</figure>

Kẻ $CT \perp CB$ ($T \in BS$) và $CM \perp AT$ ($M \in AT$), khi đó $CM$ chính là khoảng cách từ $C$ đến mặt phẳng $(SAB)$:

$$d(C, (SAB)) = CM = \frac{CT \cdot CA}{\sqrt{CT^2 + CA^2}} = \frac{a\sqrt{39}}{13}.$$

*Nhận xét.* Để tính khoảng cách từ $C$ đến mp $(SAB)$, ta có thể tính khoảng cách từ $C$ đến đường thẳng $AT$ bằng công thức: $d(C, AT) = \dfrac{\left|\left[\overrightarrow{CA}, \overrightarrow{AT}\right]\right|}{\left|\overrightarrow{AT}\right|}$.

### Cách 6 (Dùng tính chất của tứ diện vuông để tính khoảng cách)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h10.svg' | relative_url }}" alt="Hình 10">
  <figcaption>Hình 10</figcaption>
</figure>

Kẻ $CT \perp BC$ ($T \in BS$), $CM \perp CB$ ($M \in BA$) thì $CTBM$ là tứ diện vuông tại $C$. Áp dụng tính chất của tứ diện vuông ta có:

$$\frac{1}{d^2(C; (SAB))} = \frac{1}{CT^2} + \frac{1}{CM^2} + \frac{1}{CB^2}.$$

Với $CT = a\sqrt{3},\; CB = a,\; CM = \dfrac{a}{\sqrt{3}}$, ta có $d(C, (SAB)) = \dfrac{a\sqrt{39}}{13}$.

### Cách 7 (Dùng công thức tỉ số thể tích và phương pháp tọa độ trong không gian)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h11.svg' | relative_url }}" alt="Hình 11">
  <figcaption>Hình 11</figcaption>
</figure>

*Công thức tỷ số thể tích:* Cho hình chóp $S.ABC$. Với mọi $A', B', C'$ lần lượt nằm trên cạnh $SA, SB, SC$ (khác $A, B, C$) (Hình 11) ta có:

$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-04-hhkg-h12.svg' | relative_url }}" alt="Hình 12">
  <figcaption>Hình 12</figcaption>
</figure>

Chọn hệ trục tọa độ $Oxyz$ như Hình 12, ta có: $O \equiv C(0; 0; 0)$, $T(0; 0; a\sqrt{3})$, $B(0; a; 0)$, $M\left(\dfrac{a}{\sqrt{3}}; 0; 0\right)$

$$\Rightarrow \overrightarrow{CT}(0; 0; a\sqrt{3}),\; \overrightarrow{CM}\left(\frac{a}{\sqrt{3}}; 0; 0\right),\; \overrightarrow{CB}(0; a; 0) \Rightarrow V_{B.TCM} = V_{C.TBM} = \frac{1}{6}\left|\left[\overrightarrow{CM}, \overrightarrow{CB}\right] \cdot \overrightarrow{CT}\right| = \frac{a^3}{6}.$$

Mặt khác: $\dfrac{V_{B.SCA}}{V_{B.TCM}} = \dfrac{BS}{BT} \cdot \dfrac{BA}{BM} \Rightarrow V_{B.SCA} = \dfrac{a^3}{16}$.

Ta có $\left[\overrightarrow{BM}, \overrightarrow{BT}\right] = \left(-a^2\sqrt{3}; -a^2; -\dfrac{a^2}{\sqrt{3}}\right)$ chính là vectơ pháp tuyến của mặt phẳng $(BTM)$. Suy ra phương trình mặt phẳng $(BTM)$ là: $-a^2\sqrt{3}x - a^2 y - \dfrac{a^2}{\sqrt{3}}z + a^3 = 0$.

Vậy ta có:

$$d(C, (SAB)) = d(C, (BTM)) = \frac{\left|-a^2\sqrt{3}\cdot 0 - a^2 \cdot 0 - \dfrac{a^2}{\sqrt{3}}\cdot 0 + a^3\right|}{\sqrt{(-a^2\sqrt{3})^2 + (-a^2)^2 + \left(-\dfrac{a^2}{\sqrt{3}}\right)^2}} = \frac{a\sqrt{39}}{13}.$$

Đến đây chắc các bạn đã cảm nhận được những điều thú vị qua việc khai thác những cách giải khác nhau qua bài toán hình học không gian trong đề thi Đại học. Làm được như vậy, sẽ giúp các bạn rất nhiều trong việc rèn luyện tư duy toán học, giúp các bạn chuẩn bị tốt cho kỳ thi THPT Quốc Gia sắp tới.
