---
layout: thtt_article
title: "Về một lớp phương trình hàm"
slug: "09-ve-mot-lop-phuong-trinh-ham"
section: "Phương pháp giải toán"
author: "Nguyễn Tài Chung"
issue: 527
month: 5
year: 2021
magazine_pages: "34–42"
pages: "34–42"
lang: vi
permalink: /thtt/527/09-ve-mot-lop-phuong-trinh-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*NGUYỄN TÀI CHUNG (GV THPT chuyên Hùng Vương, Gia Lai)*

## 1. Giới thiệu

Trong cuốn sách *"Tài liệu chọn lọc Trường đông Toán học miền Nam năm 2020"* do nhóm tác giả *Trần Nam Dũng*, *Lê Phúc Lữ* và Đội Huấn luyện viên Trường Đông miền Nam biên soạn, có hai bài toán phương trình hàm sau đây:

**Bài toán 1** *(Bài toán 5, trang 103, Tài liệu chọn lọc Trường đông Toán học miền Nam 2020).* *Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn:*
$$f(x) = f\left(x + y^2 + f(y)\right),\quad \forall x, y \in \mathbb{R}.$$

**Bài toán 2** *(Bài toán 6, trang 103, Tài liệu chọn lọc Trường đông Toán học miền Nam 2020).* *Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(0) \ne 0$ và với $n \ge 2$ là số nguyên dương chẵn thì $f(x) = f\left(x + y^n + f(y)\right)$ với mọi $x, y \in \mathbb{R}$.*

(Hai bài toán này nằm trong bài viết chuyên đề: *"Một số kỹ thuật chứng minh hàm hằng"* của tác giả *Nguyễn Trọng Tuấn*). Đây là hai bài toán hay, chứa đựng những phương pháp, kỹ năng điển hình cho việc giải bài toán Phương trình hàm, rất phù hợp cho việc bồi dưỡng thi học sinh giỏi Quốc gia môn Toán. Bài toán 1 được tổng quát lên thành bài toán 2 ($y^2$ được tổng quát lên thành $y^n$ với $n \ge 2$ là số nguyên chẵn). Tuy nhiên, nhìn vào hai bài toán trên thì sẽ xuất hiện ngay những câu hỏi sau:

1) Liệu có thể tìm được tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x) = f\left(x + y^n + f(y)\right),\ \forall x, y \in \mathbb{R}$ với $n \ge 2$ là số nguyên hay không ($n$ có thể chẵn, có thể lẻ)?
2) Liệu có thể tìm được tất cả các hàm số $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn $f(x) = f\left(x + y^n + f(y)\right),\ \forall x, y \in \mathbb{R}^+$ với $n \ge 2$ là số nguyên hay không?
3) Bài toán tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x) = f(x + y + f(y)),\ \forall x, y \in \mathbb{R}$ tại sao lại không được đề cập đến, có phải do nó có số mũ $n = 1$ thấp hơn số mũ $n = 2$, thấp hơn số mũ $n \ge 2$ nên sẽ dễ hơn, thậm chí là tầm thường, hay không? Nếu giữ nguyên phương trình hàm $f(x) = f(x + y + f(y))$; thay điều kiện $f : \mathbb{R} \to \mathbb{R}$ bởi những điều kiện khác, chẳng hạn như $f : \mathbb{Z} \to \mathbb{Z},\ f : \mathbb{R}^+ \to \mathbb{R}^+, \dots$ thì liệu ta có thể giải được những bài toán vừa mới đặt ra đó hay không?

Bài viết này sẽ lần lượt trả lời những câu hỏi đặt ra ở trên.

## 2. Hai lời giải cho Bài toán 1

**Lời giải 1.** Giả sử tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn: $f(x) = f(x + y^2 + f(y)),\ \forall x, y \in \mathbb{R}$ (1). Đặt $A = \{y^2 + f(y) \mid y \in \mathbb{R}\}$.

- *Trường hợp 1:* $A = \{0\}$. Khi đó $f(x) = -x^2,\ \forall x \in \mathbb{R}$. Thử lại ta thấy hàm số này thỏa mãn các yêu cầu đề bài.
- *Trường hợp 2:* $A \ne \{0\}$. Khi đó tồn tại $a \in A$ sao cho $a \ne 0$. Do (1) nên $f(x) = f(x + a),\ \forall x \in \mathbb{R}$ (2).

