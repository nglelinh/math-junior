---
layout: thtt_article
title: "Phát triển tư duy và lập luận toán học cho học sinh THPT thông qua khai thác ứng dụng vectơ trong không gian (Kỳ 2)"
slug: "phat-trien-tu-duy-lap-luan-ung-dung-vecto-trong-khong-gian-ky-2"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Văn Hậu, Trần Đình Hoàng, Nguyễn Viết Cường"
issue: 556
month: 10
year: 2023
magazine_pages: "29–34"
pages: "29–34"
lang: vi
permalink: /thtt/556/phat-trien-tu-duy-lap-luan-ung-dung-vecto-trong-khong-gian-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/photos/sec-dien-dan.webp' | relative_url }}" alt="Biểu trưng chuyên mục Diễn đàn dạy học toán">
</figure>

*NGUYỄN VĂN HẬU – TRẦN ĐÌNH HOÀNG – NGUYỄN VIẾT CƯỜNG (GV THPT Nguyễn Trường Tộ, Hưng Nguyên, Nghệ An)*

*(Kỳ 2)*

## 2.2. Khai thác phương pháp vectơ để giải bài toán cực trị và bất đẳng thức trong hình học không gian

### 2.2.1. Giải bài toán cực trị và bất đẳng thức trong hình học không gian nhờ đánh giá độ dài của vectơ

**Thí dụ 1.** *Cho lăng trụ đứng $ABC.A'B'C'$ có $AB = 6; \; BC = 12; \; AA' = AC = 6\sqrt{3}$. Gọi $M$ là điểm nằm trong tam giác $A'B'C'$. Góc giữa các mặt phẳng $(MAB), (MBC), (MCA)$ với mặt phẳng $(ABC)$ lần lượt là $\alpha, \beta, \gamma$. Đặt $P = \dfrac{1}{\sin\alpha} + \dfrac{2}{\sin\beta} + \dfrac{\sqrt{3} }{\sin\gamma}$. Tìm giá trị nhỏ nhất của $P$. Khi đó tính côsin góc giữa $2$ đường thẳng $B'M, AC'$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-1.svg' | relative_url }}" alt="Lăng trụ đứng ABC.A'B'C' với điểm M nằm trong tam giác A'B'C' và hình chiếu I">
</figure>

Gọi $I$ là hình chiếu của $M$ trên $(ABC)$; $D, E, F$ lần lượt là hình chiếu của $I$ trên $AB, BC, CA$. Đặt $x = ID, \; y = IE, \; z = IF$. Khi đó ta có:

$$\begin{aligned}
P &= \frac{1}{\sin\alpha} + \frac{2}{\sin\beta} + \frac{\sqrt{3} }{\sin\gamma} = \frac{1}{\sin\widehat{MDI} } + \frac{2}{\sin\widehat{MEI} } + \frac{\sqrt{3} }{\sin\widehat{MFI} } \\
&= \frac{MD + 2ME + \sqrt{3}MF}{MI} = \frac{1}{6\sqrt{3} }\left(\sqrt{x^2 + 108} + 2\sqrt{y^2 + 108} + \sqrt{3}\sqrt{z^2 + 108}\right).
\end{aligned}$$

Từ giả thiết ta có tam giác $ABC$ vuông tại $A$ và $S_{\triangle ABC} = \frac{1}{2} AB \cdot AC = 18\sqrt{3}$. Mặt khác:

$$S_{\triangle ABC} = S_{\triangle IAB} + S_{\triangle IBC} + S_{\triangle IAC} = 3x + 6y + 3\sqrt{3}z = 18\sqrt{3} \Rightarrow x + 2y + \sqrt{3}z = 6\sqrt{3}.$$

Xét $\vec{u} = (\sqrt{108}; x)$, $\vec{v} = (2\sqrt{108}; 2y)$, $\vec{w} = (\sqrt{3}\sqrt{108}; z\sqrt{3}) \Rightarrow \vec{u} + \vec{v} + \vec{w} = \left((3 + \sqrt{3})6\sqrt{3}; \; 6\sqrt{3}\right)$.

Khi đó:

$$P = \frac{1}{6\sqrt{3} }(|\vec{u}| + |\vec{v}| + |\vec{w}|) \ge \frac{1}{6\sqrt{3} }|\vec{u} + \vec{v} + \vec{w}| = \frac{1}{6\sqrt{3} }\left(6\sqrt{3}\sqrt{13 + 6\sqrt{3} }\right) = \sqrt{13 + 6\sqrt{3} }.$$

