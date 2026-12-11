---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/245 – T10/245 và L1/245 – L2/245)"
slug: "03-giai-bai-ky-truoc-245"
section: "Giải bài kì trước"
author: "Lê Thống Nhất, Tố Nguyên, Đặng Viễn, Vũ Kim Thủy, Nguyễn Minh Hà, Đặng Hùng Thắng, Nguyễn Khắc Minh, Nguyễn Văn Mậu, Mai Anh"
issue: 249
month: "03"
year: 1998
magazine_pages: "4–10"
pages: "4–10"
lang: vi
permalink: /thtt/249/03-giai-bai-ky-truoc-245/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 249">
</figure>

## Bài T1/245

**Đề bài.** Cho $x_0 = 1$, xét dãy số:
$$x_0,\quad x_1 = \frac{\sqrt{3} + x_0}{1 - \sqrt{3}x_0},\quad x_2 = \frac{\sqrt{3} + x_1}{1 - \sqrt{3}x_1},\;\dots,\quad x_n = \frac{\sqrt{3} + x_{n-1}}{1 - \sqrt{3}x_{n-1}}.$$
Tính $x_{1997}$.

**Lời giải** *(của bạn Ngô Thế Hùng, 8C, Hà Nội - Amsterdam và Trần Quang Vinh, $9\text{A}_1$, THCS Lê Quý Đôn, Ý Yên, Nam Định)*.

Ta sẽ chứng minh $x_{3k} = x_0$ với mọi số tự nhiên $k$ bằng phương pháp quy nạp toán học:
- Với $k = 0$ thì $x_{3\cdot 0} = x_0$, hiển nhiên đúng.
- Giả sử mệnh đề đúng với $k = n - 1$, tức là $x_{3(n-1)} = x_0 = 1$, thì:
$$x_{3n-2} = \frac{\sqrt{3} + 1}{1 - \sqrt{3}} = -2 - \sqrt{3},$$
$$x_{3n-1} = \frac{\sqrt{3} + x_{3n-2}}{1 - \sqrt{3}x_{3n-2}} = \frac{\sqrt{3} + (-2 - \sqrt{3})}{1 - \sqrt{3}(-2 - \sqrt{3})} = \frac{-2}{4 + 2\sqrt{3}} = \sqrt{3} - 2,$$
$$\Rightarrow x_{3n} = \frac{\sqrt{3} + x_{3n-1}}{1 - \sqrt{3}x_{3n-1}} = \frac{\sqrt{3} + (\sqrt{3} - 2)}{1 - \sqrt{3}(\sqrt{3} - 2)} = \frac{2\sqrt{3} - 2}{2\sqrt{3} - 2} = 1 = x_0.$$
Do đó, mệnh đề đúng với $k = n$.

Từ đó $x_{1995} = x_{3 \cdot 665} = x_0 = 1$. Suy ra $x_{1996} = -2 - \sqrt{3}$ và $x_{1997} = \sqrt{3} - 2$.

**Nhận xét.** Nhiều bạn nhận thấy bài này tương tự đề T1/244. Tuy nhiên rất ít bạn lí luận chặt chẽ, thậm chí có đến 32 bạn tính sai $x_{1997}$. Một điều cần lưu ý với các bạn là kết quả nên khử căn thức ở mẫu, nhiều bạn để kết quả $x_{1997} = \frac{-1}{2 + \sqrt{3}}$, $x_{1997} = \frac{1 - \sqrt{3}}{1 + \sqrt{3}}$. Đôi bạn sử dụng phương pháp lượng giác và cho được công thức tổng quát tính $x_n$ bất kì.

*Các bạn có lời giải tốt hơn:* Phạm Kim Anh (Quảng Ngãi), Lê Đình Tiến (Hải Dương), Trần Thị Phú, Trần Thị Hồng Tình (Nghệ An), Phan Minh Trường (TP. Hồ Chí Minh), Đinh Trung Hiếu (Thừa Thiên Huế), Lương Thế Nhân, Võ Hữu Tín (Bạc Liêu), Trần Thị Anh Thi (Đà Nẵng), Nguyễn Trà Mến (Thái Bình), Kim Đình Thái (Vĩnh Phúc), Hoàng Kim (Quảng Bình), Lê Anh Minh, Lê Văn Thanh (Hải Phòng), v.v...

*Lê Thống Nhất*

## Bài T2/245

**Đề bài.** Tìm nghiệm nguyên của phương trình:
$$x^2(y - 5) - xy = x - y + 1.$$

**Lời giải** *(của Trần Anh Dũng, 8A, THCS Lê Quý Đôn, Cầu Giấy, Hà Nội)*.

Ta có:
$$x^2(y - 5) - xy = x - y + 1 \Leftrightarrow y(x^2 - x + 1) = 5x^2 + x + 1$$
$$\Rightarrow y = \frac{5x^2 + x + 1}{x^2 - x + 1} = 5 + \frac{6x - 4}{x^2 - x + 1}. \qquad (1)$$

(Để ý rằng $x^2 - x + 1 = \left(x - \frac{1}{2}\right)^2 + \frac{3}{4} > 0$ và $x^2 - x + 1 = x(x - 1) + 1$ là một số lẻ.)

