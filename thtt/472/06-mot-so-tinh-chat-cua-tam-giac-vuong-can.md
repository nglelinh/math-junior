---
layout: thtt_article
title: "Một số tính chất của tam giác vuông cân"
slug: 06-mot-so-tinh-chat-cua-tam-giac-vuong-can
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Nguyễn Văn Hoàng (GV THPT chuyên Quang Trung, Bình Phước)"
issue: 472
month: "10"
year: 2016
magazine_pages: "10–14, tiếp tr. 33"
pages: [12, 13, 14, 15, 16, 35]
lang: vi
permalink: /thtt/472/06-mot-so-tinh-chat-cua-tam-giac-vuong-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/header-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

*Các hình đặc biệt luôn có nhiều tính chất đẹp, tam giác vuông cân là một trong những hình như thế. Khi khai thác tam giác vuông cân ta thấy xuất hiện nhiều tính chất khá thú vị. Một trong những yêu cầu của bài toán hình học tọa độ là phát hiện ra một số tính chất hình học như: vuông góc, song song, hai góc bằng nhau, đường trung trực, ba điểm thẳng hàng, điểm thuộc đường tròn,... và có kiến thức cũng như kỹ năng chứng minh các tính chất trên. Trong bài viết này tác giả đưa ra một số tính chất của tam giác vuông cân và các thí dụ tương ứng để giúp thêm học sinh chuẩn bị tốt kiến thức về hình học tọa độ và có thể tiếp cận với nhiều bài toán mới.*

### Tính chất 1
Cho tam giác $ABC$ vuông cân tại $A$. Khi đó $\widehat{ABC} = \widehat{ACB} = 45^\circ$.

#### Thí dụ 1
Trong mặt phẳng với hệ trục $Oxy$, $\triangle ABC$ vuông cân tại $A$. Gọi $K$ là trung điểm đoạn $AC$. Đường thẳng qua $C$ vuông góc với $BK$ cắt đường thẳng $AB$ tại $N(-1; 3)$. Tìm tọa độ $A, B, C$ biết $BC : 3x + y - 15 = 0$ và điểm $B$ có tung độ nhỏ hơn $2$.

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Đường thẳng $AB$ qua $N$ và tạo với đường thẳng $BC$ một góc $45^\circ$ nên ta lập phương trình đường thẳng như sau: Gọi $\vec{n} = (a; b)$, $(a^2 + b^2 \ne 0)$ là một VTPT của đường thẳng $AB$ và $\vec{n}_1 = (3; 1)$ là một VTPT của đường thẳng $BC$. Khi đó:

