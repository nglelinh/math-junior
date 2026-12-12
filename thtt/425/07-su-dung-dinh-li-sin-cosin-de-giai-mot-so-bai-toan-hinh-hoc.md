---
layout: thtt_article
title: "Sử dụng định lí sin, côsin để giải một số bài toán hình học"
slug: "07-su-dung-dinh-li-sin-cosin-de-giai-mot-so-bai-toan-hinh-hoc"
section: "Bạn đọc tìm tòi"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong - Nam Định)"
issue: 425
month: "11"
year: 2012
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/425/07-su-dung-dinh-li-sin-cosin-de-giai-mot-so-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/photos/header-bandoc.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kì thi Olympic Toán học Quốc tế (IMO) năm 2012 tại Argentina có bài toán sau đây.

**Bài toán 1.** *Cho tam giác $ABC$ với $\widehat{BCA} = 90^\circ$ và $D$ là chân đường cao hạ từ $C$. Cho $X$ là một điểm thuộc đoạn thẳng $CD$ ($X$ khác $C$ và $D$). Cho $K$ là điểm trên đoạn thẳng $AX$ sao cho $BK = BC$. Tương tự, $L$ là điểm nằm trên đoạn thẳng $BX$ sao cho $AL = AC$. Cho $M$ là giao điểm của $AL$ và $BK$. Chứng minh rằng $MK = ML$.*

Đây là bài toán 5 của đề thi IMO năm 2012.

**Lời giải.** Đặt $AB = c$, $AC = AL = b$, $BC = BK = a$, $\widehat{DAX} = \alpha$, $\widehat{DBX} = \beta$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-07-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 (IMO 2012)">
  <figcaption>Hình 1</figcaption>
</figure>

Từ định lí côsin cho tam giác $ALB$ ta có

$$b^2 = BL^2 + c^2 - 2c \cdot BL \cos\beta \Rightarrow BL^2 - 2c \cdot BL \cos\beta + a^2 = 0 \quad (\text{vì } c^2 = a^2 + b^2).$$

Đặt $BL = x$ ($0 < x < a$) thì

$$x^2 - 2cx\cos\beta + a^2 = 0. \tag{1}$$

$\Delta' = c^2\cos^2\beta - a^2$. Ta có $\cos\beta > \cos\widehat{ABC} = \dfrac{a}{c} \Rightarrow c\cos\beta > a \Rightarrow \Delta' > 0$.

Suy ra PT (1) có hai nghiệm phân biệt $x_1 = c\cos\beta - \sqrt{c^2\cos^2\beta - a^2}$, $x_2 = c\cos\beta + \sqrt{c^2\cos^2\beta - a^2}$. Ta có $x_1 x_2 = a^2$ và $0 < x_1 < x_2 \Rightarrow x_2 > a$ và $x_1 < a$. Do đó $BL = c\cos\beta - \sqrt{c^2\cos^2\beta - a^2}$.

Ta có $BX = \dfrac{BD}{\cos\beta} = \dfrac{a^2}{c\cos\beta}$, suy ra

$$LX = \frac{a^2}{c\cos\beta} - c\cos\beta + \sqrt{c^2\cos^2\beta - a^2} = \frac{\sqrt{c^2\cos^2\beta - a^2}}{c\cos\beta}\left(c\cos\beta - \sqrt{c^2\cos^2\beta - a^2}\right).$$

Tương tự:

$$KX = \frac{\sqrt{c^2\cos^2\alpha - b^2}\left(c\cos\alpha - \sqrt{c^2\cos^2\alpha - b^2}\right)}{c\cos\alpha}, \qquad AX = \frac{b^2}{c\cos\alpha}, \qquad AK = c\cos\alpha - \sqrt{c^2\cos^2\alpha - b^2}.$$

Áp dụng định lí Menelaus vào tam giác $BKX$ ta có $\dfrac{LX}{LB} \cdot \dfrac{MB}{MK} \cdot \dfrac{AK}{AX} = 1$, suy ra

$$\frac{MK}{MB} = \frac{\sqrt{c^2\cos^2\beta - a^2}}{\cos\beta} \cdot \frac{\left(c\cos\alpha - \sqrt{c^2\cos^2\alpha - b^2}\right)\cos\alpha}{b^2} = \frac{\cos\alpha\sqrt{c^2\cos^2\beta - a^2}}{\left(c\cos\alpha + \sqrt{c^2\cos^2\alpha - b^2}\right)\cos\beta}$$

