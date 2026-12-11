---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 390) & Đọc lại cho đúng"
slug: "10-giai-bai-ky-truoc-390"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 394
month: "04"
year: 2010
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/394/10-giai-bai-ky-truoc-390/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## CÁC LỚP THCS

### Bài T1/390. *(Việt Hải)*

**Đề bài.** Tìm tất cả các bộ số nguyên dương $(a, b, c)$ sao cho $(a + b + c)^2 - 2a + 2b$ là số chính phương.

**Lời giải.**

Vì $a, b, c$ là các số nguyên dương nên $a \ge 1$, $b \ge 1$, $c \ge 1$. Ta có:

$$(a + b + c - 1)^2 = (a + b + c)^2 - 2a - 2b - 2c + 1 < (a + b + c)^2 - 2a + 2b$$

(do $4b + 2c > 1$), và

$$(a + b + c)^2 - 2a + 2b < (a + b + c)^2 + 2a + 2b + 2c + 1 = (a + b + c + 1)^2$$

(do $4a + 2c + 1 > 0$).

Như vậy số nguyên dương $(a + b + c)^2 - 2a + 2b$ nằm chặt giữa hai số chính phương $(a + b + c - 1)^2$ và $(a + b + c + 1)^2$. Do đó, để $(a + b + c)^2 - 2a + 2b$ là số chính phương thì bắt buộc phải có:

$$(a + b + c)^2 - 2a + 2b = (a + b + c)^2 \iff -2a + 2b = 0 \iff a = b.$$

Ngược lại, khi $a = b$ thì $(a + b + c)^2 - 2a + 2b = (2a + c)^2$ là số chính phương.

Vậy tất cả các bộ số nguyên dương cần tìm là $(a;\; a;\; c)$ với $a, c \in \mathbb{N}^*$.

---

### Bài T2/390. *(Nguyễn Xuân Bình)*

**Đề bài.** Cho tam giác $ABC$ có $AB = AC$, $\widehat{BAC} = 80^\circ$. Điểm $I$ nằm trong tam giác sao cho $\widehat{IAC} = 10^\circ$, $\widehat{ICA} = 20^\circ$. Tìm số đo góc $\widehat{CBI}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-t2-390.svg' | relative_url }}" alt="Hình minh họa lời giải bài T2/390">
  <figcaption>Hình vẽ bài T2/390</figcaption>
</figure>

**Lời giải.**

Kéo dài $CI$ cắt $AB$ tại $E$. Trong tam giác $ACE$, ta có:

$$\widehat{CEA} = 180^\circ - \widehat{EAC} - \widehat{ECA} = 180^\circ - 80^\circ - 20^\circ = 80^\circ = \widehat{EAC}.$$

Suy ra tam giác $CAE$ cân tại $C$, do đó $CE = CA = AB$.

Trong tam giác $CAE$, dựng tam giác đều $AEM$ (điểm $M$ nằm trong $\triangle CAE$). Khi đó $MA = ME = AE$ và $\widehat{MAE} = \widehat{MEA} = 60^\circ$.

Xét hai tam giác $AMC$ và $EMC$ có $MA = ME$, $CA = CE$, $MC$ chung, suy ra $\triangle AMC = \triangle EMC$ (c.c.c). Do đó $CM$ là tia phân giác góc $\widehat{ACE}$:

$$\widehat{ACM} = \widehat{ECM} = \frac{1}{2}\widehat{ACE} = 10^\circ.$$

Lại có $\widehat{MAC} = \widehat{EAC} - \widehat{EAM} = 80^\circ - 60^\circ = 20^\circ$.

Xét $\triangle CIA$ và $\triangle AMC$ có:
- $\widehat{IAC} = 10^\circ = \widehat{MCA}$,
- $AC$ chung,
- $\widehat{ICA} = 20^\circ = \widehat{MAC}$.

Suy ra $\triangle CIA = \triangle AMC$ (g.c.g), kéo theo $CI = AM = AE$.

Vì $CE = AB$ và $CI = AE$ nên $CE - CI = AB - AE$, hay $EI = EB$. Do đó tam giác $EBI$ cân tại $E$.

Ta có $\widehat{CEB} = 180^\circ - \widehat{CEA} = 180^\circ - 80^\circ = 100^\circ$, nên:

$$\widehat{EBI} = \frac{180^\circ - 100^\circ}{2} = 40^\circ.$$

Mặt khác tam giác $ABC$ cân tại $A$ có $\widehat{BAC} = 80^\circ$ nên $\widehat{ABC} = 50^\circ$.

Vậy $\widehat{CBI} = \widehat{ABC} - \widehat{EBI} = 50^\circ - 40^\circ = 10^\circ$.

---

### Bài T3/390. *(Phan Thị Minh Nguyệt)*

**Đề bài.** Cho tam giác $ABC$ có trọng tâm $G$, tâm đường tròn nội tiếp $I$. Chứng minh rằng nếu $AB^2 - AC^2 = 2(IB^2 - IC^2)$ thì $GI \parallel BC$.

