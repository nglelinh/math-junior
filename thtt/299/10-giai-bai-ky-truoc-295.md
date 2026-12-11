---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 295 và T1/293)"
slug: "10-giai-bai-ky-truoc-295"
section: "Giải bài kì trước"
author: "THTT"
issue: 299
month: "05"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/299/10-giai-bai-ky-truoc-295/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/293

*Tìm bảy số nguyên tố sao cho tích của chúng bằng tổng các lũy thừa bậc sáu của bảy số đó.*

**Lời giải.** Gọi bảy số nguyên tố là $p_1, p_2, \ldots, p_7$ ta có:
$$p_1 p_2 p_3 p_4 p_5 p_6 p_7 = p_1^6 + p_2^6 + p_3^6 + p_4^6 + p_5^6 + p_6^6 + p_7^6. \qquad (*)$$

Ta cần dùng *định lí Phec-ma nhỏ*: Nếu số nguyên $a$ không chia hết cho $7$ thì $a^6 \equiv 1 \pmod 7$. (Có thể chứng minh trực tiếp điều này thông qua việc biến đổi $a^3 = (7k + r)^3 = 7t \pm 1$ với mọi $r$ thỏa mãn $0 < r \le 6$, còn $t$ là số nguyên.)

Giả sử trong bảy số nguyên tố trên có $k$ số khác $7$ với $0 \le k \le 7$.
- Nếu $k = 0$, nghĩa là cả bảy số trên đều bằng $7$ thì ta có $7 \cdot 7 \cdot 7 \cdot 7 \cdot 7 \cdot 7 \cdot 7 = 7^6 + 7^6 + 7^6 + 7^6 + 7^6 + 7^6 + 7^6$ thỏa mãn $(*)$.
- Nếu $k = 7$, nghĩa là cả bảy số trên đều là số nguyên tố khác $7$ thì vế trái của $(*)$ không chia hết cho $7$, còn vế phải của $(*)$ chia hết cho $7$ theo định lí Phec-ma, điều này không xảy ra.
- Nếu $1 \le k \le 6$, nghĩa là có $7 - k \ge 1$ số $7$ nên vế trái của $(*)$ chia hết cho $7$ còn vế phải của $(*)$ chia cho $7$ dư $k \ge 1$ theo định lí Phec-ma, điều này không xảy ra.

Vậy chỉ xảy ra bảy số nguyên tố trong đề bài đều là $7$.

*Nhận xét.* Trừ một số ít bạn lập luận dài hoặc chưa chuẩn xác, hầu hết các bạn đều làm đúng. Một số bạn đã nêu bài toán tổng quát: Tìm $p$ số nguyên tố sao cho tích của chúng bằng tổng các lũy thừa bậc $p - 1$ của $p$ số đó với $p \ge 3$. *(Ghi nhận nhiều học sinh từ Phú Thọ, Vĩnh Phúc, Hòa Bình, Hà Nội, Hưng Yên, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Bình Định, Khánh Hòa, Tp. Hồ Chí Minh, Cần Thơ có lời giải tốt.)* — *VIỆT HẢI*

## Bài T2/295

*Giải phương trình*
$$x^2 - x - 1000\sqrt{1 + 8000x} = 1000 \qquad (1)$$

**Lời giải.** *(Của Phan Tuấn Anh, 8A, THCS Đức Giang, Yên Dũng, Bắc Giang).*

Đặt $\sqrt{1 + 8000x} + 1 = 2y$. Kết hợp với $(1)$ ta được hệ:
$$\begin{cases} x^2 - x = 2000y \\ y^2 - y = 2000x. \end{cases} \qquad (2)$$
Từ hệ $(2)$ suy ra:
$$(x - y)(x + y - 1 + 2000) = 0. \qquad (3)$$
Từ hệ $(2)$ cũng dễ thấy:
$$2001(x + y) = x^2 + y^2 > 0.$$
Từ đó suy ra $x + y + 1999 > 0$.

Vậy từ $(3)$ ta có $y = x$, thay vào $(1)$ được $x^2 - x = 2000x$. Từ đó ta có $2$ nghiệm $x_1 = 0$ và $x_2 = 2001$. Nhưng $x_1 = 0$ không phải là nghiệm của $(1)$.

Vậy phương trình $(1)$ có nghiệm duy nhất $x = 2001$.

*Nhận xét.* Rất nhiều bạn giải được bài này nhưng lời giải không được ngắn gọn. — *TỐ NGUYÊN*

## Bài T3/295

*Gọi $A$ và $B$ lần lượt là số nhỏ nhất và số lớn nhất trong $n$ số dương $x_1, x_2, \ldots, x_n$ ($n \ge 2$). Chứng minh rằng:*
$$A < \frac{(x_1 + x_2 + \ldots + x_n)^2}{x_1 + 2x_2 + \ldots + nx_n} < 2B.$$

**Lời giải.** *(Theo bạn Huỳnh Thị Thùy Lam, 8C1, THCS Phú Lâm, Tuy Hòa, Phú Yên).*

