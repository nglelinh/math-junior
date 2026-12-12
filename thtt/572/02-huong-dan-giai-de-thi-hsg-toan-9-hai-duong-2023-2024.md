---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn HSG lớp 9 tỉnh Hải Dương năm học 2023–2024"
slug: "huong-dan-giai-de-thi-hsg-toan-9-hai-duong-2023-2024"
section: "Chuẩn bị thi vào lớp 10 THPT"
author: "Lê Bá Hoàng (Phòng GD&ĐT TX. Hồng Lĩnh, Hà Tĩnh) giới thiệu"
issue: 572
month: 2
year: 2025
magazine_pages: "8–12"
pages: "8–12"
lang: vi
permalink: /thtt/572/huong-dan-giai-de-thi-hsg-toan-9-hai-duong-2023-2024/
---

**Câu 1.**
1) Rút gọn biểu thức
$$P = \frac{\sqrt{x - \sqrt{4(x - 1)}} + \sqrt{x + \sqrt{4(x - 1)}}}{\sqrt{x^2 - 4(x - 1)}} \cdot \left(1 - \frac{1}{x - 1}\right)$$
với $x > 1; x \ne 2$.

2) Cho các số thực $x, y, z$ khác $0$ thỏa mãn điều kiện $x + y + z = 0$. Chứng minh rằng
$$Q = \sqrt{\frac{6x^2}{x^2 - y^2 - z^2} + \frac{6y^2}{y^2 - z^2 - x^2} + \frac{6z^2}{z^2 - x^2 - y^2}}$$
là số nguyên.

*Lời giải.*
1) Ta có:
$$P = \frac{\sqrt{x - \sqrt{4(x - 1)}} + \sqrt{x + \sqrt{4(x - 1)}}}{\sqrt{(x - 2)^2}} \cdot \left(\frac{x - 2}{x - 1}\right) = \frac{\sqrt{x - \sqrt{4(x - 1)}} + \sqrt{x + \sqrt{4(x - 1)}}}{|x - 2|} \cdot \left(\frac{x - 2}{x - 1}\right).$$
Đặt $T = \sqrt{x - \sqrt{4(x - 1)}} + \sqrt{x + \sqrt{4(x - 1)}}$ ($T > 0$). Khi đó:
$$T^2 = 2x + 2\sqrt{x^2 - 4(x - 1)} = 2x + 2\sqrt{(x - 2)^2} = 2x + 2|x - 2| = \begin{cases} 4x - 4 & (\text{khi } x > 2) \Rightarrow T = \sqrt{4x - 4} = 2\sqrt{x - 1} \\ 4 & (\text{khi } 1 < x < 2) \Rightarrow T = 2. \end{cases}$$
Do đó:
- Nếu $x > 2 \Rightarrow P = \dfrac{2\sqrt{x - 1}}{x - 2} \cdot \left(\dfrac{x - 2}{x - 1}\right) = \dfrac{2}{\sqrt{x - 1}}$.
- Nếu $1 < x < 2 \Rightarrow P = \dfrac{2}{2 - x} \cdot \left(\dfrac{x - 2}{x - 1}\right) = \dfrac{-2}{x - 1}$.

Vậy $P = \begin{cases} \dfrac{2}{\sqrt{x - 1}} & \text{khi } x > 2 \\ \dfrac{-2}{x - 1} & \text{khi } 1 < x < 2. \end{cases}$

2) Do $x + y + z = 0 \Rightarrow y + z = -x \Rightarrow (y + z)^2 = (-x)^2 = x^2 \Rightarrow x^2 - y^2 - z^2 = 2yz$.

Tương tự $y^2 - z^2 - x^2 = 2xz$; $z^2 - x^2 - y^2 = 2xy$.

Mặt khác $x + y + z = 0 \Rightarrow y + z = -x \Rightarrow (y + z)^3 = (-x)^3 = -x^3 \Rightarrow y^3 + z^3 + 3yz(y + z) = -x^3 \Rightarrow y^3 + z^3 + 3yz(-x) = -x^3 \Rightarrow x^3 + y^3 + z^3 = 3xyz$.

