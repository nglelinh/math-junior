---
layout: thtt_article
title: "Định lý Julia Robinson về công thức số nguyên tố"
slug: 07-dinh-ly-julia-robinson-ve-cong-thuc-so-nguyen-to
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 483
month: "09"
year: 2017
magazine_pages: "16–18, tiếp tr. 23"
pages: [18, 19, 20, 25]
lang: vi
permalink: /thtt/483/07-dinh-ly-julia-robinson-ve-cong-thuc-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/photos/header-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

## Nhập đề

Từ nhiều thế kỷ, các nhà toán học luôn tìm kiếm một "công thức cho số nguyên tố". Năm 1947, W. H. Mills chứng minh tồn tại hằng số $A$ sao cho $\left\lfloor A^{3^n} \right\rfloor$ là số nguyên tố với mọi $n \in \mathbb{N}$ (giá trị nhỏ nhất có thể của $A$ bắt đầu bằng $1{,}3063778838$). E. M. Wright cũng chỉ ra tồn tại số thực $\mu$ sao cho $\left\lfloor 2^{2^{\dots^{2^\mu}}} \right\rfloor$ luôn là số nguyên tố. Tuy nhiên, các hằng số thực này rất khó tính toán tường minh.

## Đa thức mũ của Julia Robinson

Một **đa thức mũ** là biểu thức cho phép số mũ là đa thức tuyến tính với hệ số nguyên không âm: $a_1 x_1 + \dots + a_k x_k + b$. Chẳng hạn $p = 2^n - 1$ $(1)$ (số Mersenne) hay $p = 2^n + 1$ $(2)$ là những đa thức mũ đơn giản, nhưng không phải lúc nào cũng cho số nguyên tố (ví dụ $2^{11}-1 = 2047 = 23 \cdot 89$).

Quy ước mọi biến đều nhận giá trị nguyên dương. Năm 1952, nhà toán học Mỹ **Julia Robinson** công bố kết quả nổi tiếng:

> **Định lý Julia Robinson.** Tồn tại đa thức mũ $R(x_0, \dots, x_k)$ sao cho:
> - Mọi giá trị dương của $R$ với các biến nguyên dương đều là số nguyên tố;
> - Mọi số nguyên tố bất kỳ đều biểu diễn được dưới dạng $p = R(x_0, \dots, x_k)$ $(3)$.

Công thức $(3)$ chỉ dùng các số nguyên, sinh ra **mọi** số nguyên tố và tự động loại bỏ các giá trị không nguyên tố bằng cách cho kết quả $\le 0$.

## Phác thảo chứng minh qua 5 Bổ đề

Ta cần tìm đa thức mũ $R(x_0, \dots, x_k)$ sao cho phương trình $(3)$ tương đương với điều kiện:
$$p = \text{một số nguyên tố} \qquad (4)$$
đối với tham số $p$. Hai hệ điều kiện Diophantine mũ được gọi là *tương đương đối với tham số* nếu tập giá trị tham số làm hệ có nghiệm nguyên dương trùng nhau.

Giả sử tìm được đa thức mũ $Q(p, x_1, \dots, x_k)$ sao cho phương trình Diophantine mũ
$$Q(p, x_1, \dots, x_k) = 0 \qquad (5)$$
tương đương với $(4)$. Đặt:
$$R(x_0, \dots, x_k) = x_0 \cdot \left[1 - Q^2(x_0, \dots, x_k)\right] \qquad (6)$$

**Bổ đề 1.** *Nếu $R$ và $Q$ liên hệ qua $(6)$ thì $(3)$ và $(5)$ tương đương với nhau đối với tham số $p$.*

Tiếp theo, thay vì một phương trình đơn lẻ, ta có thể tìm hệ phương trình Diophantine mũ:
$$\begin{cases} Q_1(p, x_1, \dots, x_k) = 0 \\ \dots \\ Q_l(p, x_1, \dots, x_k) = 0 \end{cases} \qquad (7)$$

**Bổ đề 2.** *Nếu $Q(p, x_1, \dots, x_k) = \sum_{i=1}^l Q_i^2(p, x_1, \dots, x_k)$ thì hệ $(7)$ tương đương với phương trình $(5)$.*

### Một số nguyên tố là gì?

Số nguyên dương $p > 1$ là số nguyên tố khi và chỉ khi $\gcd(q, p) = 1$ với mọi $1 \le q < p$, tương đương với duy nhất điều kiện $\gcd((p-1)!, p) = 1$. Do đó $(4)$ tương đương với hệ:
$$\begin{cases} p = r + 1 & (8) \\ s = r! & (9) \\ \gcd(s, p) = 1 & (10) \end{cases}$$

