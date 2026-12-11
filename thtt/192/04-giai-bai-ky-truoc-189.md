---
layout: thtt_article
title: "Giải bài kỳ trước (T1/189 – T10/189, L1/189 – L2/189)"
slug: "04-giai-bai-ky-truoc-189"
section: "Giải bài kỳ trước"
author: "Tòa soạn & Bạn đọc"
issue: 192
month: "6"
year: 1993
magazine_pages: "6–10"
lang: vi
permalink: /thtt/192/04-giai-bai-ky-truoc-189/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu mục Giải bài kỳ trước">
</figure>

## Bài T1/189
*Chứng minh rằng số $N = \dfrac{5^{125} - 1}{5^{25} - 1}$ là hợp số.*

**Lời giải** *(theo Đào Duy Vinh, 9E chuyên toán, Ba Đình, Bỉm Sơn, Thanh Hóa và nhiều bạn khác)*:

Đặt $5^{25} = a$, khi đó:
$$\begin{aligned}
N &= \frac{a^5 - 1}{a - 1} = a^4 + a^3 + a^2 + a + 1 \\
  &= (a^4 + 9a^2 + 1 + 6a^3 + 6a + 2a^2) - (5a^3 + 10a^2 + 5a) \\
  &= (a^2 + 3a + 1)^2 - 5a(a^2 + 2a + 1) \\
  &= (a^2 + 3a + 1)^2 - \big[5^{13}(a + 1)\big]^2 \\
  &= \big[a^2 + 3a + 1 + 5^{13}(a + 1)\big]\big[a^2 + 3a + 1 - 5^{13}(a + 1)\big].
\end{aligned}$$

$N$ là tích của hai số nguyên lớn hơn $1$. Vậy $N$ là hợp số.

*Nhận xét (Tố Nguyên):* Nhiều bạn học sinh ở Hà Đông (Hà Tây) và trường Trưng Vương (Hà Nội) cũng gửi lời giải tốt cho bài toán này.

## Bài T2/189
*Tìm nghiệm nguyên của phương trình:*
$$x^2 = y(y + 1)(y + 2)(y + 3).$$

**Lời giải** *(dựa theo Bùi Quang Minh, 8A1, PTCS Giảng Võ II, Hà Nội)*:

Đặt $a = y^2 + 3y$. Ta có:
$$x^2 = y(y + 3)(y + 1)(y + 2) = (y^2 + 3y)(y^2 + 3y + 2) = a(a + 2) = a^2 + 2a.$$
Nếu $a > 0$ thì $a^2 < x^2 < (a + 1)^2$, suy ra $x^2$ không chính phương và không phải là nghiệm.
Vậy $a \le 0$, hay $y^2 + 3y \le 0 \Leftrightarrow -3 \le y \le 0$, tức là $y \in \{0, -1, -2, -3\}$.
Thay vào phương trình, được $4$ nghiệm: $(x, y) \in \{(0, 0), (0, -1), (0, -2), (0, -3)\}$.

*Nhận xét (Đặng Viễn):* Các bạn giải đều đúng trừ một vài trường hợp bị sót nghiệm, tuy nhiên còn nhiều bạn trình bày chưa ngắn gọn. Tòa soạn ghi nhận các lời giải tốt từ học sinh các trường Giảng Võ II, PTNK Mari Quyri (Hà Nội), Lam Sơn (Thanh Hóa), Tây Sơn (Thái Bình).

## Bài T3/189
*Tam giác $ABC$ có ba góc nhọn. $AD, BE, CF$ là các đường cao. Lấy $M$ trên đoạn $FD$, lấy $N$ trên tia $DE$ sao cho $\widehat{MAN} = \widehat{BAC}$. Chứng minh rằng $AM$ là phân giác của góc $\widehat{NMF}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/fig-t3-189.svg' | relative_url }}" alt="Hình vẽ bài T3/189">
  <figcaption>Hình vẽ bài T3/189</figcaption>
</figure>

**Lời giải:**

Ta có $\widehat{BFH} + \widehat{HDB} = 180^\circ$ nên tứ giác $BFHD$ nội tiếp được trong đường tròn $\Rightarrow \widehat{B_1} = \widehat{D_1}$ (1).

Tương tự tứ giác $CDHE$ nội tiếp $\Rightarrow \widehat{D_2} = \widehat{C_1}$ (2).

