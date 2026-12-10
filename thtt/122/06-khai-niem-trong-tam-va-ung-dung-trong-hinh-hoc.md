---
layout: thtt_article
title: "Khái niệm trọng tâm và ứng dụng trong hình học"
slug: "06-khai-niem-trong-tam-va-ung-dung-trong-hinh-hoc"
section: "Tìm hiểu sâu hơn toán học phổ thông"
category: "Tìm hiểu sâu hơn toán học phổ thông"
author: "Tạ Văn Tự"
issue: 122
month: "11–12"
year: 1981
magazine_pages: "13–16"
pages: "13–16"
lang: vi
permalink: /thtt/122/06-khai-niem-trong-tam-va-ung-dung-trong-hinh-hoc/
prev_url: /thtt/122/05-cong-thuc-noi-suy/
next_url: /thtt/122/
---

Chúng ta đã biết cách chứng minh hệ thức Ơle: $d^2 = R^2 - 2Rr$, trong đó $R, r$ là bán kính các đường tròn ngoại tiếp, nội tiếp và $d = OI$ là khoảng cách giữa các tâm $O$ và $I$ của các đường tròn ngoại tiếp và nội tiếp một tam giác bằng khái niệm phương tích của một điểm đối với một đường tròn. Trong bài này sẽ đưa ra một cách chứng minh khác khá ngắn gọn, đồng thời nêu lên một số ứng dụng khác quan trọng bằng cách sử dụng khái niệm trọng tâm của một hệ chất điểm.

Cho một hệ $m$ chất điểm $A_1, \dots, A_m$ với các khối lượng tương ứng là $a_1, \dots, a_m$. Điểm $O$ được xác định bởi:

$$\overrightarrow{MO} = \frac{a_1\overrightarrow{MA_1} + \dots + a_m\overrightarrow{MA_m}}{a_1 + a_2 + \dots + a_m} \tag{1}$$

trong đó $M$ là một điểm tùy ý được gọi là *trọng tâm* của hệ chất điểm này. Hệ thức (1) có thể viết gọn là:

$$\overrightarrow{MO} = \sum_{i=1}^{m} \alpha_i\overrightarrow{MA_i} \quad \text{với } \alpha_i = \frac{a_i}{a_1 + a_2 + \dots + a_m}. \tag{2}$$

Với cách đặt như vậy, ta có

$$\sum_{i=1}^{m} \alpha_i = 1. \tag{3}$$

Từ (1) lấy $M \equiv O$ ta có:

$$a_1\overrightarrow{OA_1} + \dots + a_m\overrightarrow{OA_m} = \vec{0}. \tag{4}$$

Ngược lại với $M$ tùy ý, từ (4) ta có:

$$a_1\left(\overrightarrow{OM} + \overrightarrow{MA_1}\right) + \dots + a_m\left(\overrightarrow{OM} + \overrightarrow{MA_m}\right) = \vec{0}$$

$$\Leftrightarrow (a_1 + \dots + a_m)\overrightarrow{OM} + a_1\overrightarrow{MA_1} + \dots + a_m\overrightarrow{MA_m} = \vec{0}.$$

Vậy (1) và (4) tương đương với nhau.

Rõ ràng định nghĩa trọng tâm như trên là duy nhất. Thực vậy giả sử còn có trọng tâm $O' \ne O$ nữa. Từ (1), lấy $M \equiv O'$ ta có:

$$\overrightarrow{O'O} = \frac{\sum_{i=1}^{m} a_i\overrightarrow{O'A_i}}{\sum_{i=1}^{m} a_i}.$$

