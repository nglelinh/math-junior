---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 42 & Đề bài toán 44"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-42"
section: "Nhiều cách giải cho một bài toán"
author: "Lê Văn Nam, Lê Mai & Nguyễn Quang Nam"
issue: 521
month: 11
year: 2020
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/521/11-nhieu-cach-giai-cho-mot-bai-toan-42/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Giải Bài toán 42

*Lê Văn Nam (GV THPT Minh Hòa, Yên Lập, Phú Thọ)*

**Bài toán 42.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông tâm $O$, $SA$ vuông góc với đáy. Cho $AB = a,\; SA = a\sqrt{2}$. Gọi $H, K$ lần lượt là hình chiếu của $A$ trên $SB, SD$. Tính khoảng cách từ điểm $O$ đến mặt phẳng $(AHK)$.*

**Phân tích.** Khối chóp $A.OHK$ và $A.SBD$ có chung đỉnh, đáy cùng nằm trên một mặt phẳng nên dễ dàng tính được thể tích khối chóp $O.AHK$; hơn nữa tam giác $AHK$ cân nên tính được diện tích của nó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/figures/ncg-bai42.svg' | relative_url }}" alt="Hình vẽ Bài toán 42: Hình chóp S.ABCD">
  <figcaption>Hình vẽ Bài toán 42</figcaption>
</figure>

#### Nhóm cách 1, 2, 3: Dùng công thức $d\bigl(O; (AHK)\bigr) = \dfrac{3 V_{OAHK}}{S_{AHK}}$

**Cách 1.** Tính trực tiếp $V_{OAHK} = V_{AOHK} = \dfrac{1}{3} d\bigl(A; (OHK)\bigr) \cdot S_{OHK}$.

Ta có:
$$\frac{1}{AH^2} = \frac{1}{AB^2} + \frac{1}{AS^2} = \frac{3}{2a^2} \Rightarrow AH = \frac{a\sqrt{6}}{3}, \quad \Delta SAD = \Delta SAB \Rightarrow AK = AH = \frac{a\sqrt{6}}{3}.$$
Vì $HK$ và $BD$ đồng phẳng và cùng vuông góc với $SC$ nên $HK \parallel BD$. Gọi $I$ là giao điểm của $SC$ và $(AHK)$. Dễ thấy $SC \perp (AHK)$ nên $AI \perp SC$, suy ra $I$ là trung điểm của $SC$ (vì $SA = AC = a\sqrt{2}$). Đường thẳng $AI$ cắt $SO$ tại trọng tâm $G$ của $\Delta SAC$, $G \in HK$, nên
$$\frac{HK}{BD} = \frac{SG}{SO} = \frac{2}{3} \Rightarrow HK = \frac{2}{3}BD = \frac{2\sqrt{2}a}{3}.$$
Tam giác $AHK$ cân tại $A$ có $G$ là trung điểm của $HK$ nên $AG \perp HK$ và
$$AG = \frac{2}{3}AI = \frac{2}{3} \cdot \frac{1}{2}SC = \frac{1}{3} \cdot 2a = \frac{2a}{3}, \quad S_{AHK} = \frac{1}{2} AG \cdot HK = \frac{1}{2} \cdot \frac{2a}{3} \cdot \frac{2\sqrt{2}a}{3} = \frac{2\sqrt{2}a^2}{9}.$$
Tứ diện $ASBD$ vuông tại $A$ có đường cao $h = d\bigl(A; (SBD)\bigr)$ thỏa mãn
$$\frac{1}{h^2} = \frac{1}{AS^2} + \frac{1}{AB^2} + \frac{1}{AD^2} = \frac{5}{2a^2} \Rightarrow h = \frac{a\sqrt{10}}{5}.$$
Tam giác $OHK$ cân tại $O$ có $OG = \dfrac{1}{3}SO = \dfrac{a\sqrt{10}}{6}$ nên diện tích là
$$S_{OHK} = \frac{1}{2} OG \cdot HK = \frac{1}{2} \cdot \frac{a\sqrt{10}}{6} \cdot \frac{2\sqrt{2}a}{3} = \frac{\sqrt{5}a^2}{9} \Rightarrow V_{OAHK} = \frac{1}{3} S_{OHK} \cdot h = \frac{\sqrt{2}a^3}{27}.$$
Vậy
$$d\bigl(O; (AHK)\bigr) = \frac{3V_{OAHK}}{S_{AHK}} = \frac{3 \cdot \dfrac{\sqrt{2}a^3}{27}}{\dfrac{2\sqrt{2}a^2}{9}} = \frac{a}{2}.$$

**Cách 2.** Sử dụng tỉ số thể tích $V_{OAHK} = \dfrac{2}{9} V_{SABD}$.

Từ $HK = \dfrac{2}{3}BD$ và $OG = \dfrac{1}{3}SO$, suy ra
$$S_{OHK} = \frac{1}{2} HK \cdot OG = \frac{2}{9} S_{SBD} \Rightarrow V_{AOHK} = \frac{2}{9} V_{SABD} = \frac{2}{9} \cdot \frac{1}{3} SA \cdot \frac{1}{2} AB \cdot AD = \frac{a^3\sqrt{2}}{27}.$$
Tiếp tục tính $d\bigl(O; (AHK)\bigr) = \dfrac{3V_{OAHK}}{S_{AHK}} = \dfrac{a}{2}$ như Cách 1.

