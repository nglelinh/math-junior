---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/135 – Bài 10/135)"
slug: "04-giai-bai-ky-truoc-135"
section: "Giải bài kỳ trước"
issue: 138
month: "7–8"
year: 1984
magazine_pages: "5–9"
lang: vi
permalink: /thtt/138/04-giai-bai-ky-truoc-135/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/138/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/135

**Đề bài.** Chứng minh rằng nếu số $N$ bằng tổng bình phương của $1984$ số nguyên thì số $1984N$ bằng tổng bình phương của $992 \cdot 1983 + 1$ số nguyên.

**Lời giải** *(của các bạn Trần Quân, Lâm Tùng Giang, Nguyễn Hùng Sơn — 10CT Phan Châu Trinh, Quảng Nam – Đà Nẵng).*

Ta chứng minh bài toán tổng quát: Nếu $N$ là tổng bình phương của $n$ số nguyên thì $nN$ là tổng bình phương của $\dfrac{n(n-1)}{2} + 1$ số nguyên.

Thật vậy, đặt $N = a_1^2 + a_2^2 + \dots + a_n^2$ ($a_i$ nguyên). Khi đó:

$$\begin{aligned}
nN &= na_1^2 + na_2^2 + \dots + na_n^2 \\
&= (a_1^2 + a_2^2 + \dots + a_n^2 + 2a_1a_2 + \dots + 2a_{n-1}a_n) \\
&\quad + \left[(a_1^2 - 2a_1a_2 + a_2^2) + \dots + (a_1^2 - 2a_1a_n + a_n^2)\right] \\
&\quad + \left[(a_2^2 - 2a_2a_3 + a_3^2) + \dots + (a_2^2 - 2a_2a_n + a_n^2)\right] + \dots \\
&\quad + \left[(a_{n-1}^2 - 2a_{n-1}a_n + a_n^2)\right] \\
&= (a_1 + a_2 + \dots + a_n)^2 + \left[(a_1 - a_2)^2 + \dots + (a_1 - a_n)^2\right] \\
&\quad + \left[(a_2 - a_3)^2 + \dots + (a_2 - a_n)^2\right] + \dots + (a_{n-1} - a_n)^2,
\end{aligned}$$

là tổng bình phương của $1 + (n - 1) + (n - 2) + \dots + 1 = 1 + \dfrac{n(n-1)}{2}$ số nguyên (đpcm).

Áp dụng $n = 1984$ ta có lời giải bài toán đã cho. *(Đ.B.K.)*

## Bài 2/135

**Đề bài.** Trong một cuộc đấu cờ, điểm của $n$ đấu thủ được ghi vào bảng vuông $n^2$ ô. Ô thứ $i \times j$ với $i \ne j$ là điểm của đấu thủ $i$ trong trận gặp đấu thủ $j$ (thắng: $1$, hòa: $1/2$ và thua là $0$ điểm). Các ô trên đường chéo chính ghi số $0$.

Chứng minh rằng nếu có thể cắt bảng vuông theo cột thành hai hình chữ nhật, mỗi hình chữ nhật chứa đúng $1/2$ tổng số điểm của mỗi đấu thủ, thì số $n$ người dự đấu là một số chính phương.

**Lời giải** *(của Trần Quân, lớp 10CT, Đà Nẵng).*

Giả sử đường cắt theo cột chia bảng vuông $n^2$ thành hai hình chữ nhật $n \times k$ và $n \times (n - k)$. Ta lại cắt ngang bảng vuông thành hai hình chữ nhật $k \times n$ và $(n - k) \times n$. Bảng vuông được chia thành 4 mảnh $A, B, C, D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/138/figures/fig-04-bai2-135.svg' | relative_url }}" alt="Bảng vuông n×n chia thành 4 mảnh A, B, C, D theo kích thước k và n-k">
  <figcaption>Phân chia bảng điểm thành 4 mảnh $A, B, C, D$</figcaption>