Vế trái hệ thức này khác $\vec{0}$ còn vế phải bằng $\vec{0}$ do $\sum_{i=1}^{m} a_i\overrightarrow{O'A_i} = \vec{0}$ vì theo (4) mà $O'$ là trọng tâm. Vậy vô lý.

Tính chất sau đây cho ta cách thực hành xác định trọng tâm của một hệ chất điểm bất kỳ.

Gọi $O_1$ là trọng tâm của $m$ chất điểm $A_1, \dots, A_m$ với khối lượng tương ứng $a_1, \dots, a_m$. Gọi $O_2$ là trọng tâm của $n$ chất điểm $B_1, \dots, B_n$ với các khối lượng tương ứng $b_1, \dots, b_n$. Khi đó trọng tâm $O$ của $m + n$ chất điểm $A_i, B_j$ (với $i = 1, 2, \dots, m$; $j = 1, 2, \dots, n$) thẳng hàng với $O_1, O_2$ và chia đoạn $O_1 O_2$ theo tỉ số:

$$OO_1 : OO_2 = \frac{\sum_{j=1}^{n} b_j}{\sum_{i=1}^{m} a_i}. \tag{5}$$

*Thực vậy,* theo (4) ta có:

$$\begin{aligned}
\sum_{i=1}^{m} a_i\overrightarrow{OA_i} + \sum_{j=1}^{n} b_j\overrightarrow{OB_j} = \vec{0} &\Leftrightarrow \sum_{i=1}^{m} a_i\left(\overrightarrow{OO_1} + \overrightarrow{O_1 A_i}\right) + \sum_{j=1}^{n} b_j\left(\overrightarrow{OO_2} + \overrightarrow{O_2 B_j}\right) = \vec{0} \\
&\Leftrightarrow \sum_{i=1}^{m} a_i\overrightarrow{OO_1} + \sum_{i=1}^{m} a_i\overrightarrow{O_1 A_i} + \sum_{j=1}^{n} b_j\overrightarrow{OO_2} + \sum_{j=1}^{n} b_j\overrightarrow{O_2 B_j} = \vec{0}.
\end{aligned}$$

Với chú ý giả thiết về $O_1, O_2$, theo (4) ta có $\sum_{i=1}^{m} a_i\overrightarrow{O_1 A_i} = \vec{0}$, $\sum_{j=1}^{n} b_j\overrightarrow{O_2 B_j} = \vec{0}$, nên ta có:

$$\sum_{i=1}^{m} a_i\overrightarrow{OO_1} + \sum_{j=1}^{n} b_j\overrightarrow{OO_2} = \vec{0}.$$

Vậy $O, O_1, O_2$ thẳng hàng và về độ dài hình học ta có $OO_1 : OO_2 = \sum_{j=1}^{n} b_j / \sum_{i=1}^{m} a_i$ (đpcm).

Từ (2) có:

$$\left(\overrightarrow{MO}\right)^2 = \left(\sum_{i=1}^{m} \alpha_i\overrightarrow{MA_i}\right)^2 = \sum_{i=1}^{m} \alpha_i^2 MA_i^2 + 2\sum_{1 \le i < j \le m} \alpha_i \alpha_j \overrightarrow{MA_i}\cdot\overrightarrow{MA_j}.$$

Vì $2\overrightarrow{MA_i}\cdot\overrightarrow{MA_j} = MA_i^2 + MA_j^2 - \left(\overrightarrow{MA_j} - \overrightarrow{MA_i}\right)^2 = MA_i^2 + MA_j^2 - A_i A_j^2$ nên:

$$MO^2 = \sum_{i=1}^{m} \alpha_i^2 MA_i^2 + \sum_{1 \le i < j \le m} \alpha_i \alpha_j MA_i^2 + \sum_{1 \le i < j \le m} \alpha_i \alpha_j MA_j^2 - \sum_{1 \le i < j \le m} \alpha_i \alpha_j A_i A_j^2.$$

Do có thể viết $\sum_{1 \le i < j \le m} \alpha_i \alpha_j MA_j^2 = \sum_{1 \le j < i \le m} \alpha_i \alpha_j MA_i^2$, nên:

$$\begin{aligned}
\sum_{i=1}^{m} \alpha_i^2 MA_i^2 + \sum_{1 \le i < j \le m} \alpha_i \alpha_j MA_i^2 + \sum_{1 \le i < j \le m} \alpha_i \alpha_j MA_j^2
&= \sum_{1 \le i = j \le m} \alpha_i \alpha_j MA_i^2 + \sum_{1 \le i < j \le m} \alpha_i \alpha_j MA_i^2 + \sum_{1 \le j < i \le m} \alpha_i \alpha_j MA_i^2 \\
&= \sum_{1 \le i, j \le m} \alpha_i \alpha_j MA_i^2 = \sum_{j=1}^{m}\sum_{i=1}^{m} \alpha_i \alpha_j MA_i^2 \\
&= \sum_{j=1}^{m} \alpha_j \sum_{i=1}^{m} \alpha_i MA_i^2 = \sum_{i=1}^{m} \alpha_i MA_i^2 \quad \text{(theo (3))}.
\end{aligned}$$

Vậy có:

$$MO^2 = \sum_{i=1}^{m} \alpha_i MA_i^2 - \sum_{1 \le i < j \le m} \alpha_i \alpha_j A_i A_j^2. \tag{6}$$

Bây giờ ta xét vài ví dụ ứng dụng các kết quả trên.

## Ví dụ 1

**Đề bài.** Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$ với các cạnh $a, b, c$. Hãy tính độ dài đường phân giác trong $AA_1$ và tỉ số $IA / IA_1$.

*Giải.* Tại các điểm $A, B, C$ ta đặt các khối lượng tương ứng $a, b, c$. Vì $AA_1$ là đường phân giác nên

$$\frac{A_1 B}{A_1 C} = \frac{c}{b} \Rightarrow c\cdot A_1 C = b\cdot A_1 B \Rightarrow b\overrightarrow{A_1 B} + c\overrightarrow{A_1 C} = \vec{0}.$$

Vậy theo (4), $A_1$ là trọng tâm của hệ hai chất điểm $B, C$. Theo (6) với $m = 2$, $M \equiv A$ và theo định nghĩa $\alpha_1, \alpha_2$ ta có:

$$AA_1^2 = \frac{b}{b + c}AB^2 + \frac{c}{b + c}AC^2 - \frac{bc}{(b + c)^2}BC^2 = \frac{bc^2}{b + c} + \frac{cb^2}{b + c} - \frac{bca^2}{(b + c)^2} = bc\left[1 - \frac{a^2}{(b + c)^2}\right].$$

Với chú ý $A$ là trọng tâm của hệ $1$ chất điểm $A$, nên theo tính chất (5) ta có trọng tâm của hệ $A, B, C$ nằm trên đường phân giác $AA_1$. Tương tự trọng tâm của hệ $A, B, C$ cũng nằm trên đường phân giác $BB_1$. Vậy $I$ chính là trọng tâm của hệ $A, B, C$. Do đó theo (5) ta có:

$$\frac{IA}{IA_1} = \frac{b + c}{a}.$$

*Nhận xét:* Nếu tại $A, B, C$ cùng đặt một khối lượng là $1$ thì theo cách xác định trọng tâm ở ví dụ 1 ta dễ dàng thấy trọng tâm của hệ $3$ chất điểm $A, B, C$ chính là trọng tâm (giao điểm của $3$ đường trung tuyến) của $\triangle ABC$.

## Ví dụ 2

**Đề bài.** Gọi $H, I, O, G$ là trực tâm, tâm đường tròn nội tiếp, tâm đường tròn ngoại tiếp và trọng tâm của $\triangle ABC$ có các cạnh $a, b, c$; và bán kính đường tròn ngoại tiếp, nội tiếp $R, r$. Hãy xác định $OI^2,\; OH^2,\; OG^2,\; IH^2,\; IG^2,\; HG^2$.

*Giải.* Đặt tại các điểm $A, B, C$ các khối lượng tương ứng $a, b, c$, theo ví dụ 1 ta có $I$ là trọng tâm của hệ $3$ chất điểm $A, B, C$. Theo (6) ta có:

### 1) Tính $OI^2$

$$OI^2 = \frac{a}{a + b + c}OA^2 + \frac{b}{a + b + c}OB^2 + \frac{c}{a + b + c}OC^2 - \frac{ab}{(a + b + c)^2}AB^2 - \frac{ac}{(a + b + c)^2}AC^2 - \frac{bc}{(a + b + c)^2}BC^2.$$

Có

$$\frac{ab}{(a + b + c)^2}AB^2 + \frac{ac}{(a + b + c)^2}AC^2 + \frac{bc}{(a + b + c)^2}BC^2 = \frac{abc^2 + acb^2 + bca^2}{(a + b + c)^2} = \frac{abc}{a + b + c}, \tag{7}$$

và

$$S_{\triangle ABC} = \frac{abc}{4R}, \quad S_{\triangle ABC} = \frac{r(a + b + c)}{2} \Rightarrow \frac{abc}{a + b + c} = 2Rr. \tag{8}$$

Vậy:

$$OI^2 = \frac{a}{a + b + c}R^2 + \frac{b}{a + b + c}R^2 + \frac{c}{a + b + c}R^2 - 2Rr$$

(theo (7) và (8)), hay

$$OI^2 = R^2 - 2Rr \quad \text{(hệ thức Ơle)}.$$

### 2) Tính $GI^2$

Lại theo (6) ta có:

$$\begin{aligned}
GI^2 &= \frac{a}{a + b + c}GA^2 + \frac{b}{a + b + c}GB^2 + \frac{c}{a + b + c}GC^2 - \frac{ab}{(a + b + c)^2}AB^2 - \frac{ac}{(a + b + c)^2}AC^2 - \frac{bc}{(a + b + c)^2}BC^2 \\
     &= \frac{a}{a + b + c}GA^2 + \frac{b}{a + b + c}GB^2 + \frac{c}{a + b + c}GC^2 - 2Rr
\end{aligned}$$

(theo (7) và (8)). Gọi $A_2$ là trung điểm của $BC$, theo công thức đường trung tuyến ta có:

$$GA^2 = \frac{4}{9}AA_2^2 = \frac{2}{9}\left(c^2 + b^2 - \frac{a^2}{2}\right).$$

Tương tự:

$$GB^2 = \frac{2}{9}\left(a^2 + c^2 - \frac{b^2}{2}\right), \qquad GC^2 = \frac{2}{9}\left(b^2 + a^2 - \frac{c^2}{2}\right),$$

nên:

$$\begin{aligned}
S_1 &= \frac{a}{a + b + c}GA^2 + \frac{b}{a + b + c}GB^2 + \frac{c}{a + b + c}GC^2 \\
    &= \frac{1}{9(a + b + c)}\left[2ab(a + b + c) + 2ac(a + b + c) + 2bc(a + b + c) - 6abc - (a^3 + b^3 + c^3)\right].
\end{aligned}$$

Nhưng dễ thấy:

$$a^3 + b^3 + c^3 = (a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc) + 3abc, \tag{9}$$

nên

$$S_1 = \frac{2(ab + ac + bc)}{9} - \frac{a^2 + b^2 + c^2 - ab - ac - bc}{9} - \frac{abc}{a + b + c} = \frac{1}{9}\left(3ab + 3ac + 3bc - a^2 - b^2 - c^2\right) - 2Rr \quad \text{(theo (8))}.$$

Vậy:

$$GI^2 = \frac{1}{9}\left(3ab + 3ac + 3bc - a^2 - b^2 - c^2\right) - 4Rr. \tag{10}$$

### 3) Tính $HI^2$

Theo (6) có:

$$HI^2 = \frac{a}{a + b + c}HA^2 + \frac{b}{a + b + c}HB^2 + \frac{c}{a + b + c}HC^2 - \frac{ab}{(a + b + c)^2}AB^2 - \frac{ac}{(a + b + c)^2}AC^2 - \frac{bc}{(a + b + c)^2}BC^2.$$

Ta cần xác định $HA^2, HB^2, HC^2$. Dựng $\triangle A'B'C'$ có các cạnh song song với các cạnh tương ứng và đi qua các đỉnh của $\triangle ABC$.

Do các tứ giác $ACBC'$, $ABCB'$ là các hình bình hành nên $AC' = AB' = BC$ và $HA \perp B'C'$.

Vì vậy dễ dàng thấy $H$ là tâm đường tròn ngoại tiếp $\triangle A'B'C'$ với bán kính $R'$. Có $\triangle A'B'C' \sim \triangle ABC \Rightarrow R'/R = B'C'/BC \Rightarrow R' = 2R$.

Từ đó $HA^2 = R'^2 - C'A^2 = 4R^2 - a^2$.

Tương tự $HB^2 = 4R^2 - b^2$; $HC^2 = 4R^2 - c^2$.

Vậy theo (7) và (8) ta có:

$$\begin{aligned}
HI^2 &= \frac{a}{a + b + c}(4R^2 - a^2) + \frac{b}{a + b + c}(4R^2 - b^2) + \frac{c}{a + b + c}(4R^2 - c^2) - 2Rr \\
     &= 4R^2 - 2Rr - \frac{a^3 + b^3 + c^3}{a + b + c} \\
     &= 4R^2 - 2Rr - (a^2 + b^2 + c^2 - ab - ac - bc) - \frac{3abc}{a + b + c} \quad \text{(theo (9))}.
\end{aligned}$$

Vậy theo (8) ta có:

$$HI^2 = 4R^2 - 8Rr - (a^2 + b^2 + c^2 - ab - ac - bc). \tag{11}$$

### 4) Tính $OG^2, GH^2, OH^2$

Để xác định $OG^2$, ta đặt ở $A, B, C$ cùng một khối lượng $1$, theo nhận xét trên thì trọng tâm $G$ của $\triangle ABC$ chính là trọng tâm của hệ $3$ chất điểm $A, B, C$. Từ đó theo (6) ta có:

$$OG^2 = \frac{OA^2}{3} + \frac{OB^2}{3} + \frac{OC^2}{3} - \frac{AB^2}{9} - \frac{AC^2}{9} - \frac{BC^2}{9}.$$

Vậy

$$OG^2 = R^2 - \frac{a^2 + b^2 + c^2}{9}.$$

Theo đường thẳng Ơle, ta có $GH = 2OG$; $OH = 3OG$. Vậy:

$$GH^2 = 4R^2 - \frac{4(a^2 + b^2 + c^2)}{9}, \qquad OH^2 = 9R^2 - (a^2 + b^2 + c^2). \tag{12}$$

## Hệ quả

Trong tam giác $ABC$ ta có:

**1)**

