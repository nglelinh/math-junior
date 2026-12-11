---
layout: thtt_article
title: "Ứng dụng phương pháp tọa độ"
slug: "04-ung-dung-phuong-phap-toa-do"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Ngô Thành Long (Vĩnh Phú)"
issue: 235
month: "01"
year: 1997
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/235/04-ung-dung-phuong-phap-toa-do/
---

Trong các kì thi vào đại học, phần hình học rất được chú trọng. Một phương pháp giải các bài toán hình học có nhiều ưu việt nhưng ít được đề cập đến trong các sách giáo khoa, đó là *phương pháp tọa độ*. Bằng phương pháp này các bạn có thể giải được một lớp các bài hình học thông thường rất đơn giản. Dưới đây là sơ lược các bước giải một bài hình học:

- Chọn hệ trục tọa độ. Bài toán có đơn giản hay không một phần phụ thuộc vào cách chọn hệ trục tọa độ Đề các và đơn vị trục. Thông thường gốc và trục tọa độ gắn liền với điểm và đường đặc biệt của bài toán, như là tâm đường tròn, đỉnh góc vuông, đỉnh góc tam diện vuông...
- Dựa vào các điều kiện của bài toán để xác định tọa độ các điểm, phương trình của đường thẳng và mặt phẳng cần thiết, điều kiện ràng buộc với nhau giữa tọa độ các điểm, phương trình các đường và mặt.
- Sử dụng các kiến thức cần thiết để giải bài toán.

Sau đây ta xét một vài ví dụ áp dụng.

### Bài toán 1

Cho góc vuông $xOy$. Một hình chữ nhật $OABC$ có chu vi không đổi, $A, C$ là điểm thay đổi thuộc $Ox, Oy$. Chứng minh rằng: đường vuông góc kẻ từ $B$ vuông góc với đường chéo $AC$ luôn đi qua một điểm cố định.

**Giải.** Bài toán này có "dáng dấp" là một bài đại số: tìm điểm cố định, vì thế rất thuận tiện khi ta "đại số hóa" bằng phương pháp tọa độ. Ở đây, ta dễ dàng có ngay một hệ trục tọa độ Đề các để bài toán đơn giản nhất là $Oxy$ (hình vẽ 1), đơn vị $|\vec{i}| = |\vec{j}|$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-04-toa-do-1.svg' | relative_url }}" alt="Hình vẽ 1 — Hình chữ nhật OABC trong hệ trục tọa độ Oxy">
  <figcaption>Hình 1</figcaption>
</figure>

Ta gọi: $A(a, 0)$, $C(0, c)$ nên $B(a, c)$ ($a, c > 0$) và đặt $a + c = b = \text{const}$, vì chu vi $OABC$ không đổi. Dễ dàng có ngay phương trình đường thẳng $AC$ là:
$$y = -\frac{c}{a}x + c.$$

Vậy nên đường thẳng $\Delta$ qua $B(a, c)$ và vuông góc với $AC$ có dạng:
$$y = \frac{a}{c}x + y_0 \Rightarrow y_0 = c - \frac{a}{c}\cdot a = \frac{c^2 - a^2}{c} = b\left(1 - \frac{a}{c}\right).$$

Do đó phương trình của $\Delta$ là:
$$y = \frac{a}{c}x + b\left(1 - \frac{a}{c}\right).$$

Giả sử $\Delta$ qua điểm cố định $D(x_1, y_1)$ với $\forall \dfrac{a}{c}$, ta có:
$$\frac{a}{c}(x_1 - b) - (y_1 - b) = 0 \quad \text{với } \forall \frac{a}{c}, \quad \text{hay } \begin{cases} x_1 = b \\ y_1 = b. \end{cases}$$

Vậy $\Delta$ luôn đi qua điểm cố định $D(b, b)$ (đpcm).

### Bài toán 2 *(Câu III(2) đề 130. ĐTTS)*

Tứ giác $IAJB$ có các góc $A$ và $B$ vuông, $IA > IB$. Chứng tỏ rằng với mọi điểm $M$ trên đường thẳng $IJ$ ta luôn có:
$$\frac{JA}{JB} \le \frac{MA}{MB} \le \frac{IA}{IB}.$$

