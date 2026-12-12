---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 449)"
slug: "10-giai-bai-ky-truoc-449"
section: "Giải bài kì trước"
author: "THTT"
issue: 453
month: "03"
year: 2015
magazine_pages: "17–25"
pages: "17–25"
lang: vi
permalink: /thtt/453/10-giai-bai-ky-truoc-449/
---

## Bài T1/449 (Lớp 6)

*Cho năm số nguyên phân biệt sao cho tổng của ba số bất kì trong chúng lớn hơn tổng của hai số còn lại. Tìm giá trị nhỏ nhất của tích năm số nguyên đó.*

**Lời giải.** Gọi năm số nguyên cần tìm là $a, b, c, d, e$ với $a < b < c < d < e$ thì $e - c \ge 2$; $d - b \ge 2$. Theo giả thiết có $a + b + c > d + e$. Nếu điều kiện này thỏa mãn thì tổng của ba số bất kì trong chúng đều không nhỏ hơn $a + b + c$, còn tổng của hai số bất kì trong chúng đều không lớn hơn $d + e$, do đó tổng của ba số bất kì trong chúng lớn hơn tổng của hai số còn lại. Từ điều kiện trên có $a > d - b + e - c \ge 2 + 2 = 4$, hay $a \ge 5$. Từ đó $b \ge 6, c \ge 7, d \ge 8, e \ge 9$ nên tích $abcde \ge 5 \cdot 6 \cdot 7 \cdot 8 \cdot 9$. Vậy giá trị nhỏ nhất của tích năm số nguyên đó bằng $5 \cdot 6 \cdot 7 \cdot 8 \cdot 9 = 15120$. $\square$

*Nhận xét:* Nhiều bạn cho kết quả đúng nhưng lập luận không chặt chẽ. *(Việt Hải)*

## Bài T2/449

*Cho tam giác $ABC$ với $AB > AC, AB > BC$. Trên cạnh $AB$ của tam giác $ABC$ lấy các điểm $D$ và $E$ sao cho $BC = BD$ và $AC = AE$. Qua $D$ và $E$ kẻ $DK$ song song với $BC$ và $EI$ song song với $CA$ ($K \in CA, I \in CB$). Chứng minh rằng $CK = CI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-10-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/449">
  <figcaption>Hình vẽ Bài T2/449</figcaption>
</figure>

**Lời giải.** Do $CA + CB > AB$ suy ra $AE + BD > AE + EB \Rightarrow BD > BE$, nên $E$ nằm giữa $B$ và $D$. Tương tự, $D$ nằm giữa $A$ và $E$. Gọi $H$ là giao điểm của $KD$ và $IE$.

Ta có $\widehat{ACE} = \widehat{AEC}$ (do $\triangle ACE$ cân tại $A$), $\widehat{ACE} = \widehat{CEI}$ (so le), suy ra $\widehat{AEC} = \widehat{IEC}$ hay $EC$ là phân giác của $\widehat{DEI}$. Tương tự, $DC$ là phân giác của $\widehat{EDK}$. Như vậy $C$ là giao điểm hai đường phân giác ngoài tại $D$ và $E$ của tam giác $DHE$, do đó $HC$ là phân giác của $\widehat{DHE}$, tức là $\widehat{CHK} = \widehat{CHI}$.

Mà $\widehat{CHK} = \widehat{HCI}$, $\widehat{CHI} = \widehat{HCK}$ (so le) nên $\widehat{HCK} = \widehat{HCI}$. Ta có $\triangle HCK = \triangle HCI$ (g.c.g), suy ra $CK = CI$ (đpcm). $\square$

*Nhận xét:* Bài toán tương đối dễ và có nhiều cách giải. Tất cả các bạn tham gia giải bài đều cho lời giải đúng. *(Nguyễn Xuân Bình)*

## Bài T3/449

*Giải phương trình*

$$\frac{1}{\sqrt{x + 3}} + \frac{1}{\sqrt{3x + 1}} = \frac{2}{1 + \sqrt{x}}.$$

**Lời giải.** ĐK: $x \ge 0$. PT tương đương với:

$$(1 + \sqrt{x})\left(\frac{1}{\sqrt{x + 3}} + \frac{1}{\sqrt{3x + 1}}\right) = 2.$$

Áp dụng BĐT Cauchy ta có:

$$\frac{1}{\sqrt{3x + 1}} = \sqrt{\frac{1}{x + 1} \cdot \frac{x + 1}{3x + 1}} \le \frac{1}{2}\left(\frac{1}{x + 1} + \frac{x + 1}{3x + 1}\right),$$