Từ đó suy ra:
$$Q = \sqrt{\frac{6x^2}{x^2 - y^2 - z^2} + \frac{6y^2}{y^2 - z^2 - x^2} + \frac{6z^2}{z^2 - x^2 - y^2}} = \sqrt{\frac{3x^2}{yz} + \frac{3y^2}{xz} + \frac{3z^2}{xy}} = \sqrt{\frac{3(x^3 + y^3 + z^3)}{xyz}} = \sqrt{\frac{3 \cdot 3xyz}{xyz}} = 3.$$

**Câu 2.**
1) Giải phương trình $2x^2 + 4x + 4 = (2x + 3)\sqrt{x^2 + x + 2}$.

2) Giải hệ phương trình
$$\begin{cases} \sqrt{x^2 + 2y + 5} + 2y - 1 = 0 & (1) \\ 2(2y^3 + x^3) + 3y(x + 1)^2 + 6x(x + 1) + 2 = 0 & (2). \end{cases}$$

*Lời giải.*
1) Đặt $t = \sqrt{x^2 + x + 2}$ ($t > 0$) $\Leftrightarrow t^2 = x^2 + x + 2 \Rightarrow x^2 = t^2 - x - 2$.

Khi đó phương trình $2x^2 + 4x + 4 = (2x + 3)\sqrt{x^2 + x + 2}$ trở thành:
$$2(t^2 - x - 2) + 4x + 4 = (2x + 3)t \Leftrightarrow 2t^2 + 2x - (2x + 3)t = 0$$
$$\Leftrightarrow t^2 + (x^2 + 3x + 2) - (2x + 3)t = 0 \Leftrightarrow (t^2 + x^2 - 2xt) + 3(x - t) + 2 = 0$$
$$\Leftrightarrow (x - t)^2 + 3(x - t) + 2 = 0 \Leftrightarrow (x - t + 1)(x - t + 2) = 0 \Leftrightarrow \left[\begin{array}{l} x - t + 1 = 0 \\ x - t + 2 = 0. \end{array}\right.$$
- Nếu $x - t + 1 = 0 \Leftrightarrow x + 1 = t \Rightarrow x + 1 = \sqrt{x^2 + x + 2} \Leftrightarrow \begin{cases} x \ge -1 \\ (x + 1)^2 = x^2 + x + 2 \end{cases} \Leftrightarrow \begin{cases} x \ge -1 \\ x = 1 \end{cases} \Leftrightarrow x = 1$.
- Nếu $x - t + 2 = 0 \Leftrightarrow x + 2 = t \Rightarrow x + 2 = \sqrt{x^2 + x + 2} \Leftrightarrow \begin{cases} x \ge -2 \\ (x + 2)^2 = x^2 + x + 2 \end{cases} \Leftrightarrow \begin{cases} x \ge -2 \\ x = \dfrac{-2}{3} \end{cases} \Leftrightarrow x = \dfrac{-2}{3}$.

Vậy phương trình đã cho có nghiệm $x = 1$; $x = \dfrac{-2}{3}$.

2) ĐK: $x^2 + 2y + 5 \ge 0$. Ta có:
$$(2) \Leftrightarrow 2(2y^3 + x^3) + 3y(x + 1)^2 + 6x(x + 1) + 2 = 0 \Leftrightarrow 2(x + 1)^3 + 4y^3 + 3y(x + 1)^2 = 0 \quad (3).$$
Nếu $y = 0$ thay vào phương trình (1) vô nghiệm, do đó $y \ne 0$, khi đó phương trình (3) tương đương với:
$$2\frac{(x + 1)^3}{y^3} + 4 + 3\frac{(x + 1)^2}{y^2} = 0 \Rightarrow 2t^3 + 4 + 3t^2 = 0 \quad \left(\text{với } t = \frac{x + 1}{y}\right)$$
$$\Leftrightarrow 2(t^3 + 8) + 3t(t + 2) - 6(t + 2) = 0 \Leftrightarrow (t + 2)(2t^2 - t + 2) = 0 \Leftrightarrow \left[\begin{array}{l} t + 2 = 0 \\ 2t^2 - t + 2 = 0 \text{ (vô nghiệm)}. \end{array}\right.$$
Với $t + 2 = 0 \Rightarrow \dfrac{x + 1}{y} = -2 \Rightarrow 2y = -(x + 1)$. Thay vào phương trình (1) ta được:
$$\sqrt{x^2 - x + 4} - x - 2 = 0 \Leftrightarrow \sqrt{x^2 - x + 4} = x + 2 \Leftrightarrow \begin{cases} x \ge -2 \\ x^2 - x + 4 = (x + 2)^2 \end{cases} \Leftrightarrow x = 0.$$
Với $x = 0$ ta suy ra $y = -\dfrac{1}{2}$. Vậy hệ đã cho có nghiệm $(x; y) = \left(0; -\dfrac{1}{2}\right)$.

**Câu 3.**
1) Tìm tất cả các số nguyên $x, y, z$ thỏa mãn $3x^2 + 6y^2 + 2z^2 + 3y^2 z^2 - 24x = -15$.

