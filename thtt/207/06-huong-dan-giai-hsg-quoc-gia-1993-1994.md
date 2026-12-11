---
layout: thtt_article
title: "Hướng dẫn giải các bài toán thi chọn học sinh giỏi toán PTTH quốc gia (bảng A) năm học 1993 – 1994"
slug: "06-huong-dan-giai-hsg-quoc-gia-1993-1994"
section: "Thi chọn học sinh giỏi"
author: "Nguyễn Việt Hải – Nguyễn Khắc Minh"
issue: 207
month: "9"
year: 1994
magazine_pages: "12–14, Bìa 3"
pages: "12–14, Bìa 3"
lang: vi
permalink: /thtt/207/06-huong-dan-giai-hsg-quoc-gia-1993-1994/
---

## I. Đề thi

### Ngày thi thứ nhất (02-3-1994)

**Bài 1:** Giải hệ phương trình:

$$\begin{cases}
x^3 + 3x - 3 + \ln(x^2 - x + 1) = y \\
y^3 + 3y - 3 + \ln(y^2 - y + 1) = z \\
z^3 + 3z - 3 + \ln(z^2 - z + 1) = x
\end{cases}$$

**Bài 2:** Xét tam giác $ABC$. Gọi $A'$ là điểm đối xứng với $A$ qua đường thẳng $BC$; $B'$ là điểm đối xứng với $B$ qua đường thẳng $CA$; $C'$ là điểm đối xứng với $C$ qua đường thẳng $AB$. Hãy tìm điều kiện cần và đủ về dạng của tam giác $ABC$ để tam giác $A'B'C'$ là tam giác đều.

**Bài 3:** Cho số thực $a$ thuộc khoảng $(0; 1)$. Xét dãy số $\{x_n\}_{n=0}^{\infty}$ được xác định bởi:

$$x_0 = a, \qquad x_n = \frac{4}{\pi^2}\left(\arccos x_{n-1} + \frac{\pi}{2}\right)\arcsin x_{n-1} \qquad \forall n = 1, 2, 3, \dots$$

Chứng minh rằng dãy $\{x_n\}_{n=0}^{\infty}$ có giới hạn hữu hạn khi $n$ dẫn tới $\infty$. Hãy tìm giới hạn đó.

### Ngày thi thứ hai (03-3-1994)

**Bài 4:** Tại đỉnh $A_0$ của đa giác lồi $A_0A_1A_2\dots A_n$ ($n \ge 3$) người ta đặt $n$ viên bi. Thực hiện việc chuyển chỗ các viên bi theo cách sau: mỗi lần lấy một viên bi ở $A_i$ rồi đặt nó vào một đỉnh kề $A_i$ và đồng thời lấy một viên bi ở $A_j$ rồi đặt nó vào một đỉnh kề $A_j$, với $i, j \in \{0, 1, 2, \dots, n\}$ (có thể $i = j$).

Hãy tìm tất cả các giá trị của $n$ sao cho sau một số hữu hạn lần thực hiện việc chuyển bi nói trên một cách thích hợp thì ở mỗi đỉnh $A_1, A_2, \dots, A_n$ đều có một viên bi.

**Bài 5:** Cho mặt cầu $(\mathcal{E})$ tâm $O$ bán kính $R$ ($R > 0$). Cho hai mặt phẳng $(P), (Q)$ vuông góc với nhau, cùng đi qua tâm $O$ và cắt mặt cầu $(\mathcal{E})$ lần lượt theo các đường tròn $(T_P), (T_Q)$.

Tìm quỹ tích trực tâm của các tứ diện trực tâm $ABCD$ mà tam giác $BCD$ nội tiếp đường tròn $(T_P)$ và đỉnh $A$ nằm trên đường tròn $(T_Q)$.

*(Tứ diện trực tâm là tứ diện có bốn đường cao đồng quy tại một điểm gọi là trực tâm của tứ diện.)*

**Bài 6:** Hỏi có tồn tại hay không các đa thức $P(x), Q(x), T(x)$ thỏa mãn đồng thời các điều kiện sau:

1. Tất cả các hệ số của $P(x), Q(x)$ và $T(x)$ đều là các số nguyên dương.
2. $T(x) = (x^2 - 3x + 3)P(x) = \left(\dfrac{x^2}{20} - \dfrac{x}{15} + \dfrac{1}{12}\right)Q(x)$.

