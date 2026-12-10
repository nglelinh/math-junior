---
layout: thtt_article
title: "Giải các bài toán kì trước (T1/199 – T10/199, L1/199 – L2/199)"
slug: "02-giai-bai-ki-truoc-199"
section: "Giải bài kì trước"
issue: 203
month: 5
year: 1994
magazine_pages: "3–8"
lang: vi
permalink: /thtt/203/02-giai-bai-ki-truoc-199/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/photos/giai-bai-ki-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kì trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kì trước (THTT Số 203, tr. 3)</figcaption>
</figure>

## Bài T1/199

**Đề bài.** Tìm các chữ số $a, b, c, d$ sao cho với mọi số tự nhiên $n$ ta có:

$$\underbrace{\overline{aa\ldots a}}_{n\text{ số }a}\,\underbrace{\overline{bb\ldots b}}_{n\text{ số }b}\,\underbrace{\overline{cc\ldots c}}_{n\text{ số }c} + 1 = \bigl(\underbrace{\overline{dd\ldots d}}_{n\text{ số }d} + 1\bigr)^3.$$

**Lời giải.**

*Cách 1.* Kí hiệu $P_n = \underbrace{\overline{11\ldots 1}}_{n\text{ số }1} = \dfrac{10^n - 1}{9}$ thì $10^n = 9P_n + 1$.

Ta có:

$$\begin{aligned}
\underbrace{\overline{aa\ldots a}}_{n\text{ số }a}\,\underbrace{\overline{bb\ldots b}}_{n\text{ số }b}\,\underbrace{\overline{cc\ldots c}}_{n\text{ số }c} + 1
&= aP_n \cdot 10^{2n} + bP_n \cdot 10^n + cP_n + 1 \\
&= 81aP_n^3 + (18a + 9b)P_n^2 + (a + b + c)P_n + 1. \qquad (1)
\end{aligned}$$

Mặt khác:

$$\bigl(\underbrace{\overline{dd\ldots d}}_{n\text{ số }d} + 1\bigr)^3 = (dP_n + 1)^3 = d^3 P_n^3 + 3d^2 P_n^2 + 3dP_n + 1. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra:

$$81aP_n^3 + (18a + 9b)P_n^2 + (a + b + c)P_n = d^3 P_n^3 + 3d^2 P_n^2 + 3dP_n$$

thỏa mãn với vô số giá trị của $P_n$, nên:

$$\begin{cases}
d^3 = 81a, \\
3d^2 = 18a + 9b, \\
a + b + c = 3d.
\end{cases}$$

Từ đó $d^3 \vdots 81 \iff d \vdots 9 \implies d = 9$.

Thay vào hệ trên ta có $a = 9,\; b = 9,\; c = 9$. Tóm lại $a = b = c = d = 9$.

*Cách 2 (Nguyễn Phú Bình, 9A, PTCS Bế Văn Đàn, Hà Nội).*

Vì đẳng thức đúng với mọi $n \in \mathbb{N}$ nên đúng với $n = 2$, tức là:

$$\overline{aabbcc} + 1 = (\overline{dd} + 1)^3. \qquad (*)$$

Nếu $d \le 4$ thì $(\overline{dd} + 1)^3 \le 45^3 = 91125 < \overline{aabbcc} + 1$. Do đó $d > 4$. Dùng phép thử $d = 5; 6; 7; 8; 9$ ta thấy chỉ có $d = 9$ thỏa mãn $(*)$ (khi đó $a = b = c = d = 9$).

Ta dễ dàng chứng minh với $a = b = c = d = 9$ bài toán được thỏa mãn vì:

$$\underbrace{\overline{aa\ldots a}}_{n\text{ số }a}\,\underbrace{\overline{bb\ldots b}}_{n\text{ số }b}\,\underbrace{\overline{cc\ldots c}}_{n\text{ số }c} + 1 = \underbrace{\overline{99\ldots 9}}_{3n\text{ số }9} + 1 = 1\underbrace{0\ldots 0}_{3n\text{ số }0} = 10^{3n} = \bigl(\underbrace{\overline{9\ldots 9}}_{n\text{ số }9} + 1\bigr)^3 = \bigl(\underbrace{\overline{dd\ldots d}}_{n\text{ số }d} + 1\bigr)^3.$$

**Nhận xét:** Nhiều bạn do không nhận xét tốt nên thử quá nhiều trường hợp. Các bạn có lời giải tốt là *Trần Phạm Nguyên* (9T, NK Hải Hưng), *Vương Vũ Thắng* (9A₁, Giảng Võ II, Hà Nội), *Đào Lê Dung* (9, NK Vũ Thư, Thái Bình), *Trần Thanh Quang* (9CT, Quốc học Huế), *Lê Thanh An* (7A, Chuyên Phúc Yên, Mê Linh, Vĩnh Phú),...

*Lê Thống Nhất*

## Bài T2/199

**Đề bài.** Cho các đa thức $P(x)$ và $Q(x)$ thỏa mãn:

$$P(x) = Q(x) + Q(1 - x) \quad \forall x \in \mathbb{R}.$$

Biết rằng các hệ số của $P(x)$ là những số nguyên không âm và $P(0) = 0$. Tính $P(P(3))$.

**Lời giải (của đa số các bạn).** Từ giả thiết ta có:

$$\begin{aligned}
P(0) &= Q(0) + Q(1) = 0 \quad \text{với } x = 0, \qquad (1) \\
P(1) &= Q(1) + Q(0) \quad \text{với } x = 1. \qquad (2)
\end{aligned}$$