Mà $y$ là một số nguyên nên phải có:
$$(3x - 2) \;\vdots\; (x^2 - x + 1) \qquad (2)$$
hay:
$$(3x^2 - 2x) \;\vdots\; (x^2 - x + 1). \qquad (3)$$
Nhưng ta có:
$$3(x^2 - x + 1) \;\vdots\; (x^2 - x + 1). \qquad (4)$$
Từ (3) và (4) suy ra $(x - 3) \;\vdots\; (x^2 - x + 1)$, hay:
$$(3x - 9) \;\vdots\; (x^2 - x + 1). \qquad (5)$$
Từ (2) và (5) ta suy ra:
$$7 \;\vdots\; (x^2 - x + 1). \qquad (6)$$

- Nếu $x^2 - x + 1 = 1 \Rightarrow x = 0$ hoặc $x = 1$.
  - Với $x = 0$ ta có $y = 1$ (theo (1)).
  - Với $x = 1$ ta có $y = 7$.
- Nếu $x^2 - x + 1 = 7 \Rightarrow x = -2$ hoặc $x = 3$.
  - Với $x = -2$ ta có $y = 5 - \frac{16}{7}$ (loại).
  - Với $x = 3$ ta có $y = 7$.

Thử các cặp nghiệm tìm được $(x, y) = (0, 1), (1, 7), (3, 7)$ vào phương trình ta thấy đều thỏa mãn. Vậy nghiệm của phương trình là $(x, y) = (0, 1), (1, 7), (3, 7)$.

**Nhận xét.** *Các bạn có lời giải tốt:* Đào Thị Chi, Hàn Thế Anh (Bắc Giang), Phạm Thanh Hòa, Khương Anh Tuấn (Hà Tây), Vương Giang Vũ, Bùi Tuấn Phương, Nguyễn Hoài Anh (Hà Nội), Phạm Lam Quý (Quảng Ninh), Lê Đình Tiến, Hoàng Thị Nguyệt Ánh (Hải Dương), Đặng Đình Trinh (Ninh Bình), Đinh Thanh Thương, Phan Thanh Minh (Nghệ An), Huỳnh Minh Việt (Quảng Nam), Vũ Xuân Ngọc Tín (Đồng Nai), v.v...

*Tố Nguyên*

## Bài T3/245

**Đề bài.** Tìm các số nguyên $(a, b, c, d)$ thỏa mãn hệ phương trình:
$$\begin{cases}
ac - 3bd = 4 \\
ad + bc = 3.
\end{cases}$$

**Lời giải** *(Dựa theo Vũ Đức Nghĩa, 9B THCS Đông Cương, Tp. Thanh Hóa)*.

Ta có:
$$25 = (ac - 3bd)^2 + (ad + bc)^2 = 8(bd)^2 + (ac - bd)^2 + (ad - bc)^2 \ge 8(bd)^2.$$
Suy ra $(bd)^2 \le 25 : 8 < 4$, mà $bd$ nguyên nên $|bd| \le 1$.

- Với $|bd| = 1$ thì không có giá trị nguyên nào của $a, b, c, d$ thỏa mãn hệ.
- Với $|bd| = 0$ ta dễ dàng tính ra các bộ số sau đây:
$$(1, 0, 4, 3),\; (-1, 0, -4, -3),\; (4, 3, 1, 0),\; (-4, -3, -1, 0).$$
Thử lại, ta được các bộ số này đều là nghiệm của hệ đã cho.

**Nhận xét.** Có 133 bài giải, tất cả đều giải đúng nhưng hầu như không có bạn nào thử lại nghiệm mặc dù chúng chỉ là nghiệm của một phương trình (hay bất phương trình) hệ quả của phương trình đã cho. *Lời giải tốt gồm có:* Trần Đức Hiệu (Nam Định), Trần Đình Khiêm (Thừa Thiên Huế), Lê Đình Tiến, Trần Quang Khải (Hải Dương), Hà Quang Đạt (Quảng Ngãi), Huỳnh Công Thành, Dương Anh Tuấn (Tp Hồ Chí Minh), Phạm Tuấn (Hà Tĩnh), Lương Thế Nhân (Bạc Liêu), Vương Nguyễn Tấn Lợi (Đồng Nai), v.v...

*Đặng Viễn*

## Bài T4/245

**Đề bài.** $AD, BE, CF$ là ba đường cao của $\triangle ABC$. $G, P$ là hình chiếu của $D$ lên $AB, AC$. $I, K$ là hình chiếu của $E$ lên $AB, BC$. $M, N$ là hình chiếu của $F$ lên $AC, BC$. Chứng minh 6 điểm $G, P, I, K, M, N$ cùng nằm trên một đường tròn.

**Lời giải.**

- Nếu $\triangle ABC$ vuông, bài toán hiển nhiên đúng.
- Ta xét trường hợp $\triangle ABC$ có 3 góc nhọn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-03-t4-245.svg' | relative_url }}" alt="Hình vẽ lời giải bài T4/245: Đường tròn Taylor đi qua 6 hình chiếu G, P, I, K, M, N">
  <figcaption>Hình bài T4/245</figcaption>
</figure>

Tứ giác $AGDP$ nội tiếp được trong đường tròn. Suy ra $\widehat{GAD} = \widehat{GDP}$. Từ đó $\widehat{GPC} + \widehat{GBC} = 180^\circ$, do vậy tứ giác $BCPG$ nội tiếp đường tròn (1).