---

## II. Hướng dẫn giải

### Bài 1

Điều kiện có nghĩa: $x, y, z \in \mathbb{R}$.

Xét hàm $f(t) = t^3 + 3t - 3 + \ln(t^2 - t + 1)$ trên $\mathbb{R}$. Viết lại hệ dưới dạng:

$$\begin{cases} f(x) = y \\ f(y) = z \\ f(z) = x \end{cases} \iff \begin{cases} f(x) = y \\ f(y) = z \\ f(f(f(x))) = x \quad (1) \end{cases} \qquad (I)$$

Có:

$$f'(t) = 3t^2 + \frac{3t^2 - t + 2}{t^2 - t + 1} > 0 \qquad \forall t \in \mathbb{R} \implies f(t) \text{ đồng biến trên } \mathbb{R}.$$

Từ đó dễ dàng chứng minh được:

$$(1) \iff f(x) = x \iff x^3 + 2x - 3 + \ln(x^2 - x + 1) = 0. \qquad (2)$$

Xét hàm $g(x) = x^3 + 2x - 3 + \ln(x^2 - x + 1)$ trên $\mathbb{R}$. Có:

$$g'(x) = 3x^2 + \frac{2x^2 + 1}{x^2 - x + 1} > 0 \qquad \forall x \in \mathbb{R} \implies g(x) \text{ đồng biến trên } \mathbb{R}.$$

Mà $g(1) = 0$, nên suy ra $(2) \iff x = 1$, và do vậy:

$$(I) \iff x = y = z = 1.$$

---

### Bài 2

Đặt $AB = c, BC = a, CA = b$. Kí hiệu $\widehat{BAC}, \widehat{ACB}, \widehat{CBA}$ lần lượt bởi $A, C, B$. Kí hiệu $(\overrightarrow{OX}, \overrightarrow{OY})$ là góc có hướng tạo bởi tia $OX$ và tia $OY$. Có $BC' = B'C = a$; $CA' = AC' = b$; $AB' = A'B = c$; và

$$(\overrightarrow{AB'}, \overrightarrow{AC'}) = 3(\overrightarrow{AC}, \overrightarrow{AB}); \quad (\overrightarrow{BC'}, \overrightarrow{BA'}) = 3(\overrightarrow{BA}, \overrightarrow{BC}); \quad (\overrightarrow{CB'}, \overrightarrow{CA'}) = 3(\overrightarrow{CA}, \overrightarrow{CB}).$$

Suy ra $\cos \widehat{B'AC'} = \cos 3A$; $\cos \widehat{C'BA'} = \cos 3B$; $\cos \widehat{A'BC'} = \cos 3C$. *(Lưu ý góc ở $C$ là $\cos \widehat{A'CB'} = \cos 3C$.)*

Áp dụng định lí hàm số cosin cho $\triangle CA'B'$ ta được:

$$\begin{aligned}
A'B'^2 &= a^2 + b^2 - 2ab\cos 3C \\
&= c^2 + 2ab\cos C - 2ab\cos 3C \\
&= c^2 + 8ab\cos C \cdot \sin^2 C \\
&= \frac{c^2}{R^2}(R^2 + a^2 + b^2 - c^2) \qquad (3)
\end{aligned}$$

($R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$).

Tương tự, có:

$$B'C'^2 = \frac{a^2}{R^2}(R^2 + b^2 + c^2 - a^2); \qquad C'A'^2 = \frac{b^2}{R^2}(R^2 + c^2 + a^2 - b^2).$$

Từ đó $\triangle A'B'C'$ đều khi và chỉ khi:

$$a^2(R^2 + b^2 + c^2 - a^2) = b^2(R^2 + c^2 + a^2 - b^2) = c^2(R^2 + a^2 + b^2 - c^2)$$

$$\iff \begin{cases} (a^2 - b^2)(R^2 + c^2 - a^2 - b^2) = 0 \\ (b^2 - c^2)(R^2 + a^2 - b^2 - c^2) = 0 \end{cases}$$

