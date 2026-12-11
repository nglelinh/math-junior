---
layout: thtt_article
title: "Các bài toán thi học sinh giỏi Toán THPT toàn quốc năm 1995 (Bảng B)"
slug: "03-cac-bai-toan-thi-hsg-toan-thpt-toan-quoc-1995"
section: "Đề thi học sinh giỏi"
author: "Nguyễn Khắc Minh"
issue: 221
month: "11"
year: 1995
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/221/03-cac-bai-toan-thi-hsg-toan-thpt-toan-quoc-1995/
---

## I. Đề thi

### Ngày thứ nhất (02-3-1995)

**Bài 1.** Cho đường tròn tâm $I$ bán kính $R > 0$ và một điểm $A$ cố định trên đường tròn. Xét các dây cung $BC$ của đường tròn thỏa mãn điều kiện:

$$AB^2 + AC^2 - BC^2 = k,$$

với $k$ là số cho trước. Tìm quỹ tích các trung điểm $M$ của $BC$ (biện luận hình dạng quỹ tích theo $k$ và $R$).

**Bài 2.** Giải phương trình:

$$2x^2 - 11x + 21 - 3\sqrt[3]{4x - 4} = 0.$$

**Bài 3.** Dãy số $\{a_n\}$, $n \in \mathbb{N}$, được xác định như sau: $a_0 = 2$ và $a_{n+1} = 5a_n + \sqrt{24a_n^2 - 96}$ với mọi $n = 0, 1, 2, \dots$.

1. Tìm công thức của số hạng tổng quát $a_n$ theo $n$.
2. Chứng minh rằng $a_n \ge 2\cdot 5^n$ với mọi $n \in \mathbb{N}$.

### Ngày thứ hai (03-3-1995)

**Bài 4.** Cho số nguyên $n$ với $2000 \le n \le 2095$. Đặt:

$$a = \sum_{k=1995}^n \frac{1}{k} \quad \text{và} \quad b = \frac{n + 1}{1995}.$$

Hãy tìm phần nguyên của số $b^{1/a}$.

**Bài 5.** Cho mặt cầu tâm $I$ và hai điểm $P, Q$ cố định sao cho điểm $P$ nằm bên trong mặt cầu và điểm $Q$ khác điểm $I$. Với mỗi hình tứ diện $ABCD$ nội tiếp mặt cầu đó và nhận $P$ làm trọng tâm, gọi $A'$ là hình chiếu vuông góc của điểm $Q$ trên mặt phẳng tiếp xúc với mặt cầu tại $A$.

Chứng minh rằng trọng tâm của các hình tứ diện $A'BCD$ luôn nằm trên một mặt cầu cố định.

**Bài 6.** Hỏi từ các chữ số $1, 2, 3, 4, 5$ có thể lập được bao nhiêu số có $10$ chữ số thỏa mãn đồng thời các điều kiện sau:

1. Trong mỗi số, mỗi chữ số có mặt đúng $2$ lần.
2. Trong mỗi số, hai chữ số giống nhau không đứng cạnh nhau.

---

## II. Lời giải, Hướng dẫn giải

### Bài 1 *(Lời giải tóm tắt. Bạn đọc tự vẽ hình)*

Gọi $J$ là trung điểm của $AI$. Ta có:

$$\begin{aligned}
AB^2 + AC^2 - BC^2 = k &\Leftrightarrow 2AM^2 - \frac{BC^2}{2} = k \\
&\Leftrightarrow 2(AM^2 - BM^2) = k \Leftrightarrow AM^2 + IM^2 - R^2 = \frac{k}{2} \\
&\Leftrightarrow 2JM^2 - \frac{R^2}{2} = \frac{k}{2} \Leftrightarrow JM^2 = \frac{1}{4}(R^2 + k).
\end{aligned}$$

Suy ra $M$ là điểm thỏa mãn các điều kiện của đề bài khi và chỉ khi:

$$\begin{cases} M \text{ nằm trong đường tròn } (I, R), \\ JM^2 = \dfrac{1}{4}(R^2 + k). \end{cases} \tag{1}$$

Vì vậy:

- Nếu $k < -R^2$ thì quỹ tích cần tìm là tập điểm rỗng.
- Nếu $k = -R^2$ thì quỹ tích cần tìm là tập gồm duy nhất điểm $J$.
- Nếu $k > -R^2$ thì $(1) \Leftrightarrow M$ nằm trong đường tròn $(I, R)$ và $M \in$ đường tròn $(J, r)$, với $r = \dfrac{1}{2}\sqrt{R^2 + k}$. Từ đó dễ thấy:
  - Nếu $k \ge 8R^2$ ($\Leftrightarrow r \ge \dfrac{3}{2}R$) thì quỹ tích cần tìm là tập điểm rỗng.
  - Nếu $0 < k < 8R^2$ ($\Leftrightarrow \dfrac{R}{2} < r < \dfrac{3}{2}R$) thì quỹ tích cần tìm là cung tròn $\wideparen{EDF}$ của đường tròn $(J, r)$ bỏ đi hai điểm $E, F$; ở đây $E, F$ là các giao điểm của đường tròn $(J, r)$ với đường tròn $(I, R)$, còn $D$ là giao điểm của đường tròn $(J, r)$ với tia $AI$.
  - Nếu $k = 0$ ($\Leftrightarrow r = \dfrac{R}{2}$) thì quỹ tích cần tìm là đường tròn $(J, r)$ bỏ đi điểm $A$.
  - Nếu $-R^2 < k < 0$ ($\Leftrightarrow r < \dfrac{R}{2}$) thì quỹ tích cần tìm là đường tròn $(J, r)$.

### Bài 2

Điều kiện có nghĩa: $x \in \mathbb{R}$.

Đặt $\sqrt[3]{4x - 4} = t$ (2). Khi đó $x = \dfrac{t^3 + 4}{4}$ và $x^2 = \dfrac{t^6 + 8t^3 + 16}{16}$.

Từ phương trình đã cho ta có phương trình (ẩn $t$):

$$\frac{1}{8}(t^6 + 8t^3 + 16) - \frac{11}{4}(t^3 + 4) + 21 - 3t = 0$$

$$\Leftrightarrow t^6 - 14t^3 - 24t + 96 = 0$$

$$\Leftrightarrow (t - 2)^2(t^4 + 4t^3 + 12t^2 + 18t + 24) = 0$$

$$\Leftrightarrow (t - 2)^2\bigl[(t^2 + 2t)^2 + 8t^2 + 18t + 24\bigr] = 0. \tag{3}$$

Dễ thấy $8t^2 + 18t + 24 > 0$ với mọi $t$. Do đó:

$$(3) \Leftrightarrow (t - 2)^2 = 0 \Leftrightarrow t = 2. \tag{4}$$

Thay (4) vào (2) ta được $\sqrt[3]{4x - 4} = 2 \Leftrightarrow x = 3$. Vậy phương trình đã cho có duy nhất nghiệm $x = 3$.

### Bài 3

1) Với mọi $n \in \mathbb{N}$ ta có:

$$a_{n+1} = 5a_n + \sqrt{24a_n^2 - 96} \Leftrightarrow (a_{n+1} - 5a_n)^2 = 24a_n^2 - 96 \Leftrightarrow a_n^2 - 10a_{n+1}a_n + a_{n+1}^2 + 96 = 0. \tag{5}$$

Từ (5) lại có:

$$a_{n+2}^2 - 10a_{n+1}a_{n+2} + a_{n+1}^2 + 96 = 0, \quad \forall n \in \mathbb{N}. \tag{6}$$

Dễ thấy dãy $\{a_n\}$ là dãy tăng thực sự. Vì vậy, từ (5) và (6) suy ra với mọi $n \in \mathbb{N}$ ta luôn có $\{a_n, a_{n+2}\}$ là tập nghiệm của phương trình (ẩn $t$): $t^2 - 10a_{n+1}t + a_{n+1}^2 + 96 = 0$. Do đó, theo định lí Vi-ét, ta có:

$$a_{n+2} + a_n = 10a_{n+1} \quad \forall n \in \mathbb{N}, \quad \text{hay} \quad a_{n+2} - 10a_{n+1} + a_n = 0 \quad \forall n \in \mathbb{N}.$$

