---
layout: thtt_article
title: "Khai thác một tính chất của tam giác vuông"
slug: "01-khai-thac-mot-tinh-chat-cua-tam-giac-vuong"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 547
month: 1
year: 2023
magazine_pages: "1–5"
lang: vi
permalink: /thtt/547/01-khai-thac-mot-tinh-chat-cua-tam-giac-vuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Khi gặp những bài toán liên quan đến tam giác vuông chúng ta thường nghĩ đến định lý Pythagore, hệ thức lượng trong tam giác vuông, tỉ số lượng giác của góc nhọn, quan hệ giữa đường xiên và đường vuông góc, giữa đường xiên và hình chiếu, ... Bài viết này tôi xin nêu thêm một tính chất khác của tam giác vuông và một vài khai thác từ tính chất đó. Chúng ta bắt đầu bằng bài toán cơ bản sau đây:

### Bài toán 1
*Cho tam giác $CAB$ vuông tại $C$. $H$ là hình chiếu vuông góc của $C$ trên $AB$. Tia phân giác của các góc $ACH$ và $BCH$ lần lượt cắt cạnh $AB$ tại $P, K$. Chứng minh rằng:*
$$PK = CA + CB - AB.$$

**Lời giải (h.1).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác vuông CAB với đường cao CH và hai tia phân giác CP, CK">
  <figcaption>Hình 1</figcaption>
</figure>

Theo tính chất góc ngoài của tam giác $BCK$ ta có:
$$\widehat{CKA} = \widehat{CBK} + \widehat{KCB}.$$

Mặt khác: $\widehat{CBK} = \widehat{ACH}$ (cùng phụ với $\widehat{CAB}$) và $\widehat{KCB} = \widehat{KCH}$ (gt), suy ra:
$$\widehat{CKA} = \widehat{ACH} + \widehat{KCH} = \widehat{KCA}$$
$$\Rightarrow \triangle ACK \text{ cân tại } A \Rightarrow AC = AK.$$

Tương tự $BC = BP$, suy ra:
$$\begin{aligned}
CA + CB - AB &= AK + BP - AB \\
&= (AP + PK) + (BK + PK) - (BK + PK + AP) \\
&= PK.
\end{aligned}$$

**Nhận xét 1.** Vì $\triangle CAB$ vuông tại $C$ nên theo định lý Pythagore ta có $CA^2 + CB^2 = AB^2$.

Từ Bài toán 1 ta có:
$$\begin{aligned}
PK^2 &= (AC + BC - AB)^2 \\
&= AC^2 + BC^2 + AB^2 + 2AC \cdot BC - 2AB(AC + BC) \\
&= AB^2 + AB^2 + 2AK \cdot BP - 2AB(AC + BC) \\
&= 2AB^2 + 2(AB - BK)(AB - AP) - 2AB(AC + BC) \\
&= 2AB^2 + 2AB^2 - 2AB(BK + AP) - 2AB(AC + BC) + 2BK \cdot AP \\
&= 4AB^2 - 2AB(BK + AP + AC + BC) + 2BK \cdot AP \\
&= 4AB^2 - 2AB(BK + AP + AK + BP) + 2BK \cdot AP \\
&= 4AB^2 - 2AB \cdot 2AB + 2BK \cdot AP \\
&= 2BK \cdot AP.
\end{aligned}$$

Từ đó ta có bài toán sau:

---

### Bài toán 2
*Cho tam giác $CAB$ vuông tại $C$. $H$ là hình chiếu vuông góc của $C$ trên $AB$. Tia phân giác của các góc $ACH$ và $BCH$ lần lượt cắt cạnh $AB$ tại $P, K$. Chứng minh rằng $PK^2 = 2BK \cdot AP$.*

*Lưu ý.* Thực tế khi cho học sinh chứng minh kết quả $PK^2 = 2BK \cdot AP$ rất nhiều học sinh gặp lúng túng, thậm chí có những học sinh đã giải được nhưng sau đó một thời gian giáo viên cho làm lại thì không chứng minh được. Kinh nghiệm mà bản thân tác giả đã giảng dạy dạng toán chứng minh đẳng thức kiểu này đó là hướng dẫn học sinh tìm lời giải bằng nhiều cách khác nhau để giúp các em khắc sâu kiến thức. Với bài này chúng ta có thể giải theo một số cách khác như sau:

**Cách 2.** Ta có:
$$PK^2 = (AB - AP - BK)^2 = AB^2 + AP^2 + BK^2 - 2AB(AP + BK) + 2AP \cdot BK. \quad (1)$$

Mặt khác:
$$\begin{aligned}
AB^2 + AP^2 + BK^2 - 2AB(AP + BK) &= AB^2 + (AB - BP)^2 + (AB - AK)^2 - 2AB(AP + BK) \\
&= AB^2 + (AB - BC)^2 + (AB - AC)^2 - 2AB(AP + BK) \\
&= 3AB^2 + (BC^2 + AC^2) - 2AB(AP + BK + AC + BC) \\
&= 3AB^2 + AB^2 - 2AB \cdot 2AB = 0. \quad (2)
\end{aligned}$$

Từ $(1)$ và $(2)$ ta có đpcm.

**Cách 3.**
$$\begin{aligned}
PK^2 &= (AK - AP)(BP - BK) \\
&= AK \cdot BP - AK \cdot BK - BP \cdot AP + AP \cdot BK \\
&= (AB - BK)(AB - AP) - AK \cdot BK - BP \cdot AP + AP \cdot BK \\
&= AB^2 - AB(BK + AP) - AK \cdot BK - BP \cdot AP + 2AP \cdot BK. \quad (3)
\end{aligned}$$

Mặt khác ta có:
$$\begin{aligned}
AB^2 - AB(BK + AP) - AK \cdot BK - BP \cdot AP &= AB^2 - AB(AB - AK + AB - BP) - AK \cdot BK - BP \cdot AP \\
&= -AB^2 + AB \cdot AK + AB \cdot BP - AK \cdot BK - BP \cdot AP \\
&= -AB^2 + AK(AB - BK) + BP(AB - AP) \\
&= -AB^2 + AK^2 + BP^2 = -AB^2 + AC^2 + BC^2 = 0. \quad (4)
\end{aligned}$$

Từ $(3)$ và $(4)$ ta có đpcm.

**Cách 4.**
$$\begin{aligned}
PK^2 = 2AP \cdot BK &\iff (BC - BK)^2 = 2(AB - BC) \cdot BK \\
&\iff BC^2 + BK^2 - 2BC \cdot BK = 2AB \cdot BK - 2BC \cdot BK \\
&\iff BC^2 + BK^2 = 2AB \cdot BK \\
&\iff AB^2 - AC^2 = BK(2AB - BK) \\
&\iff (AB + AC)(AB - AC) = BK(AB + AC) \\
&\iff AB - AC = BK \quad \text{(luôn đúng)}.
\end{aligned}$$

---

**Nhận xét 2 (h.2).** Gọi $I, I_1, I_2$ và $R$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABC, ACH, BCH$ và bán kính đường tròn ngoại tiếp $\triangle ABC$. Khi đó ta có $I_1 \in CP$, $I_2 \in CK$, $I$ là giao điểm của $AI_1$ và $BI_2$ và $AB = 2R$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Nửa đường tròn (O) đường kính AB với các tâm nội tiếp I, I1, I2">
  <figcaption>Hình 2</figcaption>
</figure>

Mặt khác: $\triangle ACK$ cân tại $A$ có $AI$ là đường phân giác nên $I$ nằm trên đường trung trực của đoạn thẳng $CK$. Tương tự điểm $I$ cũng nằm trên đường trung trực của đoạn thẳng $CP$. Từ đó suy ra $I$ là tâm đường tròn ngoại tiếp $\triangle CPK$.

Lại có: $\widehat{PIK} = 2\widehat{PCK} = 2 \cdot 45^\circ = 90^\circ \Rightarrow \triangle IPK$ vuông cân tại $I \Rightarrow IK = \frac{PK}{\sqrt{2}}$. $(1)$

