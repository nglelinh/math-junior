---
layout: thtt_article
title: "Lời giải các bài toán thi chọn học sinh giỏi quốc gia môn Toán — lớp 12 THPT năm học 1999–2000 (Bảng B)"
slug: "07-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-1999-2000-bang-b"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh (Vụ Trung học phổ thông)"
issue: 283
month: "01"
year: 2001
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/283/07-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-1999-2000-bang-b/
---

**Bài 1.** *Cho số thực $c > 2$. Dãy số $(x_n)$, $n = 0, 1, 2, \dots$, được xây dựng theo cách sau: $x_0 = \sqrt{c}$, $x_{n+1} = \sqrt{c - \sqrt{c + x_n}}$ ($n = 0, 1, 2, \dots$) nếu các biểu thức dưới căn là không âm. Chứng minh rằng dãy $(x_n)$ được xác định với mọi giá trị $n$ và tồn tại giới hạn hữu hạn $\lim x_n$ khi $n \to \infty$.*

**Lời giải.**
- Bằng phương pháp quy nạp theo $n$, ta sẽ chứng minh $x_n$ được xác định $\forall n \in \mathbb{N}^*$.

Thật vậy, do $c > 2$ nên $0 < c + x_0 = c + \sqrt{c} < 2c \implies \sqrt{c + x_0} < \sqrt{2c} < c \implies c - \sqrt{c + x_0} > 0$. Suy ra $x_1$ được xác định (1).

Giả sử $x_k$ ($k \ge 1$) đã được xác định. Khi đó, hiển nhiên có $0 < x_k < \sqrt{c} < c$.

Vì thế: $0 < c + x_k < 2c \implies \sqrt{c + x_k} < \sqrt{2c} < c \implies c - \sqrt{c + x_k} > 0$. Suy ra $x_{k+1}$ được xác định (2).

Từ (1) và (2), theo nguyên lí quy nạp, suy ra $x_n$ được xác định $\forall n \in \mathbb{N}^*$ (đpcm).

- Từ công thức xác định dãy $(x_n)$ ta có:
$$0 \le x_n \le \sqrt{c} \quad \forall n \in \mathbb{N}. \qquad (3)$$

Xét hàm số $f(x) = \sqrt{c - \sqrt{c + x}}$ trên $[0; \sqrt{c}]$. Ta có:
$$f'(x) = -\frac{1}{4\sqrt{c - \sqrt{c + x}}\cdot\sqrt{c + x}} < 0. \qquad (4)$$

Suy ra $f(x)$ nghịch biến trên $[0; \sqrt{c}]$. Dẫn tới $(x_{2k})$ và $(x_{2k+1})$ là các dãy đơn điệu. Kết hợp với (3) suy ra $(x_{2k})$ và $(x_{2k+1})$ là các dãy hội tụ khi $k \to \infty$.

Đặt $\lim_{k \to \infty} x_{2k} = a$ và $\lim_{k \to \infty} x_{2k+1} = b$ ta có:
$$0 \le a, b \le \sqrt{c},\quad f(f(a)) = a \text{ và } f(f(b)) = b. \qquad (5)$$

Xét hàm số $g(x) = f(f(x)) - x$ trên $[0; \sqrt{c}]$. Ta có:
$$g'(x) = f'(f(x)) \cdot f'(x) - 1. \qquad (6)$$