$$\Rightarrow \frac{MK}{a} = \frac{\cos\alpha\sqrt{c^2\cos^2\beta - a^2}}{\cos\alpha\sqrt{c^2\cos^2\beta - a^2} + \cos\beta\sqrt{c^2\cos^2\alpha - b^2} + c\cos\alpha\cos\beta}$$

$$\Rightarrow MK = \frac{a\cos\alpha\sqrt{c^2\cos^2\beta - a^2}}{\cos\alpha\sqrt{c^2\cos^2\beta - a^2} + \cos\beta\sqrt{c^2\cos^2\alpha - b^2} + c\cos\alpha\cos\beta}.$$

Tương tự:

$$ML = \frac{b\cos\beta\sqrt{c^2\cos^2\alpha - b^2}}{\cos\alpha\sqrt{c^2\cos^2\beta - a^2} + \cos\beta\sqrt{c^2\cos^2\alpha - b^2} + c\cos\alpha\cos\beta}.$$

Ta chỉ cần chứng minh

$$a\cos\alpha\sqrt{c^2\cos^2\beta - a^2} = b\cos\beta\sqrt{c^2\cos^2\alpha - b^2}. \tag{2}$$

Thật vậy:

$$\begin{aligned}
(2) &\Leftrightarrow a^2\cos^2\alpha(c^2\cos^2\beta - a^2) = b^2\cos^2\beta(c^2\cos^2\alpha - b^2) \\
&\Leftrightarrow a^2c^2\cos^2\alpha\cos^2\beta - a^4\cos^2\alpha - b^2c^2\cos^2\alpha\cos^2\beta + b^4\cos^2\beta = 0 \\
&\Leftrightarrow a^4\cos^2\alpha\cos^2\beta - b^4\cos^2\alpha\cos^2\beta - a^4\cos^2\alpha + b^4\cos^2\beta = 0 \\
&\Leftrightarrow -a^4\cos^2\alpha\sin^2\beta + b^4\cos^2\beta\sin^2\alpha = 0 \\
&\Leftrightarrow a^2\cos\alpha\sin\beta = b^2\cos\beta\sin\alpha \Leftrightarrow \frac{\cot\alpha}{\cot\beta} = \frac{b^2}{a^2}.
\end{aligned}$$

Rõ ràng $\dfrac{\cot\alpha}{\cot\beta} = \dfrac{DA}{DB} = \dfrac{b^2}{a^2}$ (đpcm). $\square$

Trong kì thi IMO 2009 tại Đức có:

**Bài toán 2.** *Cho tam giác $ABC$ có $AB = AC$. Các đường phân giác của các góc $CAB$, $ABC$ cắt các cạnh $BC, CA$ lần lượt tại $D$ và $E$. Gọi $K$ là tâm đường tròn nội tiếp tam giác $ADC$. Biết rằng $\widehat{BEK} = 45^\circ$, tìm tất cả các giá trị của góc $CAB$.*

**Lời giải.** Gọi $I$ là giao điểm của $AD$ và $BE$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-07-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2 (IMO 2009)">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $AB = b$, $\widehat{BAC} = 2\alpha$ ($0^\circ < \alpha < 90^\circ$).

Ta có $\widehat{IDK} = 45^\circ$, $\widehat{ABE} = 45^\circ - \dfrac{\alpha}{2}$, $\widehat{BEA} = 135^\circ - \dfrac{3\alpha}{2}$, $\widehat{EIC} = 90^\circ - \alpha$, $\widehat{CID} = 45^\circ + \dfrac{\alpha}{2}$.

Áp dụng định lí sin vào tam giác $ABE$, ta có

$$\frac{AE}{\sin\left(45^\circ - \dfrac{\alpha}{2}\right)} = \frac{AB}{\sin\left(135^\circ - \dfrac{3\alpha}{2}\right)} \implies AE = \frac{b\sin\left(45^\circ - \dfrac{\alpha}{2}\right)}{\cos\left(45^\circ - \dfrac{3\alpha}{2}\right)}.$$

Áp dụng định lí sin vào tam giác $IEK$, ta có