Rõ ràng $BCEF, EFIM$ cũng là những tứ giác nội tiếp $\Rightarrow \widehat{FEC} + \widehat{FBC} = 180^\circ$ nên $\widehat{FEC} = \widehat{GPB}$, suy ra $FE \parallel GP$.

Mặt khác $\widehat{MIF} + \widehat{MEF} = 180^\circ$ nên:
$$\widehat{MIF} + \widehat{MPG} = 180^\circ. \qquad (2)$$
Do đó tứ giác $GPMI$ nội tiếp được trong $(O_1)$.
Tương tự $MNPK$ nội tiếp được trong $(O_2)$.
Chứng minh tương tự (1) được $AIKC$ là tứ giác nội tiếp.

Từ (1) suy ra $\widehat{MPG} = \widehat{GBC}$, kết hợp với (2) có $\widehat{MIF} + \widehat{GBC} = 180^\circ \Rightarrow IM \parallel BC$. Tương tự được $KP \parallel BA$.

Từ đó ta có $\widehat{IMP} + \widehat{MCK} = \widehat{MCK} + \widehat{AIK} = \widehat{AIK} + \widehat{IKP} \; (= 180^\circ) \Rightarrow \widehat{IMP} + \widehat{IKP} = 180^\circ$ nên $KPMI$ nội tiếp được trong $(O_3)$. Qua 3 điểm không thẳng hàng chỉ có duy nhất 1 đường tròn nên $(O_3) \equiv (O_2) \equiv (O_1)$.

Vậy $G, P, I, K, M, N$ cùng nằm trên một đường tròn.
- Khi $\triangle ABC$ có góc tù chứng minh tương tự.

**Nhận xét.** *Giải tốt bài này có nhiều bạn khắp cả nước:* Đỗ Quang Khánh (Quảng Ninh), Mai Nguyên Dũng (Thái Nguyên), Nguyễn Ngọc Thắng (Phú Thọ), Lê Minh Huệ (Yên Bái), Trương Hải Duyên (Vĩnh Phúc), Lê Sơn Tùng (Bắc Ninh), Phạm Đức Hiệp, Nguyễn Hoàng Long (Hải Phòng), Lưu Tiến Đức (Hà Tây), Hà Thị Mai Dung (Hải Dương), Đặng Ngọc Trang (Thái Bình), Lê Thị Bích Hạnh (Hà Nội), Nguyễn Đức Chính, Trần Quang Vinh (Nam Định), Phạm Tuấn Anh (Thanh Hóa), Vũ Ngọc Dũng, Nguyễn Xuân Toàn (Nghệ An), Dương Tuấn Anh (Hà Tĩnh), Đinh Trung Hiếu (Thừa Thiên - Huế), Nguyễn Quang Thiện (Đà Nẵng), Huỳnh Minh Việt (Quảng Nam), Hà Quang Đạt, Phạm Tuấn Anh (Quảng Ngãi), Nguyễn Thị Thanh Thủy (Bình Định), Dương Thành An (Đắc Lắc), Trần Giang (Bà Rịa - Vũng Tàu), Vũ Thanh Hà, Huỳnh Công Thành, Ngô Trung Hiếu (Tp. Hồ Chí Minh), v.v...

*Vũ Kim Thủy*

## Bài T5/245

**Đề bài.** Cho tứ giác $ABCD$. Chứng minh rằng:
$$AB^2 + BC^2 + CD^2 + DA^2 \ge 2\sqrt{3}\, S(ABCD) + \frac{AC^2 - BD^2}{2}.$$

**Lời giải** *(của nhiều bạn)*.

Trước hết ta chứng minh bổ đề sau:

> **Bổ đề.** Cho tứ giác $ABCD$. $I, J$ theo thứ tự là trung điểm các đường chéo $BD, AC$. Khi đó:
> $$AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2 + 4IJ^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-03-t5-245.svg' | relative_url }}" alt="Hình vẽ lời giải bài T5/245: Tứ giác ABCD với trung điểm hai đường chéo I, J">
  <figcaption>Hình bài T5/245</figcaption>
</figure>

*Chứng minh.* Vì $IJ, IA, IC$ là trung tuyến của các tam giác $AIC, ABD, CBD$ nên ta có:
$$4IJ^2 = 2(IA^2 + IC^2) - AC^2,$$
$$2IA^2 = AB^2 + AD^2 - \frac{BD^2}{2}, \qquad 2IC^2 = CB^2 + CD^2 - \frac{BD^2}{2}$$
$$\Rightarrow 4IJ^2 = AB^2 + BC^2 + CD^2 + DA^2 - AC^2 - BD^2$$
$$\Rightarrow AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2 + 4IJ^2.$$

Trở lại bài toán của ta: Theo bổ đề ta có:
$$\begin{aligned}
AB^2 + BC^2 + CD^2 + DA^2 &\ge AC^2 + BD^2 \\
&= \frac{AC^2}{2} + \frac{3BD^2}{2} + \frac{AC^2 - BD^2}{2} \\
&\ge \sqrt{3}\, AC \cdot BD + \frac{AC^2 - BD^2}{2} \\
&\ge 2\sqrt{3}\, S(ABCD) + \frac{AC^2 - BD^2}{2}.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases}
I \equiv J \\
AC = \sqrt{3}\, BD \\
AC \perp BD
\end{cases} \Leftrightarrow ABCD \text{ là hình thoi có } \widehat{A} = \widehat{C} = 60^\circ,\; \widehat{B} = \widehat{D} = 120^\circ.$$