Đặt $g(y) = y^2 + f(y) \Rightarrow g(y + a) = (y + a)^2 + f(y + a)$ (3). Do (1) nên $f(x) = f(x + g(y)),\ \forall x, y \in \mathbb{R}$ (4). Từ (4) thay $x$ bởi $x - g(y)$, ta được $f(x) = f(x - g(y)),\ \forall x, y \in \mathbb{R}$ (5). Như vậy:
$$f(x) \overset{\text{do (4)}}{=} f(x + g(y + a)) \overset{\text{do (5)}}{=} f(x + g(y + a) - g(y))$$
$$\overset{\text{do (3)}}{=} f\left(x + (2ay + a^2) + f(y + a) - f(y)\right) \overset{\text{do (2)}}{=} f\left(x + (2ay + a^2)\right) \quad (6).$$

Vì $a \ne 0$ nên $h(y) = 2ay + a^2$ là đa thức bậc nhất theo $y$, suy ra $\{2ay + a^2 \mid y \in \mathbb{R}\} = \mathbb{R}$. Do đó (6) trở thành $f(x) = f(x + \alpha),\ \forall x, \alpha \in \mathbb{R}$ (7). Từ (7) lấy $x = 0$, ta được $f(\alpha) = f(0),\ \forall \alpha \in \mathbb{R}$, suy ra $f$ là hàm hằng. Thử lại thấy hàm hằng thỏa mãn các yêu cầu đề bài.

*Kết luận:* Các hàm số cần tìm là $f(x) = -x^2,\ \forall x \in \mathbb{R}$; $f(x) = C,\ \forall x \in \mathbb{R}$ ($C$ là hằng số tùy ý).

**Lời giải 2.** Đặt $g(x) = x^2 + f(x),\ \forall x \in \mathbb{R}$. Khi đó (1) trở thành:
$$g(x) - x^2 = f(x + g(y)),\ \forall x, y \in \mathbb{R} \Leftrightarrow g(x) - x^2 = g(x + g(y)) - (x + g(y))^2,\ \forall x, y \in \mathbb{R}$$
$$\Leftrightarrow g(x + g(y)) = g(x) + 2xg(y) + g^2(y),\quad \forall x, y \in \mathbb{R} \quad (8).$$

- *Trường hợp 1:* $g(x) = 0,\ \forall x \in \mathbb{R}$. Hàm số này thỏa mãn (8). Do đó $f(x) = -x^2,\ \forall x \in \mathbb{R}$.
- *Trường hợp 2:* $g(x) \not\equiv 0$, tức là $\exists a \in \mathbb{R} : g(a) \ne 0$. Từ (8) lấy $y = a$, ta được:
$$g(x + g(a)) - g(x) = 2g(a)x + g^2(a),\quad \forall x \in \mathbb{R} \quad (9).$$
Do $2g(a)x + g^2(a)$ là đa thức bậc nhất theo biến $x$ nên có tập giá trị là $\mathbb{R}$, do đó từ (9) suy ra:
$$\{g(x + g(a)) - g(x) \mid x \in \mathbb{R}\} = \mathbb{R} \quad (10).$$

Giả sử $u \in \mathbb{R}$. Do (9) nên tồn tại các số thực $\alpha, \beta$ sao cho $u = g(\alpha) - g(\beta)$. Từ (8) thay $x$ bởi $-g(x)$, ta được:
$$g(g(y) - g(x)) = g(-g(x)) - 2g(x)g(y) + g^2(y),\quad \forall x, y \in \mathbb{R} \quad (11).$$
Từ (11) thay $y$ bởi $x$ ta được: $g(0) = g(-g(x)) - g^2(x),\ \forall x \in \mathbb{R}$ (12).