Dấu đẳng thức xảy ra khi và chỉ khi $x = y = z$, nghĩa là $I$ là tâm đường tròn nội tiếp tam giác $ABC$ hay $M$ là tâm đường tròn nội tiếp tam giác $A'B'C'$. Vậy $\min P = \sqrt{13 + 6\sqrt{3} }$ khi $M$ là tâm đường tròn nội tiếp tam giác $A'B'C'$.

- *Tính côsin góc giữa hai đường thẳng $B'M$ và $AC'$:* Gọi $K$ là chân đường phân giác trong của tam giác $A'B'C'$ kẻ từ $B'$, từ $K$ kẻ đường thẳng song song với $AC'$ cắt $AA'$ tại $H$, khi đó $\varphi = (B'M, AC') = (B'K, KH) \Rightarrow \cos\varphi = |\cos\widehat{B'KH}|$.

Ta tính được:

$$\cos\widehat{B'KH} = \frac{B'K^2 + KH^2 - B'H^2}{2 B'K \cdot KH} = \frac{\sqrt{2} }{4} \Rightarrow \cos\varphi = \frac{\sqrt{2} }{4}.$$

**Thí dụ 2.** *Cho hình lập phương $ABCD.A_1B_1C_1D_1$ có cạnh bằng $1$. Hai điểm $M, N$ lần lượt thay đổi trên các đoạn $AB_1$ và $BC_1$ sao cho $MN$ luôn tạo với mặt phẳng $(ABCD)$ một góc $60^\circ$. Tìm giá trị bé nhất của độ dài đoạn thẳng $MN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-2.svg' | relative_url }}" alt="Hình lập phương ABCD.A1B1C1D1 với các điểm M trên AB1 và N trên BC1">
</figure>

Đặt $\overrightarrow{AM} = x\overrightarrow{AB_1}; \; \overrightarrow{BN} = y\overrightarrow{BC_1}$ với $0 \le x, y \le 1$. Ta có:

$$\overrightarrow{MN} = \overrightarrow{AB} + \overrightarrow{BN} - \overrightarrow{AM} = \overrightarrow{AB} + y\overrightarrow{BC_1} - x\overrightarrow{AB_1} = (1 - x)\overrightarrow{AB} + (y - x)\overrightarrow{AA_1} + y\overrightarrow{AD}.$$

Vậy $MN^2 = (1 - x)^2 + (y - x)^2 + y^2$ và $\overrightarrow{MN} \cdot \overrightarrow{AA_1} = y - x$. Vì $MN$ tạo với mặt phẳng $(ABCD)$ một góc $60^\circ$ nên $(\overrightarrow{MN}, \overrightarrow{AA_1}) = 30^\circ$ hoặc $(\overrightarrow{MN}, \overrightarrow{AA_1}) = 150^\circ$. Do đó:

$$|y - x| = \sqrt{(1 - x)^2 + (y - x)^2 + y^2} \cdot \frac{\sqrt{3} }{2} \Leftrightarrow (y - x)^2 = 3\left((1 - x)^2 + y^2\right).$$

Mà $3\left((1 - x)^2 + y^2\right) \ge 3\dfrac{(y - x + 1)^2}{2}$ nên

$$(y - x)^2 \ge 3\frac{(y - x + 1)^2}{2} \Leftrightarrow -3 - \sqrt{6} \le y - x \le -3 + \sqrt{6} \Rightarrow 3 - \sqrt{6} \le |y - x| \le 3 + \sqrt{6}.$$

Suy ra: $MN^2 = \dfrac{4}{3}(y - x)^2 \ge \dfrac{4}{3}(3 - \sqrt{6})^2$. Dấu bằng xảy ra khi

$$\begin{cases} 1 - x = y \\ y - x = 3 - \sqrt{6} \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{\sqrt{6} - 2}{2} \\ y = \dfrac{4 - \sqrt{6} }{2}. \end{cases}$$

Vậy $\min MN = \dfrac{2\sqrt{3} }{3}(3 - \sqrt{6}) = 2\sqrt{3} - 2\sqrt{2}$.