**Nhận xét.**
1) *Các bạn có lời giải tốt:* Phan Vũ Toàn (Hà Nội), Lưu Tiến Đức (Hà Tây), Lê Đình Tiến (Hải Dương), Mai Nguyên Dũng (Thái Nguyên), Nguyễn Minh Đức (Nghệ An), Trần Mạnh Hùng (Vĩnh Phúc)...
2) Nhiều bạn giải quá dài. Quên không xét hoặc xét không chính xác trường hợp xảy ra đẳng thức.
3) Bạn Phan Vũ Toàn (Lê Quý Đôn, Nghĩa Tân, Hà Nội) đã sử dụng các bất đẳng thức $2IJ \ge |AB - CD|$, $2IJ \ge |AD - BC|$ để đạt được bất đẳng thức mạnh hơn:
$$(AB + CD)^2 + (AD + BC)^2 \ge 4\sqrt{3}\, S(ABCD) + (AC^2 - BD^2).$$
4) Một số bạn dùng bất đẳng thức trong tam giác $a^2 + b^2 + c^2 \ge 4\sqrt{3}\, S$, cũng đi đến kết quả.

*Nguyễn Minh Hà*

## Bài T6/245

**Đề bài.** Cho dãy số $\{x_n\}$ xác định như sau:
$$x_0 = a,\; x_1 = b \quad \text{và với } n \ge 1 \text{ thì } x_{n+1} = 5x_n^2 - 3x_{n-1}.$$
Chứng minh rằng với mọi cách chọn các số nguyên $a, b$ thì dãy trên hoặc không có số nào chia hết cho $1997$ hoặc có vô số số chia hết cho $1997$.

**Lời giải.** Với mỗi $i \in \mathbb{N}$ gọi $r_i$ là số dư của phép chia $x_i$ cho $1997$ ($0 \le r_i < 1997$).

Xét dãy các cặp số $(r_0, r_1), (r_1, r_2), \dots$ Vì tập giá trị của dãy này hữu hạn nên tồn tại $0 \le i < j$ sao cho $r_i = r_j,\; r_{i+1} = r_{j+1} \Leftrightarrow x_i \equiv x_j \pmod{1997},\; x_{i+1} \equiv x_{j+1} \pmod{1997}$. Từ cách xác định $x_n$ suy ra:
$$x_{i+k} \equiv x_{j+k} \pmod{1997} \quad \forall k \in \mathbb{N}. \qquad (1)$$
Mặt khác cũng từ công thức truy hồi suy ra:
$$3x_{i-1} \equiv 3x_{j-1} \pmod{1997} \Rightarrow x_{i-1} \equiv x_{j-1} \pmod{1997},$$
tiếp tục ta được:
$$x_{i-k} \equiv x_{j-k} \pmod{1997} \quad \forall\, 0 \le k \le i. \qquad (2)$$
Vậy từ (1) và (2) rút ra $x_{j+k} \equiv x_{i+k} \pmod{1997}$ hay $x_n \equiv x_{n+T} \pmod{1997}$ với mọi $n \in \mathbb{N}$, ở đó $T = j - i$.

Nếu tập $\{x_0, x_1, \dots, x_{T-1}\}$ không có số nào chia hết cho $1997$ thì với mọi $n$ ta có $x_n \not\equiv 0 \pmod{1997}$ (bởi vì $x_n \equiv x_r$ nếu $n = lT + r,\; 0 \le r \le T - 1$). Nếu tồn tại $0 \le r \le T - 1$ để $x_r \equiv 0 \pmod{1997}$ thì $x_n \equiv 0 \pmod{1997}$ với $\forall n = lT + r$ ($l \in \mathbb{N}$).

**Nhận xét.**
1) Bạn Phạm Việt Ngọc (12A PTN Ngô Sĩ Liên, Bắc Giang) đã tổng quát hóa bài toán như sau: Cho trước $A \in \mathbb{Z}$ và dãy $(x_n)$ xác định bởi $x_0 = a_0, \dots, x_m = a_m$ và thỏa mãn quan hệ:
$$b_0 x_{n+1} = b_1 x_n^{k_1} + b_2 x_{n-1}^{k_2} + \dots + b_m x_{n-m+1}^{k_m} + b_{m+1} x_{n-m} \quad \forall n \ge m$$
ở đó $a_i \in \mathbb{Z},\; b_j \in \mathbb{Z},\; k_i \in \mathbb{N}$ và $(b_0, A) = 1,\; (b_{m+1}, A) = 1$. Chứng minh rằng khi đó hoặc trong dãy không có số nào chia hết cho $A$ hoặc có vô số số chia hết cho $A$.

Bạn Đặng Anh Tuấn (12T Trần Phú, Hải Phòng) còn đặt bài toán tổng quát hơn nữa trong đó dãy $x_n$ xác định truy hồi bởi $x_{n+1} = P(x_n, x_{n-1}, \dots, x_{n-m})$ ở đó $P$ là đa thức $m+1$ biến với hệ số nguyên. Tuy nhiên cách đặt này quá tổng quát nên không đúng bởi lẽ dãy $r_n$ (ở đó $x_n \equiv r_n \pmod{A}$) không nhất thiết tuần hoàn ngay từ đầu mà có thể chỉ tuần hoàn kể từ chỉ số $n \ge n_0$.

