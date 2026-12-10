---
layout: thtt_article
title: "Lời giải đề thi chọn học sinh giỏi toán PTTH toàn quốc (Bảng A) năm học 1992–1993"
slug: "02-loi-giai-de-thi-hsg-toan-quoc-1992-1993"
section: "Đề thi & Lời giải"
author: "Nguyễn Việt Hải – Nguyễn Khắc Minh"
issue: 197
month: 11
year: 1993
magazine_pages: "3–5"
lang: vi
permalink: /thtt/197/02-loi-giai-de-thi-hsg-toan-quoc-1992-1993/
---

### Bài 1

*Tìm giá trị lớn nhất và nhỏ nhất của hàm số $f(x) = x\left(1993 + \sqrt{1995 - x^2}\right)$ trên miền xác định của nó.*

**Lời giải:** Xem Tạp chí *Toán học và Tuổi trẻ* số 10 (196) năm 1993 (trang 3, cột 1).

---

### Bài 2

*Trên mặt phẳng cho tứ giác lồi $ABCD$ với các cạnh đối không song song. Tìm quỹ tích tâm của các hình bình hành $MNPQ$ mà các đỉnh $M, N, P, Q$ theo thứ tự thuộc các cạnh $AB, BC, CD, DA$ nhưng không trùng với đỉnh nào của tứ giác.*

**Lời giải:** (Bạn đọc tự vẽ hình). Kí hiệu $[XY]$ là đoạn thẳng $XY$, và $\{X, Y\}$ là tập gồm hai điểm $X, Y$.

Xét điểm $O$ bất kì trong mặt phẳng. Gọi $A', B'$ lần lượt là điểm đối xứng của $A, B$ qua $O$. Do $AB \nparallel CD$ nên:

$O$ là trung điểm của $[MP]$, với $M \in [AB]\setminus\{A, B\}$ và $P \in [CD]\setminus\{C, D\}$ $\iff [B'A']$ và $[CD]$ cắt nhau tại điểm trong của mỗi đoạn $\iff A' \in$ miền trong của hình bình hành $CDD'C'$ dựng trên $CD$ sao cho $\overrightarrow{DD'} = \overrightarrow{CC'} = \overrightarrow{AB}$ (vì $\overrightarrow{B'A'} = \overrightarrow{AB}$) $\iff O \in$ miền trong của hình bình hành $EGFH$ — ảnh của hình bình hành $CDD'C'$ qua phép vị tự tâm $A$ tỉ số $\dfrac{1}{2}$ (do $O$ là ảnh của $A'$ qua phép vị tự tâm $A$ tỉ số $\dfrac{1}{2}$) $(1)$.

Hiển nhiên có $E, G, F, H$ lần lượt là trung điểm của $[AC], [AD], [AD'], [AC']$.

Lập luận tương tự, ta sẽ có: $O$ là trung điểm của $[NQ]$, với $N \in [BC]\setminus\{B, C\}$ và $Q \in [AD]\setminus\{A, D\}$ $\iff O \in$ miền trong của hình bình hành $IEJF$, với $I, J$ lần lượt là trung điểm của $[AB], [CD]$ $(2)$.

Từ $(1)$ và $(2)$ suy ra quỹ tích cần tìm là phần giao của hai miền trong của hai hình bình hành $EGFH$ và $IEJF$. Giao này không rỗng vì mỗi miền trong nói trên đều chứa $[EF]\setminus\{E, F\}$.

**Chú ý:** Trong lời giải trên, tính «lồi» của tứ giác $ABCD$ không được sử dụng đến, và, về thực chất, điều kiện này được nêu ra trong đề bài chỉ nhằm mục đích tránh sự lúng túng cho các thí sinh muốn giải quyết bài toán theo từng dạng của tứ giác $ABCD$. Bên cạnh đó, điều kiện $AB \nparallel CD,\; AD \nparallel BC$ chỉ nhằm «chống» tình trạng «suy biến» cho các hình bình hành $EGFH, IEJF$!

---

### Bài 3

*Cho $\mathbb{N}^*$ là tập hợp các số nguyên dương. Hãy xây dựng một hàm số $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn:*

$$f(f(n)) = 1993 n^{1945} \quad \text{với mọi } n \in \mathbb{N}^*.$$

**Lời giải:** Xét tập $S = \{1\} \cup \{s \in \mathbb{N} \mid (s, 1993) = 1 \text{ và } s \neq t^{1945},\; \forall t \in \mathbb{N}\}$. Với quy ước biểu diễn $1$ dưới dạng $1 = 1993^0 \cdot 1^{1945^0}$, ta có nhận xét sau:

**Nhận xét:** Mỗi số nguyên dương $n$ đều có duy nhất biểu diễn dạng:

$$n = 1993^\alpha \cdot a^{1945^m} \qquad (*), \quad \text{với } \alpha, m \in \mathbb{N},\; a \in S.$$

*Chứng minh:*
- Với $n = 1$, theo quy ước trên, hiển nhiên có đpcm.
- Xét $n$ có dạng $n = 1993^k,\; k \in \mathbb{N}^*$. Khi đó $n = 1993^k \cdot 1^{1945^0}$ và ta có một biểu diễn dạng $(*)$ của $n$. Dễ thấy biểu diễn đó là duy nhất.
- Xét $n \neq 1993^k,\; \forall k \in \mathbb{N}^*$. Vì $1993$ là số nguyên tố nên có $n = 1993^\alpha \cdot b$, với $\alpha \in \mathbb{N},\; b > 1,\; (b, 1993) = 1$. Tiếp theo, ta chứng minh có thể biểu diễn $b$ dưới dạng $b = a^{1945^m}\; (3)$, với $m \in \mathbb{N},\; a \in S$. Thật vậy, nếu $b \in S$ thì $b = a^{1945^0}$, với $a = b$. Nếu $b \notin S$ thì $b = b_1^{1945}$ (do $(b, 1993) = 1$) với $1 < b_1 < b$ và $(b_1, 1993) = 1$.

Xét $b_1$. Nếu $b_1 \in S$ thì $b = a^{1945^1}$, với $a = b_1$. Nếu $b_1 \notin S$ thì $b_1 = b_2^{1945}$ (do $(b_1, 1993) = 1$) với $1 < b_2 < b_1 < b,\; (b_2, 1993) = 1$; và khi đó $b = b_2^{1945^2}$. Lại xét $b_2$ tương tự như đối với $b_1$. Quá trình xét nói trên được tiếp tục thực hiện, một khi còn chưa nhận được số $a > 1,\; a \in S$ sao cho $b = a^{1945^m}$. Do sau mỗi lần xét ta lại có được số nguyên dương $b_i > 1$ nhỏ hơn số nguyên dương $b_{i-1}$ nhận được ở lần xét trước đó, và do chỉ có hữu hạn số nguyên dương thuộc khoảng $(1;\, b)$ nên tại một bước nào đó ta sẽ phải có được số $a > 1,\; a \in S$ sao cho $b = a^{1945^m}$. $(3)$ được chứng minh và từ đó ta có một biểu diễn dạng $(*)$ của $n$.

Giả sử $n$ có hai biểu diễn dạng $(*)$, nghĩa là $n = 1993^k \cdot a^{1945^m} = 1993^h \cdot b^{1945^r}$ với $(k;\, a;\, m) \neq (h;\, b;\, r)\; (4)$ (kí hiệu $(x;\, y;\, z)$ chỉ bộ ba số có thứ tự $x, y, z$). Do $(a, 1993) = (b, 1993) = 1$ nên $\left(a^{1945^m}, 1993\right) = \left(b^{1945^r}, 1993\right) = 1$. Mà $n$ có duy nhất biểu diễn dạng $n = 1993^\alpha \cdot n'$ với $(n', 1993) = 1$. Nên suy ra $k = h$ và $a^{1945^m} = b^{1945^r}\; (5)$. Do đó, từ $(4)$ có $(a;\, m) \neq (b;\, r)$. Nếu $m = r$ thì $a \neq b$, mâu thuẫn với $(5)$. Suy ra phải có $m \neq r$. Không mất tổng quát, giả sử $m > r$. Khi đó, từ $(5)$ suy ra $a^{1945^{m-r}} = b \implies b \notin S$ (do $a > 1$). Mâu thuẫn nhận được cho thấy $n$ có duy nhất biểu diễn dạng $(*)$.

*Nhận xét được chứng minh.*

Sắp xếp tất cả các số thuộc tập $S$ theo thứ tự tăng dần: $1 = a_1 < a_2 < \dots$ Theo nhận xét trên, với mỗi $n \in \mathbb{N}^*$ có duy nhất bộ có thứ tự ba số tự nhiên $(\alpha;\, k;\, m)$ sao cho $n = 1993^\alpha \cdot a_k^{1945^m}$. Xây dựng hàm $f : \mathbb{N}^* \to \mathbb{N}^*$ như sau:

$$f(n) = f\!\left(1993^\alpha \cdot a_k^{1945^m}\right) = \begin{cases} 1993^{1945\alpha + 1} \cdot a_{k+1}^{1945^{m+1}} & \text{nếu } k \text{ lẻ}, \\[6pt] 1993^\alpha \cdot a_{k-1}^{1945^m} & \text{nếu } k \text{ chẵn}. \end{cases}$$

Dễ thấy hàm $f(n)$ thỏa mãn $f(f(n)) = 1993 n^{1945},\; \forall n \in \mathbb{N}^*$.