2) Cho $a, b$ là các số tự nhiên thỏa mãn $2a^2 + a = 3b^2 + b$. Chứng minh $2a + 2b + 1$ và $3a + 3b + 1$ đều là các số chính phương.

*Lời giải.*
1) Ta có:
$$3x^2 + 6y^2 + 2z^2 + 3y^2 z^2 - 24x = -15 \Leftrightarrow 3(x^2 - 8x + 16) + 3y^2(z^2 + 2) + 2z^2 = 33$$
$$\Leftrightarrow 3(x - 4)^2 + 3y^2(z^2 + 2) + 2z^2 = 33 \quad (*)$$
$$\Rightarrow 3(x - 4)^2 \le 33 \Leftrightarrow (x - 4)^2 \le 11 \Rightarrow (x - 4)^2 \in \{0; 1; 4; 9\}.$$
- **TH1:** $(x - 4)^2 = 0 \Leftrightarrow x = 4$, thay vào phương trình $(*)$ ta được $3y^2(z^2 + 2) + 2z^2 = 33$, từ đây ta suy ra $2z^2 \vdots 3 \Leftrightarrow z^2 \vdots 3$ và $2z^2 \le 33 \Rightarrow z^2 \in \{0; 9\}$.
  - Nếu $z^2 = 0 \Rightarrow 6y^2 = 33 \Rightarrow y^2 = \dfrac{11}{2}$ (loại);
  - Nếu $z^2 = 9 \Rightarrow 33y^2 = 15 \Rightarrow y^2 = \dfrac{15}{33}$ (loại).
- **TH2:** $(x - 4)^2 = 1$, thay vào phương trình $(*)$ ta được $3y^2(z^2 + 2) + 2z^2 = 30$, tương tự như trên ta suy ra $z^2 \in \{0; 9\}$. Xét từng trường hợp không tồn tại số nguyên $y$.
- **TH3:** $(x - 4)^2 = 4$, thay vào phương trình $(*)$ ta được $3y^2(z^2 + 2) + 2z^2 = 21$, tương tự như trên ta suy ra $z^2 \in \{0; 9\}$. Xét từng trường hợp không tồn tại số nguyên $y$.
- **TH4:** $(x - 4)^2 = 9 \Leftrightarrow x \in \{7; 1\}$. Thay vào phương trình $(*)$ ta được $3y^2(z^2 + 2) + 2z^2 = 6$, tương tự như trên ta suy ra $z^2 = 0 \Rightarrow y^2 = 1 \Leftrightarrow y \in \{1; -1\} \Rightarrow (x; y; z) \in \{(7, 1, 0); (7, -1, 0); (1, 1, 0); (1, -1, 0)\}$.

Vậy nghiệm nguyên của phương trình đã cho là $(x; y; z) = (7, 1, 0); (7, -1, 0); (1, 1, 0); (1, -1, 0)$.

2) $2a^2 + a = 3b^2 + b \Leftrightarrow (2a^2 - 2b^2) + (a - b) = b^2 \Leftrightarrow (a - b)(2a + 2b + 1) = b^2$ $(*)$.

