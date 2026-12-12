---
layout: thtt_article
title: "Sử dụng bất đẳng thức để giải các bài toán hình học"
slug: "su-dung-bat-dang-thuc-de-giai-cac-bai-toan-hinh-hoc"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, TP. Hải Phòng)"
issue: 556
month: 10
year: 2023
magazine_pages: "1–11"
pages: "1–11"
lang: vi
permalink: /thtt/556/su-dung-bat-dang-thuc-de-giai-cac-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong các đề thi vào lớp 10 THPT, THPT chuyên, thi HSG lớp 9, nhiều học sinh còn lúng túng khi gặp những bài toán thuộc dạng bài liên quan đến bất đẳng thức hình học. Bài viết này giới thiệu cách sử dụng các bất đẳng thức đại số để giải các bài toán bất đẳng thức hình học.

## DẠNG 1. BẤT ĐẲNG THỨC LIÊN QUAN ĐẾN CẠNH VÀ DIỆN TÍCH TAM GIÁC

**Bài 1.1.** *Cho $\triangle ABC$ đều cạnh bằng $a$. Với mỗi điểm $M$ nằm trong $\triangle ABC$ hãy tìm ba điểm $D, E, F$ lần lượt thuộc các cạnh $AC, AB, BC$ sao cho $DE = MA,\ EF = MB,\ FD = MC$. Hãy xác định vị trí của $M$ để diện tích $\triangle DEF$ đạt giá trị lớn nhất và tính giá trị đó theo $a$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-1.svg' | relative_url }}" alt="Hình vẽ Bài 1.1: Tam giác đều ABC và điểm M bên trong">
</figure>

Đường thẳng qua $M$ song song $BC$ cắt $AB, AC$ tại $E, D'$; qua $M$ song song $AB$ cắt $AC, BC$ tại $D, F'$; qua $M$ song song $AC$ cắt $BC, AB$ tại $F, E'$. Theo tính chất hình thang cân: $DE = MA = D'E'$, $EF = MB = E'F'$, $FD = MC = F'D'$. Dựng được hai tam giác $DEF$ và $D'E'F'$ thỏa mãn.