$$\frac{IK}{\sin 45^\circ} = \frac{IE}{\sin(135^\circ - \alpha)} \implies IK = \frac{IE\sin 45^\circ}{\cos(45^\circ - \alpha)}.$$

Áp dụng định lí sin vào tam giác $AIE$, ta có

$$\frac{IE}{\sin\alpha} = \frac{AE}{\sin\left(45^\circ + \dfrac{\alpha}{2}\right)} \implies IE = \frac{AE\sin\alpha}{\sin\left(45^\circ + \dfrac{\alpha}{2}\right)}$$

$$\implies IK = \frac{b\sin\alpha\sin\left(45^\circ - \dfrac{\alpha}{2}\right)\sin 45^\circ}{\cos\left(45^\circ - \dfrac{3\alpha}{2}\right)\sin\left(45^\circ + \dfrac{\alpha}{2}\right)\cos(45^\circ - \alpha)}. \tag{3}$$

Ta có $ID = BD\tan\left(45^\circ - \dfrac{\alpha}{2}\right) = b\sin\alpha\tan\left(45^\circ - \dfrac{\alpha}{2}\right)$.

Áp dụng định lí sin vào tam giác $IDK$, ta có

$$\frac{IK}{\sin 45^\circ} = \frac{ID}{\sin\left(90^\circ + \dfrac{\alpha}{2}\right)} = \frac{ID}{\cos\dfrac{\alpha}{2}} \implies IK = \frac{b\sin\alpha\tan\left(45^\circ - \dfrac{\alpha}{2}\right)\sin 45^\circ}{\cos\dfrac{\alpha}{2}}. \tag{4}$$

Từ (3) và (4) suy ra

$$\frac{b\sin\alpha\sin\left(45^\circ - \dfrac{\alpha}{2}\right)\sin 45^\circ}{\cos\left(45^\circ - \dfrac{3\alpha}{2}\right)\sin\left(45^\circ + \dfrac{\alpha}{2}\right)\cos(45^\circ - \alpha)} = \frac{b\sin\alpha\tan\left(45^\circ - \dfrac{\alpha}{2}\right)\sin 45^\circ}{\cos\dfrac{\alpha}{2}}$$

$$\Leftrightarrow \cos\left(45^\circ - \frac{3\alpha}{2}\right)\cos(45^\circ - \alpha) = \cos\frac{\alpha}{2} \qquad \left(\text{vì } \sin\left(45^\circ + \frac{\alpha}{2}\right) = \cos\left(45^\circ - \frac{\alpha}{2}\right)\right)$$

$$\Leftrightarrow \cos\left(90^\circ - \frac{5\alpha}{2}\right) = \cos\frac{\alpha}{2} \Leftrightarrow \alpha = 45^\circ \text{ hoặc } \alpha = 30^\circ \Leftrightarrow \widehat{CAB} = 90^\circ \text{ hoặc } \widehat{CAB} = 60^\circ.$$

Thử lại ta thấy $\widehat{CAB} = 90^\circ$ hoặc $\widehat{CAB} = 60^\circ$ thỏa mãn điều kiện đề bài. $\square$

Trong kì thi IMO năm 2007 tại Việt Nam có:

**Bài toán 3.** *Xét năm điểm $A, B, C, D, E$ sao cho $ABCD$ là một hình bình hành và $BCED$ là một tứ giác nội tiếp. Cho $l$ là một đường thẳng đi qua $A$. Giả sử $l$ cắt miền trong của đoạn thẳng $DC$ tại $F$ và cắt đường thẳng $BC$ tại $G$. Cũng giả sử rằng $EF = EG = EC$. Chứng minh rằng $l$ là phân giác của góc $DAB$.*

**Lời giải.** Đặt $\widehat{DAF} = \beta$, $\widehat{BAF} = \alpha$, $\widehat{BDA} = \gamma$, $EG = R$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-07-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3 (IMO 2007)">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $E$ là tâm đường tròn ngoại tiếp tam giác $CFG$ và $\widehat{CGF} = \beta$ nên $CF = 2R\sin\beta$. Từ

$$\frac{CD}{\sin\gamma} = \frac{R}{\sin\left(\gamma - \dfrac{180^\circ - 2\beta}{2}\right)} = \frac{R}{\sin(\gamma + \beta - 90^\circ)} = -\frac{R}{\cos(\gamma + \beta)} \implies CD = \frac{-R\sin\gamma}{\cos(\gamma + \beta)}.$$

