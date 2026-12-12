---
layout: thtt_article
title: "Một số bài toán liên quan tới trực tâm tam giác"
slug: "04-mot-so-bai-toan-lien-quan-toi-truc-tam-tam-giac"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Trường Sơn (GV THPT Chuyên Lương Văn Tụy, Ninh Bình)"
issue: 449
month: "11"
year: 2014
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/449/04-mot-so-bai-toan-lien-quan-toi-truc-tam-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/photos/header-chuan-bi-thi-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Trong đề thi tuyển sinh Đại học, Cao đẳng, các bài toán hình học tọa độ trong mặt phẳng thường đòi hỏi vận dụng linh hoạt những tính chất hình học phẳng quen thuộc. Bài viết này tổng hợp một số tính chất quan trọng xoay quanh trực tâm tam giác và ứng dụng vào bài toán tọa độ $Oxy$.*

## I. Kiến thức cần nhớ

Xét tam giác $ABC$ nội tiếp đường tròn $(I)$ có trực tâm $H$. Gọi $E, F$ lần lượt là chân đường cao kẻ từ $B, C$, và $M$ là trung điểm cạnh $BC$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-04-h1-truc-tam.svg' | relative_url }}" alt="Hình 1 — Các tính chất trực tâm tam giác">
  <figcaption>Hình 1</figcaption>
</figure>

**Nhận xét 1.** $\overrightarrow{AH} = 2\overrightarrow{IM} = 2\overrightarrow{AJ}$ (với $J$ là trung điểm đoạn $AH$).

**Nhận xét 2.** $IA \perp EF$.

*Chứng minh:* Do $\widehat{CFB} = \widehat{CEB} = 90^\circ$ nên tứ giác $BCEF$ nội tiếp, suy ra $\widehat{ACB} = \widehat{AFE}$. Kẻ tiếp tuyến $At$ của đường tròn $(I)$, ta có $\widehat{ACB} = \widehat{BAt}$, từ đó $\widehat{AFE} = \widehat{BAt}$ nên $At \parallel EF$. Do $IA \perp At$ nên $IA \perp EF$.

**Nhận xét 3.** Giao điểm thứ hai $P$ của đường thẳng $BH$ với đường tròn $(I)$ là điểm đối xứng của $H$ qua $AC$.

**Nhận xét 4.** Gọi $Q$ là chân đường cao hạ từ $A$ của $\triangle ABC$. Khi đó $H$ là tâm đường tròn nội tiếp $\triangle EFQ$.

*(Các nhận xét 1, 3, 4 chứng minh tương tự khá dễ dàng).*

## II. Thí dụ áp dụng

**Thí dụ 1.** *Trong mặt phẳng tọa độ $Oxy$, cho đường tròn $(C): x^2 + y^2 = 25$ ngoại tiếp tam giác nhọn $ABC$ có chân các đường cao hạ từ $B, C$ lần lượt là $M(-1; -3), N(2; -3)$. Tìm tọa độ các đỉnh của $\triangle ABC$ biết điểm $A$ có tung độ âm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-04-h2-thidu1.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**

*Cách 1.* Đường tròn $(C)$ có tâm $O(0; 0)$, bán kính $R = 5$. Ta có $\overrightarrow{MN} = (3; 0)$.
Theo Nhận xét 2, $OA \perp MN$ nên đường thẳng $OA$ đi qua $O$ và nhận $\overrightarrow{MN} = (3; 0)$ làm vectơ pháp tuyến, có phương trình $x = 0$.
Tọa độ $A$ thỏa mãn hệ $\begin{cases} x = 0 \\ x^2 + y^2 = 25 \end{cases}$. Vì $A$ có tung độ âm nên $A(0; -5)$.

Ta có $\overrightarrow{AM} = (-1; 2)$, $\overrightarrow{AN} = (2; 2)$ lần lượt là vectơ chỉ phương của $AC, AB$, suy ra:
- Phương trình $AC$: $2x + y + 5 = 0$.
- Phương trình $AB$: $x - y - 5 = 0$.