2) *Các bạn cho lời giải tốt:* Nguyễn Kim Sô (Phú Thọ), Trần Chí Hòa (Quảng Bình), Lê Anh Dũng (Đắc Lắc), Nguyễn Đức Mạnh, Hà Minh Ngọc, Nguyễn Phong Thiện, Hoàng Tùng (Hà Nội), Lê Quang Nẫm (Tp Hồ Chí Minh), Nguyễn Trọng Kiên, Vũ Biên Cương (Nam Định), Vũ Tuấn Anh (Thái Nguyên), Trần Đại Nghĩa (Hải Dương), Lê Văn Cường (Ninh Bình), Bùi Văn Bình (Thanh Hóa), Nguyễn Mạnh Hà (Hà Đông), v.v...

*Đặng Hùng Thắng*

## Bài T7/245

**Đề bài.** Cho các số tự nhiên $m, n, p$ thỏa mãn điều kiện $p \le m + n$. Chứng minh rằng:
$$(m + n - \beta)!\, p! \sum_{i=\alpha}^{\beta} C_n^i C_m^{p-i}$$
chia hết cho $(m + n - \alpha)!$, trong đó $\alpha = \max\{0, p - m\}$ và $\beta = \min\{p, n\}$.

**Lời giải.** Ta có:
$$(x + 1)^n \cdot (x + 1)^m \equiv (x + 1)^{m+n}$$
$$\Leftrightarrow \left(\sum_{i=0}^n C_n^i x^i\right)\left(\sum_{j=0}^m C_m^j x^j\right) \equiv \sum_{k=0}^{m+n} C_{m+n}^k x^k$$
$$\Leftrightarrow \sum_{i=0}^n \sum_{j=0}^m C_n^i C_m^j x^{i+j} \equiv \sum_{k=0}^{m+n} C_{m+n}^k x^k.$$
Suy ra:
$$\sum_{\substack{0 \le i \le n \\ 0 \le p - i \le m}} C_n^i C_m^{p-i} = C_{m+n}^p \quad (\text{do } p \le m + n). \qquad (1)$$
Mà:
$$\begin{cases} 0 \le i \le n \\ 0 \le p - i \le m \end{cases} \Leftrightarrow \begin{cases} 0 \le i \le n \\ p - m \le i \le p \end{cases} \Leftrightarrow \alpha \le i \le \beta.$$
Nên (1) tương đương với:
$$\sum_{i=\alpha}^{\beta} C_n^i C_m^{p-i} = C_{m+n}^p \Leftrightarrow (m + n - p)!\, p! \sum_{i=\alpha}^{\beta} C_n^i C_m^{p-i} = (m + n)!. \qquad (2)$$
Do $\alpha \ge 0$ nên $(m + n)! \;\vdots\; (m + n - \alpha)!$. Vì thế, từ (2) ta có:
$$(m + n - p)!\, p! \sum_{i=\alpha}^{\beta} C_n^i C_m^{p-i} \;\vdots\; (m + n - \alpha)!.$$
Mà $(m + n - \beta)! \;\vdots\; (m + n - p)!$ (do $\beta \le p \le m + n$) nên:
$$(m + n - \beta)!\, p! \sum_{i=\alpha}^{\beta} C_n^i C_m^{p-i} \;\vdots\; (m + n - \alpha)! \quad (\text{đpcm}).$$

**Nhận xét.** Số bạn gửi lời giải cho bài toán không nhiều. Không ít bạn cho lời giải hoặc quá vắn tắt hoặc quá dài dòng. *Các bạn có lời giải tốt:* Lê Minh Đức, Tạ Xuân Hưng (Yên Bái), Đặng Anh Tuấn (Hải Phòng), Phùng Đức Tuấn, Phạm Văn Hải (Hải Dương), Đỗ Quang Dương (Hòa Bình), Trần Chí Hòa (Quảng Bình), Nguyễn Minh Hoài (ĐHQGHN), Lê Quang Nẫm, Nguyễn Lê Lực (ĐHQGTPHCM).

*Nguyễn Khắc Minh*

## Bài T8/245

**Đề bài.** Cho $n \in \mathbb{N}^*$. Chứng minh rằng:
$$\sum_{k=1}^n \frac{1}{k(2k - 1)} < 2\ln 2.$$

**Lời giải** *(của đa số các bạn)*. Sử dụng các tính chất:
$$\frac{1}{2k(2k - 1)} = \frac{1}{2k - 1} - \frac{1}{2k}; \qquad \frac{1}{1 + t} = \sum_{k=0}^{2n-1} (-t)^k + \frac{t^{2n}}{1 + t} \;(t \ne -1),\quad \int_0^1 \frac{t^{2n}}{1 + t}\, dt > 0,$$
ta có:
$$\int_0^1 \frac{1}{1 + t}\, dt = \sum_{k=0}^{2n-1} \int_0^1 (-t)^k\, dt + \int_0^1 \frac{t^{2n}}{1 + t}\, dt > \sum_{k=0}^{2n-1} \int_0^1 (-t)^k\, dt$$
$$\Rightarrow \ln 2 > 1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots - \frac{1}{2n}$$
$$\Leftrightarrow \ln 2 > \sum_{k=1}^n \frac{1}{2k(2k - 1)} \Leftrightarrow \sum_{k=1}^n \frac{1}{k(2k - 1)} < 2\ln 2.$$