Suy ra dãy $\{a_n\}$ có phương trình đặc trưng $x^2 - 10x + 1 = 0$. Dễ thấy phương trình trên có hai nghiệm là $x_1 = 5 - 2\sqrt{6}$ và $x_2 = 5 + 2\sqrt{6}$. Từ đó $a_n = C_1(5 - 2\sqrt{6})^n + C_2(5 + 2\sqrt{6})^n$. Cho $n = 0$ và $n = 1$ ta được:

$$\begin{cases} C_1 + C_2 = 2, \\ (5 - 2\sqrt{6})C_1 + (5 + 2\sqrt{6})C_2 = 10 \end{cases} \Leftrightarrow C_1 = C_2 = 1.$$

Vậy số hạng tổng quát $a_n$ của dãy $\{a_n\}$ là:

$$a_n = (5 - 2\sqrt{6})^n + (5 + 2\sqrt{6})^n.$$

2) Chứng minh bằng phương pháp quy nạp theo $n$. Với $n = 0$, có $a_0 = 2 = 2\cdot 5^0$. Giả sử đã có bất đẳng thức cần chứng minh với $n = k$. Khi đó:

$$a_{k+1} = 5a_k + \sqrt{24a_k^2 - 96} \ge 5a_k \ge 2\cdot 5^{k+1},$$

nghĩa là ta cũng có bất đẳng thức cần chứng minh với $n = k + 1$. Vậy theo nguyên lí quy nạp, $a_n \ge 2\cdot 5^n$ với mọi $n \in \mathbb{N}$.

### Bài 4

Đặt $n = 1995 + m$, với $5 \le m \le 100$. Khi đó:

$$a = \sum_{k=1995}^{1995+m} \frac{1}{k} \quad \text{và} \quad b = 1 + \frac{m + 1}{1995}.$$

Dễ thấy $\dfrac{m + 1}{1995 + m} < a < \dfrac{m + 1}{1995}$, suy ra $\dfrac{1995}{m + 1} < \dfrac{1}{a} < \dfrac{1995 + m}{m + 1}$.

Do đó, theo tính chất của hàm mũ và theo bất đẳng thức Béc-nu-li, ta có:

$$b^{1/a} > \left(1 + \frac{m + 1}{1995}\right)^{\frac{1995}{m+1}} > 1 + \frac{m + 1}{1995}\cdot \frac{1995}{m + 1} = 2, \tag{7}$$

và:

$$\begin{aligned}
b^{1/a} &< \left(1 + \frac{m + 1}{1995}\right)^{\frac{1995+m}{m+1}} < \left(1 + \frac{m + 1}{1995}\right)\left(1 + \frac{m + 1}{1995}\right)^{\frac{1995}{m+1}} \\
&\le \left(1 + \frac{101}{1995}\right)\left(1 + \frac{m + 1}{1995}\right)^{\frac{1995}{m+1}} < 1{,}06\cdot \left(1 + \frac{m + 1}{1995}\right)^{\frac{1995}{m+1}}. \tag{8}
\end{aligned}$$

Vì hàm số $f(x) = \left(1 + \dfrac{1}{x}\right)^x$ là hàm tăng thực sự trên $(0, +\infty)$ và đồng thời $\lim_{x \to +\infty} f(x) = e$ nên $f\left(\dfrac{1995}{m + 1}\right) = \left(1 + \dfrac{m + 1}{1995}\right)^{\frac{1995}{m+1}} < e$. Kết hợp với (8) suy ra:

$$b^{1/a} < 1{,}06 \times e < 1{,}06 \times 2{,}8 < 3. \tag{9}$$

Từ (7) và (9) ta được $[b^{1/a}] = 2$.

### Bài 5 *(Bạn đọc tự vẽ hình)*

Gọi $G_1$ và $G$ lần lượt là trọng tâm của tam giác $BCD$ và tứ diện $A'BCD$. Gọi $Q_1$ là điểm sao cho $\overrightarrow{AQ_1} = \overrightarrow{IQ}$. Dễ thấy $IA \parallel QA'$, và do đó $Q_1 \in QA'$.