Giải giao điểm của $AC$ với $(C)$:
$$\begin{cases} 2x + y + 5 = 0 \\ x^2 + y^2 = 25 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 0;\, y = -5 \\ x = -4;\, y = 3 \end{array}\right. \Rightarrow C(-4; 3).$$
Giải giao điểm của $AB$ với $(C)$:
$$\begin{cases} x - y - 5 = 0 \\ x^2 + y^2 = 25 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 0;\, y = -5 \\ x = 5;\, y = 0 \end{array}\right. \Rightarrow B(5; 0).$$
Kiểm tra thấy $\overrightarrow{AB}\cdot\overrightarrow{AC} > 0, \overrightarrow{BC}\cdot\overrightarrow{BA} > 0, \overrightarrow{CB}\cdot\overrightarrow{CA} > 0$ nên $\triangle ABC$ nhọn. Vậy $A(0; -5), B(5; 0), C(-4; 3)$. $\square$

*Cách 2.* Gọi $H(a; b)$ là trực tâm $\triangle ABC$, và $P, Q$ là giao điểm thứ hai của $CH, BH$ với $(C)$. Theo Nhận xét 3, $P, Q$ đối xứng với $H$ qua $AB, AC$ nên $P(4 - a; -6 - b)$, $Q(-2 - a; -6 - b)$. Thay vào $(C)$:
$$\begin{cases} (4 - a)^2 + (6 + b)^2 = 25 \\ (2 + a)^2 + (6 + b)^2 = 25 \end{cases} \Leftrightarrow \left[\begin{array}{l} a = 1;\, b = -2 \\ a = 1;\, b = -10. \end{array}\right.$$
- Với $H(1; -2)$: $\overrightarrow{HM} = (-2; -1)$, $\overrightarrow{HN} = (1; -1) \Rightarrow \overrightarrow{HM}\cdot\overrightarrow{HN} = -1 < 0$.
- Với $H(1; -10)$: $\overrightarrow{HM} = (-2; 7)$, $\overrightarrow{HN} = (1; 7) \Rightarrow \overrightarrow{HM}\cdot\overrightarrow{HN} = 47 > 0 \Rightarrow \widehat{BAC}$ tù (loại).

Do đó $H(1; -2)$. Từ đây tìm được $AC: 2x + y + 5 = 0$, $AB: x - y - 5 = 0$. Gọi $I$ là trung điểm $BC$, từ $\overrightarrow{AH} = 2\overrightarrow{OI}$ suy ra $I\left(\dfrac{1}{2}; \dfrac{3}{2}\right)$ và $BC: x + 3y - 5 = 0$. Ta thu được $A(0; -5), B(5; 0), C(-4; 3)$. $\square$

*Lời bình:* Với Cách 2, giả thiết tung độ điểm $A$ âm là không cần thiết.

---

**Thí dụ 2.** *Trong mặt phẳng $Oxy$, cho $\triangle ABC$ có $A(-2; -1)$, trực tâm $H(2; 1)$, $BC = 2\sqrt{5}$. Gọi $E, F$ là chân đường cao kẻ từ $B, C$. Lập phương trình đường thẳng $BC$, biết trung điểm $M$ của $BC$ nằm trên $d: x - 2y - 1 = 0$ và có tung độ dương.*

**Lời giải.** Do $M \in d$ nên $M(2a + 1; a)$ với $a > 0$. Gọi $I$ là tâm ngoại tiếp $\triangle ABC$.
Ta có $\overrightarrow{AH} = (4; 2)$, $AH = 2\sqrt{5}$. Từ $\overrightarrow{AH} = 2\overrightarrow{IM}$ suy ra $I(2a - 1; a - 1)$ và $IM = \sqrt{5}$.
Vì $IM \perp BC$ tại trung điểm $M$ nên:
$$IA^2 = \left(\frac{BC}{2}\right)^2 + IM^2 = 10 \Rightarrow (2a + 1)^2 + a^2 = 10 \Leftrightarrow 5a^2 + 4a - 9 = 0 \Leftrightarrow a = 1 \text{ hoặc } a = -\frac{9}{5}.$$
Vì $a > 0$ nên $a = 1 \Rightarrow M(3; 1)$. Đường thẳng $BC$ qua $M(3; 1)$ nhận $\overrightarrow{AH} = (4; 2)$ làm VTPT có phương trình $2x + y - 7 = 0$.

---

**Thí dụ 3.** *Trong mặt phẳng $Oxy$, cho $\triangle ABC$ cân tại $A$, trực tâm $H(-3; 2)$. Gọi $D, E$ là chân đường cao kẻ từ $B, C$. Biết $A \in d: x - 3y - 3 = 0$, điểm $F(-2; 3) \in DE$ và $HD = 2$. Tìm tọa độ $A$.*

**Lời giải.** Tham số hóa $A(3t + 3; t)$ ($t \in \mathbb{R}$). Ta có $\overrightarrow{FA} = (3t + 5; t - 3)$, $\overrightarrow{HA} = (3t + 6; t - 2)$.
Do $\triangle ABC$ cân tại $A$ nên $AH \perp DE$. Áp dụng tính chất hai đường thẳng vuông góc ($AD^2 = AH^2 - HD^2$):
$$FA^2 - FH^2 = DA^2 - DH^2 \Rightarrow FA^2 - FH^2 = AH^2 - 2HD^2$$
$$\Rightarrow (3t + 5)^2 + (t - 3)^2 - 2 = (3t + 6)^2 + (t - 2)^2 - 8 \Rightarrow t = 0.$$
Vậy $A(3; 0)$. $\square$

*Lời bình:* Tính chất cốt lõi được dùng là: với 4 điểm $A, B, C, D$, nếu $AB \perp CD$ thì $AC^2 - AD^2 = BC^2 - BD^2$.

---

**Thí dụ 4.** *Trong mặt phẳng $Oxy$, cho $\triangle ABC$ cân tại $A$, hai đường cao $BE, CF$ cắt nhau tại $H(2; 2)$, biết $HE = 3$. Tìm tọa độ đỉnh $A$ biết $A \in d: x + y + 12 = 0$ và khoảng cách từ $A$ đến $EF$ nhỏ nhất.*

**Lời giải.** Dễ thấy $H \notin d$. Đặt $A(t; -t - 12)$ ($t \in \mathbb{R}$), suy ra $\overrightarrow{HA} = (t - 2; -t - 14)$.
Vì $\triangle ABC$ cân tại $A$ nên $AH \perp FE$. Trong tam giác vuông $HAE$:
$$AE^2 = AH^2 - HE^2 = (t - 2)^2 + (t + 14)^2 - 9 = 2t^2 + 24t + 191,$$
và
$$d(A, EF) = \frac{AE^2}{AH} = \frac{2t^2 + 24t + 191}{\sqrt{2t^2 + 24t + 200}} = \sqrt{2(t + 6)^2 + 128} - \frac{9}{\sqrt{2(t + 6)^2 + 128}} \ge \frac{128 - 9}{8\sqrt{2}} = \frac{119\sqrt{2}}{16}.$$
Đẳng thức xảy ra khi $t = -6$. Vậy khoảng cách từ $A$ đến $EF$ nhỏ nhất bằng $\dfrac{119\sqrt{2}}{16}$ khi $A(-6; -6)$. $\square$

---

**Thí dụ 5.** *Trong mặt phẳng $Oxy$, cho $\triangle ABC$ cân tại $A$, $N$ là trung điểm $AB$. Gọi $E(7; 1), F\left(\dfrac{11}{5}; \dfrac{13}{5}\right)$ là chân đường cao hạ từ $B, C$. Tìm tọa độ $A$ biết phương trình đường thẳng $CN$ là $2x + y - 13 = 0$.*

**Lời giải.** Gọi $G$ là trọng tâm $\triangle ABC$. Do $\triangle ABC$ cân tại $A$ nên $AG$ là đường trung trực của $EF$, có phương trình $-3x + y + 12 = 0$.
Giao điểm $G$ của $AG$ và $CN$ thỏa mãn $\begin{cases} 2x + y - 13 = 0 \\ -3x + y + 12 = 0 \end{cases} \Rightarrow G(5; 3)$.
Đặt $A(a; 3a - 12) \in AG$, $C(c; 13 - 2c) \in CN$. Vì $G$ là trọng tâm nên $B(15 - a - c; 8 - 3a + 2c)$.
Ta có $\overrightarrow{CB} = (15 - a - 2c; -5 - 3a + 4c)$, $\overrightarrow{EB} = (8 - a - c; 7 - 3a + 2c)$, $\overrightarrow{EC} = (c - 7; 12 - 2c)$.
Từ $AG \perp BC$ và $EB \perp EC$ ta lập hệ:
$$\begin{cases} (15 - a - 2c) + 3(-5 - 3a + 4c) = 0 \\ (8 - a - c)(c - 7) + (7 - 3a + 2c)(12 - 2c) = 0 \end{cases} \Leftrightarrow a = c = 7.$$
Khi đó $A(7; 9), B(1; 1), C(7; -1)$. $\square$

---

**Thí dụ 6.** *Trong mặt phẳng $Oxy$, cho $\triangle ABC$ nội tiếp đường tròn tâm $I(1; 2)$, bán kính $R = 5$. Chân đường cao hạ từ $B, C$ là $H(3; 3), K(0; -1)$. Viết phương trình đường tròn ngoại tiếp tứ giác $BCHK$, biết tung độ điểm $A$ dương.*

**Lời giải.** Ta có $\overrightarrow{KH} = (3; 4)$. Theo Nhận xét 2, $IA \perp HK$ nên phương trình $IA$: $\begin{cases} x = 1 + 4t \\ y = 2 - 3t \end{cases}$ ($t \in \mathbb{R}$).
Điểm $A(1 + 4t; 2 - 3t)$ có tung độ dương nên $t < \dfrac{2}{3}$. Từ $IA = 5 \Leftrightarrow 16t^2 + 9t^2 = 25 \Rightarrow t = -1 \Rightarrow A(-3; 5)$.
Từ đó lập được phương trình $AB: 2x + y + 1 = 0$, $AC: x + 3y - 12 = 0$, $BH: 3x - y - 6 = 0$, $CK: x - 2y - 2 = 0$, suy ra $B(1; -3)$ và $C(6; 2)$.
Tâm $J$ đường tròn ngoại tiếp tứ giác nội tiếp $BCHK$ là trung điểm $BC$: $J\left(\dfrac{7}{2}; -\dfrac{1}{2}\right)$.
Phương trình đường tròn ngoại tiếp tứ giác $BCHK$ là:
$$\left(x - \frac{7}{2}\right)^2 + \left(y + \frac{1}{2}\right)^2 = \frac{25}{2}.$$

*Lời bình:* Có thể tìm tâm $V$ của đường tròn ngoại tiếp $\triangle AHK$, rồi suy ra $J$ nhờ Nhận xét 1.

---

**Thí dụ 7.** *Viết phương trình ba cạnh của $\triangle ABC$ biết $E(-1; -2), F(2; 2), Q(-1; 2)$ lần lượt là chân ba đường cao hạ từ $A, B, C$.*

**Lời giải.** Theo Nhận xét 4, trực tâm $H$ của $\triangle ABC$ là tâm nội tiếp $\triangle EFQ$.
Gọi $U$ là giao điểm của $AE$ với $QF$:
$$\frac{UQ}{UF} = \frac{EQ}{EF} = \frac{4}{5} \Rightarrow \overrightarrow{UQ} = -\frac{4}{5}\overrightarrow{UF} \Rightarrow U\left(\frac{1}{3}; 2\right).$$
$$\frac{HU}{HE} = \frac{FU}{FE} = \frac{1}{3} \Rightarrow \overrightarrow{HU} = -\frac{1}{3}\overrightarrow{HE} \Rightarrow H(0; 1).$$
Từ đó viết được phương trình các cạnh:
- $AB: -x + y - 3 = 0$.
- $AC: 2x + y - 6 = 0$.
- $BC: x + 3y + 7 = 0$.

## III. Bài tập tự luyện

1. Trong mặt phẳng $Oxy$, cho $\triangle ABC$ có $C(-3; 0)$, đường thẳng qua chân hai đường cao hạ từ $A, B$ có phương trình $7x + y + 5 = 0$. Viết phương trình đường tròn ngoại tiếp $\triangle ABC$ biết $M(4; 1)$ thuộc đường tròn đó.
2. Trong mặt phẳng $Oxy$, cho $\triangle ABC$ cân tại $A$, gọi $M$ và $K\left(\dfrac{6}{5}; \dfrac{-3}{5}\right)$ là chân đường cao hạ từ $A, B$. Điểm $E(-3; 0)$ đối xứng với $M$ qua trung điểm $N$ của $AB$. Tìm tọa độ các đỉnh $\triangle ABC$ biết $M \in d: 4x + y - 2 = 0$.
3. Trong mặt phẳng $Oxy$, cho $\triangle ABC$ cân tại $A$, $BC: 2x + y - 2 = 0$; $E, F$ là chân đường cao kẻ từ $B, C$. Đường thẳng $BE: x + y + 1 = 0$, điểm $M(1; 1) \in CF$. Tìm tọa độ các đỉnh $\triangle ABC$.
4. Trong mặt phẳng $Oxy$, cho $\triangle ABC$ nội tiếp đường tròn bán kính $R = \sqrt{10}$, trọng tâm $G\left(\dfrac{11}{3}; \dfrac{7}{3}\right)$. Các điểm $K(4; 4), H(3; 1)$ là chân đường cao hạ từ $A, B$. Tìm tọa độ các đỉnh $\triangle ABC$.
5. Trong mặt phẳng $Oxy$, cho $\triangle ABC$ có chân đường cao hạ từ $B, C$ là $K(-2; 2), E(2; 2)$. Điểm $P\left(\dfrac{16}{5}; \dfrac{-2}{5}\right)$ là hình chiếu vuông góc của $E$ lên $BC$. Tìm tọa độ các đỉnh $\triangle ABC$.
6. Cho tam giác nhọn $ABC$ với hai đường cao $AK, CD$ và trực tâm $H$. Biết đường tròn ngoại tiếp $\triangle DHK$ có phương trình $(x - 2)^2 + y^2 = 5$, trung điểm $AC$ là $P(7; 5)$. Tìm tọa độ $A, B, C$ biết $BC$ đi qua $Q(1; 4)$ và hoành độ điểm $D$ lớn hơn 3.
7. Trong mặt phẳng $Oxy$, cho $\triangle ABC$ có $A(2; 3)$, chân đường cao hạ từ $A, B$ là $H\left(\dfrac{-7}{13}; \dfrac{-17}{13}\right)$, $K\left(\dfrac{-1}{10}; \dfrac{23}{10}\right)$. Gọi $I$ là tâm ngoại tiếp $\triangle ABC$, $E$ thuộc cung nhỏ $AB$. Kẻ $EM \perp BC, EN \perp AC$. Tìm tọa độ $E$ để $MN$ lớn nhất.
8. Trong mặt phẳng $Oxy$, cho $\triangle ABC$ có chân đường cao từ $B, C$ là $E(7; 1), F\left(\dfrac{11}{5}; \dfrac{13}{5}\right)$. Tìm tọa độ $A$ biết $BC: 2x + y - 13 = 0$ và điểm $B$ có tung độ dương.
9. Cho $\triangle ABC$ trực tâm $H$, đường tròn ngoại tiếp $\triangle HBC$ có phương trình $x^2 + y^2 - x - 5y + 4 = 0$. Điểm $H \in \Delta: 3x - y - 4 = 0$, $M(2; 3)$ là trung điểm $AB$. Tìm tọa độ các đỉnh $\triangle ABC$.