Từ $(1)$ và $(2)$ suy ra $P(1) = 0$.

Giả sử $P(x) = a_0 x^n + a_1 x^{n-1} + \ldots + a_{n-1} x + a_n$, trong đó $a_0, a_1, \ldots, a_n$ là những số nguyên không âm, ta có:

$$P(1) = a_0 + a_1 + \ldots + a_{n-1} + a_n = 0.$$

Suy ra $a_0 = a_1 = \ldots = a_{n-1} = a_n = 0$. Nghĩa là $P(x) = 0$ với mọi $x \in \mathbb{R}$. Vậy $P(3) = 0$. Suy ra $P(P(3)) = 0$.

**Nhận xét:** Tất cả các bạn đều có lời giải đúng. Các bạn sau đây có lời giải tốt: *Nguyễn Kiên Cường* (9M, Marie Curie, Hà Nội); *Lê Hải Long* (9T, Lam Sơn); *Lê Thế Tân* (9CT, NK Thiệu Yên); *Trần Thanh Sơn* (9E, Bỉm Sơn, Thanh Hóa); *Vương Mai Phương* (8 Toán, NK, Hải Hưng); *Đỗ Đăng Tạo* (9B, Chuyên V–T, Ứng Hòa, Hà Tây); *Lê Tôn Phát* (8T chuyên Lê Khiết); *Lê Quang Nấm* (8T chuyên, Đức Phổ, Quảng Ngãi); *Phạm Thái Hà* (9T, Đông Hưng, Thái Bình); *Phan Minh Nguyệt* (9I, Đồng Mỹ, Đồng Hới, Quảng Bình); *Nguyễn Lê Lực* (8A, Đầm Dơi, Minh Hải); *Đàm Khánh Hòa* (9A, Lương Văn Chánh, Phú Yên).

*Tố Nguyên*

## Bài T3/199

**Đề bài.** Cho $\triangle ABC$. Xét điểm $M$ nằm trong tam giác. Nối $AM, BM, CM$ cắt các cạnh đối diện tại $A_1, B_1, C_1$. Tìm giá trị nhỏ nhất của biểu thức:

$$P = \sqrt{\frac{AM}{MA_1}} + \sqrt{\frac{BM}{MB_1}} + \sqrt{\frac{CM}{MC_1}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-02-t3.svg' | relative_url }}" alt="Hình Bài T3/199: Tam giác ABC với điểm M bên trong và các đoạn AA1, BB1, CC1">
  <figcaption>Hình Bài T3/199</figcaption>
</figure>

**Lời giải.** Vì diện tích các tam giác là không âm nên ta đặt:

$$S_{\triangle BMC} = x^2, \qquad S_{\triangle CMA} = y^2, \qquad S_{\triangle AMB} = z^2.$$

Ta có:

$$\frac{AA_1}{MA_1} = \frac{x^2 + y^2 + z^2}{x^2} \implies \frac{AM}{MA_1} = \frac{AA_1 - MA_1}{MA_1} = \frac{y^2 + z^2}{x^2}.$$

Tương tự:

$$\frac{BM}{MB_1} = \frac{z^2 + x^2}{y^2}, \qquad \frac{CM}{MC_1} = \frac{x^2 + y^2}{z^2}.$$

Do đó:

$$P = \frac{\sqrt{y^2 + z^2}}{x} + \frac{\sqrt{z^2 + x^2}}{y} + \frac{\sqrt{x^2 + y^2}}{z}.$$

Sử dụng bất đẳng thức $\sqrt{a^2 + b^2} \ge \dfrac{a + b}{\sqrt{2}}$ (tương đương $(a - b)^2 \ge 0$), ta được:

$$P \ge \frac{1}{\sqrt{2}}\left(\frac{y + z}{x} + \frac{z + x}{y} + \frac{x + y}{z}\right) = \frac{1}{\sqrt{2}}\left[\left(\frac{x}{y} + \frac{y}{x}\right) + \left(\frac{y}{z} + \frac{z}{y}\right) + \left(\frac{z}{x} + \frac{x}{z}\right)\right] \ge \frac{1}{\sqrt{2}} \cdot 6 = 3\sqrt{2}.$$

Khi $x = y = z$ ta có $P$ đạt giá trị nhỏ nhất và $P_{\min} = 3\sqrt{2}$. Lúc đó $M$ là trọng tâm của $\triangle ABC$.

**Nhận xét:** Đa số các bạn giải như trên. Nhiều bạn ghi kết quả là $3\sqrt[6]{8}$.

Các bạn giải tốt bài này: *Nguyễn Lê Lực* (cấp II Đầm Dơi, Minh Hải); *Nguyễn Đức Tường* (PT chuyên Gia Lai); *Lê Trần Thế Duy*, *Lương Lê Tú* (chuyên Lê Khiết); *Lê Quang Nấm* (Chuyên Đức Phổ, Quảng Ngãi); *Đàm Khánh Hòa*, *Võ Thị Lý* (Chuyên Lương Văn Chánh, Phú Yên); *Trần Thị Hiền Thanh* (CII Đồng Mỹ, Đồng Hới, Quảng Bình); *Viên Ngọc Quang* (PTCS Ba Đình, Thanh Hóa); *Trần Đức Quyền* (PTCS Trần Đăng Ninh, Nam Định, Nam Hà); *Đoàn Định Trung*, *Nguyễn Bá Hùng*, *Nguyễn Anh Tú*, *Nguyễn Hoàng Dương*, *Trần Bằng*, *Nguyễn Anh Hoàng*, *Nguyễn Long*, *Nguyễn Hồng Hà A*, *Trần Việt Bình*, *Nguyễn Cảnh Nam* (PTCS Đống Đa); *Mai Thanh Bình*, *Nguyễn Ngọc Tân* (Marie Curie, Hà Nội); *Đỗ Minh Cảnh* (CII thị trấn Nam Sách); *Lương Lê Quang* (PTNK Hải Hưng); *Phạm Thái Hà* (Đông Hưng, Thái Bình); *Đỗ Đăng Tạo* (Chuyên Ứng Hòa, Hà Tây); *Phạm Huy Giáp* (Năng khiếu Gia Lương, Hà Bắc); *Đinh Mai Hương*, *Lê Thanh An* (Chuyên Phúc Yên, Vĩnh Phú); *Nguyễn Thị Thanh* (PTCS Hồng Bàng, Hải Phòng).

*Vũ Kim Thủy*

## Bài T4/199

**Đề bài.** Ta nói số tự nhiên $n$ là số có tính chất $P$ nếu khi $n$ là ước của $a^n - 1$ với số nguyên dương $a$ nào đó thì $n^2$ cũng là ước của $a^n - 1$.

a) Chứng minh rằng mọi số nguyên tố đều có tính chất $P$.