Theo bất đẳng thức Bunyakovsky ta có:
$$CA + CB \le \sqrt{2(CA^2 + CB^2)}$$
nên từ Bài toán 1 ta có:
$$PK \le \sqrt{2(CA^2 + CB^2)} - AB = \sqrt{2AB^2} - AB = 2R(\sqrt{2} - 1). \quad (2)$$

Từ $(1)$ và $(2)$ $\Rightarrow IK \le R\sqrt{2}(\sqrt{2} - 1)$. Từ đó ta có bài toán sau:

### Bài toán 3
*Cho $C$ là một điểm di động trên nửa đường tròn $(O)$ đường kính $AB = 2R$ ($C$ không trùng với $A, B$). $H$ là hình chiếu vuông góc của $C$ trên $AB$. Gọi $I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $CAH$ và $CBH$. Gọi $P, K$ lần lượt là giao điểm của $CI_1, CI_2$ với $AB$. Xác định vị trí của điểm $C$ trên nửa đường tròn $(O)$ để bán kính đường tròn ngoại tiếp tam giác $CPK$ lớn nhất.*

*Lưu ý.* Chúng ta có thể chứng minh kết quả $IK = \frac{PK}{\sqrt{2}}$ khá đơn giản như sau: Gọi $R_1$ là bán kính đường tròn ngoại tiếp tam giác $CPK$, theo định lí hàm số sin ta có:
$$\frac{PK}{\sin \widehat{PCK}} = 2R_1 \Rightarrow \frac{PK}{\sin 45^\circ} = 2R_1 \Rightarrow \frac{PK}{\frac{1}{\sqrt{2}}} = 2R_1 \Rightarrow R_1 = \frac{PK}{\sqrt{2}}.$$

---

**Nhận xét 3 (h.2).** Có thể chứng minh $I_1I_2 \le R\sqrt{2}(\sqrt{2} - 1)$ như sau.

Xét $\triangle CI_2P$ có $\widehat{I_2CP} = 45^\circ$ và $I_2C = I_2P$ (vì $BI_2$ là đường trung trực của $CP$) $\Rightarrow \triangle CI_2P$ vuông cân tại $I_2 \Rightarrow PI_2 \perp CK$.

Tương tự $KI_1 \perp CP$ nên $\triangle CI_2I_1 \sim \triangle CPK$ (c.g.c)
$$\Rightarrow \frac{I_1I_2}{PK} = \frac{CI_2}{CP} = \frac{1}{\sqrt{2}} \quad (\text{do } \triangle CI_2P \text{ vuông cân tại } I_2 \text{ nên } CP = \sqrt{2}\,CI_2) \Rightarrow I_1I_2 = \frac{PK}{\sqrt{2}}. \quad (3)$$

Từ $(2)$ và $(3)$ $\Rightarrow I_1I_2 \le R\sqrt{2}(\sqrt{2} - 1)$. $(4)$

Ta thấy $\widehat{PI_2K} = \widehat{KI_1P} = \widehat{PIK} = 90^\circ$ nên năm điểm $P, I_1, I, I_2, K$ cùng nằm trên đường tròn đường kính $PK$. Từ đó ta có bài toán sau:

### Bài toán 4
*Cho $C$ là một điểm di động trên nửa đường tròn $(O)$ đường kính $AB = 2R$ ($C$ không trùng với $A, B$). $H$ là hình chiếu vuông góc của $C$ trên $AB$. Gọi $I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $CAH$ và $CBH$. Xác định vị trí của điểm $C$ trên nửa đường tròn $(O)$ để:*
*a) Bán kính đường tròn ngoại tiếp tam giác $II_1I_2$ lớn nhất.*
*b) Độ dài đoạn thẳng $I_1I_2$ lớn nhất.*

*Lưu ý.*

1) Chúng ta có thể chứng minh kết quả $I_1I_2 = \frac{PK}{\sqrt{2}}$ như sau (h.2): Ta có $II_1 \parallel PI_2$ và $\widehat{CPI_2} = \widehat{II_2P} = 45^\circ$ nên $II_1PI_2$ là hình thang cân $\Rightarrow I_1I_2 = IP = \frac{KP}{\sqrt{2}}$.