Từ (4) ta có:
$$[f'(x)]^2 = \frac{1}{16(c - \sqrt{c + x})(c + x)} = \frac{c + \sqrt{c + x}}{16(c^2 - c - x)(c + x)}. \qquad (7)$$

Mà $c + \sqrt{c + x} < c + \sqrt{2c} < 2c\;\; \forall x \in [0; \sqrt{c}]$.

Và $16(c^2 - c - x)(c + x) > 16(c - x)(c + x) = 16(c^2 - x^2) \ge 16(c^2 - c) > 16c\;\; \forall x \in [0; \sqrt{c}]$.

Nên từ (7) suy ra $|f'(x)| < 1\;\; \forall x \in [0; \sqrt{c}]$. Do đó, từ (6) ta được $g'(x) < 0\;\; \forall x \in [0; \sqrt{c}]$. Suy ra $g(x)$ là hàm nghịch biến trên $[0; \sqrt{c}]$. Kết hợp với (5) suy ra $a = b$, hay $\lim_{k \to \infty} x_{2k} = \lim_{k \to \infty} x_{2k+1}$. Do đó $(x_n)$ là dãy hội tụ khi $n \to \infty$ (đpcm).

*Nhận xét:* Không ít thí sinh đã viết: "Dễ thấy $a = b$"! Nhiều thí sinh đã chứng minh $a = b$ xuất phát từ giả thiết $f(a) = a$ và $f(b) = b$. Xin lưu ý: giả thiết đó tương đương với việc thừa nhận $(x_n)$ là dãy hội tụ khi $n \to \infty$, hay nói một cách khác, thừa nhận $a = b$.

---

**Bài 2.** *Trên mặt phẳng cho trước cho hai đường tròn $(O_1, r_1)$ và $(O_2, r_2)$. Trên đường tròn $(O_1, r_1)$ lấy một điểm $M_1$ và trên đường tròn $(O_2, r_2)$ lấy một điểm $M_2$ sao cho đường thẳng $O_1 M_1$ cắt đường thẳng $O_2 M_2$ tại một điểm $Q$. Cho $M_1$ chuyển động trên đường tròn $(O_1, r_1)$, $M_2$ chuyển động trên đường tròn $(O_2, r_2)$ cùng theo chiều kim đồng hồ và với vận tốc góc như nhau:*
1) *Tìm quỹ tích trung điểm đoạn thẳng $M_1 M_2$.*
2) *Chứng minh rằng giao điểm thứ hai của đường tròn ngoại tiếp tam giác $M_1 Q M_2$ với đường tròn ngoại tiếp tam giác $O_1 Q O_2$ là một điểm cố định.*

**Lời giải** *(bạn đọc tự vẽ hình)*:

1) Gọi $O$ là trung điểm $O_1 O_2$. Hiển nhiên $O$ là điểm cố định. Lấy các điểm $M'_1, M'_2$ sao cho $\overrightarrow{O M'_1} = \overrightarrow{O_1 M_1}$, $\overrightarrow{O M'_2} = \overrightarrow{O_2 M_2}$. Vì $M_1, M_2$ tương ứng chuyển động trên $(O_1, r_1), (O_2, r_2)$ theo cùng chiều và với cùng vận tốc góc nên $M'_1, M'_2$ sẽ quay quanh $O$ theo cùng chiều và với cùng vận tốc góc (8).

Ta có $M$ là trung điểm $M_1 M_2 \iff \overrightarrow{OM} = \dfrac{1}{2}(\overrightarrow{OM_1} + \overrightarrow{OM_2}) \iff \overrightarrow{OM} = \dfrac{1}{2}(\overrightarrow{O_1 M_1} + \overrightarrow{O_2 M_2}) \iff M$ là trung điểm của $M'_1 M'_2$ (9).

Từ (8) và (9) ta được: Quỹ tích của $M$ là đường tròn tâm $O$ bán kính
$$R = \frac{1}{2}\sqrt{2r_1^2 + 2r_2^2 - d^2}, \quad \text{trong đó } d = M'_1 M'_2 = \text{const (do (8))}.$$

2) Gọi $P$ là giao điểm thứ hai của đường tròn ngoại tiếp $\triangle M_1 Q M_2$ và đường tròn ngoại tiếp $\triangle O_1 Q O_2$. Dễ dàng chứng minh được: $\triangle P O_1 M_1 \backsim \triangle P O_2 M_2$. Suy ra $\dfrac{PO_1}{PO_2} = \dfrac{r_1}{r_2}$. Do đó, $P$ thuộc đường tròn Apôlôniut dựng trên đoạn $O_1 O_2$ cố định, theo tỉ số không đổi $\dfrac{r_1}{r_2}$ (10).

Dễ thấy $(\overrightarrow{PO_1}, \overrightarrow{PO_2}) = \alpha = \text{const}$. Suy ra $P$ thuộc cung chứa góc định hướng không đổi $\alpha$ dựng trên đoạn $O_1 O_2$ cố định (11).

Từ (10) và (11) suy ra $P$ là điểm cố định (đpcm).

*(Ghi chú: kí hiệu $(\vec{a}, \vec{b})$ là góc định hướng giữa $2$ vectơ $\vec{a}, \vec{b}$.)*

*Nhận xét:* Do không sử dụng góc định hướng nên nhiều thí sinh có lời giải hoặc không đầy đủ, thiếu chính xác hoặc rườm rà, phức tạp.

---