b) Chỉ ra rằng tồn tại vô hạn hợp số $n$ có tính chất $P$.

**Lời giải (của nhiều bạn).**

a) Xét số nguyên tố $p$ tùy ý. Giả sử $a$ là số nguyên dương nào đó mà $a^p - 1 \vdots p$ $(1)$. Ta cần chứng minh $a^p - 1 \vdots p^2$.

Thật vậy, từ $(1)$ suy ra $a^p - a + a - 1 \vdots p \implies a - 1 \vdots p$ (do $a^p - a \vdots p$ theo định lí nhỏ Phécma), hay $a \equiv 1 \pmod{p}$. Suy ra:

$$a^k \equiv 1 \pmod{p} \quad \forall k \in \mathbb{N} \implies a^{p-1} + a^{p-2} + \ldots + a + 1 \equiv 0 \pmod{p}$$

$$\implies (a - 1)(a^{p-1} + a^{p-2} + \ldots + a + 1) \equiv 0 \pmod{p^2},$$

hay $a^p - 1 \vdots p^2$ (đpcm).

b) Xét hợp số $n = p_1 \cdot p_2$ $(*)$, với $p_1, p_2$ là hai số nguyên tố khác nhau tùy ý. Giả sử $a$ là số nguyên dương nào đó mà $a^n - 1 \vdots n$, hay $a^{p_1 p_2} - 1 \vdots p_1 p_2$. Khi đó:

$$(a^{p_2})^{p_1} - 1 \vdots p_1 \quad (2) \qquad \text{và} \qquad (a^{p_1})^{p_2} - 1 \vdots p_2. \quad (3)$$

Theo kết quả của phần a), từ $(2)$ và $(3)$ suy ra:

$$(a^{p_2})^{p_1} - 1 \vdots p_1^2 \quad (4) \qquad \text{và} \qquad (a^{p_1})^{p_2} - 1 \vdots p_2^2. \quad (5)$$

Mà $p_1^2$ và $p_2^2$ nguyên tố cùng nhau nên từ $(4)$ và $(5)$ ta được $a^{p_1 p_2} - 1 \vdots p_1^2 \cdot p_2^2$, hay $a^n - 1 \vdots n^2$. Điều này chứng tỏ $n$ có tính chất $P$. Dễ thấy có vô hạn hợp số dạng $(*)$. Vậy có vô hạn hợp số có tính chất $P$ (đpcm).

**Nhận xét:**
1. Có rất nhiều bạn gửi lời giải cho bài toán. Một số bạn do không biết vận dụng kết quả của phần a) nên giải phần b) không ngắn gọn. Nhiều bạn khác, do không hiểu đúng định nghĩa «số có tính chất $P$» nên giải sai phần b).
2. Các bạn có lời giải tốt: *Nguyễn Bá Hùng*, *Trần Minh Anh*, *Trần Thanh Hải*, *Nguyễn Anh Tú*, *Nguyễn Hoàng Dương* (PTCS Trưng Vương); *Nguyễn Phú Quảng*, *Phạm Lê Hùng* (PTCS Trưng Nhị); *Nguyễn Phú Bình* (PTCS Bế Văn Đàn); *Đỗ Hồ Nga* (PTCS Đống Đa); *Mai Thanh Bình* (7M, PTDL Marie Curie, Hà Nội); *Trần Nguyên Ngọc* (9K, Lê Lợi, Hà Tây); *Trịnh Hồng Mai* (PTCS Chuyên, Thái Bình); *Võ Song Hà* (9 NKTN Đông Hà, Quảng Trị); *Nguyễn Huy Hoàng* (Trường chuyên Vĩnh Lạc, Vĩnh Phú); *Nguyễn Trọng Hậu*, *Phạm Đình Chính*, *Tô Đông Vũ* (CT ĐHTH Hà Nội); *Đinh Trung Hằng*, *Nguyễn Tuấn Hải*, *Nguyễn Thái Hà* (PTDL Marie Curie, Hà Nội); *Trịnh Thế Huynh*, *Trương Thương Hoàng* (PTTH Lê Hồng Phong, Nam Hà); *Lê Minh Hiếu*, *Lê Trọng Giang*, *Nguyễn Duy Hùng*, *Hoàng Ngọc Tâm* (PTTH Lam Sơn, Thanh Hóa); *Phùng Sơn Lâm* (PTTH Phan Bội Châu, Nghệ An); *Nguyễn Thanh Hải* (PTTH Đào Duy Từ, Quảng Bình); *Đào Thị Thiên Hương*, *Hồ Văn Thảo*, *Hồ Sĩ Thái* (PTTH Đông Hà, Quảng Trị); *Võ Việt Hùng* (PTTH Hoàng Hoa Thám, Đà Nẵng); *Lê Anh Vũ* (Quốc học Huế) và *Nguyễn Công Tuấn* (PTTH Trưng Vương, Quy Nhơn).