Từ (11) và (12) suy ra:
$$g(g(y) - g(x)) = g^2(x) - 2g(x)g(y) + g^2(y) + g(0) = (g(y) - g(x))^2 + g(0),\quad \forall x, y \in \mathbb{R}$$
$$\Rightarrow g(u) = g(g(\alpha) - g(\beta)) = (g(\alpha) - g(\beta))^2 + g(0) = u^2 + g(0).$$
Như vậy $g(x) = x^2 + d,\ \forall x \in \mathbb{R}$ ($d$ là hằng số). Suy ra $f(x) = d,\ \forall x \in \mathbb{R}$.

*Chú ý.* Nếu từ các giả thiết của bài toán, ta chứng minh được $f(x) = f(x + g(y))$, trong đó $g(y)$ có tập giá trị $\mathbb{R}$ thì $f(x) = f(x + \alpha),\ \forall x, \alpha \in \mathbb{R}$, suy ra $f$ là hàm hằng trên $\mathbb{R}$.

## 3. Tổng quát hóa cho Bài toán 1

**Bài toán 3.** *Cho đa thức hệ số thực $Q(x)$ có bậc lớn hơn $1$. Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + Q(y) + f(y)) = f(x),\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Giả sử tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + Q(y) + f(y)) = f(x),\ \forall x, y \in \mathbb{R}$ (1). Dễ thấy hàm số $f(x) = -Q(x),\ \forall x \in \mathbb{R}$ thỏa mãn. Tiếp theo giả sử $f$ là một nghiệm hàm khác, tức là tồn tại $y_0 \in \mathbb{R}$ sao cho $f(y_0) + Q(y_0) = T \ne 0$. Khi đó từ (1) ta có: $f(x + T) = f(x),\ \forall x \in \mathbb{R}$ (2).

Từ (1) thay $x$ bởi $x - Q(y) - f(y)$ ta được: $f(x) = f(x - Q(y) - f(y)),\ \forall x, y \in \mathbb{R}$ (3).

Từ (1) thay $y$ bởi $y + T$ và chú ý đến (2) ta được: $f(x + Q(y + T) + f(y)) = f(x),\ \forall x, y \in \mathbb{R}$. Từ đây thay $x$ bởi $x - Q(y) - f(y)$ ta được $f(x + Q(y + T) - Q(y)) = f(x - Q(y) - f(y)),\ \forall x, y \in \mathbb{R}$ (4).

Từ (3) và (4) suy ra:
$$f(x + Q(y + T) - Q(y)) = f(x),\quad \forall x, y \in \mathbb{R} \quad (5).$$

Ta có $g(y) = Q(y + T) - Q(y)$ là đa thức có bậc dương nên chỉ có hai trường hợp:
- *Trường hợp $\lim_{y \to +\infty} g(y) = +\infty$:* Khi đó tồn tại $M_1 \in \mathbb{R}$ sao cho $[M_1; +\infty) \subset K = g(\mathbb{R})$. Từ (5), ta có $f(x) = f(x + t),\ \forall x \in \mathbb{R},\ \forall t \ge M_1$. Với $x, y \in \mathbb{R}$, xét $z \ge \max\{x + M_1, y + M_1\}$, ta có $z - x \ge M_1 \Rightarrow f(x) = f(x + (z - x)) = f(z)$. Tương tự $f(y) = f(z)$, suy ra $f(x) = f(y),\ \forall x, y \in \mathbb{R}$.
- *Trường hợp $\lim_{y \to +\infty} g(y) = -\infty$:* Khi đó tồn tại $M_2 \in \mathbb{R}$ sao cho $(-\infty; M_2] \subset K = g(\mathbb{R})$. Từ (5), ta có $f(x) = f(x + t),\ \forall x \in \mathbb{R},\ \forall t \le M_2$. Với $x, y \in \mathbb{R}$, chọn $z \le \min\{x + M_2, y + M_2\}$, ta có $z - x \le M_2 \Rightarrow f(x) = f(z) = f(y)$.

Vậy $f$ là hàm hằng. Thử lại thỏa mãn. Các hàm số thỏa mãn là: $f(x) = -Q(x),\ \forall x \in \mathbb{R}$; $f(x) = C,\ \forall x \in \mathbb{R}$ ($C$ là hằng số tùy ý).

## 4. Tổng quát hóa và thay $f : \mathbb{R} \to \mathbb{R}$ bởi $f : \mathbb{R}^+ \to \mathbb{R}^+$