Đặt
$$\begin{aligned}
C &= x_1(x_1 + \ldots + x_n) + x_2(x_2 + \ldots + x_n) + \ldots + x_{n-1}(x_{n-1} + x_n) + x_n^2 \\
&= (x_1^2 + \ldots + x_n^2) + (x_1 x_2 + x_1 x_3 + \ldots + x_1 x_n + x_2 x_3 + \ldots + x_2 x_n + \ldots + x_{n-1} x_n)
\end{aligned}$$
thì
$$C < (x_1^2 + \ldots + x_n^2) + 2(x_1 x_2 + x_1 x_3 + \ldots + x_{n-1} x_n) = (x_1 + x_2 + \ldots + x_n)^2 < 2C. \qquad (1)$$

Vì $A$ là số nhỏ nhất trong các số $x_1, \ldots, x_n$ nên:
$$\begin{aligned}
A(x_1 + 2x_2 + \ldots + nx_n) &= A(x_1 + x_2 + \ldots + x_n) + A(x_2 + \ldots + x_n) + \ldots + A(x_{n-1} + x_n) + Ax_n \\
&\le x_1(x_1 + x_2 + \ldots + x_n) + x_2(x_2 + \ldots + x_n) + \ldots + x_{n-1}(x_{n-1} + x_n) + x_n^2 = C. \qquad (2)
\end{aligned}$$

Vì $B$ là số lớn nhất trong các số $x_1, \ldots, x_n$ nên:
$$\begin{aligned}
B(x_1 + 2x_2 + \ldots + nx_n) &= B(x_1 + \ldots + x_n) + B(x_2 + \ldots + x_n) + \ldots + B(x_{n-1} + x_n) + Bx_n \\
&\ge x_1(x_1 + \ldots + x_n) + x_2(x_2 + \ldots + x_n) + \ldots + x_{n-1}(x_{n-1} + x_n) + x_n^2 = C. \qquad (3)
\end{aligned}$$

Từ $(1), (2), (3)$ ta có:
$$A < \frac{(x_1 + x_2 + \ldots + x_n)^2}{x_1 + 2x_2 + \ldots + nx_n} < 2B \quad (\text{đpcm}).$$

*Nhận xét.* Một số bạn sử dụng phương pháp quy nạp toán học cho bài này nên lời giải còn dài. Tất cả các bài gửi về TS đều đúng và trình bày tương tự như cách giải trên. *(Tuyên dương các bạn có lời giải ngắn gọn từ Phú Thọ, Hải Phòng, Hà Nam, Nam Định, Thanh Hóa, Vĩnh Phúc.)* — *HỒ QUANG VINH*

## Bài T4/295

*Cho lục giác lồi $A_1A_2A_3A_4A_5A_6$ có các cạnh đối diện song song với nhau. Gọi $B_1, B_2, B_3$ lần lượt là giao điểm của từng cặp đường chéo $A_1A_4$ và $A_2A_5$, $A_2A_5$ và $A_3A_6$, $A_3A_6$ và $A_1A_4$. Gọi $C_1, C_2, C_3$ lần lượt là trung điểm của các đoạn thẳng $A_3A_6, A_1A_4, A_2A_5$. Chứng minh rằng các đường thẳng $B_1C_1, B_2C_2, B_3C_3$ đồng quy.*

**Lời giải.** Do $C_2, C_3$ lần lượt là trung điểm của $A_1A_4, A_2A_5$ và vì $A_1A_2 \parallel A_5A_4$ nên $C_2C_3 \parallel A_1A_2$ (h. 1). Suy ra:
$$\frac{B_1C_2}{B_1A_1} = \frac{B_1C_3}{B_1A_2}. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/t4-295-hinh-1.svg' | relative_url }}" alt="Hình 1 bài T4/295: Lục giác lồi có các cạnh đối diện song song">
  <figcaption>Hình 1 — Bài T4/295</figcaption>
</figure>

Từ $A_1A_2 \parallel A_4A_5$ suy ra:
$$\frac{A_1B_1}{A_1A_4} = \frac{B_1A_2}{A_2A_5}. \qquad (2)$$

Nhân theo vế của $(1)$ và $(2)$ ta được:
$$\frac{B_1C_3}{A_2A_5} = \frac{B_1C_2}{A_1A_4} \quad \text{hay} \quad \frac{B_1C_3}{B_1C_2} = \frac{A_2A_5}{A_1A_4}. \qquad (3)$$

Tương tự như trên ta có:
$$\frac{C_2B_3}{B_3C_1} = \frac{A_1A_4}{A_3A_6}, \qquad (4)$$
$$\frac{C_1B_2}{B_2C_3} = \frac{A_3A_6}{A_2A_5}. \qquad (5)$$

Từ $(3), (4), (5)$ ta suy ra:
$$\frac{B_1C_3}{B_1C_2} \times \frac{C_2B_3}{B_3C_1} \times \frac{C_1B_2}{B_2C_3} = 1.$$

