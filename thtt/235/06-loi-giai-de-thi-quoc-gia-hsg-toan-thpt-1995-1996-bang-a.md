---
layout: thtt_article
title: "Lời giải đề thi quốc gia chọn học sinh giỏi toán THPT năm học 1995 – 1996 (Bảng A)"
slug: "06-loi-giai-de-thi-quoc-gia-hsg-toan-thpt-1995-1996-bang-a"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh"
issue: 235
month: "01"
year: 1997
magazine_pages: "14–16"
pages: "14–16"
lang: vi
permalink: /thtt/235/06-loi-giai-de-thi-quoc-gia-hsg-toan-thpt-1995-1996-bang-a/
---

## I. Đề thi

### Bài 1
Giải hệ phương trình:
$$\begin{cases}
\sqrt{3x}\cdot\left(1 + \dfrac{1}{x + y}\right) = 2 \\
\sqrt{7y}\cdot\left(1 - \dfrac{1}{x + y}\right) = 4\sqrt{2}.
\end{cases}$$

### Bài 2
Cho góc tam diện $Sxyz$. Một mặt phẳng $(P)$ không đi qua $S$ và cắt các tia $Sx, Sy, Sz$ lần lượt tại $A, B, C$. Trong mặt phẳng $(P)$ dựng ba tam giác $DAB, EBC, FCA$ sao cho mỗi tam giác đó không có điểm trong chung với tam giác $ABC$, và $\triangle DAB = \triangle SAB$, $\triangle EBC = \triangle SBC$, $\triangle FCA = \triangle SCA$. Xét mặt cầu $(T)$ thỏa mãn đồng thời hai điều kiện sau:
1. $T$ tiếp xúc với các mặt phẳng $(SAB), (SBC), (SCA), (ABC)$.
2. $T$ nằm trong góc tam diện $Sxyz$ và nằm ngoài hình tứ diện $SABC$.

Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $DEF$ là điểm tiếp xúc của mặt cầu $(T)$ với mặt phẳng $(P)$.

### Bài 3
Cho các số nguyên dương $k$ và $n$ với $k \le n$. Hỏi có tất cả bao nhiêu chỉnh hợp chập $k$ $(a_1, a_2, \dots, a_k)$ của $n$ số nguyên dương đầu tiên, mà mỗi chỉnh hợp $(a_1, a_2, \dots, a_k)$ thỏa mãn ít nhất một trong hai điều kiện sau:
1. Tồn tại $s, t \in \{1, 2, \dots, k\}$ sao cho $s < t$ và $a_s > a_t$.
2. Tồn tại $s \in \{1, 2, \dots, k\}$ sao cho $(a_s - s)$ không chia hết cho $2$.

### Bài 4
Hãy xác định tất cả các hàm số $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn đẳng thức:
$$f(n) + f(n + 1) = f(n + 2)f(n + 3) - 1996$$
với mọi $n \in \mathbb{N}^*$ ($\mathbb{N}^*$ là tập hợp các số nguyên dương).

### Bài 5
Xét các tam giác $ABC$ có độ dài cạnh $BC$ bằng $1$ và số đo góc $\widehat{BAC}$ bằng $\alpha$ cho trước $\left(\alpha > \dfrac{\pi}{3}\right)$. Hỏi tam giác nào có khoảng cách từ tâm đường tròn nội tiếp đến trọng tâm bé nhất? Hãy tính khoảng cách bé nhất đó theo $\alpha$.

Kí hiệu $f(\alpha)$ là khoảng cách bé nhất nói trên. Hỏi khi $\alpha$ thay đổi trong khoảng $\left(\dfrac{\pi}{3}, \pi\right)$ thì hàm số $f(\alpha)$ đạt giá trị lớn nhất tại giá trị nào của $\alpha$?

### Bài 6
Cho bốn số thực không âm $a, b, c, d$ thỏa mãn điều kiện:
$$2(ab + ac + ad + bc + bd + cd) + abc + abd + acd + bcd = 16.$$
Chứng minh rằng:
$$a + b + c + d \ge \frac{2}{3}(ab + ac + ad + bc + bd + cd).$$
Hỏi dấu bằng xảy ra khi nào?

## II. Lời giải

### Bài 1

Điều kiện có nghĩa của hệ: $x \ge 0$, $y \ge 0$ và $x^2 + y^2 \ne 0$.

