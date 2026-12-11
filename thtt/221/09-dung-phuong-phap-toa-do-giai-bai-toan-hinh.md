---
layout: thtt_article
title: "Dùng phương pháp tọa độ để giải các bài toán hình"
slug: "09-dung-phuong-phap-toa-do-giai-bai-toan-hinh"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Phi Phúc (Giáo viên THPT Phương Lâm – Đồng Nai)"
issue: 221
month: "11"
year: 1995
magazine_pages: "16, Bìa 3"
pages: "16, Bìa 3"
lang: vi
permalink: /thtt/221/09-dung-phuong-phap-toa-do-giai-bai-toan-hinh/
---

Với nhiều bài toán hình học có chứa yếu tố «khoảng cách», «cùng phương» và đặc biệt là yếu tố «vuông góc», nếu khéo chọn hệ trục tọa độ thì có thể chuyển được thành bài toán đại số có nhiều hứa hẹn cho khả năng tìm ra lời giải. Đó là ý tưởng sử dụng phương pháp tọa độ để giải toán.

Trong bài viết này xin trình bày việc sử dụng «Phương pháp tọa độ» để tìm tòi lời giải một số bài toán với kiến thức cơ bản không vượt quá chương trình toán lớp 10 PTTH.

Trong Chương I – §5, Chương II – §1 Sách giáo khoa (SGK) *Hình học 10* *(Trần Văn Hạo chủ biên, NXBGD 1993)*, ta có các định nghĩa:

1. $M(x, y) \Leftrightarrow \overrightarrow{OM} = x\vec{e}_1 + y\vec{e}_2 = \overrightarrow{OH} + \overrightarrow{OK}$.
2. $\vec{a} = (a_1, a_2) \Leftrightarrow \vec{a} = a_1\vec{e}_1 + a_2\vec{e}_2$.
3. $x = OM\cos\alpha$.
4. $y = OM\sin\alpha$ ($0^\circ \le \alpha \le 180^\circ$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-18-toa-do-dinh-nghia.svg' | relative_url }}" alt="Hệ trục tọa độ Oxy và tọa độ điểm M">
  <figcaption>Hệ trục tọa độ $Oxy$ và tọa độ điểm $M(x, y)$</figcaption>
</figure>

Kết hợp định nghĩa và các tính chất được nêu trong SGK *Hình học 10*, ta chứng minh được hai kết quả quan trọng sau:

### Bổ đề 1

Trong mặt phẳng $Oxy$, cho $\vec{a} = (a_1, a_2)$, $\vec{b} = (b_1, b_2)$. Ta có:

$$\vec{a} \text{ cùng phương với } \vec{b} \Leftrightarrow \begin{vmatrix} a_1 & a_2 \\ b_1 & b_2 \end{vmatrix} = a_1 b_2 - a_2 b_1 = 0.$$

**Chứng minh.**
1. $\vec{a} = \vec{0}$ hoặc $\vec{b} = \vec{0}$: hiển nhiên đúng.
2. $\vec{a} \neq \vec{0}$ và $\vec{b} \neq \vec{0}$:
   - Nếu $b_1 = 0$: $\vec{a}$ cùng phương $\vec{b} \Leftrightarrow a_1 = 0 \Leftrightarrow a_1 b_2 - a_2 b_1 = 0$.
   - Nếu $b_2 = 0$: $\vec{a}$ cùng phương $\vec{b} \Leftrightarrow a_2 = 0 \Leftrightarrow a_1 b_2 - a_2 b_1 = 0$.
   - Nếu $b_1 \neq 0, b_2 \neq 0$: $\vec{a}$ cùng phương $\vec{b} \Leftrightarrow \vec{a} = k\vec{b} \Leftrightarrow \begin{cases} a_1 = kb_1 \\ a_2 = kb_2 \end{cases} (k \neq 0) \Leftrightarrow a_1 b_2 = a_2 b_1 \Leftrightarrow \begin{vmatrix} a_1 & a_2 \\ b_1 & b_2 \end{vmatrix} = 0$.

### Bổ đề 2

Trong mặt phẳng $Oxy$, cho $\vec{a} = (a_1, a_2)$, $\vec{b} = (b_1, b_2)$. Ta có:

$$\vec{a} \cdot \vec{b} = (a_1, a_2)\cdot (b_1, b_2) = a_1 b_1 + a_2 b_2.$$

**Chứng minh.** Ta có $\begin{cases} |\vec{e}_1| = |\vec{e}_2| = 1 \\ \vec{e}_1 \perp \vec{e}_2 \end{cases} \Leftrightarrow \begin{cases} \vec{e}_1^2 = \vec{e}_2^2 = 1 \\ \vec{e}_1 \cdot \vec{e}_2 = 0 \end{cases}$. Khi đó:

$$\vec{a} \cdot \vec{b} = (a_1\vec{e}_1 + a_2\vec{e}_2)\cdot (b_1\vec{e}_1 + b_2\vec{e}_2) = a_1 b_1 \vec{e}_1^2 + a_1 b_2 \vec{e}_1 \cdot \vec{e}_2 + a_2 b_1 \vec{e}_2 \cdot \vec{e}_1 + a_2 b_2 \vec{e}_2^2 = a_1 b_1 + a_2 b_2.$$

---

### Một số bài tập minh họa

#### Bài 1 *(SGK HH10, trang 60)*

Cho $\triangle ABC$ vuông tại $A$, các cạnh góc vuông là $b$ và $c$, $M$ là một điểm trên cạnh $BC$ sao cho $\widehat{BAM} = \alpha$. Chứng minh rằng:

$$AM = \frac{bc}{c\cos\alpha + b\sin\alpha}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-19-toa-do-bai1.svg' | relative_url }}" alt="Hình vẽ Bài 1 — Hệ trục tọa độ gắn với tam giác vuông ABC">
  <figcaption>Bài 1</figcaption>
</figure>

**Lời giải.** Chọn hệ trục tọa độ như hình vẽ. Khi đó $A(0, 0)$, $B(b, 0)$, $C(0, c)$, $M(x, y)$. Từ định nghĩa: $x = AM\cos\alpha$, $y = AM\sin\alpha$, nên $M(AM\cos\alpha,\, AM\sin\alpha)$.

Do $M \in BC \Rightarrow \overrightarrow{CM}$ cùng phương với $\overrightarrow{CB}$, nên:

$$\begin{vmatrix} AM\cos\alpha & AM\sin\alpha - c \\ b & -c \end{vmatrix} = 0 \Rightarrow AM(c\cos\alpha + b\sin\alpha) = bc \Rightarrow AM = \frac{bc}{c\cos\alpha + b\sin\alpha} \quad \text{(đpcm)}.$$

#### Bài 2 *(SGK HH10, trang 50)*

Cho $\triangle ABC$ cân tại $A$. Gọi $H$ là trung điểm của $BC$, $D$ là hình chiếu của $H$ trên $AC$, $M$ là trung điểm của $HD$. Chứng minh $AM$ vuông góc với $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-20-toa-do-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2 — Hệ trục tọa độ gắn với tam giác cân ABC">
  <figcaption>Bài 2</figcaption>
</figure>

**Lời giải.** Chọn hệ trục tọa độ như hình vẽ. Khi đó $H(0, 0)$, $A(0, a)$, $B(-c, 0)$, $C(c, 0)$, $D(x, y)$. Ta có:

$$\begin{cases} \overrightarrow{DH} \perp \overrightarrow{AC} \\ \overrightarrow{AD} \text{ cùng phương } \overrightarrow{AC} \end{cases} \Leftrightarrow \begin{cases} (-x, -y)\cdot (c, -a) = 0 \\ \begin{vmatrix} x & y - a \\ c & -a \end{vmatrix} = 0 \end{cases} \Leftrightarrow \begin{cases} cx - ay = 0 \\ ax + cy = ac \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{a^2 c}{a^2 + c^2}, \\[6pt] y = \dfrac{c^2 a}{a^2 + c^2}. \end{cases}$$

Vậy $D\left(\dfrac{a^2 c}{a^2 + c^2},\, \dfrac{c^2 a}{a^2 + c^2}\right)$, $M$ là trung điểm của $HD$ nên $M\left(\dfrac{a^2 c}{2(a^2 + c^2)},\, \dfrac{c^2 a}{2(a^2 + c^2)}\right)$. Suy ra:

$$\overrightarrow{BD} \cdot \overrightarrow{AM} = \left(\frac{2a^2 c + c^3}{a^2 + c^2},\, \frac{c^2 a}{a^2 + c^2}\right)\cdot \left(\frac{a^2 c}{2(a^2 + c^2)},\, \frac{-c^2 a - 2a^3}{2(a^2 + c^2)}\right) = \frac{2a^4 c^2 + a^2 c^4 - c^4 a^2 - 2a^4 c^2}{2(a^2 + c^2)^2} = 0.$$

Vậy $BD \perp AM$ (đpcm).

#### Bài 3 *(Đề thi học sinh giỏi toàn quốc – năm 1979)*

Điểm $M$ nằm trên đường tròn ngoại tiếp tam giác đều $ABC$. Chứng minh giá trị của $MA^4 + MB^4 + MC^4$ không phụ thuộc vào vị trí của $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-21-toa-do-bai3.svg' | relative_url }}" alt="Hình vẽ Bài 3 — Tam giác đều ABC nội tiếp đường tròn (I, R)">
  <figcaption>Bài 3</figcaption>
</figure>

**Lời giải.** Gọi $I, R$ là tâm và bán kính đường tròn $\mathcal{C}$ ngoại tiếp tam giác đều $ABC$. Ta chọn hệ trục tọa độ như hình vẽ: $A(0, 0)$, $B\left(\dfrac{3R}{2},\, \dfrac{R\sqrt{3}}{2}\right)$, $C\left(\dfrac{3R}{2},\, -\dfrac{R\sqrt{3}}{2}\right)$, $I(R, 0)$.

Với $M(x, y) \in \mathcal{C} \Rightarrow MI = R \Rightarrow MI^2 = R^2 \Rightarrow x^2 + y^2 = 2Rx$. Ta có:

$$\begin{aligned}
MA^4 + MB^4 + MC^4 &= (x^2 + y^2)^2 + \left[\left(x - \frac{3R}{2}\right)^2 + \left(y - \frac{R\sqrt{3}}{2}\right)^2\right]^2 + \left[\left(x - \frac{3R}{2}\right)^2 + \left(y + \frac{R\sqrt{3}}{2}\right)^2\right]^2 \\
&= (2Rx)^2 + \bigl(3R^2 - Rx - R\sqrt{3}y\bigr)^2 + \bigl(3R^2 - Rx + R\sqrt{3}y\bigr)^2 \\
&= 6R^2 x^2 + 6R^2 y^2 + 18R^4 - 12R^3 x \\
&= 6R^2(x^2 + y^2) + 18R^4 - 12R^3 x \\
&= 6R^2 \cdot 2Rx + 18R^4 - 12R^3 x = 18R^4.
\end{aligned}$$

Vậy giá trị $MA^4 + MB^4 + MC^4$ không phụ thuộc vào vị trí $M$.

#### Bài 4 *(Đề thi vô địch Anh – năm 1983)*

Cho $\triangle ABC$. Gọi $I$ là tâm đường tròn ngoại tiếp $\triangle ABC$. $D$ là trung điểm cạnh $AB$. $E$ là trọng tâm của $\triangle ACD$. Chứng minh rằng nếu $AB = AC$ thì $IE$ vuông góc với $CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-22-toa-do-bai4.svg' | relative_url }}" alt="Hình vẽ Bài 4 — Tâm ngoại tiếp I và trọng tâm E của tam giác ACD">
  <figcaption>Bài 4</figcaption>
</figure>

**Lời giải.** Chọn hệ trục như hình vẽ ($O$ là trung điểm $BC$). Khi đó $O(0, 0)$, $A(0, a)$, $B(-c, 0)$, $C(c, 0)$, $D\left(-\dfrac{c}{2}, \dfrac{a}{2}\right)$, $E\left(\dfrac{c}{6}, \dfrac{a}{2}\right)$ *(theo công thức tọa độ trọng tâm tam giác, bài tập 4 trang 33 SGK HH10)*.

Tìm tọa độ tâm ngoại tiếp $I(x, y)$:

$$\begin{cases} \overrightarrow{DI} \perp \overrightarrow{BA} \\ \overrightarrow{OI} \perp \overrightarrow{BC} \end{cases} \Leftrightarrow \begin{cases} \left(x + \dfrac{c}{2},\, y - \dfrac{a}{2}\right)\cdot (c, a) = 0 \\ (x, y)\cdot (2c, 0) = 0 \end{cases} \Leftrightarrow \begin{cases} x = 0, \\ y = \dfrac{a^2 - c^2}{2a}. \end{cases}$$

Vậy $I\left(0,\, \dfrac{a^2 - c^2}{2a}\right)$. Suy ra:

$$\overrightarrow{IE} \cdot \overrightarrow{DC} = \left(\frac{c}{6},\, \frac{c^2}{2a}\right)\cdot \left(\frac{3c}{2},\, -\frac{a}{2}\right) = \frac{c^2}{4} - \frac{c^2}{4} = 0.$$

Vậy $IE \perp DC$ (đpcm).

#### Bài 5 *(Đề thi vô địch Bungari – năm 1981)*

Đường phân giác trong và ngoài của góc $C$ của $\triangle ABC$ cắt đường thẳng $AB$ ở $L$ và $M$. Chứng minh rằng nếu $CL = CM$ thì $AC^2 + BC^2 = 4R^2$ ($R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-23-toa-do-bai5.svg' | relative_url }}" alt="Hình vẽ Bài 5 — Phân giác trong CL và ngoài CM của góc C">
  <figcaption>Bài 5</figcaption>
</figure>

**Lời giải.** Nếu $CL = CM$ thì $\triangle CML$ vuông cân (do $CL \perp CM$ theo tính chất hai đường phân giác của góc). Chọn hệ trục như hình vẽ ($O$ là trung điểm của $ML$). Khi đó $O(0, 0)$, $A(a, 0)$, $B(b, 0)$, $C(0, c)$, $L(c, 0)$, $M(-c, 0)$.

Theo tính chất đường phân giác ta có:

$$\frac{AL}{LB} = \frac{AC}{CB} \Leftrightarrow \frac{AL^2}{LB^2} = \frac{AC^2}{CB^2} \Leftrightarrow \frac{(c - a)^2}{(b - c)^2} = \frac{a^2 + c^2}{b^2 + c^2} \Leftrightarrow ab^2 + ac^2 - a^2 b - c^2 b = 0 \Leftrightarrow (a - b)(c^2 - ab) = 0 \Leftrightarrow b = \frac{c^2}{a}.$$

Vậy $B\left(\dfrac{c^2}{a},\, 0\right)$, nên:

$$AC^2 + BC^2 = (a^2 + c^2) + \left(c^2 + \frac{c^4}{a^2}\right) = \left(\frac{a^2 + c^2}{a}\right)^2. \tag{1}$$

Gọi $I(x, y)$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Ta có:

$$\begin{cases} AI = CI \\ AI = BI \end{cases} \Leftrightarrow \begin{cases} (x - a)^2 + y^2 = x^2 + (y - c)^2 \\ (x - a)^2 + y^2 = \left(x - \dfrac{c^2}{a}\right)^2 + y^2 \end{cases} \Leftrightarrow \begin{cases} 2ax - 2cy = a^2 - c^2 \\ x = \dfrac{a^2 + c^2}{2a} \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{a^2 + c^2}{2a}, \\ y = c. \end{cases}$$

Vậy $I\left(\dfrac{a^2 + c^2}{2a},\, c\right)$, nên:

$$4R^2 = 4CI^2 = 4\left(\frac{a^2 + c^2}{2a}\right)^2 = \left(\frac{a^2 + c^2}{a}\right)^2. \tag{2}$$

Từ (1) và (2) $\Rightarrow AC^2 + BC^2 = 4R^2$ (đpcm).

#### Bài 6 *(Đề thi toán quốc tế lần thứ 23)*

Trên các đường chéo $AC$ và $CE$ của lục giác đều $ABCDEF$, ta lấy hai điểm $M$ và $N$ sao cho $\dfrac{AM}{AC} = \dfrac{CN}{CE} = k$. Biết rằng $B, M, N$ thẳng hàng. Tìm $k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-24-toa-do-bai6.svg' | relative_url }}" alt="Hình vẽ Bài 6 — Lục giác đều ABCDEF và các điểm B, M, N thẳng hàng">
  <figcaption>Bài 6</figcaption>
</figure>

**Lời giải.** Đặt $2R$ là độ dài bán kính đường tròn ngoại tiếp lục giác đều $ABCDEF$. Chọn hệ trục như hình vẽ. Khi đó $A(0, 0)$, $B(-R, \sqrt{3}R)$, $C(0, 2\sqrt{3}R)$, $E(3R, \sqrt{3}R)$, $M(0, m)$, $N(x, y)$ với $\sqrt{3}R < m < 2\sqrt{3}R$.

Ta có $\overrightarrow{MN}$ cùng phương với $\overrightarrow{BM}$ và $\overrightarrow{CN}$ cùng phương với $\overrightarrow{EC}$, nên:

$$\begin{cases} \begin{vmatrix} x & y - m \\ R & m - \sqrt{3}R \end{vmatrix} = 0 \\[10pt] \begin{vmatrix} x & y - 2\sqrt{3}R \\ -3R & \sqrt{3}R \end{vmatrix} = 0 \end{cases} \Leftrightarrow \begin{cases} (m - \sqrt{3}R)x + 3Ry = -mR \\ x + \sqrt{3}y = 6R \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{6R^2 - \sqrt{3}mR}{\sqrt{3}m - 2R}, \\[8pt] y = \dfrac{7mR - 6\sqrt{3}R^2}{\sqrt{3}m - 2R}. \end{cases}$$

Theo bài toán ta có $\dfrac{AM}{AC} = \dfrac{CN}{CE} \Leftrightarrow AM = CN$ (do $AC = CE$) $\Leftrightarrow AM^2 = CN^2$:

$$m^2 = \left(\frac{6R^2 - \sqrt{3}mR}{\sqrt{3}m - 2R}\right)^2 + \left(\frac{7mR - 6\sqrt{3}R^2}{\sqrt{3}m - 2R} - 2\sqrt{3}R\right)^2$$

$$\Leftrightarrow 3m^4 - 4\sqrt{3}Rm^3 + 16\sqrt{3}R^3 m - 48R^4 = 0$$

$$\Leftrightarrow (m - 2R)\bigl(3m^3 + (6 - 4\sqrt{3})Rm^2 + (12 - 8\sqrt{3})R^2 m + 24R^3\bigr) = 0.$$

Đặt $f(m) = 3m^3 + (6 - 4\sqrt{3})Rm^2 + (12 - 8\sqrt{3})R^2 m + 24R^3$. Ta có $\sqrt{3}R < m < 2\sqrt{3}R \Rightarrow (m + R)^2 < (2\sqrt{3} + 1)^2 R^2 \Rightarrow -m^2 - 2Rm + (2\sqrt{3})^2 R^2 > 0$, suy ra:

$$(6 - 4\sqrt{3})Rm^2 + (12 - 8\sqrt{3})R^2 m + 24R^3 > 96R^3 - 48\sqrt{3}R^3 > 0 \Rightarrow f(m) > 0.$$

Do đó $m = 2R$. Vậy:

$$k = \frac{AM}{AC} = \frac{m}{2\sqrt{3}R} = \frac{2R}{2\sqrt{3}R} = \frac{1}{\sqrt{3}}.$$

---

### Bài tập đề nghị

Để kết thúc, xin mời các bạn giải một số bài toán sau bằng phương pháp tọa độ:

1. Cho $\triangle ABC$ cân tại $A$, $BC = a$, đường cao $AH = h$. Gọi $K$ là hình chiếu của $B$ lên cạnh $AC$. Tìm điều kiện giữa $a, h$ để $K$ thuộc cạnh $AC$, khi đó tính $AK$.
2. Gọi $M$ là trọng tâm của $\triangle ABC$. Chứng minh rằng $AB^2 + BC^2 + CA^2 = 3(MA^2 + MB^2 + MC^2)$.
3. Cho $\triangle ABC$. Tìm tập hợp điểm $M$ sao cho $\overrightarrow{AM}\cdot \overrightarrow{AB} = AC \cdot AB$.
4. Các đường cao của $\triangle$ nhọn $ABC$ cắt nhau ở $O$. Trên đoạn $OB$ và $OC$ người ta lấy hai điểm $B_1, C_1$ sao cho $\widehat{AB_1C} = \widehat{AC_1B} = 90^\circ$. Chứng minh rằng $AB_1 = AC_1$ *(Đề thi vô địch New York 1976)*.
5. Trên cung $AB$ của đường tròn ngoại tiếp hình chữ nhật $ABCD$, người ta lấy điểm $M$ khác $A$ và $B$. Gọi $P, Q, R, S$ là hình chiếu của điểm $M$ trên các đường thẳng $AD, AB, BC, CD$. Chứng minh rằng $PQ$ vuông góc với $RS$ và giao điểm của chúng nằm trên một trong hai đường chéo của hình chữ nhật $ABCD$ *(Đề thi vô địch Nam Tư 1983)*.