Ta có thể chứng tỏ $C_1, C_2, C_3$ nằm trong các đoạn thẳng $B_3B_2, B_1B_3, B_1B_2$ tương ứng. Thật vậy, giả sử trái lại, nếu có ít nhất $1$ điểm nằm ngoài, chẳng hạn $C_1$ nằm ngoài đoạn $B_3B_2$ (và ở trong $A_6B_3$) (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/t4-295-hinh-2.svg' | relative_url }}" alt="Hình 2 bài T4/295: Trường hợp phản chứng">
  <figcaption>Hình 2 — Bài T4/295</figcaption>
</figure>

- Nếu $C_2 \in B_3A_4$, gọi $M$ là trung điểm $A_4A_6$. Ta có: $C_1M \parallel A_3A_4$ và $C_2M \parallel A_1A_6$ nên $C_1M \parallel C_2M$. Vô lí.
- Nếu $C_2 \in A_1B_3$ với chứng minh tương tự cũng dẫn tới điều vô lí.

Theo định lí Xêva thì $B_1C_1, B_2C_2, B_3C_3$ đồng quy. Nếu trong các điểm $B_1, B_2, B_3$ có điểm là trung điểm của $A_2A_5, A_3A_6, A_1A_4$ thì $B_1C_1, B_2C_2, B_3C_3$ hiển nhiên là đồng quy.

*Nhận xét.* *(Ghi nhận nhiều bạn giải tốt từ Phú Thọ, Hải Phòng, Nam Định, Nghệ An, Phú Yên, Khánh Hòa, Tp. Hồ Chí Minh.)* — *VŨ KIM THỦY*

## Bài T5/295

*Cho tam giác $ABC$ ($AB \le AC \le BC$). Tìm quỹ tích những điểm $M$ nằm trong tam giác sao cho tổng khoảng cách từ điểm $M$ đến ba cạnh của tam giác luôn bằng một hằng số.*

**Lời giải.** *(Theo bạn Trịnh Minh Tuệ, 8B, THCS Tiến Thủy, Quỳnh Lưu, Nghệ An).*

Gọi tổng các khoảng cách từ $M$ đến ba cạnh $\triangle ABC$ là $h_1 + h_2 + h_3 = k$ không đổi. Xét $2$ trường hợp:

**1)** $\triangle ABC$ là đều, gọi $h$ là đường cao $\triangle ABC$. Ta có:
$$k \cdot AB = (h_1 + h_2 + h_3)AB = 2(S_{MAB} + S_{MAC} + S_{MBC}) = 2S_{ABC} = h \cdot AB. \qquad (1)$$
Từ đó:
- nếu $k = h$ thì $(1)$ luôn đúng với mọi điểm $M$ nằm trong (kể cả biên) $\triangle ABC$ nên quỹ tích các điểm $M$ là toàn bộ miền trong (kể cả biên) của $\triangle ABC$;
- nếu $k \ne h$ thì quỹ tích trên là tập rỗng (không có điểm $M$ nào thỏa mãn).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/t5-295.svg' | relative_url }}" alt="Hình vẽ bài T5/295: Quỹ tích điểm M trong tam giác ABC">
  <figcaption>Hình vẽ bài T5/295</figcaption>
</figure>

**2)** $\triangle ABC$ không đều, giả sử $AB \le AC \le BC$ (hai đẳng thức không xảy ra đồng thời). Trên cạnh $AC$ lấy điểm $D$ và trên cạnh $BC$ lấy điểm $E$ sao cho $AD = BE = AB$ thì các điểm $D, E$ cố định. Ta có:
$$\begin{aligned}
k \cdot AB &= (h_1 + h_2 + h_3) \cdot AB = h_1 \cdot AB + h_2 \cdot AD + h_3 \cdot BE \\
&= 2(S_{MAB} + S_{MAD} + S_{MBE}) = 2(S_{ADEB} + t S_{MDE}) = 2S_{ADEB} + t \cdot h_4 \cdot DE \qquad (2)
\end{aligned}$$
trong đó $h_4 = MG$ là khoảng cách từ $M$ đến $DE$, còn $t = 0$ khi $M$ thuộc đoạn $DE$, $t = 1$ khi $M$ nằm trong $\triangle CDE$, $t = -1$ khi $M$ nằm trong tứ giác $ADEB$ (nếu $D$ trùng với $C$ thì $ADEB$ trở thành $\triangle ABC$ và $h_4 = h_3$). Từ đó:
$$MG = h_4 = \frac{t(k \cdot AB - 2S_{ADEB})}{DE}. \qquad (3)$$

Vậy các điểm $M$ cần tìm nằm trên đường thẳng $d_k$ song song với $DE$ và cách đường thẳng $DE$ một đoạn $h_4$ được xác định bởi $(3)$ (có $DE > 0$ vì $AB < BC$). Vì điểm $M$ nằm trong (kể cả biên) của $\triangle ABC$ nên các điểm $M$ cần tìm là phần của đường thẳng $d_k$ nằm trong $\triangle ABC$.