Dễ thấy, nếu $(x, y)$ là nghiệm của hệ đã cho thì phải có $x > 0$, $y > 0$. Do đó:
$$\text{Hệ đã cho} \iff \begin{cases} 1 + \dfrac{1}{x + y} = \dfrac{2}{\sqrt{3x}} \\ 1 - \dfrac{1}{x + y} = \dfrac{4\sqrt{2}}{\sqrt{7y}} \end{cases} \iff \begin{cases} \dfrac{1}{x + y} = \dfrac{1}{\sqrt{3x}} - \dfrac{2\sqrt{2}}{\sqrt{7y}} & (1) \\ 1 = \dfrac{1}{\sqrt{3x}} + \dfrac{2\sqrt{2}}{\sqrt{7y}}. & (2) \end{cases}$$

Nhân $(1)$ với $(2)$, vế theo vế, ta được:
$$\frac{1}{x + y} = \frac{1}{3x} - \frac{8}{7y} \Leftrightarrow 21xy = (x + y)(7y - 24x)$$
$$\Leftrightarrow 7y^2 - 38xy - 24x^2 = 0 \Leftrightarrow (y - 6x)(7y + 4x) = 0 \Leftrightarrow y = 6x \tag{3}$$
(vì $x, y > 0$).

Thay $(3)$ vào $(2)$ sẽ được:
$$1 = \frac{1}{\sqrt{3x}} + \frac{2}{\sqrt{21x}} \Leftrightarrow \sqrt{x} = \frac{2 + \sqrt{7}}{\sqrt{21}} \Leftrightarrow x = \frac{11 + 4\sqrt{7}}{21} \Rightarrow y = \frac{22 + 8\sqrt{7}}{7}.$$

Thay cặp giá trị $(x, y)$ vừa tìm được vào $(1)$ được đẳng thức đúng. Từ đó suy ra: Hệ phương trình đã cho có duy nhất nghiệm:
$$x = \frac{11 + 4\sqrt{7}}{21}, \qquad y = \frac{22 + 8\sqrt{7}}{7}.$$

### Bài 2

**Lời giải 1.** Gọi $D'$ là điểm đối xứng với $S$ qua mặt phẳng phân giác $(P_1)$ của góc nhị diện bù của góc nhị diện cạnh $AB$ của tứ diện $SABC$. Khi đó, hiển nhiên $D' \in \text{mp}\,(ABC)$, $\triangle D'AB$ không có điểm trong chung với $\triangle ABC$ và $\triangle D'AB = \triangle SAB$. Kết hợp các kết quả trên với giả thiết về $\triangle DAB$ suy ra $D' \equiv D$, nghĩa là $D$ và $S$ đối xứng với nhau qua mp $(P_1)$ $(4)$.

Chứng minh tương tự, ta sẽ được: $E$ và $S$ đối xứng với nhau qua mp $(P_2)$ $(5)$, $F$ và $S$ đối xứng với nhau qua mp $(P_3)$ $(6)$; với $(P_2)$ và $(P_3)$ tương ứng là mặt phẳng phân giác của góc nhị diện bù của góc nhị diện cạnh $BC$ và của góc nhị diện cạnh $CA$ của tứ diện $SABC$.

Mặt khác, từ giả thiết ta có tâm $O$ của $(T)$ là giao điểm của $3$ mp $(P_1)$, $(P_2)$ và $(P_3)$. Kết hợp với $(4)$, $(5)$, $(6)$, suy ra $OD = OE = OF = OS$. Do đó, nếu gọi $S'$ là hình chiếu vuông góc của $O$ trên mp $(ABC)$ ta sẽ có $S'D = S'E = S'F$, và điều này chứng tỏ mặt cầu $(T)$ tiếp xúc với mp $(ABC)$ tại tâm đường tròn ngoại tiếp $\triangle DEF$ (đpcm).

*Chú ý:* Lời giải trên sẽ là lời giải rất tự nhiên của bài toán nếu bạn hiểu được rằng việc sử dụng $\triangle DAB$, như đã nêu trong bài ra, thực chất là một cách mô tả phép quay mặt $SAB$ quanh trục $AB$ sao cho ảnh của nó, qua phép quay đó, nằm trong mp $(ABC)$ và đồng thời không có điểm trong chung với $\triangle ABC$.