Do $a, b$ là số tự nhiên nên từ $(*)$ ta suy ra $a - b$ là số tự nhiên. Gọi $d = (a - b; 2a + 2b + 1) \Rightarrow \begin{cases} (a - b) \vdots d \\ (2a + 2b + 1) \vdots d \end{cases} \Rightarrow (a - b)(2a + 2b + 1) \vdots d^2 \Rightarrow b^2 \vdots d^2 \Rightarrow b \vdots d$, mà $(a - b) \vdots d \Rightarrow a \vdots d \Rightarrow 2(a + b) \vdots d$, kết hợp với $(2a + 2b + 1) \vdots d \Rightarrow 1 \vdots d \Rightarrow d = 1$.

Do đó $(a - b)$ và $(2a + 2b + 1)$ là hai số nguyên tố cùng nhau, mà $(a - b)(2a + 2b + 1) = b^2$ là số chính phương, suy mỗi số $(a - b)$ và $(2a + 2b + 1)$ là các số chính phương. Vậy $(2a + 2b + 1)$ là số chính phương.

Mặt khác $2a^2 + a = 3b^2 + b \Leftrightarrow (3a^2 - 3b^2) + (a - b) = a^2 \Leftrightarrow (a - b)(3a + 3b + 1) = a^2$ $(**)$. Chứng minh tương tự như trên ta suy ra $(3a + 3b + 1)$ là số chính phương.

Vậy các số $(2a + 2b + 1)$ và $(3a + 3b + 1)$ là các số chính phương (đpcm).

*Chú ý.* Có thể chứng minh $(2a + 2b + 1)$ và $(3a + 3b + 1)$ là các số chính phương như sau: Từ cách phân tích $(*)$ và $(**)$ ta suy ra $(a - b)^2(2a + 2b + 1)(3a + 3b + 1) = a^2 b^2$.
- Nếu $a = b \Rightarrow a = b = 0 \Rightarrow 2a + 2b + 1 = 3a + 3b + 1 = 1$ là số chính phương.
- Nếu $a \ne b \Rightarrow (2a + 2b + 1)(3a + 3b + 1)$ là số chính phương nên đặt $(2a + 2b + 1)(3a + 3b + 1) = k^2$. Gọi $d = (2a + 2b + 1; 3a + 3b + 1) \Rightarrow [3(2a + 2b + 1) - 2(3a + 3b + 1)] \vdots d \Rightarrow 1 \vdots d \Rightarrow d = 1$, do đó $(2a + 2b + 1)$ và $(3a + 3b + 1)$ là hai số nguyên tố cùng nhau mà tích là số chính phương nên mỗi số đều là số chính phương (đpcm).

**Câu 4.**
1) Cho tam giác $ABC$ cân tại $A$, $O$ là trung điểm của $BC$. Đường tròn tâm $O$ tiếp xúc với hai cạnh $AB, AC$ tại $H$ và $K$. Gọi $P, Q$ là hai điểm thuộc các cạnh $AB$ và $AC$ sao cho $\widehat{POQ} = \widehat{ABC}$.
   a) Chứng minh rằng $PQ$ là tiếp tuyến của đường tròn $(O)$.
   b) $HK$ cắt $OQ$ tại $D$. Chứng minh $PD$ vuông góc với $OQ$.

2) Cho tam giác nhọn $ABC$ có ba góc nhọn và trực tâm $H$. Gọi $D, E, F$ lần lượt là chân ba đường cao kẻ từ các đỉnh $A, B, C$ của tam giác $ABC$. Chứng minh rằng:
$$\left(\frac{AB}{HF}\right)^2 + \left(\frac{BC}{HD}\right)^2 + \left(\frac{CA}{HE}\right)^2 \ge 36.$$