Chú ý rằng $AB \le AC \le BC \iff h_C \ge h_B \ge h_A$ (đường cao kẻ từ các đỉnh $C, B, A$). Khi $h_4$ bằng khoảng cách từ $C$ tới $DE$ thì từ $(3)$ có:
$$k \cdot AB = 2S_{ADEB} + 2S_{CDE} = 2S_{ABC} = h_C \cdot AB \iff k = h_C,$$
lúc đó $d_k$ trùng với $d_C$ và $M$ trùng với điểm $C$.

Khi $h_4$ bằng khoảng cách từ $A$ tới $DE$ thì từ $(3)$ có:
$$k \cdot AB = 2S_{ADEB} - 2S_{ADE} = 2S_{ABE} = h_A \cdot AB \iff k = h_A,$$
lúc đó $d_k$ trùng với $d_A$ và điểm $M$ trùng với điểm $A$. Bài toán có nghiệm khi $h_A \le k \le h_C$.

Đảo lại nếu có điểm $M$ nằm trong $\triangle ABC$ và thỏa mãn $(3)$ thì biến đổi tương đương có $(2)$, suy ra $h_1 + h_2 + h_3 = k$ không đổi. Vậy quỹ tích của $M$ là phần đường thẳng $d_k$ nằm trong $\triangle ABC$.

*Nhận xét.* Chỉ có các bạn Vũ Khắc Kỷ (Nam Định), Nguyễn Trường Thọ (Phú Thọ), Phạm Anh Minh (Hải Phòng) gửi lời giải. — *VŨ ĐÌNH HÒA*

## Bài T6/295

*Cho ba số dương $a, b, c$. Chứng minh rằng:*
1) $(a + b + c)^3 (a + b - c)(a - b + c)(b + c - a) \le 27a^2 b^2 c^2$
2) $(a^2 + b^2 + c^2)(a + b - c)(a - b + c)(b + c - a) \le abc(ab + bc + ca)$
3) $(a + b + c)[2(ab + bc + ca) - (a^2 + b^2 + c^2)] \le 9abc$.

**Lời giải.** *(Của bạn Lê Phương, Lớp 11, THPT Lương Thế Vinh, Đồng Nai).*

1) Nếu $(a + b - c)(a - b + c)(b + c - a) \le 0$ thì BĐT đúng hiển nhiên. Nếu $(a + b - c)(a - b + c)(b + c - a) > 0$ thì tồn tại tam giác $ABC$ với $BC = a, CA = b$ và $AB = c$.

Gọi $S, R, r$ lần lượt là diện tích, bán kính đường tròn ngoại tiếp và nội tiếp của $\triangle ABC$. Khi đó $(1)$ tương đương với $(a + b + c)^2 \le 27R^2$.

Gọi $O$ là tâm đường tròn ngoại tiếp ta có:
$$(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 3\left[(\overrightarrow{OB} - \overrightarrow{OC})^2 + (\overrightarrow{OC} - \overrightarrow{OA})^2 + (\overrightarrow{OA} - \overrightarrow{OB})^2\right] = 3\left[9R^2 - (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})^2\right] \le 27R^2.$$

2) Tương tự như trên ta chỉ cần xét trường hợp $a, b, c$ là độ dài ba cạnh tam giác $ABC$. Khi đó $(2)$ tương đương với:
$$a^2 + b^2 + c^2 \le R^2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)(a + b + c).$$
Theo chứng minh ở câu (1) ta có:
$$a^2 + b^2 + c^2 \le 9R^2 \le R^2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)(a + b + c).$$

3) *(Của bạn Hoàng Ngọc Minh, 11A, THPT Hùng Vương, Phú Thọ).*

Ta có $(3)$ tương đương với:
$$9(p - a)(p - b)(p - c) \le abc \iff \frac{8S^2}{p} \le 4RS \iff 2r \le R \iff \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}.$$
Đây là bất đẳng thức quen thuộc đã biết.

*Nhận xét.* Đây là một bài toán khá cơ bản và được rất nhiều bạn tham gia giải với nhiều cách khác nhau. *(Ghi nhận nhiều bạn có lời giải tốt từ Đà Nẵng, Đồng Tháp, Quảng Ngãi, Vĩnh Phúc, Hà Nội, Bắc Ninh, Nghệ An, Hòa Bình, Thanh Hóa.)* — *ĐẶNG HÙNG THẮNG*

## Bài T7/295

*Hỏi có tất cả bao nhiêu đa thức $P_n(x)$ bậc $n$ chẵn thỏa mãn các điều kiện:*
1) *Các hệ số của $P_n(x)$ thuộc tập hợp $M = \{0, -1, 1\}$ và $P_n(0) \ne 0$.*
2) *Tồn tại đa thức $Q(x)$ có các hệ số thuộc $M$ sao cho $P_n(x) = (x^2 - 1)Q(x)$.*

**Lời giải.** Đặt $n = 2m$. Đa thức $Q(x)$ có bậc $n - 2$:
$$Q(x) = b_0 x^{n-2} + b_1 x^{n-3} + \ldots + b_{n-3} x + b_{n-2}.$$
Do đó:
$$P_n(x) = (x^2 - 1)Q(x) = b_0 x^n + b_1 x^{n-1} + (b_2 - b_0)x^{n-2} + (b_3 - b_1)x^{n-3} + \ldots + (b_{n-2} - b_{n-4})x^2 - b_{n-3}x - b_{n-2}.$$