*(Nhận xét của Tòa soạn: Trong đề bài cần bổ sung thêm giả thiết tam giác $ABC$ không cân tại $A$, tức $AB \ne AC$. Rất nhiều bạn đọc đã phát hiện và nêu rõ điều này trong bài làm.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-t3-390.svg' | relative_url }}" alt="Hình minh họa lời giải bài T3/390">
  <figcaption>Hình vẽ bài T3/390</figcaption>
</figure>

**Lời giải.**

Gọi $E, F, K$ lần lượt là hình chiếu vuông góc của $I$ trên $BC, CA, AB$ (cũng là các tiếp điểm của đường tròn nội tiếp $(I)$ với các cạnh tam giác $ABC$). Khi đó $IE = IF = IK = r$ và $BK = BE$, $CF = CE$, $AK = AF$.

Áp dụng định lí Pythagore trong các tam giác vuông $IBE$ và $ICE$, ta có:

$$IB^2 - IC^2 = (IE^2 + BE^2) - (IE^2 + CE^2) = BE^2 - CE^2 = (BE - CE)(BE + CE).$$

Mặt khác:
- $BE + CE = BC$,
- $BE - CE = BK - CF = (AB - AK) - (AC - AF) = AB - AC$.

Do đó $IB^2 - IC^2 = (AB - AC) \cdot BC$.

Thay vào giả thiết $AB^2 - AC^2 = 2(IB^2 - IC^2)$, ta được:

$$(AB - AC)(AB + AC) = 2(AB - AC) \cdot BC \iff (AB - AC)(AB + AC - 2BC) = 0.$$

Vì tam giác $ABC$ không cân tại $A$ ($AB \ne AC$), ta suy ra:

$$AB + AC = 2BC.$$

Gọi $D$ là giao điểm của tia phân giác $AI$ với $BC$, và $M$ là trung điểm của $BC$. Theo tính chất đường phân giác trong tam giác $ABC$:

$$\frac{DB}{AB} = \frac{DC}{AC} = \frac{DB + DC}{AB + AC} = \frac{BC}{AB + AC}.$$

Trong tam giác $ABD$, $BI$ là đường phân giác góc $B$ nên:

$$\frac{AI}{ID} = \frac{AB}{DB} = \frac{AB + AC}{BC} = \frac{2BC}{BC} = 2.$$

Mặt khác, $G$ là trọng tâm tam giác $ABC$ nên $\frac{AG}{GM} = 2$.

Xét tam giác $ADM$ có $\frac{AI}{ID} = \frac{AG}{GM} = 2$, theo định lí Thalès đảo suy ra $IG \parallel DM$, tức là $GI \parallel BC$ (đpcm).

---

### Bài T4/390. *(Trần Hữu Nam)*

**Đề bài.** Giải phương trình:

$$(x^2 + 1)|x^2 + 2x - 1| + 6x(1 - x^2) = (x^2 + 1)^2.$$

**Lời giải.**

**Cách 1.** Xét hai trường hợp về dấu của $x^2 + 2x - 1$:

- **Trường hợp 1:** $x^2 + 2x - 1 \ge 0$. Phương trình trở thành:

$$(x^2 + 1)(x^2 + 2x - 1) + 6x(1 - x^2) = (x^2 + 1)^2$$

$$\iff (x^2 + 1)(x^2 + 2x - 1 - x^2 - 1) + 6x(1 - x^2) = 0$$

$$\iff 2(x - 1)(x^2 + 1) - 6x(x - 1)(x + 1) = 0$$

$$\iff 2(x - 1)(x^2 + 1 - 3x^2 - 3x) = 0 \iff 2(x - 1)(-2x^2 - 3x + 1) = 0.$$

Ta thu được $x = 1$ (thỏa $x^2 + 2x - 1 = 2 \ge 0$), hoặc $2x^2 + 3x - 1 = 0 \iff x = \frac{-3 \pm \sqrt{17}}{4}$.
Thử điều kiện $x^2 + 2x - 1 \ge 0$: với $2x^2 = 1 - 3x$, ta có $2(x^2 + 2x - 1) = x - 1 < 0$ cho cả hai nghiệm trên nên loại.

- **Trường hợp 2:** $x^2 + 2x - 1 < 0$. Phương trình trở thành:

$$-(x^2 + 1)(x^2 + 2x - 1) + 6x(1 - x^2) = (x^2 + 1)^2$$

$$\iff 6x(1 - x^2) = (x^2 + 1)(2x^2 + 2x) = 2x(x + 1)(x^2 + 1)$$

$$\iff 2x(x + 1)\bigl[3(1 - x) - (x^2 + 1)\bigr] = 0 \iff 2x(x + 1)(-x^2 - 3x + 2) = 0.$$

Ta có $x = 0$ (thỏa $x^2 + 2x - 1 = -1 < 0$), $x = -1$ (thỏa $x^2 + 2x - 1 = -2 < 0$).
Với $x^2 + 3x - 2 = 0$, ta có $x^2 = 2 - 3x \Rightarrow x^2 + 2x - 1 = 1 - x$; kiểm tra hai nghiệm $x = \frac{-3 \pm \sqrt{17}}{2}$ đều không cho $1 - x < 0$ (cụ thể $x < 1 \Rightarrow 1 - x > 0$), nên loại.

Vậy phương trình có 3 nghiệm là $x \in \{-1;\; 0;\; 1\}$.

**Cách 2.** *(Nguyễn Thị Hương, lớp 8A1, THCS Đông Thọ, Yên Phong, Bắc Ninh)*

Viết lại phương trình dưới dạng:

$$(x^2 + 1)\bigl(|x^2 + 2x - 1| - (x^2 + 1)\bigr) + 6x(1 - x^2) = 0.$$

Nhân lượng liên hợp cho biểu thức $|x^2 + 2x - 1| - (x^2 + 1)$ (chú ý mẫu số $|x^2 + 2x - 1| + x^2 + 1 > 0$ với mọi $x$):

$$(x^2 + 2x - 1)^2 - (x^2 + 1)^2 = (2x^2 + 2x - 2)(2x) = -4x(1 - x - x^2)$$

Đúng hơn, phân tích trực tiếp:

$$(x^2 + 2x - 1)^2 - (x^2 + 1)^2 = (x^2 + 2x - 1 - x^2 - 1)(x^2 + 2x - 1 + x^2 + 1) = 4x(x - 1)(x + 1) = -4(1 - x)(x + x^2).$$

Do đó phương trình tương đương với:

$$(1 - x)(x + x^2)\left(6 - \frac{4(x^2 + 1)}{x^2 + 1 + |x^2 + 2x - 1|}\right) = 0.$$

Vì $\frac{4(x^2 + 1)}{x^2 + 1 + |x^2 + 2x - 1|} \le \frac{4(x^2 + 1)}{x^2 + 1} = 4 < 6$, nên biểu thức trong ngoặc lớn luôn dương.

Suy ra $(1 - x)(x + x^2) = 0 \iff x(1 - x)(1 + x) = 0 \iff x \in \{-1;\; 0;\; 1\}$.

---

### Bài T5/390. *(Phạm Thị Bạch Ngọc)*

**Đề bài.** Cho dãy số $(a_n)$ xác định bởi $a_1 = 1$ và $a_{n+1} = \sqrt{a_n(a_n + 1)(a_n + 2)(a_n + 3) + 2}$ với mọi $n \ge 1$. Hãy so sánh tổng

$$S = \frac{1}{a_1 + 2} + \frac{1}{a_2 + 2} + \dots + \frac{1}{a_{2009} + 2}$$

với $\frac{1}{2}$.

**Lời giải.**

Với mọi $n \ge 1$, rõ ràng $a_n > 0$. Ta có:

$$a_n(a_n + 1)(a_n + 2)(a_n + 3) + 2 = (a_n^2 + 3a_n)(a_n^2 + 3a_n + 2) + 2 = (a_n^2 + 3a_n)^2 + 2(a_n^2 + 3a_n) + 2.$$

Suy ra:

$$a_{n+1} = \sqrt{(a_n^2 + 3a_n + 1)^2 + 1} > a_n^2 + 3a_n + 1.$$

Cộng $1$ vào hai vế, ta thu được:

$$a_{n+1} + 1 > a_n^2 + 3a_n + 2 = (a_n + 1)(a_n + 2).$$

Do các biểu thức đều dương, lấy nghịch đảo ta có:

$$\frac{1}{a_{n+1} + 1} < \frac{1}{(a_n + 1)(a_n + 2)} = \frac{1}{a_n + 1} - \frac{1}{a_n + 2}$$

$$\implies \frac{1}{a_n + 2} < \frac{1}{a_n + 1} - \frac{1}{a_{n+1} + 1}.$$

Cho $n$ chạy từ $1$ đến $2009$ rồi cộng vế theo vế các bất đẳng thức thu được:

$$S = \sum_{k=1}^{2009} \frac{1}{a_k + 2} < \left(\frac{1}{a_1 + 1} - \frac{1}{a_2 + 1}\right) + \dots + \left(\frac{1}{a_{2009} + 1} - \frac{1}{a_{2010} + 1}\right) = \frac{1}{a_1 + 1} - \frac{1}{a_{2010} + 1}.$$

Vì $a_1 = 1$ và $a_{2010} > 0$ nên:

$$S < \frac{1}{2} - \frac{1}{a_{2010} + 1} < \frac{1}{2}.$$

Vậy $S < \frac{1}{2}$.

---

## CÁC LỚP THPT

### Bài T6/390. *(Nguyễn Thanh Hồng)*

**Đề bài.** Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 6$. Chứng minh rằng:

$$\frac{a}{\sqrt{b^3 + 1}} + \frac{b}{\sqrt{c^3 + 1}} + \frac{c}{\sqrt{a^3 + 1}} \ge 2.$$

**Lời giải.**

Áp dụng bất đẳng thức AM–GM cho hai số dương $b + 1$ và $b^2 - b + 1$, ta có:

$$\sqrt{b^3 + 1} = \sqrt{(b + 1)(b^2 - b + 1)} \le \frac{(b + 1) + (b^2 - b + 1)}{2} = \frac{b^2 + 2}{2}.$$

Tương tự cho $c$ và $a$. Do đó, ta chỉ cần chứng minh:

$$\frac{2a}{b^2 + 2} + \frac{2b}{c^2 + 2} + \frac{2c}{a^2 + 2} \ge 2 \iff \frac{a}{b^2 + 2} + \frac{b}{c^2 + 2} + \frac{c}{a^2 + 2} \ge 1.$$

Nhân hai vế với $2$ và sử dụng đồng nhất thức $\frac{2a}{b^2 + 2} = a - \frac{ab^2}{b^2 + 2}$ cùng giả thiết $a + b + c = 6$, bất đẳng thức cần chứng minh tương đương với:

$$\frac{ab^2}{b^2 + 2} + \frac{bc^2}{c^2 + 2} + \frac{ca^2}{a^2 + 2} \le 4.$$

Áp dụng bất đẳng thức AM–GM cho 3 số dương $\frac{b^2}{2}, \frac{b^2}{2}, 2$:

$$b^2 + 2 = \frac{b^2}{2} + \frac{b^2}{2} + 2 \ge 3\sqrt[3]{\frac{b^4}{2}} = \frac{3}{2}b\sqrt[3]{4b}.$$

Suy ra:

$$\frac{ab^2}{b^2 + 2} \le \frac{2ab}{3\sqrt[3]{4b}} = \frac{1}{3}\sqrt[3]{2a^3 b^2} = \frac{1}{3}\sqrt[3]{(2a) \cdot (ab) \cdot (ab)} \le \frac{2a + 2ab}{9}.$$

Làm tương tự cho hai số hạng còn lại rồi cộng vế theo vế:

$$\frac{ab^2}{b^2 + 2} + \frac{bc^2}{c^2 + 2} + \frac{ca^2}{a^2 + 2} \le \frac{2(a + b + c) + 2(ab + bc + ca)}{9}.$$

Mặt khác $ab + bc + ca \le \frac{(a + b + c)^2}{3} = \frac{36}{3} = 12$, nên:

$$\frac{2(a + b + c) + 2(ab + bc + ca)}{9} \le \frac{2 \cdot 6 + 2 \cdot 12}{9} = \frac{36}{9} = 4.$$

Bất đẳng thức được chứng minh. Dấu bằng xảy ra khi và chỉ khi $a = b = c = 2$.

*Nhận xét.* Bài toán có thể tổng quát cho $n$ số thực dương $a_1, a_2, \dots, a_n$ thỏa mãn $a_1 + a_2 + \dots + a_n = 2n$: khi đó $\sum_{i=1}^n \frac{a_i}{\sqrt{a_{i+1}^3 + 1}} \ge \frac{2n}{3}$ (quy ước $a_{n+1} = a_1$).

---

### Bài T7/390. *(Nguyễn Anh Dũng)*

**Đề bài.** Tìm tất cả các tam giác có độ dài ba cạnh là ba số nguyên đầu tiên của một cấp số cộng có công sai $d \ne 0$ và bán kính đường tròn nội tiếp $r = 3$.

**Lời giải.**

Không mất tính tổng quát, giả sử công sai $d > 0$ (nếu $d < 0$ ta chỉ việc đảo thứ tự ba cạnh). Gọi độ dài ba cạnh của tam giác là $a = b - d$, $b$, $c = b + d$ với $b, d \in \mathbb{N}^*$ và $b > d$.

Theo bất đẳng thức tam giác:

$$(b - d) + b > b + d \iff b > 2d.$$

Nửa chu vi của tam giác là:

$$p = \frac{a + b + c}{2} = \frac{3b}{2}.$$

Ta có $p - a = \frac{b}{2} + d$, $p - b = \frac{b}{2}$, $p - c = \frac{b}{2} - d$.

Diện tích tam giác tính theo hai cách: $S = pr = \frac{9b}{2}$ và theo công thức Heron:

$$S = \sqrt{p(p - a)(p - b)(p - c)} = \sqrt{\frac{3b}{2} \cdot \frac{b}{2} \cdot \left(\frac{b + 2d}{2}\right)\left(\frac{b - 2d}{2}\right)} = \frac{b}{4}\sqrt{3(b + 2d)(b - 2d)}.$$

Cho hai biểu thức của $S$ bằng nhau rồi rút gọn (vì $b > 0$):

$$\frac{9b}{2} = \frac{b}{4}\sqrt{3(b + 2d)(b - 2d)} \iff 18 = \sqrt{3(b + 2d)(b - 2d)} \iff (b + 2d)(b - 2d) = 108.$$

Nhận xét rằng $b + 2d$ và $b - 2d$ là hai số nguyên dương cùng tính chẵn lẻ, hơn nữa $(b + 2d) > (b - 2d) > 0$. Vì tích của chúng là $108$ (số chẵn) nên cả hai đều là số chẵn. Ta phân tích $108 = 2 \cdot 54 = 6 \cdot 18$ thành tích hai số chẵn dương:

1. $\begin{cases} b + 2d = 54 \\ b - 2d = 2 \end{cases} \iff \begin{cases} b = 28 \\ d = 13 \end{cases}$ (thỏa $b > 2d$). Khi đó độ dài ba cạnh là $(15;\; 28;\; 41)$.
2. $\begin{cases} b + 2d = 18 \\ b - 2d = 6 \end{cases} \iff \begin{cases} b = 12 \\ d = 3 \end{cases}$ (thỏa $b > 2d$). Khi đó độ dài ba cạnh là $(9;\; 12;\; 15)$.

Vậy có hai tam giác thỏa mãn đề bài, với độ dài ba cạnh lần lượt là $(15;\; 28;\; 41)$ và $(9;\; 12;\; 15)$.

---

### Bài T8/390. *(Hồ Quang Vinh)*

**Đề bài.** Cho tam giác $ABC$ có $AB = 3R$, $BC = R\sqrt{7}$, $CA = 2R$. Điểm $M$ di động trên mặt cầu tâm $C$, bán kính $R$. Tìm giá trị nhỏ nhất của $MA + 2MB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-t8-390.svg' | relative_url }}" alt="Hình minh họa lời giải bài T8/390">
  <figcaption>Hình vẽ bài T8/390</figcaption>
</figure>

**Lời giải.**

Gọi $E, F$ là giao điểm của đường thẳng $AC$ với mặt cầu $(C; R)$ sao cho $F$ nằm giữa $C$ và $A$ (vì $CA = 2R$ nên $F$ là trung điểm của $AC$, còn $C$ là trung điểm của $EF$). Gọi $D$ là trung điểm của đoạn $CF$, suy ra $CD = \frac{R}{2}$ và $AD = \frac{3R}{2}$.

Áp dụng định lí côsin trong tam giác $ABC$:

$$\cos \widehat{BAC} = \frac{AB^2 + AC^2 - BC^2}{2 \cdot AB \cdot AC} = \frac{9R^2 + 4R^2 - 7R^2}{2 \cdot 3R \cdot 2R} = \frac{6R^2}{12R^2} = \frac{1}{2} \implies \widehat{BAC} = 60^\circ.$$

Vì $AE = AC + CE = 3R = AB$ và $\widehat{BAE} = 60^\circ$ nên tam giác $ABE$ đều cạnh $3R$. Lại có $AD = \frac{3R}{2} = \frac{AE}{2}$ nên $D$ là trung điểm của $AE$, suy ra $BD$ là đường cao của tam giác đều $ABE$:

$$BD = \frac{3R\sqrt{3}}{2}.$$

Mặt khác, với mọi điểm $M$ thuộc mặt cầu $(C; R)$, ta có $CM = R$. Áp dụng công thức đường trung tuyến trong $\triangle MCF$ (với trung tuyến $MD$) và $\triangle MCA$ (với trung tuyến $MF$):

$$MD^2 = \frac{MC^2 + MF^2}{2} - \frac{CF^2}{4}, \qquad MF^2 = \frac{MC^2 + MA^2}{2} - \frac{CA^2}{4}.$$

Thay $MC = CF = R$ và $CA = 2R$:

$$MF^2 = \frac{R^2 + MA^2}{2} - R^2 = \frac{MA^2 - R^2}{2},$$

$$MD^2 = \frac{R^2 + \frac{MA^2 - R^2}{2}}{2} - \frac{R^2}{4} = \frac{MA^2}{4} \implies MD = \frac{1}{2}MA.$$

Từ đó, theo bất đẳng thức tam giác:

$$MA + 2MB = 2(MD + MB) \ge 2BD = 3R\sqrt{3}.$$

Do $CD = \frac{R}{2} < R$ (nên $D$ nằm trong mặt cầu $(C; R)$) và $CB = R\sqrt{7} > R$ (nên $B$ nằm ngoài mặt cầu $(C; R)$), đoạn thẳng $BD$ cắt mặt cầu $(C; R)$ tại một điểm $M_0$ nằm giữa $B$ và $D$. Tại $M = M_0$ thì $MD + MB = BD$, dấu bằng xảy ra.

Vậy giá trị nhỏ nhất của $MA + 2MB$ bằng $3R\sqrt{3}$, đạt được khi $M$ là giao điểm của đoạn thẳng $BD$ với mặt cầu $(C; R)$.

---

### Bài T9/390. *(Đặng Hùng Thắng)*

**Đề bài.** Trong một buổi gặp mặt có $294$ người tham dự. Biết rằng nếu người $A$ bắt tay người $B$ thì một trong hai người đó bắt tay không quá $6$ lần. Hỏi có nhiều nhất là bao nhiêu cái bắt tay?

**Lời giải.** *(Nguyễn Tiến Thành, lớp 11A, THPT Đô Lương I, Nghệ An)*

Chia $294$ người thành hai tập hợp rời nhau:
- Tập $M$: gồm những người bắt tay nhiều hơn $6$ lần.
- Tập $N$: gồm những người bắt tay không quá $6$ lần.

Theo giả thiết, không có hai người nào thuộc tập $M$ bắt tay nhau. Do đó mọi cái bắt tay đều có ít nhất một người thuộc $N$.

Đặt $|M| = a$ ($0 \le a \le 294$), khi đó $|N| = 294 - a$.

- **Trường hợp 1:** $a \ge 6$, suy ra $|N| = 294 - a \le 288$.
  Mỗi người thuộc $N$ bắt tay không quá $6$ lần. Gọi $K$ là tổng số cái bắt tay, $K_1$ là số cái bắt tay giữa $M$ và $N$, $K_2$ là số cái bắt tay trong nội bộ $N$. Ta có:

  $$K = K_1 + K_2 \le K_1 + 2K_2 = \sum_{x \in N} d(x) \le 6|N| \le 6 \cdot 288 = 1728.$$

- **Trường hợp 2:** $a < 6$ (tức $0 \le a \le 5$).
  Mỗi người thuộc $N$ có thể bắt tay tối đa $a$ người thuộc $M$; ngoài ra tổng bậc trong $N$ thỏa $K_1 + 2K_2 \le 6|N|$, còn $K_1 \le a|N|$. Suy ra:

  $$2K = 2K_1 + 2K_2 = (K_1 + 2K_2) + K_1 \le 6|N| + a|N| = (294 - a)(a + 6).$$

  Do đó:

  $$K \le \frac{(294 - a)(a + 6)}{2}.$$

  Xét hàm $f(a) = (294 - a)(a + 6) = -a^2 + 288a + 1764$. Với $0 \le a \le 5$, hàm $f(a)$ đồng biến nên:

  $$K \le \frac{f(5)}{2} = \frac{289 \cdot 11}{2} = 1589{,}5 < 1728.$$

Từ hai trường hợp suy ra $K \le 1728$.

Dấu bằng xảy ra khi $|M| = 6$, $|N| = 288$, mỗi người trong $M$ đều bắt tay với cả $288$ người trong $N$, và không có hai người nào trong cùng $M$ hoặc cùng $N$ bắt tay nhau. Khi đó mỗi người trong $N$ bắt tay đúng $6$ lần, mỗi người trong $M$ bắt tay $288$ lần, thỏa mãn giả thiết, và tổng số cái bắt tay là $6 \times 288 = 1728$.

Vậy có nhiều nhất $1728$ cái bắt tay.

---

### Bài T10/390. *(Nguyễn Văn Mậu)*

**Đề bài.** Tìm tất cả các hàm số $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn đồng thời hai điều kiện sau (với $m \in \mathbb{N}^*$ cố định và $f_m$ là hợp $m$ lần của $f$):
1. Nếu $f(x) = f(y)$ thì $x = y$ ($\forall x, y \in \mathbb{N}$);
2. $f_m\bigl(f(x) + f(y)\bigr) = x + y$ ($\forall x, y \in \mathbb{N}$).

**Lời giải.**

Từ điều kiện (2), với mọi $x, y \in \mathbb{N}$ ta có:

$$f_m\bigl(f(x) + f(y)\bigr) = x + y = (x + y) + 0 = f_m\bigl(f(x + y) + f(0)\bigr).$$

Vì $f$ là đơn ánh (điều kiện (1)) nên $f_m$ cũng là đơn ánh. Do đó:

$$f(x + y) + f(0) = f(x) + f(y), \quad \forall x, y \in \mathbb{N}. \tag{1}$$

Đặt $a = f(0) \in \mathbb{N}$. Cho $x = y = 0$ trong điều kiện (2), ta được:

$$f_m(2a) = 0. \tag{2}$$

Từ (1), đặt $g(x) = f(x) - a$, ta có $g(0) = 0$ và $g(x + y) = g(x) + g(y)$ với mọi $x, y \in \mathbb{N}$. Bằng quy nạp theo $x \in \mathbb{N}$ suy ra $g(x) = b x$ với $b = g(1) = f(1) - a \in \mathbb{Z}$. Vậy:

$$f(x) = bx + a, \quad \forall x \in \mathbb{N}.$$

Vì $f(x) \in \mathbb{N}$ với mọi $x \in \mathbb{N}$ và $f$ là đơn ánh nên $b \ge 1$ ($b \in \mathbb{N}^*$).

Hơn nữa, với $x = a$ ta có $f(a) = ba + a \ge 2a$. Bằng quy nạp, với mọi $k \ge 1$:

$$f_k(x) = b^k x + a(b^{k-1} + b^{k-2} + \dots + 1).$$

Thay $x = 2a$ và $k = m$ vào (2):

$$f_m(2a) = 2a b^m + a(b^{m-1} + \dots + 1) = 0.$$

Vì $b \ge 1$ và $a \ge 0$ nên đẳng thức trên chỉ xảy ra khi $a = 0$.

Khi $a = 0$, ta có $f(x) = bx$ và $f_m(x) = b^m x$. Thay vào điều kiện (2):

$$f_m\bigl(f(x) + f(y)\bigr) = b^m(bx + by) = b^{m+1}(x + y) = x + y, \quad \forall x, y \in \mathbb{N}.$$

Suy ra $b^{m+1} = 1$, mà $b \in \mathbb{N}^*$ nên $b = 1$.

Thử lại, hàm $f(x) = x$ ($\forall x \in \mathbb{N}$) thỏa mãn cả hai điều kiện đề bài.

Vậy hàm số duy nhất cần tìm là $f(x) = x$ với mọi $x \in \mathbb{N}$.

---

### Bài T11/390. *(Nguyễn Minh Đức)*

**Đề bài.** Cho hàm số $f$ liên tục trên $[0;\; 1]$, khả vi trên $(0;\; 1)$ và thỏa mãn $f(0) = 0$, $f(1) = 1$. Chứng minh rằng với hai số dương $k_1, k_2$ tùy ý, tồn tại hai số phân biệt $a, b \in (0;\; 1)$ sao cho:

$$\frac{k_1}{f'(a)} + \frac{k_2}{f'(b)} = k_1 + k_2.$$

*(Xin lỗi bạn đọc: Trong số 390, đề bài T11/390 do sơ suất chế bản đã bị in thiếu điều kiện $k_1, k_2 > 0$. Tòa soạn chân thành xin lỗi bạn đọc.)*

**Lời giải.**

Ta chứng minh bài toán tổng quát hơn: Với mọi $n \ge 2$ số thực dương $k_1, k_2, \dots, k_n$, tồn tại $n$ số đôi một phân biệt $a_1, a_2, \dots, a_n \in (0;\; 1)$ sao cho:

$$\frac{k_1}{f'(a_1)} + \frac{k_2}{f'(a_2)} + \dots + \frac{k_n}{f'(a_n)} = k_1 + k_2 + \dots + k_n.$$

Đặt $S = k_1 + k_2 + \dots + k_n > 0$ và xét các giá trị:

$$y_0 = 0, \quad y_j = \frac{k_1 + k_2 + \dots + k_j}{S} \quad (j = 1, 2, \dots, n).$$

Ta có $0 = y_0 < y_1 < y_2 < \dots < y_n = 1$.

Vì $f$ liên tục trên $[0;\; 1]$ với $f(0) = 0$ và $f(1) = 1$, theo định lí giá trị trung gian (Bolzano–Cauchy):
- Đặt $x_0 = 0$, $x_n = 1$.
- Ta chọn lần lượt $x_1, x_2, \dots, x_{n-1} \in (0;\; 1)$ sao cho $x_0 < x_1 < x_2 < \dots < x_{n-1} < x_n$ và $f(x_j) = y_j$ với mọi $j = 1, 2, \dots, n - 1$ (chẳng hạn, chọn $x_1 = \sup\{x \in [0;\; 1] : f(x) = y_1\}$; do $f$ liên tục và $f(1) = 1 > y_1$ nên $f(x_1) = y_1$ và $f(x) > y_1$ với mọi $x \in (x_1;\; 1]$; tiếp tục chọn $x_2 = \sup\{x \in [x_1;\; 1] : f(x) = y_2\} > x_1$, v.v.).

Trên mỗi đoạn $[x_{j-1};\; x_j]$ ($j = 1, 2, \dots, n$), hàm $f$ liên tục trên $[x_{j-1};\; x_j]$ và khả vi trên $(x_{j-1};\; x_j)$. Theo định lí Lagrange, tồn tại $a_j \in (x_{j-1};\; x_j)$ sao cho:

$$f'(a_j) = \frac{f(x_j) - f(x_{j-1})}{x_j - x_{j-1}} = \frac{y_j - y_{j-1}}{x_j - x_{j-1}} = \frac{k_j}{S(x_j - x_{j-1})} > 0.$$

Rõ ràng $0 < a_1 < a_2 < \dots < a_n < 1$ nên $a_1, a_2, \dots, a_n$ đôi một phân biệt. Khi đó:

$$\frac{k_j}{f'(a_j)} = S(x_j - x_{j-1}).$$

Cộng vế theo vế từ $j = 1$ đến $n$, ta nhận được:

$$\sum_{j=1}^{n} \frac{k_j}{f'(a_j)} = S \sum_{j=1}^{n} (x_j - x_{j-1}) = S(x_n - x_0) = S = k_1 + k_2 + \dots + k_n.$$

Với $n = 2$, ta thu được điều phải chứng minh.

---

### Bài T12/390. *(Nguyễn Minh Hà)*

**Đề bài.** Cho tam giác $ABC$ có trực tâm $H$. Chứng minh rằng tiếp tuyến chung trong khác $AH$ của hai đường tròn nội tiếp hai tam giác $ABH$ và $ACH$ đi qua trung điểm của cạnh $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-t12-390-h1.svg' | relative_url }}" alt="Hình 1 minh họa bổ đề bài T12/390">
  <figcaption>Hình 1 — Chứng minh Bổ đề 2</figcaption>
</figure>

**Lời giải.**

Ta sử dụng hai bổ đề sau:

**Bổ đề 1.** Cho tam giác $PQR$ có đường tròn nội tiếp $(I)$ tiếp xúc với các cạnh $QR, RP, PQ$ lần lượt tại $X, Y, Z$. Gọi $K$ là giao điểm của hai đường thẳng nối đỉnh với tiếp điểm tương ứng của tứ giác ngoại tiếp $(I)$: cụ thể, trong tứ giác ngoại tiếp đường tròn $(I_1)$ tạo bởi các cạnh $AQ, QD, DR, RA$ với $N = AR \cap DQ$, và các tiếp điểm $E \in AQ, F \in QR$, ta có $\frac{NA}{NR} = \frac{EA}{FR}$; tương tự trong tứ giác ngoại tiếp $(I_2)$ với $M = CR \cap BS$ và các tiếp điểm $H \in RB, G \in BC$, ta có $\frac{MR}{MC} = \frac{HR}{GC}$.

**Bổ đề 2.** Cho tứ giác $ABCD$ (lồi hoặc lõm), hai đường tròn $(I_1), (I_2)$ lần lượt nội tiếp các tam giác $ABD, CBD$. Gọi $T$ là giao điểm của $AC$ với tiếp tuyến chung trong khác $BD$ của $(I_1)$ và $(I_2)$. Khi đó:

$$\frac{TA}{TC} = \frac{\cot\frac{A}{2}}{\cot\frac{C}{2}}$$

($A, C$ theo thứ tự là số đo của các góc $\widehat{BAD}, \widehat{BCD}$).

*Chứng minh Bổ đề 2 (Hình 1).*

Gọi $P, Q, R, S$ theo thứ tự là giao điểm của tiếp tuyến chung trong khác $BD$ của $(I_1), (I_2)$ với $BC, BA, BD, CD$. Đặt $M = CR \cap BS$, $N = AR \cap DQ$.

Gọi $E, F$ là tiếp điểm của $(I_1)$ với $AQ, QR$; $H, G$ là tiếp điểm của $(I_2)$ với $RB, BC$ theo thứ tự.

Áp dụng định lí Menelaus cho các tam giác $CBD, DRC$ tương ứng với các cát tuyến $PRS, BMS$, ta có:

$$\frac{PC}{PB} \cdot \frac{RB}{RD} \cdot \frac{SD}{SC} = 1; \qquad \frac{BD}{BR} \cdot \frac{MR}{MC} \cdot \frac{SC}{SD} = 1.$$

Nhân vế theo vế hai đẳng thức trên, suy ra:

$$\frac{PC}{PB} \cdot \frac{DB}{DR} \cdot \frac{MR}{MC} = 1. \tag{1}$$

Tương tự:

$$\frac{QB}{QA} \cdot \frac{DR}{DB} \cdot \frac{NA}{NR} = 1. \tag{2}$$

Áp dụng định lí Menelaus cho tam giác $BAC$ với cát tuyến $QTP$, ta có:

$$\frac{QB}{QA} \cdot \frac{TA}{TC} \cdot \frac{PC}{PB} = 1. \tag{3}$$

Từ (1), (2), (3) và theo Bổ đề 1, chú ý rằng $\widehat{FRI_1} = \widehat{HRI_2}$ (gọi $\alpha$ là số đo của góc tạo bởi hai tiếp tuyến, tức $\widehat{FRQ} = \widehat{HRB} = \alpha$, nên $\widehat{FRI_1} = \widehat{HRI_2} = \frac{\alpha}{2}$), suy ra:

$$\frac{TA}{TC} = \frac{NA}{NR} \cdot \frac{MR}{MC} = \frac{EA}{FR} \cdot \frac{HR}{GC} = \frac{EA}{EI_1} \cdot \frac{FI_1}{FR} \cdot \frac{HR}{HI_2} \cdot \frac{GI_2}{GC} = \cot\frac{A}{2} \cdot \tan\frac{\alpha}{2} \cdot \cot\frac{\alpha}{2} \cdot \tan\frac{C}{2} = \frac{\cot\frac{A}{2}}{\cot\frac{C}{2}}.$$

Bổ đề 2 đã được chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-t12-390-h2.svg' | relative_url }}" alt="Hình 2 bài T12/390">
  <figcaption>Hình 2 — Áp dụng Bổ đề 2 cho tứ giác lõm $ABHC$</figcaption>
</figure>

*Trở lại giải bài toán T12/390 (Hình 2).*

Gọi $M$ là giao điểm của đường thẳng $BC$ với tiếp tuyến chung trong khác $AH$ của các đường tròn nội tiếp các tam giác $ABH, ACH$.

Áp dụng Bổ đề 2 cho tứ giác lõm (tại $H$) $ABHC$, chú ý rằng $\widehat{HBA} = \widehat{HCA}$ (cùng phụ với $\widehat{BAC}$), ta thu được:

$$\frac{MB}{MC} = \frac{\cot\frac{\widehat{HBA}}{2}}{\cot\frac{\widehat{HCA}}{2}} = 1 \implies MB = MC \quad \text{(đpcm)}.$$

*Nhận xét.* Rất tiếc không có bạn nào giải đúng bài toán này.

---

## TOÁN HỌC VÀ VẬT LÍ

### Bài L1/390. *(Nguyễn Xuân Quang)*

**Đề bài.** Một xe trượt có chiều dài $L = 4\text{ m}$, đang chuyển động với vận tốc $v_0 = 2\text{ m/s}$ trên mặt băng phẳng nằm ngang (bỏ qua ma sát) thì gặp một dải nhám nằm ngang có bề rộng $l = 2\text{ m}$, vuông góc với phương chuyển động của xe. Xe đi vào dải nhám và dừng lại hẳn sau khi đã đi được quãng đường $S = 3\text{ m}$ (kể từ lúc đầu xe bắt đầu chạm vào dải nhám). Lấy $g = 10\text{ m/s}^2$ và giả sử khối lượng xe phân bố đều theo chiều dài.
a) Tính hệ số ma sát trượt $\mu$ giữa xe và dải nhám.
b) Tính thời gian chuyển động của xe kể từ lúc đầu xe chạm vào dải nhám cho đến khi dừng lại.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-l1-390-h1.svg' | relative_url }}" alt="Hình 1 bài L1/390">
  <figcaption>Hình 1 — Sơ đồ xe trượt đi vào dải nhám</figcaption>
</figure>

**Lời giải.**

Chọn trục $Ox$ theo phương chuyển động của xe, gốc $O$ tại mép đầu tiên của dải nhám. Gọi $x$ là tọa độ của đầu xe (cũng là quãng đường xe đã đi được kể từ lúc chạm dải nhám). Do $l = 2\text{ m} < S = 3\text{ m} < L = 4\text{ m}$, chuyển động của xe gồm hai giai đoạn:

- **Giai đoạn 1 ($0 \le x \le l$):** Phần xe nằm trên dải nhám có chiều dài $x$, khối lượng $m_x = m\frac{x}{L}$. Lực ma sát trượt tác dụng lên xe có độ lớn:

$$F_{\text{ms}}(x) = \mu m_x g = \frac{\mu m g}{L} x.$$

- **Giai đoạn 2 ($l \le x \le S$):** Toàn bộ bề rộng dải nhám đều bị xe phủ kín nên phần xe nằm trên dải nhám có chiều dài không đổi bằng $l$, khối lượng $m_l = m\frac{l}{L}$. Lực ma sát trượt có độ lớn không đổi:

$$F_{\text{ms}} = \frac{\mu m g l}{L}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-l1-390-h2.svg' | relative_url }}" alt="Đồ thị lực ma sát theo tọa độ x bài L1/390">
  <figcaption>Hình 2 — Đồ thị độ lớn lực ma sát theo quãng đường $x$</figcaption>
</figure>

**a) Tính hệ số ma sát $\mu$:**

Độ lớn công của lực ma sát trên cả quãng đường $S$ bằng diện tích hình thang dưới đồ thị $F_{\text{ms}}(x)$ (Hình 2):

$$|A_{\text{ms}}| = \frac{1}{2} \cdot \frac{\mu m g l}{L} \cdot l + \frac{\mu m g l}{L} (S - l) = \frac{\mu m g l (2S - l)}{2L}.$$

Áp dụng định lí động năng cho toàn bộ quá trình (từ vận tốc $v_0$ đến khi dừng hẳn):

$$0 - \frac{1}{2}mv_0^2 = -|A_{\text{ms}}| \implies \frac{1}{2}mv_0^2 = \frac{\mu m g l (2S - l)}{2L}.$$

Suy ra:

$$\mu = \frac{v_0^2 L}{g l (2S - l)} = \frac{2^2 \cdot 4}{10 \cdot 2 \cdot (2 \cdot 3 - 2)} = \frac{16}{80} = 0{,}2.$$

**b) Tính thời gian chuyển động $t$:**