**Bài toán 4.** *Cho $n \ge 2$ là số tự nhiên. Tìm tất cả các hàm số $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn*
$$f(x + y^n + f(y)) = f(x),\quad \forall x, y > 0.$$

**Lời giải.** Giả sử tồn tại hàm số $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn (1). Đặt $c = 1 + f(1) > 1$. Từ (1) cho $y = 1$, ta được: $f(x + c) = f(x),\ \forall x > 0$ (2j).

Từ (1) thay $y$ bởi $y + c$, ta được: $f(x + (y + c)^n + f(y + c)) = f(x),\ \forall x, y > 0$ (3j). Từ (3j), (2j) và (1) suy ra:
$$f(x + y^n + f(y)) = f(x + (y + c)^n + f(y)),\quad \forall x, y > 0 \quad (4j).$$

Xét đa thức $P(x) = (x + c)^n - x^n = ncx^{n-1} + \dots$. Ta có $\deg P = n - 1 \ge 1$ và $nc > 0$ nên $\lim_{x \to +\infty} P(x) = +\infty$. Mà $P(x)$ liên tục nên tồn tại $M > 0$ sao cho $[M; +\infty) \subset K = P(\mathbb{R}^+)$. Giả sử $d > M$. Khi đó tồn tại $k > 0$ sao cho $d = P(k) = (k + c)^n - k^n \Rightarrow (k + c)^n = P(k) + k^n$ (5j). Ta có:
$$f(x + k^n + f(k)) \overset{(4j)}{=} f(x + (k + c)^n + f(k)) \overset{(5j)}{=} f(x + k^n + f(k) + P(k)) = f(x + k^n + f(k) + d).$$
Suy ra $f(z) = f(z + d),\ \forall z > k^n + f(k)$ (6j).

Giả sử $r > 0$. Chọn số nguyên dương $\ell$ đủ lớn sao cho $\ell c + r > k^n + f(k)$, theo (6j) ta có $f(\ell c + r) = f(\ell c + r + d),\ \forall r > 0$ (7j). Mà theo (2j), $f(r) = f(r + \ell c)$ và $f(r + d) = f(r + d + \ell c)$, nên từ (7j) thu được:
$$f(r + d) = f(r),\quad \forall r > 0 \quad (8j).$$

Do đó $f$ tuần hoàn với mọi chu kỳ $d > M$. Với hai số dương $x, y$ bất kỳ, chọn $p > 0$ đủ lớn sao cho $p - x > M$ và $p - y > M$, ta có $f(x) = f(x + (p - x)) = f(p) = f(y + (p - y)) = f(y)$. Vậy $f$ là hàm hằng: $f(x) = \alpha,\ \forall x \in (0; +\infty)$ với $\alpha$ là hằng số dương.

## 5. Trường hợp "tầm thường" $n = 1$

Xét bài toán tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + y + f(y)) = f(x),\ \forall x, y \in \mathbb{R}$ (*). Ngoài hai nghiệm $f(x) = 0$ và $f(x) = -x$, ta thấy hàm $f(x) = -\{x\}$ (với $\{x\}$ là phần lẻ của $x$) hay $f(x) = [5\sin(\pi\{x\})] - \{x\}$ cũng thỏa mãn (*). Chúng ta tiếp cận từng bước qua Bài toán 5.

**Bài toán 5.** *Tìm tất cả các hàm số $f : \mathbb{Z} \to \mathbb{Z}$ thỏa mãn $f(x + y + f(y)) = f(x),\ \forall x, y \in \mathbb{Z}$.*

**Lời giải.** Xét tập hợp $T = \{y \in \mathbb{Z} \mid f(x + y) = f(x),\ \forall x \in \mathbb{Z}\}$. Dễ thấy $0 \in T$, nếu $a, b \in T$ thì $a + b \in T$ và $-a \in T$. Dễ thấy $x + f(x) \in T,\ \forall x \in \mathbb{Z}$ (1).
- Nếu $T = \{0\}$ thì từ (1) suy ra $f(x) = -x,\ \forall x \in \mathbb{Z}$. Thử lại thỏa mãn.
- Nếu $T \ne \{0\}$: gọi $\ell$ là số nguyên dương nhỏ nhất của $T$. Bằng phép chia có dư $a = \ell q + r\ (0 \le r < \ell)$, ta chứng minh được $T = \ell\mathbb{Z} = \{\ell a \mid a \in \mathbb{Z}\}$.