Xét phép vị tự $f$ tâm $G_1$ tỉ số $\dfrac{1}{4}$. Ta có $f : A \mapsto P$, $A' \mapsto G$ và $Q_1 \mapsto Q'$. Suy ra $f$ biến $\overrightarrow{AQ_1}$ thành $\overrightarrow{PQ'}$; $\overrightarrow{AA'}$ thành $\overrightarrow{PG}$; $\overrightarrow{A'Q_1}$ thành $\overrightarrow{GQ'}$.

Mà $\overrightarrow{AQ_1} = \overrightarrow{IQ}$ và $A'Q_1 \perp AA'$ nên $\overrightarrow{PQ'} = \dfrac{1}{4}\overrightarrow{IQ}$ và $\overrightarrow{GQ'} \perp \overrightarrow{PG}$. Suy ra $Q'$ cố định và $G$ nhìn đoạn $PQ'$ cố định dưới một góc vuông. Điều này cho thấy $G$ luôn nằm trên mặt cầu cố định đường kính $PQ'$.

### Bài 6 *(Hướng dẫn giải)*

Gọi $s$ là số cần tìm. Gọi $A$ là tập gồm tất cả các số có $10$ chữ số, lập được từ các chữ số $1, 2, 3, 4, 5$, thỏa mãn điều kiện 1 của đề bài. Với mỗi $i = \overline{1, 5}$ kí hiệu $A_i$ là tập gồm tất cả các số thuộc $A$ mà trong mỗi số đều có hai chữ số $i$ đứng cạnh nhau. Khi đó:

$$\begin{aligned}
s &= \left|A \setminus \bigcup_{i=1}^5 A_i\right| = |A| - \left|\bigcup_{i=1}^5 A_i\right| \\
&= |A| - \sum_{i=1}^5 |A_i| + \sum_{1 \le i_1 < i_2 \le 5} |A_{i_1} \cap A_{i_2}| - \sum_{1 \le i_1 < i_2 < i_3 \le 5} |A_{i_1} \cap A_{i_2} \cap A_{i_3}| \\
&\quad + \sum_{1 \le i_1 < i_2 < i_3 < i_4 \le 5} |A_{i_1} \cap A_{i_2} \cap A_{i_3} \cap A_{i_4}| - \left|\bigcap_{i=1}^5 A_i\right|. \tag{10}
\end{aligned}$$

Có $|A| = \dfrac{10!}{2^5}$ (11). Xét $k$ bất kì $\in \{1, 2, 3, 4, 5\}$ và xét bộ $(i_1, i_2, \dots, i_k)$ bất kì thỏa mãn $1 \le i_1 < i_2 < \dots < i_k \le 5$. Gọi $T$ là tập gồm tất cả các số có $(10 - k)$ chữ số, lập được từ các chữ số $1, 2, 3, 4, 5$, mà trong mỗi số: mỗi chữ số $i_1, i_2, \dots, i_k$ đều có mặt đúng $1$ lần, còn các chữ số khác mỗi chữ số có mặt đúng hai lần. Đặt tương ứng mỗi số $a \in A_{i_1} \cap A_{i_2} \cap \dots \cap A_{i_k}$ với số nhận được từ $a$ bằng cách bỏ đồng thời ở $a$ một chữ số $i_1$, một chữ số $i_2$, ..., một chữ số $i_k$.

Tiếp theo, hãy chứng minh tương ứng nói trên xác lập một song ánh từ $A_{i_1} \cap A_{i_2} \cap \dots \cap A_{i_k}$ đến $T$. Điều này sẽ cho ta:

$$|A_{i_1} \cap A_{i_2} \cap \dots \cap A_{i_k}| = |T| = \frac{(10 - k)!}{2^{5-k}}. \tag{12}$$

Từ (10), (11), (12) ta được:

$$s = \frac{10!}{2^5} - C_5^1\cdot \frac{9!}{2^4} + C_5^2\cdot \frac{8!}{2^3} - C_5^3\cdot \frac{7!}{2^2} + C_5^4\cdot \frac{6!}{2^1} - \frac{5!}{2^0} = 39480.$$