</figure>

Gọi tổng số điểm trong các ô của $A, B, C, D$ tương ứng là $T(A), T(B), T(C), T(D)$. Ta để ý rằng tổng số điểm của 2 ô $(i, j)$ và $(j, i)$ với $i \ne j$ luôn luôn bằng $1$. Vậy ta có tổng số điểm của bảng vuông là $\dfrac{n^2 - n}{2}$ và

$$T(A) = \frac{k^2 - k}{2}, \qquad T(D) = \frac{(n - k)^2 - (n - k)}{2}.$$

Theo giả thiết thì $T(A) = T(B)$ và $T(C) = T(D)$ nên

$$T(A) + T(D) = T(B) + T(C) = \frac{n^2 - n}{4},$$

hay

$$\frac{k^2 - k}{2} + \frac{(n - k)^2 - (n - k)}{2} = \frac{n^2 - n}{4},$$

nghĩa là $n = n^2 - 4nk + 4k^2 = (n - 2k)^2$. Điều phải chứng minh.

*Nhận xét:* Tất cả các bài giải gửi tới tòa soạn đều đúng. *(N.Đ.T.)*

## Bài 3/135

**Đề bài.** Hãy tìm tất cả các số nguyên tố $p$ thỏa mãn tính chất sau: với mọi $a, b$ nguyên: $a^2 + b^2 \mathrel{\vdots} p$ khi và chỉ khi $a \mathrel{\vdots} p$ và $b \mathrel{\vdots} p$.

**Lời giải.** Để giải bài toán, trước tiên ta hãy chứng minh bổ đề sau.

**Bổ đề (Định lý Fécma).** Nếu $p$ là số nguyên tố thì với mọi số tự nhiên $a$ ta có $(a^p - a) \mathrel{\vdots} p$.

*Chứng minh (quy nạp theo $a$):*
- $a = 1$: hiển nhiên. Bổ đề đúng.
- Giả sử bổ đề đúng với $a$, ta phải chứng minh bổ đề đúng với $a + 1$. Áp dụng nhị thức Niutơn:

$$(a + 1)^p - (a + 1) = a^p + C_p^1 a^{p-1} + \dots + C_p^{p-1} a + 1 - a - 1 = (a^p - a) + C_p^1 a^{p-1} + \dots + C_p^{p-1} a,$$

trong đó $C_p^k = \dfrac{p(p - 1)\dots(p - k + 1)}{1 \cdot 2 \cdots k} \mathrel{\vdots} p$ ($1 \le k < p$). Bổ đề được chứng minh.

Để giải bài toán, ta chỉ cần tìm tất cả các số nguyên tố $p$ sao cho: với mọi $a, b$ nguyên mà $a^2 + b^2 \mathrel{\vdots} p$ thì $a \mathrel{\vdots} p$ và $b \mathrel{\vdots} p$.