Đặt $MD = x,\ ME = y,\ MF = z$, ta có $x + y + z = a$.
- **Cách 1:** $S_{DEF} = S_{MDE} + S_{MEF} + S_{MFD} = \dfrac{\sqrt{3} }{4}(xy + yz + zx) \le \dfrac{\sqrt{3} }{12}(x + y + z)^2 = \dfrac{\sqrt{3} }{12}a^2$.
- **Cách 2:** $\dfrac{S_{DEF} }{S_{ABC} } = 1 - \dfrac{AD\cdot AE + BE\cdot BF + CF\cdot CD}{a^2} = \dfrac{xy + yz + zx}{(x + y + z)^2} \le \dfrac{1}{3} \Rightarrow S_{DEF} \le \dfrac{\sqrt{3} }{12}a^2$.
- **Cách 3:** $S_{DEF} = \dfrac{1}{2}(S_{ABC} - S_{MDD'} - S_{MEE'} - S_{MFF'}) = \dfrac{\sqrt{3} }{8}[a^2 - (x^2 + y^2 + z^2)] \le \dfrac{\sqrt{3} }{8}\left[a^2 - \dfrac{a^2}{3}\right] = \dfrac{\sqrt{3} }{12}a^2$.

Đẳng thức xảy ra khi $x = y = z \Leftrightarrow M$ là trọng tâm $\triangle ABC$.

**Bài 1.2.** *Cho $\triangle ABC$ có $a, b, c$ là độ dài ba cạnh và $S$ là diện tích tam giác. Chứng minh rằng:*
$$\frac{1}{a + b - c} + \frac{1}{b + c - a} + \frac{1}{c + a - b} \ge \frac{3\sqrt[4]{3} }{2\sqrt{S} }.$$

**Lời giải.**
- **Cách 1:** Đặt $x = a + b - c,\ y = b + c - a,\ z = c + a - b > 0$, ta có $S = \dfrac{1}{4}\sqrt{xyz(x + y + z)}$. Theo Cauchy: $xy + yz + zx \ge 3\sqrt[3]{(xyz)^2}$ và $x + y + z \ge 3\sqrt[3]{xyz}$, suy ra $(xy + yz + zx)\sqrt[4]{x + y + z} \ge 3\sqrt[4]{3}\cdot\sqrt[4]{(xyz)^3}$, chia cho $xyz$ có đpcm.
- **Cách 2:** Dùng $\dfrac{1}{p - a} + \dfrac{1}{p - b} + \dfrac{1}{p - c} \ge \dfrac{9}{p}$ suy ra $4\left(\dfrac{1}{p-a} + \dfrac{1}{p-b} + \dfrac{1}{p-c}\right) \ge 3\left(\dfrac{1}{p-a} + \dfrac{1}{p-b} + \dfrac{1}{p-c} + \dfrac{3}{p}\right) \ge 3 \cdot \dfrac{4\sqrt[4]{3} }{\sqrt{S} }$. Đẳng thức khi $a = b = c$.

**Bài 1.3.** *Cho $\triangle ABC$ với độ dài các cạnh $a, b, c$ và diện tích $S$. Chứng minh rằng $S \le \dfrac{1}{16}(3a^2 + 2b^2 + 2c^2)$. Đẳng thức xảy ra khi nào? Có thể tìm được các hệ số khác của $a, b, c$ để bất đẳng thức vẫn xảy ra không?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-2.svg' | relative_url }}" alt="Hình vẽ Bài 1.3: Tam giác ABC và đường cao AH">
</figure>

Gọi $H$ là hình chiếu của $A$ trên $BC$. Ta có:
$$3a^2 + 2b^2 + 2c^2 = 3a^2 + 2(HC^2 + HB^2) + 4HA^2 \ge 3a^2 + a^2 + 4HA^2 = 4(a^2 + HA^2) \ge 8a\cdot HA = 16S.$$
Đẳng thức xảy ra khi $\triangle ABC$ cân tại $A$ và $HA = a \Leftrightarrow \dfrac{a}{2} = \dfrac{b}{\sqrt{5} } = \dfrac{c}{\sqrt{5} }$.

*Bài toán tổng quát:* Với ba số $x, y, z$ sao cho $\sqrt{y+z}, \sqrt{z+x}, \sqrt{x+y}$ là độ dài ba cạnh một tam giác (khi đó $xy + yz + zx > 0$), ta có:
$$S \le \frac{1}{4\sqrt{xy + yz + zx} }(xa^2 + yb^2 + zc^2).$$
Thật vậy, giả sử $y, z > 0$ và $y + z = \max\{y+z, z+x, x+y\}$. Dùng Bunyakovsky $yHC^2 + zHB^2 \ge \dfrac{yz}{y+z}BC^2$, suy ra:
$$xa^2 + yb^2 + zc^2 \ge \frac{xy + yz + zx}{y + z}BC^2 + (y + z)AH^2 \ge 2\sqrt{xy + yz + zx}\cdot BC\cdot AH = 4\sqrt{xy + yz + zx}\cdot S.$$
Đẳng thức khi $\dfrac{a}{\sqrt{y+z} } = \dfrac{b}{\sqrt{z+x} } = \dfrac{c}{\sqrt{x+y} }$.

**Bài 1.4 (TH&TT, T4/261).** *Cho $\triangle ABC$ có các đường phân giác trong $BE, CF$. Lấy $M \in EF$. Gọi $S_A, S_B, S_C$ là diện tích $\triangle MBC, \triangle MCA, \triangle MAB$. Chứng minh $\dfrac{\sqrt{S_B} + \sqrt{S_C} }{\sqrt{S_A} } \le \sqrt{\dfrac{AC + AB}{BC} }$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-3.svg' | relative_url }}" alt="Hình vẽ Bài 1.4: Tam giác ABC và các đường phân giác BE, CF">
</figure>

Kẻ $MH \perp BC,\ MI \perp CA,\ MK \perp AB$. Bằng hình chiếu phụ từ $E, F$ dễ chứng minh $MI + MK = MH$. Theo Bunyakovsky:
$$\sqrt{2S_B} + \sqrt{2S_C} = \sqrt{b\cdot MI} + \sqrt{c\cdot MK} \le \sqrt{(b + c)(MI + MK)} = \sqrt{(b + c)MH} = \sqrt{\frac{b + c}{a} }\sqrt{2S_A}.$$
Đẳng thức khi $M$ là giao của $EF$ với đường đối trung xuất phát từ $A$ của $\triangle ABC$.

**Bài 1.5.** *Cho $\triangle ABC$ và $M$ nằm trong tam giác. Các điểm $A_1 \in BC,\ B_1 \in CA,\ C_1 \in AB$ thỏa mãn $A_1 B_1 \parallel AM,\ B_1 C_1 \parallel BM,\ C_1 A_1 \parallel CM$. Chứng minh $S_{A_1 B_1 C_1} \le \dfrac{1}{3}S_{ABC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-4.svg' | relative_url }}" alt="Hình vẽ Bài 1.5: Tam giác A1B1C1 có cạnh song song AM, BM, CM">
</figure>

Từ $B_1 C_1 \parallel BM$ ta có $\dfrac{AB_1}{AC} = \dfrac{S_{AB_1 MC_1} }{S_{ABC} }$; cộng ba đẳng thức tương tự được $\dfrac{AB_1}{AC} + \dfrac{BC_1}{BA} + \dfrac{CA_1}{CB} = 1$ (*). Hơn nữa $\dfrac{S_{MB_1 C_1} }{S_{ABC} } = \dfrac{BC_1}{BA}\cdot\dfrac{AB_1}{AC}$, nên:
$$\frac{S_{A_1 B_1 C_1} }{S_{ABC} } = \frac{BC_1}{BA}\cdot\frac{AB_1}{AC} + \frac{CA_1}{CB}\cdot\frac{BC_1}{BA} + \frac{AB_1}{AC}\cdot\frac{CA_1}{CB} \le \frac{1}{3}\left(\frac{AB_1}{AC} + \frac{BC_1}{BA} + \frac{CA_1}{CB}\right)^2 = \frac{1}{3}.$$
Đẳng thức xảy ra khi $M$ là trọng tâm $\triangle ABC$.

**Bài 1.6.** *Gọi $a, b, c$ là ba cạnh tam giác và $0 \le t \le 1$. Chứng minh:*
$$\sqrt{\frac{a}{b + c - ta} } + \sqrt{\frac{b}{c + a - tb} } + \sqrt{\frac{c}{a + b - tc} } \ge 2\sqrt{t + 1}.$$

**Lời giải.** Theo Cauchy: $\sqrt{\dfrac{b + c - ta}{a}(t + 1)} \le \dfrac{1}{2}\left(\dfrac{b + c - ta}{a} + t + 1\right) = \dfrac{a + b + c}{2a} \Rightarrow \sqrt{\dfrac{a}{b + c - ta} } \ge \dfrac{2a\sqrt{t + 1} }{a + b + c}$. Cộng ba bất đẳng thức tương tự được đpcm. Đẳng thức khi $a = b = c,\ t = \dfrac{1}{2}$.

**Bài 1.7.** *Cho $\triangle ABC$ có góc không nhọn ($\widehat{C} \ge 90^\circ$). Tìm giá trị nhỏ nhất của $P = \dfrac{(a + b)(b + c)(c + a)}{abc}$.*

**Lời giải.** Ta có $c^2 \ge a^2 + b^2 \ge 2ab \Rightarrow c \ge \sqrt{2ab}$. Viết $P = 2 + \left(\dfrac{a}{b} + \dfrac{b}{a}\right) + \left(\dfrac{a + b}{c} + \dfrac{c}{a} + \dfrac{c}{b}\right) \ge 2 + 2 + 3\sqrt[3]{\dfrac{(a + b)c}{ab} } \ge 4 + 3\sqrt[3]{\dfrac{2\sqrt{ab}\cdot\sqrt{2ab} }{ab} } = 4 + 3\sqrt{2}$. Đẳng thức khi $\triangle ABC$ vuông cân tại $C$.

**Bài 1.8.** *Cho $a, b, c$ là ba cạnh một tam giác. Chứng minh $2\left(\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}\right) \ge \dfrac{a}{c} + \dfrac{b}{a} + \dfrac{c}{b} + 3$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-5.svg' | relative_url }}" alt="Hình vẽ Bài 1.8: Đổi biến Ravi theo đường tròn nội tiếp">
</figure>

Bất đẳng thức tương đương $a(a - b)(c - b) + b(a - c)(b - c) + c(b - a)(c - a) \ge 0$. Đổi biến $a = x + y,\ b = y + z,\ c = z + x\ (x, y, z > 0)$, rút gọn thành $x(x - z)^2 + y(y - x)^2 + z(z - y)^2 \ge 0$ (luôn đúng). Đẳng thức khi $a = b = c$.

**Bài 1.9.** *Với $a, b, c$ là ba cạnh một tam giác, chứng minh $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) + \dfrac{3(a - b)(b - c)(c - a)}{abc} \ge 9$.*

**Lời giải.** Quy đồng, bất đẳng thức tương đương $c(a - b)^2 + a(b - c)^2 + b(c - a)^2 + (a - b)^3 + (b - c)^3 + (c - a)^3 \ge 0 \Leftrightarrow (a - b)^2(c + a - b) + (b - c)^2(a + b - c) + (c - a)^2(b + c - a) \ge 0$ (luôn đúng). Đẳng thức khi $a = b = c$.

## DẠNG 2. BẤT ĐẲNG THỨC HÌNH HỌC LIÊN QUAN CÁC ĐƯỜNG THẲNG ĐỒNG QUY

**Bài 2.1.** *Cho $M$ nằm trong $\triangle ABC$; $AM, BM, CM$ cắt các cạnh tại $A_1, B_1, C_1$. Chứng minh:*
*a) $\dfrac{AM}{A_1 M} + \dfrac{BM}{B_1 M} + \dfrac{CM}{C_1 M} \ge 6$; b) $\dfrac{AM}{A_1 M}\cdot\dfrac{BM}{B_1 M}\cdot\dfrac{CM}{C_1 M} \ge 8$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-6.svg' | relative_url }}" alt="Hình vẽ Bài 2.1: Các đường thẳng đồng quy AM, BM, CM">
</figure>