**Thí dụ 3.** *Trong không gian cho hai điểm $M, N$ cố định, $MN = 2023$ và hai đoạn thẳng $AB, CD$ thay đổi sao cho $M, N$ luôn là trung điểm của $AB$ và $CD$. Tìm giá trị nhỏ nhất của $AC + BD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-3.svg' | relative_url }}" alt="Hai đoạn thẳng AB, CD với trung điểm cố định M, N">
</figure>

Vì $M, N$ luôn là trung điểm của $AB$ và $CD$ nên ta luôn có:

$$\overrightarrow{AC} + \overrightarrow{BD} = \overrightarrow{AM} + \overrightarrow{MN} + \overrightarrow{NC} + \overrightarrow{BM} + \overrightarrow{MN} + \overrightarrow{ND} = 2\overrightarrow{MN} + (\overrightarrow{AM} + \overrightarrow{BM}) + (\overrightarrow{NC} + \overrightarrow{ND}) = 2\overrightarrow{MN}.$$

Suy ra: $AC + BD = |\overrightarrow{AC}| + |\overrightarrow{BD}| \ge |\overrightarrow{AC} + \overrightarrow{BD}| = |2\overrightarrow{MN}| = 2MN = 4046$.

Dấu đẳng thức xảy ra khi và chỉ khi $A \equiv C$ hoặc $B \equiv D$ hoặc $\overrightarrow{AC}$ và $\overrightarrow{BD}$ cùng hướng. Vậy $\min(AC + BD) = 2MN = 4046$.

**Thí dụ 4.** *Cho hình hộp $ABCD.A'B'C'D'$. Gọi $M, N, K$ lần lượt là điểm đối xứng của $A$ qua $C, B', D'$. Chứng minh $C'A < C'M + C'N + C'K$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-4.svg' | relative_url }}" alt="Hình hộp ABCD.A'B'C'D' với các điểm đối xứng M, N, K">
</figure>