**Giải.** Ở đây chưa có một hệ trục vuông góc nào để đơn giản bài toán. Ta chọn bằng cách sau: Gọi $O$ là trung điểm của $IJ$ là gốc tọa độ và $IJ$ là trục hoành $Ox$ (hình 2). Khi đó $A, B$ thuộc đường tròn $(O, R)$ ($R = OI$), không mất tính tổng quát ta chọn $|\vec{i}| = |\vec{j}| = R = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-04-toa-do-2.svg' | relative_url }}" alt="Hình 2 — Tứ giác IAJB nội tiếp đường tròn đơn vị tâm O">
  <figcaption>Hình 2</figcaption>
</figure>

Mặt khác gọi hoành độ của $A$ là $\cos a$ ($a \in [0, \pi]$) thì có $A(\cos a, \sin a)$. Tương tự gọi $B(\cos b, \sin b)$ ($b \in [0, \pi]$ hoặc $b \in [-\pi, 0]$) và $I(-1, 0)$, $J(1, 0)$.

Từ giả thiết $IA > IB$ ta có:
$$\sqrt{(-1 - \cos a)^2 + \sin^2 a} > \sqrt{(-1 - \cos b)^2 + \sin^2 b}$$
hay $\cos a > \cos b$.

Mặt khác, gọi $M(x, 0)$ ta sẽ có:
$$\frac{MA^2}{MB^2} = \frac{x^2 - 2x\cos a + 1}{x^2 - 2x\cos b + 1}.$$

Xét hàm số $y = \dfrac{x^2 - 2x\cos a + 1}{x^2 - 2x\cos b + 1}$, ta có:
$$y' = \frac{2(\cos a - \cos b)(x^2 - 1)}{(x^2 - 2x\cos b + 1)^2} = 0 \quad \text{khi } x = \pm 1.$$

Xét bảng biến thiên:

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $1$ | $\nearrow$ | $y(-1)$ | $\searrow$ | $y(1)$ | $\nearrow$ | $1$ |

Ta đã có:
$$\frac{IA^2}{IB^2} = \frac{1 + \cos a}{1 + \cos b} = y(-1) > 1 \quad \text{và} \quad \frac{JA^2}{JB^2} = \frac{1 - \cos a}{1 - \cos b} = y(1) < 1.$$

Từ đó: $y(1) \le \dfrac{MA^2}{MB^2} \le y(-1)$ hay:
$$\frac{JA}{JB} \le \frac{MA}{MB} \le \frac{IA}{IB} \quad (\text{đpcm}).$$

Như vậy bằng phương pháp này ta đã biến bài bất đẳng thức hình học thành bài tìm giá trị nhỏ nhất và lớn nhất của hàm số. Dưới đây ta sẽ xét bài toán hình không gian.

### Bài toán 3 *(Câu Vb, đề 42. ĐTTS)*

Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$, điểm $M$ thuộc đoạn $AD'$, $N$ thuộc đoạn $BD$ với $AM = DN = x$ ($0 < x < a\sqrt{2}$).

1. Chứng minh rằng với $x = \dfrac{a\sqrt{2}}{3}$ thì đoạn $MN$ ngắn nhất.
2. Khi $MN$ ngắn nhất hãy chứng minh:
   a) $MN$ là đoạn vuông góc chung của $AD'$ và $DB$.
   b) $MN \parallel A'C$.
3. Chứng minh rằng khi $x$ thay đổi, thì $MN$ luôn luôn song song với mặt phẳng $(A'BCD')$.

**Giải.** Bài này ta có thể chọn bất cứ hệ trục tọa độ Đề các nào mà gốc gắn với đỉnh hình lập phương, trục chứa các cạnh xuất phát từ đỉnh đó. Ta chọn $A$ làm gốc tọa độ, $Ox \supset AB$, $Oy \supset AD$, $Oz \supset AA'$, đơn vị $|\vec{i}| = |\vec{j}| = |\vec{k}|$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-04-toa-do-3.svg' | relative_url }}" alt="Hình 3 — Hình lập phương ABCD.A'B'C'D' gắn hệ trục tọa độ Oxyz">
  <figcaption>Hình 3</figcaption>
</figure>

Khi đó dễ dàng có:
$$M\left(0,\, \frac{x\sqrt{2}}{2},\, \frac{x\sqrt{2}}{2}\right) \quad \text{và} \quad N\left(\frac{x\sqrt{2}}{2},\, a - \frac{x\sqrt{2}}{2},\, 0\right).$$