2) Chúng ta cũng có thể chứng minh $I_1I_2 \le R\sqrt{2}(\sqrt{2} - 1)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Các bán kính đường tròn nội tiếp r, r1, r2">
  <figcaption>Hình 3</figcaption>
</figure>

**Cách 3 (h.3).** Gọi $r, r_1, r_2$ lần lượt là bán kính đường tròn nội tiếp các tam giác $ABC, AHC, BHC$. Kẻ $IM \perp AC$, $I_1E \perp AB$, $I_2F \perp CH$ ($M \in AC, E \in AB, F \in CH$). Khi đó $IM = r, I_1E = r_1, I_2F = r_2$. Ta có:
$$\triangle AMI \sim \triangle AEI_1 \text{ (g.g)} \quad \text{và} \quad \triangle ACI \sim \triangle AHI_1 \text{ (g.g)}$$
$$\Rightarrow \frac{MI}{EI_1} = \frac{AI}{AI_1} = \frac{AC}{AH} \Rightarrow \frac{r}{r_1} = \frac{AC}{AH}. \quad (1)$$

Mặt khác:
$$\triangle CI_2F \sim \triangle AEI_1 \text{ (g.g)} \quad \text{và} \quad \triangle CI_2H \sim \triangle AI_1H \text{ (g.g)}$$
$$\Rightarrow \frac{FI_2}{EI_1} = \frac{CI_2}{AI_1} = \frac{CH}{AH} \Rightarrow \frac{r_2}{r_1} = \frac{CH}{AH}. \quad (2)$$

Từ $(1)$ và $(2)$ suy ra:
$$\left(\frac{r}{r_1}\right)^2 - \left(\frac{r_2}{r_1}\right)^2 = \left(\frac{AC}{AH}\right)^2 - \left(\frac{CH}{AH}\right)^2 = 1 \Rightarrow r^2 - r_2^2 = r_1^2 \Rightarrow r^2 = r_1^2 + r_2^2.$$

Vì các tam giác $EHI_1$ và $FHI_2$ vuông cân nên
$$\begin{cases} HI_1 = EI_1\sqrt{2} = r_1\sqrt{2} \\ HI_2 = FI_2\sqrt{2} = r_2\sqrt{2}. \end{cases}$$

Tam giác $I_1HI_2$ vuông tại $H$ suy ra:
$$I_1I_2^2 = HI_1^2 + HI_2^2 = 2(r_1^2 + r_2^2) = 2r^2 \Rightarrow I_1I_2 = r\sqrt{2}.$$

Ta lại có:
$$r = CM = \frac{AC + BC - AB}{2} \le \frac{\sqrt{2(AC^2 + BC^2)} - AB}{2} = \frac{\sqrt{2AB^2} - AB}{2} = \frac{AB(\sqrt{2} - 1)}{2} = R(\sqrt{2} - 1).$$

Từ đó suy ra $I_1I_2 \le R\sqrt{2}(\sqrt{2} - 1)$.

**Cách 4 (h.4).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4 — Hình chiếu của I1, I2 lên AB">
  <figcaption>Hình 4</figcaption>
</figure>

Ta có: $\triangle HCI_1 \sim \triangle HBI_2 \Rightarrow \frac{HC}{HB} = \frac{HI_1}{HI_2}$.

Mặt khác: $\frac{HC}{HB} = \frac{AC}{BC}$. Từ đó suy ra:
$$\frac{AC}{BC} = \frac{HI_1}{HI_2} \Rightarrow \frac{AC}{HI_1} = \frac{BC}{HI_2}$$
$$\Rightarrow \frac{AC^2}{HI_1^2} = \frac{BC^2}{HI_2^2} = \frac{AC^2 + BC^2}{HI_1^2 + HI_2^2} = \frac{AB^2}{I_1I_2^2} = \frac{4R^2}{I_1I_2^2}$$
$$\Rightarrow I_1I_2^2 = \frac{HI_1^2}{AC^2} \cdot 4R^2 \Rightarrow I_1I_2 = \frac{HI_1}{AC} \cdot 2R.$$

