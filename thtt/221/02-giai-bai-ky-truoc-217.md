---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/217 – Bài T10/217 và L1/217 – L2/217)"
slug: "02-giai-bai-ky-truoc-217"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 221
month: "11"
year: 1995
magazine_pages: "2–7"
pages: "2–7"
lang: vi
permalink: /thtt/221/02-giai-bai-ky-truoc-217/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu đề chuyên mục Giải bài kì trước">
</figure>

## Bài T1/217

**Đề bài.** Cho $p$ là một số nguyên tố lẻ. Tìm $x, y$ nguyên thỏa mãn:

$$x^p + y^p = p\bigl((p - 1)!\bigr)^p.$$

**Lời giải** *(của các bạn Đỗ Minh Châu 9T, Đông Anh, Hà Nội; Nguyễn Tiến Hòa 7T, Bỉm Sơn, Thanh Hóa; Trần Tấn Đạt 8A, Chu Văn An, Hà Nội)*

Giả sử tồn tại $x, y$ thỏa mãn bài toán. Theo định lí nhỏ Fécma:

$$x + y \equiv x^p + y^p \pmod{p}.$$

Suy ra $x + y \equiv 0 \pmod{p} \Rightarrow x \equiv -y \pmod{p}$.

Vì $p$ lẻ, do đó:

$$\begin{aligned}
x^p + y^p &= (x + y)\bigl(x^{p-1} - x^{p-2}y + \dots - xy^{p-2} + y^{p-1}\bigr) \\
&\equiv (x + y)\bigl(y^{p-1} + y^{p-1} + \dots + y^{p-1}\bigr) = (x + y)\,p y^{p-1} \equiv 0 \pmod{p^2}.
\end{aligned}$$

Suy ra $p\bigl((p-1)!\bigr)^p \mathrel{\vdots} p^2$. Song điều này không xảy ra vì $(p - 1)! \not\mathrel{\vdots} p$.

Vậy không tìm được $x, y$ nguyên thỏa mãn hệ thức.

**Nhận xét.** Các bạn tham gia giải bài này đều làm đúng; một số bạn dùng khai triển nhị thức Niutơn để chứng minh $x^p + y^p \mathrel{\vdots} p^2$. Tòa soạn biểu dương nhiều bạn có lời giải tốt đến từ Quảng Ngãi, Nghệ An, Thanh Hóa, Vĩnh Phú và Hà Nội.

*— ĐẶNG HÙNG THẮNG*

---

## Bài T2/217

**Đề bài.** Tìm nghiệm nguyên của phương trình:

$$3(x^2 + xy + y^2) = x + 8y.$$

**Lời giải** *(dựa theo Lê Hoàng Dương – 9T, NK Bỉm Sơn, Thanh Hóa)*

Nhân hai vế của phương trình đã cho với $2$ rồi chuyển vế, được:

$$6x^2 + 6xy + 6y^2 - 2x - 16y = 0$$

$$\Leftrightarrow x^2 + y^2 + 2xy - 2x - 2y + 1 + 2(x^2 + 2xy + y^2) + 2\left(y^2 - 7y + \frac{49}{4}\right) + 3x^2 + y^2 - \frac{51}{2} = 0$$

$$\Leftrightarrow (x + y - 1)^2 + 2(x + y)^2 + 2\left(y - \frac{7}{2}\right)^2 + 3x^2 + y^2 = \frac{51}{2}.$$

Do các số hạng ở vế trái đều không âm nên:

$$3x^2 \le \frac{51}{2} \quad \text{hay} \quad x^2 \le \frac{51}{6}.$$

Vậy $x \in [-2;\, 2]$. Thay các giá trị nguyên có thể được của $x$ vào phương trình đã cho, ta có các nghiệm $(x, y)$ là $(0, 0)$ và $(1, 1)$.

**Nhận xét.** Tòa soạn ghi nhận các lời giải tốt từ Thanh Hóa, Hà Nội, Quảng Ngãi, Thừa Thiên – Huế và Hà Bắc.

*— ĐẶNG VIỄN*

---

## Bài T3/217

**Đề bài.** Chứng minh rằng:

$$1 + \frac{1}{\sqrt[3]{2}} + \frac{1}{\sqrt[3]{3}} + \dots + \frac{1}{\sqrt[3]{999}} > 147.$$