*Nguyễn Khắc Minh*

## Bài T5/199

**Đề bài.** Với các số thực dương $x_0, y_0, \alpha, \beta$ ta xét hai dãy số $\{x_n\}_{n \ge 0}$ và $\{y_n\}_{n \ge 0}$ được xác định như sau:

$$\begin{cases}
x_{n+1} = \alpha y_n + \beta / x_n, \\
y_{n+1} = \alpha x_n + \beta / y_n,
\end{cases} \quad \forall n = 0, 1, 2, \ldots \qquad (1)$$

Tìm điều kiện cần và đủ đối với $\alpha, \beta$ để ta có $x_n \to +\infty$ và $y_n \to +\infty$ khi $n \to +\infty$ với mọi $x_0, y_0 > 0$.

**Lời giải (của đa số các bạn).** Giả sử $x_n \to +\infty,\; y_n \to +\infty$.

Xét $0 < \alpha < 1$. Đặt $x_0 / y_0 = c$. Từ giả thiết $(1)$ ta suy ra:

$$\frac{x_{n+1}}{y_{n+1}} = \frac{y_n}{x_n} \qquad (*)$$

và $\dfrac{x_{2n}}{y_{2n}} = c;\; \dfrac{x_{2n+1}}{y_{2n+1}} = \dfrac{1}{c}$.

Do vậy:

$$\begin{aligned}
x_{2n+1} &= \alpha y_{2n} + \frac{\beta}{x_{2n}} = \frac{\alpha}{c} x_{2n} + \frac{\beta}{x_{2n}} \\
&= \frac{\alpha}{c}\bigl(\alpha c x_{2n-1} + \beta / x_{2n-1}\bigr) + \frac{\beta}{\alpha c x_{2n-1} + \beta / x_{2n-1}} \\
&= \alpha^2 x_{2n-1} + A_{2n-1}, \qquad (2)
\end{aligned}$$

trong đó $A_{2n-1} \to 0$ khi $n \to \infty$ (do $x_n \to \infty$).

Từ $(2)$, với $n$ đủ lớn thì $x_{2n+1} < x_{2n-1}$ (do $0 < \alpha < 1$), điều này mâu thuẫn với giả thiết dãy $x_n \to +\infty$ khi $n \to \infty$.

Vậy $\alpha \ge 1$. Từ $(1)$ ta có:

$$x_{n+1}^2 + y_{n+1}^2 > \alpha^2 (x_n^2 + y_n^2) + 2\alpha\beta. \qquad (**)$$

$(*)$ và $(**)$ suy ra $x_n \to +\infty,\; y_n \to +\infty$ với mọi điều kiện ban đầu $x_0, y_0 > 0$.

*Kết luận:* $\alpha \ge 1,\; \beta > 0$ tùy ý.

**Nhận xét:** Các bạn gửi lời giải về tòa soạn đều có lời giải đúng.

*Nguyễn Văn Mậu*

## Bài T6/199

**Đề bài.** Cho số nguyên dương lẻ $k$ và số nguyên dương $n$ thỏa mãn $k < n$. Giả sử có bộ số có thứ tự $(x_1, x_2, \ldots, x_n)$ với $x_i \in \{-1; +1\}\;\forall i = \overline{1, n}$. Cho phép thực hiện phép toán sau: lấy $k$ số, nằm ở $k$ vị trí khác nhau, của bộ số $(x_1, x_2, \ldots, x_n)$ rồi thay mỗi số bởi số đối của nó.

Cho hai bộ số có thứ tự:

$$A = (a_1, a_2, \ldots, a_n) \text{ với } a_i \in \{-1; +1\}\;\forall i = \overline{1, n},$$

$$B = (b_1, b_2, \ldots, b_n) \text{ với } b_i \in \{-1; +1\}\;\forall i = \overline{1, n}.$$

Chứng minh rằng nhờ việc thực hiện liên tiếp một số hữu hạn lần phép thay số nói trên đối với bộ số $A$ ta có thể nhận được bộ số $B$.

**Lời giải (của Phùng Sơn Lâm, PTTH Phan Bội Châu, Nghệ An; Võ Quốc Hùng và Phạm Công Thiện, trường Chuyên Lê Khiết, Quảng Ngãi).** Trước hết, ta chứng minh:

*Nhận xét:* Nhờ việc thực hiện liên tiếp phép toán của đề bài ta có thể đổi một số $a_i$ bất kì của $A$ thành số đối của nó, còn $(n - 1)$ số còn lại của $A$ vẫn giữ nguyên giá trị của mình.

Thật vậy, xét $a_i$ bất kì thuộc $A$. Lấy $k$ số nào đó trong số $(n - 1)$ số còn lại của $A$, giả sử là $a_{i_1}, a_{i_2}, \ldots, a_{i_k}$.

Thực hiện phép toán đã cho lần lượt cho $k$ nhóm $k$ số:

$$(a_i, a_{i_2}, \ldots, a_{i_k});\quad (a_i, a_{i_1}, a_{i_3}, \ldots, a_{i_{k-1}}, a_{i_k});\quad \ldots;\quad (a_i, a_{i_1}, a_{i_2}, \ldots, a_{i_{k-1}})$$