1. Từ đó ta có:
   $$MN = \sqrt{x^2 + (a - x\sqrt{2})^2} = \sqrt{3x^2 - 2ax\sqrt{2} + a^2}$$
   ngắn nhất khi $x = \dfrac{a\sqrt{2}}{3}$ (đpcm). *(Lưu ý: bản in gốc ghi nhầm dấu $+2ax\sqrt{2}$ trong căn, đúng là $-2ax\sqrt{2}$.)*

2. Khi đó ta có $M\left(0, \dfrac{a}{3}, \dfrac{a}{3}\right)$ và $N\left(\dfrac{a}{3}, \dfrac{2a}{3}, 0\right)$ nên $\overrightarrow{MN} = \left(\dfrac{a}{3}, \dfrac{a}{3}, -\dfrac{a}{3}\right)$.

   a) Mặt khác $D'(0, a, a)$ nên $\overrightarrow{AD'} = (0, a, a)$. Vậy:
   $$\overrightarrow{AD'} \cdot \overrightarrow{MN} = 0 \cdot \frac{a}{3} + a \cdot \frac{a}{3} + a \cdot \left(-\frac{a}{3}\right) = 0$$
   hay $AD' \perp MN$.

   Và $D(0, a, 0)$, $B(a, 0, 0)$ nên $\overrightarrow{DB} = (a, -a, 0)$. Vì vậy:
   $$\overrightarrow{DB} \cdot \overrightarrow{MN} = a \cdot \frac{a}{3} + (-a) \cdot \frac{a}{3} + 0 \cdot \left(-\frac{a}{3}\right) = 0$$
   hay $DB \perp MN$. Vậy $MN$ là đoạn vuông góc chung của $AD'$ và $DB$.

   b) Ta cũng có $A'(0, 0, a)$ và $C(a, a, 0)$ nên $\overrightarrow{A'C} = (a, a, -a)$, vì vậy $\overrightarrow{A'C} = 3\overrightarrow{MN}$ hay $A'C \parallel MN$.

3. Khi $x$ thay đổi ta có:
   $$\overrightarrow{MN} = \left(\frac{x\sqrt{2}}{2},\; a - x\sqrt{2},\; -\frac{x\sqrt{2}}{2}\right).$$
   Dễ dàng có phương trình mặt phẳng $(A'BCD')$ là $x + z - a = 0$ nên có véctơ pháp tuyến $\vec{n} = (1, 0, 1)$. Từ đó $\overrightarrow{MN} \cdot \vec{n} = 0$ hay $MN \perp \vec{n}$, suy ra $MN$ song song với mặt phẳng $(A'BCD')$.

Đến đây thì bài toán được chứng minh xong và các bạn chắc đã thấy tính ưu việt của phương pháp này. Dưới đây là một số bài toán để các bạn rèn luyện:

### Bài tập rèn luyện

- **Bài toán 4:** Cho hình thang $ABCD$ ngoại tiếp đường tròn $(O, R)$, gọi $S$ là diện tích hình thang. Chứng minh rằng:
  $$AC^2 + BD^2 > 2S.$$

- **Bài toán 5** *(Câu IVb – đề 109 – ĐTTS)*: Cho một tam diện vuông đỉnh $O$. Trên $3$ cạnh của tam diện, lấy $3$ điểm $A, B, C$ sao cho $AC = 2OB$, $BC = 2OA$.
  1. $M, N$ là chân đường vuông góc kẻ từ $O$ xuống $AC$ và $BC$. Chứng minh rằng $MN \perp OC$.
  2. Tính $\cos(\widehat{MON})$.
  3. Gọi $D$ là trung điểm của đoạn $AB$. Chứng minh rằng:
     $$\frac{\tan^4(\widehat{OCD})}{\tan^4(\widehat{OCA})} + \frac{MN}{AB} = 1.$$

- **Bài toán 6** *(Câu IVb – đề 130 – ĐTTS)*: Hình chóp $SABC$ có đáy $ABC$ là tam giác vuông tại $C$, $CA = a$, $CB = b$, cạnh $SA = h$ vuông góc với đáy. Gọi $D$ là trung điểm của cạnh $AB$.
  1. Tính góc nhọn $\varphi$ giữa các đường thẳng $AC$ và $SD$.
  2. Tính khoảng cách giữa các đường thẳng $AC$ và $SD$.
  3. Tính khoảng cách giữa các đường thẳng $BC$ và $SD$.

Bằng phương pháp này các bạn có thể giải được nhiều bài toán nữa.