- $p = 2$ không thỏa mãn bài toán vì với $a, b$ lẻ ta có $a^2 + b^2 \mathrel{\vdots} 2$ nhưng $a, b \not\mathrel{\vdots} 2$.
- $p \ge 3$:
  - *Trường hợp $p = 4k + 1$:* Theo định lý Vin-xơn (bổ đề 3, bài 3/129) ta có $(p - 1)! + 1 \equiv 0 \pmod{p} \Rightarrow (4k)! + 1 \equiv 0 \pmod{p}$. Mặt khác:

    $$4k \equiv -1 \pmod{p}, \quad 4k - 1 \equiv -2 \pmod{p}, \quad \dots, \quad 2k + 1 \equiv -2k \pmod{p}$$

    $$\Rightarrow (4k)! + 1 = 1 \cdot 2 \cdots 2k \cdot (2k + 1) \cdots 4k + 1 \equiv [(2k)!]^2 + 1 \equiv 0 \pmod{p},$$

    nhưng $1 \not\mathrel{\vdots} p$. Vậy tất cả các số nguyên tố dạng $4k + 1$ đều không thỏa mãn điều kiện bài toán.

  - *Trường hợp $p = 4k + 3$:* Ta sẽ chứng minh bằng phản chứng $p$ thỏa mãn điều kiện của đầu bài. Giả sử có $a, b \in \mathbb{Z}$ sao cho $a^2 + b^2 \mathrel{\vdots} p$ nhưng chẳng hạn $a \not\mathrel{\vdots} p$, khi đó $b \not\mathrel{\vdots} p$. Theo bổ đề ta có:

    $$\begin{cases} a(a^{p-1} - 1) \mathrel{\vdots} p \iff a^{p-1} - 1 \mathrel{\vdots} p \\ b(b^{p-1} - 1) \mathrel{\vdots} p \iff b^{p-1} - 1 \mathrel{\vdots} p. \end{cases}$$

    Vậy $a^{p-1} + b^{p-1} - 2 \mathrel{\vdots} p$, hay

    $$(a^2)^{2k+1} + (b^2)^{2k+1} - 2 = (a^2 + b^2)A - 2 \mathrel{\vdots} p.$$

    Mà $a^2 + b^2 \mathrel{\vdots} p \Rightarrow 2 \mathrel{\vdots} p$: vô lý vì $p \ge 3$.

Vậy các số nguyên tố $p$ có dạng $4k + 3$ là những số phải tìm.

*Nhận xét:* Các bạn Nguyễn Việt Quang (10CT ĐHTH), Nguyễn Hồ Anh Nguyên (10CT Đà Nẵng), Lê Anh Sơn (10CT Phan Bội Châu) có lời giải tốt. *(P.T.H.)*

## Bài 4/135

**Đề bài.** Giả sử $A_1, A_2, \dots, A_n$ là các đỉnh một đa giác đều còn $O$ là điểm tùy ý bên trong của nó. Chứng minh rằng có ít nhất một góc $\widehat{A_i O A_j}$ thỏa mãn:

$$\pi\left(1 - \frac{1}{n}\right) \le \widehat{A_i O A_j} \le \pi.$$

**Lời giải** *(của nhiều bạn).*

Giả sử $A_1$ là đỉnh gần $O$ nhất. Các đường chéo $A_1A_k$ chia đa giác đều thành các tam giác $A_1A_kA_{k+1}$.

Nếu $O$ nằm trên cạnh của 1 tam giác nào đó thì bài toán được giải quyết vì khi đó sẽ có góc $\widehat{A_i O A_j} = \pi$. Giả sử $O$ nằm trong tam giác $A_1A_kA_{k+1}$. Khi đó $\widehat{A_1 O A_k} \le \pi$ và $\widehat{A_1 O A_{k+1}} \le \pi$. Mặt khác do $OA_1 \le OA_k$ và $OA_1 \le OA_{k+1}$ nên

$$\widehat{OA_kA_1} \le \widehat{OA_1A_k} \quad \text{và} \quad \widehat{OA_{k+1}A_1} \le \widehat{OA_1A_{k+1}}.$$

Mà $\widehat{OA_1A_k} + \widehat{OA_1A_{k+1}} = \widehat{A_kA_1A_{k+1}} = \dfrac{\pi}{n}$. Do đó:

$$\begin{aligned}
\widehat{A_1 O A_k} + \widehat{A_1 O A_{k+1}} &= 2\pi - (\widehat{OA_1A_k} + \widehat{OA_1A_{k+1}}) - (\widehat{OA_kA_1} + \widehat{OA_{k+1}A_1}) \\
&\ge 2\pi - \frac{\pi}{n} - \frac{\pi}{n} = 2\pi\left(1 - \frac{1}{n}\right).
\end{aligned}$$

Ta suy ra hoặc $\widehat{A_1 O A_k} \ge \pi\left(1 - \dfrac{1}{n}\right)$ hoặc $\widehat{A_1 O A_{k+1}} \ge \pi\left(1 - \dfrac{1}{n}\right)$. *(Đ.B.K.)*