Đặt $S_1 = S_{MBC},\ S_2 = S_{MAC},\ S_3 = S_{MAB}$, ta có $\dfrac{AM}{A_1 M} = \dfrac{S_2 + S_3}{S_1}$, tương tự cho $B, C$. Áp dụng AM-GM cho từng cặp $\dfrac{S_i}{S_j} + \dfrac{S_j}{S_i} \ge 2$ và $S_i + S_j \ge 2\sqrt{S_i S_j}$ suy ra ngay a) và b). Đẳng thức khi $M$ là trọng tâm $\triangle ABC$.

**Bài 2.2.** *Xét $\triangle ABC$ nhọn có trực tâm $H$. Tìm GTNN của $P = \dfrac{HA}{BC} + \dfrac{HB}{CA} + \dfrac{HC}{AB}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-7.svg' | relative_url }}" alt="Hình vẽ Bài 2.2: Tam giác nhọn ABC và trực tâm H">
</figure>

Đặt $HA = x,\ HB = y,\ HC = z$. Từ $\triangle AFC \sim \triangle HEC$ suy ra $\dfrac{HC\cdot HB}{AC\cdot AB} = \dfrac{S_{HBC} }{S_{ABC} }$. Cộng ba đẳng thức tương tự được $\dfrac{xy}{ab} + \dfrac{yz}{bc} + \dfrac{zx}{ca} = 1$. Do đó $\left(\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c}\right)^2 \ge 3\left(\dfrac{xy}{ab} + \dfrac{yz}{bc} + \dfrac{zx}{ca}\right) = 3 \Rightarrow P \ge \sqrt{3}$. Đẳng thức khi $\triangle ABC$ đều.

