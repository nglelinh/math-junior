---
layout: thtt_article
title: "Lời giải các bài toán thi học sinh giỏi Quốc gia THPT Bảng A – Năm học 2004–2005 (Tiếp theo kì trước)"
slug: "07-loi-giai-cac-bai-toan-thi-hsg-quoc-gia-thpt-bang-a-2004-2005"
section: "Thi học sinh giỏi Quốc gia"
author: "Vũ Đình Hòa"
issue: 341
month: "11"
year: 2005
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/341/07-loi-giai-cac-bai-toan-thi-hsg-quoc-gia-thpt-bang-a-2004-2005/
---

*Vũ Đình Hòa (ĐHSP Hà Nội)*

## Ngày thứ hai

### Bài 4
*Hãy tìm tất cả các hàm số $f$ xác định trên tập số thực $\mathbb{R}$, lấy giá trị trong $\mathbb{R}$ và thỏa mãn hệ thức*
$$f(f(x - y)) = f(x)\cdot f(y) - f(x) + f(y) - xy$$
*với mọi số thực $x, y$.*

**Lời giải.** Giả sử $f : \mathbb{R} \to \mathbb{R}$ là hàm số thỏa mãn hệ thức của đề bài, nghĩa là
$$f(f(x - y)) = f(x)\cdot f(y) - f(x) + f(y) - xy \tag{1}$$
với mọi $x, y$ thuộc $\mathbb{R}$. Đặt $f(0) = a$.

Thế $x = y = 0$ vào (1), ta được
$$f(a) = a^2. \tag{2}$$
Thế $x = y$ vào (1), với lưu ý tới (2), ta được:
$$(f(x))^2 = x^2 + a^2, \quad \forall x \in \mathbb{R}. \tag{3}$$
Suy ra $(f(x))^2 = (f(-x))^2, \forall x \in \mathbb{R}$, hay
$$(f(x) + f(-x))(f(x) - f(-x)) = 0, \quad \forall x \in \mathbb{R}. \tag{4}$$

Giả sử tồn tại $x_0 \ne 0$ sao cho $f(x_0) = f(-x_0)$.
Thế $y = 0$ vào (1), được:
$$f(f(x)) = a\cdot f(x) - f(x) + a, \quad \forall x \in \mathbb{R}. \tag{5}$$
Thế $x = 0, y = -x$ vào (1), ta được:
$$f(f(x)) = a\cdot f(-x) + f(-x) - a, \quad \forall x \in \mathbb{R}. \tag{6}$$
Từ (5) và (6) suy ra:
$$a\cdot (f(-x) - f(x)) + f(x) + f(-x) = 2a, \quad \forall x \in \mathbb{R}. \tag{7}$$
Thế $x = x_0$ vào (7), ta được: $f(x_0) = a$ ($*$).

Mặt khác, từ (3) suy ra nếu $f(x_1) = f(x_2)$ thì $x_1^2 = x_2^2$. Vì thế, từ ($*$) suy ra $x_0 = 0$, trái với giả thiết $x_0 \ne 0$. Mâu thuẫn chứng tỏ $f(x) \ne f(-x), \forall x \ne 0$. Do đó, từ (4) suy ra
$$f(x) = -f(-x), \quad \forall x \ne 0. \tag{8}$$
Thế (8) vào (7), ta được:
$$a\cdot (f(x) - 1) = 0, \quad \forall x \ne 0.$$
Suy ra $a = 0$, vì nếu ngược lại, $a \ne 0$, thì $f(x) = 1, \forall x \ne 0$, trái với (8).

Do đó, từ (3) có:
$$(f(x))^2 = x^2, \quad \forall x \in \mathbb{R}. \tag{9}$$
Giả sử tồn tại $x_0 \ne 0$ sao cho $f(x_0) = x_0$. Khi đó theo (5) ta phải có
$$x_0 = f(x_0) = -f(f(x_0)) = -f(x_0) = -x_0.$$
Mâu thuẫn chứng tỏ $f(x) \ne x, \forall x \ne 0$. Vì vậy, từ (9) ta được: $f(x) = -x, \forall x \in \mathbb{R}$.

Ngược lại, kiểm tra trực tiếp, ta thấy hàm số tìm được ở trên thỏa mãn các yêu cầu của đề bài. Vậy hàm số $f(x) = -x, x \in \mathbb{R}$, là hàm số duy nhất cần tìm.

