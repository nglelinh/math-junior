---
layout: thtt_article
title: "Các bài toán thi học sinh giỏi THPT toàn quốc năm 1995 (Bảng A)"
slug: "06-cac-bai-toan-thi-hsg-thpt-toan-quoc-1995-bang-a"
section: "Đề thi và lời giải"
author: "Nguyễn Khắc Minh"
issue: 223
month: "01"
year: 1996
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/223/06-cac-bai-toan-thi-hsg-thpt-toan-quoc-1995-bang-a/
---

## I. Đề thi

### Ngày thi thứ nhất (02-3-1995)

**Bài 1.** Giải phương trình:
$$x^3 - 3x^2 - 8x + 40 - 8\sqrt[4]{4x + 4} = 0.$$

**Bài 2.** Dãy số $\{a_n\}$, $n \in \mathbb{N}$, được xác định như sau: $a_0 = 1$, $a_1 = 3$ và với mọi $n = 0, 1, 2, 3, \ldots$ thì:
$$a_{n+2} = \begin{cases} a_{n+1} + 9a_n & \text{nếu } n \text{ chẵn} \\ 9a_{n+1} + 5a_n & \text{nếu } n \text{ lẻ.} \end{cases}$$

Chứng minh rằng:
1) $\displaystyle\sum_{k=1995}^{2000} a_k^2$ chia hết cho $20$.
2) $a_{2n+1}$ không là số chính phương với mọi $n \in \mathbb{N}$.

**Bài 3.** Xét tam giác không đều $ABC$ với các đường cao $AD, BE, CF$. Lấy các điểm $A', B', C'$ sao cho $\overrightarrow{AA'} = k\overrightarrow{AD}$, $\overrightarrow{BB'} = k\overrightarrow{BE}$, $\overrightarrow{CC'} = k\overrightarrow{CF}$, trong đó $k$ là số thực khác không.

1) Với $k = \dfrac{2}{3}$, chứng minh rằng tam giác $A'B'C'$ đồng dạng với tam giác $ABC$ và hãy tính tỉ số đồng dạng theo các góc của tam giác $ABC$.
2) Tìm tất cả các giá trị $k \ne 0$ sao cho với mọi tam giác không đều $ABC$ ta luôn có tam giác $A'B'C'$ đồng dạng với tam giác $ABC$.

### Ngày thi thứ hai (03-3-1995)

**Bài 4.** Cho hình tứ diện $ABCD$. Gọi $A', B', C', D'$ theo thứ tự là tâm đường tròn ngoại tiếp tam giác $BCD, CDA, DAB, ABC$.

1) Chứng minh rằng: mặt phẳng đi qua $A$ vuông góc với $C'D'$, mặt phẳng đi qua $B$ vuông góc với $D'A'$, mặt phẳng đi qua $C$ vuông góc với $A'B'$, mặt phẳng đi qua $D$ vuông góc với $B'C'$ là bốn mặt phẳng cùng đi qua một điểm.
2) Nếu giao điểm của bốn mặt phẳng trên là tâm của mặt cầu ngoại tiếp hình tứ diện $ABCD$ thì hình tứ diện $ABCD$ có bắt buộc phải đều không? Vì sao?

**Bài 5.** Hãy xác định tất cả các đa thức $P(x)$ thỏa mãn điều kiện sau: Với mỗi số $a > 1995$ thì số nghiệm thực của phương trình $P(x) = a$ (mỗi nghiệm được tính với số bội của nó) bằng bậc của đa thức $P(x)$, và mỗi nghiệm thực của phương trình trên đều lớn hơn $1995$.

**Bài 6.** Cho số nguyên $n \ge 2$ và cho một đa giác đều $2n$ đỉnh. Người ta tô tất cả các đỉnh của đa giác đều đó bởi $n$ màu sao cho các điều kiện sau được đồng thời thỏa mãn:

1) Mỗi đỉnh được tô bởi một màu.
2) Mỗi màu được dùng để tô cho đúng hai đỉnh không kề nhau.

Hai cách tô màu, thỏa mãn các điều kiện trên, được gọi là tương đương nếu cách tô màu này có thể nhận được từ cách tô màu kia nhờ một phép quay quanh tâm của đa giác đều đã cho.

Hỏi có tất cả bao nhiêu cách tô màu đôi một không tương đương?