Do (1) nên $x + f(x) = \ell g(x),\ \forall x \in \mathbb{Z}$, với $g : \mathbb{Z} \to \mathbb{Z}$. Vì $\ell \in T$ nên $f(x + \ell) = f(x)$, suy ra $(x + \ell) + f(x) = \ell g(x + \ell) \Rightarrow g(x + \ell) = g(x) + 1,\ \forall x \in \mathbb{Z}$ (2).

Đặt $h(x) = g(x) - \left[\dfrac{x}{\ell}\right]$. Khi đó $h(x + \ell) = g(x) + 1 - \left(\left[\dfrac{x}{\ell}\right] + 1\right) = h(x)$ (3). Vì $0 \le x - \ell\left[\dfrac{x}{\ell}\right] < \ell$, ta có $h(x) = h\left(x - \ell\left[\dfrac{x}{\ell}\right]\right)$. Vậy:
$$f(x) = -x + \ell g(x) = -x + \ell\left(\left[\frac{x}{\ell}\right] + h\left(x - \ell\left[\frac{x}{\ell}\right]\right)\right),\quad \forall x \in \mathbb{Z} \quad (6)$$
với $h : \{0, 1, 2, \dots, \ell - 1\} \to \mathbb{Z}$ là hàm số tùy ý. Thử lại thấy (6) thỏa mãn đề bài.

*Nhận xét.* Với $\ell = 1$: $f(x) = -x$ hoặc $f(x) = c$. Với $\ell = 2$: $f(x) = -x$ hoặc $f(x) = 2p$ (khi $x$ chẵn), $f(x) = 2q + 1$ (khi $x$ lẻ). Với $\ell = 3$: $f(x) = -x$ hoặc $f(3n) = 3p,\ f(3n + 1) = 3q + 2,\ f(3n + 2) = 3r + 1$.

**Bài toán 6.** *Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + y + f(y)) = f(x),\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Giả sử $A$ là một nhóm con của $(\mathbb{R}, +)$. Xét quan hệ tương đương $x \sim y \Leftrightarrow x - y \in A$. Tập $\mathbb{R}$ được phân hoạch thành các lớp tương đương. Theo Tiên đề chọn, từ mỗi lớp tương đương $e$ chọn một đại diện $y_e$. Đặt $r : \mathbb{R} \to \mathbb{R}$ xác định bởi $r(x) = y_e$ nếu $x \in e$, khi đó $x - r(x) \in A,\ \forall x \in \mathbb{R}$. Giả sử $g : \mathbb{R} \to A$ là hàm bất kì. Khi đó hàm số
$$f(x) = g(r(x)) - r(x),\quad \forall x \in \mathbb{R} \quad (1)$$
thỏa mãn yêu cầu đề bài. Thật vậy, $y + f(y) = (y - r(y)) + g(r(y)) \in A$, nên $x + y + f(y)$ và $x$ cùng thuộc một lớp tương đương, suy ra $r(x + y + f(y)) = r(x)$, dẫn đến $f(x + y + f(y)) = g(r(x)) - r(x) = f(x)$.

Ngược lại, giả sử $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + y + f(y)) = f(x)$ (2). Xét $A = \{y \in \mathbb{R} \mid f(x + y) = f(x),\ \forall x \in \mathbb{R}\}$. Dễ chứng minh $A$ là nhóm con của $(\mathbb{R}, +)$ và $x + f(x) \in A,\ \forall x \in \mathbb{R}$ (3). Xây dựng quan hệ $\sim$ và hàm đại diện $r(x)$ như trên, đặt $g(x) = x + f(x)$ thì $g : \mathbb{R} \to A$. Với mọi $x \in \mathbb{R}$, vì $x - r(x) \in A$ nên $f(x) = f(r(x) + (x - r(x))) = f(r(x)) = g(r(x)) - r(x)$. Vậy mọi nghiệm hàm đều có dạng (1).