**Lời giải** *(của Nguyễn Sỹ Phong, 9A, Chuyên ngữ, ĐHSPNN Hà Nội)*

Với $n \in \mathbb{N}^+$ ta có bất đẳng thức Côsi:

$$3n + 2 = n + (n + 1) + (n + 1) > 3\sqrt[3]{n(n + 1)^2}.$$

Từ đó ta có $2 > 3\left(\sqrt[3]{n(n + 1)^2} - \sqrt[3]{n^3}\right)$ hay:

$$\frac{1}{\sqrt[3]{n}} > \frac{3}{2}\left(\sqrt[3]{(n + 1)^2} - \sqrt[3]{n^2}\right). \tag{1}$$

Lần lượt thay $n = 1, 2, 3, \dots, 999$ vào bất đẳng thức (1) rồi cộng vế với vế của $999$ bất đẳng thức này, ta được:

$$\sum_{n=1}^{999} \frac{1}{\sqrt[3]{n}} > \frac{3}{2}\left(\sqrt[3]{2^2} - \sqrt[3]{1} + \sqrt[3]{3^2} - \sqrt[3]{2^2} + \dots + \sqrt[3]{1000^2} - \sqrt[3]{999^2}\right).$$

Ước lược vế phải ta đi đến:

$$\sum_{n=1}^{999} \frac{1}{\sqrt[3]{n}} > \frac{3}{2}\left(\sqrt[3]{1000^2} - \sqrt[3]{1^2}\right) = \frac{3}{2}\cdot 99 = 148{,}5 > 147 \quad \text{(đpcm)}.$$

**Nhận xét.** Nhiều bạn ở Vĩnh Phú, Hà Nội, Hải Phòng, Ninh Bình, Thanh Hóa và Nghệ An có lời giải tốt; trong đó một số bạn đã phát biểu và chứng minh đúng bài toán tổng quát:

$$1 + \frac{1}{\sqrt[3]{2}} + \dots + \frac{1}{\sqrt[3]{n}} > \frac{3}{2}\left(\sqrt[3]{(n + 1)^2} - 1\right).$$

Đặc biệt, bạn Đỗ Quỳnh Khanh (9A, Chu Văn An, Hà Nội) đã chứng minh được bất đẳng thức tổng quát:

$$1 + \frac{1}{\sqrt[k]{2}} + \frac{1}{\sqrt[k]{3}} + \dots + \frac{1}{\sqrt[k]{n}} > \frac{k}{k - 1}\left(\sqrt[k]{(n + 1)^{k-1}} - 1\right).$$

*— TỔ NGUYÊN*

---

## Bài T4/217

**Đề bài.** Cho tam giác đều $ABC$ và một đường thẳng $d$. Gọi $A', B', C'$ là chân đường vuông góc lần lượt hạ từ $A, B, C$ xuống $d$. Chứng minh rằng giá trị của biểu thức $A'B'^2 + B'C'^2 + C'A'^2$ không phụ thuộc vào vị trí của đường thẳng $d$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-07-t4-217.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/217">
  <figcaption>Bài T4/217: Chiếu tam giác đều $ABC$ xuống đường thẳng $d$</figcaption>
</figure>

**Lời giải.**

- Xét hình vẽ có đường thẳng $d$ không cắt cạnh của $\triangle ABC$. Gọi giao của $AA'$ với $BC$ là $E$. Kẻ $BI \perp AA'$, $CJ \perp AA'$. Kéo dài $CJ$ cắt $BB'$ tại $K$. Kẻ $AH \perp BC$. Gọi $a$ là cạnh của tam giác đều $ABC$.

Ta có $\triangle BIE \sim \triangle AHE$, suy ra $BI = \dfrac{AH \cdot BE}{AE}$. Tương tự, $CK = \dfrac{BC \cdot AH}{AE}$ và $CJ = \dfrac{CE \cdot AH}{AE}$, nên:

$$A'B'^2 + B'C'^2 + C'A'^2 = BI^2 + CK^2 + CJ^2 = \frac{AH^2}{AE^2}\bigl(BE^2 + BC^2 + CE^2\bigr). \tag{1}$$

Mà:

$$\begin{aligned}
BE^2 + BC^2 + CE^2 &= (BH + HE)^2 + BC^2 + (BH - HE)^2 \\
&= 2(BH^2 + HE^2) + BC^2 \\
&= 2(BH^2 + AE^2 - AH^2) + BC^2 \\
&= 2\cdot \frac{a^2}{4} + 2AE^2 - 2\left(\frac{a\sqrt{3}}{2}\right)^2 + a^2 = 2AE^2. \tag{2}
\end{aligned}$$

Từ (2) và (1) ta có:

$$A'B'^2 + B'C'^2 + C'A'^2 = 2\left(\frac{a\sqrt{3}}{2}\right)^2 = \frac{3a^2}{2},$$

suy ra điều phải chứng minh.

- Trường hợp $d$ cắt cạnh $\triangle ABC$ xét tương tự.

**Nhận xét.**
1. Nhiều bạn giải bài này phải dùng đến lượng giác. Bạn Đào Phương Bắc đã giải bài này không cần dùng căn thức và lượng giác.
2. Tòa soạn tuyên dương nhiều bạn giải tốt từ Vĩnh Phú, Hải Hưng, Hải Phòng, Hà Nội, Nam Hà, Thanh Hóa, Nghệ An, Quảng Ngãi và Vĩnh Long.

*— VŨ KIM THỦY*

---

## Bài T5/217

**Đề bài.** Cho tam giác $ABC$ với các đường trung tuyến $AA_1, BB_1, CC_1$. Đường phân giác trong của góc $\widehat{AC_1C}$ cắt $AA_1$ và $AC$ tại $P$ và $Q$. Đường phân giác trong của góc $\widehat{BC_1C}$ cắt $BB_1$ và $BC$ tại $M$ và $N$. Chứng minh rằng nếu $AP = AQ$ thì ta có $BM = BN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-08-t5-217.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/217">
  <figcaption>Bài T5/217: Trung tuyến và phân giác các góc $\widehat{AC_1C}$, $\widehat{BC_1C}$</figcaption>
</figure>

**Lời giải** *(dựa theo Trần Long Trọng – 7 toán, NK Bỉm Sơn, Thanh Hóa)*

Từ giả thiết $AP = AQ$, ta có $\triangle APQ$ cân đỉnh $A$ hay $\widehat{APQ} = \widehat{AQP}$, nên $\widehat{P}_1 = 180^\circ - \widehat{APQ} = 180^\circ - \widehat{AQP} = \widehat{Q}_1$. Hơn nữa $\widehat{C}_{1a} = \widehat{C}_{1b}$ nên $\triangle APC_1 \sim \triangle CQC_1$, và ta có:

$$\frac{C_1P}{C_1Q} = \frac{AC_1}{C_1C}. \tag{1}$$

Từ các đường phân giác trong $C_1Q, C_1N$ ta lại có:

$$\frac{AQ}{QC} = \frac{AC_1}{C_1C} = \frac{BC_1}{C_1C} = \frac{BN}{NC},$$

nên $QN \parallel AB$. Tương tự, ta cũng có $PM \parallel AB$ và suy ra:

$$\frac{C_1P}{C_1Q} = \frac{C_1M}{C_1N}. \tag{2}$$

Kết hợp (2) với (1), ta có:

$$\frac{C_1M}{C_1N} = \frac{AC_1}{C_1C} = \frac{C_1B}{C_1C}.$$

Hơn nữa, $\widehat{C}_{1c} = \widehat{C}_{1d}$ nên $\triangle BC_1M \sim \triangle CC_1N$, suy ra $\widehat{M}_1 = \widehat{N}_1$. Mà các góc đáy của $\triangle BMN$ tương ứng bù với $\widehat{M}_1, \widehat{N}_1$ nên bằng nhau, hay $\triangle BMN$ cân tại $B$. Vậy $BM = BN$.

**Nhận xét.** Có 103 bài giải gửi về và đều giải đúng; tòa soạn biểu dương các lời giải tốt từ Thanh Hóa, Quảng Ngãi, Nghệ An, Đắk Lắk và Hà Nội.

*— ĐẶNG VIỄN*

---

## Bài T6/217

**Đề bài.** Chứng minh rằng nếu $x, y, z$ là các số thực đôi một khác nhau thì:

$$\frac{|x - y|}{\sqrt{1 + x^2}\sqrt{1 + y^2}} + \frac{|y - z|}{\sqrt{1 + y^2}\sqrt{1 + z^2}} > \frac{|x - z|}{\sqrt{1 + x^2}\sqrt{1 + z^2}}.$$

**Lời giải.**

*Cách 1* *(của bạn Nguyễn Ngọc Hà, 11A Mê Linh – Vĩnh Phú; Đinh Trung Hàng, 11M Marie Curie, Hà Nội)*

Bất đẳng thức tương đương với:

$$\sqrt{(x - y)^2(1 + z^2)} + \sqrt{(y - z)^2(1 + x^2)} > \sqrt{(x - z)^2(1 + y^2)}$$

$$\Leftrightarrow \sqrt{(x - y)^2 + (xz - yz)^2} + \sqrt{(y - z)^2 + (xy - xz)^2} > \sqrt{(x - z)^2 + (xy - yz)^2}. \tag{1}$$

Trên mặt phẳng tọa độ Đề-các ta lấy các điểm $A(x, yz)$, $B(y, xz)$ và $C(z, xy)$. Ba điểm này không nằm trên một đường thẳng vì nếu $A, B, C$ thẳng hàng thì $\overrightarrow{AB} = k\overrightarrow{BC} \Rightarrow (x - y,\, yz - xz) = k(y - z,\, xz - yz) \Leftrightarrow \dfrac{x - y}{y - z} = \dfrac{z(y - x)}{z(x - y)} \Rightarrow x = z$, vô lí. Vậy $AB + BC > AC \Leftrightarrow (1)$.

*Cách 2* *(của các bạn Nguyễn Tiến Hòa, 7T Bỉm Sơn; Cao Thế Anh, 10CT Quốc học Huế; Ngô Đức Duy, 12CT Hải Phòng; Phan Linh, 9A Chuyên Ngữ ĐHSP Hà Nội)*

Đặt $x = \tan\alpha$, $y = \tan\beta$, $z = \tan\gamma$ với $\alpha, \beta, \gamma \in \left(-\dfrac{\pi}{2},\, \dfrac{\pi}{2}\right)$. Khi đó ta thấy cần chứng minh:

$$\frac{|\tan\alpha - \tan\beta|}{\sqrt{1 + \tan^2\alpha}\sqrt{1 + \tan^2\beta}} + \frac{|\tan\beta - \tan\gamma|}{\sqrt{1 + \tan^2\beta}\sqrt{1 + \tan^2\gamma}} > \frac{|\tan\alpha - \tan\gamma|}{\sqrt{1 + \tan^2\alpha}\sqrt{1 + \tan^2\gamma}}$$

$$\Leftrightarrow |\sin(\alpha - \beta)| + |\sin(\beta - \gamma)| > |\sin(\alpha - \gamma)|.$$

Thật vậy:

$$\begin{aligned}
|\sin(\alpha - \beta)| + |\sin(\beta - \gamma)| &> |\sin(\alpha - \beta)\cos(\beta - \gamma)| + |\sin(\beta - \gamma)\cos(\alpha - \beta)| \\
&\ge |\sin(\alpha - \beta)\cos(\beta - \gamma) + \sin(\beta - \gamma)\cos(\alpha - \beta)| \\
&= |\sin(\alpha - \gamma)| \quad \text{(đpcm)}.
\end{aligned}$$

**Nhận xét.** Bài này được rất đông các bạn tham gia giải, nhiều bạn giải bằng hai cách. Bất đẳng thức (1) trong cách 1 cũng có thể chứng minh bằng cách sử dụng bất đẳng thức Bunhiacôpski: $\sqrt{(a + c)^2 + (b + d)^2} \le \sqrt{a^2 + b^2} + \sqrt{c^2 + d^2}$.

*— ĐẶNG HÙNG THẮNG*

---

## Bài T7/217

**Đề bài.** Cho dãy số $\{x_n\}$ được xác định bởi $x_1 = 1$, $x_{n+1} = \dfrac{x_n^2}{1994} + x_n$ với mọi $n \ge 1$. Tìm:

$$\lim_{n \to \infty} \left(\frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_n}{x_{n+1}}\right).$$

**Lời giải.** Từ hệ thức xác định dãy $\{x_n\}$ ta có:

$$x_{k+1} - x_k = \frac{x_k^2}{1994} \quad \forall k \ge 1 \Leftrightarrow \frac{x_k}{x_{k+1}} = 1994\left(\frac{1}{x_k} - \frac{1}{x_{k+1}}\right) \quad \forall k \ge 1.$$

Suy ra:

$$\frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_n}{x_{n+1}} = 1994\left(\frac{1}{x_1} - \frac{1}{x_{n+1}}\right) = 1994\left(1 - \frac{1}{x_{n+1}}\right). \tag{1}$$

Mặt khác, cũng từ hệ thức xác định dãy $\{x_n\}$ dễ thấy $1 = x_1 < x_2 < \dots < x_n < x_{n+1} < \dots$. Giả sử dãy $\{x_n\}$ bị chặn trên. Khi đó, dãy $\{x_n\}$ là dãy hội tụ. Đặt $\lim_{n \to \infty} x_n = a$, ta có $a \ge 1$ và:

$$a = \frac{a^2}{1994} + a \Leftrightarrow a = 0.$$

Mâu thuẫn vừa nhận được cho thấy dãy tăng $\{x_n\}$ không bị chặn trên, và do đó $\lim_{n \to \infty} x_n = +\infty$. Suy ra:

$$\lim_{n \to \infty} \frac{1}{x_n} = 0. \tag{2}$$

Từ (1) và (2) suy ra tồn tại giới hạn và:

$$\lim_{n \to \infty} \left(\frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_n}{x_{n+1}}\right) = 1994.$$

**Nhận xét.**
1. Hầu hết các bạn gửi lời giải đều giải theo cách trên; tuy nhiên không ít bạn đã vội kết luận $\lim_{n\to\infty} x_n = +\infty$ khi mới chỉ chứng minh được dãy $\{x_n\}$ là dãy tăng.
2. Nhiều học sinh từ Hải Phòng, Hà Nội, Hòa Bình, Hà Tây, Thanh Hóa, Nghệ An, Quảng Bình, Huế, Phú Yên, TP Hồ Chí Minh, Bà Rịa – Vũng Tàu, Đắk Lắk và Minh Hải có lời giải tốt.
3. Bạn Lương Tuấn Anh (12A ĐHTH Hà Nội) đã đề xuất và giải đúng bài toán tổng quát: «Cho hai số thực $a, b$ thỏa mãn $ab > 0$. Cho dãy $\{x_n\}$ xác định bởi $x_1 = a$, $x_{n+1} = \dfrac{x_n^2}{b} + x_n$ ($\forall n \ge 1$). Tìm $\lim_{n\to\infty} \sum_{i=1}^n \dfrac{x_i}{x_{i+1}}$.»

*— NGUYỄN KHẮC MINH*

---

## Bài T8/217

**Đề bài.** Tìm tất cả các đa thức $P(x)$ thỏa mãn điều kiện:

$$P(x)P(y) = P^2\left(\frac{x + y}{2}\right) - P^2\left(\frac{x - y}{2}\right), \quad \forall x, y \in \mathbb{R}. \tag{*}$$

**Lời giải** *(Nguyễn Tuấn Dũng, Lê Quý Đôn, Đà Nẵng; Vũ Duy Tuấn, Hương Sơn, Lạng Giang, Hà Bắc)*

Nhận xét rằng $P(x) \equiv 0$ thỏa mãn điều kiện của bài toán.

Xét trường hợp $P(x) \not\equiv 0$. Thay $x = 0, y = 0$ vào $(*)$ ta được $P(0) = 0$. Với $y = 3x$ thì từ $(*)$ thu được:

$$P(x)P(3x) = P^2(2x) - P^2(-x) \quad \text{hay} \quad P(x)P(3x) + P^2(-x) = P^2(2x), \quad \forall x \in \mathbb{R}. \tag{**}$$

$P(x) = c$ ($\forall x$, $c \neq 0$) không thỏa mãn $(**)$.

Xét trường hợp $\deg P(x) = n \ge 1$. Gọi hệ số cao nhất của $P(x)$ là $a_0$ ($a_0 \neq 0$), thì từ $(**)$ ta có:

$$a_0 \cdot (3^n a_0) + a_0^2 = (2^n a_0)^2 \Leftrightarrow 3^n + 1 = 4^n \Leftrightarrow n = 1.$$