Như vậy số các đa thức $P_n(x)$ thỏa mãn đề bài bằng số các dãy số $(b_0, b_1, \ldots, b_{n-3}, b_{n-2})$ thỏa mãn điều kiện:
$$b_i \in M \text{ với mọi } 0 \le i \le n - 2 \quad (*), \qquad b_{i+2} - b_i \in M \text{ với mọi } 0 \le i \le n - 4 \quad \text{và} \quad b_{n-2} \ne 0 \; (b_{n-2} = -P_n(0)).$$

Chú ý: $b_i = 1$ thì $b_{i+2} \in \{0, 1\}$, $b_i = -1$ thì $b_{i+2} \in \{-1, 0\}$, $b_i = 0$ thì $b_{i+2} \in \{-1, 0, 1\}$.

Ta kí hiệu: $x_k$ là số dãy $(b_0, b_2, \ldots, b_{2k})$ thỏa mãn $b_{2i} \in M$ với mọi $0 \le i \le k$, $b_0 \ne 0$ và $b_{i+2} - b_i \in M$ $\forall i = 0, 2, \ldots, 2k - 2$;

$y_{k-1}$ là số dãy $(b_1, b_3, \ldots, b_{2k-1})$ thỏa mãn $b_{2i-1} \in M$ với mọi $1 \le i \le k$, $b_{i+2} - b_i \in M$ $\forall i = 1, 3, \ldots, 2k - 3$.

Ta có $x_0 = 2$, $x_1 = 4$ và $x_{k+1} = 2x_k + x_{k-1}$ vì nếu $b_{2k} \ne 0$ thì $b_{2k+2} \in \{0, b_{2k}\}$, nếu $b_{2k} = 0$ thì có ba cách lấy $b_{2k+2} \in M$, số dãy $(b_0, b_2, \ldots, b_{2k})$ mà $b_{2k} = 0$ bằng $x_{k-1}$.

Chứng minh bằng quy nạp theo $k$ được:
$$x_k = \frac{(1 + \sqrt{2})^{k+1} - (1 - \sqrt{2})^{k+1}}{\sqrt{2}}$$
(dự đoán công thức trên bằng cách dùng phương trình đặc trưng).

Hoàn toàn tương tự có $y_0 = 3$, $y_1 = 7$, $y_{k+1} = 2y_k + y_{k-1}$ $\forall k \ge 1$ và
$$y_{k-1} = \frac{(1 + \sqrt{2})^{k+1} + (1 - \sqrt{2})^{k+1}}{2}.$$

Do đó số các dãy $(b_0, b_1, \ldots, b_{2m-3}, b_{2m-2})$ thỏa mãn $(*)$ bằng:
$$\begin{aligned}
(x_{m-1} - x_{m-2}) \cdot y_{m-2} &= \left((1 + \sqrt{2})^{m-1} + (1 - \sqrt{2})^{m-1}\right) \cdot \frac{1}{2}\left((1 + \sqrt{2})^m + (1 - \sqrt{2})^m\right) \\
&= \frac{(1 + \sqrt{2})^{2m-1} + (1 - \sqrt{2})^{2m-1} + 2 \cdot (-1)^{m-1}}{2} \\
&= \frac{(1 + \sqrt{2})^{n-1} + (1 - \sqrt{2})^{n-1}}{2} + (-1)^{\frac{n}{2} - 1}.
\end{aligned}$$
Đó chính là số các đa thức $P_n(x)$ cần tìm.

*Nhận xét.* Đây là bài toán tính toán hay, hơi phức tạp. Tòa soạn nhận được lời giải của 14 bạn, một số bạn đã cho đáp số sai. *(Ghi nhận các bạn có lời giải tốt từ Ninh Bình, Quảng Trị, Quảng Ngãi, Tp. Hồ Chí Minh, Đồng Tháp.)* — *NGUYỄN MINH ĐỨC*

## Bài T8/295

*Tìm tất cả các hàm số $f : D \to D$ trong đó $D = [1, +\infty)$ thỏa mãn điều kiện*
$$f(x \cdot f(y)) = y \cdot f(x) \quad \text{với mọi } x, y \in D. \qquad (1)$$

**Lời giải.** Cho $y = f(1)$, từ $(1)$ ta được:
$$f(x f(f(1))) = f(1) f(x). \qquad (2)$$
Cho $x = 1, y = 1$, từ $(1)$ ta được $f(f(1)) = f(1)$ $(3)$.

Từ $(1), (2)$ và $(3)$ suy ra: $f(x f(1)) = f(1) f(x)$ $\forall x$, cho $y = 1$ từ $(1)$ có $f(x f(1)) = f(x)$ $\forall x \in D$.

Suy ra $f(1) = 1$.

Từ $(1)$, với $x = 1$ có $f(f(y)) = y$ $\forall y \in D$ $(4)$.