$$\iff \left[\begin{aligned}
&\triangle ABC \text{ đều} \\
&\triangle ABC \text{ cân có góc ở đỉnh bằng } 30^\circ \\
&\triangle ABC \text{ cân có góc ở đỉnh bằng } 150^\circ.
\end{aligned}\right.$$

*Chú ý:* Có thể thu được $(3)$ từ các hệ thức $A'B'^2 = (\overrightarrow{A'B'})^2$, $\overrightarrow{A'B'} = \overrightarrow{AB} + \overrightarrow{BB'} + \overrightarrow{A'A}$ và $(\overrightarrow{BB'}, \overrightarrow{A'A}) = (\overrightarrow{CA}, \overrightarrow{CB})$.

---

### Bài 3

Viết lại công thức xác định dãy dưới dạng:

$$x_n = 1 - \frac{4}{\pi^2}\arccos^2 x_{n-1}. \qquad (4)$$

Từ đó dễ thấy $x_n \in (0, 1)$ với mọi $n \in \mathbb{N}$.

Với mỗi $n \in \mathbb{N}$ đặt $t_n = \arccos x_n$, có $t_n \in \left(0, \dfrac{\pi}{2}\right)$ với mọi $n \in \mathbb{N}$. Hơn nữa, từ $(4)$ có:

$$\cos t_n = 1 - \frac{4}{\pi^2}t_{n-1}^2 \iff t_n = 2\arcsin\left(\frac{\sqrt{2}}{\pi}t_{n-1}\right).$$

Xét hàm $f(t) = 2\arcsin\left(\dfrac{\sqrt{2}}{\pi}t\right) - t$ trên $\left[0, \dfrac{\pi}{2}\right]$, có bảng biến thiên (với $t_0 = \dfrac{\sqrt{\pi^2 - 8}}{\sqrt{2}}$):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-08-hsg-bai3-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm f(t) trên [0, pi/2]">
  <figcaption>Bảng biến thiên của $f(t)$ với $t_0 = \dfrac{\sqrt{\pi^2 - 8}}{\sqrt{2}}$</figcaption>
</figure>

Mà $f(0) = f\left(\dfrac{\pi}{2}\right) = 0$ nên suy ra $f(t) \le 0$ với mọi $t \in \left[0, \dfrac{\pi}{2}\right]$ và $f(t) = 0 \iff t = 0,\; t = \dfrac{\pi}{2}$ $(5)$.

Từ đó $t_{n+1} - t_n = f(t_n) < 0$ với mọi $n \in \mathbb{N} \implies$ dãy $\{t_n\}$ đơn điệu giảm và bị chặn dưới bởi $0 \implies \exists \lim_{n \to \infty} t_n$ và $\exists \lim_{n \to \infty} x_n$.

Đặt $\lim_{n \to \infty} t_n = \alpha$, có $0 \le \alpha < \dfrac{\pi}{2}$ và $\alpha = 2\arcsin\left(\dfrac{\sqrt{2}}{\pi}\alpha\right)$. Kết hợp với $(5)$ suy ra $\alpha = 0$, và do đó $\lim_{n \to \infty} x_n = 1$.

---

### Bài 4

Dễ thấy $n = 2k$ ($k \in \mathbb{N}^*, k \ge 2$) thỏa mãn yêu cầu của đề bài.

- Xét $n = 2k + 1$, $k \in \mathbb{N}^*$. Tô các đỉnh $A_0, A_1, \dots, A_{2k+1}$ bởi hai màu X (xanh), Đ (đỏ) sao cho $A_0$ được tô bởi màu Đ và với mỗi $i = 0, 1, 2, \dots, 2k+1$ đỉnh $A_i$ có màu khác với màu của đỉnh kề với nó. Nhận thấy: Trong mỗi lần chuyển bi, mỗi bi đều được chuyển từ đỉnh có màu này sang đỉnh có màu kia. Do vậy, sau mỗi lần chuyển bi, tổng số bi có tại tất cả các đỉnh được tô bởi màu X không thay đổi tính chẵn, lẻ. Suy ra có thể xếp được vào mỗi đỉnh $A_1, A_2, \dots, A_{2k+1}$ một bi chỉ khi $k + 1 \equiv 0 \pmod 2$, hay $n \equiv 3 \pmod 4$.

Ngược lại, với $n = 4m + 3$, $m \in \mathbb{N}$, thực hiện việc chuyển bi, chẳng hạn, theo phương án:

- Lần lượt, với mỗi $l = \overline{1, 2m+1}$ ở bước thứ $l$ ta làm như sau: Lấy $2$ bi ở $A_0$ rồi chuyển chúng tuần tự qua các đỉnh $A_1, A_2, \dots$ tới đỉnh $A_{2l}$ thì dừng lại. Sau bước thứ $2m+1$, tại đỉnh $A_0$ sẽ có $1$ bi, tại mỗi đỉnh $A_2, A_4, \dots, A_{4m+2}$ đều có $2$ bi, còn tại các đỉnh $A_1, A_3, \dots, A_{4m+3}$ đều không có bi.
- Tiếp theo, lần lượt với mỗi $l = \overline{1, m+1}$ ở bước thứ $l$ ta làm như sau: Lấy $1$ bi ở $A_{4l}$ chuyển sang $A_{4l-1}$ và đồng thời lấy $1$ bi ở $A_{4l-2}$ chuyển sang $A_{4l-3}$ (quy ước coi $A_0$ là $A_{4m+4}$). Sau bước thứ $m+1$, tại mỗi đỉnh $A_1, A_2, \dots, A_{4m+3}$ sẽ có $1$ bi.

**Tóm lại:** Tất cả các giá trị $n \ge 3$ cần tìm là $n \not\equiv 1 \pmod 4$.

---

### Bài 5

Gọi $M, N$ là hai giao điểm của $(T_P)$ và $(T_Q)$. Gọi $H_0$ là hình chiếu vuông góc của $A$ trên $(P)$.

- Trước hết, hãy chứng minh: $H$ là trực tâm của tứ diện $ABCD$ thỏa mãn đề bài $\iff H$ là trung điểm của $AH_0$, với $A \in (T_Q) \setminus \{M, N\}$ $(*)$.
- Từ đó: Quỹ tích cần tìm chính là quỹ tích trung điểm $H$ của $AH_0$ khi $A$ chạy trên $(T_Q) \setminus \{M, N\}$.

Trong $(Q)$, xét hệ trục tọa độ trực chuẩn $Oxy$ có trục hoành nằm trên đường thẳng $MN$. Trong hệ trục $Oxy$, đường tròn $(T_Q)$ có phương trình:

$$x^2 + y^2 = R^2. \qquad (6)$$

Gọi $(x, y)$ là tọa độ của $A$. Khi đó $H(x', y')$ là trung điểm của $AH_0$ khi và chỉ khi $x' = x$ và $y' = \dfrac{1}{2}y$. Bởi vậy, từ $(6)$ suy ra: $H(x', y')$ là trung điểm của $AH_0$, với $A \in (T_Q) \setminus \{M, N\}$, khi và chỉ khi $x'^2 + 4y'^2 = R^2$ và $y' \ne 0$.

Vậy quỹ tích cần tìm là $(E) \setminus \{M, N\}$, với $(E)$ là elip vẽ trong $(Q)$, tâm $O$, trục lớn là $MN$ và các bán trục là $R, \dfrac{R}{2}$.

*Chú ý:* Có thể chứng minh $(*)$ theo nhiều cách.

---

### Bài 6

Viết lại đẳng thức của đề bài dưới dạng:

$$60T(x) = 60(x^2 - 3x + 3)P(x) = (3x^2 - 4x + 5)Q(x). \qquad (7)$$

Do các đa thức $60(x^2 - 3x + 3)$ và $(3x^2 - 4x + 5)$ vô nghiệm nên chúng nguyên tố cùng nhau. Vì vậy, từ $(7)$ suy ra: *Tồn tại $P(x), Q(x), T(x)$ thỏa mãn các điều kiện của đề bài $\iff$ Tồn tại đa thức $S(x)$ sao cho $(3x^2 - 4x + 5)S(x)$, $60(x^2 - 3x + 3)S(x)$ và $(3x^2 - 4x + 5)(x^2 - 3x + 3)S(x)$ đều là các đa thức với hệ số nguyên dương.*

Xét đa thức $(x + 1)^n$:

1. Chọn $n$ sao cho $P_1(x) = (3x^2 - 4x + 5)(x + 1)^n$ là đa thức với hệ số nguyên dương. Có:

$$P_1(x) = 3x^{n+2} + (3C_n^1 - 4)x^{n+1} + \sum_{k=1}^{n-1}\left(3C_n^{k+1} - 4C_n^k + 5C_n^{k-1}\right)x^{n-k+1} + (5C_n^{n-1} - 4)x + 5.$$

- Dễ thấy $3C_n^1 - 4$ và $5C_n^{n-1} - 4$ nguyên dương với mọi $n \ge 2$.
- Hệ số của $x^{n-k+1}$ nguyên dương với mọi $k = \overline{1, n-1}$ khi và chỉ khi:

$$3C_n^{k+1} - 4C_n^k + 5C_n^{k-1} > 0 \quad \forall k = \overline{1, n-1}$$

$$\iff 12k^2 - 2(5n - 1)k + 3n^2 - n - 4 > 0 \quad \forall k = \overline{1, n-1}. \qquad (8)$$

Điều kiện đủ để có $(8)$ là:

$$\Delta_k = 11n^2 - 2n - 49 > 0 \quad \text{(sai dấu: cần } \Delta'_k = (5n-1)^2 - 12(3n^2-n-4) = -11n^2 + 2n + 49 < 0\text{, tức } 11n^2 - 2n - 49 > 0\text{)} \qquad (9).$$

Dễ thấy có $(9)$ với mọi $n \ge 3$. Như vậy, với mọi $n \ge 3$ thì $P_1(x)$ là đa thức với hệ số nguyên dương.

2. Bằng cách tương tự sẽ có: với mọi $n \ge 15$ thì $Q_1(x) = (x^2 - 3x + 3)(x + 1)^n$ là đa thức với hệ số nguyên dương.
3. Từ các kết quả của 1) và 2) suy ra $S(x) = (x + 1)^{18}$ thỏa mãn các điều kiện đã đặt ra ở trên.