Vậy $P(x) = a_0 x$ ($a_0 \in \mathbb{R}, a_0 \neq 0$). Nhận xét rằng đa thức bậc nhất này thỏa mãn điều kiện $(*)$.

**Kết luận:** $P(x) = ax$, với $a \in \mathbb{R}$.

**Nhận xét.** Tòa soạn ghi nhận các lời giải tốt từ Hà Nội, Hà Bắc, Nghệ An, Thái Bình, Đà Nẵng, Quảng Ngãi, Hải Phòng, Thanh Hóa, Huế, Vĩnh Phú và Hà Tây.

*— NGUYỄN VĂN MẬU*

---

## Bài T9/217

**Đề bài.** Cho tam giác $ABC$ có $\tan\dfrac{A}{4}, \tan\dfrac{B}{4}$ là nghiệm của $x^2 + a_1 x + b_1 = 0$; $\tan\dfrac{B}{4}, \tan\dfrac{C}{4}$ là nghiệm của $x^2 + a_2 x + b_2 = 0$; và $\tan\dfrac{C}{4}, \tan\dfrac{A}{4}$ là nghiệm của $x^2 + a_3 x + b_3 = 0$. Chứng minh rằng tam giác $ABC$ đều nếu:

$$(1 - a_1 + b_1)(1 - a_2 + b_2)(1 - a_3 + b_3) = 5616 - 3240\sqrt{3}.$$

**Lời giải.** Theo giả thiết, ta có:

$$\begin{aligned}
x^2 + a_1 x + b_1 &= \left(x - \tan\frac{A}{4}\right)\left(x - \tan\frac{B}{4}\right), \\
x^2 + a_2 x + b_2 &= \left(x - \tan\frac{B}{4}\right)\left(x - \tan\frac{C}{4}\right), \\
x^2 + a_3 x + b_3 &= \left(x - \tan\frac{C}{4}\right)\left(x - \tan\frac{A}{4}\right).
\end{aligned} \tag{1}$$

Cho $x = -1$, ta được:

$$\begin{aligned}
(1 - a_1 + b_1)(1 - a_2 + b_2)(1 - a_3 + b_3) &= \left(1 + \tan\frac{A}{4}\right)^2\left(1 + \tan\frac{B}{4}\right)^2\left(1 + \tan\frac{C}{4}\right)^2 \\
&= \left[2\left(1 + \tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4}\right)\right]^2. \tag{2}
\end{aligned}$$

*(Suy từ $\tan\dfrac{A}{4} = \tan\left(\dfrac{\pi}{4} - \dfrac{B + C}{4}\right) = \dfrac{1 - \tan\frac{B}{4}\tan\frac{C}{4} - \tan\frac{B}{4} - \tan\frac{C}{4}}{1 - \tan\frac{B}{4}\tan\frac{C}{4} + \tan\frac{B}{4} + \tan\frac{C}{4}}$).*

Từ đó:

$$\tan\frac{A}{4} + \tan\frac{B}{4} + \tan\frac{C}{4} + \tan\frac{A}{4}\tan\frac{B}{4} + \tan\frac{B}{4}\tan\frac{C}{4} + \tan\frac{C}{4}\tan\frac{A}{4} = 1 + \tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4}. \tag{3}$$

Áp dụng bất đẳng thức Côsi đối với ba số, ta được:

$$1 + \tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4} \ge 3\sqrt[3]{\tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4}} + 3\sqrt[3]{\left(\tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4}\right)^2}.$$

Đặt $x^3 = \tan\dfrac{A}{4}\tan\dfrac{B}{4}\tan\dfrac{C}{4}$ thì $0 < x < 1$ và ta được:

$$1 + x^3 \ge 3x + 3x^2 \Rightarrow x^2 - 4x + 1 \ge 0.$$

Các nghiệm của bất phương trình này là $x \le 2 - \sqrt{3}$ và $x \ge 2 + \sqrt{3}$. Vì $0 < x < 1$ nên $x \le 2 - \sqrt{3}$. Dấu bằng xảy ra khi và chỉ khi $\tan\dfrac{A}{4} = \tan\dfrac{B}{4} = \tan\dfrac{C}{4} = 2 - \sqrt{3}$.

Vậy:

$$(1 - a_1 + b_1)(1 - a_2 + b_2)(1 - a_3 + b_3) \le (54 - 30\sqrt{3})^2 = 5616 - 3240\sqrt{3}.$$

Dấu bằng xảy ra khi và chỉ khi tam giác $ABC$ đều.

**Nhận xét.**
1. Bài toán chỉ đòi hỏi vận dụng định lí Vi-ét (hoặc phân tích tam thức bậc hai) và bất đẳng thức Côsi cho ba số.
2. Bạn Nguyễn Minh Tuấn (12A$_1$ PTTH Chu Văn An, Hà Nội) có lời giải rất gọn. Đặc biệt, bạn Đào Duy An (PTTH Lê Quý Đôn, Quảng Nam – Đà Nẵng) đã đề xuất và giải đúng bài toán tổng quát khi thay $\tan\frac{A}{4}, \tan\frac{B}{4}, \tan\frac{C}{4}$ bởi $\tan\frac{A}{2^n}, \tan\frac{B}{2^n}, \tan\frac{C}{2^n}$ ($n \ge 2$): tam giác $ABC$ đều khi và chỉ khi $(1 - a_1 + b_1)(1 - a_2 + b_2)(1 - a_3 + b_3) = \left(1 + \tan\dfrac{\pi}{3\cdot 2^n}\right)^6$.

*— NGUYỄN ĐĂNG PHÁT*

---

## Bài T10/217

**Đề bài.** Tứ diện $ABCD$ có độ dài các đường cao là $h_i$ ($i = 1, 2, 3, 4$). Các mặt phân giác của các nhị diện (của tứ diện) cắt các cạnh đối tương ứng ở các điểm $E_i$ ($i = 1, 2, 3, 4, 5, 6$). Gọi $x_i$ là khoảng cách từ $E_i$ đến hai mặt bên không chứa $E_i$. Chứng minh:

$$\frac{384}{\left(\displaystyle\sum_{i=1}^4 h_i\right)^2} \le \sum_{i=1}^6 \frac{1}{x_i^2} \le 6\left(\sum_{i=1}^4 \frac{1}{h_i^2}\right). \tag{*}$$

Khi nào xảy ra các dấu đẳng thức?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-09-t10-217.svg' | relative_url }}" alt="Hình vẽ giải Bài T10/217">
  <figcaption>Bài T10/217: Tứ diện $ABCD$ với các đường cao và khoảng cách $x_1$ từ $E_1$</figcaption>
</figure>

**Lời giải.** Gọi $h_1, h_2, h_3, h_4$ là độ dài các đường cao của tứ diện lần lượt hạ từ các đỉnh $A, B, C, D$; $S_i$ là diện tích của mặt ứng với đường cao $h_i$ ($i = 1, 2, 3, 4$). Giả sử $E_1, E_2, E_3, E_4, E_5, E_6$ lần lượt thuộc các cạnh $AB, AC, AD, BC, BD, CD$ và $V$ là thể tích tứ diện. Ta có các hệ thức:

$$3V = (S_1 + S_2)x_1 = (S_1 + S_3)x_2 = (S_1 + S_4)x_3 = (S_2 + S_3)x_4 = (S_2 + S_4)x_5 = (S_3 + S_4)x_6 = S_i h_i \quad (i = 1, 2, 3, 4). \tag{**}$$

Từ đó ta được:

$$\frac{1}{x_1} = \frac{1}{h_1} + \frac{1}{h_2} \tag{1}$$

và 5 hệ thức tương tự. Suy ra:

$$\frac{1}{x_1^2} = \left(\frac{1}{h_1} + \frac{1}{h_2}\right)^2 \le 2\left(\frac{1}{h_1^2} + \frac{1}{h_2^2}\right)$$

và 5 hệ thức tương tự. Cộng vế với vế ta thu được:

$$\sum_{i=1}^6 \frac{1}{x_i^2} \le 6\left(\sum_{i=1}^4 \frac{1}{h_i^2}\right). \tag{2}$$

Mặt khác, ta có:

$$\frac{1}{x_1^2} + \frac{1}{x_6^2} = \left(\frac{1}{h_1} + \frac{1}{h_2}\right)^2 + \left(\frac{1}{h_3} + \frac{1}{h_4}\right)^2 \ge \frac{1}{2}\left(\sum_{i=1}^4 \frac{1}{h_i}\right)^2 \ge \frac{1}{2}\left(\frac{16}{\sum_{i=1}^4 h_i}\right)^2 = \frac{128}{\left(\sum_{i=1}^4 h_i\right)^2},$$

và hai hệ thức tương tự. Cộng vế đối vế ba hệ thức này, ta thu được:

$$\sum_{i=1}^6 \frac{1}{x_i^2} \ge 3\cdot \frac{128}{\left(\sum_{i=1}^4 h_i\right)^2} = \frac{384}{\left(\sum_{i=1}^4 h_i\right)^2}. \tag{3}$$

Từ (2) và (3) ta được bất đẳng thức kép $(*)$ cần chứng minh. Dấu đẳng thức trong $(*)$ xảy ra khi và chỉ khi $h_1 = h_2 = h_3 = h_4 \Leftrightarrow S_1 = S_2 = S_3 = S_4 \Leftrightarrow$ tứ diện là **tứ diện gần đều**.

**Nhận xét.**
1. Có thể thiết lập trực tiếp hệ thức (1) mà không cần phương pháp thể tích nhờ định lí Ta-lét: $\dfrac{E_1A_1}{AA'} + \dfrac{E_1B_1}{BB'} = \dfrac{E_1B}{AB} + \dfrac{AE_1}{AB} = 1 \Rightarrow \dfrac{x_1}{h_1} + \dfrac{x_1}{h_2} = 1 \Rightarrow \dfrac{1}{h_1} + \dfrac{1}{h_2} = \dfrac{1}{x_1}$.
2. Một số bạn quên xét điều kiện dấu bằng, hoặc nhầm lẫn tứ diện có các đường cao bằng nhau là tứ diện đều thay vì tứ diện gần đều.

*— NGUYỄN ĐĂNG PHÁT*

---

## Bài L1/217

**Đề bài.** Hai quả cầu, khối lượng $m_1$ và $m_2$, được nối với nhau bằng một lò xo có chiều dài tự nhiên là $l$ và độ cứng là $k$. Hệ vật được đặt trên một mặt bàn nằm ngang và nhẵn. Người ta kéo dãn lò xo bằng cách kéo hai quả cầu ra xa nhau, sau đó thả đồng thời hai quả cầu. Hãy xác định tần số dao động của hệ.

**Hướng dẫn giải.** Gọi độ dãn của lò xo là $x$, xét lực tác dụng lên mỗi quả cầu và áp dụng định luật II Niutơn, rút ra được phương trình (vi phân) của dao động; từ đó suy ra:

$$\omega_1 = \omega_2 = \sqrt{\frac{k(m_1 + m_2)}{m_1 m_2}}.$$

**Nhận xét.** Các em có lời giải gọn và đúng: Nguyễn Quang Trường (11CL, Phan Bội Châu, Nghệ An), Phạm Quang Hưng và Nguyễn Hồng Minh (PTTH chuyên Hùng Vương, Vĩnh Phú).

*— OK*

---

## Bài L2/217

**Đề bài.** Cho sơ đồ mạch điện như hình vẽ. Các điện trở mạch ngoài đều bằng $R_0$, điện trở của các ampe kế không đáng kể. Biết rằng ampe kế $A_1$ chỉ $0{,}5\text{ A}$.

1. Xác định số chỉ của ampe kế $A_2$ và $A$.
2. Nguồn có điện trở trong $r = \dfrac{R_0}{2}$. Tính hiệu suất của nguồn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-10-l2-217.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/217">
  <figcaption>Sơ đồ mạch điện Bài L2/217</figcaption>
</figure>

**Hướng dẫn giải.** Vẽ lại mạch điện, áp dụng định luật Ôm để tìm các dòng điện chạy qua các điện trở và qua các ampe kế. Kết quả tìm được:

$$I_A = 2\text{ A}; \quad I_{A_2} = 1{,}5\text{ A}; \quad H = 75\%.$$

**Nhận xét.** Tòa soạn ghi nhận các lời giải tốt từ Cần Thơ, Đà Nẵng, Vĩnh Phú, Hòa Bình, Nghệ An, Quảng Bình, Kon Tum và Quảng Ngãi.

*— MT*