## Bài 5/135

**Đề bài.** Cho $A, B, C$ là ba góc của một tam giác (đo bằng radian). Hãy chứng minh rằng:

$$A\cos B + \sin A \cos C > 0.$$

**Lời giải** *(của nhiều bạn).*

Vì $B < \pi - C$ và hàm $\cos$ nghịch biến trong khoảng $(0, \pi)$ nên $\cos B > \cos(\pi - C) = -\cos C$. Ta suy ra $\cos B + \cos C > 0$. Vì $\sin A > 0$ nên $\sin A(\cos B + \cos C) > 0$. Ta xét hai trường hợp:

a) Nếu $B \le \pi/2$ thì $\cos B \ge 0$. Khi đó $A\cos B \ge \sin A \cos B$ bởi vì $A > \sin A$. Vậy

$$A\cos B + \sin A \cos C \ge \sin A \cos B + \sin A \cos C > 0.$$

b) Nếu $B > \pi/2$ thì ta có:

$$-\cos B = \cos(A + C) = \cos A \cos C - \sin A \sin C < \cos A \cos C.$$

Do đó $\cos B + \cos A \cos C > 0$. Vì $\tan A > A > 0$ (do $A < \pi/2$) và $\cos B < 0$ nên ta có $A\cos B > \tan A \cos B$ và

$$A\cos B + \sin A \cos C > \tan A \cos B + \sin A \cos C = \tan A(\cos B + \cos A \cos C) > 0.$$

Vậy trong cả hai trường hợp ta đều có bất đẳng thức phải chứng minh.

*Nhận xét:* Một số bạn dùng đạo hàm để chứng minh nhưng không để ý rằng $A, B$ và $C$ không phải là biến độc lập nên chứng minh không chặt chẽ. *(Đ.B.K.)*

## Bài 6/135

**Đề bài.** Cho $n$ là số tự nhiên $\ge 3$; $a_1, a_2, \dots, a_n$ là các số dương; đặt $P = \sum_{i=1}^n a_i$ và $S = \sum_{i=1}^n \dfrac{a_i}{P - a_{i+1}}$ với quy ước $a_{n+1} = a_1$.

1. Chứng minh rằng $1 < S < 2$.
2. Các bất đẳng thức trên có thể làm tốt hơn được không?

**Lời giải.**

1. Ta có

$$S = \sum_{i=1}^n \frac{a_i}{P - a_{i+1}} > \sum_{i=1}^n \frac{a_i}{P} = 1.$$

Giả sử $k_0$ là chỉ số có tính chất $a_{k_0} = \max_{1 \le i \le n} a_i$. Khi đó $\dfrac{a_i}{P - a_{i+1}} \le \dfrac{a_i}{P - a_{k_0}}$, $i = 1, 2, \dots, n$. Do vậy:

$$S = \sum_{i=1}^n \frac{a_i}{P - a_{i+1}} \le \frac{a_{k_0}}{P - a_{k_0+1}} + \sum_{i \ne k_0} \frac{a_i}{P - a_{k_0}} < \frac{a_{k_0}}{a_{k_0}} + 1 = 2.$$

Vậy $1 < S < 2$.

2. Các bất đẳng thức trên không thể làm tốt hơn được. Thật vậy, với $a_1 = k^2, a_2 = k, a_3 = a_4 = \dots = a_n = 1$ thì

$$S = \frac{k^2}{k^2 + n - 2} + \frac{k}{k^2 + k + n - 2} + \frac{n - 3}{k^2 + k + n - 3} + \frac{1}{k + n - 2} \to 1 \quad \text{khi } k \to +\infty.$$

Với $a_1 = k, a_2 = k^2, a_3 = a_4 = \dots = a_n = 1$ thì