**Cách 3.** Sử dụng phương pháp tọa độ để tính $V_{OAHK}$.

Chọn hệ trục tọa độ $Oxyz$ sao cho $A(0; 0; 0),\; B(a; 0; 0),\; D(0; a; 0),\; S(0; 0; a\sqrt{2})$. Từ tỉ số $SH/SB = SK/SD = 2/3$ (như Cách 1) suy ra tọa độ:
$$H\!\left(\frac{2a}{3};\; 0;\; \frac{a\sqrt{2}}{3}\right), \quad K\!\left(0;\; \frac{2a}{3};\; \frac{a\sqrt{2}}{3}\right), \quad O\!\left(\frac{a}{2};\; \frac{a}{2};\; 0\right).$$
*(Lưu ý: bản in gốc hoán đổi hoành độ và tung độ của $H$ và $K$; kết quả tích có hướng vẫn có cùng độ lớn.)* Khi đó
$$\left[\overrightarrow{AH}, \overrightarrow{AK}\right] = \left(-\frac{2\sqrt{2}a^2}{9};\; -\frac{2\sqrt{2}a^2}{9};\; \frac{4a^2}{9}\right) \Rightarrow \left\lvert \left[\overrightarrow{AH}, \overrightarrow{AK}\right] \cdot \overrightarrow{AO} \right\rvert = \frac{2\sqrt{2}a^3}{9}.$$
Suy ra $V_{OAHK} = \dfrac{1}{6}\left\lvert \left[\overrightarrow{AH}, \overrightarrow{AK}\right] \cdot \overrightarrow{AO} \right\rvert = \dfrac{a^3\sqrt{2}}{27}$, từ đó tính được $d\bigl(O; (AHK)\bigr) = \dfrac{a}{2}$.

#### Nhóm cách 4, 5, 6, 7: Tính khoảng cách trực tiếp

**Cách 4.** Trượt đỉnh về chân đường cao.

Ta có:
$$d\bigl(O; (AHK)\bigr) = d\bigl(A; (OHK)\bigr) \cdot \frac{S_{OHK}}{S_{AHK}} = d\bigl(A; (SBD)\bigr) \cdot \frac{S_{OHK}}{S_{AHK}} = \frac{a\sqrt{10}}{5} \cdot \frac{\sqrt{5}a^2}{9} \cdot \frac{9}{2\sqrt{2}a^2} = \frac{a}{2}.$$

**Cách 5.** Sử dụng công thức khoảng cách trong hệ tọa độ $Oxyz$.

Với hệ tọa độ như Cách 3, vectơ pháp tuyến của mặt phẳng $(AHK)$ là $\vec{n}_{(AHK)} = (1;\; 1;\; -\sqrt{2})$, nên phương trình $(AHK)$ là $x + y - \sqrt{2}z = 0$. Do đó:
$$d\bigl(O; (AHK)\bigr) = \frac{\left\lvert \dfrac{a}{2} + \dfrac{a}{2} \right\rvert}{\sqrt{1^2 + 1^2 + (-\sqrt{2})^2}} = \frac{a}{2}.$$

**Cách 6.** Xác định trực tiếp chân đường cao hạ từ $O$ xuống $(AHK)$.

Vì $AH \perp SB$ và $AH \perp BC$ (do $BC \perp (SAB)$) nên $AH \perp SC$; tương tự $AK \perp SC$, suy ra $SC \perp (AHK)$. Gọi $I = SC \cap (AHK)$ và $J$ là trung điểm $AI$, khi đó $OJ \parallel SC \Rightarrow OJ \perp (AHK)$. Do $\Delta SAC$ cân tại $A$ ($SA = AC = a\sqrt{2}$) nên $I$ là trung điểm $SC$, và
$$OJ = \frac{1}{2}IC = \frac{1}{4}SC = \frac{1}{4} \cdot 2a = \frac{a}{2}.$$

**Cách 7.** Đưa khoảng cách từ điểm đến mặt phẳng về khoảng cách từ đường thẳng đến mặt phẳng.

Theo Cách 6 đã chứng minh $OJ \perp (AHK)$. Mặt khác $BD \perp AO$ và $BD \perp SA$ nên $BD \perp (SAO) \Rightarrow BD \perp OJ$. Suy ra $d\bigl(O; (AHK)\bigr) = d\bigl(BD; (AHK)\bigr) = OJ = \dfrac{a}{2}$.

*Nhận xét (Lê Mai, Hà Nội):* Ngoài 7 cách giải của tác giả Lê Văn Nam, Tòa soạn hoan nghênh hai bạn đọc Trương Quang An (Quảng Ngãi) và Nguyễn Hùng Cường (Bình Định) đã gửi các lời giải tương tự.

---

### Đề Bài toán 44

*Nguyễn Quang Nam (GV THPT Quỳ Hợp 2, Nghệ An)*

**Bài toán 44.** *Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$. Điểm $M$ bất kỳ thuộc cung nhỏ $BC$. Chứng minh rằng $MA = MB + MC$.*

*(Hạn gửi lời giải về Tòa soạn: trước ngày 31/12/2020.)*