**Bài 2.3.** *Cho $\triangle ABC$ và hai điểm $M, N$ bên trong; $AM, AN$ cắt $BC$ tại $A_1, A_2$; tương tự $B_1, B_2 \in CA$ và $C_1, C_2 \in AB$. Gọi $D = AA_1 \cap B_1 C_1,\ E = BB_1 \cap C_1 A_1,\ F = CC_1 \cap A_1 B_1$ và $P = AA_2 \cap BB_1,\ Q = BB_2 \cap CC_1,\ R = CC_2 \cap AA_1$. Chứng minh:*
*a) $\dfrac{AM}{MD} + \dfrac{BM}{ME} + \dfrac{CM}{MF} \ge 12$; b) $\dfrac{AP}{PA_2} + \dfrac{BQ}{QB_2} + \dfrac{CR}{RC_2} \ge 6$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-8.svg' | relative_url }}" alt="Hình vẽ Bài 2.3: Hai điểm M, N trong tam giác ABC">
</figure>

a) Qua $A$ kẻ đường thẳng song song $B_1 C_1$ cắt $BB_1, CC_1$ tại $H, K$. Theo Thalès: $\dfrac{AM}{MD} = 2 + \dfrac{AB_1}{CB_1} + \dfrac{AC_1}{BC_1}$. Cộng ba đẳng thức tương tự và dùng $\dfrac{x}{y} + \dfrac{y}{x} \ge 2$ suy ra $\sum \dfrac{AM}{MD} \ge 6 + 2 + 2 + 2 = 12$.
b) Qua $A$ kẻ đường thẳng song song $BC$ cắt $BB_1$ tại $S$. Theo Thalès: $\dfrac{AP}{PA_2} = \dfrac{AB_1}{CB_1} + \dfrac{AB_1}{CB_1}\cdot\dfrac{CA_2}{BA_2}$. Cộng ba đẳng thức tương tự, dùng Cauchy 3 số và định lí Ceva ($\prod \dfrac{AB_1}{CB_1} = \prod \dfrac{AB_2}{CB_2} = 1$) suy ra $\text{VT} \ge 3 + 3 = 6$. Đẳng thức khi $M \equiv N \equiv G$.