$$S = \frac{k}{k + n - 2} + \frac{k^2}{k^2 + k + n - 2} + \frac{n - 3}{k^2 + k + n - 3} + \frac{1}{k^2 + n - 2} \to 2 \quad \text{khi } k \to +\infty.$$

*Nhận xét:* Các bạn Nguyễn Việt Quang (10CT ĐHTH Hà Nội), Nguyễn Ngọc Văn Khoa, Trần Quân, Lâm Tùng Giang (10CT Phan Châu Trinh, Đà Nẵng), Đỗ Trọng Vinh (11CT Lam Sơn, Thanh Hóa) và một số bạn khác có lời giải tương đối tốt. *(N.V.M.)*

## Bài 7/135

**Đề bài.**

a) Hãy xác định giá trị lớn nhất của $a$ sao cho tồn tại số $b$ để phương trình sau có ba nghiệm trong đoạn $[-1, 1]$:

$$x^3 - x^2 + bx - a = 0.$$

b) Chứng minh rằng khi đó cả ba nghiệm đều dương.

**Lời giải** *(dựa theo cách giải của bạn Trần Duy Hinh — lớp 11CT Trưng Vương, Quy Nhơn).*

a) Giả sử phương trình $x^3 - x^2 + bx - a = 0$ có 3 nghiệm $x_1, x_2, x_3$ ($x_1 \le x_2 \le x_3$) trong đoạn $[-1, 1]$. Khi đó, theo định lý Viét, ta có:

$$\begin{cases}
x_1 + x_2 + x_3 = 1 & (1) \\
x_1x_2 + x_2x_3 + x_3x_1 = b & (2) \\
x_1x_2x_3 = a. & (3)
\end{cases}$$

1. Nếu $x_3 < 0$ hoặc $x_2 < 0$ thì $x_1 + x_2 + x_3 < x_3 \le 1$, mâu thuẫn với $(1)$.
2. Nếu $x_1 < 0 \le x_2 \le x_3$ thì $a = x_1x_2x_3 \le 0$.
3. Nếu $0 \le x_1 \le x_2 \le x_3$ thì theo bất đẳng thức Côsi ta được:

$$1 = x_1 + x_2 + x_3 \ge 3\sqrt[3]{x_1x_2x_3}.$$

Từ $(3)$ suy ra $1 \ge 3\sqrt[3]{a}$ hay $a \le \dfrac{1}{27}$. Dấu đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = x_3 = \dfrac{1}{3}$. Vậy $\max a = \dfrac{1}{27}$. Thế vào $(2)$ ta được $b = \dfrac{1}{3}$. Ngược lại, ứng với $a = \dfrac{1}{27}, b = \dfrac{1}{3}$ thì phương trình

$$x^3 - x^2 + \frac{1}{3}x - \frac{1}{27} = 0$$

có ba nghiệm $x_1 = x_2 = x_3 = \dfrac{1}{3} \in [-1, 1]$.

b) Hiển nhiên theo câu a).

*Nhận xét:* Nhiều bạn ở các trường Lam Sơn (Thanh Hóa), Phan Châu Trinh (Đà Nẵng), Phan Bội Châu (Nghệ Tĩnh) và Nguyễn Văn Trỗi (Nha Trang) có lời giải tốt. *(N.V.M.)*

## Bài 8/135

**Đề bài.**

a) Chứng minh rằng không thể có $10$ số nguyên tố lập thành cấp số cộng chứa trong $1984$ số tự nhiên đầu tiên.

b) Chứng minh rằng tồn tại duy nhất $9$ số nguyên tố lập thành cấp số cộng chứa trong $1984$ số tự nhiên đầu tiên.

**Lời giải.**

a) Dễ dàng suy ra được từ câu b).

b) Giả sử $a_1, a_2, \dots, a_9$ (xếp theo thứ tự tăng dần) là một cấp số cộng gồm các số nguyên tố chứa trong $1984$ số tự nhiên đầu tiên và có công sai $d > 0$.

