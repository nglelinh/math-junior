---
layout: thtt_article
title: "Sử dụng phương pháp tọa độ để tính thể tích khối đa diện"
slug: "04-su-dung-phuong-phap-toa-do-de-tinh-the-tich-khoi-da-dien"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Văn Vương (GV THPT Nga Sơn, Thanh Hóa)"
issue: 438
month: "12"
year: 2013
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/438/04-su-dung-phuong-phap-toa-do-de-tinh-the-tich-khoi-da-dien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/photos/header-chuan-bi-thi-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong các đề thi tuyển sinh vào Đại học và Cao đẳng, bài toán tính thể tích khối đa diện thường khiến nhiều học sinh lúng túng khi phải dựng thêm đường phụ theo lối hình học tổng hợp, trong khi lại dễ dàng xử lí nếu chuyển sang hình học tọa độ trong không gian $Oxyz$. Việc kết hợp linh hoạt cả hai phương pháp giúp đơn giản hóa đáng kể nhiều bài toán khó. Dưới đây là một số thí dụ minh họa.

**Thí dụ 1 (Đề ĐH khối A, 2011).** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông cân tại $B$ với $AB = BC = 2a$; hai mặt bên $(SAB)$ và $(SAC)$ cùng vuông góc với mặt đáy $(ABC)$. Gọi $M$ là trung điểm $AB$; mặt phẳng đi qua $SM$ và song song với $BC$ cắt cạnh $AC$ tại $N$. Biết góc nhị diện giữa $(SBC)$ và $(ABC)$ bằng $60^\circ$. Hãy tính thể tích khối chóp $S.BCNM$ và khoảng cách giữa hai đường thẳng chéo nhau $AB$ và $SN$ theo $a$.*