**Bình luận:**
1. Bằng phương pháp của lời giải trên có thể giải được bài toán khái quát sau: *«Cho các số nguyên dương $k, \alpha$. Hãy xây dựng hàm $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(f(n)) = k n^\alpha,\; \forall n \in \mathbb{N}^*$».*
2. Có thể tìm được tất cả các hàm $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn điều kiện của bài đã ra, cũng như điều kiện của Bài toán khái quát vừa nêu.

---

### Bài 4

*Chứng minh rằng trong các hình tứ diện $ABCD$ nội tiếp một mặt cầu cho trước, hình tứ diện có góc tam diện đỉnh $A$ là góc tam diện vuông khi và chỉ khi*

$$AB^2 + AC^2 + AD^2 - BC^2 - CD^2 - DB^2$$

*đạt giá trị nhỏ nhất.*

**Lời giải:** Xem Tạp chí *Toán học và Tuổi trẻ* số 10 (196) năm 1993 (trang 4, cột 2).

---

### Bài 5

*Cho đa giác lồi $A_1 A_2 \dots A_{1993}$ mà tại mỗi đỉnh đã ghi một dấu cộng $(+)$ hoặc một dấu trừ $(-)$ sao cho trong $1993$ dấu đó có cả dấu $(+)$ và dấu $(-)$. Thực hiện việc thay dấu như sau: mỗi lần, thay dấu đồng thời tại tất cả các đỉnh $A_i\; (i = 1, 2, \dots, 1993)$ của đa giác theo quy tắc:*
- *nếu dấu tại $A_i$ và $A_{i+1}$ là như nhau thì dấu tại $A_i$ được thay bởi dấu $(+)$.*
- *nếu dấu tại $A_i$ và $A_{i+1}$ là khác nhau thì dấu tại $A_i$ được thay bởi dấu $(-)$.*

*(Quy ước coi $A_{1994}$ là $A_1$.)*

*Chứng minh rằng tồn tại số nguyên $k \geqslant 2$ sao cho sau khi thực hiện liên tiếp $k$ lần phép thay dấu nói trên, ta được đa giác $A_1 A_2 \dots A_{1993}$ mà dấu tại mỗi đỉnh $A_i\; (i = 1, 2, \dots, 1993)$ trùng với dấu tại chính đỉnh đó ngay sau lần thay dấu thứ nhất.*

**Lời giải:** Đặt tương ứng dấu $(+)$ với số $1$ và $(-)$ với số $(-1)$. Phép thay dấu của bài ra tương đương với phép thay số sau: *mỗi lần, thay số đồng thời tại tất cả các đỉnh $A_i\; (i = 1, 2, \dots, 1993)$ theo quy tắc: số tại $A_i$ được thay bởi tích của số tại $A_i$ và số tại $A_{i+1}$ (quy ước $A_{1994}$ là $A_1$).* Khẳng định của bài ra tương đương với khẳng định $K$: $\exists$ số nguyên $k \geqslant 2$ sao cho, sau khi thực hiện liên tiếp $k$ lần phép thay số nói trên, số tại mỗi đỉnh $A_i\; (i = 1, 2, \dots, 1993)$ bằng số tại chính đỉnh đó ngay sau lần thay số thứ nhất. Vì vậy, để chứng minh bài ra, ta chỉ cần chứng minh khẳng định $K$.

Kí hiệu $a_i^{(m)}$ là số tại $A_i\; (i = 1, 2, \dots, 1993)$ ngay sau lần thay số thứ $m$. Hiển nhiên có $a_i^{(m)} \in \{-1;\; +1\},\; \forall i = 1, 2, \dots, 1993$ và $\forall m \in \mathbb{N}^*$. Do đó, nhờ việc thực hiện liên tiếp phép thay số đối với «đa giác số» ban đầu, ta chỉ có thể có được hữu hạn các «đa giác số» đôi một khác nhau. Suy ra $\exists$ hai số nguyên $s > t \geqslant 1$ sao cho

$$a_i^{(t)} = a_i^{(s)}, \quad \forall i = 1, 2, \dots, 1993 \qquad (6).$$

Nếu $t = 1$ thì ta có đpcm. Xét $t > 1$. Khi đó:

$$(6) \iff a_i^{(t-1)} \cdot a_{i+1}^{(t-1)} = a_i^{(s-1)} \cdot a_{i+1}^{(s-1)}, \quad \forall i = 1, 2, \dots, 1993$$

$$\iff \begin{bmatrix} \dfrac{a_i^{(t-1)}}{a_i^{(s-1)}} = 1, & \forall i = 1, 2, \dots, 1993 & (7) \\[8pt] \dfrac{a_i^{(t-1)}}{a_i^{(s-1)}} = -1, & \forall i = 1, 2, \dots, 1993 & (8) \end{bmatrix}$$