---

## II. Hướng dẫn giải – Lời giải

### Bài 1

Điều kiện có nghĩa: $x \ge -1$.

Đặt $t = \sqrt[4]{4x + 4}$ $(*)$, $t \ge 0$. Khi đó:
$$x = \frac{1}{4}(t^4 - 4),\qquad x^2 = \frac{1}{16}(t^8 - 8t^4 + 16),\qquad x^3 = \frac{1}{64}(t^{12} - 12t^8 + 48t^4 - 64).$$

Từ phương trình đã cho ta có phương trình:
$$t^{12} - 24t^8 + 16t^4 - 512t + 2816 = 0$$
$$\Leftrightarrow (t - 2)^2\left(t^{10} + 4t^9 + 12t^8 + 32t^7 + 56t^6 + 96t^5 + 160t^4 + 256t^3 + 400t^2 + 576t + 704\right) = 0$$
$$\Leftrightarrow t = 2 \quad (\text{vì } t \ge 0).$$

Từ đó ta được: $\sqrt[4]{4x + 4} = 2 \Leftrightarrow x = 3$. Kết hợp với điều kiện có nghĩa suy ra phương trình đã cho có duy nhất nghiệm $x = 3$. $\blacksquare$

### Bài 2

**1)** Với mỗi $n \in \mathbb{N}$ gọi $b_n, c_n$ tương ứng là số dư trong phép chia $a_n$ cho $4$ và cho $5$. Khi đó $0 \le b_n \le 3$, $0 \le c_n \le 4$, $\forall n \in \mathbb{N}$ và:
$$b_0 = 1,\quad b_1 = 3,\quad b_{n+2} \equiv (b_{n+1} + b_n) \pmod 4 \quad \forall n \in \mathbb{N},$$
$$c_0 = 1,\quad c_1 = 3,\quad c_{n+2} \equiv \begin{cases} c_{n+1} - c_n \pmod 5 & \text{nếu } n \text{ chẵn} \\ -c_{n+1} \pmod 5 & \text{nếu } n \text{ lẻ.} \end{cases}$$

Bằng tính toán trực tiếp ta được:
- $b_0 = 1, b_1 = 3, b_2 = 0, b_3 = 3, b_4 = 3, b_5 = 2, b_6 = 1, b_7 = 3$.
- $c_0 = 1, c_1 = 3, c_2 = 2, c_3 = 3, c_4 = 1, c_5 = 4, c_6 = 3, c_7 = 2, c_8 = 4, c_9 = 1, c_{10} = 2, c_{11} = 3, \ldots$

Từ đó suy ra $b_k = b_{k+6t}$ $\forall k, t \in \mathbb{N}$ và $c_k = c_{k+8t}$ $\forall k \ge 2, \forall t \in \mathbb{N}$. Vì thế, từ $1995 = 3 + 6 \times 332 = 3 + 8 \times 249$ và $1996 = 4 + 6 \times 332 = 4 + 8 \times 249$ ta được:
$$b_{1995} = b_3 = 3,\quad b_{1996} = b_4 = 3,\quad b_{1997} = 2,\quad b_{1998} = 1,\quad b_{1999} = 3,\quad b_{2000} = 0;$$
$$c_{1995} = c_3 = 3,\quad c_{1996} = c_4 = 1,\quad c_{1997} = 4,\quad c_{1998} = 3,\quad c_{1999} = 2,\quad c_{2000} = 4.$$

Suy ra:
$$\sum_{k=1995}^{2000} a_k^2 \equiv \sum_{k=1995}^{2000} b_k^2 \equiv 0 \pmod 4, \tag{1}$$
$$\sum_{k=1995}^{2000} a_k^2 \equiv \sum_{k=1995}^{2000} c_k^2 \equiv 0 \pmod 5. \tag{2}$$

Vì $(4, 5) = 1$ nên từ $(1)$ và $(2)$ ta có $\displaystyle\sum_{k=1995}^{2000} a_k^2 \equiv 0 \pmod{20}$. $\blacksquare$

**2)** Vì $\forall n \in \mathbb{N}$ thì $2n + 1$ hoặc có dạng $6k + 1$, hoặc có dạng $6k + 3$, hoặc có dạng $6k + 5$ nên theo phần chứng minh trên, ta có: hoặc $a_{2n+1} \equiv 3 \pmod 4$ hoặc $a_{2n+1} \equiv 2 \pmod 4$.