**Cách 2** *(của nhiều bạn)*. Xét hàm số:
$$f(x) = \ln(x + 1) - \left(x - \frac{x^2}{2} + \frac{x^3}{3} - \dots + \frac{x^{2n-1}}{2n - 1} - \frac{x^{2n}}{2n}\right).$$
Ta có:
$$f'(x) = \frac{1}{1 + x} - (1 - x + x^2 - \dots + x^{2n-2} - x^{2n-1}) = \frac{x^{2n}}{1 + x} \ge 0 \quad \forall x \ge 0.$$
Suy ra $f(x)$ đồng biến trên đoạn $[0, 1]$ và $f(1) > f(0)$ (đpcm).

**Nhận xét.** *Rất nhiều bạn có lời giải đúng ở các tỉnh thành:* Nguyễn Đức Mạnh, Kiều Tú Anh, Phạm Ngọc Huy (Hà Nội), Trần Văn Hà, Đặng Anh Tuấn (Hải Phòng), Nguyễn Huy Khương, Phùng Đức Tuấn (Hải Dương), Bùi Xuân Hảo (Hà Tây), Nguyễn Hồng Quang (Lào Cai), Văn Đình Thanh, Trần Nam Dũng (Nghệ An), Lê Duy Diễn, Phạm Văn Thành (Thanh Hóa), Vũ Tuấn Anh (Thái Nguyên), Phạm Việt Ngọc (Bắc Giang), Nguyễn Minh Trường (Vĩnh Long), Trần Hữu Lực, Trần Chí Hòa (Quảng Bình), Lê Thọ Kha (Quảng Trị), Nguyễn Hoàng Anh (Vĩnh Phúc), Vũ Việt Tài (Nam Định), Lê Quang Nẫm, Nguyễn Lê Lực (TP Hồ Chí Minh), Lê Minh Đức (Yên Bái), Lê Anh Dũng (Đắc Lắc), Lê Văn Cương (Ninh Bình), Lê Hoàng Đức Khánh (Quảng Ngãi), Nham Xuân Ngọc (Vũng Tàu), Trần Bá Đơn (Thừa Thiên - Huế), Hoàng Phi Dũng (Kontum), Nguyễn Hoàng Khâm (Khánh Hòa), Nguyễn Vĩnh Trà (Trà Vinh), Nguyễn Minh Đức (Hòa Bình), Đặng Thế Hưng (Quảng Ninh), Nguyễn Hiệp Đồng (Thái Bình), Phạm Văn Sỹ (Bình Định), Nguyễn Kim Sô (Phú Thọ), Nguyễn Tấn Phong (Đà Nẵng), v.v...

*Nguyễn Văn Mậu*

## Bài T9/245

**Đề bài.** Tồn tại hay không một hình lục giác $ABCDEF$ sao cho ba đường chéo $AD, BE, CF$ đồng quy, đồng thời các đường thẳng $AD, BC, FE$ đồng quy tại điểm $I$; các đường thẳng $BE, CD, AF$ đồng quy tại điểm $J$; các đường thẳng $CF, DE, BA$ đồng quy tại điểm $K$ sao cho ba điểm $I, J, K$ thẳng hàng hay không? Tại sao?

**Lời giải.** Dựng tam giác $AJK$ *(hình vẽ)*. Lấy các điểm $F$ trên cạnh $AJ$ và $B$ trên cạnh $AK$. Gọi $O$ là giao điểm của $JB, KF$; $I$ là giao điểm của $AO, JK$; $E$ là giao điểm của $JB, IF$; $C$ là giao điểm của $OK, IB$; $D$ là giao điểm của $EK, IO$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-03-t9-245.svg' | relative_url }}" alt="Hình vẽ lời giải bài T9/245: Dựng lục giác ABCDEF từ tam giác AJK">
  <figcaption>Hình bài T9/245</figcaption>
</figure>

Ta có tia $JC$ là đối cực của $A$ đối với hai tia $JB, JK$ $(\ast)$; tia $JD$ là đối cực của $F$ đối với hai tia $JB, JK$. Suy ra $JC, JD$ tương ứng liên hợp với $JA, JF$ đối với $JB, JK$. Mà hai tia $JA, JF$ trùng nhau nên hai tia $JC, JD$ cũng trùng nhau, hay $J, D, C$ thẳng hàng.

Dễ dàng kiểm tra hình lục giác $ABCDEF$ là hình cần dựng, đồng thời lời giải này cũng trả lời tập hợp các lục giác đó là vô hạn.

*$(\ast)$ Bạn đọc có thể tham khảo: Phạm Văn Hoàn, "Đường đối cực của một điểm đối với hai đường thẳng đồng quy, đối với đường cong" (THTT số 120 tháng 4-1981).*

