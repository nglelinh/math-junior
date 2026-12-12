---
layout: thtt_article
title: "Vận dụng phép suy luận khái quát hóa để khai thác mở rộng bài toán"
slug: 07-van-dung-phep-suy-luan-khai-quat-hoa-de-khai-thac-mo-rong-bai-toan
section: "Diễn đàn dạy học Toán"
author: "Bùi Thị Hồng Dung (GV Khoa CNTT, Trường ĐH LĐTB và XH Hà Nội)"
issue: 469
month: "07"
year: 2016
magazine_pages: "13–15"
pages: [15, 16, 17]
lang: vi
permalink: /thtt/469/07-van-dung-phep-suy-luan-khai-quat-hoa-de-khai-thac-mo-rong-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Suy luận khái quát hóa là phép suy luận chuyển từ một đối tượng hoặc nhóm đối tượng hẹp sang nhóm đối tượng rộng hơn chứa đối tượng ban đầu dựa trên đặc trưng chung.

*Ví dụ:* Với hai điểm $A_1, A_2$ có trọng tâm $G$, ta có $\overrightarrow{GA_1} + \overrightarrow{GA_2} = \vec{0}$. Với ba điểm $A_1, A_2, A_3$ có trọng tâm $G$, ta có $\overrightarrow{GA_1} + \overrightarrow{GA_2} + \overrightarrow{GA_3} = \vec{0}$. Tổng quát, với hệ $n$ điểm $A_1, A_2, \dots, A_n$ và trọng tâm $G$ của hệ đó, ta có $\displaystyle\sum_{i=1}^n \overrightarrow{GA_i} = \vec{0}$.

Suy luận khái quát hóa không chỉ hỗ trợ tìm lời giải mà còn giúp phát hiện bài toán mới, nhìn thấy mối liên hệ giữa các vấn đề và mở rộng kiến thức theo hướng tổng quát hơn.

---

### Bài toán 1. Định lý Viète mở rộng cho phương trình bậc 3

**a)** Cho phương trình bậc 3:

$$ax^3 + bx^2 + cx + d = 0, \quad a \ne 0 \quad (1).$$

Giả sử phương trình có ba nghiệm thực $x_1, x_2, x_3$ (kể cả nghiệm kép). Khi đó:

$$\begin{cases} x_1 + x_2 + x_3 = -\dfrac{b}{a} \\[6pt] x_1x_2 + x_2x_3 + x_3x_1 = \dfrac{c}{a} \\[6pt] x_1x_2x_3 = -\dfrac{d}{a}. \end{cases}$$

**Chứng minh.** Phương trình $(1)$ tương đương với $x^3 + \dfrac{b}{a}x^2 + \dfrac{c}{a}x + \dfrac{d}{a} = 0$.

Vì $(1)$ có ba nghiệm $x_1, x_2, x_3$ nên:

$$(1) \Leftrightarrow (x - x_1)(x - x_2)(x - x_3) = 0$$

$$\Leftrightarrow \left[x^2 - x(x_1 + x_2) + x_1x_2\right](x - x_3) = 0$$

$$\Leftrightarrow x^3 - x^2x_3 - x^2(x_1 + x_2) + xx_3(x_1 + x_2) + xx_1x_2 - x_1x_2x_3 = 0$$

$$\Leftrightarrow x^3 - (x_1 + x_2 + x_3)x^2 + (x_1x_2 + x_2x_3 + x_3x_1)x - x_1x_2x_3 = 0.$$

Đồng nhất hệ số ta suy ra hệ thức Viète ở trên.

**b)** Đảo lại, giả sử cho ba số thực $x_1, x_2, x_3$. Đặt

$$\begin{cases} S_1 = x_1 + x_2 + x_3 \\ S_2 = x_1x_2 + x_2x_3 + x_3x_1 \\ S_3 = x_1x_2x_3. \end{cases}$$