Đặt $\overrightarrow{C'B'} = \vec{a}, \; \overrightarrow{C'D'} = \vec{b}, \; \overrightarrow{C'C} = \vec{c}$. Khi đó ta có:

$$\overrightarrow{C'A} = \vec{a} + \vec{b} + \vec{c} \text{ (quy tắc hình hộp)}; \quad \overrightarrow{C'M} = \overrightarrow{C'C} + \overrightarrow{CM} = -\vec{a} - \vec{b} + \vec{c};$$

$$\overrightarrow{C'N} = \vec{a} - \vec{b} - \vec{c}, \quad \overrightarrow{C'K} = -\vec{a} + \vec{b} - \vec{c}.$$

Do đó: $\overrightarrow{C'M} + \overrightarrow{C'N} + \overrightarrow{C'K} + \overrightarrow{C'A} = \vec{0} \Rightarrow |-\overrightarrow{C'A}| = |\overrightarrow{C'M} + \overrightarrow{C'N} + \overrightarrow{C'K}| \le |\overrightarrow{C'M}| + |\overrightarrow{C'N}| + |\overrightarrow{C'K}|$, suy ra $C'A \le C'M + C'N + C'K$.

Vì các vectơ $\overrightarrow{C'M}, \overrightarrow{C'N}, \overrightarrow{C'K}$ không cùng hướng nên đẳng thức không xảy ra ở bất đẳng thức trên, vì vậy $C'A < C'M + C'N + C'K$.

**Thí dụ 5.** *Cho hình chóp $S.ABC$ có $SA = SB = SC = a$ và $\widehat{ASB} = \widehat{BSC} = \widehat{CSA} = 30^\circ$. Tìm trên $SB$ điểm $B'$ và trên $SC$ điểm $C'$ sao cho tam giác $AB'C'$ có chu vi nhỏ nhất. Tính giá trị nhỏ nhất đó.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-5.svg' | relative_url }}" alt="Hình chóp S.ABC và khai triển mặt bên trên một mặt phẳng">
</figure>

Khai triển mặt bên của hình chóp $S.ABC$ trên một mặt phẳng ta được ngũ giác $SACBA'$ với $SA = SB = SC = SA' = a$; $\widehat{A'SC} = \widehat{CSB} = \widehat{BSA} = 30^\circ$. Suy ra tam giác $A'SA$ vuông cân tại đỉnh $S$. Khi đó chu vi tam giác $AB'C'$ được tính bằng:

$$P(\triangle AB'C') = AB' + B'C' + C'A' = |\overrightarrow{AB'}| + |\overrightarrow{B'C'}| + |\overrightarrow{C'A'}| \ge |\overrightarrow{AB'} + \overrightarrow{B'C'} + \overrightarrow{C'A'}| = |\overrightarrow{AA'}| = AA'.$$

Đẳng thức xảy ra khi $B'$ và $C'$ là giao điểm của $SB, SC$ với $AA'$. Khi đó ta có tam giác $SAA'$ vuông cân tại đỉnh $S$ và $SA = SA' = a$, do đó $AA' = a\sqrt{2}$. Xét tam giác $SAB'$ có $SA = a$, $\widehat{B'SA} = 30^\circ$, $\widehat{SAB'} = 45^\circ \Rightarrow \widehat{SB'A} = 105^\circ$. Theo định lý hàm số sin ta có:

$$\frac{SA}{\sin\widehat{SB'A} } = \frac{SB'}{\sin\widehat{SAB'} } \Rightarrow SB' = \frac{SA}{\sin\widehat{SB'A} }\cdot\sin\widehat{SAB'} = \frac{a}{\sin 105^\circ}\cdot\sin 45^\circ = \frac{2a}{\sqrt{3} + 1} = a(\sqrt{3} - 1).$$

Tương tự ta tính được $SC' = a(\sqrt{3} - 1)$.

Vậy $\min P(\triangle AB'C') = a\sqrt{2} \Leftrightarrow B' \in SB, C' \in SC$ sao cho $SB' = SC' = a(\sqrt{3} - 1)$.

### 2.2.2. Giải bài toán cực trị và bất đẳng thức trong hình học không gian thông qua đánh giá tích vô hướng

**Thí dụ 1.** *(Trích đề học sinh giỏi Tỉnh Nghệ An năm học 2022–2023)* *Cho tứ diện $ABCD$ có $AB = 10, \; AC = AD = 20$. Biết rằng*

$$\widehat{BAC} + \widehat{CAD} + \widehat{DAB} = \widehat{ABC} + \widehat{CBD} + \widehat{DBA} = \widehat{ACB} + \widehat{BCD} + \widehat{DCA} = 180^\circ.$$

*Tìm giá trị nhỏ nhất của biểu thức $P = MA + MB + MC + MD$ khi $M$ thay đổi trong không gian.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-6.svg' | relative_url }}" alt="Trải tứ diện ABCD lên mặt phẳng (ABC) thu được tam giác D1D2D3">
</figure>

Trải tứ diện $ABCD$ trên mặt phẳng $(ABC)$ ta được tam giác $D_1D_2D_3$. Vì tổng các góc tại các đỉnh $A, B, C$ của tứ diện $ABCD$ bằng $180^\circ$ nên bộ ba điểm $A, D_1, D_2$; $B, D_1, D_3$; $C, D_2, D_3$ thẳng hàng và ba điểm $A, B, C$ lần lượt là trung điểm của các đoạn thẳng $D_1D_2, D_1D_3, D_2D_3$. Do đó theo tính chất của đường trung bình trong tam giác và tính chất của phép trải mặt phẳng ta có:

$$BC = \frac{D_1D_2}{2} = 20, \quad CD = \frac{D_2D_3}{2} = 10, \quad BD = \frac{D_1D_3}{2} = 20.$$

Suy ra tứ diện $ABCD$ có $AB = CD = 10, \; AD = BC = 20, \; AC = BD = 20$. Do đó tứ diện $ABCD$ là tứ diện gần đều.

Gọi $E, F, G$ lần lượt là trung điểm của $AD, BC$ và $EF$. Ta có $G$ là trọng tâm của tứ diện $ABCD$. Dùng công thức tính độ dài đường trung tuyến ta tính được: $GA = GB = GC = GD = \dfrac{15\sqrt{2} }{2}$. Ta có:

$$\begin{aligned}
P &= MA + MB + MC + MD = \frac{MA \cdot GA + MB \cdot GB + MC \cdot GC + MD \cdot GD}{GA} \\
&\ge \frac{\overrightarrow{MA} \cdot \overrightarrow{GA} + \overrightarrow{MB} \cdot \overrightarrow{GB} + \overrightarrow{MC} \cdot \overrightarrow{GC} + \overrightarrow{MD} \cdot \overrightarrow{GD} }{GA} \\
&= \frac{\overrightarrow{MG} \cdot (\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD}) + 4GA^2}{GA} = 4GA = 30\sqrt{2}.
\end{aligned}$$

Dấu bằng xảy ra $\Leftrightarrow M$ trùng với điểm $G$. Vậy $\min P = 30\sqrt{2}$ khi $M$ trùng với điểm $G$.

**Thí dụ 2.** *Cho tứ diện $ABCD$ với $BC = a, \; CA = b, \; AB = c, \; DA = a', \; DB = b', \; DC = c'$. Gọi mặt cầu $(O; R)$ là mặt cầu ngoại tiếp tứ diện. Chứng minh rằng $a^2 + b^2 + c^2 + a'^2 + b'^2 + c'^2 \le 16R^2$.*

**Lời giải.** Giả sử $M, N$ là các điểm bất kỳ thuộc mặt cầu $(O, R)$, ta có:

$$MN^2 = (\overrightarrow{ON} - \overrightarrow{OM})^2 = 2R^2 - 2\overrightarrow{OM} \cdot \overrightarrow{ON} \Rightarrow 2\overrightarrow{OM} \cdot \overrightarrow{ON} = 2R^2 - MN^2.$$

Gọi $G$ là trọng tâm của tứ diện $ABCD$ thì ta có $4\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}$. Suy ra:

$$\begin{aligned}
16 OG^2 &= (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD})^2 \\
&= 4R^2 + (2R^2 - c^2) + (2R^2 - b^2) + (2R^2 - a^2) + (2R^2 - a'^2) + (2R^2 - b'^2) + (2R^2 - c'^2) \\
&= 16R^2 - a^2 - b^2 - c^2 - a'^2 - b'^2 - c'^2.
\end{aligned}$$

Vì $OG^2 \ge 0$ nên suy ra $a^2 + b^2 + c^2 + a'^2 + b'^2 + c'^2 \le 16R^2$. Đẳng thức xảy ra $\Leftrightarrow O \equiv G \Leftrightarrow ABCD$ là tứ diện gần đều.

**Thí dụ 3.** *Cho tứ diện $ABCD$ có $AB = 2a$, tam giác $BCD$ vuông tại $C$, $BD = 2a, \; BC = a$. Gọi $I$ là trung điểm của $BD$. Gọi $M$ là điểm thuộc cạnh $BC$. Đặt $BM = x \; (0 < x < a)$. Xét mặt phẳng $(\alpha)$ đi qua $M$ song song với $AB$ và $CI$, cắt các cạnh $BD, AI, AC$ theo thứ tự tại $N, E, F$.*

*a) Tìm $x$ để $ME^2 + NF^2$ nhỏ nhất.*

*b) Gọi $O$ là giao điểm của $ME$ và $NF$. Xác định vị trí của điểm $O$ để tổng $T = OA^2 + OB^2 + OC^2 + OD^2$ nhỏ nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-7.svg' | relative_url }}" alt="Tứ diện ABCD với mặt phẳng cắt MNEF và các trung điểm H, K">
</figure>

a) Dễ thấy $MN \parallel CI \parallel EF$ và $MF \parallel AB \parallel NE$ nên $MNEF$ là hình bình hành. Ta có $\dfrac{MN}{CI} = \dfrac{x}{a}$ nên $MN = x$. Tương tự $MF = 2(a - x)$. Lại có $\overrightarrow{ME} = \overrightarrow{MN} + \overrightarrow{MF}$, $\overrightarrow{NF} = \overrightarrow{NM} + \overrightarrow{NE}$, suy ra:

$$\begin{aligned}
ME^2 + NF^2 &= (\overrightarrow{MN} + \overrightarrow{MF})^2 + (\overrightarrow{NM} + \overrightarrow{NE})^2 \\
&= 2(MN^2 + MF^2) + 2MN \cdot MF \cdot \cos\widehat{NMF} - 2MN \cdot MF \cdot \cos\widehat{NMF} \\
&= 2\left[x^2 + 4(a - x)^2\right] = \frac{2}{5}\left[(5x - 4a)^2 + 4a^2\right] \ge \frac{8a^2}{5}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow x = \dfrac{4a}{5}$. Vậy $\min(ME^2 + NF^2) = \dfrac{8a^2}{5}$.

b) Gọi $G$ là trọng tâm của tứ diện $ABCD$ thì ta có:

$$OA^2 + OB^2 + OC^2 + OD^2 = (\overrightarrow{OG} + \overrightarrow{GA})^2 + (\overrightarrow{OG} + \overrightarrow{GB})^2 + (\overrightarrow{OG} + \overrightarrow{GC})^2 + (\overrightarrow{OG} + \overrightarrow{GD})^2 = 4OG^2 + GA^2 + GB^2 + GC^2 + GD^2.$$

Do đó $T$ đạt giá trị nhỏ nhất $\Leftrightarrow OG$ đạt giá trị nhỏ nhất. Gọi $H, K$ lần lượt là trung điểm của $CI, AB$ thì $H, K$ cố định. Ta chứng minh $O$ thuộc $HK$. Thật vậy, vì $O$ là trung điểm của $ME$ nên

$$\overrightarrow{HO} = \frac{1}{2}(\overrightarrow{HM} + \overrightarrow{HE}) = \frac{1}{2}(\overrightarrow{HC} + \overrightarrow{CM} + \overrightarrow{HI} + \overrightarrow{IE}) = \frac{1}{2}\left(\frac{a - x}{a}\cdot\overrightarrow{CB} + \frac{a - x}{a}\cdot\overrightarrow{IA}\right) = \frac{x - a}{2a}(\overrightarrow{BC} + \overrightarrow{AI}).$$

Tương tự: $\overrightarrow{KO} = \dfrac{x}{2a}(\overrightarrow{BC} + \overrightarrow{AI})$. Suy ra $O$ thuộc $HK$, vì vậy $OG$ nhỏ nhất khi và chỉ khi $O$ là hình chiếu của $G$ trên $HK$. Vậy $T$ nhỏ nhất khi và chỉ khi $O$ là hình chiếu của $G$ trên $HK$.

**Thí dụ 4.** *Cho tứ diện $ABCD$. Chứng minh rằng: $(AB + CD)^2 + (AD + BC)^2 > (AC + BD)^2$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-8.svg' | relative_url }}" alt="Tứ diện ABCD với hình bình hành MNPQ và trung điểm O của AC">
</figure>

Gọi $M, N, P, Q, O$ lần lượt là trung điểm của $AB, BC, CD, AD, AC$. Ta có tứ giác $MNPQ$ là hình bình hành và điểm $O$ không nằm trên $\text{mp}(MNPQ)$. Từ đó, ta có:

$$(AB + CD)^2 + (AD + BC)^2 = (2ON + 2OQ)^2 + (2OP + 2OM)^2 > 4NQ^2 + 4MP^2 \quad (1).$$

Ta lại có:

$$4NQ^2 + 4MP^2 = 4\left((\overrightarrow{NM} + \overrightarrow{MQ})^2 + (\overrightarrow{MN} + \overrightarrow{NP})^2\right) = 4(2MN^2 + 2MQ^2) = 2(AC^2 + BD^2) \ge (AC + BD)^2 \quad (2).$$

Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

### 2.2.3. Giải bài toán cực trị và bất đẳng thức trong hình học không gian nhờ khai thác tính chất thẳng hàng và đồng phẳng

**Thí dụ 1.** *Cho tứ diện $SABC$ có $G$ là trọng tâm tứ diện, mặt phẳng quay quanh $AG$ cắt các cạnh $SB, SC$ lần lượt tại $M, N$. Tìm giá trị nhỏ nhất của tỉ số $\dfrac{V_{S.AMN} }{V_{S.ABC} }$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-9.svg' | relative_url }}" alt="Tứ diện SABC với trọng tâm G và mặt phẳng quay quanh AG cắt SB, SC tại M, N">
</figure>

Đặt $\dfrac{SB}{SM} = x, \; \dfrac{SC}{SN} = y$ với $x > 0, y > 0$. Ta có:

$$\overrightarrow{SI} = \frac{2}{3}\overrightarrow{SE} = \frac{1}{3}(\overrightarrow{SB} + \overrightarrow{SC}) = \frac{1}{3}(x\overrightarrow{SM} + y\overrightarrow{SN}) = \frac{x}{3}\overrightarrow{SM} + \frac{y}{3}\overrightarrow{SN}.$$

Do $I, M, N$ thẳng hàng nên $\dfrac{x}{3} + \dfrac{y}{3} = 1 \Leftrightarrow x + y = 3$. Ta có:

$$\frac{V_{S.AMN} }{V_{S.ABC} } = \frac{SA}{SA} \cdot \frac{SM}{SB} \cdot \frac{SN}{SC} = \frac{1}{xy} \ge \frac{1}{\dfrac{(x + y)^2}{4} } = \frac{4}{9}.$$

Dấu "$=$" xảy ra $\Leftrightarrow x = y = \dfrac{3}{2} \Rightarrow MN \parallel BC$. Vậy tỉ số nhỏ nhất là $\dfrac{4}{9}$.

**Thí dụ 2.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang cân, $AB$ song song với $CD$, $AB = 2CD$, các cạnh bên hình chóp có độ dài bằng $1$. Gọi $O = AC \cap BD$, $I$ là trung điểm của $SO$. Mặt phẳng $(\alpha)$ thay đổi đi qua $I$ và cắt các cạnh $SA, SB, SC, SD$ lần lượt tại $M, N, P, Q$. Tìm giá trị nhỏ nhất của biểu thức*

$$T = \frac{1}{SM^2} + \frac{1}{SN^2} + \frac{1}{SP^2} + \frac{1}{SQ^2}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-10.svg' | relative_url }}" alt="Hình chóp S.ABCD đáy hình thang cân với mặt phẳng cắt MNPQ đi qua trung điểm I của SO">
</figure>

Đặt $x = \dfrac{SA}{SM}; \; y = \dfrac{SC}{SP}$. Ta có:

$$\overrightarrow{SI} = \frac{1}{2}\overrightarrow{SO} = \frac{1}{2}\left(\overrightarrow{SA} + \frac{2}{3}\overrightarrow{AC}\right) = \frac{1}{2}\left(\overrightarrow{SA} + \frac{2}{3}(\overrightarrow{SC} - \overrightarrow{SA})\right) = \frac{1}{6}\overrightarrow{SA} + \frac{1}{3}\overrightarrow{SC} = \frac{x}{6}\overrightarrow{SM} + \frac{y}{3}\overrightarrow{SP}.$$

Vì $I, M, P$ thẳng hàng nên ta có:

$$1 = \frac{x}{6} + \frac{y}{3} \Leftrightarrow x + 2y = 6 \Leftrightarrow \frac{SA}{SM} + 2\frac{SC}{SP} = 6 \Leftrightarrow \frac{1}{SM} + \frac{2}{SP} = 6.$$

Chứng minh tương tự $\dfrac{1}{SN} + \dfrac{2}{SQ} = 6$. Ta có $\dfrac{1}{SM} + \dfrac{1}{SN} + \dfrac{2}{SP} + \dfrac{2}{SQ} = 12$, suy ra:

$$12^2 = \left(\frac{1}{SM} + \frac{1}{SN} + \frac{2}{SP} + \frac{2}{SQ}\right)^2 \le (1^2 + 1^2 + 2^2 + 2^2)\left(\frac{1}{SM^2} + \frac{1}{SN^2} + \frac{1}{SP^2} + \frac{1}{SQ^2}\right) = 10T$$

$$\Rightarrow T \ge \frac{144}{10} = \frac{72}{5}.$$

Vậy $\min T = \dfrac{72}{5}$, đạt được khi $\dfrac{1}{SM} = \dfrac{1}{SN} = \dfrac{1}{2SP} = \dfrac{1}{2SQ} = 3 \Leftrightarrow SM = SN = \dfrac{1}{3}; \; SP = SQ = \dfrac{1}{6}$.

**Thí dụ 3.** *Cho hình chóp $SABC$ có $SA = BC, \; SB = CA, \; SC = AB$. Một mặt phẳng đi qua tâm đường tròn nội tiếp tam giác $ABC$, cắt các tia $SA, SB, SC$ theo thứ tự tại $M, N, P$. Chứng minh rằng: $SM + SN + SP \ge SA + SB + SC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-11.svg' | relative_url }}" alt="Hình chóp SABC với mặt phẳng qua tâm nội tiếp I cắt các tia SA, SB, SC tại M, N, P">
</figure>

Đặt $SA = BC = a, \; SB = CA = b, \; SC = AB = c, \; SM = x, \; SN = y, \; SP = z$.

Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$, ta có hệ thức vectơ:

$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0} \Rightarrow (a + b + c)\overrightarrow{SI} = a\overrightarrow{SA} + b\overrightarrow{SB} + c\overrightarrow{SC} \quad (1).$$