Nhận xét rằng $f(y) = 1$ khi và chỉ khi $y = 1$. Thật vậy $f(1) = 1$, còn khi $f(y) = 1$ thì $f(f(y)) = f(1) = 1$. Do vậy và $D = [1; +\infty)$ nên $f(y) > 1$ khi $y > 1$ $(5)$.

Từ $(4), (1), (5)$ ta có:
$$f(x) = f\!\left(\frac{x}{y} \cdot y\right) = f\!\left(\frac{x}{y} \cdot f(f(y))\right) = f(y) f\!\left(\frac{x}{y}\right) > f(y) \quad \text{khi } x > y \ge 1.$$

Do vậy, $f(x)$ là hàm đồng biến trên $D$ với $f(1) = 1$. Giả sử $\exists x_0 > 1$ sao cho $f(x_0) > x_0$. Khi đó $f(f(x_0)) > f(x_0)$ hay $f(f(x_0)) = x_0 > f(x_0)$, mâu thuẫn.

Cũng như vậy, không tồn tại $x_0 > 1$ để $f(x_0) < x_0$. Vậy $f(x) \equiv x$ $\forall x \in D$.

Thử lại, ta thấy $f(x) \equiv x$ thỏa mãn điều kiện bài ra.

*Nhận xét.* 1) Đây là bài toán đã có trong một số tài liệu (chẳng hạn trong cuốn *"Tuyển tập 200 bài thi vô địch Toán"*). Có gần 200 bài giải đúng. 2) Việc tìm hàm $f : D \to D$ thỏa mãn $(1)$ có thể đưa về tìm hàm thỏa mãn điều kiện $\begin{cases} f(xy) = f(x)f(y) \; \forall x, y \in D \\ f(f(x)) = x \; \forall x \in D. \end{cases}$ — *NGUYỄN VĂN MẬU*

## Bài T9/295

*Gọi $S, R, r$ lần lượt là diện tích, bán kính đường tròn ngoại tiếp và bán kính đường tròn nội tiếp của tam giác $ABC$. Đặt $a = BC, b = AC, c = AB$. Chứng minh rằng:*
$$\frac{2S}{R} \le (b + c - a)\sin\frac{A}{2} + (a - b + c)\sin\frac{B}{2} + (a + b - c)\sin\frac{C}{2} \le \frac{S}{r}. \qquad (1)$$
*Mỗi đẳng thức xảy ra khi nào?*

**Lời giải.** *(Của bạn Đặng Thế Tùng, 10T, PTNK Hàn Thuyên, Bắc Ninh).*

Đặt $P = (b + c - a)\sin\dfrac{A}{2} + (a - b + c)\sin\dfrac{B}{2} + (a + b - c)\sin\dfrac{C}{2}$.

Ta thấy:
$$\begin{aligned}
\frac{2S}{R} \le P &\iff \frac{2pr}{R} \le 2r\cos\frac{A}{2} + 2r\cos\frac{B}{2} + 2r\cos\frac{C}{2} \\
&\iff \frac{a + b + c}{2R} \le \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \\
&\iff \sin A + \sin B + \sin C \le \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}.
\end{aligned}$$
Ta có:
$$\begin{aligned}
\sin A + \sin B + \sin C &= \frac{\sin B + \sin C}{2} + \frac{\sin C + \sin A}{2} + \frac{\sin A + \sin B}{2} \\
&\le \sin\frac{B + C}{2} + \sin\frac{C + A}{2} + \sin\frac{A + B}{2} = \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}.
\end{aligned}$$
Vậy BĐT bên trái $(1)$ đúng. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

Ta thấy:
$$\begin{aligned}
P \le \frac{S}{r} &\iff 2(p - a)\operatorname{tg}\frac{A}{2}\cos\frac{A}{2} + 2(p - b)\operatorname{tg}\frac{B}{2}\cos\frac{B}{2} + 2(p - c)\operatorname{tg}\frac{C}{2}\cos\frac{C}{2} \le p \\
&\iff 2r\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le a + b + c \\
&\iff 8R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le R(\sin A + \sin B + \sin C) \\
&\iff 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \\
&\iff 2\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le \operatorname{cotg}\frac{A}{2}\operatorname{cotg}\frac{B}{2}\operatorname{cotg}\frac{C}{2} \\
&\iff 2\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le \operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2}.
\end{aligned}$$
Ta có:
$$2\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le 2 \cdot \frac{3\sqrt{3}}{2} = 3\sqrt{3} \le \operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2}.$$
Vậy BĐT bên phải $(1)$ đúng. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

*Nhận xét.* Đây là bài toán dễ; rất nhiều bạn tham gia giải và tất cả đều giải đúng. Có những bạn còn nhận xét rằng từ bài toán này ta lại nhận được kết quả quen thuộc $2r \le R$. *(Ghi nhận nhiều bạn có lời giải tốt từ Hòa Bình, Phú Yên, Quảng Ngãi, Bạc Liêu, Nghệ An, Đồng Nai, Phú Thọ, Vĩnh Phúc.)* — *NGUYỄN MINH HÀ*