Mặt khác, dễ thấy $a$ là số chính phương chỉ khi hoặc $a \equiv 0 \pmod 4$ hoặc $a \equiv 1 \pmod 4$. Vậy $a_{2n+1}$ không là số chính phương $\forall n \in \mathbb{N}$. $\blacksquare$

**Chú ý.** Kết quả của phần 2) còn có thể chứng minh độc lập với phần 1) bằng cách xét $a_n$ theo $\bmod 3$ và $\bmod 9$. Theo cách này, bạn sẽ chứng minh được rằng $a_n$ không là số chính phương $\forall n \in \mathbb{N}^*$.

### Bài 3

*(Bạn đọc tự vẽ hình)*

**1)** Gọi $G$ và $H$ lần lượt là trọng tâm và trực tâm của $\triangle ABC$. Do $\triangle ABC$ không đều nên $G \ne H$.

Từ tính chất của $G$ và từ cách xác định $A', B', C'$ suy ra $\overrightarrow{A'G}, \overrightarrow{B'G}, \overrightarrow{C'G}$ theo thứ tự cùng phương với $BC, CA, AB$. Do đó $A', B', C'$ cùng nhìn đoạn $GH$ dưới một góc vuông, và vì thế $A', B', C'$ cùng nằm trên đường tròn đường kính $GH$. Suy ra:
$$\begin{cases} (A'B', A'C') = (GB', GC') = (AC, AB) \\ (B'A', B'C') = (GA', GC') = (BC, BA) \\ (C'A', C'B') = (GA', GB') = (CB, CA) \end{cases} \Rightarrow \triangle A'B'C' \sim \triangle ABC. \quad \blacksquare$$

(Ở đây $(d, d')$ kí hiệu góc định hướng giữa đường thẳng $d$ và đường thẳng $d'$.)

Gọi $q$ là tỉ số đồng dạng của hai tam giác trên. Có $q = \dfrac{R'}{R}$, với $R', R$ thứ tự là bán kính đường tròn ngoại tiếp $\triangle A'B'C', \triangle ABC$. Dễ thấy:
$$R'^2 = \left(\frac{1}{2}GH\right)^2 = \frac{1}{4}\overrightarrow{GH}^2 = \frac{1}{4}(\overrightarrow{OH} - \overrightarrow{OG})^2,$$
với $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Mà $\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}$ và $\overrightarrow{OG} = \dfrac{1}{3}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})$, nên:
$$\begin{aligned}
R'^2 &= \frac{1}{4}\cdot\frac{4}{9}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})^2 \\
&= \frac{1}{9}R^2\left(1 + 1 + 1 + 2\cos(\overrightarrow{OA}, \overrightarrow{OB}) + 2\cos(\overrightarrow{OA}, \overrightarrow{OC}) + 2\cos(\overrightarrow{OB}, \overrightarrow{OC})\right) \\
&= \frac{R^2}{9}\left[3 + 2(\cos 2C + \cos 2B + \cos 2A)\right].
\end{aligned}$$

Từ đó:
$$q = \frac{1}{3}\sqrt{3 + 2(\cos 2A + \cos 2B + \cos 2C)}. \quad \blacksquare$$

**2)** Xét $\triangle ABC$ vuông cân tại $A$. Khi đó, với $k = 1$ thì $\triangle A'B'C'$ suy biến thành đoạn thẳng $DA$ và do đó nó không thể đồng dạng với $\triangle ABC$. Với $k \ne 1$ thì $\triangle A'B'C'$ cân tại $A'$. Vì thế:
- Với $k < 0$ hoặc $k > 1$ thì $\triangle A'B'C'$ là $\triangle$ nhọn (do có $\widehat{A'}$ nhọn) $\Rightarrow \triangle A'B'C' \nsim \triangle ABC$.
- Với $0 < k < 1$ thì:
$$\triangle A'B'C' \sim \triangle ABC \Leftrightarrow \begin{cases} \widehat{B'A'C'} = 90^\circ \\ \dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} \end{cases} \Leftrightarrow \begin{cases} A'B' = \dfrac{\sqrt{2}}{2}AA' \\ \dfrac{A'B'}{AB} = 1 - k \end{cases} \Leftrightarrow \begin{cases} A'B' = \dfrac{k}{2}AB \\ \dfrac{A'B'}{AB} = 1 - k \end{cases} \Leftrightarrow k = \frac{2}{3}.$$