(ở nhóm thứ $t$ không có mặt số $a_{i_t}$, $t = 1, 2, \ldots, k$). Sau lần thực hiện thứ $k$ thì số $a_i$ bị đổi dấu $k$ lần, còn mỗi số $a_{i_j}$ ($j = 1, 2, \ldots, k$) bị đổi dấu $k - 1$ lần. Vì $k$ lẻ nên sau lần thực hiện thứ $k$ thì $a_i$ bị đổi thành $-a_i$, còn $k$ số $a_{i_1}, a_{i_2}, \ldots, a_{i_k}$ vẫn giữ nguyên giá trị của mình. Hiển nhiên $n - k - 1$ số còn lại (ngoài $a_i, a_{i_1}, \ldots, a_{i_k}$) của $A$ cũng giữ nguyên giá trị của mình (do không bị phép toán tác động tới). Nhận xét được chứng minh.

Vì $a_i, b_i \in \{-1; +1\}\;\forall i = \overline{1, n}$ nên với mỗi $i = 1, 2, \ldots, n$ các số $a_i, b_i$ hoặc như nhau hoặc chỉ khác nhau về dấu. Do đó, từ nhận xét trên dễ dàng có được điều đề bài yêu cầu chứng minh.

**Nhận xét:** Trong số các bạn gửi lời giải cho bài toán, chỉ có một bạn cho lời giải sai. Nhiều bạn cho lời giải không ngắn gọn. Ngoài các bạn đã nêu tên ở trên, các bạn sau cũng có lời giải tốt: *Đỗ Hồ Nga* (PTCS Đống Đa, Hà Nội), *Nguyễn Phú Bình* (PTCS Bế Văn Đàn, Hà Nội); *Nguyễn Thái Hà* (PTDL Marie Curie, Hà Nội); *Nhữ Quí Thơ*, *Nguyễn Duy Hùng*, *Phạm Minh Tuấn* (PTTH Lam Sơn, Thanh Hóa); *Đoàn Trần Trung* (PTTH Phan Bội Châu, Nghệ An); *Nguyễn Thanh Hải* (PTTH Đào Duy Từ, Quảng Bình) và *Lê Anh Vũ* (Quốc học Huế).

*Nguyễn Khắc Minh*

## Bài T7/199

**Đề bài.** Cho $a, b, c$ là độ dài $3$ cạnh của một tam giác. Xét các số $x, y, z$ thỏa mãn $x + y + z = \dfrac{\pi}{2}$. Tìm giá trị lớn nhất của biểu thức:

$$F(x, y, z) = \frac{\sin x}{a} + \frac{\sin y}{b} + \frac{\sin z}{c}.$$

**Lời giải (của đa số các bạn).** Đặt $x = \dfrac{\pi}{2} - \alpha,\; y = \dfrac{\pi}{2} - \beta,\; z = \dfrac{\pi}{2} - \gamma$ thì $\alpha + \beta + \gamma = \pi$ và $\sin x = \cos\alpha,\; \sin y = \cos\beta,\; \sin z = \cos\gamma$.

Sử dụng đồng nhất thức:

$$2(bc\cos\alpha + ca\cos\beta + ab\cos\gamma) = a^2 + b^2 + c^2 - (a\sin\beta - b\sin\alpha)^2 - (b\cos\alpha + a\cos\beta - c)^2$$

sẽ có:

$$F(x, y, z) = \frac{1}{abc}(bc\cos\alpha + ca\cos\beta + ab\cos\gamma) = \frac{1}{2abc}\bigl[(a^2 + b^2 + c^2) - (a\sin\beta - b\sin\alpha)^2 - (b\cos\alpha + a\cos\beta - c)^2\bigr] \le \frac{a^2 + b^2 + c^2}{2abc}.$$

Dấu đẳng thức xảy ra khi:

$$\begin{cases}
a\sin\beta - b\sin\alpha = 0, \\
b\cos\alpha + a\cos\beta - c = 0
\end{cases} \iff \begin{cases}
\cos\alpha = \dfrac{b^2 + c^2 - a^2}{2bc}, \\
\cos\beta = \dfrac{a^2 + c^2 - b^2}{2ac}, \\
\cos\gamma = \dfrac{a^2 + b^2 - c^2}{2ab}
\end{cases} \iff \begin{cases}
\cos\alpha = \cos A, \\
\cos\beta = \cos B, \\
\cos\gamma = \cos C.
\end{cases}$$

Vậy $\max F(x, y, z) = \dfrac{a^2 + b^2 + c^2}{2abc}$, đạt được chẳng hạn khi $x = \dfrac{\pi}{2} - A,\; y = \dfrac{\pi}{2} - B,\; z = \dfrac{\pi}{2} - C$.

**Nhận xét:** Hầu hết các lời giải gửi đến đều đúng, chỉ có một số ít ước lượng bất đẳng thức không chặt, vì vậy cho kết quả sai. Ngoài cách giải trên, một số bạn còn cho cách giải hình học dựa trên biến đổi véctơ.

*Nguyễn Văn Mậu*

## Bài T8/199

**Đề bài.** Giả sử $H, A_0, B_0, C_0$ lần lượt là trực tâm, trung điểm của các đoạn $BC, CA, AB$ của tam giác không cân $ABC$. Các đường thẳng lần lượt qua $A, B, C$ và vuông góc với $HA_0, HB_0, HC_0$ cắt các đường thẳng $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Chứng minh rằng $A_1, B_1, C_1$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-02-t8.svg' | relative_url }}" alt="Hình Bài T8/199: Tam giác ABC với trực tâm H, trung điểm A0, chân đường cao A2 và điểm A1">
  <figcaption>Hình Bài T8/199</figcaption>