**Nhận xét.** Trừ một bài giải trả lời phủ định còn thì đều trả lời đúng, phần lớn dựa vào định lí Thales, phép đối xứng trục,... để nêu ra một ví dụ cụ thể. Một số bạn dựa vào các định lí Mênêlaus và Cêva cũng chứng minh được có vô số các lục giác như thế. *Lời giải tốt gồm có:* Lê Huyền Đức (Bà Rịa - Vũng Tàu), Lê Anh Dũng (Đắc Lắc), Trần Đức Thuận, Trần Hữu Lực (Quảng Bình), Nguyễn Viết Tú (Hà Tĩnh), Trần Tuấn Anh (Khánh Hòa), Nguyễn Thị Minh Thoa (Hà Nội), Vũ Huy Toàn (Hải Phòng).

*Đặng Viễn*

## Bài T10/245

**Đề bài.** Cho tứ diện gần đều $ABCD$ ($AD = BC = a;\; AB = CD = b;\; AC = DB = c$). $R, r$ lần lượt là bán kính mặt cầu ngoại tiếp, nội tiếp tứ diện, $V$ là thể tích của nó. Chứng minh rằng:
$$V \le \frac{\sqrt{2}\, abcr}{R}.$$

**Lời giải** *(của nhiều bạn)*.

Trong tứ diện gần đều, tâm cầu ngoại tiếp, tâm cầu nội tiếp, trọng tâm trùng nhau và $h = 4r$ ($h$ là đường cao của tứ diện).

Đối với tứ diện bất kì ta có bất đẳng thức $R \ge 3r$. Đẳng thức xảy ra $\Leftrightarrow$ tứ diện gần đều (đều). Tuy nhiên, đối với tứ diện gần đều, bất đẳng thức trên được chứng minh đơn giản hơn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-03-t10-245.svg' | relative_url }}" alt="Hình vẽ lời giải bài T10/245: Tứ diện gần đều ABCD với tâm cầu ngoại tiếp O, hình chiếu H">
  <figcaption>Hình bài T10/245</figcaption>
</figure>

Gọi $O$ là tâm cầu ngoại tiếp tứ diện, $H$ là hình chiếu của $O$ trên mặt phẳng $(BCD)$, $M$ là giao điểm của $AO$ với mặt phẳng $(BCD)$. Ta có:
$$R = OA = 3OM \ge 3OH = 3r.$$
Đẳng thức xảy ra $\Leftrightarrow AO \perp (BCD) \Leftrightarrow ABCD$ là tứ diện đều.

Trở lại bài toán của ta. Đặt $R' = HB = HC = HD$. Ta có:
$$\begin{aligned}
V \le \frac{\sqrt{2}\, abcr}{R} &\Leftrightarrow \frac{1}{3} h\, S(BCD) \le \frac{\sqrt{2}\, abcr}{R} \\
&\Leftrightarrow \frac{4r}{3} \cdot \frac{abc}{4R'} \le \frac{\sqrt{2}\, abcr}{R} \Leftrightarrow 4R \le 3\sqrt{2}\, R' \\
&\Leftrightarrow 16R^2 \le 18R'^2 \Leftrightarrow 8R^2 \le 9R'^2 \\
&\Leftrightarrow 8R^2 \le 9(R^2 - r^2) \Leftrightarrow 9r^2 \le R^2 \\
&\Leftrightarrow 3r \le R \quad (\text{đúng}).
\end{aligned}$$
Đẳng thức xảy ra $\Leftrightarrow ABCD$ là tứ diện đều.

**Nhận xét.**
1) Có 135 bạn giải bài này, đa số giải đúng. Có một số bạn sau khi đi đến bất đẳng thức $8R^2 \le 9R'^2$ đã dùng biến đổi $8R^2 \le 9R'^2 \Leftrightarrow \sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4}$ cũng cho kết quả tốt. Một số bạn giải quá dài. Một vài bạn không xét hoặc xét không đúng trường hợp xảy ra đẳng thức.
2) Hoan nghênh hai bạn học sinh PTCS: Vũ Ngọc Hưng, Phạm Đức Hiệp (8T, Chu Văn An, Hải Phòng) đã cho lời giải đúng.
3) Bài toán này dễ vì giả thiết tứ diện gần đều là quá mạnh. Các bạn hãy tìm cách mở rộng kết quả trên cho tứ diện bất kì. Chẳng hạn ta có thể mở rộng như sau:

> *Cho tứ diện $ABCD$. $R, r$ theo thứ tự là bán kính cầu ngoại tiếp và nội tiếp tứ diện. $V$ là thể tích của nó. Chứng minh rằng:*
> $$V^2 \le \frac{1}{8}\left(\frac{r}{R}\right)^2 AB \cdot AC \cdot AD \cdot BC \cdot CD \cdot BD.$$

*Nguyễn Minh Hà*

## Bài L1/245

**Đề bài.** Một cầu thủ ghi bàn thắng bằng một quả phạt đền $11\text{ m}$. Bóng bay sát xà ngang vào gôn. Xà ngang cao $h = 2{,}5\text{ m}$, khối lượng quả bóng $m = 0{,}5\text{ kg}$. Bỏ qua sức cản của không khí. Hỏi phải truyền cho quả bóng một năng lượng cần thiết bằng bao nhiêu? Lấy $g = 10\text{ m/s}^2$.