## Bài T10/295

*Cho tứ diện $ABCD$ nội tiếp một mặt cầu tâm $O$ bán kính $R$. Hãy xác định vị trí điểm $M$ trên mặt cầu sao cho tổng các bình phương các khoảng cách từ $M$ tới các đỉnh của tứ diện đạt giá trị lớn nhất, nhỏ nhất.*

**Lời giải.** Gọi $G$ là trọng tâm của tứ diện $\{A, B, C, D\}$ và đặt $OG = d$, thế thì $0 \le d < R$. Đặt $s = \varphi(M) = MA^2 + MB^2 + MC^2 + MD^2$ ($\forall M$); rồi khai triển $\overrightarrow{MP}^2 = (\overrightarrow{GP} - \overrightarrow{GM})^2 = \overrightarrow{GP}^2 + \overrightarrow{GM}^2 - 2\overrightarrow{GP} \cdot \overrightarrow{GM}$ với $P \in \{A, B, C, D\}$, ta được:
$$s = \varphi(M) = \varphi(G) + 4GM^2, \quad (\forall M) \qquad (1)$$
(do $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$).

Cho $M \equiv O$, ta được:
$$\varphi(O) = \varphi(G) + 4GO^2 = 4d^2 + \varphi(G) = 4R^2.$$
Suy ra:
$$\varphi(G) = 4(R^2 - d^2). \qquad (2)$$
Từ $(1)$ và $(2)$, ta thu được hệ thức sau:
$$\varphi(M) = s = 4\left[(R^2 - d^2) + GM^2\right], \quad \forall M \in \mathscr{C}(O, R), \text{ tức là } OM = R. \qquad (3)$$

Mặt khác, trong tam giác $OGM$ ta lại có các BĐT tam giác sau:
$$R - d = OM - OG \le GM \le OM + OG = R + d, \quad \text{hay là:} \quad (R - d)^2 \le GM^2 \le (R + d)^2. \qquad (4)$$
Từ $(4)$ suy ra:
- $GM = R$ (không đổi) $\iff d = 0 \iff G \equiv O \iff ABCD$ là một tứ diện gần đều.
- $GM \ne R \iff d \ne 0 \iff ABCD$ không phải là một tứ diện gần đều.

Vậy ta đi đến kết luận:
1) Nếu $ABCD$ không phải là một tứ diện gần đều, thì:
   a) $s_{\max} = 4[(R^2 - d^2) + (R + d)^2] = 8R(R + d) \iff M \equiv M_1$ là giao điểm của tia $GO$ với mặt cầu $\mathscr{C}(O, R)$; khi đó $O$ thuộc $GM_1$.
   b) $s_{\min} = 4[(R^2 - d^2) + (R - d)^2] = 8R(R - d) \iff M \equiv M_2$ là giao điểm của tia $OG$ với mặt cầu $\mathscr{C}(O, R)$; khi đó $G$ thuộc $OM_2$.
2) Nếu $ABCD$ là một tứ diện gần đều (các cạnh đối diện bằng nhau) thì $G \equiv O \iff d = 0$, khi đó:
   $$s = 4[(R^2 - d^2) + R^2] = 8R^2 \text{ không đổi}, \quad \forall M \in \mathscr{C}(O, R).$$

*Nhận xét.* Bài toán đòi hỏi phải xác định cả vị trí hình học của điểm $M$ lẫn giá trị cực đại, cực tiểu tương ứng, và cần biện luận trường hợp $G \equiv O$ (tứ diện gần đều) khi $s = 8R^2$ không đổi. Phương pháp vectơ là lời giải ngắn gọn nhất. *(Ghi nhận nhiều bạn giải tốt từ Hà Nội, Phú Thọ, Hòa Bình, Hải Dương, Ninh Bình, Quảng Ngãi, Đồng Nai, Đồng Tháp, Cần Thơ.)* — *NGUYỄN ĐĂNG PHẤT*

## Bài L1/295

*Một êlectron đang chuyển động với vận tốc $v_0 = 10^5\text{m/s}$ thì bay vào vùng có điện trường đều và từ trường đều; vectơ vận tốc $\vec{v}_0 \perp \vec{E}$ và $\vec{v}_0 \perp \vec{B}$ (hình vẽ). Xác định độ lớn vận tốc của êlectron ở thời điểm $\vec{v}$ ngược hướng với $\vec{v}_0$. Biết rằng $E = v_0 B$ và bỏ qua tác dụng của trọng lực.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/l1-295-de.svg' | relative_url }}" alt="Hình đề bài L1/295: Êlectron bay vào vùng điện trường E và từ trường B">
  <figcaption>Hình đề bài L1/295</figcaption>
</figure>

**Hướng dẫn giải.** Kí hiệu $O$ là vị trí êlectron bắt đầu đi vào vùng có điện trường và từ trường. Chọn trục $Ox$ có hướng trùng với $\vec{v}_0$, trục $Oy$ hướng xuống dưới. Ta thấy lực điện trường $\vec{F}_{\text{đ}}$ luôn có hướng $Oy$, còn lực từ $\vec{F}_t$ tác dụng lên êlectron luôn vuông góc với véctơ vận tốc $\vec{v}$.