**Lời giải 2.** Gọi $S'$ và $C'$ theo thứ tự là điểm tiếp xúc của $(T)$ với các mp $(ABC)$ và $(SAB)$. Thế thì $AS' = AC'$, $BS' = BC'$. Suy ra $\triangle S'AB = \triangle C'AB$ (c.c.c.) $(7)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/235/figures/fig-06-hsg-b2.svg' | relative_url }}" alt="Hình vẽ bài 2 Đề thi HSG THPT 1995-1996 Bảng A">
  <figcaption>Hình vẽ bài 2 (Lời giải 2)</figcaption>
</figure>

Mặt khác, cách dựng $\triangle DAB$ và giả thiết $(2)$ của $(T)$ cho ta: $S'$ và $D$ nằm khác phía đối với đường thẳng $AB$ (xét trong mp $(ABC)$); $C'$ và $S$ nằm khác phía đối với đường thẳng $AB$ (xét trong mp $(SAB)$). Do đó, từ $(7)$ và giả thiết $\triangle DAB = \triangle SAB \Rightarrow \triangle DBS' = \triangle SBC'$ *(tức tứ giác $ADBS'$ và $ASBC'$ bằng nhau)* dẫn tới:
$$S'D = C'S. \tag{8}$$

Cách chứng minh tương tự, ta sẽ được:
$$S'E = A'S \tag{9}$$
và
$$S'F = B'S, \tag{10}$$
với $A'$ và $B'$ theo thứ tự là điểm tiếp xúc của $(T)$ với các mp $(SBC)$ và $(SCA)$.

Mà $A'S = B'S = C'S$ (do $SA', SB', SC'$ tiếp xúc với $(T)$ theo thứ tự tại $A', B', C'$), nên từ $(8)$, $(9)$ và $(10)$ ta có $S'D = S'E = S'F$, hay $S'$ là tâm đường tròn ngoại tiếp $\triangle DEF$ (đpcm).

### Bài 3

Gọi $A$ là tập gồm tất cả các chỉnh hợp chập $k$ của $n$ số nguyên dương đầu tiên. Gọi $A_1$ là tập gồm tất cả các chỉnh hợp thỏa yêu cầu đề bài. Kí hiệu:
$$A_2 = \left\{\text{chỉnh hợp } (a_1, a_2, \dots, a_k) \in A \;\middle|\; a_i < a_{i+1}\; \forall i = 1, k - 1 \text{ và } a_i \equiv i \pmod{2}\; \forall i = 1, k\right\}.$$

Hiển nhiên có $A_2 \subset A$ và $A_1 = A \setminus A_2$. Suy ra:
$$|A_1| = |A| - |A_2|. \tag{11}$$

Xét $A_2$. Với mỗi $(a_1, a_2, \dots, a_k) \in A_2$ ta đều có $a_i + i \ne a_j + j$ $\forall i \ne j \in \{1, 2, \dots, k\}$, $(a_i + i) \vdots 2$ và $a_i + i \in \{1, 2, \dots, n + k\}$ $\forall i = 1, k$. Vì thế, phép đặt tương ứng:
$$(a_1, \dots, a_i, \dots, a_k) \in A_2 \mapsto \{b_1, \dots, b_i, \dots, b_k\} = \{a_1 + 1, \dots, a_i + i, \dots, a_k + k\}$$
xác lập một ánh xạ $f$ từ $A_2$ đến tập:
$$B = \left\{\{b_1, b_2, \dots, b_k\} \;\middle|\; b_i \ne b_j\; \forall i \ne j \in \{1, 2, \dots, k\},\; b_i \in \{1, 2, \dots, n + k\} \text{ và } b_i \vdots 2\; \forall i = 1, k\right\}.$$