*Ví dụ cụ thể:*
1) Chọn $A = \mathbb{R},\ r(x) = c,\ g(x) = a + c \Rightarrow f(x) = a$ (hàm hằng).
2) Chọn $A = \{0\},\ r(x) = x,\ g(x) = 0 \Rightarrow f(x) = -x$.
3) Chọn $A = \mathbb{Z},\ r(x) = \{x\}$:
   - $g(x) = n \Rightarrow f(x) = n - \{x\}$.
   - $g(x) = [x] \Rightarrow f(x) = -\{x\}$.
   - $g(x) = [5\sin(\pi x)] \Rightarrow f(x) = [5\sin(\pi\{x\})] - \{x\}$.

## 6. Trường hợp "tầm thường" $n = 1$ và $f : \mathbb{R}^+ \to \mathbb{R}^+$

**Bài toán 7.** *Tìm tất cả các hàm số $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn $f(x + y + f(y)) = f(x),\ \forall x, y \in \mathbb{R}^+$.*

**Lời giải.** Giả sử $A \ne \{0\}$ là một nhóm con của $(\mathbb{R}, +)$. Xây dựng quan hệ tương đương trên $\mathbb{R}^+$: $x \sim y \Leftrightarrow x - y \in A$. Từ mỗi lớp tương đương $e$ chọn đại diện $y_e$ và đặt $r(x) = y_e$ khi $x \in e$ (với $x - r(x) \in A$). Giả sử $g : \mathbb{R}^+ \to A$ thỏa mãn $g(x) > x,\ \forall x > 0$. Khi đó hàm số
$$f(x) = g(r(x)) - r(x),\quad \forall x \in \mathbb{R}^+ \quad (1)$$
thỏa mãn $f : \mathbb{R}^+ \to \mathbb{R}^+$ và $f(x + y + f(y)) = f(x)$.

Ngược lại, giả sử $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn (2). Đặt $A = \{a \in \mathbb{R} \mid f(x + a) = f(x),\ \forall x \in \mathbb{R}^+ \text{ sao cho } x + a > 0\}$. Từ (2) ta có $x + f(x) \in A,\ \forall x > 0$, nên $A \ne \{0\}$. Ta chứng minh $A$ là nhóm con của $(\mathbb{R}, +)$:
- Hiển nhiên $0 \in A$. Nếu $a \in A$ và $x > 0,\ x - a > 0$ thì $f(x) = f((x - a) + a) = f(x - a)$, suy ra $-a \in A$.
- Nếu $a, b \in A$ và $x > 0,\ x + a + b > 0$ thì $(x + a) + (x + b) = 2x + a + b > 0$, nên ít nhất một trong hai số $x + a, x + b$ dương. Không mất tính tổng quát giả sử $x + a > 0$; khi đó $f(x + a + b) = f(x + a) = f(x)$, suy ra $a + b \in A$.

Xây dựng hàm đại diện $r : \mathbb{R}^+ \to \mathbb{R}^+$ tương ứng với $A$ và đặt $g(x) = x + f(x) \in A$ (với $g(x) > x$). Vì $x - r(x) \in A$ nên $f(x) = f((x - r(x)) + r(x)) = f(r(x)) = g(r(x)) - r(x)$. Vậy tất cả các hàm số thỏa mãn đều có dạng (1).

*Chú ý (Ví dụ minh họa):*
1) Chọn $A = \mathbb{R},\ r(x) = c > 0,\ g(x) = d > c \Rightarrow f(x) = e = d - c > 0$ (hàm hằng dương).
2) Chọn $A = \mathbb{Z}$:
   - $r(x) = 1 + \{x\},\ g(x) = [x + 1 + 100\sin^2(2\pi x)] \Rightarrow f(x) = [2 + \{x\} + 100\sin^2(2\pi x)] - 1 - \{x\}$.
   - $r(x) = 2 + \{x\},\ g(x) = [x + \ln(x + 2021)] \Rightarrow f(x) = [2 + \{x\} + \ln(\{x\} + 2023)] - 2 - \{x\}$.