**Bổ đề 3.** *Điều kiện $(10)$ tương đương với phương trình Diophantine $x_1 s + x_2 p = 1$ $(11)$ đối với các tham số $p$ và $s$ (hoặc dạng $x_1 s - x_2 p = \pm 1$ trên $\mathbb{Z}^+$).*

### Tính toán giai thừa qua hệ số nhị thức

Với $t \ge r$, ta có $r! = \dfrac{t(t-1)\cdots(t-r+1)}{C_t^r}$, suy ra:
$$\frac{t^r}{C_t^r} = \left(1+\frac{1}{t-1}\right)\left(1+\frac{2}{t-2}\right)\cdots\left(1+\frac{r-1}{t-r+1}\right) \cdot r! \qquad (12)$$
Do đó $r! = \lim_{t \to \infty} \dfrac{t^r}{C_t^r}$ $(13)$, và với $t$ đủ lớn:
$$r! = \left\lfloor \frac{t^r}{C_t^r} \right\rfloor \qquad (14)$$

**Bổ đề 4.** *Công thức $(14)$ đúng với $t \ge 2 \cdot r^{r+2}$.*

Nhờ Bổ đề 4, điều kiện $(9)$ tương đương với hệ:
$$\begin{cases} t = 2 \cdot r^{r+2} & (15) \\ c = C_t^r & (16) \\ t^r = s \cdot c + (x_3 - 1) & (17) \\ (x_3 - 1) + x_4 = c & (18) \end{cases}$$

### Biểu diễn hệ số nhị thức bằng hệ đếm cơ số $u$

Xét khai triển $(u+1)^t = \sum_{i=0}^t C_t^i u^i$ $(19)$. Do $C_t^i \le \sum_{j=0}^t C_t^j = 2^t$ $(20)$, nếu chọn $u > 2^t$ $(21)$ thì các hệ số $C_t^0, \dots, C_t^t$ chính là các chữ số của $(u+1)^t$ trong hệ cơ số $u$.

**Bổ đề 5.** *Điều kiện $(16)$ tương đương với hệ Diophantine mũ sau đối với các tham số $r, t, c$:*
$$\begin{cases} u = 2^t + 1 & (22) \\ x_5 = u + 1 & (23) \\ x_5^t = x_6 u^{r+1} + c u^r + x_7 & (24) \\ x_7 + x_8 = u^r & (25) \\ c + x_9 = u & (26) \end{cases}$$

Đổi tên $r, s, t, c, u$ thành $x_{10}, \dots, x_{14}$ rồi kết hợp các phương trình $(8), (11), (15), (17), (18), (22)\text{--}(26)$ bằng Bổ đề 2 và Bổ đề 1, ta thu được đa thức mũ $R$ tường minh thỏa mãn Định lý Julia Robinson.

## Các bước tiếp theo

Bằng kỹ thuật sâu hơn, Martin Davis, Hilary Putnam và Julia Robinson (1961) chứng minh được hệ quả mạnh hơn:

> **Hệ quả.** Tồn tại đa thức mũ $P(x_0, \dots, x_k, n)$ sao cho với mỗi $n$ cố định, khi các biến còn lại chạy trên $\mathbb{Z}^+$, đa thức $P$ nhận đúng một giá trị dương và giá trị đó chính là số nguyên tố thứ $n$.

Năm 1970, nhà toán học Nga **Yu. V. Matijasevic** (dựa trên kết quả của Julia Robinson) xây dựng được phương trình Diophantine $M(a, b, c, z_1, \dots, z_m) = 0$ $(27)$ có nghiệm khi và chỉ khi $a = b^c$. Nhờ đó, chữ *"mũ"* được lược bỏ hoàn toàn: tồn tại đa thức thông thường (nhiều biến, hệ số nguyên) mà tập các giá trị dương của nó chính là tập hợp tất cả các số nguyên tố.

## Các bài toán đề nghị

1. Chứng minh rằng trong các cấp số cộng $3, 7, 11, \dots$ và $5, 11, 17, \dots$ chứa vô số số nguyên tố.
2. Định lý Wilson khẳng định $p$ nguyên tố $\Leftrightarrow (p-1)! + 1 \equiv 0 \pmod{p}$. Kết quả này có thể dùng như thế nào để giảm số biến trong đa thức mũ $R$?
3. Xây dựng đa thức mũ $S(x_0, \dots, x_k)$ biểu diễn tập các số ở giữa cặp số nguyên tố sinh đôi (tức $S > 0 \Rightarrow S-1$ và $S+1$ đều nguyên tố, và mọi $s$ như vậy đều đạt được).
4. Xây dựng đa thức mũ $T(q, x_1, \dots, x_m)$ sao cho: nếu $q$ nguyên tố thì tồn tại $(x_1, \dots, x_m)$ để $T > 0$ và mọi giá trị $T > 0$ đều là số nguyên tố kế tiếp sau $q$; còn nếu $q$ không nguyên tố thì luôn có $T \le 0$.