Như vậy, với mọi tam giác không đều $ABC$ ta luôn có $\triangle A'B'C' \sim \triangle ABC$ chỉ khi $k = \dfrac{2}{3}$. Kết hợp với kết quả của phần 1) suy ra có duy nhất giá trị $k = \dfrac{2}{3}$ thỏa mãn yêu cầu của bài ra. $\blacksquare$

### Bài 4

*(Lời giải tóm tắt. Bạn đọc tự vẽ hình)*

**1)** Gọi $(P_1), (P_2), (P_3), (P_4)$ lần lượt là mặt phẳng đi qua $A$ vuông góc với $C'D'$; mặt phẳng đi qua $B$ vuông góc với $D'A'$; mặt phẳng đi qua $C$ vuông góc với $A'B'$; mặt phẳng đi qua $D$ vuông góc với $B'C'$.

Gọi $S_{A'}, S_{B'}, S_{C'}, S_{D'}$ lần lượt là mặt cầu tâm $A'$ đi qua $B, C, D$; mặt cầu tâm $B'$ đi qua $C, D, A$; mặt cầu tâm $C'$ đi qua $D, A, B$; mặt cầu tâm $D'$ đi qua $A, B, C$.

Dễ dàng chứng minh được $(P_1), (P_2), (P_3), (P_4)$ lần lượt là mặt đẳng phương của các cặp mặt cầu: $S_{C'}$ và $S_{D'}$; $S_{D'}$ và $S_{A'}$; $S_{A'}$ và $S_{B'}$; $S_{B'}$ và $S_{C'}$.

Vì $A', B', C', D'$ là hình chiếu vuông góc của tâm $O$ mặt cầu ngoại tiếp tứ diện $ABCD$ xuống các mặt của tứ diện nên $4$ điểm đó không thẳng hàng. Xét hai trường hợp sau:
- **Trường hợp 1:** Trong $4$ điểm $A', B', C', D'$ không có $3$ điểm nào thẳng hàng. Trong trường hợp này, dễ thấy có điểm $E$ có cùng phương tích đối với $4$ mặt cầu $S_{A'}, S_{B'}, S_{C'}, S_{D'}$ và điều này chứng tỏ $4$ mặt phẳng $(P_1), (P_2), (P_3), (P_4)$ có điểm chung $E$. $\blacksquare$
- **Trường hợp 2:** Trong $4$ điểm $A', B', C', D'$ có $3$ điểm thẳng hàng (xảy ra, chẳng hạn, khi $ABCD$ là tứ diện vuông tại $A$ và mặt $BCD$ là $\triangle$ đều). Trong trường hợp này $4$ mặt phẳng $(P_1), (P_2), (P_3), (P_4)$ sẽ đồng quy tại "điểm $\infty$". $\blacksquare$

**2)** Dễ dàng chứng minh được rằng, nếu $ABCD$ là tứ diện gần đều thì tâm mặt cầu ngoại tiếp tứ diện ấy là điểm duy nhất có cùng phương tích đối với $4$ mặt cầu $S_{A'}, S_{B'}, S_{C'}, S_{D'}$. Từ đó suy ra, khi điểm chung của $4$ mặt phẳng $(P_1), (P_2), (P_3), (P_4)$ trùng với tâm của mặt cầu ngoại tiếp tứ diện $ABCD$ thì tứ diện ấy không bắt buộc phải đều. $\blacksquare$

### Bài 5

- **Xét các đa thức $P(x)$ có bậc $\ge 1$ và là hàm đơn điệu trên $(-\infty, +\infty)$.** Do đồ thị hàm $P(x)$ chỉ có hữu hạn điểm uốn nên trong trường hợp này $\exists\, a > 1995$ sao cho phương trình $P(x) = a$ chỉ có một nghiệm (mỗi nghiệm được tính với số bội của nó). Suy ra $P(x)$ thỏa mãn yêu cầu của đề bài chỉ khi $\deg P(x) = 1$, nghĩa là $P(x)$ có dạng $P(x) = px + q$, $p \ne 0$. Khi đó, $\forall a > 1995$ phương trình $P(x) = a$ $(3)$ luôn có duy nhất nghiệm $x = \dfrac{a - q}{p}$, và vì thế mọi nghiệm của $(3)$ đều lớn hơn $1995$ $\forall a > 1995$ khi và chỉ khi $\dfrac{a - q}{p} > 1995$ $\forall a > 1995 \Leftrightarrow$
$$\begin{cases} p > 0 \\ q \le 1995(1 - p). \end{cases}$$