- **Trong giai đoạn 1 ($0 \le x \le l$):** Phương trình định luật II Newton:

$$m x'' = -\frac{\mu m g}{L} x \iff x'' + \omega^2 x = 0, \quad \text{với } \omega = \sqrt{\frac{\mu g}{L}} = \sqrt{\frac{0{,}2 \cdot 10}{4}} = \frac{\sqrt{2}}{2}\text{ (rad/s)}.$$

Xe dao động điều hòa với điều kiện ban đầu $x(0) = 0$, $v(0) = v_0 = 2\text{ m/s}$, nên biên độ $A = \frac{v_0}{\omega} = 2\sqrt{2}\text{ m}$ và:

$$x(t) = 2\sqrt{2}\sin(\omega t).$$

Khi $x = l = 2\text{ m}$: $\sin(\omega t_1) = \frac{2}{2\sqrt{2}} = \frac{\sqrt{2}}{2} \implies \omega t_1 = \frac{\pi}{4} \implies t_1 = \frac{\pi}{4\omega} = \frac{\pi\sqrt{2}}{4}\text{ s}$.

Vận tốc của xe cuối giai đoạn 1:

$$v_1 = v_0 \cos(\omega t_1) = 2 \cdot \frac{\sqrt{2}}{2} = \sqrt{2}\text{ m/s}.$$