Từ giả thiết ta có $\overrightarrow{SM}, \overrightarrow{SA}$; $\overrightarrow{SN}, \overrightarrow{SB}$ và $\overrightarrow{SP}, \overrightarrow{SC}$ cùng hướng nên:

$$\overrightarrow{SA} = \frac{SA}{SM}\overrightarrow{SM}, \quad \overrightarrow{SB} = \frac{SB}{SN}\overrightarrow{SN}, \quad \overrightarrow{SC} = \frac{SC}{SP}\overrightarrow{SP}.$$

Khi đó $(1)$ trở thành:

$$(a + b + c)\overrightarrow{SI} = a\frac{SA}{SM}\overrightarrow{SM} + b\frac{SB}{SN}\overrightarrow{SN} + c\frac{SC}{SP}\overrightarrow{SP} = \frac{a^2}{x}\overrightarrow{SM} + \frac{b^2}{y}\overrightarrow{SN} + \frac{c^2}{z}\overrightarrow{SP}.$$

Do $4$ điểm $M, N, P, I$ đồng phẳng nên ta có:

$$\frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z} = a + b + c \quad (2).$$

Theo bất đẳng thức Cauchy ta có $\dfrac{a^2}{x} + x \ge 2a$, $\dfrac{b^2}{y} + y \ge 2b$, $\dfrac{c^2}{z} + z \ge 2c$. Vì vậy:

$$\frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z} + x + y + z \ge 2(a + b + c) \quad (3).$$

Từ $(2)$ và $(3)$ ta có đpcm.

**Thí dụ 4.** *Cho hình chóp $S.ABC$ có $SA = a, \; SB = b, \; SC = c$. Một mặt phẳng $(\alpha)$ luôn đi qua trọng tâm của tam giác $ABC$, cắt các tia $SA, SB, SC$ lần lượt tại $A', B', C'$. Tìm giá trị nhỏ nhất của $\dfrac{1}{SA'^2} + \dfrac{1}{SB'^2} + \dfrac{1}{SC'^2}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-06-12.svg' | relative_url }}" alt="Hình chóp S.ABC với mặt phẳng qua trọng tâm G của tam giác ABC cắt SA, SB, SC tại A', B', C'">
</figure>

Gọi $G$ là trọng tâm của tam giác $ABC$. Ta có:

$$3\overrightarrow{SG} = \overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC} = \frac{SA}{SA'}\overrightarrow{SA'} + \frac{SB}{SB'}\overrightarrow{SB'} + \frac{SC}{SC'}\overrightarrow{SC'}.$$

Mà $G, A', B', C'$ đồng phẳng nên

$$\frac{SA}{SA'} + \frac{SB}{SB'} + \frac{SC}{SC'} = 3 \Leftrightarrow \frac{a}{SA'} + \frac{b}{SB'} + \frac{c}{SC'} = 3.$$

