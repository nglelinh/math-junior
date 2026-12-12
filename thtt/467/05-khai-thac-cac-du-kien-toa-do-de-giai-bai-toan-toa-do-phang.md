---
layout: thtt_article
title: "Khai thác các dữ kiện tọa độ để giải bài toán tọa độ phẳng"
slug: 05-khai-thac-cac-du-kien-toa-do-de-giai-bai-toan-toa-do-phang
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Võ Trọng Trí (GV THPT Anh Sơn I, Nghệ An)"
issue: 467
month: "05"
year: 2016
magazine_pages: "10–12, tiếp tr. 31"
pages: [12, 13, 14, 33]
lang: vi
permalink: /thtt/467/05-khai-thac-cac-du-kien-toa-do-de-giai-bai-toan-toa-do-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

*Thông thường bài toán về tọa độ phẳng vừa cho "giả thiết thuần hình học" vừa cho "dữ kiện tọa độ". Chúng ta thường vẽ hình dựa trên "giả thiết thuần hình học", từ đó suy đoán tính chất hình học, chứng minh tính chất đó và áp dụng vào giải bài toán tọa độ. Tuy nhiên trong nhiều bài toán, "dữ kiện tọa độ" ẩn chứa mối liên kết chặt chẽ với nhau, ẩn chứa các "giả thiết thuần hình học" mà tác giả của bài toán đã giấu kín. Do đó việc phát hiện thêm các "giả thiết thuần hình học" trong các "dữ kiện tọa độ" là một kĩ năng quan trọng để giải bài toán tọa độ phẳng. Sau đây là một số ví dụ làm rõ điều đó.*

### Thí dụ 1
Cho tam giác nhọn $ABC$, lấy $E$ thuộc cạnh $BC$ sao cho tam giác $ABE$ cân tại $E$. Đường tròn ngoại tiếp tam giác $ACE$ cắt $AB$ tại $D$. Tìm tọa độ các đỉnh của tam giác $ABC$, biết đường tròn ngoại tiếp tam giác $BDE$ có phương trình $(x - 4)^2 + (y - 3)^2 = 5$, trung điểm của $AC$ là $I \in d: x - y - 3 = 0$, $I$ có hoành độ lớn hơn $4$, $A \in d': y = 0{,}5x + 3$ và $DE = \sqrt{10}$.

**Phân tích.** Dữ kiện tọa độ cho phương trình đường tròn ngoại tiếp $\triangle BDE$ và $DE = \sqrt{10}$. Mà ta biết trong $\triangle BDE$ có

$$\frac{DE}{\sin\widehat{DBE}} = 2R_{(BDE)} \Rightarrow \frac{\sqrt{10}}{\sin\widehat{DBE}} = 2\sqrt{5} \Rightarrow \widehat{DBE} = 45^\circ \text{ (do $\triangle ABC$ nhọn).}$$

Như vậy "giả thiết thuần hình học" bổ sung là $\triangle ABC$ có $\widehat{B} = 45^\circ$. Do đó $\triangle ABE$ vuông cân tại $E$, nên đường tròn ngoại tiếp $\triangle ACE$ là đường tròn đường kính $AC$.

Bây giờ ta vẽ hình và suy đoán tính chất hình học ẩn chứa trong bài toán.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/toado-vd1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1">
  <figcaption>Thí dụ 1</figcaption>
</figure>

Ta dự đoán tính chất hình học ở đây là $DI, EI$ là tiếp tuyến đường tròn $(BDE)$.

Thật vậy, tứ giác $ADEC$ nội tiếp đường tròn đường kính $AC$ nên

$$\widehat{IDE} = \widehat{IDC} + \widehat{CDE} = \widehat{ICD} + \widehat{EAC} = 90^\circ - \widehat{BAC} + 90^\circ - \widehat{BCA} = \widehat{ABC}.$$

Tương tự cho $\widehat{IED}$.

Do $I \in d: x - y - 3 = 0 \Rightarrow I(a; a - 3)$.

Ta có $2S_{DIJ} = IJ \cdot \dfrac{DE}{2} = DI \cdot DJ \Rightarrow DI = \dfrac{IJ \cdot DE}{2DJ} = \dfrac{IJ\sqrt{10}}{2\sqrt{5}} = \dfrac{\sqrt{2}}{2}IJ$.