**Lời giải.** Gọi $\alpha$ là góc bắn ("góc đá"). Từ phương trình chuyển động của bóng:
$$x = v_0 \cos\alpha \cdot t,\qquad y = v_0 \sin\alpha \cdot t - \frac{gt^2}{2}$$
và biết khi $x = L = 11\text{ m}$ thì $y = h = 2{,}5\text{ m}$, suy ra:
$$v_0^2 = \frac{gL^2(1 + \operatorname{tg}^2\alpha)}{2(L\operatorname{tg}\alpha - h)}$$
và năng lượng truyền cho bóng $W_{\text{đ}} = \frac{mv_0^2}{2}$. Muốn cho $W_{\text{đ}}$ đạt $\min$ thì phải có $v_0^2$ đạt $\min$ hay $t = \frac{1 + \operatorname{tg}^2\alpha}{L\operatorname{tg}\alpha - h}$ đạt $\min$, rút ra phương trình:
$$\operatorname{tg}^2\alpha - 11t\operatorname{tg}\alpha + 2{,}5t + 1 = 0.$$
Với điều kiện $\Delta \ge 0$, tìm được:
$$t \ge \frac{\sqrt{509} + 5}{121} \quad \text{hay} \quad t_{\min} = \frac{\sqrt{509} + 5}{121}$$
và từ đó tìm được $W_{\min} \approx 34\text{ J}$.

**Nhận xét.** *Các em có lời giải đầy đủ và gọn:* Thi Trần Anh Tuấn (Trà Vinh), Đặng Trần Trí (Tp Hồ Chí Minh), Nguyễn Văn Đồng (Quảng Bình), Nguyễn Thái Hà, Phạm Mạnh Hùng (Yên Bái), Trần Anh Tuấn (Đà Nẵng), Phạm Doanh Tuyên, Hoàng Minh Tuấn, Trần Thanh Thọ, Nguyễn Khắc Chiến (Vĩnh Phúc), Nguyễn Thị Hương Loan (Hưng Yên), Lê Thanh Bình (Ninh Bình), Phùng Đức Tuấn (Hải Dương), Lưu Văn Mạnh, Đỗ Văn Bảo (Thanh Hóa), Nguyễn Hữu Quân, Nguyễn Trung Dũng (Nam Định), Trần Nam Dũng (Nghệ An), Võ Như Phương (Quảng Trị).

*Mai Anh*

## Bài L2/245

**Đề bài.** Cho mạch điện xoay chiều như hình vẽ. Hãy tìm công thức liên hệ giữa $R_1, R_2, L, C$ sao cho hai vôn kế $V_1$ và $V_2$ chỉ cùng một giá trị.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-03-l2-245.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều bài L2/245">
  <figcaption>Hình bài L2/245</figcaption>
</figure>

**Hướng dẫn.** Có thể giải bài toán bằng phương pháp giản đồ véctơ (đại đa số các em đều làm theo cách này) và bằng phương pháp áp dụng định luật Ôm. Dưới đây là cách giải bằng phương pháp tính toán theo định luật Ôm.

Xét nhánh $AMB$:
$$I_1 = \frac{U}{\sqrt{R_1^2 + Z_L^2}},\qquad \operatorname{tg}\varphi_1 = \frac{Z_L}{R_1},$$
suy ra:
$$U_{R_1} = \frac{U R_1}{\sqrt{R_1^2 + Z_L^2}},\qquad \cos\varphi_1 = \frac{R_1}{\sqrt{R_1^2 + Z_L^2}},\qquad \sin\varphi_1 = \frac{Z_L}{\sqrt{R_1^2 + Z_L^2}}.$$

Xét nhánh $ANB$:
$$I_2 = \frac{U}{\sqrt{R_2^2 + Z_C^2}},\qquad \operatorname{tg}\varphi_2 = -\frac{Z_C}{R_2},$$
suy ra:
$$U_{R_2} = \frac{U R_2}{\sqrt{R_2^2 + Z_C^2}},\qquad \cos\varphi_2 = \frac{R_2}{\sqrt{R_2^2 + Z_C^2}},\qquad \sin\varphi_2 = \frac{-Z_C}{\sqrt{R_2^2 + Z_C^2}}.$$

Từ đó $\vec{U}_{MN} = \vec{U}_{R_1} - \vec{U}_{R_2}$, hay:
$$U_{MN}^2 = U_{R_1}^2 + U_{R_2}^2 - 2 U_{R_1} U_{R_2} \cos(\varphi_2 - \varphi_1).$$
Thay các giá trị trên vào:
$$U_{MN}^2 = U^2 \left[\left(\frac{R_1}{\sqrt{R_1^2 + Z_L^2}}\right)^2 + \left(\frac{R_2}{\sqrt{R_2^2 + Z_C^2}}\right)^2 - 2\frac{R_1 R_2 (R_1 R_2 - Z_L Z_C)}{(R_1^2 + Z_L^2)(R_2^2 + Z_C^2)}\right].$$
Theo đề bài $U_{MN} = U$, rút ra công thức cần tìm:
$$L = R_1 R_2 C.$$

**Nhận xét.** *Có 3 em đã giải bằng cả hai cách:* Nguyễn Ngọc Tuấn (Phú Thọ), Nguyễn Nam Hải (Thái Bình), Chu Mạnh Hoàng (Nghệ An).

*Mai Anh*