Tứ giác $BFEC$ có $F$ và $E$ cùng nhìn đoạn $BC$ dưới góc vuông nên cũng nội tiếp được. Suy ra $\widehat{B_1} = \widehat{C_1}$ (3). Từ (1), (2) và (3) ta có $\widehat{D_1} = \widehat{D_2}$.

Gọi $I$ là điểm đối xứng của $M$ qua $DA$ ta có ngay $I \in DE$. Do đó $AD$ là trung trực của $MI$.

Do $\begin{cases} MI \perp AD \\ AD \perp BC \end{cases} \Rightarrow MI \parallel BC$. Từ đó $\widehat{NIx} = \widehat{NDC}$ (4).

Lại có tứ giác $ABDE$ nội tiếp (vì $E, D$ cùng nhìn $AB$ dưới góc vuông) nên $\widehat{NDC} = \widehat{BAC}$ (5).

Mà $\widehat{BAC} = \widehat{MAN}$ (gt) (6).

Từ (4), (5) và (6) cho ta $\widehat{NIx} = \widehat{MAN}$ tức tứ giác $AMIN$ nội tiếp.

Suy ra $\widehat{AMN} = \widehat{AIN} = \widehat{A_2} + \widehat{D_2} = \widehat{A_1} + \widehat{D_1} = \widehat{FMA}$.

Vậy $\widehat{FMA} = \widehat{AMN}$ (đpcm).

*Nhận xét (Vũ Kim Thủy):* Rất nhiều bạn ở Hà Nội, Nam Định, Thanh Hóa, Huế, Quảng Nam – Đà Nẵng và Nha Trang đã giải tốt bài toán này.

## Bài T4/189
*Cho $a$ là số tự nhiên ($a > 1$). Chứng minh rằng nếu $a^{1992}$ và $a$ có $k$ chữ số tận cùng giống nhau ($k \ge 1$) thì $a^2$ và $a$ cũng có $k$ chữ số tận cùng giống nhau. Hãy chỉ ra một số $n > 2$ để khi thay $1992$ bởi $n$ thì bài toán sẽ không đúng.*

**Lời giải** *(của bạn Nguyễn Việt Linh, 9A PTCS Hồng Bàng, Hải Phòng)*:

Ta có $a^{1992} - a = (a^2 - a)(a^{1990} + a^{1989} + \dots + 1)$ (1).

Đặt $A = a^{1990} + \dots + 1$. Dễ thấy $A$ là số lẻ (có $1991$ số hạng đồng dư nhau theo $\bmod 2$ hoặc $a$ chẵn thì $A \equiv 1 \pmod 2$), nên $A \not\vdots 2$ (2).

Ta chứng minh $A \not\vdots 5$. Giả sử $a \equiv r \pmod 5$:
- Với $r = 0$ thì $A \equiv 1 \pmod 5$.
- Với $r = 1$ thì $A \equiv 1991 \equiv 1 \pmod 5$.
- Với $r = -1, \pm 2$: Vì $r^4 \equiv 1 \pmod 5$ nên
$$a^{1991} - 1 \equiv r^{1991} - 1 \equiv r^3 - 1 \not\equiv 0 \pmod 5.$$
Suy ra $A \not\equiv 0 \pmod 5$.

Vậy trong mọi trường hợp $A \not\vdots 5$.

Kết hợp với (2) ta có $(A, 10) = 1$. Vậy từ (1) suy ra $a^{1992} - a \;\vdots\; 10^k$ kéo theo $a^2 - a \;\vdots\; 10^k$.

Kết luận của bài toán không đúng nếu thay $1992$ bằng số $n = 3$. Khi đó $9^3$ có tận cùng là $9$ nhưng $9^2$ tận cùng là $1$.

*Nhận xét (Đặng Hùng Thắng):* Bài này tuy xếp vào phần dành cho PTTH nhưng được rất nhiều bạn PTCS gửi lời giải tốt. Có một số lời giải sai khi cho rằng nếu $A \not\vdots 10$ thì $a^{1992} - a \;\vdots\; 10^k$ kéo theo $a^2 - a \;\vdots\; 10^k$. Bạn Nguyễn Thị Hải Yến còn dùng định lý Ơle chứng minh được bài toán đúng khi thay $1992$ bởi một số $n$ chẵn sao cho $n - 1 \not\vdots 5$; các bạn hãy tự chứng minh rằng đó cũng là tất cả các số $n$ để bài toán đúng với mọi $a$.