Khi đó phương trình bậc 3: $X^3 - S_1X^2 + S_2X - S_3 = 0$ nhận $x_1, x_2, x_3$ làm nghiệm. Từ chứng minh trên suy ra chiều đảo cũng đúng.

**c)** Vận dụng định lý Viète mở rộng giải bài toán sau: *Biết ba cạnh của tam giác là các nghiệm $x_1, x_2, x_3$ của phương trình*

$$x^3 - 42x^2 + 587x - 2730 = 0 \quad (2).$$

*Hãy tính diện tích $S$ của tam giác mà không giải phương trình đó.*

**Lời giải.** Áp dụng định lý Viète mở rộng cho $(2)$:

$$\begin{cases} x_1 + x_2 + x_3 = 42 \\ x_1x_2 + x_2x_3 + x_3x_1 = 587 \\ x_1x_2x_3 = 2730. \end{cases}$$

Theo công thức Héron: $S^2 = p(p - x_1)(p - x_2)(p - x_3)$ với $p = \dfrac{x_1 + x_2 + x_3}{2} = 21$.

Suy ra:

$$S^2 = 21(21 - x_1)(21 - x_2)(21 - x_3)$$

$$= 21\left[21^3 - 21^2(x_1 + x_2 + x_3) + 21(x_1x_2 + x_2x_3 + x_3x_1) - x_1x_2x_3\right]$$

$$= 21(21^3 - 21^2 \cdot 42 + 21 \cdot 587 - 2730) = 21 \cdot 336 = 7056.$$

Vậy $S = 84$ (đvdt).

---

### Bài toán 2. Mở rộng công thức Héron cho tứ giác nội tiếp

Từ công thức Héron cho tam giác $S = \sqrt{p(p - a)(p - b)(p - c)}$ với $p = \dfrac{a + b + c}{2}$, khái quát hóa cho tứ giác nội tiếp có các cạnh $a, b, c, d$ và nửa chu vi $p = \dfrac{a + b + c + d}{2}$, ta chứng minh:

$$S = \sqrt{(p - a)(p - b)(p - c)(p - d)}.$$

*(Lưu ý: Bản in gốc có ghi dư thừa thừa số $p$ trong căn ở dòng phát biểu, còn phần chứng minh cuối cùng cho đúng công thức Brahmagupta $S^2 = (p - a)(p - b)(p - c)(p - d)$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-tu-giac-noi-tiep-heron.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD với các cạnh a, b, c, d">
  <figcaption>Tứ giác nội tiếp $ABCD$</figcaption>
</figure>

**Chứng minh.** Xét tứ giác nội tiếp $ABCD$. Ta có:

$$S = S_{ABCD} = S_{ABC} + S_{ADC} = \frac{1}{2}ab\sin B + \frac{1}{2}cd\sin D$$

$$\Rightarrow 2S_{ABCD} = ab\sin B + cd\sin D \Leftrightarrow 4S_{ABCD} = 2ab\sin B + 2cd\sin D \quad (1).$$

Mặt khác:

$$AC^2 = a^2 + b^2 - 2ab\cos B = c^2 + d^2 - 2cd\cos D$$

$$\Rightarrow a^2 + b^2 - c^2 - d^2 = 2ab\cos B - 2cd\cos D \quad (2).$$

Bình phương hai vế của $(1)$ và $(2)$ ta được:

$$16S^2 = 4a^2b^2\sin^2 B + 4c^2d^2\sin^2 D + 8abcd\sin B\sin D,$$

$$(a^2 + b^2 - c^2 - d^2)^2 = 4a^2b^2\cos^2 B + 4c^2d^2\cos^2 D - 8abcd\cos B\cos D.$$

Cộng vế theo vế suy ra:

$$16S^2 + (a^2 + b^2 - c^2 - d^2)^2 = 4a^2b^2 + 4c^2d^2 - 8abcd\cos(B + D).$$

Vì tứ giác $ABCD$ nội tiếp nên $\widehat{B} + \widehat{D} = 180^\circ$, tức là $\cos(B + D) = -1$. Do đó:

$$16S^2 + (a^2 + b^2 - c^2 - d^2)^2 = 4a^2b^2 + 4c^2d^2 + 8abcd = (2ab + 2cd)^2$$

$$\Rightarrow 16S^2 = (2ab + 2cd)^2 - (a^2 + b^2 - c^2 - d^2)^2$$

$$= (2ab + 2cd + a^2 + b^2 - c^2 - d^2)(2ab + 2cd - a^2 - b^2 + c^2 + d^2)$$

$$= \left[(a + b)^2 - (c - d)^2\right]\left[(c + d)^2 - (a - b)^2\right]$$

$$= (a + b + c - d)(a + b + d - c)(c + d + a - b)(c + d - a + b)$$

$$\Leftrightarrow S^2 = \left(\frac{a + b + c + d - 2d}{2}\right)\left(\frac{a + b + c + d - 2c}{2}\right)\left(\frac{a + b + c + d - 2b}{2}\right)\left(\frac{a + b + c + d - 2a}{2}\right)$$

$$\Leftrightarrow S^2 = (p - a)(p - b)(p - c)(p - d), \quad p = \frac{a + b + c + d}{2}.$$

---

### Bài toán 3

**a)** Giải hệ phương trình:

$$\begin{cases} x_1 + x_2 = a \quad (1) \\ x_1^2 + x_2^2 = a^2 \quad (2) \end{cases} \quad (a \ne 0) \quad \text{(I)}.$$

**Lời giải.** Ta có $(x_1 + x_2)^2 = x_1^2 + x_2^2 + 2x_1x_2$ $(3)$. Thay $(1), (2)$ vào $(3)$ được $a^2 = a^2 + 2x_1x_2 \Rightarrow x_1x_2 = 0$.

Do đó $\begin{cases} x_1 + x_2 = a \\ x_1x_2 = 0 \end{cases} \Rightarrow \begin{cases} x_1 = 0 \\ x_2 = a \end{cases}$ hoặc $\begin{cases} x_1 = a \\ x_2 = 0. \end{cases}$

Vậy nghiệm của hệ (I) là $(a, 0)$ và $(0, a)$.

**b)** Mở rộng cho hệ phương trình 3 ẩn: Giải hệ phương trình

$$\begin{cases} x_1 + x_2 + x_3 = a \quad (1) \\ x_1^2 + x_2^2 + x_3^2 = a^2 \quad (2) \\ x_1^3 + x_2^3 + x_3^3 = a^3 \quad (3) \end{cases} \quad (a \ne 0) \quad \text{(II)}.$$

**Lời giải.** Ta có:

$$(x_1 + x_2 + x_3)^2 = x_1^2 + x_2^2 + x_3^2 + 2(x_1x_2 + x_2x_3 + x_3x_1) \quad (4).$$

Thay $(1), (2)$ vào $(4)$ được $a^2 = a^2 + 2(x_1x_2 + x_2x_3 + x_3x_1) \Rightarrow x_1x_2 + x_2x_3 + x_3x_1 = 0$.

Ngoài ra:

$$(x_1 + x_2 + x_3)^3 = (x_1 + x_2)^3 + 3(x_1 + x_2)^2x_3 + 3(x_1 + x_2)x_3^2 + x_3^3$$

$$= -2(x_1^3 + x_2^3 + x_3^3) + 3(x_1^2 + x_2^2 + x_3^2)(x_1 + x_2 + x_3) + 6x_1x_2x_3 \quad (5).$$

Thay $(1), (2), (3)$ vào $(5)$ được $a^3 = -2a^3 + 3a^3 + 6x_1x_2x_3 \Leftrightarrow x_1x_2x_3 = 0$. Do đó:

$$\begin{cases} x_1 + x_2 + x_3 = a \quad (1) \\ x_1x_2 + x_2x_3 + x_3x_1 = 0 \quad (6) \\ x_1x_2x_3 = 0 \quad (7). \end{cases}$$

Từ $(7)$ suy ra $x_1 = 0$ hoặc $x_2 = 0$ hoặc $x_3 = 0$.
- Nếu $x_1 = 0$, từ $(6)$ suy ra $x_2x_3 = 0 \Rightarrow (x_2 = 0, x_3 = a)$ hoặc $(x_3 = 0, x_2 = a)$.
- Tương tự với $x_2 = 0$ và $x_3 = 0$.

Do đó nghiệm của hệ là $(a, 0, 0)$, $(0, a, 0)$, $(0, 0, a)$.

**c)** Khái quát hóa bài toán: Giải hệ phương trình

$$\begin{cases} x_1 + x_2 + \dots + x_n = a \quad (1) \\ x_1^2 + x_2^2 + \dots + x_n^2 = a^2 \quad (2) \\ \cdots \\ x_1^n + x_2^n + \dots + x_n^n = a^n \quad (n) \end{cases} \quad (a \ne 0).$$

**Lời giải.** Bình phương hai vế phương trình $(2)$ rồi trừ đi phương trình $(4)$ *(khi $n \ge 4$, với $x_1^4 + \dots + x_n^4 = a^4$)* vế với vế ta được:

$$x_1^2x_2^2 + x_1^2x_3^2 + \dots + x_{n-1}^2x_n^2 = 0 \Leftrightarrow x_ix_j = 0 \quad (\forall i \ne j; \, i, j = \overline{1, n}).$$

Suy ra trong $n$ số không thể có 2 số hạng cùng khác $0$, nên có ít nhất $(n - 1)$ số hạng bằng $0$. Giả sử $x_2 = x_3 = \dots = x_n = 0$ suy ra $x_1 = a$.

Vậy nghiệm của hệ là $(a, 0, 0, \dots, 0)$ và các hoán vị của bộ $n$ số này.

**d)** Tiếp tục khai thác mở rộng: Giải hệ phương trình

$$\begin{cases} x + y + z = a + b + c \quad (1) \\ x^2 + y^2 + z^2 = a^2 + b^2 + c^2 \quad (2) \\ x^3 + y^3 + z^3 = a^3 + b^3 + c^3 \quad (3) \end{cases} \quad \text{(III)}.$$

**Lời giải.** Từ $(1)$ và $(2)$ suy ra $xy + yz + zx = ab + bc + ca$.

Mặt khác ta có:

$$(x + y + z)^3 = -2(x^3 + y^3 + z^3) + 3(x^2 + y^2 + z^2)(x + y + z) + 6xyz;$$

$$(a + b + c)^3 = -2(a^3 + b^3 + c^3) + 3(a^2 + b^2 + c^2)(a + b + c) + 6abc.$$

So sánh hai đẳng thức trên thu được $xyz = abc$. Vậy:

$$\text{(III)} \Leftrightarrow \begin{cases} x + y + z = a + b + c \\ xy + yz + zx = ab + bc + ca \\ xyz = abc. \end{cases}$$

Theo định lý Viète, $x, y, z$ là ba nghiệm của phương trình:

$$f(X) = X^3 - (x + y + z)X^2 + (xy + yz + zx)X - xyz = 0 \quad (4).$$

Mà

$$f(X) = X^3 - (a + b + c)X^2 + (ab + bc + ca)X - abc = (X - a)(X - b)(X - c) \quad (5).$$

Từ $(5)$ suy ra $a, b, c$ là ba nghiệm của $f(X) = 0$ $(6)$. Từ $(4)$ và $(6)$ suy ra hệ đã cho có nghiệm là $(a, b, c)$ và các hoán vị của bộ 3 số này.