</figure>

**Lời giải (dựa theo Nguyễn Thái Hà, 10M, PTDL Marie Curie, Hà Nội).** Gọi $A_2, B_2, C_2$ lần lượt là chân đường cao hạ từ các đỉnh $A, B, C$. Do $\triangle ABC$ không cân nên $A_2 \ne A_0$. Qua $H$ kẻ tia $Hx$ song song với $BC$, ta có chùm $H(xA_0BC)$ là chùm điều hòa. Ảnh của chùm $H(xA_0BC)$ trong phép quay $(H;\; 90^\circ)$ là một chùm với các tia tương ứng song song với các tia của chùm $A(A_2A_1CB)$. Suy ra chùm này cũng điều hòa và ta có:

$$\frac{\overline{A_1B}}{\overline{A_1C}} = -\frac{\overline{A_2B}}{\overline{A_2C}}.$$

Một cách tương tự ta cũng có:

$$\frac{\overline{B_1C}}{\overline{B_1A}} = -\frac{\overline{B_2C}}{\overline{B_2A}}, \qquad \frac{\overline{C_1A}}{\overline{C_1B}} = -\frac{\overline{C_2A}}{\overline{C_2B}}.$$

Hơn nữa $AA_2, BB_2, CC_2$ đồng quy tại $H$ nên ta có:

$$\frac{\overline{A_1B}}{\overline{A_1C}} \cdot \frac{\overline{B_1C}}{\overline{B_1A}} \cdot \frac{\overline{C_1A}}{\overline{C_1B}} = -\frac{\overline{A_2B}}{\overline{A_2C}} \cdot \frac{\overline{B_2C}}{\overline{B_2A}} \cdot \frac{\overline{C_2A}}{\overline{C_2B}} = 1.$$

Áp dụng định lí Menelauyt ta có đpcm.

**Nhận xét:** Có 42 bạn giải bài này. Trừ một số bạn không xét hướng mà đã kết luận $A_1, B_1, C_1$ thẳng hàng, còn lại các bạn đều giải đúng. Các bạn sau đây có lời giải tốt: *Nguyễn Thái Hà* (10M PTNK Marie Curie Hà Nội), *Nguyễn Tuấn Hải* (11M Marie Curie Hà Nội), *Phạm Công Thiện* (10T Trường chuyên Lê Khiết Quảng Ngãi), *Phạm Lê Hùng* (9A, Trưng Nhị Hà Nội), *Phạm Quốc Thái* (10A, PTTH Lê Hồng Phong, Nam Hà).

*Đặng Viễn*

## Bài T9/199

**Đề bài.** Cho tam giác $ABC$ có số đo các cạnh là $a_1, a_2, a_3$ và diện tích là $S$. Chứng minh rằng:

$$\frac{p_1}{p_2 + p_3} a_1^2 + \frac{p_2}{p_1 + p_3} a_2^2 + \frac{p_3}{p_1 + p_2} a_3^2 \ge 2S\sqrt{3}$$

với $p_1, p_2, p_3$ là $3$ số dương bất kì.

**Lời giải.** Áp dụng bất đẳng thức Bunhiacôpski ta có:

$$\left[\frac{a_1^2}{p_2 + p_3} + \frac{a_2^2}{p_1 + p_3} + \frac{a_3^2}{p_1 + p_2}\right] \times \bigl[(p_2 + p_3) + (p_1 + p_3) + (p_1 + p_2)\bigr] \ge (a_1 + a_2 + a_3)^2$$

$$\iff 2\left(\frac{a_1^2}{p_2 + p_3} + \frac{a_2^2}{p_1 + p_3} + \frac{a_3^2}{p_1 + p_2}\right)(p_1 + p_2 + p_3) \ge (a_1 + a_2 + a_3)^2$$

$$\iff \frac{p_1}{p_2 + p_3} a_1^2 + \frac{p_2}{p_1 + p_3} a_2^2 + \frac{p_3}{p_1 + p_2} a_3^2 \ge \frac{1}{2}\bigl[(a_1 + a_2 + a_3)^2 - 2(a_1^2 + a_2^2 + a_3^2)\bigr].$$

Ta chỉ cần chứng minh:

$$\frac{1}{2}\bigl[(a_1 + a_2 + a_3)^2 - 2(a_1^2 + a_2^2 + a_3^2)\bigr] \ge 2S\sqrt{3}$$

hay:

$$(a_1 + a_2 + a_3)^2 - 2(a_1^2 + a_2^2 + a_3^2) \ge 4S\sqrt{3}. \qquad (*)$$

Thật vậy:

$$\begin{aligned}
(*) &\iff a_1^2 - (a_2 - a_3)^2 + a_2^2 - (a_1 - a_3)^2 + a_3^2 - (a_1 - a_2)^2 \ge 4S\sqrt{3} \\
&\iff (a_1 - a_2 + a_3)(a_1 + a_2 - a_3) + (a_1 + a_2 - a_3)(a_2 - a_1 + a_3) + (a_3 + a_1 - a_2)(a_3 - a_1 + a_2) \ge 4\sqrt{3}\,S. \qquad (**)
\end{aligned}$$

Đặt $p = \dfrac{a_1 + a_2 + a_3}{2}$, $p - a_1 = x$, $p - a_2 = y$, $p - a_3 = z$ thì:

$$\begin{aligned}
(**) &\iff 4(xy + yz + zx) \ge 4\sqrt{3}\,\sqrt{(x + y + z)xyz} \\
&\iff (xy)^2 + (yz)^2 + (zx)^2 + 2(xy^2 z + x^2 yz + xyz^2) \ge 3(xy^2 z + xyz^2 + x^2 yz) \\
&\iff (xy - yz)^2 + (yz - xz)^2 + (xy - xz)^2 \ge 0,
\end{aligned}$$

hiển nhiên đúng. Đẳng thức xảy ra $\iff a_1 = a_2 = a_3$ và $p_1 = p_2 = p_3$.

**Nhận xét:** Nhiều bạn giải theo cách trên và có lời giải tốt: *Nguyễn Huy Toàn* (10A, ĐHTH Hà Nội), *Nhữ Quý Thơ* (10T, Lam Sơn, Thanh Hóa), *Phạm Minh Phương* (10A, ĐHSP Hà Nội I), *Nguyễn Thái Hà* (10M Marie Curie, Hà Nội), *Đinh Thị Thu Thủy* (11T, Lương Văn Tụy, Ninh Bình), *Phan Hoàng Việt* (11A, Quốc học Quy Nhơn, Bình Định), *Phạm Hồng Vân* (10T, Trần Phú, Hải Phòng)...

Để chứng minh $(*)$, các bạn *Phùng Sơn Lâm* (12T, Phan Bội Châu, Nghệ An), *Võ Việt Hùng* (12/10, Hoàng Hoa Thám, Đà Nẵng), *Nguyễn Hồng Tâm* (11CT, Hùng Vương, Vĩnh Phú), *Nguyễn Thanh Hải* (12T, Đào Duy Từ, Quảng Bình)... đã sử dụng lượng giác đưa về chứng minh bất đẳng thức trong tam giác $ABC$ là:

$$\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} \ge \sqrt{3}.$$

Một số bạn để áp dụng bất đẳng thức Trêbưsép đã coi $a_1, a_2, a_3$ là bình đẳng và $p_1, p_2, p_3$ là bình đẳng để giả sử $a_1 \ge a_2 \ge a_3$ và $p_1 \ge p_2 \ge p_3$. Các bạn nhớ cho khi $a_1 \ge a_2 \ge a_3$ thì $p_1, p_2, p_3$ đâu còn bình đẳng nữa!

*Lê Thống Nhất*

## Bài T10/199

**Đề bài.** Gọi $G$ là trọng tâm tứ diện $S.ABC$. $M$ là một điểm thuộc $\triangle ABC$. Các đường thẳng qua $M$ song song với $GA, GB, GC$ theo thứ tự cắt các mặt $(GBC), (GCA), (GAB)$ tại $A_1, B_1, C_1$. Chứng minh rằng $GM$ đi qua trọng tâm $\triangle A_1B_1C_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-02-t10.svg' | relative_url }}" alt="Hình Bài T10/199: Hình chóp G.ABC với điểm M và tam giác A1B1C1">
  <figcaption>Hình Bài T10/199</figcaption>
</figure>

**Lời giải.** Trước hết, $\triangle ABC$ là tập hợp điểm thuộc ít nhất một trong ba đoạn thẳng $AB, BC, CA$ nên đề bài cần được sửa lại là: $M$ thuộc miền tam giác $ABC$. Ta sẽ chứng minh bài toán tổng quát trong đó $G$ là một điểm bất kì không thuộc mp$(ABC)$.

Gọi $N$ là giao điểm của mp$(MA_1B_1)$ với $GC$. Do $MA_1 \parallel GA$ và $MB_1 \parallel GB$ $(1)$ nên $NB_1 \parallel MA_1$ và $NA_1 \parallel MB_1$, hay $MA_1NB_1$ là hình bình hành. Suy ra $MN, A_1B_1$ có trung điểm chung, gọi là điểm $I$ $(2)$.

Mặt khác, do $MC_1 \parallel GC$ nên $C_1 \in \text{mp}(MGC)$, suy ra $GC_1$ là giao tuyến của hai mặt phẳng $(MGC)$ và $(GAB)$. Từ trên, ta lại có $MN$ là giao tuyến của hai mặt phẳng $(MGC)$ và $(MA_1B_1)$. Hơn nữa, do $(1)$ nên $\text{mp}(GAB) \parallel \text{mp}(MA_1B_1)$, suy ra $MN \parallel GC_1$. Mà $MC_1 \parallel GN$ (gt) nên tứ giác $MC_1GN$ là hình bình hành, do đó $MG$ đi qua trung điểm $J$ của $C_1N$.

Kết hợp điều này với $(2)$, ta có giao điểm $O$ của $C_1I$ với $MJ$ là trọng tâm $\triangle MNC_1$, hay $\dfrac{OI}{OC_1} = \dfrac{1}{2}$, và $O$ là trọng tâm của $\triangle A_1B_1C_1$, đpcm.

**Nhận xét:** Có 34 bạn tham gia giải bài này, trong số đó có 4 bạn đề xuất và giải bài toán tổng quát như trên. Các bạn sau đây có lời giải tốt: *Nguyễn Tuấn Hải* (11M – Marie Curie, Hà Nội), *Đinh Thành Trung* (10A, ĐHTH Hà Nội), *Vũ Thành Long* (lớp 11CT trường PTNK Hải Hưng), *Lê Quốc Trinh* (10T – Lam Sơn, Thanh Hóa).

*Đặng Viễn*

## Bài L1/199