## Bài T5/189
*Xét dãy số dương tiến $a_1, a_2, a_3, \dots, a_{1992}$ trong đó $a_{1992} < 1$. Hãy so sánh:*
$$\log_{\frac{1}{1991}}(a_1 + a_2 + a_3 + \dots + a_{1991}) \quad \text{với} \quad \log_{\frac{1}{1992}}(a_1 + a_2 + a_3 + \dots + a_{1992}).$$

**Lời giải** *(dựa theo Phùng Sơn Lâm, 11T Phan Bội Châu, Nghệ An)*:

Ta chứng minh bài toán tổng quát: *Với $n \ge 2$ và $0 < a_1 < a_2 < a_3 < \dots < a_n < a_{n+1} < 1$ thì*
$$\log_{\frac{1}{n}}(a_1 + a_2 + \dots + a_n) > \log_{\frac{1}{n+1}}(a_1 + a_2 + \dots + a_{n+1}).$$

Thật vậy, đặt $s = \dfrac{1}{n}(a_1 + a_2 + \dots + a_n)$. Do $0 < a_1 < a_2 < \dots < a_n < a_{n+1} < 1$ nên $0 < s < a_{n+1} < 1$, ta có:
$$\log_{\frac{1}{n+1}}(a_1 + a_2 + \dots + a_{n+1}) < \log_{\frac{1}{n+1}}(ns + s). \tag{1}$$
Mà (1) là hệ quả của (2) sau đây:
$$\begin{aligned}
\log_{\frac{1}{n}}(ns) > \log_{\frac{1}{n+1}}\big((n+1)s\big) &\iff -1 - \log_n s > -1 - \log_{n+1} s \\
&\iff \log_{n+1} s - \log_n s > 0 \\
&\iff \log_{n+1} s \cdot \big(1 - \log_n(n+1)\big) > 0. \tag{3}
\end{aligned}$$
Do $n \ge 2$ và $0 < s < 1$ nên $\log_{n+1} s < 0$ và $1 - \log_n(n+1) < 0$, và (3) đúng. Suy ra bài toán tổng quát đã được chứng minh, và ta có đpcm.

*Nhận xét (Đặng Viễn):* Các bạn đều giải đúng và trình bày chặt chẽ, một số lời giải tiêu biểu đến từ các trường chuyên Thái Bình và Lam Sơn (Thanh Hóa).

## Bài T6/189
*Xét các số thực không âm $x, y$ thỏa mãn $x^3 + y^3 \le 1$ (*). Tìm giá trị lớn nhất của biểu thức:*
$$f(x, y) = 2\sqrt{x} + \sqrt{y}.$$

**Lời giải:**

**Cách 1** *(của nhiều bạn)*: Áp dụng bất đẳng thức Bunhiacôpxki mở rộng cho hai bộ số $(\sqrt{x}, \sqrt[5]{2}, \sqrt[5]{2}, \sqrt[5]{2}, \sqrt[5]{2}, \sqrt[5]{2})$ và $(\sqrt{y}, 1, 1, 1, 1, 1)$ ta được:
$$(2\sqrt{x} + \sqrt{y})^6 \le (\sqrt[5]{64} + 1)^5(x^3 + y^3) \le (\sqrt[5]{64} + 1)^5 \quad (\text{do (*) và } \sqrt[5]{64} + 1 > 0)$$
$$\Rightarrow f(x, y) \le \sqrt[6]{(\sqrt[5]{64} + 1)^5}.$$
Dấu "$=$" đạt được khi và chỉ khi:
$$\begin{cases} \sqrt{x} : \sqrt[5]{2} = \sqrt{y} : 1 \\ x^3 + y^3 = 1 \end{cases} \iff \begin{cases} x = \dfrac{\sqrt[5]{4}}{\sqrt[3]{\sqrt[5]{64} + 1}}, \\ y = \dfrac{1}{\sqrt[3]{\sqrt[5]{64} + 1}}. \end{cases}$$
Vậy $\max f(x, y) = \sqrt[6]{(\sqrt[5]{64} + 1)^5}$.