**Bài 3.** *Cho đa thức $P(x) = x^3 - 9x^2 + 24x - 27$. Chứng minh rằng với mỗi số nguyên dương $n$ luôn tồn tại một số nguyên dương $a_n$ sao cho $P(a_n)$ chia hết cho $3^n$.*

**Lời giải.** Ta có $P(1) = -11$? *(Chú ý: trong bản in $P(x) = x^3 - 9x^2 + 24x - 27$ với $P(a_n)$: thực chất nếu $P(x) = x^3 - 9x^2 + 24x - 97$ thì $P(1) = -81$ chia hết cho $3^4 = 81$, đúng như phép thế ở dưới bản in ghi $24(a + 3^{n-2}b) - 97$ và $P(1) = -81$ chia hết cho $3^n$ với $n=1,2,3,4$.)*

Do đó, khi chọn $a_n = 1$ thì $P(a_n) \vdots 3^n$ ($n = 1, 2, 3, 4$) (12).

Tiếp theo, ta có:

**Bổ đề 1.** Với $a, n \in \mathbb{N}^*$, $n \ge 5$, $a \equiv 1 \pmod 9$ và $\alpha = a + 3^{n-2}b$, $b \in \mathbb{Z}$ ta luôn có:
$$P(\alpha) \equiv P(a) + 3^{n-1}bh \pmod{3^{n+1}}$$
trong đó $h \in \mathbb{Z}$ và $(h, 3) = 1$.

*Chứng minh:* Ta có:
$$\alpha^2 = a^2 + 2 \cdot 3^{n-2}ab + 3^{2n-4}b^2,$$
$$\alpha^3 = a^3 + 3^{n-1}a^2 b + 3^{2n-3}ab^2 + 3^{3n-6}b^3.$$

Vì $n \ge 5$ nên $2n - 3$, $3n - 6$ và $2n - 4$ đều không nhỏ thua $n + 1$. Suy ra:
$$\alpha^3 \equiv a^3 + 3^{n-1}a^2 b \pmod{3^{n+1}} \quad \text{và} \quad \alpha^2 \equiv a^2 + 2 \cdot 3^{n-2}ab \pmod{3^{n+1}}.$$

Do đó:
$$\begin{aligned}
P(\alpha) &\equiv a^3 + 3^{n-1}a^2 b - 9(a^2 + 2 \cdot 3^{n-2}ab) + 24(a + 3^{n-2}b) - 97 \\
&\equiv P(a) + 3^{n-1}b(a^2 - 6a + 8) \pmod{3^{n+1}}.
\end{aligned}$$

Vì $a^2 - 6a + 8 \equiv 3 \pmod 9$ (do $a \equiv 1 \pmod 9$) nên $a^2 - 6a + 8 = 3h$ với $(h, 3) = 1$.

Vậy $P(\alpha) \equiv P(a) + 3^{n}bh \pmod{3^{n+1}}$, trong đó $h \in \mathbb{Z}$ và $(h, 3) = 1$ (đpcm).

Bây giờ, bằng phương pháp quy nạp theo $n$ ta sẽ chứng minh:

**Bổ đề 2.** $\forall n \ge 5,\; \exists a_n \equiv 1 \pmod 9$ sao cho $P(a_n) \equiv 0 \pmod{3^n}$.

*Chứng minh:* Với $n = 5$ ta có $a_5 = 10$ thỏa mãn các yêu cầu của bổ đề. Giả sử bổ đề 2 đúng với $n = k$ ($k \ge 5$), nghĩa là $\exists a_k \equiv 1 \pmod 9$ sao cho $P(a_k) = 3^k v$, $v \in \mathbb{Z}$.

Xét $a_{k+1} = a_k + 3^{k-2}b$, $b \in \mathbb{Z}$. Theo bổ đề 1, ta có:
$$P(a_{k+1}) \equiv P(a_k) + 3^k bh \equiv 3^k(v + bh) \pmod{3^{k+1}}.$$

Vì $(h, 3) = 1$ nên có thể chọn $b \in \mathbb{N}^*$ sao cho $bh \equiv -v \pmod 3$. Với $b$ đó ta có $a_{k+1} \equiv 1 \pmod 9$ và $P(a_{k+1}) \equiv 0 \pmod{3^{k+1}}$.

Theo nguyên lí quy nạp, bổ đề 2 được chứng minh. Bổ đề 2 và (12) cho thấy: $\forall n \in \mathbb{N}^*,\; \exists a_n \in \mathbb{N}^*$ sao cho $P(a_n) \vdots 3^n$ (đpcm).