---

### Bài 5
*Hãy tìm tất cả các bộ ba số tự nhiên $(x, y, n)$ thỏa mãn hệ thức*
$$\frac{x! + y!}{n!} = 3^n.$$
*(Quy ước: $0! = 1$.)*

**Lời giải.** Viết lại hệ thức của đề bài dưới dạng
$$x! + y! = 3^n \cdot n!. \tag{1}$$
Giả sử $(x, y, n)$ là bộ số tự nhiên thỏa mãn (1). Dễ thấy phải có $n \ge 1$; và không mất tổng quát, có thể giả sử $x \le y$. Khi đó xảy ra:

**1) Trường hợp 1:** $x \le n$. Ta có:
$$(1) \iff 1 + \frac{y!}{x!} = 3^n \cdot \frac{n!}{x!}. \tag{2}$$
Suy ra $1 + \dfrac{y!}{x!} \equiv 0 \pmod{3}$. Từ đây, lưu ý rằng tích của ba số nguyên liên tiếp là một số chia hết cho $3$ và $n \ge 1$, suy ra $x < y \le x + 2$.

- Nếu $y = x + 2$ thì từ (2) ta có:
$$1 + (x + 1)(x + 2) = 3^n \cdot \frac{n!}{x!}. \tag{3}$$
Với lưu ý rằng tích của hai số nguyên liên tiếp là một số chia hết cho $2$, từ (3) suy ra $n \le x + 1$.
  - Nếu $n = x$ thì từ (3) ta được $1 + (x + 1)(x + 2) = 3^x$, hay $x^2 + 3x + 3 = 3^x$ (4). Vì $x \ge 1$ nên từ (4) suy ra $x \equiv 0 \pmod{3}$. Do đó, phải có $x \ge 3$. Khi đó, từ (4) ta có $-3 = x^2 + 3x - 3^x \equiv 0 \pmod{9}$. Điều vô lí nhận được chứng tỏ $n \ne x$.
  - Với $n = x + 1$, từ (3) ta có $1 + (x + 1)(x + 2) = 3^n(x + 1)$. Suy ra $x + 1$ là ước nguyên dương của $1$. Do đó $x = 0$, kéo theo $y = 2$ và $n = 1$.

- Nếu $y = x + 1$ thì từ (2) ta có:
$$x + 2 = 3^n \cdot \frac{n!}{x!}. \tag{5}$$
Với chú ý rằng $n \ge 1$, từ (5) suy ra $x \ge 1$. Do đó $x + 2 \equiv 1 \pmod{x + 1}$. Vì thế, từ (5) suy ra $n = x$. Khi đó, từ (5) ta có $x + 2 = 3^x$ (6). Dễ thấy, có duy nhất giá trị $x = 1$ thỏa mãn (6), ta được bộ số $(x = 1, y = 2, n = 1)$.

Vậy trong trường hợp này, nếu bộ số tự nhiên $(x, y, n)$ thỏa mãn (1) thì $(x, y, n) = (0, 2, 1)$ hoặc $(x, y, n) = (1, 2, 1)$.

**2) Trường hợp 2:** $x > n$. Ta có:
$$(1) \iff \frac{x!}{n!} + \frac{y!}{n!} = 3^n. \tag{7}$$
Với lưu ý rằng $n + 1$ và $n + 2$ không thể đồng thời là các lũy thừa của $3$, từ (7) suy ra $x = n + 1$. Khi đó, từ (7):
$$n + 1 + \frac{y!}{n!} = 3^n. \tag{8}$$
Vì $y \ge x$ nên $y \ge n + 1$. Đặt $A = \dfrac{y!}{(n + 1)!}$. Khi đó có thể viết hệ thức (8) dưới dạng:
$$(n + 1)(1 + A) = 3^n. \tag{9}$$
Rõ ràng, nếu $y \ge n + 4$ thì $A \equiv 0 \pmod{3}$; vì thế, $A + 1$ không thể là một lũy thừa của $3$. Do đó, từ (9) suy ra $y \le n + 3$.