$$9R^2 \ge a^2 + b^2 + c^2 \ge ab + ac + bc \ge 18Rr. \tag{13}$$

*Chứng minh:* Từ (12) $\Rightarrow a^2 + b^2 + c^2 \le 9R^2$. Từ $(a - b)^2 + (a - c)^2 + (b - c)^2 \ge 0 \Rightarrow a^2 + b^2 + c^2 \ge ab + ac + bc$. Lại theo (10):

$$3ba + 3bc + 3ac - a^2 - b^2 - c^2 \ge 36Rr.$$

Nhưng do $ab + ac + bc - a^2 - b^2 - c^2 \le 0$ nên:

$$2ab + 2ac + 2bc \ge 3ba + 3bc + 3ac - a^2 - b^2 - c^2 \ge 36Rr \Rightarrow ab + ac + bc \ge 18Rr.$$

Tóm lại ta có (13).

**2)**
- a) $2IO \ge HI$
- b) $\sqrt{2}IO \ge GI$
- c) $2IO \ge GH$
- d) $IO \ge OG$
- e) $3IO \ge OH$
- f) $3GH^2 - 2IH^2 + 6IG^2 - 4IO^2 = 0$.

*Giải.* Theo các công thức tính $GH^2, IH^2, IG^2, IO^2$ ta có:

$$\begin{aligned}
\alpha GH^2 + \beta IH^2 + \gamma IG^2 + \omega IO^2 &= (4\alpha + 4\beta + \omega)R^2 - 2Rr(4\beta + 2\gamma + \omega) \\
&\quad + \left(\beta + \frac{\gamma}{3}\right)(ab + ac + bc) - (a^2 + b^2 + c^2)\left(\frac{4\alpha}{9} + \beta + \frac{\gamma}{9}\right). \tag{14}
\end{aligned}$$

- a) Cho $\alpha = 0,\; \gamma = 0,\; \beta = -1,\; \omega = 4$, từ (14) có:
  $$4IO^2 - IH^2 = a^2 + b^2 + c^2 - ab - bc - ac \ge 0 \quad \text{(theo (13))}.$$
- b) Cho $\alpha = \beta = 0,\; \gamma = -1,\; \omega = 2$, từ (14) có:
  $$2IO^2 - GI^2 = 2R^2 - \frac{ab + ac + bc}{3} + \frac{a^2 + b^2 + c^2}{9} = \frac{(18R^2 - 2ab - 2ac - 2bc) + (a^2 + b^2 + c^2 - ab - ac - bc)}{9} \ge 0 \quad \text{(theo (13))}.$$
- c) Cho $\alpha = -1,\; \beta = \gamma = 0,\; \omega = 4$, từ (14) có:
  $$4IO^2 - GH^2 = -8Rr + \frac{4}{9}(a^2 + b^2 + c^2) \ge 0 \quad \text{(theo (13))}.$$
- d) và e) Theo đường thẳng Ơle có $GH = 2GO$, $GH = \frac{2}{3}OH$. Vậy từ c) ta có $OI \ge OG$ và $3IO \ge OH$.
- f) Thay $\alpha = 3,\; \beta = -2,\; \gamma = 6,\; \omega = -4$ vào (14) ta có ngay kết luận.

Các bạn có thể suy diễn tiếp các tính chất lý thú khác từ các kết quả ở trên. Để giải ví dụ 2, các phương pháp khác đều gặp nhiều khó khăn hoặc bị bế tắc. Phương pháp dùng khái niệm trọng tâm có ưu điểm trong nhiều bài toán tính toán và chứng minh. Ưu điểm cơ bản của phương pháp này là việc xác định các khối lượng thích hợp sẽ cho lời giải ngắn gọn và mở rộng phạm vi ứng dụng linh hoạt cho nhiều bài toán.

<p style="text-align:right"><strong>TẠ VĂN TỰ</strong></p>

> **THÔNG BÁO**
>
> Báo *Toán học và Tuổi trẻ* từ số 1 năm 1982 sẽ được bán theo giá mới là $1$ đồng một tờ.