**Đề bài.** Một bình có thể tích $V$ được nối với một bơm hút khí (bơm tay). Dung tích tối đa mỗi lần bơm là $V_h = \dfrac{1}{20}V$. Hỏi phải bơm hút tối thiểu bao nhiêu lần để áp suất ở trong bình thấp hơn $5\text{ mmHg}$. Cho rằng áp suất ban đầu của bình là $760\text{ mmHg}$ và nhiệt độ không thay đổi trong quá trình bơm.

**Lời giải.** Giả sử sau mỗi lần bơm thể tích khí trong bình được giãn nở từ $V$ đến $V + V_h$. Vì nhiệt độ trong quá trình bơm không thay đổi nên đây là quá trình đẳng nhiệt $PV = \text{const}$.

Với lần bơm thứ nhất:

$$P_1(V + V_h) = PV \implies P_1 = \frac{PV}{V + V_h}.$$

Với lần bơm thứ hai:

$$P_2(V + V_h) = P_1 V \implies P_2 = \frac{PV^2}{(V + V_h)^2}.$$

Tương tự, với lần bơm thứ $n$:

$$P_n = \frac{PV^n}{(V + V_h)^n} = \frac{P}{(1 + 0{,}05)^n},$$

trong đó $P = 760\text{ mmHg}$, $n$ là số lần bơm, $P_n$ là áp suất ở trong bình sau khi bơm lần thứ $n$. Theo đề bài:

$$P_n < 5\text{ mmHg} \implies n > \frac{\lg 152}{\lg 1{,}05}.$$

Với $n$ là số nguyên, suy ra $n \ge 103$. Vậy phải bơm hút tối thiểu là $103$ lần.

**Nhận xét:** Có 15 em gửi bài giải, trong đó có 7 em có lời giải đúng. Các em có bài giải tốt: *Vũ Thị Bích Hà* (11C, PTTH Chuyên Thái Bình); *Phạm Thanh Giang* (9TL PTNK Hải Hưng); *Nguyễn Thu Thanh* (12L Lê Quý Đôn, Nha Trang); *Trần Văn Quang* (11L Lê Quý Đôn, Nha Trang, Khánh Hòa); *Trần Văn Ánh* (10I PTTH Đông Hà, Quảng Trị).

*Mai Oanh*

## Bài L2/199

**Đề bài.** Cho mạch điện như hình vẽ. Trong đó ampe kế (A) chỉ $0{,}1\text{ A}$, vôn kế (V) chỉ $12\text{ V}$. Nếu đổi chỗ vôn kế và ampe kế thì khi đó ampe kế chỉ $0{,}02\text{ A}$. Tính giá trị của điện trở $R$, biết $U_{AB}$ không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-02-l2.svg' | relative_url }}" alt="Hình Bài L2/199: Mạch điện gồm điện trở R mắc song song vôn kế V và nối tiếp ampe kế A">
  <figcaption>Hình Bài L2/199</figcaption>
</figure>

**Lời giải.** Gọi $R_V$ và $R_A$ là điện trở của vôn kế và ampe kế. Lúc đầu ta có:

$$\frac{R_{AC}}{R_{CB}} = \frac{U_{AC}}{U_{CB}} = \frac{RR_V / (R + R_V)}{R_A} \implies \frac{U_{AC}}{R_V} = \frac{RU_{AB}}{R_A R_V + R(R_A + R_V)}. \qquad (1)$$

Khi đổi chỗ (A) và (V) cho nhau ta lại có:

$$U'_{AC} = \frac{RR_A U_{AB}}{R_A R_V + R(R_A + R_V)}$$

với cường độ dòng điện qua ampe kế là:

$$I'_A = \frac{U'_{AC}}{R_A} = \frac{RU_{AB}}{R_A R_V + R(R_A + R_V)}. \qquad (2)$$

Kết hợp $(1)$ và $(2)$ ta có:

$$I'_A = \frac{U_{AC}}{R_V} \implies R_V = \frac{U_{AC}}{I'_A} = \frac{12}{0{,}02} = 600\,\Omega$$

và:

$$R = \frac{U_{AC}}{I_A - \dfrac{U_{AC}}{R_V}} = \frac{12}{0{,}1 - \dfrac{12}{600}} = 150\,\Omega.$$

**Nhận xét:** Có 65 em đã gửi bài giải, trong đó có 60 em đã có kết quả đúng; trong số đó đặc biệt hoan nghênh 23 em lớp 9 đã có đáp số đúng (có em đã gửi tới cả 2 cách giải của mình). Các em sau đây đã có bài giải gọn và tốt: *Lê Anh Minh* (9₁ trường Nguyễn Tri Phương, Huế); *Phạm Anh Dũng* (9LT, PTNK Hải Hưng); *Lê Quang Thành* (9 năng khiếu Đông Hà, Quảng Trị); *Nguyễn Quang Trường* (9CL Năng khiếu Vinh, Nghệ An); *Lê Hồng Nam* (9L Năng khiếu Thái Thụy, Thái Bình); *Trương Mạnh Cường* (9CT, Việt Trì, Vĩnh Phú); *Cao Tiến Bộ* (9L Năng khiếu Kim Sơn, Ninh Bình); *Trịnh Thu Huyền* (9T, PTTH Lam Sơn Thanh Hóa); *Nguyễn Quỳnh Nam* (10M, Marie Curie, Hà Nội); *Phạm Đức Đại*, *Nguyễn Đắc Đại* (9T, Năng khiếu Gia Lương, Hà Bắc); *La Quốc Khánh* (35B Phú An, Vĩnh Lợi, Thừa Thiên – Huế).

*MT*