Theo BĐT Bunyakovsky ta có:

$$\left(\frac{1}{SA'^2} + \frac{1}{SB'^2} + \frac{1}{SC'^2}\right)(a^2 + b^2 + c^2) \ge \left(\frac{a}{SA'} + \frac{b}{SB'} + \frac{c}{SC'}\right)^2 \Leftrightarrow \frac{1}{SA'^2} + \frac{1}{SB'^2} + \frac{1}{SC'^2} \ge \frac{9}{a^2 + b^2 + c^2}.$$

Đẳng thức xảy ra khi $\dfrac{1}{a SA'} = \dfrac{1}{b SB'} = \dfrac{1}{c SC'}$, kết hợp với $\dfrac{a}{SA'} + \dfrac{b}{SB'} + \dfrac{c}{SC'} = 3$ ta được:

$$SA' = \frac{a^2 + b^2 + c^2}{3a}, \quad SB' = \frac{a^2 + b^2 + c^2}{3b}, \quad SC' = \frac{a^2 + b^2 + c^2}{3c}.$$

Vậy $\min\left(\dfrac{1}{SA'^2} + \dfrac{1}{SB'^2} + \dfrac{1}{SC'^2}\right) = \dfrac{9}{a^2 + b^2 + c^2}$.

*(Kỳ sau đăng tiếp)*