**Lời giải.** (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Ta tính được $SA = AB\tan 60^\circ = 2a\sqrt{3}$ và $MN = \dfrac{1}{2}BC = a$. Thể tích khối chóp là:

$$V_{S.BCNM} = \frac{1}{3}SA \cdot S_{BCNM} = \frac{1}{3}SA \cdot \frac{MB}{2}(MN + BC) = a^3\sqrt{3} \quad (\text{đvtt}).$$

Dựng đoạn $MK \parallel SA$ với $MK = SA$ để $SAMK$ là hình chữ nhật. Thiết lập hệ trục tọa độ $Oxyz$ với gốc $O \equiv M(0; 0; 0)$, tia $Ox$ chứa $N$, tia $Oy$ chứa $B$, tia $Oz$ chứa $K$. Khi đó:

$$N(a; 0; 0),\quad B(0; a; 0),\quad S(0; -a; 2a\sqrt{3}),\quad A(0; -a; 0).$$

Suy ra $\overrightarrow{AB} = a(0; 2; 0)$, $\overrightarrow{SN} = a(1; 1; -2\sqrt{3})$, nên $[\overrightarrow{AB}, \overrightarrow{SN}] = -2a^2(2\sqrt{3}; 0; 1)$.

Mặt phẳng $(P)$ đi qua $AB$ và song song với $SN$ có vectơ pháp tuyến $\vec{n} = (2\sqrt{3}; 0; 1)$, phương trình là $2\sqrt{3}x + z = 0$. Do đó:

$$d(AB, SN) = d(N, (P)) = \frac{2a\sqrt{3}}{\sqrt{(2\sqrt{3})^2 + 1}} = \frac{2a\sqrt{39}}{13}. \quad \blacksquare$$

**Thí dụ 2 (Đề ĐH khối A, 2012).** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $a$. Hình chiếu vuông góc của $S$ lên $(ABC)$ là điểm $H$ thuộc cạnh $AB$ thỏa mãn $HA = 2HB$. Biết góc tạo bởi đường thẳng $SC$ với mặt đáy $(ABC)$ bằng $60^\circ$. Tính thể tích khối chóp $S.ABC$ và khoảng cách giữa hai đường thẳng $SA$ và $BC$ theo $a$.*

**Lời giải.** (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $M$ là trung điểm $AB$, suy ra $CM = \dfrac{a\sqrt{3}}{2}$. Dựng $HT \parallel CM$ sao cho $HT = CM$, khi đó $HM = MB - HB = \dfrac{a}{6}$. Chọn hệ trục $Oxyz$ với $H \equiv O(0; 0; 0)$, $T \in Ox$, $A \in Oy$, $S \in Oz$. Ta có tọa độ:

$$A\left(0;\, \frac{2a}{3};\, 0\right),\quad C\left(\frac{a\sqrt{3}}{2};\, \frac{a}{6};\, 0\right),\quad B\left(0;\, -\frac{a}{3};\, 0\right).$$

Từ đó $HC = \sqrt{\left(\dfrac{a\sqrt{3}}{2}\right)^2 + \left(\dfrac{a}{6}\right)^2} = \dfrac{a\sqrt{7}}{3}$ và $SH = HC\tan 60^\circ = \dfrac{a\sqrt{21}}{3}$, nên $S\left(0; 0; \dfrac{a\sqrt{21}}{3}\right)$.

Thể tích khối chóp:

$$V_{S.ABC} = \frac{1}{6}SH \cdot AB \cdot CM = \frac{a^3\sqrt{7}}{12} \quad (\text{đvtt}).$$

Ta có $\overrightarrow{SA} = a\left(0;\, \dfrac{2}{3};\, -\dfrac{\sqrt{21}}{3}\right)$, $\overrightarrow{BC} = a\left(\dfrac{\sqrt{3}}{2};\, \dfrac{1}{2};\, 0\right)$, dẫn đến $[\overrightarrow{SA}, \overrightarrow{BC}] = -a^2\left(\dfrac{\sqrt{21}}{6};\, -\dfrac{\sqrt{7}}{2};\, \dfrac{\sqrt{3}}{3}\right)$.

Mặt phẳng $(P)$ chứa $BC$ và song song $SA$ có VTPT $\vec{n} = \left(\dfrac{\sqrt{21}}{6};\, -\dfrac{\sqrt{7}}{2};\, \dfrac{\sqrt{3}}{3}\right)$, phương trình là $\sqrt{21}x - 3\sqrt{7}y + 2\sqrt{3}z - a\sqrt{7} = 0$. Vậy:

$$d(SA, BC) = d(A, (P)) = \frac{|-2a\sqrt{7} - a\sqrt{7}|}{\sqrt{(\sqrt{21})^2 + (3\sqrt{7})^2 + (2\sqrt{3})^2}} = \frac{a\sqrt{42}}{8}. \quad \blacksquare$$

**Thí dụ 3 (Đề ĐH khối D, 2009).** *Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ vuông tại $B$, $AB = a$, $AA' = 2a$, $AC' = 3a$. Gọi $M$ là trung điểm của $A'C'$ và $I = AM \cap A'C$. Tính thể tích tứ diện $IABC$ và khoảng cách từ đỉnh $A$ tới mặt phẳng $(IBC)$.*

**Lời giải.** (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $AC = \sqrt{A'C^2 - AA'^2} = a\sqrt{5}$, $BC = \sqrt{AC^2 - AB^2} = 2a$, diện tích đáy $S_{ABC} = a^2$. Dựng $AK \parallel BC$ với $AK = BC = 2a$ (nên $AK \perp AB$). Chọn hệ trục $Oxyz$ với $A \equiv O(0; 0; 0)$, $B \in Ox$, $K \in Oy$, $A' \in Oz$:

$$B(a; 0; 0),\quad C(a; 2a; 0),\quad A'(0; 0; 2a),\quad M\left(\frac{a}{2};\, a;\, 2a\right).$$

Ta có $\overrightarrow{AM} = a\left(\dfrac{1}{2}; 1; 2\right)$, $\overrightarrow{A'C} = a(1; 2; -2)$, $\overrightarrow{A'B} = a(1; 0; -2)$, suy ra $[\overrightarrow{A'C}, \overrightarrow{A'B}] = -2a^2(2; 0; 1)$.

Đường thẳng $AM$ có phương trình tham số $x = \dfrac{1}{2}t,\; y = t,\; z = 2t$ ($t \in \mathbb{R}$). Mặt phẳng $(A'BC)$ qua $B$ có VTPT $\vec{n} = (2; 0; 1)$, phương trình $2x + z - 2a = 0$. Giao điểm $I = AM \cap (A'BC)$ là $I\left(\dfrac{a}{3};\, \dfrac{2a}{3};\, \dfrac{4a}{3}\right)$.

Do $(ABC) \equiv (Oxy)$ có phương trình $z = 0$ nên $d(I, (ABC)) = \dfrac{4a}{3}$, từ đó:

$$V_{IABC} = \frac{1}{3}d(I, (ABC)) \cdot S_{ABC} = \frac{4a^3}{9} \quad (\text{đvtt}),$$

$$d(A, (IBC)) = d(A, (A'BC)) = \frac{|-2a|}{\sqrt{2^2 + 1^2}} = \frac{2a\sqrt{5}}{5}. \quad \blacksquare$$

**Thí dụ 4 (Đề ĐH khối B, 2011).** *Cho lăng trụ $ABCD.A'B'C'D'$ có đáy $ABCD$ là hình chữ nhật với $AB = a,\; AD = a\sqrt{3}$. Hình chiếu vuông góc của $A'$ lên mặt đáy $(ABCD)$ là tâm $O = AC \cap BD$. Góc giữa hai mặt phẳng $(ADD'A')$ và $(ABCD)$ bằng $60^\circ$. Tính thể tích lăng trụ và khoảng cách từ $B'$ đến mặt phẳng $(A'BD)$ theo $a$.*

**Lời giải.** (h. 4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-04-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

Dựng $BK \parallel OA'$ với $BK = OA' = b > 0$. Chọn hệ trục $Oxyz$ với $B(0; 0; 0)$, $A \in Ox$, $C \in Oy$, $K \in Oz$. Khi đó $A(a; 0; 0)$, $C(0; a\sqrt{3}; 0)$, $D(a; a\sqrt{3}; 0)$, $A'\left(\dfrac{a}{2};\, \dfrac{a\sqrt{3}}{2};\, b\right)$.

Ta có $\overrightarrow{AD} = a(0; \sqrt{3}; 0)$, $\overrightarrow{AA'} = \left(-\dfrac{a}{2};\, \dfrac{a\sqrt{3}}{2};\, b\right)$, $\overrightarrow{BD} = a(1; \sqrt{3}; 0)$, suy ra $[\overrightarrow{AD}, \overrightarrow{AA'}] = \sqrt{3}a\left(b;\, 0;\, \dfrac{a}{2}\right)$.

Mặt phẳng $(ADD'A')$ có VTPT $\vec{n} = \left(b; 0; \dfrac{a}{2}\right)$, còn $(ABCD)$ có VTPT $\vec{k} = (0; 0; 1)$. Từ giả thiết góc giữa hai mặt phẳng bằng $60^\circ$:

$$\cos 60^\circ = \frac{|\vec{n} \cdot \vec{k}|}{|\vec{n}||\vec{k}|} \Leftrightarrow \frac{1}{2} = \frac{\dfrac{a}{2}}{\sqrt{b^2 + \dfrac{a^2}{4}}} \Leftrightarrow b = \frac{a\sqrt{3}}{2}.$$

Vậy $A'O = \dfrac{a\sqrt{3}}{2}$ và $V_{ABCD.A'B'C'D'} = A'O \cdot AB \cdot BC = \dfrac{3a^3}{2}$ (đvtt).

Mặt phẳng $(A'BD)$ qua $B$ có VTPT $[\overrightarrow{BD}, \vec{k}] = a(\sqrt{3}; -1; 0)$, phương trình là $\sqrt{3}x - y = 0$. Do $B'C \parallel (A'BD)$ nên:

$$d(B', (A'BD)) = d(C, (A'BD)) = \frac{a\sqrt{3}}{2}. \quad \blacksquare$$

**Thí dụ 5 (Đề ĐH khối A, 2010).** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $D$, $AB = AD = 2a,\; CD = a$. Góc giữa $(SBC)$ và $(ABCD)$ bằng $60^\circ$. Gọi $I$ là trung điểm $AD$, biết hai mặt phẳng $(SBI)$ và $(SCI)$ cùng vuông góc với mặt đáy $(ABCD)$. Tính thể tích khối chóp $S.ABCD$ theo $a$.*

**Lời giải.** (h. 5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-04-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 5">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $T$ là trung điểm $BC$, suy ra $IT \perp AD$; đặt $SI = b$. Thiết lập hệ trục $Oxyz$ với $I \equiv O(0; 0; 0)$, $D \in Ox$, $T \in Oy$, $S \in Oz$. Ta có $T\left(0; \dfrac{3a}{2}; 0\right)$, $S(0; 0; b)$, $C(a; a; 0)$, $B(-a; 2a; 0)$.

Từ đó $\overrightarrow{SC} = (a; a; -b)$, $\overrightarrow{BC} = a(2; -1; 0)$, nên $[\overrightarrow{SC}, \overrightarrow{BC}] = -a(b; 2b; 3a)$.

Mặt phẳng $(SBC)$ nhận $\vec{n} = (b; 2b; 3a)$ làm VTPT, mặt phẳng $(ABCD)$ nhận $\vec{k} = (0; 0; 1)$ làm VTPT. Vì góc giữa hai mặt phẳng bằng $60^\circ$:

$$\cos 60^\circ = \frac{|\vec{n} \cdot \vec{k}|}{|\vec{n}||\vec{k}|} \Leftrightarrow \frac{1}{2} = \frac{3a}{\sqrt{b^2 + (2b)^2 + (3a)^2}} \Leftrightarrow b = \frac{3a\sqrt{15}}{5},$$

nên $SI = \dfrac{3a\sqrt{15}}{5}$. Diện tích đáy $S_{ABCD} = \dfrac{1}{2}AD(AB + DC) = 3a^2$ (đvdt). Vậy:

$$V_{S.ABCD} = \frac{1}{3}SI \cdot S_{ABCD} = \frac{3a^3\sqrt{15}}{5} \quad (\text{đvtt}). \quad \blacksquare$$

**Bài tập tự luyện (Đề ĐH khối B, 2010).** *Cho lăng trụ tam giác đều $ABC.A'B'C'$ cạnh đáy $AB = a$, góc tạo bởi hai mặt phẳng $(A'BC)$ và $(ABC)$ bằng $60^\circ$. Gọi $G$ là trọng tâm tam giác $A'BC$. Hãy dùng phương pháp tọa độ tính thể tích lăng trụ và bán kính mặt cầu ngoại tiếp tứ diện $G.ABC$ theo $a$.*