**Bài 2.4.** *Gọi $AD, BE, CF$ là các phân giác trong của $\triangle ABC$ vuông tại $A$, $AD \cap EF = K$. Đường thẳng qua $K$ song song $BC$ cắt $AB, AC$ tại $M, N$. Chứng minh $MN \ge \dfrac{2 - \sqrt{2} }{2}(AB + AC)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-9.svg' | relative_url }}" alt="Hình vẽ Bài 2.4: Tam giác vuông ABC và các đường phân giác">
</figure>

Ta có $a^2 = b^2 + c^2 \ge \dfrac{1}{2}(b + c)^2 \Rightarrow \dfrac{b + c}{a} \le \sqrt{2}$. Tính được $AF = \dfrac{bc}{a + b},\ AE = \dfrac{bc}{a + c}$, $AD = \dfrac{\sqrt{2}bc}{b + c}$, $AK = \dfrac{\sqrt{2}bc}{2a + b + c}$. Do đó $MN = a\cdot\dfrac{AK}{AD} = \dfrac{a(b + c)}{2a + b + c} = \dfrac{b + c}{2 + \frac{b + c}{a} } \ge \dfrac{b + c}{2 + \sqrt{2} } = \dfrac{2 - \sqrt{2} }{2}(b + c)$. Đẳng thức khi $\triangle ABC$ vuông cân tại $A$.

## DẠNG 3. BẤT ĐẲNG THỨC LIÊN QUAN ĐẾN BÁN KÍNH ĐƯỜNG TRÒN NGOẠI TIẾP, NỘI TIẾP TRONG TAM GIÁC

**Bài 3.1 (TH&TT, T5/283).** *Cho $\triangle ABC$ có diện tích bằng $1$. Gọi $R, r$ là bán kính ngoại tiếp, nội tiếp. Chứng minh $\dfrac{2}{R} + \dfrac{3}{r} \ge 4\sqrt[4]{27}$.*

