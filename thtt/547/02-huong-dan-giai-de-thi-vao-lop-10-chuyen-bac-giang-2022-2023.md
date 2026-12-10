---
layout: thtt_article
title: "Hướng dẫn giải Đề thi vào lớp 10, Trường THPT chuyên Bắc Giang, năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-vao-lop-10-chuyen-bac-giang-2022-2023"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THPT chuyên Bắc Giang) giới thiệu"
issue: 547
month: 1
year: 2023
magazine_pages: "6–8, 10"
lang: vi
permalink: /thtt/547/02-huong-dan-giai-de-thi-vao-lop-10-chuyen-bac-giang-2022-2023/
---

### Câu I

1) *Cho biểu thức $A = \left(\dfrac{\sqrt{x}+3}{\sqrt{x}-3} + \dfrac{6}{\sqrt{x}+3} + \dfrac{36}{x-9}\right) : \dfrac{x - 2\sqrt{x} + 1}{x - 4\sqrt{x} + 3}$ với $x \ge 0;\ x \ne 1,\ x \ne 9$.*
   - *a) Rút gọn biểu thức $A$.*
   - *b) Tìm tất cả các giá trị của $x$ để $A \ge 4$.*

2) *Tìm tất cả các giá trị của tham số $m$ để phương trình $x^3 - (2m+1)x^2 + (m^2 + 2m - 1)x - m^2 + m = 0$ có ba nghiệm phân biệt $x_1, x_2, x_3$ thỏa mãn $x_1^2 + x_2^2 + x_3^2 - 3x_1x_2x_3 = 0$.*

**Lời giải.**

1) a) Ta có:
$$\begin{aligned}
A &= \left(\frac{\sqrt{x}+3}{\sqrt{x}-3} + \frac{6}{\sqrt{x}+3} + \frac{36}{(\sqrt{x}-3)(\sqrt{x}+3)}\right) : \frac{(\sqrt{x}-1)^2}{(\sqrt{x}-1)(\sqrt{x}-3)} \\
&= \frac{x + 12\sqrt{x} + 27}{(\sqrt{x}-3)(\sqrt{x}+3)} : \frac{\sqrt{x}-1}{\sqrt{x}-3} \\
&= \frac{(\sqrt{x}+9)(\sqrt{x}+3)}{(\sqrt{x}-3)(\sqrt{x}+3)} \cdot \frac{\sqrt{x}-3}{\sqrt{x}-1} \\
&= \frac{\sqrt{x}+9}{\sqrt{x}-1}.
\end{aligned}$$

Vậy $A = \dfrac{\sqrt{x}+9}{\sqrt{x}-1}$ với $x \ge 0;\ x \ne 1,\ x \ne 9$.

b)
- Với $\sqrt{x} < 1$ thì $A = \dfrac{\sqrt{x}+9}{\sqrt{x}-1} < 0$: không thỏa mãn.
- Với $\sqrt{x} > 1$ thì:
$$A \ge 4 \iff \sqrt{x} + 9 \ge 4(\sqrt{x} - 1) \iff \sqrt{x} \le \frac{13}{3} \iff x \le \frac{169}{9}.$$

Kết hợp với điều kiện của $x$ ta được kết quả cần tìm là $1 < x \le \dfrac{169}{9},\ x \ne 9$.