Xét chuyển động theo phương $Ox$, ta có:
$$-F_{tx} = m a_x \implies -e v_y B = m \frac{dv_x}{dt} \implies -e B v_y dt = m dv_x \implies m dv_x = -e B dy.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/l1-295-giai.svg' | relative_url }}" alt="Hình lời giải bài L1/295: Quỹ đạo và các lực tác dụng lên êlectron">
  <figcaption>Hình lời giải bài L1/295</figcaption>
</figure>

Lấy tích phân $2$ vế (với điều kiện $y = 0$ thì $v_x = v_0$) ta được:
$$v_x = v_0 - \frac{eB}{m} y.$$
Kí hiệu $v$ là vận tốc của êlectron; tại thời điểm $\vec{v}$ ngược hướng với $\vec{v}_0$, nghĩa là $v_x = -v$, ta có tọa độ của êlectron khi đó:
$$y = \frac{v + v_0}{eB} m. \qquad (1)$$
Áp dụng định luật bảo toàn năng lượng (chú ý lực từ $\vec{F}_t$ không thực hiện công):
$$\frac{mv_0^2}{2} + eEy = \frac{mv^2}{2}. \qquad (2)$$
Từ $(1)$ và $(2)$ (với $E = v_0 B$) tìm được $v = 3v_0 = 3 \cdot 10^5\text{m/s}$.

*Chú ý.* Có thể áp dụng phương trình của định luật II Niu-tơn $m\dfrac{d\vec{v}}{dt} = e\vec{E} + e[\vec{v} \times \vec{B}]$, chiếu lên $2$ trục và giải hệ phương trình. *(Ghi nhận các em có lời giải và đáp số đúng từ Nghệ An, Vĩnh Phúc, Hà Tĩnh, Hải Dương.)* — *MAI ANH*

## Bài L2/295

*Đặt hiệu điện thế $u = U_0 \sin(\omega t + \varphi)$ vào hai bản của một tụ điện có điện dung $C = 10^{-3}/(4\pi)\text{ (F)}$. Ở thời điểm $t_1$ các giá trị tức thời của $u$ và $i$ trong mạch là $u_1 = 100\sqrt{3}\text{ (V)}$ và $i_1 = -2{,}5\text{ (A)}$; ở thời điểm $t_2 = 1{,}5t_1$ ta có $u_2 = 100\text{ (V)}$ và $i_2 = -2{,}5\sqrt{3}\text{ (A)}$. Hãy xác định $\omega, U_0, \varphi$ và $t_1$.*

**Hướng dẫn giải.** Áp dụng định luật Ôm ta có (với mạch chỉ có $C$):
$$u = U_0 \sin(\omega t + \varphi) \qquad (1)$$
$$\implies i = I_0 \sin\!\left(\omega t + \varphi + \frac{\pi}{2}\right) \text{ với } I_0 = C\omega U_0 \implies i = C\omega U_0 \cos(\omega t + \varphi). \qquad (2)$$
Từ $(1)$ và $(2)$ rút ra:
$$u^2 = U_0^2 - \frac{i^2}{C^2\omega^2} \quad \left(\text{tức } u^2 + \frac{i^2}{C^2\omega^2} = U_0^2\right).$$
Do đó ở các thời điểm $t_1$ và $t_2$ ta có:
$$u_1^2 + \frac{i_1^2}{C^2\omega^2} = U_0^2; \qquad u_2^2 + \frac{i_2^2}{C^2\omega^2} = U_0^2.$$
Thay $C = \dfrac{10^{-3}}{4\pi}\text{ (F)}$, từ đó tìm được:
$$\omega = \frac{1}{C}\sqrt{\frac{i_2^2 - i_1^2}{u_1^2 - u_2^2}} = 100\pi\text{ rad/s} \quad \text{và} \quad U_0 = 200\text{V}.$$
Ngoài ra ta cũng có:
- Lúc $t_1$: $u_1 = 100\sqrt{3} = 200\sin(100\pi t_1 + \varphi)$; $i_1 = -2{,}5 = 5\cos(100\pi t_1 + \varphi)$.
- Lúc $t_2 = 1{,}5t_1$: $u_2 = 100 = 200\sin(100\pi t_2 + \varphi)$; $i_2 = -2{,}5\sqrt{3} = 5\cos(100\pi t_2 + \varphi)$.

Từ các phương trình trên tìm được: $\varphi = \dfrac{\pi}{3}$; $t_1 = \dfrac{1}{300} \approx 3{,}3 \cdot 10^{-3}\text{s}$.

*Nhận xét.* *(Ghi nhận nhiều bạn có lời giải tốt từ Hà Nội, Quảng Ngãi, Nam Định, Quảng Bình, Phú Thọ, Vĩnh Phúc, Bình Định, Hà Tĩnh, Thái Bình, Thanh Hóa, Nghệ An.)* — *MAI ANH*