**Cách 2** *(của nhiều bạn ở Bắc Thái, Hà Nội, Hà Tây, Thái Bình, Nghệ An, Bình Thuận, Quảng Nam, Cần Thơ)*: Từ giả thiết của bài ra dễ thấy $0 \le x \le 1$ và với mỗi $x \in [0, 1]$ thì $0 \le y \le \sqrt[3]{1 - x^3}$. Do đó với mỗi $x \in [0, 1]$ ta có:
$$f(x, y) \le 2\sqrt{x} + \sqrt[6]{1 - x^3}.$$
Dấu "$=$" xảy ra $\Leftrightarrow y = \sqrt[3]{1 - x^3}$. Bằng cách khảo sát hàm số $g(x) = 2\sqrt{x} + \sqrt[6]{1 - x^3}$ trên $[0, 1]$ ta được:
$$\max_{0 \le x \le 1} g(x) = g\!\left(\frac{\sqrt[5]{4}}{\sqrt[3]{\sqrt[5]{64} + 1}}\right) = \sqrt[6]{(\sqrt[5]{64} + 1)^5}.$$
Từ đó suy ra $f(x, y) \le \sqrt[6]{(\sqrt[5]{64} + 1)^5}$, dấu "$=$" đạt được tại $x, y$ như trên.

*Nhận xét (Nguyễn Khắc Minh):*
1. Nhắc lại bất đẳng thức Bunhiacôpxki mở rộng: Giả sử với mỗi $i = 1, 2, \dots, n$, $a_i, b_i, \dots, f_i$ là $m$ số không âm. Khi đó:
$$(a_1 b_1 \dots f_1 + a_2 b_2 \dots f_2 + \dots + a_n b_n \dots f_n)^m \le (a_1^m + \dots + a_n^m)(b_1^m + \dots + b_n^m)\cdots(f_1^m + \dots + f_n^m).$$
Dấu "$=$" xảy ra $\Leftrightarrow a_1 : b_1 : \dots : f_1 = a_2 : b_2 : \dots : f_2 = \dots = a_n : b_n : \dots : f_n$.
2. Một số bạn dùng bất đẳng thức Hơnđơ (Hölder) và hàm bổ trợ Lagrăng cho lời giải đúng.
3. Nhiều bạn giải sai do xét không đúng khả năng xảy ra dấu "$=$" trong các bất đẳng thức đưa ra.

## Bài T7/189
*Cho $\mathbb{R}^+$ là tập hợp các số thực không âm, $a$ và $b$ là hai số thực dương. Tìm tất cả các hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn*
$$f(f(x)) + af(x) = b(a + b)x, \quad \forall x \in \mathbb{R}^+.$$

**Lời giải** *(của nhiều bạn ở ĐHSP HN1, ĐHTH Hà Nội và Nguyễn Huệ, Hà Tây)*:

Cố định $x \in \mathbb{R}^+$. Xét dãy $(u_n)$ như sau: $u_0 = x, u_1 = f(x), \dots, u_{n+1} = f(u_n)$.

Từ điều kiện bài toán với $x = u_n$ ta được:
$$u_{n+2} + a u_{n+1} = b(a + b)u_n. \tag{1}$$
Phương trình đặc trưng của dãy (1) là $y^2 + ay - b(a + b) = 0$ có hai nghiệm phân biệt $y_1 = b$, $y_2 = -(a + b)$. Do đó $u_n$ có dạng:
$$u_n = c_1 b^n + c_2 (-1)^n (a + b)^n = (a + b)^n \left[ c_1 \left(\frac{b}{a + b}\right)^n + c_2 (-1)^n \right].$$
Vì $\lim\limits_{n \to \infty} c_1 \left(\dfrac{b}{a + b}\right)^n = 0$ do đó:
- Nếu $c_2 > 0$ thì $u_n < 0$ nếu $n$ lẻ và đủ lớn.
- Nếu $c_2 < 0$ thì $u_n < 0$ nếu $n$ chẵn và đủ lớn.

Vì $u_n \ge 0$ do đó ta phải có $c_2 = 0$. Vậy $u_n = c_1 b^n$. Đặc biệt $u_1 = f(x) = c_1 b$, $u_0 = x = c_1$. Do đó $f(x) = bx$.

Thử lại rõ ràng hàm $f(x) = bx$ thỏa mãn điều kiện bài toán.

*Nhận xét (Đặng Hùng Thắng):* Có một số bạn giải sai khi cho rằng $f(x)$ có dạng một đa thức rồi lý luận để đó là đa thức bậc $1$. Nên nhớ rằng không phải hàm số nào cũng có dạng một đa thức.

## Bài T8/189
*Cho dãy hữu hạn các số thực $x_1, x_2, \dots, x_n$ ($n \ge 4$) có các số hạng đôi một khác nhau. Lấy ra khỏi dãy $4$ số hạng bất kỳ rồi lại xếp chúng vào các vị trí đó, nhưng theo thứ tự ngược lại. Với dãy mới nhận được lại làm như thế, v.v... Hỏi bằng cách đó ta có thể nhận được dãy $x_n, x_{n-1}, \dots, x_2, x_1$ hay không?*