2) Phương trình đã cho tương đương với:
$$(x - m)\left[x^2 - (m+1)x + m - 1\right] = 0 \iff \left[\begin{aligned} &x = m \\ &x^2 - (m+1)x + m - 1 = 0 \quad (*). \end{aligned}\right.$$

Phương trình đã cho có ba nghiệm phân biệt $\iff (*)$ có hai nghiệm phân biệt khác $m$
$$\iff \begin{cases} \Delta = m^2 - 2m + 5 > 0 \\ m^2 - (m+1)m + m - 1 \ne 0 \end{cases} \iff \begin{cases} (m-1)^2 + 4 > 0 \\ -1 \ne 0. \end{cases}$$

Các điều kiện trên luôn đúng với mọi $m$, suy ra phương trình đã cho luôn có ba nghiệm phân biệt $x_1, x_2$ và $x_3 = m$ với mọi $m$.

Từ giả thiết ta có:
$$(x_1 + x_2)^2 - 2x_1x_2 + m^2 - 3mx_1x_2 = 0. \quad (**)$$

Theo hệ thức Viète, ta có:
$$\begin{cases} x_1 + x_2 = m + 1 \\ x_1x_2 = m - 1. \end{cases}$$

Thay vào $(**)$ được:
$$(m+1)^2 - 2(m-1) + m^2 - 3m(m-1) = 0 \iff -m^2 + 3m + 3 = 0.$$

Tìm được $m = \dfrac{3 \pm \sqrt{21}}{2}$.

---

### Câu II

1) *Cho đa thức $P(x) = x^5 + 2x^4 - 2x^3 + 8x + 1$ và số $a = \sqrt[3]{5\sqrt{2} - 7}$. Tính $P(a)$.*
2) *Giải phương trình $x^2 + 3x - 1 + 2\sqrt[3]{(x^3 + x + 5)^2} = 5\sqrt[3]{x^3 + x + 5}$.*

**Lời giải.**

1) Ta có:
$$a = \sqrt[3]{5\sqrt{2} - 7} = \sqrt{2} - 1 \Rightarrow (a + 1)^2 = 2 \Rightarrow a^2 + 2a - 1 = 0.$$

Chia đa thức $P(x)$ cho đa thức $x^2 + 2x - 1$ ta được:
$$P(x) = (x^2 + 2x - 1)(x^3 - x + 2) + 3x + 3.$$

Suy ra:
$$P(a) = (a^2 + 2a - 1)(a^3 - a + 2) + 3a + 3 = 3a + 3.$$

Từ đó tính được $P(a) = 3\sqrt{2}$.

2) Đưa phương trình về dạng:
$$(x+1)^3 - 2(x+1)^2 + 5(x+1) = (x^3 + x + 5) - 2\left(\sqrt[3]{x^3 + x + 5}\right)^2 + 5\sqrt[3]{x^3 + x + 5}.$$

Đặt $a = x + 1,\ b = \sqrt[3]{x^3 + x + 5}$ ta được phương trình:
$$a^3 - 2a^2 + 5a = b^3 - 2b^2 + 5b \iff (a - b)(a^2 + ab + b^2 - 2a - 2b + 5) = 0$$
$$\iff \left[\begin{aligned} &a = b \\ &a^2 + ab + b^2 - 2a - 2b + 5 = 0. \end{aligned}\right.$$

- Với $a = b$ ta có: $x + 1 = \sqrt[3]{x^3 + x + 5} \iff (x + 1)^3 = x^3 + x + 5 \iff 3x^2 + 2x - 4 = 0 \iff x = \dfrac{-1 \pm \sqrt{13}}{3}$.
- Với $a^2 + ab + b^2 - 2a - 2b + 5 = 0 \iff (a+b)^2 + (a-2)^2 + (b-2)^2 + 2 = 0$: phương trình vô nghiệm.

Vậy phương trình đã cho có nghiệm là $x = \dfrac{-1 \pm \sqrt{13}}{3}$.

---

### Câu III

1) *Tìm ba số nguyên $x, y, z$ thỏa mãn $x^4 + 9y^2 + 25z^2 = x^2 + 6xy + 2022$.*
2) *Cho chín số nguyên dương $a_1, a_2, \ldots, a_9$ đều không có ước số nguyên tố nào khác $3; 5$ và $7$. Chứng minh rằng trong chín số đã cho luôn tồn tại hai số mà tích của hai số này là một số chính phương.*

**Lời giải.**

1) Biến đổi giả thiết về dạng:
$$(x^2 - 1)^2 + (x - 3y)^2 + (5z)^2 = 2023.$$

Với $x, y, z$ là các số nguyên ta có $(x^2 - 1)^2,\ (x - 3y)^2,\ (5z)^2$ là các số chính phương (bình phương của số nguyên).