Vậy $DF = CD - CF = \dfrac{-R\sin\gamma}{\cos(\gamma + \beta)} - 2R\sin\beta$.

Áp dụng định lí sin vào tam giác $ADF$ ta có $\dfrac{DF}{\sin\beta} = \dfrac{AD}{\sin\alpha}$, suy ra

$$AD = \frac{\sin\alpha}{\sin\beta}\left(-R\frac{\sin\gamma}{\cos(\gamma + \beta)} - 2R\sin\beta\right) = -\frac{R\sin\alpha\sin\gamma}{\sin\beta\cos(\gamma + \beta)} - 2R\sin\alpha.$$

Áp dụng định lí sin vào tam giác $BCE$ ta có

$$\frac{BC}{\sin(\alpha + \beta + \gamma)} = \frac{-R}{\cos(\gamma + \beta)} \implies BC = -\frac{R\sin(\alpha + \beta + \gamma)}{\cos(\gamma + \beta)}.$$

Mặt khác, vì $BC = AD$ nên

$$\begin{aligned}
\frac{\sin(\alpha + \beta + \gamma)}{\cos(\gamma + \beta)} &= \frac{\sin\alpha\sin\gamma}{\sin\beta\cos(\gamma + \beta)} + 2\sin\alpha \\
&\Leftrightarrow \sin(\alpha + \beta + \gamma)\sin\beta = \sin\alpha\sin\gamma + 2\sin\alpha\sin\beta\cos(\gamma + \beta) \\
&\Leftrightarrow \sin\beta\sin(\alpha - \beta - \gamma) + \sin\alpha\sin\gamma = 0 \\
&\Leftrightarrow \frac{1}{2}\bigl(\cos(\alpha - 2\beta - \gamma) - \cos(\alpha - \gamma)\bigr) + \frac{1}{2}\bigl(\cos(\alpha - \gamma) - \cos(\alpha + \gamma)\bigr) = 0 \\
&\Leftrightarrow \cos(\alpha - 2\beta - \gamma) = \cos(\alpha + \gamma).
\end{aligned}$$

Từ đây dễ thấy $\alpha = \beta$, suy ra điều cần chứng minh. $\square$

## Bài tập

1. Cho tam giác $ABC$. Về phía ngoài của tam giác $ABC$ ta dựng các tam giác $BCP, CAQ, ABR$ sao cho $\widehat{PBC} = \widehat{CAQ} = 45^\circ$, $\widehat{BCP} = \widehat{QCA} = 30^\circ$, $\widehat{ABR} = \widehat{BAR} = 15^\circ$. Chứng minh rằng $\widehat{QRP} = 90^\circ$ và $QR = RP$. *(IMO 1975)*

2. Cho tam giác $ABC$ và điểm $P$ nằm trong tam giác. Chứng minh rằng có ít nhất một trong các góc $PAB, PBC, PCA$ nhỏ hơn hoặc bằng $30^\circ$. *(IMO 1991)*

3. Trong tam giác $ABC$ có điểm $P$ sao cho $\widehat{APB} - \widehat{ACB} = \widehat{APC} - \widehat{ABC}$. Gọi $D, E$ lần lượt là tâm các đường tròn nội tiếp các tam giác $APB, APC$. Chứng minh rằng các đường thẳng $AP, BD, CE$ đồng quy. *(IMO 1996)*

4. Cho tam giác $ABC$ có ba góc nhọn. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Gọi $P$ là chân đường vuông góc kẻ từ $A$ đến $BC$. Biết rằng $\widehat{BCA} \ge \widehat{ABC} + 30^\circ$. Chứng minh rằng $\widehat{CAB} + \widehat{COP} < 90^\circ$. *(IMO 2001)*

5. Cho tam giác $ABC$. Đường phân giác của góc $BAC$ cắt cạnh $BC$ tại $P$. Đường phân giác của góc $ABC$ cắt cạnh $AC$ tại $Q$. Biết rằng $\widehat{BAC} = 60^\circ$ và $AB + BP = AQ + QB$. Tính số đo các góc của tam giác $ABC$. *(IMO 2001)*