Dễ thấy, nếu $(a_1, a_2, \dots, a_k)$ và $(a'_1, a'_2, \dots, a'_k)$ là hai phần tử khác nhau thuộc $A_2$ thì ảnh của chúng qua $f$ cũng là hai phần tử khác nhau thuộc $B$, chứng tỏ $f$ là đơn ánh từ $A_2$ đến $B$.

Xét $\{b_1, b_2, \dots, b_k\}$ bất kì thuộc $B$. Không mất tổng quát, giả sử $b_1 < b_2 < \dots < b_k$. Khi đó, vì $b_i \vdots 2$ và $b_i \in \{1, 2, \dots, n + k\}$ $\forall i = 1, k$ nên $1 \le b_i - i < b_{i+1} - (i + 1) \le n$ $\forall i = 1, k - 1$ và $b_i - i \equiv i \pmod{2}$ $\forall i = 1, k$. Suy ra $(b_1 - 1, b_2 - 2, \dots, b_k - k) \in A_2$, và hơn nữa, dễ thấy ảnh của $(b_1 - 1, b_2 - 2, \dots, b_k - k)$ qua $f$ là $\{b_1, b_2, \dots, b_k\}$. Vậy $f$ là toàn ánh từ $A_2$ đến $B$.

Nên $f$ là song ánh từ $A_2$ đến $B$, và do đó:
$$|A_2| = |B| = C_{\left[\frac{n+k}{2}\right]}^{k}. \tag{12}$$

Thay $(12)$ vào $(11)$, với lưu ý $|A| = \dfrac{n!}{(n - k)!}$, ta được:
$$|A_1| = \frac{n!}{(n - k)!} - C_{\left[\frac{n+k}{2}\right]}^{k}.$$

*Chú ý:* Bằng phương pháp của lời giải trên, các bạn có thể giải được bài toán khái quát từ bài đã ra bằng cách thay điều kiện $(2)$ ở bài đã ra bởi điều kiện: *"Tồn tại $s \in \{1, 2, \dots, k\}$ sao cho $(a_s - s)$ không chia hết cho $m$, với $m$ là số nguyên $\ge 2$ cho trước."*

### Bài 4

Từ điều kiện của đề bài ta có:
$$f(n + 1) + f(n + 2) = f(n + 3)f(n + 4) - 1996 \quad \forall n \in \mathbb{N}^* \tag{13}$$
$$f(n) + f(n + 1) = f(n + 2)f(n + 3) - 1996 \quad \forall n \in \mathbb{N}^*. \tag{14}$$

Lấy $(13)$ trừ $(14)$, vế theo vế, ta được:
$$f(n + 2) - f(n) = f(n + 3)[f(n + 4) - f(n + 2)] \quad \forall n \in \mathbb{N}^*.$$

Từ đó, bằng quy nạp theo $n$, dễ dàng chứng minh được:
$$f(3) - f(1) = f(4)f(6)\cdots f(2n + 2)\cdot[f(2n + 3) - f(2n + 1)] \quad \forall n \in \mathbb{N}^* \tag{15}$$
$$f(4) - f(2) = f(5)f(7)\cdots f(2n + 3)\cdot[f(2n + 4) - f(2n + 2)] \quad \forall n \in \mathbb{N}^*. \tag{16}$$

Từ $(15)$ ta thấy phải có $f(3) \ge f(1)$, vì nếu ngược lại, $f(3) < f(1)$ thì từ $(15) \Rightarrow f(2n - 1) > f(2n + 1)$ $\forall n \in \mathbb{N}^*$ và như vậy sẽ có vô số số nguyên dương nằm trong đoạn $[1, f(1)]$ (!).

Xét hai trường hợp sau:

- **Trường hợp 1:** $f(3) = f(1)$. Khi đó, từ $(15) \Rightarrow f(2n + 3) - f(2n + 1) = f(3) - f(1) = 0$ $\forall n \in \mathbb{N}^* \Rightarrow f(2n - 1) = f(1)$ $\forall n \in \mathbb{N}^*$ $(17)$. Kết hợp với $(16)$ ta được:
  $$f(4) - f(2) = [f(1)]^n \cdot [f(2n + 4) - f(2n + 2)] \quad \forall n \in \mathbb{N}^*. \tag{18}$$

  - Nếu $f(1) = 1$ thì từ $(18)$ suy ra $f(2), f(4), \dots, f(2n), \dots$ là dãy số cộng. Thay $n = 1$ vào $(14)$ *(bản in ghi (13))*, với chú ý tới $(17)$, ta được $f(4) - f(2) = 1997$ và điều này cho thấy $1997$ là công sai của dãy số cộng nói trên. Từ đó, ta được lớp hàm:
    $$f(n) = \begin{cases} 1 & \text{nếu } n \text{ lẻ} \\ a + \left(\dfrac{n}{2} - 1\right)\cdot 1997 & \text{nếu } n \text{ chẵn} \end{cases}$$
    với $a \in \mathbb{N}^*$ tùy ý.

  - Nếu $f(1) > 1$ thì từ $(18) \Rightarrow f(4) - f(2) = f(2n + 4) - f(2n + 2) = 0$ $\forall n \in \mathbb{N}^* \Rightarrow f(2n) = f(2)$ $\forall n \in \mathbb{N}^*$ $(19)$. Thay $n = 1$ vào $(14)$, với chú ý tới $(17)$ và $(19)$, ta được:
    $$f(1) + f(2) = f(1)f(2) - 1996 \Leftrightarrow [f(1) - 1][f(2) - 2] = 1997. \tag{20}$$
    Vì $1997$ là số nguyên tố nên từ $(20)$ suy ra $\{f(1), f(2)\} = \{2, 1998\}$. Do đó, ta được các hàm:
    $$f(n) = \begin{cases} 2 & \text{nếu } n \text{ lẻ} \\ 1998 & \text{nếu } n \text{ chẵn}; \end{cases} \qquad f(n) = \begin{cases} 1998 & \text{nếu } n \text{ lẻ} \\ 2 & \text{nếu } n \text{ chẵn}. \end{cases}$$

- **Trường hợp 2:** $f(3) > f(1)$. Khi đó, từ $(15) \Rightarrow f(2n - 1) < f(2n + 1)$ $\forall n \in \mathbb{N}^*$. Kết hợp với $(16)$ suy ra $f(4) - f(2) = f(2n + 4) - f(2n + 2) = 0$ $\forall n \in \mathbb{N}^* \Rightarrow f(2n) = f(2)$ $\forall n \in \mathbb{N}^*$ $(21)$.
  $$f(3) - f(1) = [f(2)]^n \cdot [f(2n + 3) - f(2n + 1)] \quad \forall n \in \mathbb{N}^* \quad (\text{theo }(15)) \Rightarrow f(2) = 1$$
  suy ra dãy $f(1), f(3), \dots, f(2n + 1), \dots$ là dãy số cộng. Thay $n = 1$ vào $(14)$, với chú ý tới $(21)$, ta được $f(3) - f(1) = 1997$, chứng tỏ $1997$ là công sai của dãy số cộng vừa nêu. Từ đó, ta được lớp hàm:
  $$f(n) = \begin{cases} 1 & \text{nếu } n \text{ chẵn} \\ a + \dfrac{n - 1}{2}\cdot 1997 & \text{nếu } n \text{ lẻ} \end{cases}$$
  với $a \in \mathbb{N}^*$ tùy ý.

Bằng cách thử trực tiếp tất cả các hàm số đã nhận được trong $2$ trường hợp trên, ta thấy chúng đều thỏa các yêu cầu của đề bài. Vậy, đó chính là tất cả các hàm số cần tìm.

### Bài 5

Lời giải Bài 5 Bảng B *(xem Tạp chí TH và TT số 12 (234) năm 1996)* cho ta cách tìm tam giác có khoảng cách từ tâm đường tròn nội tiếp đến trọng tâm bé nhất, cũng như cách tính khoảng cách $f(\alpha)$ bé nhất đó theo $\alpha$.

Tiếp theo, ta tìm giá trị của $\alpha$ mà tại đó:
$$f(\alpha) = \frac{1}{2}\cot\left(\frac{\alpha}{4} + \frac{\pi}{4}\right) - \frac{1}{6}\cot\frac{\alpha}{2}$$
đạt giá trị lớn nhất khi $\alpha$ thay đổi trong khoảng $\left(\dfrac{\pi}{3}, \pi\right)$. Có:
$$\begin{aligned}
f'(\alpha) &= \frac{1}{2}\left[\frac{1}{6}\cdot\frac{1}{\sin^2\dfrac{\alpha}{2}} - \frac{1}{4}\cdot\frac{1}{\sin^2\left(\dfrac{\alpha}{4} + \dfrac{\pi}{4}\right)}\right] \\
&= \frac{1}{4}\left(\frac{1}{3\sin^2\dfrac{\alpha}{2}} - \frac{1}{1 + \sin\dfrac{\alpha}{2}}\right) \\
&= \frac{1}{4}\cdot\frac{1}{\left(\sin\dfrac{\alpha}{2} + 1\right)\cdot 3\sin^2\dfrac{\alpha}{2}}\cdot\left(\sin\frac{\alpha}{2} - \frac{1 - \sqrt{13}}{6}\right)\cdot\left(\frac{1 + \sqrt{13}}{6} - \sin\frac{\alpha}{2}\right)\cdot 3.
\end{aligned}$$

Vì hàm $\sin\dfrac{\alpha}{2}$ đồng biến trong $\left(\dfrac{\pi}{3}, \pi\right)$ và với $\alpha \in \left(\dfrac{\pi}{3}, \pi\right)$ thì $\dfrac{1}{2} < \sin\dfrac{\alpha}{2} < 1$ nên trong $\left(\dfrac{\pi}{3}, \pi\right)$ ta có:
- $f'(\alpha) > 0 \Leftrightarrow \dfrac{1}{2} < \sin\dfrac{\alpha}{2} < \dfrac{1 + \sqrt{13}}{6} \Leftrightarrow \dfrac{\pi}{3} < \alpha < 2\arcsin\dfrac{1 + \sqrt{13}}{6}$.
- $f'(\alpha) = 0 \Leftrightarrow \sin\dfrac{\alpha}{2} = \dfrac{1 + \sqrt{13}}{6} \Leftrightarrow \alpha = 2\arcsin\dfrac{1 + \sqrt{13}}{6}$.
- $f'(\alpha) < 0 \Leftrightarrow \dfrac{1 + \sqrt{13}}{6} < \sin\dfrac{\alpha}{2} < 1 \Leftrightarrow 2\arcsin\dfrac{1 + \sqrt{13}}{6} < \alpha < \pi$.

Từ đó, suy ra trong khoảng $\left(\dfrac{\pi}{3}, \pi\right)$ thì $f(\alpha)$ đạt giá trị lớn nhất tại:
$$\alpha = 2\arcsin\frac{1 + \sqrt{13}}{6}.$$

### Bài 6

Đặt $p = a + b + c + d$, $q = ab + ac + bc + bd + cd + ad$, $r = abc + abd + acd + bcd$ và $s = abcd$. Theo định lí Viét đảo, ta có $a, b, c, d$ là $4$ nghiệm thực không âm của đa thức:
$$P(x) = x^4 - px^3 + qx^2 - rx + s.$$

Do đó, theo định lí Rolle, đa thức $P'(x) = 4x^3 - 3px^2 + 2qx - r$ sẽ có $3$ nghiệm thực không âm $x_1, x_2, x_3$. Theo định lí Viét thuận ta có:
$$x_1 + x_2 + x_3 = \frac{3}{4}p, \qquad x_1x_2 + x_2x_3 + x_3x_1 = \frac{1}{2}q, \qquad x_1x_2x_3 = \frac{1}{4}r.$$

Nhờ thế, đẳng thức ràng buộc $a, b, c, d$ ở bài ra được viết lại dưới dạng:
$$x_1x_2 + x_2x_3 + x_3x_1 + x_1x_2x_3 = 4. \tag{22}$$

Bất đẳng thức cần chứng minh được viết lại dưới dạng:
$$x_1 + x_2 + x_3 \ge x_1x_2 + x_2x_3 + x_3x_1. \tag{23}$$

Việc chứng minh $(23)$ với giả thiết $x_1, x_2, x_3$ là các số thực không âm thỏa $(22)$ đã được trình bày ở Lời giải Bài 6 Bảng B *(xem Tạp chí TH và TT số 12 (234) năm 1996)*. Vậy bất đẳng thức của đề bài được chứng minh.

Dấu "$=$" ở bất đẳng thức đó xảy ra $\Leftrightarrow a, b, c, d$ là $4$ số thực không âm sao cho đa thức $P'(x)$ hoặc có dạng $P'(x) = 4(x - 1)^3$ hoặc có dạng $P'(x) = 4x(x - 2)^2$ (theo kết quả Bài 6 Bảng B).

- Vì $P(x)$ phải có $4$ nghiệm thực không âm nên:
  $$P'(x) = 4(x - 1)^3 \Leftrightarrow P(x) = (x - 1)^4 \Leftrightarrow a = b = c = d = 1.$$
- Xét $P'(x) = 4x(x - 2)^2$ $(*)$. Lúc này, ta có bảng biến thiên sau của $P(x)$ trong $[0, +\infty)$:

| $x$ | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $P'(x)$ | $0$ | $+$ | $0$ | $+$ | |
| $P(x)$ | $P(0)$ | $\nearrow$ | $P(2)$ | $\nearrow$ | $+\infty$ |

Từ đó suy ra: $P(x)$ có $4$ nghiệm thực không âm $\Leftrightarrow$ hoặc $0$ là nghiệm bội $4$ của $P(x)$ hoặc $2$ là nghiệm bội $4$ của $P(x)$ $\Rightarrow$ hoặc $0$ là nghiệm bội $3$ của $P'(x)$ hoặc $2$ là nghiệm bội $3$ của $P'(x)$. Tuy nhiên, những điều này không thể xảy ra (xem $(*)$).

Vậy, dấu "$=$" ở bất đẳng thức của đề bài xảy ra $\Leftrightarrow a = b = c = d = 1$.