Kẻ $I_1M \perp AB$ ($M \in AB$), ta có:
$$\frac{HI_1}{\sqrt{2}} = MH = \frac{HA + HC - AC}{2} \Rightarrow HI_1 = \frac{HA + HC - AC}{\sqrt{2}}$$
$$\Rightarrow I_1I_2 = \frac{\frac{HA + HC - AC}{\sqrt{2}}}{AC} \cdot 2R = \frac{HA + HC - AC}{AC} \cdot R\sqrt{2} = \left(\frac{HA + HC}{AC} - 1\right) R\sqrt{2}$$
$$\le \left(\frac{\sqrt{2(HA^2 + HC^2)}}{AC} - 1\right) R\sqrt{2} = \left(\frac{\sqrt{2AC^2}}{AC} - 1\right) R\sqrt{2} = (\sqrt{2} - 1)R\sqrt{2}.$$

---

**Nhận xét 4 (h.2).** Ta có $\widehat{CHI_1} = \widehat{CHI_2} = 45^\circ \Rightarrow \triangle HI_1I_2$ vuông tại $H \Rightarrow I_1H^2 + I_2H^2 = I_1I_2^2$.

Mặt khác: $I_1H + I_2H \le \sqrt{2(I_1H^2 + I_2H^2)} = \sqrt{2I_1I_2^2} = I_1I_2\sqrt{2}$, từ đó suy ra:
$$I_1H + I_2H + I_1I_2 \le I_1I_2\sqrt{2} + I_1I_2 = I_1I_2(\sqrt{2} + 1). \quad (5)$$

Từ $(4)$ và $(5)$ suy ra:
$$I_1H + I_2H + I_1I_2 \le R\sqrt{2}(\sqrt{2} - 1)(\sqrt{2} + 1) = R\sqrt{2}.$$

Từ đó ta có bài toán sau:

### Bài toán 5
*Cho $C$ là một điểm di động trên nửa đường tròn $(O)$ đường kính $AB = 2R$ ($C$ không trùng với $A, B$). $H$ là hình chiếu vuông góc của $C$ trên $AB$. Gọi $I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $CAH$ và $CBH$. Xác định vị trí của điểm $C$ trên nửa đường tròn $(O)$ để chu vi tam giác $HI_1I_2$ lớn nhất.*

---

**Nhận xét 5 (h.2).** Ta có: $CH \le CO = R$ và $PK \le 2R(\sqrt{2} - 1)$
$$\Rightarrow CH \cdot PK \le 2R^2(\sqrt{2} - 1) \Rightarrow S_{CPK} = \frac{CH \cdot PK}{2} \le R^2(\sqrt{2} - 1).$$

Mặt khác: $S_{PCK} = \frac{1}{2} CP \cdot CK \cdot \sin\widehat{PCK} = \frac{1}{2} CP \cdot CK \cdot \sin 45^\circ = \frac{\sqrt{2}}{4} CP \cdot CK$.

Từ đó ta có: $\frac{\sqrt{2}}{4} CP \cdot CK \le R^2(\sqrt{2} - 1) \Rightarrow CP \cdot CK \cdot \sqrt{2} \le 4R^2(\sqrt{2} - 1)$. $(6)$

Áp dụng định lý hàm số côsin vào $\triangle CPK$ có:
$$PK^2 = PC^2 + KC^2 - 2PC \cdot KC \cdot \cos\widehat{PCK}$$
$$\Rightarrow PC^2 + KC^2 = PK^2 + 2PC \cdot KC \cdot \cos 45^\circ = PK^2 + PC \cdot KC \cdot \sqrt{2}. \quad (7)$$

Từ $(6)$; $(7)$, kết hợp với $PK \le 2R(\sqrt{2} - 1)$ ta có:
$$PC^2 + KC^2 \le \left(2R(\sqrt{2} - 1)\right)^2 + 4R^2(\sqrt{2} - 1) = 4R^2(2 - \sqrt{2}) = 4\sqrt{2}\,R^2(\sqrt{2} - 1). \quad (8)$$