**Lời giải:**

Quy ước nói hai số hạng $x_i, x_j$ ($i \neq j$; $i, j \in \{1, 2, \dots, n\}$) tạo thành một *cặp số đẹp* nếu $i < j$ và $x_i$ đứng trước $x_j$ trong dãy số.

Xét dãy số $A: x_{i_1}, x_{i_2}, \dots, x_{i_n}$ với $(i_1, i_2, \dots, i_n)$ là một hoán vị của $(1, 2, \dots, n)$. Giả sử $A'$ là dãy số nhận được từ dãy $A$ bằng cách lấy đúng hai số hạng đứng cạnh nhau và đổi chỗ của chúng cho nhau. Khi đó, số cặp số đẹp của $A$ sẽ hơn hoặc kém số cặp số đẹp của $A'$ đúng $1$ đơn vị. Từ đó suy ra sau một số chẵn lần thực hiện liên tiếp việc đổi chỗ hai số hạng đứng cạnh nhau trong dãy, từ dãy $A$ ta sẽ nhận được dãy $A^*$ có số cặp số đẹp cùng tính chẵn lẻ với số cặp số đẹp của $A$ (1).

Dễ thấy, mỗi lần thực hiện việc đổi chỗ $4$ số hạng trong dãy, như đề bài đã cho, có thể thay bằng việc thực hiện một số chẵn lần phép đổi chỗ hai số hạng đứng cạnh nhau *(vì nghịch đảo $4$ phần tử gồm $2$ phép chuyển vị rời nhau, mỗi chuyển vị là tích một số lẻ phép đổi chỗ kề nhau nên tổng là số chẵn)*. Kết hợp với (1) suy ra: sau một số bất kỳ lần thực hiện liên tiếp phép đổi chỗ các số hạng như đề bài đã cho, đối với dãy $x_1, x_2, \dots, x_n$ ta luôn nhận được dãy có số cặp số đẹp cùng tính chẵn lẻ với số cặp số đẹp của dãy $x_1, x_2, \dots, x_n$ (2).

Ký hiệu $s(x_{i_1}, x_{i_2}, \dots, x_{i_n})$ là số cặp số đẹp của dãy $x_{i_1}, x_{i_2}, \dots, x_{i_n}$. Ta có:
$$s(x_1, x_2, \dots, x_n) = \frac{n(n - 1)}{2}, \qquad s(x_n, x_{n-1}, \dots, x_2, x_1) = 0.$$
Từ đó, kết hợp với (2), suy ra: bằng cách thực hiện liên tiếp phép đổi chỗ của đề bài, từ dãy $x_1, x_2, \dots, x_n$ ta sẽ nhận được dãy $x_n, \dots, x_2, x_1$ chỉ khi
$$\frac{n(n - 1)}{2} \;\vdots\; 2 \iff n(n - 1) \;\vdots\; 4 \iff n = 4k \text{ hoặc } n = 4k + 1 \ (k \in \mathbb{N}^*).$$

- Với $n = 4k$, ta có dãy $x_1, x_2, \dots, x_{2k}, x_{2k+1}, \dots, x_{4k-1}, x_{4k}$. Thực hiện liên tiếp phép đổi chỗ của bài ra lần lượt cho các bộ $4$ số $(x_1, x_2, x_{4k-1}, x_{4k})$, $(x_3, x_4, x_{4k-3}, x_{4k-2})$, $\dots$, $(x_{2k-1}, x_{2k}, x_{2k+1}, x_{2k+2})$, từ dãy ban đầu ta sẽ được dãy $x_{4k}, x_{4k-1}, \dots, x_2, x_1$.
- Với $n = 4k + 1$, ta có dãy $x_1, x_2, \dots, x_{2k}, x_{2k+1}, x_{2k+2}, \dots, x_{4k+1}$. Thực hiện liên tiếp phép đổi chỗ của bài ra lần lượt cho các bộ $4$ số $(x_1, x_2, x_{4k}, x_{4k+1})$, $(x_3, x_4, x_{4k-2}, x_{4k-1})$, $\dots$, $(x_{2k-1}, x_{2k}, x_{2k+2}, x_{2k+3})$, từ dãy ban đầu ta sẽ được dãy $x_{4k+1}, x_{4k}, \dots, x_{2k+2}, x_{2k+1}, x_{2k}, \dots, x_2, x_1$.