**Lời giải.**
- **Cách 1:** $\dfrac{2}{R} + \dfrac{3}{r} = \dfrac{8S}{abc} + \dfrac{3a}{2S} + \dfrac{3b}{2S} + \dfrac{3c}{2S} \ge 4\sqrt[4]{\dfrac{27}{S^2} } = 4\sqrt[4]{27}$.
- **Cách 2:** Dùng $abc \le \dfrac{8p^3}{27}$ suy ra $\dfrac{2}{R} + \dfrac{3}{r} \ge \dfrac{27S}{p^3} + \dfrac{p}{S} + \dfrac{p}{S} + \dfrac{p}{S} \ge 4\sqrt[4]{\dfrac{27}{S^2} } = 4\sqrt[4]{27}$. Đẳng thức khi $\triangle ABC$ đều cạnh $\dfrac{2\sqrt[4]{27} }{3}$.

**Bài 3.2 (TH&TT, T4/276).** *Chứng minh trong mọi $\triangle ABC$: $\dfrac{a^3 + b^3 + c^3}{abc} \ge 4 - \dfrac{2r}{R}$.*

**Lời giải.** Ta có $\dfrac{2r}{R} = \dfrac{(b + c - a)(c + a - b)(a + b - c)}{abc} = 4 - \dfrac{a^3 + b^3 + c^3}{abc} - 6 + \left(\dfrac{a}{b} + \dfrac{b}{a} + \dfrac{b}{c} + \dfrac{c}{b} + \dfrac{c}{a} + \dfrac{a}{c}\right) \ge 4 - \dfrac{a^3 + b^3 + c^3}{abc}$. Đẳng thức khi $\triangle ABC$ đều.

**Bài 3.3.** *Cho $\triangle ABC$ nội tiếp $(O; R)$, $I$ nằm trong tam giác; $AI, BI, CI$ cắt $BC, CA, AB$ tại $M, N, P$. Chứng minh:*
$$\frac{1}{AM\cdot BN} + \frac{1}{BN\cdot CP} + \frac{1}{CP\cdot AM} \le \frac{4}{3(R - OI)^2}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-10.svg' | relative_url }}" alt="Hình vẽ Bài 3.3: Tam giác ABC nội tiếp (O; R) và điểm I">
</figure>

Ta có $\dfrac{IM}{AM} + \dfrac{IN}{BN} + \dfrac{IP}{CP} = 1 \Leftrightarrow \dfrac{AI}{AM} + \dfrac{BI}{BN} + \dfrac{CI}{CP} = 2$. Vì $AI \ge OA - OI = R - OI$ (tương tự cho $BI, CI$) nên $\dfrac{1}{AM} + \dfrac{1}{BN} + \dfrac{1}{CP} \le \dfrac{2}{R - OI}$. Dùng $xy + yz + zx \le \dfrac{1}{3}(x + y + z)^2$ có ngay đpcm. Đẳng thức khi $\triangle ABC$ đều và $I \equiv O$.

**Bài 3.4.** *Cho $\triangle ABC$; $MN, PR, QS$ lần lượt là hình chiếu vuông góc của $AB, BC, CA$ trên các phân giác ngoài góc $C, A, B$. Chứng minh $MN + PR + QS \ge 6\sqrt[3]{Sr}$.*

**Lời giải.** Chứng minh được $PR \ge 2\sqrt{(p - b)(p - c)}$, tương tự cho $MN, QS$. Cộng lại và dùng Cauchy 3 số: $MN + PR + QS \ge 6\sqrt[3]{(p - a)(p - b)(p - c)} = 6\sqrt[3]{\dfrac{S^2}{p} } = 6\sqrt[3]{Sr}$. Đẳng thức khi $\triangle ABC$ đều.

**Bài 3.5.** *Cho $\triangle ABC$ vuông tại $A$; trên tia $AB, AC$ lấy $E, F$ sao cho $BE = CF = BC$. Với $M$ thuộc đường tròn đường kính $BC$, chứng minh $MA + MB + MC \le EF$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-01-11.svg' | relative_url }}" alt="Hình vẽ Bài 3.5: Tam giác vuông ABC và đường tròn đường kính BC">
</figure>