$$\frac{\sqrt{x}}{\sqrt{3x + 1}} = \sqrt{\frac{1}{2} \cdot \frac{2x}{3x + 1}} \le \frac{1}{2}\left(\frac{1}{2} + \frac{2x}{3x + 1}\right)$$

$$\Rightarrow \frac{1 + \sqrt{x}}{\sqrt{3x + 1}} \le \frac{1}{2}\left(\frac{1}{x + 1} + \frac{3}{2}\right) \tag{1}$$

$$\frac{1}{\sqrt{x + 3}} = \sqrt{\frac{1}{2} \cdot \frac{2}{x + 3}} \le \frac{1}{2}\left(\frac{1}{2} + \frac{2}{x + 3}\right),$$

$$\frac{\sqrt{x}}{\sqrt{x + 3}} = \sqrt{\frac{x}{x + 1} \cdot \frac{x + 1}{x + 3}} \le \frac{1}{2}\left(\frac{x}{x + 1} + \frac{x + 1}{x + 3}\right)$$

$$\Rightarrow \frac{1 + \sqrt{x}}{\sqrt{x + 3}} \le \frac{1}{2}\left(\frac{x}{x + 1} + \frac{3}{2}\right) \tag{2}$$

Từ (1) và (2) suy ra:

$$(1 + \sqrt{x})\left(\frac{1}{\sqrt{x + 3}} + \frac{1}{\sqrt{3x + 1}}\right) \le \frac{1}{2}\left(\frac{1}{x + 1} + \frac{x}{x + 1} + 3\right) = 2.$$

Đẳng thức xảy ra khi $x = 1$, thỏa mãn ĐK. Vậy PT đã cho có nghiệm duy nhất $x = 1$. $\square$ *(Nguyễn Anh Quân)*

## Bài T4/449

*Cho tam giác nhọn $ABC$ với $H$ là trực tâm. $M$ là một điểm nằm trong tam giác sao cho $\widehat{MBA} = \widehat{MCA}$. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $M$ trên các cạnh $AB, AC$ và $I, J$ tương ứng là trung điểm $BC, MA$. Chứng minh rằng các đường thẳng $MH, EF$ và $IJ$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-10-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/449">
  <figcaption>Hình vẽ Bài T4/449</figcaption>
</figure>

**Lời giải.**
- Gọi $P, Q$ lần lượt là trung điểm của $MB$ và $MC$. Dễ thấy $IPMQ$ là hình bình hành, nên có $\widehat{IPM} = \widehat{IQM}$ (1).  
  Lại có $\widehat{MPE} = 2\widehat{EBP} = 2\widehat{QCF} = \widehat{MQF}$ (2).  
  Từ (1) và (2) suy ra $\widehat{IPE} = \widehat{FQI}$ (3).  
  Dễ thấy $IP = FQ = \dfrac{MC}{2}$; $IQ = EP = \dfrac{MB}{2}$ (4).  
  Từ (3) và (4) $\Rightarrow \triangle IPE = \triangle FQI \Rightarrow IE = IF$. Rõ ràng $JE = JF = \dfrac{AM}{2}$. Do đó $IJ$ là trung trực của đoạn $EF$.
- Gọi $R$ là giao điểm của $HB$ và $ME$, $S$ là giao điểm của $HC$ và $MF$. Ta có $\widehat{HBA} = \widehat{HCA} = 90^\circ - \widehat{BAC}$, suy ra $\triangle ERB \sim \triangle FSC$ (g-g) (5).  
  Hơn nữa, dễ thấy $\triangle EMB \sim \triangle FMC$ (g-g) (6).  
  Từ (5) và (6) suy ra $\dfrac{ER}{EM} = \dfrac{FS}{FM} \Rightarrow RS \parallel EF$.  
  Vì $MRHS$ là hình bình hành nên $MH$ đi qua trung điểm của $RS$. Từ đó suy ra $MH$ đi qua trung điểm của $EF$. Vậy $EF, IJ$ và $MH$ đồng quy tại trung điểm của $EF$. $\square$

*Nhận xét:* Không có nhiều bạn tham gia giải bài toán trên. Một số lời giải còn dài. *(Nguyễn Thanh Hồng)*

## Bài T5/449

*Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn phương trình*

$$x^4 + y^3 = xy^3 + 1.$$

**Lời giải.** Ta có $x^4 + y^3 = xy^3 + 1$ $(*)$

$$\Leftrightarrow (x^4 - 1) + (y^3 - xy^3) = 0 \Leftrightarrow (x - 1)(x^3 + x^2 + x + 1) - (x - 1)y^3 = 0 \Leftrightarrow (x - 1)(x^3 + x^2 + x + 1 - y^3) = 0$$