- Nếu $y = n + 3$ thì $A = (n + 2)(n + 3)$. Do đó, từ (9) ta có $(n + 1)(1 + (n + 2)(n + 3)) = 3^n$, hay $(n + 2)^3 - 1 = 3^n$ (10). Suy ra $n > 2$ và $n + 2 \equiv 1 \pmod{3}$. Đặt $n + 2 = 3k + 1$, $k \ge 2$. Khi đó, (10) trở thành $9k(3k^2 + 3k + 1) = 3^{3k - 1}$. Suy ra $3k^2 + 3k + 1$ là một lũy thừa của $3$. Điều vô lí vừa nhận được chứng tỏ $y \ne n + 3$.
- Nếu $y = n + 2$ thì $A = n + 2$. Do đó, từ (9): $(n + 1)(n + 3) = 3^n$ (11). Vì $n + 1$ và $n + 3$ không thể đồng thời là các lũy thừa của $3$ nên không tồn tại $n$ thỏa mãn (11). Do đó $y \ne n + 2$.
- Với $y = n + 1$, ta có $A = 1$. Do đó, từ (9) ta được: $2(n + 1) = 3^n$. Rõ ràng, không tồn tại $n$ thỏa mãn hệ thức vừa nêu. Do vậy $y \ne n + 1$.

Như vậy, nếu bộ số tự nhiên $(x, y, n)$ với $x \le y$ thỏa mãn (1) thì không thể có $x > n$.

Tóm lại, nếu $(x, y, n)$ là bộ số tự nhiên thỏa mãn (1) thì $(x, y, n) \in \{(0, 2, 1), (2, 0, 1), (1, 2, 1), (2, 1, 1)\}$. Ngược lại, kiểm tra trực tiếp, dễ thấy tất cả bốn bộ số vừa nêu đều thỏa mãn (1). Vậy bốn bộ số nêu trên là tất cả các bộ số cần tìm theo yêu cầu của đề bài.

---

### Bài 6
*Xét dãy số thực $(x_n), n = 1, 2, 3, \dots$, xác định bởi: $x_1 = a$ và $x_{n+1} = 3x_n^3 - 7x_n^2 + 5x_n$ với mọi $n = 1, 2, 3, \dots$ trong đó $a$ là một số thực.*

*Hãy xác định tất cả các giá trị của $a$ để dãy số $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Hãy tìm giới hạn của dãy số $(x_n)$ trong các trường hợp đó.*

**Lời giải.** Xét hàm số $f(x) = 3x^3 - 7x^2 + 5x$. Khi đó, có thể viết hệ thức xác định dãy $(x_n)$ dưới dạng $x_{n+1} = f(x_n)$ với mọi $n = 1, 2, 3, \dots$

Ta có $f'(x) = 9x^2 - 14x + 5$. Từ đó, ta có bảng biến thiên sau của hàm $f(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/hsg-qg-bai-6-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x) = 3x^3 - 7x^2 + 5x">
  <figcaption>Bảng biến thiên của hàm số $f(x) = 3x^3 - 7x^2 + 5x$</figcaption>
</figure>

Vì $f(x) - x = 3x^3 - 7x^2 + 4x = x(x - 1)(3x - 4)$ nên:
- (1) $f(x) = x \iff x = 0$ hoặc $x = 1$ hoặc $x = \dfrac{4}{3}$;
- (2) $f(x) < x$ khi $x < 0$;
- (3) $f(x) > x$ khi $x > \dfrac{4}{3}$.

Hơn nữa, do $f(0) = 0$, $f\!\left(\dfrac{4}{3}\right) = \dfrac{4}{3}$ và $\dfrac{275}{243} < \dfrac{4}{3}$ nên từ sự biến thiên của hàm $f$ trên $\mathbb{R}$ suy ra:
- (4) Với mọi $x \in (-\infty; 0)$ luôn có $f(x) \in (-\infty; 0)$;
- (5) Với mọi $x \in \left(0; \dfrac{4}{3}\right)$ luôn có $f(x) \in \left(0; \dfrac{4}{3}\right)$;
- (6) Với mọi $x \in \left(\dfrac{4}{3}; +\infty\right)$ luôn có $f(x) \in \left(\dfrac{4}{3}; +\infty\right)$.

Xét các trường hợp:

- **Trường hợp 1:** $a < 0$. Khi đó từ (4) suy ra $x_n \in (-\infty; 0), \forall n \ge 1$; và từ (2) suy ra $x_2 = f(x_1) < x_1$. Từ đó, do hàm số $f(x)$ đồng biến trên khoảng $(-\infty; 0)$, dễ chứng minh được rằng dãy $(x_n)$ là một dãy số giảm. Kết hợp điều này với (1), suy ra nếu $(x_n)$ là dãy hội tụ và $\lim_{n \to +\infty} x_n = \alpha$ thì phải có $\alpha \in \left\{0; 1; \dfrac{4}{3}\right\}$ và $\alpha < a$. Vì $a < 0$ nên không thể có số $\alpha$ thỏa mãn đồng thời hai điều kiện nêu trên. Điều này chứng tỏ dãy $(x_n)$ không là dãy hội tụ.