*Lời giải.*
1) a) (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a02-fig1.svg' | relative_url }}" alt="Hình 1 — Câu 4.1a">
  <figcaption>Hình 1</figcaption>
</figure>

Vì tam giác $ABC$ cân tại $A$ nên $\widehat{C} = \widehat{B}$, kết hợp với đề bài $\widehat{POQ} = \widehat{B} \Rightarrow \widehat{POQ} = \widehat{B} = \widehat{C}$. Ta có:
$$\widehat{POQ} + \widehat{POB} + \widehat{QOC} = 180^\circ = \widehat{B} + \widehat{POB} + \widehat{BPO} \Rightarrow \widehat{POQ} + \widehat{QOC} = \widehat{B} + \widehat{BPO}.$$
Mà $\widehat{POQ} = \widehat{B} \Rightarrow \widehat{QOC} = \widehat{BPO}$.

Xét hai tam giác $BPO$ và $COQ$ có $\widehat{BPO} = \widehat{QOC}$ và $\widehat{B} = \widehat{C} \Rightarrow \triangle BPO \sim \triangle COQ$ (g.g) $\Rightarrow \dfrac{BP}{CO} = \dfrac{OP}{OQ}$.

Mà $CO = BO$ nên $\dfrac{BP}{BO} = \dfrac{OP}{OQ}$, mà $\widehat{POQ} = \widehat{B} \Rightarrow \triangle BPO \sim \triangle OPQ$ (c.g.c) $\Rightarrow \widehat{P_1} = \widehat{P_2}$.

Hạ $ON \perp PQ$ tại $N$. Vì $\widehat{P_1} = \widehat{P_2} \Rightarrow ON = OH$ nên $PQ$ là tiếp tuyến của đường tròn $(O)$.

b) (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a02-fig2.svg' | relative_url }}" alt="Hình 2 — Câu 4.1b">
  <figcaption>Hình 2</figcaption>
</figure>

Theo tính chất tiếp tuyến suy ra $AH = AK, AB = AC \Rightarrow \dfrac{AH}{AB} = \dfrac{AK}{AC} \Rightarrow HK \parallel BC \Rightarrow \widehat{D_1} = \widehat{QOC} = \widehat{P_2}$.

Gọi $E$ là giao điểm của $HK$ với $OP$. Xét 2 tam giác $EPH$ và $EDO$ có $\widehat{D_1} = \widehat{P_2}$ và $\widehat{PEH} = \widehat{DEO}$ (đối đỉnh) nên $\triangle EPH \sim \triangle EDO$ (g.g).
$$\Rightarrow \frac{EP}{ED} = \frac{EH}{EO} \Rightarrow \triangle EDP \sim \triangle EOH \text{ (c.g.c)} \Rightarrow \widehat{EDP} = \widehat{EOH} \Rightarrow \widehat{EOH} + \widehat{P_2} = \widehat{EDP} + \widehat{D_1}.$$
Mà tam giác $HPO$ vuông tại $H$ nên $\widehat{EOH} + \widehat{P_2} = 90^\circ$. Suy ra $\widehat{EDP} + \widehat{D_1} = 90^\circ$ hay $\widehat{ODP} = 90^\circ$, tức là $PD \perp OQ$ (đpcm).

2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a02-fig3.svg' | relative_url }}" alt="Hình vẽ Câu 4.2">
</figure>

Ta có $\triangle ACD \sim \triangle BHD$; $\triangle ABD \sim \triangle AHF \Rightarrow \dfrac{AC}{BH} = \dfrac{AD}{BD} = \dfrac{AF}{HF}$ (1).

Tương tự ta cũng có $\triangle BCE \sim \triangle AHE$; $\triangle ABE \sim \triangle HBF \Rightarrow \dfrac{BC}{AH} = \dfrac{BE}{AE} = \dfrac{BF}{HF}$ (2).

Từ (1) và (2) suy ra $\dfrac{FA + FB}{HF} = \dfrac{AC}{BH} + \dfrac{BC}{AH} \Rightarrow \dfrac{AB}{HF} = \dfrac{AC}{BH} + \dfrac{BC}{AH}$.

Áp dụng BĐT $(a + b)^2 \ge 4ab$ suy ra:
$$\left(\frac{AB}{HF}\right)^2 = \left(\frac{AC}{BH} + \frac{BC}{AH}\right)^2 \ge 4 \cdot \frac{AC \cdot BC}{BH \cdot AH} = 4 \cdot \frac{BC}{BH} \cdot \frac{AC}{AH}.$$
Đặt $x = S_{AHB}; y = S_{BHC}; z = S_{CHA} \Rightarrow S_{ABC} = x + y + z$.

Ta có $\dfrac{S_{ABC}}{S_{AHB}} = \dfrac{2 S_{ABC}}{2 S_{AHB}} = \dfrac{BC \cdot AD}{BH \cdot AE}$. Mà $\triangle ADC \sim \triangle AEH$ (g.g) $\Rightarrow \dfrac{AD}{AE} = \dfrac{AC}{AH}$.

Suy ra $\dfrac{S_{ABC}}{S_{AHB}} = \dfrac{BC \cdot AD}{BH \cdot AE} = \dfrac{BC \cdot AC}{BH \cdot AH} \Rightarrow \dfrac{BC \cdot AC}{BH \cdot AH} = \dfrac{S_{ABC}}{S_{AHB}} = \dfrac{x + y + z}{x} = 1 + \dfrac{y}{x} + \dfrac{z}{x}$.
$$\Rightarrow \left(\frac{AB}{HF}\right)^2 \ge 4 \cdot \frac{BC}{BH} \cdot \frac{AC}{AH} = 4\left(1 + \frac{y}{x} + \frac{z}{x}\right).$$
Tương tự: $\left(\dfrac{BC}{HD}\right)^2 \ge 4\left(1 + \dfrac{x}{y} + \dfrac{z}{y}\right)$; $\left(\dfrac{CA}{HE}\right)^2 \ge 4\left(1 + \dfrac{x}{z} + \dfrac{y}{z}\right)$.

Do đó:
$$\left(\frac{AB}{HF}\right)^2 + \left(\frac{BC}{HD}\right)^2 + \left(\frac{CA}{HE}\right)^2 \ge 4\left[3 + \left(\frac{y}{x} + \frac{x}{y}\right) + \left(\frac{y}{z} + \frac{z}{y}\right) + \left(\frac{z}{x} + \frac{x}{z}\right)\right] \ge 4 \cdot 9 = 36.$$

**Câu 5.** Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c \le \dfrac{3}{2}$. Tìm giá trị nhỏ nhất của biểu thức
$$P = \frac{a(bc + 1)^2}{c^2(ca + 1)} + \frac{b(ca + 1)^2}{a^2(ab + 1)} + \frac{c(ab + 1)^2}{b^2(bc + 1)}.$$

*Lời giải.* Ta có:
$$P = \frac{a(bc + 1)^2}{c^2(ca + 1)} + \frac{b(ca + 1)^2}{a^2(ab + 1)} + \frac{c(ab + 1)^2}{b^2(bc + 1)} = \frac{\left(\dfrac{bc + 1}{c}\right)^2}{\dfrac{ca + 1}{a}} + \frac{\left(\dfrac{ca + 1}{a}\right)^2}{\dfrac{ab + 1}{b}} + \frac{\left(\dfrac{ab + 1}{b}\right)^2}{\dfrac{bc + 1}{c}} = \frac{\left(b + \dfrac{1}{c}\right)^2}{c + \dfrac{1}{a}} + \frac{\left(c + \dfrac{1}{a}\right)^2}{a + \dfrac{1}{b}} + \frac{\left(a + \dfrac{1}{b}\right)^2}{b + \dfrac{1}{c}}.$$
Áp dụng BĐT Schwarz: $\dfrac{a^2}{x} + \dfrac{b^2}{y} + \dfrac{c^2}{z} \ge \dfrac{(a + b + c)^2}{x + y + z}$ ($x > 0, y > 0, z > 0$), ta có:
$$P \ge a + b + c + \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge (a + b + c) + \frac{9}{a + b + c}$$
$$= \left[(a + b + c) + \frac{9}{4(a + b + c)}\right] + \frac{27}{4} \cdot \frac{1}{a + b + c} \ge 2\sqrt{\frac{9}{4}} + \frac{27}{4} \cdot \frac{2}{3} = \frac{15}{2}.$$
Dấu "$=$" $\Leftrightarrow a = b = c = \dfrac{1}{2}$.