Ta lại có:
$$CP + CK + KP \le \sqrt{2(CP^2 + CK^2)} + KP. \quad (9)$$

Từ $(8)$ và $(9)$ suy ra:
$$CP + CK + KP \le \sqrt{2 \cdot 4\sqrt{2}\,R^2(\sqrt{2} - 1)} + 2R(\sqrt{2} - 1) = 2R\left(\sqrt{2(2 - \sqrt{2})} + \sqrt{2} - 1\right).$$

Từ đó ta có bài toán sau:

### Bài toán 6
*Cho $C$ là một điểm di động trên nửa đường tròn $(O)$ đường kính $AB = 2R$ ($C$ không trùng với $A, B$). $H$ là hình chiếu vuông góc của $C$ trên $AB$. Gọi $I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $CAH$ và $CBH$. Gọi $P, K$ lần lượt là giao điểm của $CI_1, CI_2$ với $AB$. Xác định vị trí của điểm $C$ trên nửa đường tròn $(O)$ để:*
*a) Diện tích $\triangle CPK$ lớn nhất;*
*b) Chu vi $\triangle CPK$ lớn nhất.*

---

**Nhận xét 6 (h.2).** Do $\triangle CI_2I_1 \sim \triangle CPK$ (c.g.c)
$$\Rightarrow \begin{cases} \dfrac{S_{CI_2I_1}}{S_{CPK}} = \left(\dfrac{CI_2}{CP}\right)^2 = \left(\dfrac{1}{\sqrt{2}}\right)^2 = \dfrac{1}{2} \\[8pt] \dfrac{1}{\sqrt{2}} = \dfrac{CI_2}{CP} = \dfrac{I_2I_1}{PK} = \dfrac{CI_1}{CK} = \dfrac{CI_2 + I_2I_1 + CI_1}{CP + PK + CK} \end{cases} \Rightarrow \begin{cases} S_{CI_2I_1} = \dfrac{1}{2} S_{CPK} \\[6pt] CI_2 + I_2I_1 + CI_1 = \dfrac{CP + PK + CK}{\sqrt{2}}. \end{cases}$$

Từ đó ta có bài toán sau:

### Bài toán 7
*Cho $C$ là một điểm di động trên nửa đường tròn $(O)$ đường kính $AB = 2R$ ($C$ không trùng với $A, B$). $H$ là hình chiếu vuông góc của $C$ trên $AB$. Gọi $I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $CAH$ và $CBH$. Xác định vị trí của điểm $C$ trên nửa đường tròn $(O)$ để:*
*a) Diện tích $\triangle CI_1I_2$ lớn nhất.*
*b) Chu vi $\triangle CI_1I_2$ lớn nhất.*

---

**Nhận xét 7 (h.2).** Gọi $R_1$ là bán kính đường tròn ngoại tiếp tam giác $CI_1I_2$. Theo định lý hàm số sin ta có:
$$\frac{I_1I_2}{\sin \widehat{I_1CI_2}} = 2R_1 \Rightarrow 2R_1 = \frac{I_1I_2}{\sin 45^\circ} = \frac{I_1I_2}{\frac{1}{\sqrt{2}}} \Rightarrow R_1 = \frac{I_1I_2}{\sqrt{2}}. \quad (10)$$

Kết hợp $(4)$ và $(10)$ suy ra:
$$R_1 \le \frac{R\sqrt{2}(\sqrt{2} - 1)}{\sqrt{2}} = R(\sqrt{2} - 1).$$

Từ đó ta có bài toán sau:

### Bài toán 8
*Cho $C$ là một điểm di động trên nửa đường tròn $(O)$ đường kính $AB = 2R$ ($C$ không trùng với $A, B$). $H$ là hình chiếu vuông góc của $C$ trên $AB$. Gọi $I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $CAH$ và $CBH$. Xác định vị trí của điểm $C$ trên nửa đường tròn $(O)$ để bán kính đường tròn ngoại tiếp tam giác $CI_1I_2$ đạt giá trị lớn nhất.*