- **Trong giai đoạn 2 ($l \le x \le S$):** Xe chuyển động chậm dần đều với gia tốc:

$$a = -\frac{\mu g l}{L} = -\frac{0{,}2 \cdot 10 \cdot 2}{4} = -1\text{ m/s}^2.$$

Thời gian của giai đoạn 2 là:

$$t_2 = \frac{0 - v_1}{a} = \frac{-\sqrt{2}}{-1} = \sqrt{2}\text{ s}.$$

Vậy tổng thời gian chuyển động của xe cho đến khi dừng lại là:

$$t = t_1 + t_2 = \frac{\pi\sqrt{2}}{4} + \sqrt{2} = \frac{\sqrt{2}}{4}(\pi + 4) \approx 2{,}52\text{ s}.$$

---

### Bài L2/390. *(Nguyễn Văn Thuận)*

**Đề bài.** Cho một hệ đồng trục gồm hai thấu kính mỏng: thấu kính hội tụ $O_1$ có tiêu cự $f_1 = 50\text{ cm}$ và thấu kính phân kì $O_2$ có tiêu cự $f_2 = -20\text{ cm}$, đặt cách nhau một khoảng $l$. Một vật sáng phẳng nhỏ $AB$ đặt vuông góc với trục chính trước $O_1$ một khoảng $d_1$. Xác định khoảng cách $l$ giữa hai thấu kính sao cho số phóng đại $K$ của ảnh cuối cùng $A'B'$ tạo bởi hệ không phụ thuộc vào vị trí đặt vật $d_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/10-l2-390.svg' | relative_url }}" alt="Sơ đồ hệ hai thấu kính bài L2/390">
  <figcaption>Sơ đồ quang học hệ hai thấu kính $O_1, O_2$</figcaption>