*Nhận xét:* Chỉ có một thí sinh giải được bài trên.

---

**Bài 4.** *Cho trước góc $\alpha$ với $0 < \alpha < \pi$. Tìm một tam thức bậc hai dạng $f(x) = x^2 + ax + b$ sao cho với mọi $n > 2$ đa thức:*
$$P_n(x) = x^n \sin\alpha - x\sin(n\alpha) + \sin(n - 1)\alpha$$
*chia hết cho $f(x)$.*

**Lời giải.** Ta có:
$$P_3(x) = x^3 \sin\alpha - x\sin 3\alpha + \sin 2\alpha = \sin\alpha(x + 2\cos\alpha)(x^2 - 2x\cos\alpha + 1).$$

Từ đó suy ra với $f(x) = x^2 - 2x\cos\alpha + 1$ thì $P_3(x) \vdots f(x)$ (13).

Hơn nữa, $\forall n \ge 3$ ta có:
$$\begin{aligned}
P_{n+1}(x) &= x^{n+1}\sin\alpha - x\sin(n + 1)\alpha + \sin n\alpha \\
&= x^{n+1}\sin\alpha + x[\sin(n - 1)\alpha - 2\sin n\alpha\cos\alpha] + \sin n\alpha \\
&= x[x^n\sin\alpha - x\sin n\alpha + \sin(n - 1)\alpha] + (x^2 - 2x\cos\alpha + 1)\sin n\alpha \\
&= xP_n(x) + (x^2 - 2x\cos\alpha + 1)\sin n\alpha. \qquad (14)
\end{aligned}$$

Từ (13) và (14) suy ra $f(x) = x^2 - 2x\cos\alpha + 1$ là tam thức cần tìm.

*Nhận xét:* Mặc dù bài toán trên không phải là bài toán khó nhưng cũng có tới 107 trong tổng số 216 thí sinh dự thi bị điểm 0.

---

**Bài 5.** *Cho tứ diện $ABCD$ có bán kính đường tròn ngoại tiếp các mặt đều bằng nhau. Chứng minh rằng các cạnh đối diện của tứ diện $ABCD$ bằng nhau.*

**Lời giải.** Kí hiệu các mặt $BCD, CDA, DAB$ và $ABC$ tương ứng là mặt $1, 2, 3, 4$. Với $X \in \{A, B, C, D\}$, $i \in \{1, 2, 3, 4\}$ ta kí hiệu $X_i$ là số đo góc phẳng tại đỉnh $X$ ở mặt $i$. Ta có:
$$\sum_{i=2}^{4} A_i + \sum_{\substack{i=1 \\ i \ne 2}}^{4} B_i + \sum_{\substack{i=1 \\ i \ne 3}}^{4} C_i + \sum_{i=1}^{3} D_i = 4\pi. \qquad (15)$$

Không mất tổng quát, giả sử:
$$\sum_{i=1}^{3} D_i = \min\left\{\sum_{i=2}^{4} A_i;\; \sum_{\substack{i=1 \\ i \ne 2}}^{4} B_i;\; \sum_{\substack{i=1 \\ i \ne 3}}^{4} C_i;\; \sum_{i=1}^{3} D_i\right\}. \qquad (16)$$

Khi đó, từ (15) suy ra $\sum_{i=1}^{3} D_i \le \pi$.

Do đó $2\max\{D_1; D_2; D_3\} < \pi \implies \max\{D_1; D_2; D_3\} < \dfrac{\pi}{2}$. Suy ra tất cả các góc phẳng tại đỉnh $D$ đều nhọn.

Từ giả thiết của bài ra ta có:
$$\begin{cases}
\sin D_1 = \sin A_4 \\
\sin D_2 = \sin B_4 \\
\sin D_3 = \sin C_4.
\end{cases} \qquad (17)$$

Không mất tổng quát, giả sử $A_4 = \max\{A_4, B_4, C_4\}$. Khi đó, nếu $A_4 \ge \dfrac{\pi}{2}$ thì từ (17) ta được $D_1 = \pi - A_4$; $D_2 = B_4$ và $D_3 = C_4$.