Gọi $p$ là số nguyên tố nào đó nhỏ hơn $9$. Nếu $a_1 = p$ thì $a_{p+1} = a_1 + pd = p(1 + d)$ vô lý vì $a_{p+1}$ nguyên tố. Vậy $a_1 \ge 11$.

Xét các số dư của các số $a_1, a_2, \dots, a_p$ khi chia cho $p$. Vì các số này là những số nguyên tố $> p$ nên các số dư chỉ có thể là $1, 2, \dots, p - 1$. Do đó phải có 2 số $a_i, a_j$ ($1 \le i < j \le p$) có cùng số dư khi chia cho $p \Rightarrow a_j - a_i = (j - i)d \mathrel{\vdots} p \Rightarrow d \mathrel{\vdots} p$ (vì $1 \le j - i < p$) với $p$ là số nguyên tố bất kỳ nhỏ hơn $9 \Rightarrow d \mathrel{\vdots} 2 \cdot 3 \cdot 5 \cdot 7 \Rightarrow d = 210k$ ($k \in \mathbb{N}^*$).

Mà $a_9 = a_1 + 8d \le 1984 \Rightarrow d < 248$. Vậy $d = 210$. Ta có:

$$a_1 \le 1984 - 8d = 1984 - 8 \cdot 210 = 304. \tag{1}$$

Nếu $a_1 = 11$ thì $a_2 = 221 \mathrel{\vdots} 13$; còn nếu $a_1 = 13$ thì $a_7 = 1273 \mathrel{\vdots} 19$. Vậy:

$$a_1 \ge 17. \tag{2}$$

Gọi $r_{11}$ và $r_{13}$ tương ứng là số dư của phép chia $a_1$ cho $11$ và $13$.

Ta có $a_n = a_1 + (n - 1) \cdot 210 = a_1 + (n - 1)(11 \cdot 19 + 1) = 11b + r_{11} + (n - 1)$. Vì $(n - 1)$ lấy các giá trị từ $0$ đến $8$ nên để $a_n$ không chia hết cho $11$ thì

$$r_{11} = 1 \quad \text{hoặc} \quad r_{11} = 2. \tag{3}$$

Mặt khác: $a_n = a_1 + (n - 1)(13 \cdot 16 + 2) = 13c + r_{13} + 2(n - 1)$. Vì $2(n - 1)$ lấy các giá trị $0, 2, 4, 6, \dots, 16$ nên $r_{13}$ chỉ có thể nhận các giá trị

$$r_{13} \in \{2, 4, 6, 8\} \tag{4}$$

để $a_n \not\mathrel{\vdots} 13$. Kết hợp các điều kiện $(1), (2), (3)$ và $(4)$ ta có $a_1$ chỉ có thể nhận các giá trị $67, 199, 277$.

Nếu $a_1 = 67 \Rightarrow a_4 = 697 \mathrel{\vdots} 17$; nếu $a_1 = 277 \Rightarrow a_3 = 697 \mathrel{\vdots} 17$. Vậy $a_1$ chỉ có thể nhận 1 giá trị duy nhất là $199$, do đó cũng chỉ tồn tại duy nhất cấp số cộng thỏa mãn đầu bài là:

$$199,\; 409,\; 619,\; 829,\; 1039,\; 1249,\; 1459,\; 1669,\; 1879.$$

*Nhận xét:* Các bạn Trần Duy Hinh (11C Trưng Vương – Quy Nhơn), Nguyễn Việt Quang (10CT ĐHTH), Lê Thiện Thanh (An Nhơn I, Nghĩa Bình), Nguyễn Thanh Hà (12C Lý Thường Kiệt), Trần Quân và Nguyễn Ngọc Văn Khoa (10CT Đà Nẵng) có lời giải tốt. *(P.T.H.)*

## Bài 9/135