Vậy câu trả lời của bài toán là **có**, và các đa thức $P(x), Q(x), T(x)$ chẳng hạn là:

$$\begin{aligned}
P(x) &= (3x^2 - 4x + 5)(x + 1)^{18}, \\
Q(x) &= 60(x^2 - 3x + 3)(x + 1)^{18}, \\
T(x) &= (x^2 - 3x + 3)(3x^2 - 4x + 5)(x + 1)^{18}.
\end{aligned}$$

*Chú ý:* Bài toán còn có thể được giải một cách "du kích" như sau: xuất phát từ nhận xét

$$(x^2 - 3x + 3)(x^2 + 3x + 3)(x^4 + 3x^2 + 9) = x^8 + 9x^4 + 81,$$

$$(3x^2 - 4x + 5)(3x^2 + 4x + 5) = 9x^4 + 14x^2 + 25,$$

có thể thấy các đa thức $P(x), Q(x), T(x)$ sau thỏa mãn các điều kiện của bài ra:

$$\begin{aligned}
P(x) &= (x^2 + 3x + 3)(x^4 + 3x^2 + 9)(9x^4 + 14x^2 + 25)R(x), \\
Q(x) &= 60(3x^2 + 4x + 5)(x^8 + 9x^4 + 81)R(x), \\
T(x) &= (x^8 + 9x^4 + 81)(9x^4 + 14x^2 + 25)R(x),
\end{aligned}$$