Mỗi số nguyên khi chia cho $8$ được số dư là một trong các số $0; \pm 1; \pm 2; \pm 3; 4$, suy ra mỗi số chính phương khi chia cho $8$ sẽ được số dư là một trong các số $0; 1; 4$.

Từ đó, $(x^2 - 1)^2 + (x - 3y)^2 + (5z)^2$ là tổng của $3$ số chính phương nên nó chia cho $8$ sẽ được số dư là một trong các số $0; 1; 2; 3; 4; 5; 6$. Mặt khác, $2023$ chia cho $8$ có số dư là $7$. Do vậy, không thể tìm được ba số nguyên $x, y, z$ thỏa mãn yêu cầu của đề bài.

2) Giả sử $a_1 = 3^{m_1} \cdot 5^{n_1} \cdot 7^{p_1},\ a_2 = 3^{m_2} \cdot 5^{n_2} \cdot 7^{p_2},\ \ldots,\ a_9 = 3^{m_9} \cdot 5^{n_9} \cdot 7^{p_9}$, trong đó $m_i, n_i, p_i$ ($i = 1; 2; \ldots; 9$) là các số tự nhiên.

Với mỗi $i = 1; 2; \ldots; 9$, bộ ba số $(m_i; n_i; p_i)$ có tính chẵn ($c$), lẻ ($l$) theo thứ tự là một trong $8$ trường hợp dưới đây:
$$(c; c; c),\ (c; c; l),\ (c; l; c),\ (c; l; l),\ (l; c; c),\ (l; c; l),\ (l; l; c),\ (l; l; l).$$

Theo nguyên lý Dirichlet, trong $9$ bộ ba số $(m_i; n_i; p_i)$ tồn tại ít nhất hai bộ ba số là $(m_j; n_j; p_j)$ và $(m_k; n_k; p_k)$, với $j, k \in \{1; 2; \ldots; 9\}$ và $j \ne k$, cùng ở một trong $8$ trường hợp trên
$$\Rightarrow m_j + m_k,\ n_j + n_k,\ p_j + p_k \text{ là các số chẵn}$$
$$\Rightarrow m_j + m_k = 2m;\ n_j + n_k = 2n;\ p_j + p_k = 2p \quad (m, n, p \in \mathbb{N}).$$

Từ đó:
$$a_j \cdot a_k = 3^{m_j + m_k} \cdot 5^{n_j + n_k} \cdot 7^{p_j + p_k} = 3^{2m} \cdot 5^{2n} \cdot 7^{2p} = \left(3^m \cdot 5^n \cdot 7^p\right)^2$$
$\Rightarrow a_j \cdot a_k$ là số chính phương $\Rightarrow$ điều phải chứng minh.

---

### Câu IV

*Cho nửa đường tròn $(O; R)$ đường kính $AB$. Gọi $M$ là một điểm thuộc nửa đường tròn đã cho, $H$ là hình chiếu của $M$ trên $AB$. Đường thẳng qua $O$ và song song với $MA$ cắt tiếp tuyến tại $B$ của nửa đường tròn $(O)$ tại điểm $K$.*

1) *Chứng minh bốn điểm $O, B, K, M$ cùng thuộc một đường tròn.*
2) *Gọi $C, D$ lần lượt là hình chiếu của $H$ trên các đường thẳng $MA$ và $MB$. Chứng minh ba đường thẳng $CD, MH, AK$ đồng quy.*
3) *Gọi $E, F$ lần lượt là trung điểm của $AH$ và $BH$. Xác định vị trí của điểm $M$ để diện tích tứ giác $CDFE$ đạt giá trị lớn nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-02-cau4.svg' | relative_url }}" alt="Hình Câu IV — Nửa đường tròn (O; R) đường kính AB và các điểm M, H, K, C, D, E, F, I, P, Q">
</figure>