Vậy bài toán có câu trả lời khẳng định khi và chỉ khi $n = 4k$ hoặc $n = 4k + 1$ ($k \in \mathbb{N}^*$).

*Nhận xét (Nguyễn Khắc Minh):* Rất ít bạn gửi lời giải cho bài toán; một số lời giải tốt đến từ học sinh ĐHSP I Hà Nội, ĐHTH Hà Nội, Nguyễn Huệ (Hà Tây), Lam Sơn (Thanh Hóa) và Phan Bội Châu (Nghệ An).

## Bài T9/189
*Gọi $O$ là tâm đường tròn ngoại tiếp tam giác không vuông $ABC$. Chứng minh rằng:*
$$(\tan A + \tan B)\overrightarrow{OC} + (\tan B + \tan C)\overrightarrow{OA} + (\tan C + \tan A)\overrightarrow{OB} = \vec{0}.$$

**Lời giải:**

Do tam giác $ABC$ không vuông nên điều cần phải chứng minh tương đương với:
$$\sin 2A \cdot \overrightarrow{OA} + \sin 2B \cdot \overrightarrow{OB} + \sin 2C \cdot \overrightarrow{OC} = \vec{0}.$$
Gọi vế trái là $\vec{v}$ thì:
$$\begin{aligned}
\vec{v} \cdot \overrightarrow{OC} &= (\overrightarrow{OC}\sin 2C + \overrightarrow{OA}\sin 2A + \overrightarrow{OB}\sin 2B) \cdot \overrightarrow{OC} \\
&= R^2(\sin 2C + \sin 2A \cos 2B + \sin 2B \cos 2A) \\
&= R^2\big[\sin 2C + \sin(2A + 2B)\big] = 0.
\end{aligned}$$
Tương tự $\vec{v} \cdot \overrightarrow{OB} = 0$, mà $\overrightarrow{OC}$ và $\overrightarrow{OB}$ không cùng phương nên $\vec{v} = \vec{0}$.

*Nhận xét (Lê Thống Nhất):* Hầu hết các bạn gửi lời giải đúng. Ngoài cách trên, các bạn còn đi theo ba hướng nữa:
1. Dựa vào bổ đề: *"Nếu $H$ là trực tâm của tam giác không vuông $ABC$ thì $\tan A \cdot \overrightarrow{HA} + \tan B \cdot \overrightarrow{HB} + \tan C \cdot \overrightarrow{HC} = \vec{0}$."*
2. Đặt các véctơ $\overrightarrow{OA_1} = \overrightarrow{OM}\tan A$; $\overrightarrow{OB_1} = \overrightarrow{ON}\tan B$; $\overrightarrow{OC_1} = \overrightarrow{OP}\tan C$ (với $M, N, P$ lần lượt là trung điểm của $BC, CA, AB$). Sử dụng phép quay tâm $O$, góc quay $90^\circ$ theo chiều kim đồng hồ thì $\overrightarrow{OA_1} \mapsto \overrightarrow{OA_2}, \overrightarrow{OB_1} \mapsto \overrightarrow{OB_2}, \overrightarrow{OC_1} \mapsto \overrightarrow{OC_2}$ và
$$\vec{v}' = \overrightarrow{OA_2} + \overrightarrow{OB_2} + \overrightarrow{OC_2} = \overrightarrow{MB} + \overrightarrow{PA} + \overrightarrow{NC} = \frac{1}{2}(\overrightarrow{CB} + \overrightarrow{BA} + \overrightarrow{AC}) = \vec{0}.$$
Qua phép quay trên thì $\vec{v} \mapsto \vec{v}'$ với $\vec{v} = \overrightarrow{OA_1} + \overrightarrow{OB_1} + \overrightarrow{OC_1} \Rightarrow \vec{v} = \vec{0}$. Mà
$$2\vec{v} = 2\overrightarrow{OM}\tan A + 2\overrightarrow{ON}\tan B + 2\overrightarrow{OP}\tan C = (\overrightarrow{OB} + \overrightarrow{OC})\tan A + (\overrightarrow{OA} + \overrightarrow{OC})\tan B + (\overrightarrow{OA} + \overrightarrow{OB})\tan C,$$
từ đó suy ra điều phải chứng minh.
3. Dựa vào kết quả của bài T9/182.