1) Nếu $M$ thuộc cung $BC$ không chứa $A$, theo Ptolemy cho $ABMC$: $MA = MB\cdot\dfrac{AC}{BC} + MC\cdot\dfrac{AB}{BC}$, suy ra $MA + MB + MC = MB\cdot\dfrac{AF}{BC} + MC\cdot\dfrac{AE}{BC} \le \sqrt{(MB^2 + MC^2)\left(\dfrac{AF^2 + AE^2}{BC^2}\right)} = \sqrt{AE^2 + AF^2} = EF$. Đẳng thức khi $\widehat{MBC} = \widehat{AFE}$.
2) Nếu $M$ thuộc cung $BC$ chứa $A$, lấy $M'$ đối xứng $M$ qua $BC$ rồi áp dụng trường hợp 1.

## BÀI TẬP

1. Cho $a, b, c$ là ba cạnh $\triangle ABC$. Chứng minh $a^2(b + c - a) + b^2(c + a - b) + c^2(a + b - c) \le 3abc$.
2. Cho $\triangle ABC$ ($AB \le AC$), phân giác trong $AD$; $M \in AB,\ N \in AC$ sao cho $BM \cdot CN = k < AB^2$ không đổi. Tìm $M, N$ để $S_{AMDN}$ lớn nhất.
3. Trên tia đối tia $BA, CA$ lấy $E, F$; $M = BF \cap CE$. Chứng minh $\dfrac{MB}{MF} + \dfrac{MC}{ME} \ge 2\sqrt{\dfrac{AB\cdot AC}{AF\cdot AE} }$.
4. Cho $\triangle ABC$ có $\dfrac{1}{4}AC < AB < 4AC$. Đường thẳng qua trọng tâm $G$ cắt $AB, AC$ tại $E, F$. Tìm $E$ để $AE + AF$ nhỏ nhất.
5. Trong $\triangle ABC$ lấy $M$ bất kì, gọi $h_a, h_b, h_c$ là khoảng cách từ $M$ đến $BC, CA, AB$. Tìm $M$ để $h_a h_b h_c$ lớn nhất.
6. *(TH&TT, T4/269)* Tứ giác lồi $ABCD$, $M \in AC$; qua $M$ kẻ $MP \parallel AB\ (P \in BC)$ và $MQ \parallel CD\ (Q \in AD)$. Chứng minh $\dfrac{1}{MP^2 + MQ^2} \le \dfrac{1}{AB^2} + \dfrac{1}{CD^2}$.
7. *(TH&TT, T5/281)* Chứng minh $\dfrac{abc}{r} \ge \dfrac{a^3}{r_a} + \dfrac{b^3}{r_b} + \dfrac{c^3}{r_c}$.
8. Đường thẳng $d$ qua tâm nội tiếp $I$ của $\triangle ABC$ cắt $AB, AC$ tại $M, N$. Chứng minh $\dfrac{BM\cdot CN}{AM\cdot AN} \le \dfrac{BC^2}{4AB\cdot AC}$.
9. Đường tròn $(I)$ nội tiếp $\triangle ABC$ tiếp xúc $BC, CA, AB$ tại $D, E, F$. Đường qua $A \perp IA$ cắt $DE, DF$ tại $M, N$; tương tự được $P, Q$ và $S, T$. Chứng minh $MN + PQ + ST \ge AB + BC + CA$.
10. Đường tròn $(O)$ đường kính $AB$; $C, D$ chia trong, chia ngoài $AB$ theo tỉ số $k > 1$. Gọi $P_1, P_2$ là chu vi $\triangle MCD$ ($M \in (O)$) và $\triangle NCD$ ($N$ trên dây $AM$). Chứng minh $P_1 < P_2 < 2AD$.
11. Cho $(O; R)$ và dây $BC < 2R$; $A$ trên cung lớn $BC$, $D$ trên cung nhỏ $BC$. Tìm $A, D$ để $\dfrac{1}{DA} + \dfrac{1}{DB} + \dfrac{1}{DC}$ nhỏ nhất.