**Đề bài.** Cho hai đường tròn bằng nhau $(C_1)$ và $(C_2)$ tiếp xúc với nhau tại $D$. Dựng đường kính $MN$ của đường tròn $(C_1)$ vuông góc với đường nối tâm của hai đường tròn. Chứng minh rằng trên nửa đường tròn $MN$ không chứa $D$, tồn tại điểm $A$ sao cho hai tiếp tuyến của đường tròn $(C_2)$ đi qua $A$ cắt đường tròn $(C_1)$ tại hai điểm $B$ và $C$ (khác $A$) tạo nên $\triangle CAB$ cân ($CA = CB$). Chứng minh rằng khi đó góc $\widehat{C} > 90^\circ$.

**Lời giải.** Gọi $O_1, O_2$ là tâm của các đường tròn $(C_1), (C_2)$ và bán kính của chúng là $R$. Trên nửa đường tròn $MN$ không chứa $D$, ta lấy một điểm $A$ sao cho $O_2A = 2R\sqrt{2}$. Điều này chắc chắn lấy được bởi vì $R\sqrt{5} < 2R\sqrt{2} < 3R$. Ta sẽ chứng tỏ điểm $A$ thỏa mãn điều kiện của đề bài (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/138/figures/fig-04-bai9-135.svg' | relative_url }}" alt="Hai đường tròn bằng nhau (C1), (C2) tiếp xúc tại D và hai tiếp tuyến từ A đến (C2)">
  <figcaption>Hình vẽ minh họa Bài 9/135</figcaption>
</figure>

Ta có $\cos\widehat{AO_2Q} = \dfrac{QO_2}{AO_2} = \dfrac{1}{2\sqrt{2}} \Rightarrow \sin\widehat{AO_2Q} = \dfrac{\sqrt{7}}{2\sqrt{2}}$.

Trong $\triangle AO_1O_2$ ta có:

$$\cos\widehat{AO_2O_1} = \frac{AO_2^2 + O_1O_2^2 - AO_1^2}{2AO_2 \cdot O_1O_2} = \frac{11}{8\sqrt{2}},$$

từ đó cũng có $\sin\widehat{AO_2O_1} = \dfrac{\sqrt{7}}{8\sqrt{2}}$.

Vậy $\cos\widehat{QO_2O_1} = \cos(\widehat{AO_2O_1} + \widehat{AO_2Q}) = \dfrac{1}{8}$ và

$$QO_1^2 = QO_2^2 + O_2O_1^2 - 2QO_2 \cdot O_2O_1 \cos\widehat{QO_2O_1} = R^2 + 4R^2 - 2R \cdot 2R \cdot \frac{1}{8} = \frac{9}{2}R^2.$$

Xét phương tích của điểm $Q$ đối với đường tròn $(C_1)$ ta có:

$$\mathcal{P}_{Q/(C_1)} = QO_1^2 - R^2 = \frac{7}{2}R^2 = QC \cdot QA \Rightarrow QC = \frac{7R^2}{2QA} = \frac{R\sqrt{7}}{2}$$

(tính $QA = R\sqrt{7}$ dựa vào tam giác vuông $AQO_2$). Từ đó:

$$CA = QA - QC = R\sqrt{7} - \frac{R\sqrt{7}}{2} = QC.$$

Lại xuất phát từ $CA = QC$, ta có:

$$CA^2 = CQ^2 = \mathcal{P}_{C/(C_2)} = CP \cdot CD'$$

($D'$ là giao điểm của $CP$ và $(C_2)$). Từ đó:

$$\frac{CA}{CD'} = \frac{CP}{CA} \Rightarrow \triangle CAD' \sim \triangle CPA \Rightarrow \widehat{CPA} = \widehat{CAD'} \Rightarrow \widehat{D'O_2P} = \widehat{D'O_1C}$$

$$\Rightarrow \triangle O_1D'C = \triangle O_2D'P \Rightarrow \widehat{O_1D'C} = \widehat{O_2D'P},$$

mà $C, D', P$ thẳng hàng nên $O_1, D', O_2$ cũng thẳng hàng (tức $D' \equiv D$). Từ đó dễ có $CO_1PO_2$ là hình bình hành nên $CO_1 \parallel O_2P$, mà $O_2P \perp AP$ nên $CO_1 \perp AB$. Vậy $\triangle CAB$ cân tại $C$. Khi này ta có $\cos C = \cos(\pi - 2\widehat{ABC}) = -\cos 2x = 1 - 2\cos^2 x$ với $x = \widehat{ABC}$.

Trong $\triangle ACP$ ta có:

$$PC^2 = AP^2 + AC^2 - 2AP \cdot AC \cos x \iff 4CD^2 = 7R^2 + 4R^2\sin^2 x - 2R\sqrt{7} \cdot 2R\sin x \cos x \tag{*}$$

(vì $D' \equiv D$). Mặt khác do $\triangle CAD \sim \triangle CPA$ suy ra $\dfrac{CA}{CP} = \dfrac{CD}{CA} \Rightarrow CA^2 = CP \cdot CD \Rightarrow CQ^2 = 2CD^2 \Rightarrow CD = \dfrac{CA}{\sqrt{2}} = \dfrac{2R\sin x}{\sqrt{2}} = \sqrt{2}R\sin x$.

Vậy từ $(*)$ ta có $\cos x = \dfrac{3}{4}$ và từ đó ta có $\cos C = -\dfrac{1}{8} < 0$ nên $\widehat{C} > 90^\circ$ (đpcm).

*Nhận xét:* Đa số các bạn giải bài này đều dài. Riêng bạn Chế Quang Quyền (11A, PTTH Long Thành, Đồng Nai) có lời giải tốt hơn cả. *(T.V.T.)*

## Bài 10/135

**Đề bài.** Cho biết $x^2 + y^2 + z^2 \le 27$, hãy tìm giá trị lớn nhất và giá trị nhỏ nhất của đại lượng:

$$A = x + y + z + xy + yz + zx.$$

**Lời giải** *(của Chế Quang Quyền, 11A Trường PTTH Long Thành, Đồng Nai).*

a) *Giá trị lớn nhất.* Theo bất đẳng thức Bunhiakôpxki:

$$x + y + z \le |x + y + z| \le \sqrt{3(x^2 + y^2 + z^2)} \le 9, \tag{1}$$

dấu bằng xảy ra khi và chỉ khi $x = y = z = 3$.

Mặt khác:

$$xy + yz + zx \le x^2 + y^2 + z^2 \le 27, \tag{2}$$

dấu bằng xảy ra khi và chỉ khi $x = y = z = 3$.

Từ $(1)$ và $(2)$ thấy $A \le 36$, dấu bằng xảy ra khi và chỉ khi $x = y = z = 3$. Vậy giá trị lớn nhất của $A$ là $36$.

b) *Giá trị nhỏ nhất.* Đặt $T = x + y + z$, $S = x^2 + y^2 + z^2$ thì $A = T + \dfrac{T^2 - S}{2}$, hay

$$A = \frac{T^2 + 2T - S}{2} = \frac{(T + 1)^2 - (1 + S)}{2} \ge -\frac{1 + S}{2}.$$

Vì $S \le 27$ nên thấy ngay $A \ge -14$, dấu bằng xảy ra khi $T = -1$ và $S = 27$, hay:

$$\begin{cases} x + y + z = -1 \\ x^2 + y^2 + z^2 = 27. \end{cases} \tag{3}$$

Dễ thấy một nghiệm của hệ là $x = -\sqrt{13},\; y = \sqrt{13},\; z = -1$. Vậy giá trị nhỏ nhất của $A$ là $-14$.

*Nhận xét:* Một số bạn không chỉ ra các giá trị của $x, y, z$ để $A$ đạt giá trị lớn nhất và nhỏ nhất. *(N.Đ.T.)*