Đường tròn $(BDE)$ có tâm $J(4; 3)$, $R = \sqrt{5}$ và $\triangle DIJ$ vuông tại $D$ nên

$$IJ^2 = DI^2 + DJ^2 = \frac{1}{2}IJ^2 + (\sqrt{5})^2 \Rightarrow IJ = \sqrt{10}$$

$$\Rightarrow (a - 4)^2 + (a - 3 - 3)^2 = 10 \Leftrightarrow \left[\begin{array}{l} a = 3 \\ a = 7. \end{array}\right.$$

Do $I$ có hoành độ lớn hơn $4$ nên $I(7; 4)$.

Do $A \in d': y = 0{,}5x + 3 \Rightarrow A(2m; m + 3)$,

$$IA = DI = \sqrt{5} \Leftrightarrow (2m - 7)^2 + (m + 3 - 4)^2 = 5 \Leftrightarrow m = 3 \Rightarrow A(6; 6).$$

Ta có $C$ đối xứng với $A$ qua $I$ nên $C(8; 2)$; $D$ và $E$ là giao của $(I; \sqrt{5})$ và $(J; \sqrt{5})$; $B$ là giao của $AD$ và $EC$; $\widehat{ABC}$ là góc nhọn. Từ đó giải hệ phương trình, chọn nghiệm phù hợp ta được $E(6; 2)$ và $D(5; 5)$ suy ra $B(2; 2)$.

Vậy ta tìm được $A(6; 6), B(2; 2), C(8; 2)$.

### Thí dụ 2
Cho tam giác $ABC$ cân tại $A$, điểm $M$ nằm trong tam giác sao cho $\widehat{BMC} = 90^\circ + \dfrac{\widehat{A}}{2}$. Kẻ $MK, MH, MI$ lần lượt vuông góc với $AB, AC, BC$; $KI$ cắt $MB$ tại $P$, $HI$ cắt $MC$ tại $Q$. Tìm tọa độ các đỉnh của tam giác $ABC$, biết phương trình đường thẳng $AB$ là $5x - 3y - 4 = 0$, $BC$ đi qua điểm $E(0; 2)$, $AC$ đi qua điểm $F(2; 12)$ và $PQ$ song song với trục hoành.

**Phân tích.** Nếu chỉ dựa vào "giả thiết thuần hình học" của bài toán thì ta sẽ không vẽ được hình cụ thể. Bí ẩn nằm ở giả thiết $\widehat{BMC} = 90^\circ + \dfrac{\widehat{A}}{2}$. Rõ ràng với $B, C$ và $A$ cho trước thì $M$ thuộc cung tròn qua $B$ và $C$ có số đo $90^\circ + \dfrac{\widehat{A}}{2}$, ta cần biết cung tròn này thuộc đường tròn qua $B$ và $C$ nào?

Gọi $D$ là tâm cung tròn, ta tính được ngay $\widehat{BDC} = 360^\circ - 2\widehat{BMC} = 180^\circ - \widehat{A}$ hay $ABDC$ là tứ giác nội tiếp, mà $\triangle ABC$ cân tại $A \Rightarrow \triangle ACD = \triangle ABD$ (c.c.c) $\Rightarrow \widehat{ABD} = \widehat{ACD} = \dfrac{180^\circ}{2} = 90^\circ$.

Vậy $M$ thuộc đường tròn tâm $D$ tiếp xúc với $AB$ và $AC$ lần lượt tại $B$ và $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/toado-vd2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2">
  <figcaption>Thí dụ 2</figcaption>
</figure>

Bây giờ ta đã vẽ được hình chính xác và dự đoán $PQ \parallel BC$. Thật vậy, $MKBI, MHCI$ là các tứ giác nội tiếp nên:

$$\widehat{KIH} = \widehat{KIM} + \widehat{MIH} = \widehat{KBM} + \widehat{HCM} = \frac{1}{2}\widehat{BDM} + \frac{1}{2}\widehat{CDM} = \frac{1}{2}\widehat{BDC} = \frac{1}{2}(180^\circ - \widehat{A}) = 90^\circ - \frac{\widehat{A}}{2}$$

$$\Rightarrow \widehat{PIQ} + \widehat{PMQ} = 180^\circ \Rightarrow \text{tứ giác } PMQI \text{ nội tiếp.}$$

Do đó $\widehat{MPQ} = \widehat{MIQ} = \widehat{MCH} = \widehat{MBC}$, đồng vị $\Rightarrow BC \parallel PQ \Rightarrow BC$ song song với trục hoành.

Phương trình đường thẳng $BC$ song song với $PQ$ và qua $E(0; 2)$ là: $y - 2 = 0$.

Do $B$ là giao điểm của hai đường thẳng $AB: 5x - 3y - 4 = 0$ và $BC: y - 2 = 0$, ta được $B(2; 2)$.

Do $AC$ đi qua $F(2; 12)$ và tạo với $BC$ một góc bằng với góc giữa $AB$ và $BC$ nên có phương trình $5(x - 2) + 3(y - 12) = 0 \Leftrightarrow 5x + 3y - 46 = 0$.

Từ đó tìm được $A(5; 7)$ và $C(8; 2)$.

### Thí dụ 3
Cho tứ giác $ABCD$ có $AB = BC = CD$. Gọi $P$ là giao điểm của $AC$ và $BD$. Phân giác trong của góc $A$ và góc $D$ cắt nhau tại $Q$. Cho $A(2; 3)$, $D(7; 4)$, $B$ thuộc đường thẳng $2x - y = 0$, $Q$ thuộc đường tròn $(T): 3x^2 + 3y^2 - 28x - 16y + 65 = 0$, $P$ thuộc đường thẳng $d: 3x + 4y + 115 = 0$ *(lưu ý: trong bài giải $P(\frac{13}{3}; \frac{16}{3})$)*. Tìm tọa độ $B, C$.

**Phân tích.** Dễ dàng kiểm tra được $(T)$ đi qua $A$ và $D$, vậy $(T)$ là đường tròn ngoại tiếp $\triangle ADQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/toado-vd3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3">
  <figcaption>Thí dụ 3</figcaption>
</figure>

Sau khi vẽ hình, ta dự đoán $P$ thuộc $(T)$, ta cần chứng minh được $\widehat{AQD} = \widehat{APD}$.

Do $\triangle BCD$ cân tại $C$; $\triangle ABC$ cân tại $B$; $QA, QD$ lần lượt là phân giác trong của $\widehat{BAD}, \widehat{CDA}$ ta có:

$$\widehat{AQD} = 180^\circ - \widehat{QAD} - \widehat{QDA} = 180^\circ - \frac{1}{2}\left(\widehat{BAD} + \widehat{CDA}\right) = 180^\circ - \frac{1}{2}\left(360^\circ - \widehat{ABC} - \widehat{DCB}\right)$$

$$= \frac{1}{2}\left(\widehat{ABC} + \widehat{DCB}\right) = \frac{1}{2}\left(180^\circ - 2\widehat{BCA} + 180^\circ - 2\widehat{CBD}\right) = 180^\circ - \widehat{BCP} - \widehat{CBP} = \widehat{BPC} = \widehat{APD}.$$

Do đó $P$ là giao của $d$ và $(T)$ nên $P\left(\dfrac{13}{3}; \dfrac{16}{3}\right)$.

Với $A(2; 3)$, $D(7; 4)$, $P\left(\dfrac{13}{3}; \dfrac{16}{3}\right)$ ta xác định được các phương trình đường thẳng $AC, BD$ lần lượt là: $x - y + 1 = 0$, $x + 2y - 15 = 0$; $B$ thuộc đường thẳng $2x - y = 0$ suy ra $C(a; a + 1)$ và $B(3; 6)$.

Từ $AB = BC = CD$ ta có $(3 - 2)^2 + (6 - 3)^2 = (a - 3)^2 + (a - 5)^2 = (a - 7)^2 + (a - 3)^2 \Leftrightarrow a = 6$.

Vậy $C(6; 7)$ và $B(3; 6)$.

### Thí dụ 4
Cho tam giác $ABC$ có các đỉnh $A(2; 2)$, $B(5; -1)$ và $C$ thuộc đường tròn $(T): x^2 + y^2 - 2x - 6y + 2 = 0$. Tìm tọa độ đỉnh $C$ biết phân giác trong của góc $C$ đi qua điểm $P(3; 7)$.

**Phân tích.** Kiểm tra quan hệ giữa $A, B$ và $(T)$ ta thấy $A$ nằm trong, $B$ nằm ngoài đường tròn. Lấy $M(3; 1), N(-1; 5) \in (T): (x - 1)^2 + (y - 3)^2 = 8$, ta thấy $\begin{cases} MB = 2MA \\ NB = 2NA \end{cases}$, vậy phải chăng $(T)$ là tập hợp các điểm $M$ thỏa mãn $MB = 2MA$. Gọi $M(x; y)$, từ $MB = 2MA$ ta dễ dàng biến đổi về phương trình $(T)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/toado-vd4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4">
  <figcaption>Thí dụ 4</figcaption>
</figure>

Vậy ta có tính chất "thuần hình học" ẩn chứa trong dữ kiện tọa độ là $CB = 2CA$. Sử dụng tính chất này, ta dễ dàng giải được bài toán.

Gọi $I$ là giao điểm của phân giác trong của góc $C$ với $AB$, theo tính chất đường phân giác ta có:

$$\frac{IA}{IB} = \frac{CA}{CB} = \frac{1}{2} \Leftrightarrow \overrightarrow{IB} = -2\overrightarrow{IA} \Leftrightarrow I(3; 1).$$

Khi đó phương trình đường thẳng $IC$ là $x - 3 = 0$. $C$ là giao điểm của $IC$ và $(T)$ nên $C(3; 1), C(3; 5)$.

### Thí dụ 5
Cho tam giác $ABC$ có góc $A$ không tù, $H$ là chân đường cao kẻ từ $A$ xuống cạnh $BC$. Tâm đường tròn nội tiếp tam giác $ABH$ và tam giác $ACH$ lần lượt là $I(4; 4)$, $J(5; 1)$. Tìm tọa độ các đỉnh của tam giác $ABC$, biết trực tâm của tam giác $AIJ$ là $K(4; 2)$.

**Phân tích.** Rõ ràng trong $\triangle IJA$ biết $I(4; 4)$, $J(5; 1)$ và trực tâm $K(4; 2)$ nên dễ dàng tìm được $A(1; 1)$.

Biết $A, I$ và $J$ ta dễ dàng tính được $\widehat{IAJ} = 45^\circ$, suy ra $\widehat{BAC} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/toado-vd5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5">
  <figcaption>Thí dụ 5</figcaption>
</figure>

Vậy "giả thiết thuần hình học" được bổ sung là $\triangle ABC$ vuông tại $A$. Bây giờ ta vẽ hình mới chính xác và nhận ra tính chất hình học là $BI \perp AJ$, $CJ \perp AI$. Thật vậy:

$$\widehat{ABW} + \widehat{BAW} = \frac{1}{2}\widehat{ABC} + 90^\circ - \widehat{WAC} = \frac{1}{2}\widehat{ABC} + 90^\circ - \frac{1}{2}\widehat{HAC}$$

$$= \frac{1}{2}\widehat{ABC} + 90^\circ - \frac{1}{2}(90^\circ - \widehat{ACB}) = 45^\circ + \frac{1}{2}\left(\widehat{ABC} + \widehat{ACB}\right) = 90^\circ \Rightarrow BI \perp AJ.$$

Tương tự ta có $CJ \perp AI$.

Đường thẳng $IB$ đi qua $I$ và vuông góc với $AJ$ nên có phương trình: $x - 4 = 0$.

Đường thẳng $JC$ đi qua $J$ và vuông góc với $AI$ nên có phương trình: $x + y - 6 = 0$.

Gọi $A'$ và $A''$ là các điểm đối xứng của $A$ lần lượt qua $BI$ và $CJ$ ta tìm được $A'(7; 1)$, $A''(5; 5)$ và chúng đều thuộc đường thẳng $BC$. Suy ra đường thẳng $BC$ có phương trình $2x + y - 15 = 0$. Tìm giao điểm của $IB$ và $BC$, $CJ$ và $BC$ ta có tọa độ $B(4; 7)$ và $C(9; -3)$.

*Kết quả:* $A(1; 1)$, $B(4; 7)$, $C(9; -3)$.

*Nhận xét.* Qua các thí dụ trên, ta nhận thấy khi giải các bài toán tọa độ cần có "kĩ năng khai thác" các "dữ kiện tọa độ" đã cho để phát hiện thêm các "giả thiết thuần hình học". Điều này giúp ta vẽ hình, đoán nhận tính chất hình học, từ đó giải được bài toán tọa độ.

## Bài tập luyện thêm

**Bài 1.** Cho tam giác $ABC$ có hai phân giác trong $BD$ và $CE$ cắt nhau tại $I$. Biết $B(1; 6)$, $D\left(\dfrac{17}{2}; 1\right)$, $\dfrac{CE}{BI \cdot CI} = \dfrac{4}{15}$, $A$ thuộc đường thẳng $x - y - 3 = 0$, tìm tọa độ của $A$ và $C$.

**Bài 2.** Cho tam giác $ABC$, trọng tâm $G$ thuộc đường tròn $(x - 5)^2 + \left(y - \dfrac{8}{3}\right)^2 = \dfrac{20}{9}$. Tìm tọa độ của $A$, biết $B(1; 2)$, $C(9; 2)$ và trực tâm $H$ thuộc đường thẳng $x - 2y + 5 = 0$.

**Bài 3.** Cho tam giác $ABC$ vuông tại $A$ ($AB > AC$), điểm $D$ thuộc cạnh $AC$. Trên tia $AC$ lấy điểm $E$ sao cho $AE = AB$. Kẻ đường cao $DH$ của tam giác $BDC$. Đường thẳng vuông góc với $AE$ tại $E$ cắt tia $DH$ tại $K$. Tìm tọa độ các đỉnh của tam giác $ABC$ biết $K(7; -7)$, $D\left(\dfrac{17}{3}; \dfrac{7}{3}\right)$, $B$ thuộc đường tròn $\left(x - \dfrac{5}{3}\right)^2 + (y - 3)^2 = \dfrac{400}{9}$ và $A$ thuộc đường thẳng $d: x - y + 2 = 0$.

**Bài 4.** Cho hình thang $ABCD$ ($AB \parallel CD$), điểm $I$ nằm trên tia đối của tia $AD$, $E$ là trung điểm của $AB$. $IE$ cắt $BD$ tại $J$. Tìm tọa độ các đỉnh của hình thang biết $I(-1; 6)$, $J\left(\dfrac{7}{3}; \dfrac{8}{3}\right)$, đường thẳng đi qua trung điểm của $AB$ và $CD$ có phương trình $x + 3y - 12 = 0$, hệ số góc của đường thẳng $AD$ là $-2$ và hệ số góc của đường thẳng $BC$ là $0{,}5$.

**Bài 5.** Cho tứ giác $ABCD$ có $\widehat{BCD} = \widehat{CDA}$ và $AD + BC = 5$. Tìm tọa độ của $C, D$ biết $A(1; 4)$, $B(6; 4)$ và $CD$ có phương trình: $y = -x + 4$.

**Bài 6.** Cho tam giác $ABC$ không cân, ngoại tiếp đường tròn $(I)$ tại $E, F, D$ lần lượt thuộc $AC, AB, BC$. Đường thẳng $EF$ cắt $BC$ tại $M$. Tìm tọa độ các đỉnh của tam giác $ABC$ biết $(I): (x - 5)^2 + (y - 3)^2 = 5$, $M(-4; 5)$, $D(4; 1)$ và $A$ thuộc đường thẳng $d: x - y + 2 = 0$.

**Bài 7.** Cho hình thang $ABCD$ vuông tại $A$ và $B$. Biết $A(3; 2)$, $B(8; 6)$, đường thẳng $CD$ đi qua điểm $G(-1; 1)$ và $AC \cdot BD = \dfrac{41}{4}$. Tìm tọa độ của $C$ và $D$.