$$\cos 45^\circ = \frac{|\vec{n} \cdot \vec{n}_1|}{|\vec{n}| \cdot |\vec{n}_1|} \Leftrightarrow \frac{1}{\sqrt{2}} = \frac{|3a + b|}{\sqrt{a^2 + b^2}\sqrt{10}} \Leftrightarrow 4a^2 + 6ab - 4b^2 = 0 \Leftrightarrow \left[ \begin{aligned} b &= 2a \\ a &= -2b \end{aligned} \right.$$

- Với $a = -2b \Rightarrow AB : -2x + y - 5 = 0 \Rightarrow B(2; 9)$ (loại).
- Với $b = 2a \Rightarrow AB : x + 2y - 5 = 0 \Rightarrow B(5; 0)$ (thỏa mãn).

Gọi $M$ là hình chiếu vuông góc của $N$ trên đường thẳng $BC$. Khi đó PT đường thẳng $MN$ là: $x - 3y + 10 = 0$.

Vì $M = MN \cap BC$ nên $M\left(\dfrac{7}{2}; \dfrac{9}{2}\right)$.

Từ $\triangle CMK \sim \triangle CAB$ suy ra: $CM \cdot CB = CK \cdot CA \Rightarrow CM = \dfrac{CK \cdot CA}{CB} = \dfrac{CA^2}{2\sqrt{2}CA} = \dfrac{CA}{2\sqrt{2}} = \dfrac{1}{4}CB$.

Suy ra $\overrightarrow{CM} = \dfrac{1}{4}\overrightarrow{CB}$, tìm được $C(3; 6)$.

Đường thẳng $AC$ có PT: $2x - y = 0$. Từ đó $A(1; 2)$. Vậy $A(1; 2)$, $B(5; 0)$ và $C(3; 6)$.

*Bình luận.* Có thể tìm tọa độ $B$ bằng cách khác như sau: Viết PT đường thẳng $NM$ và tìm tọa độ của $M$. Vì $\triangle MBN$ là tam giác vuông cân nên tìm được tọa độ điểm $B$. Ta có thể tìm tọa độ điểm $C$ bằng cách khác như sau: Vì $\triangle ANK$ và $\triangle MKC$ là các tam giác vuông cân nên $\dfrac{NK}{MK} = \dfrac{\sqrt{2}AK}{KC/\sqrt{2}} = 2 \Rightarrow \overrightarrow{NK} = 2\overrightarrow{KM}$. Từ đó tìm được tọa độ điểm $K$, viết phương trình đường thẳng $AC$ qua $K$ và tạo với $BC$ một góc $45^\circ$, rồi tìm được tọa độ điểm $C$ và $B$.

---

### Tính chất 2
Cho $\triangle ABC$ vuông cân tại $A$. Gọi $H$ là trung điểm của đoạn $BC$, $D$ là hình chiếu vuông góc của $H$ trên đường thẳng $AC$ và $M$ là trung điểm của đoạn $HD$. Khi đó $AM \perp BD$.

**Chứng minh.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tính chất 2">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $\dfrac{AB}{AD} = 2 = \dfrac{AD}{DM}$ nên $\triangle ABD \sim \triangle DAM$, suy ra $\widehat{DAM} = \widehat{ABD}$. Mặt khác $\triangle ABC$ vuông tại $A$ nên $AM$ là đường cao của $\triangle ABD$ hay $AM \perp BD$ (đpcm).

#### Thí dụ 2
Trong mặt phẳng với hệ trục $Oxy$, cho $\triangle ABC$ vuông cân tại $A$ có $H$ là trung điểm của $BC$, $D$ là hình chiếu vuông góc của $H$ trên $AC$ và $M$ là trung điểm $HD$. Đường thẳng $BD$ qua $E(0; 4)$ và đường thẳng $AC$ qua $F(-1; 5)$. Tìm tọa độ các đỉnh $A, B, C$ biết đường thẳng $AM$ có phương trình $x - 3y + 14 = 0$ và điểm $A$ có hoành độ âm.

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

Đường thẳng $BD$ qua $E$ và $BD \perp AM$ (chứng minh trên) nên có PT: $3x + y - 4 = 0$.

Đường thẳng $AC$ qua $F$ tạo với $AM$ góc $\widehat{DAM}$ mà $\tan \widehat{DAM} = \dfrac{1}{2} \Rightarrow \cos \widehat{DAM} = \dfrac{2}{\sqrt{5}}$.

Gọi $\vec{n} = (a; b)$, $(a^2 + b^2 \ne 0)$ là một VTPT của đường thẳng $AC$ và $\vec{n}_1 = (1; -3)$ là một VTPT của đường thẳng $AM$. Khi đó:

$$\cos \widehat{DAM} = \frac{|\vec{n} \cdot \vec{n}_1|}{|\vec{n}| \cdot |\vec{n}_1|} \Leftrightarrow \frac{2}{\sqrt{5}} = \frac{|a - 3b|}{\sqrt{a^2 + b^2}\sqrt{10}} \Leftrightarrow 7a^2 + 6ab - b^2 = 0 \Leftrightarrow \left[ \begin{aligned} b &= -a \\ b &= 7a \end{aligned} \right.$$

- Với $b = -a \Rightarrow AC : x - y + 6 = 0 \Rightarrow A(-2; 4)$ (thỏa mãn).
- Với $b = 7a \Rightarrow AC : x + 7y - 34 = 0 \Rightarrow A\left(\dfrac{2}{5}; \dfrac{24}{5}\right)$ (loại).

Vì $D = AC \cap BD$ nên $D\left(-\dfrac{1}{2}; \dfrac{11}{2}\right)$ và $C(1; 7)$.

Phương trình của $HD$: $x + y - 5 = 0 \Rightarrow M\left(\dfrac{1}{4}; \dfrac{19}{4}\right) \Rightarrow H(1; 4) \Rightarrow B(1; 1)$.

Vậy $A(-2; 4)$, $B(1; 1)$, $C(1; 7)$.

---

### Tính chất 3
Cho $\triangle ABC$ vuông cân tại $A$. Gọi $M$ là trung điểm $BC$. Lấy $E$ là điểm bất kì trên cạnh $BC$. Gọi $H, K$ lần lượt là hình chiếu của $B, C$ trên đường thẳng $AE$. Khi đó $\triangle MHK$ là tam giác vuông cân tại $M$.

**Chứng minh.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tính chất 3">
  <figcaption>Hình 4</figcaption>
</figure>

Ta có hai tứ giác $AKMC$ và $ABHM$ là các tứ giác nội tiếp nên:

$$\widehat{MKH} = \widehat{ACM} = 45^\circ, \qquad \widehat{MHK} = \widehat{MBA} = 45^\circ.$$

Suy ra $\triangle MHK$ vuông cân tại $M$.

#### Thí dụ 3
Trong mặt phẳng với hệ trục $Oxy$, cho $\triangle ABC$ vuông cân tại $A$, $M\left(\dfrac{5}{2}; \dfrac{5}{2}\right)$ là trung điểm $BC$. Lấy điểm $E$ trên cạnh $BC$. Gọi $H, K$ lần lượt là hình chiếu của $B, C$ trên $AE$. Tìm tọa độ $A, B, C$ biết $H(2; 4)$, $K$ là trung điểm của $HA$ và $K$ có hoành độ nhỏ hơn $2$.

**Lời giải.** (h.4) Theo chứng minh trên $\triangle MHK$ là tam giác vuông cân tại $M$, nên đường thẳng $MK$ qua $M$ vuông góc $HM$ có PT: $x - 3y + 5 = 0$.

Gọi $K(3a - 5; a) \in MK$. Vì $MH = MK$ nên tìm được $K(1; 2)$ hoặc $K(4; 3)$ (loại).

Vì $K$ là trung điểm $HA$ nên $A(0; 0)$.

Đường thẳng $BH$ qua $H$ và vuông góc $AH$ nên có PT: $x + 2y - 10 = 0$.

Gọi $B(10 - 2b; b) \in BH$. PT đường trung trực của $HM$ là $d : 2x - 6y + 15 = 0$.

Trung điểm $AB$ thuộc $d$ nên có PT

$$2\left(\frac{10 - 2b}{2}\right) - 6\frac{b}{2} + 15 = 0 \Leftrightarrow b = 5.$$

Do đó $B(0; 5)$. Vì $M$ là trung điểm $BC$ nên $C(5; 0)$. Vậy $A(0; 0)$, $B(0; 5)$, $C(5; 0)$.

---

### Tính chất 4
Cho $\triangle ABC$ vuông cân tại $A$. Gọi $M$ là trung điểm $BC$. Gọi $G$ là trọng tâm tam giác $ABM$ và $D$ là điểm thuộc đoạn $MC$ sao cho $GA = GD$. Khi đó $\triangle AGD$ vuông cân tại $G$.

**Chứng minh.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tính chất 4">
  <figcaption>Hình 5</figcaption>
</figure>

Ta có $GA = GB = GD$ nên $G$ là tâm của đường tròn $(ABD)$. Mặt khác $\widehat{B} = 45^\circ$ nên $\widehat{AGD} = 2\widehat{B} = 90^\circ \Rightarrow \triangle AGD$ vuông cân tại $G$.

#### Thí dụ 4
Trong mặt phẳng với hệ trục $Oxy$, cho $\triangle ABC$ vuông cân tại $A$, gọi $M$ là trung điểm $BC$ và $G$ là trọng tâm $\triangle ABM$. Điểm $D(7; -2)$ thuộc đoạn $MC$ sao cho $GA = GD$. Tìm tọa độ điểm $A$ và viết phương trình đường thẳng $AB$ biết $AG : 3x - y - 13 = 0$ và điểm $A$ có hoành độ nhỏ hơn $4$.

**Lời giải.** (h.5) Ta có $GA = GD = d(D; AG) = \sqrt{10} \Rightarrow AD^2 = 20$.

Gọi $A(a; 3a - 13)$, $a < 4$. Từ $AD^2 = 20 \Leftrightarrow (a - 7)^2 + (3a - 11)^2 = 20 \Leftrightarrow a = 3$ hoặc $a = 5$ (loại), suy ra $A(3; -4)$.

Gọi $\vec{n} = (a; b)$, $(a^2 + b^2 \ne 0)$ là một VTPT của đường thẳng $AB$ và $\vec{n}_1 = (3; -1)$ là một VTPT của đường thẳng $AG$. Khi đó:

$$\cos \widehat{NAG} = \frac{|\vec{n} \cdot \vec{n}_1|}{|\vec{n}| \cdot |\vec{n}_1|} \Leftrightarrow \frac{3}{\sqrt{10}} = \frac{|3a - b|}{\sqrt{a^2 + b^2}\sqrt{10}} \Leftrightarrow 6ab + 8b^2 = 0 \Leftrightarrow \left[ \begin{aligned} b &= 0 \\ 3a &= -4b \end{aligned} \right.$$

- Với $b = 0 \Rightarrow AB : x - 3 = 0$.
- Với $3a = -4b \Rightarrow AB : 4x - 3y - 24 = 0$. Nhận thấy với $AB : 4x - 3y - 24 = 0$ ta có $d(D; AB) = 2 < d(D; AG) = \sqrt{10}$, trường hợp này không thỏa mãn.

Vậy $A(3; -4)$ và $AB : x - 3 = 0$.

---

### Tính chất 5
Cho $\triangle ABC$ vuông cân tại $A$. Gọi $M, N$ lần lượt là trung điểm của đoạn $AC$ và $BC$. Gọi $G$ là trọng tâm $\triangle ABC$. Đường thẳng qua $A$ vuông góc với $BM$ cắt $BC$ tại $E$. Khi đó $NM$ là đường trung trực của $GE$.

**Chứng minh.** (h.6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tính chất 5">
  <figcaption>Hình 6</figcaption>
</figure>

Ta có $G$ là trực tâm $\triangle ABE$ nên $GE \perp NM$, mặt khác $\triangle ABC$ vuông cân nên $\triangle NAC$ vuông cân nên $\triangle NGE$ vuông cân, do đó $NM$ là đường trung trực của $GE$.

#### Thí dụ 5
Trong mặt phẳng với hệ trục $Oxy$, cho $\triangle ABC$ vuông cân tại $A$. $M$ là trung điểm $AC$. Đường thẳng qua $A$ vuông góc với $BM$ cắt $BC$ tại $E(2; 1)$. Trọng tâm $\triangle ABC$ là $G(2; 2)$. Tìm tọa độ các đỉnh $A, B, C$.

**Lời giải.** (h.6) Theo chứng minh trên $NM$ là đường trung trực của $GE$ nên phương trình $MN : y = \dfrac{3}{2}$.

Gọi $N\left(n; \dfrac{3}{2}\right) \in MN$. Ta có $GN = \dfrac{1}{\sqrt{2}}GE = \dfrac{1}{\sqrt{2}}$ nên:

$$(n - 2)^2 + \frac{1}{4} = \frac{1}{2} \Leftrightarrow n = \frac{3}{2} \text{ hoặc } n = \frac{5}{2}.$$

Do đó ta tìm được $N\left(\dfrac{3}{2}; \dfrac{3}{2}\right)$ hoặc $N\left(\dfrac{5}{2}; \dfrac{3}{2}\right)$.

- Với $N\left(\dfrac{3}{2}; \dfrac{3}{2}\right)$, ta có $\overrightarrow{AG} = 2\overrightarrow{GN} \Rightarrow A(3; 3)$. Đường thẳng $BC : x + y - 3 = 0$. Vì $AC = 3$ nên phương trình đường tròn tâm $A$ bán kính $AC$ có phương trình $(x - 3)^2 + (y - 3)^2 = 9$. Từ đó tìm được $B(0; 3)$, $C(3; 0)$.
- Với $N\left(\dfrac{5}{2}; \dfrac{3}{2}\right)$, giải tương tự ta tìm được $A(1; 3)$, $B(4; 3)$, $C(1; 0)$.

Vậy $A(3; 3), B(0; 3), C(3; 0)$ hoặc $A(1; 3), B(4; 3), C(1; 0)$.

---

### Tính chất 6
Cho $\triangle ABC$ vuông cân tại $C$. Trên đường tròn $(ABC)$ lấy điểm $D$ (khác các điểm $A, B, C$). Gọi $I$ là giao điểm thứ hai của đường tròn tâm $C$ bán kính $CA$ với đường thẳng $BD$. Khi đó $CD$ là đường trung trực của $AI$.

**Chứng minh.** (h.7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-7.svg' | relative_url }}" alt="Hình 7 — Tính chất 6">
  <figcaption>Hình 7</figcaption>
</figure>

Do $\widehat{ACB} = 90^\circ$ nên $\widehat{AIB} = 45^\circ$ hoặc $\widehat{AIB} = 135^\circ \Rightarrow \widehat{AID} = 45^\circ$. Do đó $\triangle AID$ vuông cân tại $D$ nên $DA = DI$, mà $CA = CI$ nên $CD$ là đường trung trực của $AI$.

#### Thí dụ 6
Trong mặt phẳng với hệ trục $Oxy$, cho $\triangle ABC$ vuông cân tại $C(-2; 1)$. Trên đường tròn đường kính $AB$ lấy điểm $D(-1; -1)$. Gọi $I$ là giao điểm thứ hai của đường tròn $(C; CA)$ với $BD$. Tìm tọa độ $A, B$ biết đường thẳng $AI$ qua $M(-1; 4)$ và $A$ có hoành độ dương.

**Lời giải.** (h.7) Theo chứng minh trên đường thẳng $CD$ là đường trung trực của $AI$ nên phương trình $AI : x - 2y + 9 = 0$.

Gọi $A(2a - 9; a) \in AI$. Vì $DA = \sqrt{2}\,d(D; AI) = 2\sqrt{10}$ nên ta có PT:

$$\sqrt{(2a - 8)^2 + (a + 1)^2} = 2\sqrt{10} \Leftrightarrow a^2 - 6a + 5 = 0 \Leftrightarrow a = 1 \text{ hoặc } a = 5.$$

Suy ra $A(1; 5)$ hoặc $A(-7; 1)$ (loại).

Ta có phương trình $BD : x + 3y + 4 = 0$. Gọi $B(-3b - 4; b) \in BD$. Khi đó:

$$\overrightarrow{CA} \cdot \overrightarrow{CB} = 0 \Leftrightarrow 3(-3b - 2) + 4(b - 1) = 0 \Leftrightarrow b = -2.$$

Do đó $B(2; -2)$. Vậy $A(1; 5)$ và $B(2; -2)$.

---

### Tính chất 7
Cho $\triangle ABC$ vuông cân tại $A$. Lấy $P$ là điểm bất kì trên cạnh $BC$. Gọi $D, E$ lần lượt là hình chiếu của $P$ trên $AB$ và $AC$. Gọi $Q$ là điểm đối xứng của $P$ qua đường thẳng $DE$. Khi đó $PQ \perp QA$ và $Q$ thuộc đường tròn $(ABC)$.

**Chứng minh.** (h.8)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-8.svg' | relative_url }}" alt="Hình 8 — Tính chất 7">
  <figcaption>Hình 8</figcaption>
</figure>

Gọi $I = AP \cap DE$. Khi đó $IA = IP = IQ$ nên $\triangle AQP$ vuông tại $Q$ hay $AQ \perp QP$. Tiếp theo, vì $EP = EQ$ ($P$ và $Q$ đối xứng qua $ED$), mà $\triangle EPC$ vuông cân nên $EC = EP = EQ$. Do đó $E$ là tâm của đường tròn $(PQC)$, do đó $\widehat{PQC} = 45^\circ \Rightarrow \widehat{AQC} = 135^\circ$. Suy ra $\widehat{AQC} + \widehat{ABC} = 135^\circ + 45^\circ = 180^\circ \Rightarrow$ tứ giác $ABCQ$ nội tiếp, nên $Q$ thuộc $(ABC)$.

#### Thí dụ 7
Trong mặt phẳng với hệ trục $Oxy$, cho $\triangle ABC$ vuông cân tại $A$. Trên cạnh $BC$ lấy điểm $P\left(\dfrac{5}{2}; 0\right)$. Gọi $D, E$ lần lượt là hình chiếu vuông góc của $P$ trên $AB$ và $AC$. Tìm tọa độ $A, B, C$ biết $DE : 12x + 24y - 75 = 0$ và $BC = 10$ và điểm $A$ có hoành độ nhỏ hơn $2$.

**Lời giải.** (h.9)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-9.svg' | relative_url }}" alt="Hình 9 — Thí dụ 7">
  <figcaption>Hình 9</figcaption>
</figure>

Vì $Q$ đối xứng với $P$ qua $DE$ nên $Q(4; 3)$. Theo chứng minh trên $AQ \perp QP$ nên PT đường thẳng $AQ$ là: $x + 2y - 10 = 0$.

Gọi $F = QP \cap AM$ với $M$ là trung điểm $BC$. Theo chứng minh trên $Q$ thuộc đường tròn $(ABC)$ nên $AF$ là đường kính của đường tròn $(ABC)$, suy ra $AF = BC$. Khi đó tứ giác $AQPM$ nội tiếp nên:

$$FP \cdot FQ = FM \cdot FA = 50 \Rightarrow \overrightarrow{FP} \cdot \overrightarrow{FQ} = 50.$$

Ta có $PQ : 2x - y - 5 = 0$. Gọi $F(a; 2a - 5)$ thuộc đường thẳng $PQ$. Khi đó $\overrightarrow{FP} \cdot \overrightarrow{FQ} = 50 \Leftrightarrow 2a^2 - 13a = 0 \Leftrightarrow a = 0$ hoặc $a = \dfrac{13}{2}$.

Vì $P$ nằm giữa $Q$ và $F$ nên $F(0; -5)$. Gọi $A(10 - 2m; m) \in AQ$. Vì $AF = 10$ nên $A(0; 5)$ hoặc $A(8; 1)$. Chọn $A(0; 5)$.

Khi đó $M(0; 0)$ nên $MP : x = 0$ (và $BC : y = 0$). Do đó $B(-5; 0)$, $C(5; 0)$. Vậy tọa độ các điểm cần tìm là: $A(0; 5)$, $B(-5; 0)$, $C(5; 0)$.

*Bình luận.* Việc lấy điểm $F$ ở thí dụ 7 là tự nhiên vì đề bài cho đường kính của đường tròn $(ABC)$, mặt khác tọa độ điểm $P, Q$ đã có. Đây có lẽ là mấu chốt để có lời giải bài toán như trên.

---

### Tính chất 8
Cho $\triangle ABC$ vuông cân tại $A$. Gọi $M$ là trung điểm $AC$. Gọi $D$ là hình chiếu vuông góc của $C$ trên đường thẳng $BM$. Gọi $H$ là hình chiếu vuông góc của $D$ trên đường thẳng $AC$. Khi đó $\overrightarrow{AH} = \dfrac{3}{2}\overrightarrow{HC}$.

**Chứng minh.** (h.10)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/tgvc-hinh-10.svg' | relative_url }}" alt="Hình 10 — Tính chất 8">
  <figcaption>Hình 10</figcaption>
</figure>

Ta có $\cos \widehat{MBC} = \dfrac{MB^2 + BC^2 - MC^2}{2MB \cdot MC} = \dfrac{3}{\sqrt{10}} \Rightarrow \cos \widehat{CAD} = \dfrac{3}{\sqrt{10}} \Rightarrow \tan \widehat{CAD} = \dfrac{1}{3}$.

Do đó $AH = 3HD$. Mặt khác $\triangle CHD \sim \triangle BAM \Rightarrow \dfrac{HD}{HC} = \dfrac{AM}{AB} = \dfrac{1}{2} \Rightarrow HD = \dfrac{1}{2}HC$.

Suy ra $\overrightarrow{AH} = \dfrac{3}{2}\overrightarrow{HC}$ (đpcm).

#### Thí dụ 8
Trong mặt phẳng với hệ trục $Oxy$, cho $\triangle ABC$ vuông cân tại $A$. Gọi $M$ là trung điểm $AC$. Gọi $D(1; -3)$ là hình chiếu vuông góc của $C$ trên đường thẳng $BM$. Tìm tọa độ $A, B, C$ biết đường thẳng $AC$ có PT: $x + y = 0$ và điểm $C$ có hoành độ dương.

**Lời giải.** (h.10) Kẻ $DH \perp AC$ ($H \in AC$), theo chứng minh trên $HC = 2HD$ nên $\tan \widehat{DCA} = \dfrac{1}{2} \Rightarrow \cos \widehat{DCA} = \dfrac{2}{\sqrt{5}}$.

Gọi $\vec{n} = (a; b)$, $(a^2 + b^2 \ne 0)$ là một VTPT của đường thẳng $DC$ và $\vec{n}_1 = (1; 1)$ là một VTPT của đường thẳng $AC$. Khi đó:

$$\cos \widehat{DCA} = \frac{|\vec{n} \cdot \vec{n}_1|}{|\vec{n}| \cdot |\vec{n}_1|} \Leftrightarrow \frac{2}{\sqrt{5}} = \frac{|a + b|}{\sqrt{a^2 + b^2}\sqrt{2}} \Leftrightarrow 3a^2 - 10ab + 3b^2 = 0 \Leftrightarrow \left[ \begin{aligned} a &= 3b \\ b &= 3a \end{aligned} \right.$$

- Với $a = 3b \Rightarrow CD : 3x + y = 0 \Rightarrow C(0; 0)$ (loại).
- Với $b = 3a \Rightarrow CD : x + 3y + 8 = 0 \Rightarrow C(4; -4)$ (nhận).

PT đường thẳng $DH$ là: $x - y - 4 = 0$. Do đó $H(2; -2)$.

Theo chứng minh trên $\overrightarrow{AH} = \dfrac{3}{2}\overrightarrow{HC}$, tìm được $A(-1; 1)$, từ đó $B(4; 6)$.

Vậy $A(-1; 1)$, $B(4; 6)$, $C(4; -4)$.

---

### BÀI TẬP

1. Trong mặt phẳng với hệ trục tọa độ $Oxy$, cho $\triangle ABC$ vuông cân tại $A$. Biết $BC : x + 7y - 31 = 0$, điểm $N\left(1; \dfrac{5}{2}\right)$ thuộc đường thẳng $AC$, điểm $M(2; -3)$ thuộc đường thẳng $AB$. Xác định tọa độ các đỉnh của $\triangle ABC$ biết rằng $A$ có hoành độ âm.
2. Trong mặt phẳng với hệ trục tọa độ $Oxy$, cho $\triangle ABC$ vuông cân tại $A$ có $H$ là trung điểm của $BC$, $D$ là hình chiếu vuông góc của $H$ trên $AC$ và $M$ là trung điểm $HD$. Đường thẳng $BD$ qua $E(0; 4)$ và đường trung bình của tam giác $ABC$ song song với cạnh $AC$ có phương trình $y = x + 3$. Tìm tọa độ các đỉnh $A, B, C$ biết rằng $AM : x - 3y + 14 = 0$ và điểm $A$ có hoành độ âm.
3. Trong mặt phẳng với hệ trục tọa độ $Oxy$, cho $\triangle ABC$ vuông cân tại $A$. Trên cạnh $BC$ lấy điểm $E(2; 0)$. Gọi $P, Q$ lần lượt là hình chiếu vuông góc của $E$ trên $AB$ và $AC$. Tìm tọa độ $A, B, C$ biết điểm $A$ thuộc đường thẳng $d : 3x - y + 4 = 0$ và đường thẳng $PQ : x + 2y - 5 = 0$.
4. Trong mặt phẳng với hệ trục tọa độ $Oxy$, cho $\triangle ABC$ vuông cân tại $A$. Lấy $P\left(\dfrac{5}{2}; 0\right)$ trên cạnh $BC$ sao cho $PC = 3PB$. Lấy $Q(4; 3)$ thuộc đường tròn $(ABC)$ sao cho $QA \perp QP$. Tìm tọa độ các điểm $A, B, C$ biết rằng bán kính của đường tròn $(ABC)$ bằng $5$.