với $R(x) = x^{11} + x^{10} + x^9 + x^8 + x^7 + x^6 + x^5 + x^4 + x^3 + x^2 + x + 1$.

---

## III. Nhận xét *(tiếp theo ở Bìa 3)*

Theo chúng tôi, các bài toán thi năm nay mang "màu sắc chuyên" ít hơn so với các bài toán thi của những năm trước. Để đạt được điểm từ trung bình trở lên chỉ đòi hỏi các thí sinh nắm vững các kiến thức cơ bản và biết cách vận dụng chúng với mức độ linh hoạt tương đương với mức cần có để giải được các bài toán "\*" trong các SGK phổ thông hiện nay. Tuy vậy, nhìn chung, tình hình làm bài của các thí sinh không được khả quan như mong đợi. Xin nêu ra đây một số con số thống kê để bạn đọc tham khảo:

| Bài | $t_1$ | $t_2$ | $t_3$ |
| :---: | :---: | :---: | :---: |
| **1** | 51% | 42% | 21% |
| **2** | 13% | 68% | 41% |
| **3** | 5% | 92% | — |
| **4** | 12,5% | 72% | 46% |
| **5** | 11% | 69% | 48% |
| **6** | 3% | — | 97% |

Ở đây:
- $t_1$ — Tỉ lệ thí sinh đạt điểm tối đa và xấp xỉ tối đa.
- $t_2$ — Tỉ lệ thí sinh đạt dưới một nửa số điểm tối đa.
- $t_3$ — Tỉ lệ thí sinh được từ $0$ đến $1$ điểm.