1) Ta có $\widehat{KOB} = \widehat{MAB}$ (hai góc đồng vị), mà $\widehat{MAB} = \frac{1}{2}\widehat{MOB}$ (góc nội tiếp và góc ở tâm cùng chắn một cung)
$$\Rightarrow \widehat{KOB} = \frac{1}{2}\widehat{MOB} \Rightarrow \widehat{KOB} = \widehat{KOM}$$
$$\Rightarrow \triangle KOB = \triangle KOM \text{ (c.g.c)} \Rightarrow \widehat{KMO} = \widehat{KBO} = 90^\circ$$
$$\Rightarrow \widehat{KMO} + \widehat{KBO} = 180^\circ \Rightarrow \text{tứ giác } OBKM \text{ nội tiếp}.$$

Vậy $4$ điểm $O, B, K, M$ cùng thuộc một đường tròn.

2) Gọi $P$ là giao điểm của $OK$ và $MB$. Từ $\widehat{KMO} = \widehat{KBO} = 90^\circ \Rightarrow KM, KB$ là các tiếp tuyến của $(O) \Rightarrow P$ là trung điểm của $MB$.

Gọi $I, Q$ lần lượt là giao điểm của $AK$ với $MH$ và nửa đường tròn $(O)$. Ta có:
$$\widehat{BPK} = \widehat{BQK} = 90^\circ \Rightarrow \text{tứ giác } BPQK \text{ nội tiếp}$$
$$\Rightarrow \widehat{MBK} = \widehat{IQP}, \text{ mà } \widehat{MBK} = \widehat{IMP} \text{ (so le trong)}$$
$$\Rightarrow \widehat{IQP} = \widehat{IMP} \Rightarrow \text{tứ giác } MIPQ \text{ nội tiếp}.$$

Từ đó $\widehat{MPI} = \widehat{MQI}$, mà $\widehat{MQI} = \widehat{MBA}$ (hai góc nội tiếp cùng chắn một cung) $\Rightarrow \widehat{MPI} = \widehat{MBA} \Rightarrow IP \parallel AB$.

Mặt khác, $P$ là trung điểm của $MB \Rightarrow I$ là trung điểm của $MH$, mà $MCHD$ là hình chữ nhật $\Rightarrow I$ là trung điểm của $CD$. Vậy $CD, MH, AK$ đồng quy tại $I$.

3) Chỉ ra:
$$S_{CDFE} = 2S_{IEF} = IH \cdot EF = \frac{1}{2} MH \cdot \frac{1}{2} AB = \frac{1}{2} MH \cdot R.$$

Từ đó, $S_{CDFE}$ đạt giá trị lớn nhất $\iff MH$ đạt giá trị lớn nhất $\iff M$ là điểm chính giữa của cung $\widehat{AB}$.

---

### Câu V

*Cho ba số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng:*
$$abc(a^2 + b^2 + c^2) \le 3.$$

**Lời giải.** Ta có:
$$\begin{aligned}
3abc(a^2 + b^2 + c^2) &= (a + b + c)abc(a^2 + b^2 + c^2) \\
&= (ca \cdot ab + ab \cdot bc + bc \cdot ca)(a^2 + b^2 + c^2) \\
&\le \frac{(ab + bc + ca)^2}{3} \cdot (a^2 + b^2 + c^2)
\end{aligned}$$
(dựa vào BĐT phụ: $xy + yz + zx \le \dfrac{(x + y + z)^2}{3}$, dấu "$=$" xảy ra $\iff x = y = z$).

Mặt khác:
$$\begin{aligned}
\frac{(ab + bc + ca)^2}{3} \cdot (a^2 + b^2 + c^2) &= \frac{1}{3}(ab + bc + ca)(ab + bc + ca)(a^2 + b^2 + c^2) \\
&\le \frac{1}{3}\left[\frac{(ab + bc + ca) + (ab + bc + ca) + (a^2 + b^2 + c^2)}{3}\right]^3 \\
&= \frac{1}{3}\left[\frac{(a + b + c)^2}{3}\right]^3 = 9
\end{aligned}$$
(dựa vào BĐT Cauchy: với $x, y, z \ge 0$ ta có $xyz \le \left(\dfrac{x + y + z}{3}\right)^3$, dấu "$=$" xảy ra $\iff x = y = z$).

Từ đó suy ra: $abc(a^2 + b^2 + c^2) \le 3$. Dấu "$=$" xảy ra $\iff a = b = c = 1$.