Hai sai lầm cần tránh: (1) Với $\vec{a}, \vec{b}, \vec{c}$ bất kỳ thì $(\vec{a} \cdot \vec{b})\vec{c} = \vec{a}(\vec{b} \cdot \vec{c})$ (sai!); (2) Vì $\vec{a} \cdot \vec{b} = 0$ mà $\vec{b} \neq \vec{0}$ nên $\vec{a} = \vec{0}$ (sai!).

## Bài T10/189
*Cho tứ diện $OABC$ có tam diện đỉnh $O$ là tam diện vuông. $OH$ là đường cao của tứ diện. Đặt $A = \widehat{CAB}$, $B = \widehat{ABC}$, $C = \widehat{BCA}$, $\alpha = \widehat{AOH}$, $\beta = \widehat{BOH}$, $\gamma = \widehat{COH}$. Chứng minh rằng:*
$$\frac{\sin^2 \alpha}{\sin 2A} = \frac{\sin^2 \beta}{\sin 2B} = \frac{\sin^2 \gamma}{\sin 2C}.$$

**Lời giải:**

**Cách 1:** Các bạn có thể chứng minh được ngay $H$ là trực tâm tam giác $ABC$ và tam giác này là tam giác nhọn. Gọi $A_1$ là hình chiếu vuông góc của $O$ lên $BC$, ta có tam giác $AOA_1$ vuông tại $O$ và $OH$ là đường cao nên:
$$\sin^2 \alpha = \frac{AH^2}{OA^2} = \frac{AH^2}{AH \cdot AA_1} = \frac{AH}{AA_1}. \tag{1}$$
Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $ABC$ và $M$ là trung điểm của $BC$ thì $2IM = AH$ và $A = \widehat{BAC} = \widehat{BIM}$. Do đó:
$$\sin 2A = 2\sin A \cos A = \frac{2BM \cdot IM}{IB^2} = \frac{BC \cdot AH}{2R^2}. \tag{2}$$
Từ (1), (2) ta có: $\dfrac{\sin^2 \alpha}{\sin 2A} = \dfrac{R^2}{S}$ với $S$ là diện tích tam giác $ABC$. Do sự bình đẳng của các cặp $(\alpha, A)$, $(\beta, B)$, $(\gamma, C)$ nên tương tự ta có $\dfrac{\sin^2 \beta}{\sin 2B} = \dfrac{R^2}{S}$, $\dfrac{\sin^2 \gamma}{\sin 2C} = \dfrac{R^2}{S}$. Từ đó suy ra điều phải chứng minh.

**Cách 2:** Nối $CH$ cắt $AB$ tại $N$ thì
$$AH = \frac{AN}{\sin \widehat{AHN}} = \frac{AN}{\sin B} = \frac{AC \cos A}{\sin B} = \frac{b \cos A}{\sin B}. \tag{1}$$
Áp dụng định lý Pitago liên tiếp ta có:
$$AO^2 = \frac{1}{2}(AC^2 + AB^2 - BC^2) = bc \cos A. \tag{2}$$
Từ (1), (2) ta có:
$$\frac{\sin^2 \alpha}{\sin 2A} = \frac{AH^2}{AO^2 \cdot \sin 2A} = \frac{b^2 \cos^2 A}{\sin^2 B \cdot \sin 2A \cdot bc \cos A} = \frac{b}{2c \sin^2 B \cdot \sin A} = \frac{1}{2\sin A \sin B \sin C}.$$
Tương tự $\dfrac{\sin^2 \beta}{\sin 2B} = \dfrac{1}{2\sin A \sin B \sin C}$ và $\dfrac{\sin^2 \gamma}{\sin 2C} = \dfrac{1}{2\sin A \sin B \sin C}$. Từ đó suy ra điều phải chứng minh (với $AC = b, AB = c, BC = a$).

*Nhận xét (Lê Thống Nhất):* Tất cả các bạn gửi lời giải về đều giải đúng, theo hai hướng chính: (1) chứng minh $\dfrac{\sin^2 \alpha}{\sin 2A}$ bằng một biểu thức đối xứng như $\dfrac{R^2}{S}$, $\dfrac{1}{2\sin A\sin B\sin C}$, $\dfrac{\sin^2\alpha + \sin^2\beta + \sin^2\gamma}{\sin 2A + \sin 2B + \sin 2C}$, $\dfrac{a^2b^2c^2}{16S^3}$, $\dfrac{OH^2 \cdot R \cdot AB \cdot BC \cdot CA}{OA^2 \cdot OB^2 \cdot OC^2}$, $\dfrac{(a^2+b^2)(b^2+c^2)(c^2+a^2)}{2(a^2b^2+b^2c^2+c^2a^2)^{3/2}}$; hoặc (2) biến đổi tương đương trực tiếp.