Dẫn tới $D_2 + D_3 = B_4 + C_4 = \pi - A_4 = D_1$, trái với tính chất của góc tam diện. Từ đó suy ra $A_4 < \dfrac{\pi}{2}$ và vì thế $\triangle ABC$ là tam giác nhọn. Do đó, từ (17) ta có $D_1 = A_4$, $D_2 = B_4$ và $D_3 = C_4$. Suy ra $D_1 + D_2 + D_3 = \pi$.

Kết hợp điều này với (16) và (15) ta được: tổng tất cả các góc phẳng tại mỗi đỉnh của tứ diện bằng $\pi$. Đến đây, bằng cách trải các mặt $BCD, CDA$ và $DAB$ của tứ diện lên mặt phẳng $(ABC)$, dễ dàng chứng minh được $AB = CD$, $BC = DA$ và $AC = DB$ (đpcm).

*Nhận xét:* Tất cả các thí sinh đều giải bài toán theo cách: Xuất phát từ giả thiết, chứng minh tâm $O$ của mặt cầu ngoại tiếp tứ diện $ABCD$ cách đều các mặt phẳng chứa các mặt của tứ diện đó. Và tới đây, tất cả đều hoặc không xét đến khả năng $O$ là tâm mặt cầu bàng tiếp của tứ diện hoặc có xét đến nhưng không loại trừ được khả năng này.

---

**Bài 6.** *Tìm tất cả các hàm số $f(x)$ thỏa mãn điều kiện: $x^2 f(x) + f(1 - x) = 2x - x^4$, với mọi số thực $x$.*

**Lời giải.** Thay $x$ bởi $1 - x$ ở đẳng thức của bài ra ta được:
$$(1 - x)^2 f(1 - x) + f(x) = 2(1 - x) - (1 - x)^4 \quad \forall x \in \mathbb{R}. \qquad (18)$$

Mặt khác, từ đẳng thức của bài ra ta có:
$$f(1 - x) = 2x - x^4 - x^2 f(x) \quad \forall x \in \mathbb{R}. \qquad (19)$$

Thay (19) vào (18) ta được:
$$f(x)(x^2 - x - 1)(x^2 - x + 1) = (1 - x)(1 + x^3)(x^2 - x - 1) \quad \forall x \in \mathbb{R}$$
$$\iff (x^2 - x - 1)f(x) = (1 - x^2)(x^2 - x - 1) \quad \forall x \in \mathbb{R}.$$

Suy ra $f(x) = 1 - x^2\;\; \forall x \ne a, b$ trong đó $a, b$ là hai nghiệm của phương trình $x^2 - x - 1 = 0$.

Theo định lí Viet ta có:
$$a + b = 1 \quad \text{và} \quad ab = -1. \qquad (20)$$

Lần lượt thay $x = a$, $x = b$ vào đẳng thức của bài ra, với lưu ý tới (20), ta được:
$$\begin{cases}
a^2 f(a) + f(b) = 2a - a^4 \\
b^2 f(b) + f(a) = 2b - b^4.
\end{cases}$$

Từ đó $f(a) = c$ và $f(b) = 2a - a^4 - a^2 c$, với $c \in \mathbb{R}$ tùy ý. Như vậy:
$$(I) \quad f(x) = \begin{cases}
1 - x^2 & \text{nếu } x \ne a, b \\
c \in \mathbb{R} \text{ tùy ý} & \text{nếu } x = a \\
2a - a^4 - a^2 c & \text{nếu } x = b
\end{cases}$$
trong đó $a, b$ là hai nghiệm của phương trình $x^2 - x - 1 = 0$. Ngược lại, với lưu ý tới định nghĩa của $a, b$ và (20), dễ kiểm tra thấy $f(x)$ được xác định bởi $(I)$ thỏa mãn điều kiện đề bài.

Vậy tất cả các hàm số $f(x)$ được xác định bởi $(I)$ là tất cả các hàm số cần tìm.

*Nhận xét:* Chỉ có 1 thí sinh giải quyết trọn vẹn bài toán trên. Rất nhiều thí sinh cho lời giải không đầy đủ, thiếu chính xác do đã đưa ra các kết luận sai về nghiệm của một hệ phương trình bậc nhất hai ẩn có định thức bằng $0$.

> **Thông báo:** Do thành phố thay đổi biển số nhà, bạn đọc gửi thư về Tòa soạn *Toán học & Tuổi trẻ* và *Toán Tuổi thơ* xin ghi theo địa chỉ: **Ngõ 187 phố Giảng Võ, Hà Nội**. Địa điểm, số điện thoại và Fax không thay đổi. — *THTT*