- **Xét các đa thức $P(x)$ là hàm có cực trị trên $(-\infty, +\infty)$.** Khi đó $\deg P(x) \ge 2$. Giả sử $P(x)$ đạt cực đại tại $m$ điểm ($m \in \mathbb{N}$) $u_1, u_2, \ldots, u_m$ và đạt cực tiểu tại $k$ điểm ($k \in \mathbb{N}$) $v_1, v_2, \ldots, v_k$. Đặt $b = \max\{P(u_1), P(u_2), \ldots, P(u_m), P(v_1), \ldots, P(v_k)\}$. Do đồ thị hàm $P(x)$ chỉ có hữu hạn điểm uốn nên $\exists\, a > \max\{b, 1995\}$ sao cho phương trình $P(x) = a$ chỉ có tối đa hai nghiệm (mỗi nghiệm được tính với số bội của nó). Suy ra $P(x)$ thỏa mãn yêu cầu đề bài chỉ khi $\deg P(x) = 2$. Tuy nhiên, dễ thấy, với $P(x)$ là tam thức bậc hai thì $\exists\, a > 1995$ sao cho phương trình $P(x) = a$ chỉ có tối đa một nghiệm lớn hơn $1995$.

- **Xét các đa thức $P(x) = \text{const}$.** Dễ thấy, chỉ có các đa thức $P(x) \equiv c$, với $c \le 1995$, là các đa thức thỏa mãn yêu cầu đề bài.

Tóm lại, tất cả các đa thức cần tìm là:
$$P(x) = px + q, \quad \text{với } p > 0 \text{ và } q \le 1995(1 - p);$$
$$P(x) \equiv c, \quad \text{với } c \le 1995. \quad \blacksquare$$

### Bài 6

*(Lời giải tóm tắt)*

Xuất phát từ một đỉnh nào đó lần lượt theo chiều kim đồng hồ, kí hiệu các đỉnh của đa giác bởi $A_1, A_2, \ldots, A_{2n}$. Kí hiệu các màu dùng để tô là $m_1, m_2, \ldots, m_n$ và gọi $M$ là tập gồm tất cả $n$ màu ấy.

Gọi $f(n)$ là số cách tô màu thỏa mãn các điều kiện 1), 2) của bài toán. Có $f(n) = |A|$, với:
$$A = \left\{(m_{i_1}, \ldots, m_{i_{2n}}) \text{ có thứ tự} \mid \text{mỗi } m_i, i = \overline{1, n}, \text{ có mặt đúng 2 lần trong bộ};\; m_{i_j} \ne m_{i_{j+1}}\; \forall j = \overline{1, 2n}\right\}$$
(quy ước $m_{i_{2n+1}}$ là $m_{i_1}$). (Ở đây, $|X|$ kí hiệu số phần tử của tập $X$.)

Xét tập:
$$B(n) = \left\{(m_{i_1}, m_{i_2}, \ldots, m_{i_{2n}}) \text{ có thứ tự} \mid \text{mỗi } m_i, i = \overline{1, n}, \text{ có mặt đúng 2 lần trong bộ};\; m_{i_j} \ne m_{i_{j+1}}\; \forall j = \overline{1, 2n-1}\right\}.$$

Đặt $g(n) = |B(n)|$. Dễ thấy, có:
$$f(n) = g(n) - n g(n - 1). \tag{4}$$

- **Tính $g(n)$.** Xét các tập:
$$T = \left\{(m_{i_1}, m_{i_2}, \ldots, m_{i_{2n}}) \text{ có thứ tự} \mid \text{mỗi } m_i, i = \overline{1, n}, \text{ có mặt đúng 2 lần trong bộ}\right\},$$
$$T_i = \left\{t \in T \mid \text{trong } t \text{ có } m_i \text{ chiếm hai vị trí liên tiếp}\right\}, \quad i = \overline{1, n}.$$