- **Trường hợp 2:** $a > \dfrac{4}{3}$. Khi đó từ (6) suy ra $x_n \in \left(\dfrac{4}{3}; +\infty\right), \forall n \ge 1$; và từ (3) suy ra $x_1 < f(x_1) = x_2$. Do hàm số $f(x)$ đồng biến trên $\left(\dfrac{4}{3}; +\infty\right)$, dễ dàng chứng minh được dãy $(x_n)$ là một dãy số tăng. Nếu $(x_n)$ hội tụ về $\alpha$ thì phải có $\alpha \in \left\{0; 1; \dfrac{4}{3}\right\}$ và $\alpha > a$, vô lí vì $a > \dfrac{4}{3}$. Điều này chứng tỏ dãy $(x_n)$ không là dãy hội tụ.

- **Trường hợp 3:** $a = 0$. Khi đó, dãy $(x_n)$ là dãy hằng $x_n = 0, \forall n \ge 1$. Vì vậy, $(x_n)$ là dãy hội tụ và $\lim_{n \to +\infty} x_n = 0$.

- **Trường hợp 4:** $a = \dfrac{4}{3}$. Khi đó, dãy $(x_n)$ là dãy hằng $x_n = \dfrac{4}{3}, \forall n \ge 1$. Vì vậy, $(x_n)$ là dãy hội tụ và $\lim_{n \to +\infty} x_n = \dfrac{4}{3}$.

- **Trường hợp 5:** $0 < a < \dfrac{4}{3}$. Khi đó, từ (5) suy ra $x_n \in \left(0; \dfrac{4}{3}\right), \forall n \ge 1$. Ta có:
$$|x_{n+1} - 1| = |3x_n^3 - 7x_n^2 + 5x_n - 1| = (x_n - 1)^2 \cdot |3x_n - 1|, \quad \forall n \ge 1. \tag{7}$$
Vì $x_n \in \left(0; \dfrac{4}{3}\right), \forall n \ge 1$ nên $|3x_n - 1| < 1, \forall n \ge 1$ *(với lưu ý $3x_n - 1 \in (-1; 3)$, chính xác hơn $|3x_n - 1| < 3$, ta cũng có thể kiểm tra trực tiếp $x_2 \in \left(0; \frac{275}{243}\right]$ nên từ $n \ge 2$ có $x_n \in \left(0; \frac{275}{243}\right]$)*. Theo lời giải trên báo, từ (7) suy ra $|x_{n+1} - 1| < (x_n - 1)^2, \forall n \ge 1$. Bằng quy nạp theo $n$, dễ chứng minh được
$$|x_n - 1| < (a - 1)^{2^{n-1}}, \quad \forall n \ge 1. \tag{8}$$
Vì $a \in \left(0; \dfrac{4}{3}\right)$ nên $|a - 1| < 1$. Do đó $\lim_{n \to +\infty} (a - 1)^{2^{n-1}} = 0$. Vì thế, từ (8) suy ra dãy $(x_n)$ là dãy hội tụ và $\lim_{n \to +\infty} x_n = 1$.

**Kết luận:** Dãy $(x_n)$ là dãy hội tụ khi và chỉ khi $a \in \left[0; \dfrac{4}{3}\right]$. Và khi đó:
- $\lim_{n \to +\infty} x_n = 0$ với $a = 0$;
- $\lim_{n \to +\infty} x_n = \dfrac{4}{3}$ nếu $a = \dfrac{4}{3}$;
- $\lim_{n \to +\infty} x_n = 1$ nếu $a \in \left(0; \dfrac{4}{3}\right)$.

*Chú ý:* Có thể khảo sát sự hội tụ của dãy $(x_n)$ trong trường hợp $a \in \left(0; \dfrac{4}{3}\right)$ bằng cách khảo sát tính đơn điệu và bị chặn của nó. Tuy nhiên, việc khảo sát theo cách đó sẽ phức tạp hơn việc khảo sát theo cách đã trình bày trong lời giải trên.