$$\Leftrightarrow \left[\begin{aligned} x - 1 &= 0 \\ x^3 + x^2 + x + 1 - y^3 &= 0. \end{aligned}\right.$$

- Với $x - 1 = 0$ thì $x = 1$, thay vào $(*)$ ta được $1 + y^3 = 1 + y^3$ luôn nghiệm đúng với mọi $y$. Do đó có vô số cặp số nguyên $(x, y) = (1; t)$ với $t \in \mathbb{Z}$ thỏa mãn $(*)$.
- Với $x^3 + x^2 + x + 1 - y^3 = 0 \Leftrightarrow x^3 + x^2 + x + 1 = y^3$, do $x^2 + x + 1 = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$ với mọi $x$, nên $x^3 < y^3$ (1).  
  Lại do $x \in \mathbb{Z}$ nên $x(x + 1) \ge 0$, suy ra $x^3 + x^2 + x + 1 \le x^3 + x^2 + x + 1 + 2x(x + 1) = (x + 1)^3$, nên $y^3 \le (x + 1)^3$ (2).  
  Từ (1), (2) và $x, y \in \mathbb{Z}$ suy ra $y^3 = (x + 1)^3$. Điều này xảy ra khi $x(x + 1) = 0$, tức là $x = 0$ hoặc $x = -1$. Khi $x = 0$ thì $y = 1$; khi $x = -1$ thì $y = 0$.

Vậy các cặp số nguyên $(x; y)$ thỏa mãn $(*)$ là $(0; 1)$, $(-1; 0)$, $(1; t)$ với $t \in \mathbb{Z}$. $\square$

*Nhận xét:* Rất nhiều bạn tham gia giải bài và đều cho đáp số đúng. Tuy nhiên, việc suy luận để $y^3 = (x + 1)^3$ của một số bạn còn chưa chặt chẽ hoặc dài dòng. *(Phạm Thị Bạch Ngọc)*

## Bài T6/449

*Giải phương trình $8^x - 9|x| = 2 - 3^x$.*

**Lời giải.** Phương trình tương đương với $8^x + 3^x = 9|x| + 2$ (1).

Nếu $x < 0$: ta có $8^x + 3^x < 8^0 + 3^0 = 2 < 9|x| + 2$. Phương trình (1) không thỏa mãn.

Nếu $x \ge 0$: phương trình (1) tương đương với $8^x + 3^x - 9x - 2 = 0$ (2).

Xét hàm số $f(x) = 8^x + 3^x - 9x - 2$. Ta có $f'(x) = 8^x \ln 8 + 3^x \ln 3 - 9$; $f''(x) = 8^x \ln^2 8 + 3^x \ln^2 3 > 0, \forall x \in \mathbb{R}$.

$f(x)$ là hàm số liên tục và lõm trên $\mathbb{R}$ nên phương trình $f(x) = 0$ có không quá hai nghiệm thực. Lại có $f(0) = 0; f(1) = 0$ nên phương trình $f(x) = 0$ có đúng hai nghiệm là $x = 0; x = 1$. Cả hai nghiệm này đều thỏa mãn điều kiện $x \ge 0$. Vậy phương trình trong đầu bài có hai nghiệm là $x = 0; x = 1$. $\square$

*Nhận xét:* Nếu hàm số $f(x)$ có đạo hàm cấp hai và $f''(x) > 0, \forall x \in \mathbb{R}$ thì hàm số $f'(x)$ liên tục, đồng biến trên $\mathbb{R}$; phương trình $f'(x) = 0$ có không quá $1$ nghiệm; suy ra phương trình $f(x) = 0$ có không quá hai nghiệm thực. Tổng quát: Nếu hàm số $f(x)$ có đạo hàm cấp $n$ và $f^{(n)}(x) > 0, \forall x \in \mathbb{R}$ (hoặc $f^{(n)}(x) < 0, \forall x \in \mathbb{R}$) thì phương trình $f(x) = 0$ có không quá $n$ nghiệm thực. Có thể sử dụng *bất đẳng thức Bernoulli* để chứng minh $8^x + 3^x < 9x + 2$ khi $x \in (0; 1)$ và $8^x + 3^x > 9x + 2$ khi $x > 1$; suy ra phương trình $f(x) = 0$ không có nghiệm trong mỗi khoảng $(0; 1)$ và $(1; +\infty)$. *(Nguyễn Anh Dũng)*

## Bài T7/449

*Cho tam giác $ABC$ với ba cạnh là $AB = c; BC = a; CA = b$, bán kính đường tròn ngoại tiếp là $R$, bán kính đường tròn nội tiếp là $r$. Chứng minh rằng:*

$$\frac{r}{R} \le \frac{3(ab + bc + ca)}{2(a + b + c)^2}.$$

**Lời giải.** Kí hiệu $S$ là diện tích của $\triangle ABC$; $O, G$ lần lượt là tâm đường tròn ngoại tiếp và trọng tâm $\triangle ABC$. Khi đó từ các công thức

$$S = \frac{r(a + b + c)}{2} = \frac{abc}{4R} \quad \text{suy ra} \quad \frac{r}{R} = \frac{abc}{2R^2(a + b + c)} \tag{1}$$

Áp dụng *công thức Leibnitz* $OG^2 = R^2 - \dfrac{1}{9}(a^2 + b^2 + c^2)$ ta có

$$R^2 \ge \frac{1}{9}(a^2 + b^2 + c^2) \ge \frac{1}{27}(a + b + c)^2 \quad (\text{theo BĐT Bunyakovsky}) \tag{2}$$

Mặt khác, theo *BĐT Cauchy* cho ba số dương ta thấy $(a + b + c)(ab + bc + ca) \ge 3\sqrt[3]{abc} \cdot 3\sqrt[3]{a^2b^2c^2} = 9abc$. Suy ra

$$abc \le \frac{(a + b + c)(ab + bc + ac)}{9} \tag{3}$$

Từ (1), (2) và (3) suy ra

$$\frac{r}{R} \le \frac{27(a + b + c)(ab + bc + ac)}{18(a + b + c)^3} = \frac{3(ab + bc + ac)}{2(a + b + c)^2}.$$

Đẳng thức xảy ra khi và chỉ khi $O \equiv G$ và $a = b = c$. Nghĩa là khi $\triangle ABC$ đều. $\square$

*Nhận xét:* Tất cả các lời giải gửi về Tòa soạn đều đúng theo các hướng: sử dụng lượng giác, bất đẳng thức Jensen, bất đẳng thức Schur bậc 4... *(Hồ Quang Vinh)*

## Bài T8/449

*Cho ba số thực dương $x, y, z$ thỏa mãn $x \ge z$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{xz}{y^2 + yz} + \frac{y^2}{xz + yz} + \frac{x + 2z}{x + z}.$$

**Lời giải.** Ta có

$$P = \frac{xz}{y^2 + yz} + \frac{y^2}{xz + yz} + \frac{x + 2z}{x + z} = \frac{\dfrac{xz}{yz}}{\dfrac{y^2}{yz} + 1} + \frac{\dfrac{y^2}{yz}}{\dfrac{xz}{yz} + 1} + \frac{1 + \dfrac{2z}{x}}{1 + \dfrac{z}{x}} = \frac{\dfrac{x}{y}}{\dfrac{y}{z} + 1} + \frac{\dfrac{y}{z}}{\dfrac{x}{y} + 1} + \frac{1 + \dfrac{2z}{x}}{1 + \dfrac{z}{x}} = \frac{a^2}{b^2 + 1} + \frac{b^2}{a^2 + 1} + \frac{1 + 2c^2}{1 + c^2}$$

trong đó ta ký hiệu $a^2 = \dfrac{x}{y}, b^2 = \dfrac{y}{z}, c^2 = \dfrac{z}{x}$ ($a, b, c \in \mathbb{R}^+$).

Chú ý $a^2b^2 = \dfrac{x}{z} = \dfrac{1}{c^2} \ge 1$ do $x \ge z$. Hai biến đổi sau là quen thuộc với nhiều bạn học sinh:

- $\dfrac{a^2}{b^2 + 1} + \dfrac{b^2}{a^2 + 1} - \dfrac{2ab}{ab + 1} = \dfrac{F}{(b^2 + 1)(a^2 + 1)(ab + 1)}$, trong đó

$$F = a^2(a^2 + 1)(ab + 1) + b^2(b^2 + 1)(ab + 1) - 2ab(b^2 + 1)(a^2 + 1)$$

$$= ab(a^4 + b^4 - 2a^2b^2) + (a^4 + b^4 - a^3b - ab^3) + (a^2 + b^2 - 2ab) = ab(a^2 - b^2)^2 + (a - b)(a^3 - b^3) + (a - b)^2 \ge 0.$$

Do đó: $\dfrac{a^2}{b^2 + 1} + \dfrac{b^2}{a^2 + 1} \ge \dfrac{2ab}{ab + 1} = \dfrac{\dfrac{2}{c}}{\dfrac{1}{c} + 1} = \dfrac{2}{1 + c}$ (1). Đẳng thức xảy ra khi và chỉ khi $a = b$.

- $\dfrac{2}{1 + c} + \dfrac{1 + 2c^2}{1 + c^2} - \dfrac{5}{2} = \dfrac{G}{2(1 + c)(1 + c^2)}$, trong đó

$$G = 2(2(1 + c^2) + (1 + c)(1 + 2c^2)) - 5(1 + c)(1 + c^2) = 2(2 + 2c^2 + 1 + c + 2c^2 + 2c^3) - 5(1 + c + c^2 + c^3) = 1 - 3c + 3c^2 - c^3 = (1 - c)^3 \ge 0 \quad \text{do } c \le 1 \tag{2}$$

Từ (1) và (2) ta suy ra $P \ge \dfrac{5}{2}$. Đẳng thức xảy ra khi và chỉ khi $a = b, c = 1 \Leftrightarrow x = y = z$.

Vậy giá trị nhỏ nhất của $P$ bằng $\dfrac{5}{2}$. $\square$ *(Nguyễn Minh Đức)*

## Bài T9/449

*Tìm phần nguyên của biểu thức $B$ với $B = \dfrac{1}{3} + \dfrac{5}{7} + \dfrac{9}{11} + \dots + \dfrac{2013}{2015}$.*

**Lời giải.** *(Theo bạn Hoàng Thanh Việt, 11 Toán, THPT chuyên Võ Nguyên Giáp, Quảng Bình).*

Ta có

$$B = \sum_{k=0}^{503} \frac{4k + 1}{4k + 3} = \sum_{k=0}^{503} \left(1 - \frac{2}{4k + 3}\right) = 504 - \sum_{k=0}^{503} \frac{2}{4k + 3} \tag{1}$$

Theo *định lí Lagrange* ta có $\ln(4k + 3) - \ln(4k - 1) = \dfrac{1}{c}(4k + 3 - 4k + 1) = \dfrac{4}{c}$ với $4k - 1 < c < 4k + 3$ hay $\dfrac{4}{4k + 3} < \dfrac{4}{c} < \dfrac{4}{4k - 1}$.

Từ đó suy ra

$$\frac{2}{4k + 3} \le \frac{\ln(4k + 3) - \ln(4k - 1)}{2} \le \frac{2}{4k - 1} \tag{2}$$

Đặt $C = \sum_{k=0}^{503} \dfrac{2}{4k + 3} = \dfrac{2}{3} + \sum_{k=1}^{503} \dfrac{2}{4k + 3}$. Từ (2) ta có

$$C \le \frac{1}{2} \sum_{k=1}^{503} [\ln(4k + 3) - \ln(4k - 1)] + \frac{2}{3} = \frac{\ln 2015 - \ln 3}{2} + \frac{2}{3} < 4,$$

và

$$C = \sum_{k=0}^{503} \frac{2}{4k + 3} = \sum_{k=1}^{504} \frac{2}{4k - 1} \ge \sum_{k=1}^{504} \frac{\ln(4k + 3) - \ln(4k - 1)}{2} = \frac{\ln 2019 - \ln 3}{2} > 3.$$

Do đó $501 > B = 504 - C > 500$, suy ra $[B] = 500$. $\square$

*Nhận xét:* Một số bạn chứng minh BĐT $500 < B < 501$ bằng cách dùng BĐT Cauchy cho $n$ số. *(Đặng Hùng Thắng)*

## Bài T10/449

*Tìm tất cả các đa thức $f(x)$ với hệ số nguyên sao cho với mọi số nguyên dương $n$, $f(n)$ là ước của $3^n - 1$.*

**Lời giải.** *(Theo đa số các bạn).* Nhận xét rằng các đa thức hằng $f(x) \equiv c \neq 0$ thỏa mãn điều kiện bài ra khi và chỉ khi $c \in \{-1, 1, -2, 2\}$.

Giả sử $f(x)$ là đa thức với hệ số nguyên bậc $m$ ($m \ge 1$). Khi đó luôn tồn tại số nguyên dương lẻ $n$ để $f(n) \notin \{-1, 1, -2, 2\}$. Thật vậy, nếu ngược lại, ta luôn có $f(2m + 1) \in \{-1, 1, -2, 2\}$ với mọi $m \in \mathbb{N}$ nên tồn tại $l \in \{-1, 1, -2, 2\}$ sao cho có vô số số nguyên dương $k$ để $f(2k + 1) = l$. Điều này dẫn đến phương trình $f(x) = l$ có vô số nghiệm nên $f(x) \equiv l$, trái với giả thiết là $f(x)$ không là đa thức hằng số.

Lấy $p$ ($(p, 3) = 1$) là ước nguyên tố tùy ý của $f(n)$ mà $f(n) \notin \{-1, 1, -2, 2\}$. Vì $f(n) \mid (3^n - 1)$ nên $p \mid (3^n - 1)$ hay $3^n \equiv 1 \pmod p$. Mặt khác, theo tính chất cơ bản của đa thức thì $f(n + p) - f(n)$ chia hết cho $p$ nên $f(n + p)$ chia hết cho $p$. Vì $f(n + p) \mid (3^{n + p} - 1)$ nên $p \mid (3^{n + p} - 1)$ hay $3^{n + p} \equiv 1 \pmod p$. Theo *định lí Fermat nhỏ* thì $3^p \equiv 3 \pmod p$ nên $1 \equiv 3^{n + p} = 3^n 3^p \equiv 1 \times 3 \equiv 3 \pmod p$. Suy ra $p = 2$. Vậy $f(n)$ chỉ có ước nguyên tố $2$, hay $f(n) = f(2m + 1)$ chỉ có ước nguyên tố $2$: $3^n - 1 = 3^{2m + 1} - 1 = 3 \times 9^m - 1 \equiv 2 \pmod 4$. Suy ra $3^n - 1$ không chia hết cho $4$. Mà $3^n - 1$ chia hết cho $f(n)$, tức $f(n) = \pm 2$, mâu thuẫn.

Kết luận: $f(x) \equiv c$ với $c \in \{-1, 1, -2, 2\}$. $\square$ *(Nguyễn Văn Mậu)*

## Bài T11/449 *(bản in ghi nhầm là T11/453)*

*Cho dãy số $(x_n)$ thỏa mãn điều kiện:*

$$\begin{cases} x_0 = 4, \; x_1 = 34 \\ x_{n+2} \cdot x_n = x_{n+1}^2 + 18 \cdot 10^{n+1}, \; \forall n \in \mathbb{N} \end{cases} \tag{1}$$

*Đặt $S_n = \sum_{k=0}^{26} x_{n+k}, \forall n \in \mathbb{N}^*$. Chứng minh rằng với mọi số tự nhiên lẻ $n$, ta luôn có: $S_n \mathrel{\vdots} 66$.*

**Lời giải.** Ta sẽ chứng minh: $x_n = \dfrac{10^{n+1} + 2}{3}$ (2) với mọi $n \in \mathbb{N}$. Thật vậy với $n = 0$ thì $x_0 = 4$, (2) đúng. Với $n = 1$ thì $x_1 = 34$, (2) đúng. Giả sử (2) đúng với $n$ và $n + 1$, ta sẽ chứng minh (2) đúng với $n + 2$. Ta có:

$$x_{n+2} \cdot x_n = x_{n+1}^2 + 18 \cdot 10^{n+1} = \left(\frac{10^{n+2} + 2}{3}\right)^2 + 18 \cdot 10^{n+1}$$

$$\Leftrightarrow x_{n+2} \cdot \frac{10^{n+1} + 2}{3} = \frac{10^{2n+4} + 4 \cdot 10^{n+2} + 4 + 162 \cdot 10^{n+1}}{9} = \frac{10^{2n+4} + 202 \cdot 10^{n+1} + 4}{9} = \frac{10^{n+1} + 2}{3} \cdot \frac{10^{n+3} + 2}{3}$$

$$\Leftrightarrow x_{n+2} = \frac{10^{n+3} + 2}{3}.$$

Như vậy (2) đúng với $n + 2$. Theo nguyên lý quy nạp (2) đúng với mọi $n \in \mathbb{N}$. Khi đó

$$S_n = \frac{10^{n+1}(1 + 10 + 10^2 + \dots + 10^{26}) + 2 \cdot 27}{3} = \frac{T}{3}.$$

Ta luôn có: $10^k \equiv 1 \pmod 9$, $10^k \equiv (-1)^k \pmod{11}, \forall k \in \mathbb{N}$. Do đó:

$$T \equiv 1 \cdot 27 + 2 \cdot 27 \equiv 0 \pmod 9; \qquad T \equiv 1 \cdot 1 + 2 \cdot 27 = 55 \equiv 0 \pmod{11} \quad (\text{vì } n \text{ lẻ}).$$

Suy ra $T \mathrel{\vdots} 9, T \mathrel{\vdots} 11$. Rõ ràng $T \mathrel{\vdots} 2$, và do $2, 9, 11$ là ba số nguyên tố cùng nhau từng đôi một nên $T \mathrel{\vdots} 2 \cdot 9 \cdot 11$. Vậy $S_n \mathrel{\vdots} 66$. $\square$

*Nhận xét:* Để tìm ra công thức (2), ta có thể làm như sau: Từ (1) suy ra $x_{n+1} x_{n-1} = x_n^2 + 18 \cdot 10^n$ hay $10 x_{n+1} x_{n-1} = 10 x_n^2 + 18 \cdot 10^{n+1}$. Vậy

$$x_{n+2} x_n - 10 x_{n+1} x_{n-1} = x_{n+1}^2 - 10 x_n^2 \Leftrightarrow x_n(x_{n+2} + 10 x_n) = x_{n+1}(x_{n+1} + 10 x_{n-1}) \Leftrightarrow \frac{x_{n+2} + 10 x_n}{x_{n+1}} = \frac{x_{n+1} + 10 x_{n-1}}{x_n}.$$

Do đó $\dfrac{x_{n+2} + 10 x_n}{x_{n+1}} = \dots = \dfrac{x_2 + 10 x_0}{x_1} = 11$. Suy ra $x_{n+2} = 11 x_{n+1} - 10 x_n$. Vậy $(x_n)$ là dãy hồi quy tuyến tính thuần nhất bậc hai có PT đặc trưng $\lambda^2 - 11\lambda + 10 = 0 \Leftrightarrow \lambda_1 = 10, \lambda_2 = 1$. Do đó $x_n = a_1 \cdot 10^n + a_2$. Từ $x_0 = 4, x_1 = 34$ ta tìm được $a_1 = \dfrac{10}{3}, a_2 = \dfrac{2}{3}$, do đó có (2). *(Trần Hữu Nam)*

## Bài T12/449

*Cho tam giác $ABC$ cố định. Các điểm $E, F$ lần lượt di chuyển trên các đoạn $CA, AB$ sao cho $BF = CE$. $BE$ cắt $CF$ tại $D$. Gọi $H, K$ thứ tự là trực tâm tam giác $DEF, DBC$. Chứng minh rằng đường thẳng $HK$ luôn đi qua một điểm cố định khi $E, F$ di chuyển.*

**Lời giải.** Ta cần có một bổ đề.

*Bổ đề:* Cho tứ giác $ABCD$ có $AB = CD$, $O$ là giao điểm của $AC$ và $BD$. $H, K$ theo thứ tự là trực tâm của các tam giác $OAD, OBC$. $M, N$ theo thứ tự là trung điểm của $AB, CD$. Khi đó $HK$ là trung trực của $MN$.

*Chứng minh:* Gọi $(M), (N)$ theo thứ tự là các đường tròn đường kính $AB$ và $CD$; $X, Y, Z, T$ theo thứ tự là hình chiếu của $A, B, C, D$ trên $OB, OA, OD, OC$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-10-t12-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề Bài T12/449">
  <figcaption>Hình 1</figcaption>
</figure>

Dễ thấy $\mathscr{P}_{H/(M)} = \overline{HA} \cdot \overline{HX} = \overline{HD} \cdot \overline{HT} = \mathscr{P}_{H/(N)}$; $\mathscr{P}_{K/(M)} = \overline{KB} \cdot \overline{KY} = \overline{KC} \cdot \overline{KZ} = \mathscr{P}_{K/(N)}$.

Do đó $HK$ *(bản in ghi $MN$)* là trục đẳng phương của $(M), (N)$. Kết hợp với $AB = CD$, suy ra $HK$ là trung trực của đoạn thẳng $MN$.

*Trở lại giải bài T12/449.*

- *Trường hợp 1.* $AB = AC$. Dễ thấy $HK$ luôn đi qua điểm $A$.
- *Trường hợp 2.* $AB \neq AC$. Gọi $(O)$ là đường tròn ngoại tiếp tam giác $ABC$; $P$ là điểm chính giữa cung $\widehat{BAC}$ của $(O)$; $M, N$ theo thứ tự là trung điểm của $BF, CE$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/453/figures/fig-10-t12-h2.svg' | relative_url }}" alt="Hình 2 — Bài T12/449">
  <figcaption>Hình 2</figcaption>
</figure>

Dễ thấy $BF = CE; BP = CP; \widehat{FBP} = \widehat{ABP} = \widehat{ACP} = \widehat{ECP}$. Do đó $\triangle PBF = \triangle PCE$. Kết hợp với $MB = MF; NC = NE$, suy ra $\triangle PFM = \triangle PEN$. Do đó $PM = PN$. Vậy theo bổ đề trên, $KH$ luôn đi qua một điểm cố định (điểm $P$). $\square$ *(Nguyễn Minh Hà)*

## Bài L1/449

*Một viên đạn khối lượng $M$ được bắn lên với vận tốc $\vec{v}_0$ hợp với phương ngang góc $\alpha$. Đến điểm cao nhất thì nó nổ, vỡ thành hai mảnh. Mảnh nhỏ có khối lượng $m$ với vận tốc có môđun $v$, bật ra sau theo phương ngang so với mảnh lớn. Hỏi tầm xa của mảnh lớn tăng thêm bao nhiêu so với trường hợp đạn không nổ?*

**Lời giải.** Gọi $v'$ là vận tốc mảnh nhỏ so với mặt đất, $V$ là vận tốc mảnh lớn so với mặt đất, ta có: $v' = -v + V$.

Ngay trước khi nổ đạn có động lượng $Mv_0 \cos\alpha$. Áp dụng định luật bảo toàn động lượng theo phương ngang ta có:

$$Mv_0 \cos\alpha = (M - m)V + m(V - v) \Rightarrow V = v_0 \cos\alpha + \frac{m}{M}v.$$

Biết vật ném ngang từ độ cao $h = (v_0 \sin\alpha)^2 / (2g)$ với vận tốc $u$ thì có tầm xa: $l = u\sqrt{\dfrac{2h}{g}} = \dfrac{uv_0\sin\alpha}{g}$.

Trường hợp đạn không nổ thì $u = v_0 \cos\alpha$ và $l = \dfrac{v_0^2 \sin 2\alpha}{2g}$.

Trường hợp đạn nổ, mảnh lớn có $u = V = v_0 \cos\alpha + \dfrac{m}{M}v$ nên mảnh lớn có $l'$ lớn hơn $l$ một đoạn: $\dfrac{mv}{M} \dfrac{v_0 \sin\alpha}{g}$. $\square$ *(Nguyễn Xuân Quang)*

## Bài L2/449

*Để đo chu kì $T$ của một chất phóng xạ người ta dùng máy đếm xung. Biết rằng trong $t_1 = 45$ giờ đầu tiên máy đếm được $n_1$ xung; trong $t_2 = 2t_1$ giờ tiếp theo máy đếm được $n_2 = \dfrac{9}{64}n_1$ xung. Xác định chu kì bán rã $T$.*

**Lời giải.** Số xung đếm được bằng số hạt đã bị phân rã, nên ta có:

$$n_1 = k\Delta N_1 = kN_{01}\left(1 - 2^{-\frac{t_1}{T}}\right); \quad N_{02} = N_{01} 2^{-\frac{t_1}{T}}; \quad t_2 = 2t_1$$

$$n_2 = k\Delta N_2 = kN_{02}\left(1 - 2^{-\frac{t_2}{T}}\right) = kN_{01} 2^{-\frac{t_1}{T}}\left(1 - 2^{-\frac{2t_1}{T}}\right) = kN_{01} 2^{-\frac{t_1}{T}}\left(1 - \left(2^{-\frac{t_1}{T}}\right)^2\right)$$

$$\frac{n_2}{n_1} = \frac{kN_{01} 2^{-\frac{t_1}{T}}\left(1 - \left(2^{-\frac{t_1}{T}}\right)^2\right)}{kN_{01}\left(1 - 2^{-\frac{t_1}{T}}\right)} \Leftrightarrow \frac{9}{64} = \frac{2^{-\frac{t_1}{T}}\left(1 - \left(2^{-\frac{t_1}{T}}\right)^2\right)}{1 - 2^{-\frac{t_1}{T}}}.$$

Đặt $x = 2^{-\frac{t_1}{T}}$, với điều kiện $x > 0$ và $x \neq 1$:

$$\frac{9}{64} = \frac{x(1 - x^2)}{1 - x} \Leftrightarrow 9(1 - x) = 64(x - x^3) \Rightarrow 64x^3 - 73x + 9 = 0 \Rightarrow x = -\frac{9}{8}; \; x = 1; \; x = \frac{1}{8}.$$

So sánh với điều kiện trên thì $x = \dfrac{1}{8}$ là nhận được:

$$2^{-\frac{t_1}{T}} = \frac{1}{8} = 2^{-3} \Leftrightarrow \frac{t_1}{T} = 3 \Rightarrow T = \frac{t_1}{3} = \frac{45}{3} = 15 \text{ giờ.} \quad \square$$

*(Đinh Thị Thái Quỳnh)*