## Bài L1/189
*Một sợi dây mềm đồng chất chiều dài $l$ đặt nằm thẳng trên một mặt bàn nằm ngang sao cho một đoạn dài $l_0$ của dây buông thõng ngoài mép bàn. Trong trường hợp ma sát giữa sợi dây và mặt bàn không đáng kể, hãy tính vận tốc của đầu dưới sợi dây khi đầu trên của nó bắt đầu rời khỏi mép bàn.*

**Lời giải:**

Vì sợi dây chuyển động không ma sát dưới tác dụng của trọng lực và vì phản lực pháp tuyến của mặt bàn lên sợi dây không thực hiện công nên cơ năng của sợi dây bảo toàn: $E_{\text{đầu}} = E_{\text{cuối}}$ (1).

Gọi $v$ là vận tốc của sợi dây tại lúc đầu trên của nó bắt đầu rời khỏi mép bàn và lấy gốc thế năng ở mức ngang với mặt bàn, ta có:
$$E_{\text{đầu}} = \text{thế năng của đoạn dây dài } l_0 = -\frac{m l_0}{l} g \cdot \frac{l_0}{2} = -\frac{m l_0^2 g}{2l}, \tag{2}$$
$$E_{\text{cuối}} = \text{động năng của cả sợi dây} + \text{thế năng của cả sợi dây} = \frac{1}{2}mv^2 - mg\frac{l}{2}. \tag{3}$$
Thay (2) và (3) vào (1), ta có:
$$v = \sqrt{\frac{g(l^2 - l_0^2)}{l}}.$$

*Nhận xét (M.T):* Có $25$ em gửi bài giải, trong đó $19$ em giải đúng, đặc biệt là em Nguyễn Trung Dũng lớp 10 chuyên Lý trường Quốc học Thừa Thiên – Huế có lời giải tốt.

## Bài L2/189
*Sáu ampe kế giống hệt nhau mắc với điện trở $R = 0{,}8\,\Omega$ theo sơ đồ như trên hình vẽ. Đặt vào hai đầu đoạn mạch $AB$ hiệu điện thế $U$, người ta thấy ampe kế $A$ chỉ $I = 5\,\text{A}$, ampe kế $A_1$ chỉ $I_1 = 2\,\text{A}$. Tìm số chỉ các ampe kế $A_2, A_3, A_4$ và $A_5$. Tìm điện trở của ampe kế và hiệu điện thế $U$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/fig-l2-189.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/189">
  <figcaption>Sơ đồ mạch điện bài L2/189</figcaption>
</figure>

**Lời giải:**

Các dòng điện có chiều như hình vẽ. Gọi $r$ là điện trở của ampe kế. Ta có:
$$I_2 = I - I_1 = 5 - 2 = 3\,\text{A}.$$
(Do đó $U_{CD} = U_{ED} - U_{EC} = I_2 r - I_1 r > 0$ và dòng điện $I_5$ chạy từ $C$ đến $D$ như trên hình vẽ.)
$$U_{CD} = (I_2 - I_1)r = I_5 r \Rightarrow I_5 = I_2 - I_1 = 3 - 2 = 1\,\text{A}.$$
Ta có:
$$I_4 = I_2 + I_5 = 3 + 1 = 4\,\text{A}, \qquad I_3 = I_1 - I_5 = 2 - 1 = 1\,\text{A}.$$
Ngoài ra $U_{CB} = U_{CD} + U_{DB} \Rightarrow I_3(R + r) = I_5 r + I_4 r \Rightarrow 1 \cdot (0{,}8 + r) = 1 \cdot r + 4r \Rightarrow r = 0{,}2\,\Omega$.

Cuối cùng:
$$U_{AB} = U_{AE} + U_{EC} + U_{CB} = Ir + I_1 r + (R + r)I_3 = 5 \cdot 0{,}2 + 2 \cdot 0{,}2 + (0{,}8 + 0{,}2)\cdot 1 = 2{,}4\,\text{V}.$$

*Nhận xét (M.T):* Có $86$ em gửi bài giải, trong đó $75$ em có lời giải tốt đến từ các trường PTCS ở Hà Nội, Thái Bình và Thừa Thiên – Huế.