Dễ thấy $\displaystyle\prod_{i=1}^{1993} a_i^{(m)} = 1,\; \forall m \in \mathbb{N}^*$. Suy ra $(8)$ không thể xảy ra. Vậy phải có $(7)$, nghĩa là phải có $a_i^{(t-1)} = a_i^{(s-1)},\; \forall i = 1, 2, \dots, 1993$. Từ đây, dễ dàng có $a_i^{(1)} = a_i^{(s-t+1)},\; \forall i = 1, 2, \dots, 1993$. Vì $s > t > 1$ nên $s - t + 1 \geqslant 2$ và do đó ta có đpcm.

**Bình luận:** Bằng phương pháp của lời giải trên có thể giải được bài toán khái quát từ bài đã ra bằng cách thay $1993$ bởi $2n + 1,\; n \in \mathbb{N}^*$.

---

### Bài 6

*Cho $a_0 = 2,\; b_0 = 1$. Lập hai dãy số $\{a_n\}$ và $\{b_n\}$ với $n = 0, 1, 2, \dots$ theo quy tắc sau:*

$$a_{n+1} = \frac{2a_n \cdot b_n}{a_n + b_n}, \qquad b_{n+1} = \sqrt{a_{n+1} \cdot b_n}.$$

*Chứng minh rằng các dãy $\{a_n\}$ và $\{b_n\}$ có cùng một giới hạn chung khi $n \to \infty$. Tìm giới hạn chung đó.*

**Lời giải:** Trước hết, tìm số hạng tổng quát của mỗi dãy $\{a_n\}, \{b_n\}$. Ta có:

$$a_0 = 2 = \frac{1}{\frac{1}{2}} = \frac{1}{\cos\frac{\pi}{3}}, \qquad b_0 = 1,$$

$$a_1 = \frac{2a_0 b_0}{a_0 + b_0} = \frac{2}{\frac{1}{a_0} + \frac{1}{b_0}} = \frac{2}{\cos\frac{\pi}{3} + 1} = \frac{1}{\cos^2\frac{\pi}{6}},$$

$$b_1 = \sqrt{a_1 b_0} = \frac{1}{\cos\frac{\pi}{6}}.$$

Từ đó, bằng quy nạp theo $n$, dễ dàng chứng minh được:

$$a_n = \frac{1}{\cos\frac{\pi}{2\cdot 3}\cos\frac{\pi}{2^2\cdot 3}\cdots\cos\frac{\pi}{2^n\cdot 3}\cos\frac{\pi}{2^n\cdot 3}}, \quad \forall n \geqslant 1,$$

$$b_n = \frac{1}{\cos\frac{\pi}{2\cdot 3}\cos\frac{\pi}{2^2\cdot 3}\cdots\cos\frac{\pi}{2^n\cdot 3}}, \quad \forall n \geqslant 1.$$

Với lưu ý:

$$\cos\frac{\pi}{2\cdot 3}\cos\frac{\pi}{2^2\cdot 3}\cdots\cos\frac{\pi}{2^n\cdot 3} = \frac{\sin\frac{\pi}{3}}{2^n \sin\frac{\pi}{2^n\cdot 3}}, \quad \forall n \geqslant 1,$$

ta có:

$$a_n = \frac{2^n \sin\frac{\pi}{2^n\cdot 3}}{\sin\frac{\pi}{3}\cos\frac{\pi}{2^n\cdot 3}}, \quad \forall n \geqslant 1 \qquad (9)$$

$$b_n = \frac{2^n \sin\frac{\pi}{2^n\cdot 3}}{\sin\frac{\pi}{3}}, \quad \forall n \geqslant 1 \qquad (10)$$

Từ $(9), (10)$ dễ dàng suy ra $\exists \displaystyle\lim_{n\to\infty} a_n$ và $\exists \displaystyle\lim_{n\to\infty} b_n$. Hơn nữa:

$$\lim_{n\to\infty} a_n = \lim_{n\to\infty} \frac{2^n \sin\frac{\pi}{2^n\cdot 3}}{\sin\frac{\pi}{3}\cos\frac{\pi}{2^n\cdot 3}} = \frac{\frac{\pi}{3}}{\sin\frac{\pi}{3}} = \frac{2\sqrt{3}\pi}{9},$$

$$\lim_{n\to\infty} b_n = \lim_{n\to\infty} a_n \cdot \lim_{n\to\infty} \cos\frac{\pi}{2^n\cdot 3} = \frac{2\sqrt{3}\pi}{9}.$$

Vậy: $\displaystyle\lim_{n\to\infty} a_n = \lim_{n\to\infty} b_n = \frac{2\sqrt{3}\pi}{9}$.