Hiển nhiên có $B(n) = T \setminus \displaystyle\bigcup_{i=1}^{n} T_i$, suy ra:
$$g(n) = |B(n)| = |T| - \left|\bigcup_{i=1}^{n} T_i\right| = |T| - \sum_{i=1}^{n} |T_i| + \sum_{1 \le i_1 < i_2 \le n} |T_{i_1} \cap T_{i_2}| - \ldots + (-1)^k \sum_{1 \le i_1 < \ldots < i_k \le n} \left|\bigcap_{j=1}^{k} T_{i_j}\right| + \ldots + (-1)^n \left|\bigcap_{i=1}^{n} T_i\right|.$$

Có $|T| = \dfrac{(2n)!}{2^n}$. Xét $k$ bất kì $\in \{1, 2, \ldots, n\}$ và xét bộ $(i_1, i_2, \ldots, i_k)$ bất kì thỏa mãn $1 \le i_1 < i_2 < \ldots < i_k \le n$. Đặt tương ứng mỗi $b \in \displaystyle\bigcap_{j=1}^{k} T_{i_j}$ với bộ nhận được từ $b$ bằng cách bỏ đồng thời khỏi $b$ một phần tử $m_{i_1}$, một phần tử $m_{i_2}$, ..., một phần tử $m_{i_k}$. Dễ dàng chứng minh được rằng tương ứng nói trên xác lập cho ta một song ánh từ tập $\displaystyle\bigcap_{j=1}^{k} T_{i_j}$ đến tập $V$ gồm tất cả các bộ có thứ tự $(m_{v_1}, \ldots, m_{v_{2n-k}})$ mà trong mỗi bộ thì: mỗi $m_{i_j}, j = \overline{1, k}$, có mặt đúng một lần, còn mỗi $m_i \in M \setminus \{m_{i_1}, \ldots, m_{i_k}\}$ có mặt đúng $2$ lần.

Từ đó suy ra $\left|\displaystyle\bigcap_{j=1}^{k} T_{i_j}\right| = |V| = \dfrac{(2n - k)!}{2^{n-k}}$. Do đó:
$$g(n) = \frac{(2n)!}{2^n} + \sum_{k=1}^{n} (-1)^k \cdot \frac{(2n - k)!}{2^{n-k}}\cdot C_n^k. \tag{5}$$

Suy ra:
$$g(n - 1) = \frac{(2n - 2)!}{2^{n-1}} + \sum_{k=1}^{n-1} (-1)^k \cdot \frac{(2n - 2 - k)!}{2^{n-1-k}}\cdot C_{n-1}^k = -\sum_{k=1}^{n} (-1)^k \cdot \frac{(2n - 1 - k)!}{2^{n-k}}\cdot C_{n-1}^{k-1}. \tag{6}$$

- **Tính $f(n)$.** Thay $(5), (6)$ vào $(4)$ ta được:
$$f(n) = 2n\sum_{k=0}^{n} (-1)^k \cdot \frac{(2n - 1 - k)!}{2^{n-k}}\cdot C_n^k.$$

- **Nhận thấy:** mỗi cách tô màu, mà $\exists\, k \in \{1, 2, \ldots, n\}$ sao cho $A_k$ và $A_{k+n}$ khác màu, đều có đúng $2n$ cách tô màu tương đương với nó; còn mỗi cách tô màu, mà $A_k$ và $A_{k+n}$ cùng màu $\forall k = \overline{1, n}$, đều có đúng $n$ cách tô màu tương đương với nó. Hơn nữa, dễ thấy có tất cả $n!$ cách tô màu mà trong mỗi cách đều có $A_k$ và $A_{k+n}$ cùng màu $\forall k = \overline{1, n}$.

Từ đó suy ra, nếu kí hiệu $\varphi(n)$ là số cách tô màu đôi một không tương đương thì:
$$\varphi(n) = \frac{f(n) - n!}{2n} + \frac{n!}{n} = \sum_{k=0}^{n} (-1)^k \cdot \frac{(2n - 1 - k)!}{2^{n-k}}\cdot C_n^k + \frac{1}{2}(n - 1)!. \quad \blacksquare$$