</figure>

**Lời giải.**

Sơ đồ tạo ảnh qua hệ:

$$AB \xrightarrow[\text{d}_1,\; d_1']{O_1} A_1B_1 \xrightarrow[\text{d}_2,\; d_2']{O_2} A'B'.$$

Áp dụng công thức thấu kính cho $O_1$:

$$d_1' = \frac{d_1 f_1}{d_1 - f_1}, \qquad K_1 = -\frac{d_1'}{d_1} = \frac{f_1}{f_1 - d_1}.$$

Khoảng cách từ ảnh trung gian $A_1B_1$ đến $O_2$ là:

$$d_2 = l - d_1' = l - \frac{d_1 f_1}{d_1 - f_1} = \frac{(l - f_1)d_1 - l f_1}{d_1 - f_1}.$$

Số phóng đại của $O_2$ là:

$$K_2 = \frac{f_2}{f_2 - d_2}.$$

Do đó số phóng đại toàn phần của hệ là:

$$K = K_1 K_2 = \frac{f_1}{f_1 - d_1} \cdot \frac{f_2}{f_2 - \frac{(l - f_1)d_1 - l f_1}{d_1 - f_1}} = \frac{f_1 f_2}{\bigl[l - (f_1 + f_2)\bigr]d_1 - l f_1 + f_1 f_2}.$$

Để $K$ không phụ thuộc vào $d_1$, hệ số của $d_1$ ở mẫu số phải triệt tiêu:

$$l - (f_1 + f_2) = 0 \iff l = f_1 + f_2 = 50 + (-20) = 30\text{ cm}.$$

Khi đó $K = \frac{f_1 f_2}{-l f_1 + f_1 f_2} = -\frac{f_2}{f_1} = \frac{20}{50} = 0{,}4$ (hệ vô tiêu — kính thiên văn Galilée).

Vậy khoảng cách cần tìm là $l = 30\text{ cm}$.

---

## ĐỌC LẠI CHO ĐÚNG

Trong số **393** (tháng 3 năm 2010), ở **Bài T6/393** (trang 16), do sơ suất chế bản đã in nhầm dấu "$=$" thành đúng ra phải là dấu "$\ge$". Tòa soạn xin đính chính và cáo lỗi cùng bạn đọc.
