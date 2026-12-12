---
layout: thtt_article
title: "Lời giải các bài toán thi học sinh giỏi Quốc gia THPT năm học 2005–2006 (Bảng A)"
slug: "06-loi-giai-cac-bai-toan-thi-hoc-sinh-gioi-quoc-gia-thpt-2005-2006-bang-a"
section: "Thi Học sinh giỏi Quốc gia"
author: "Vũ Đình Hòa (GV Trường ĐHSP Hà Nội)"
issue: 354
month: "12"
year: 2006
magazine_pages: "8–10, tiếp tr. 15"
pages: "8–10, 15"
lang: vi
permalink: /thtt/354/06-loi-giai-cac-bai-toan-thi-hoc-sinh-gioi-quoc-gia-thpt-2005-2006-bang-a/
---

## Ngày thứ nhất

### Bài 1

*Giải hệ phương trình:*

$$\begin{cases} \sqrt{x^2 - 2x + 6}\cdot\log_3(6 - y) = x \\ \sqrt{y^2 - 2y + 6}\cdot\log_3(6 - z) = y \\ \sqrt{z^2 - 2z + 6}\cdot\log_3(6 - x) = z. \end{cases}$$

**Lời giải.** Điều kiện xác định $x, y, z < 6$. Hệ đã cho tương đương với:

$$\begin{cases} \log_3(6 - y) = \dfrac{x}{\sqrt{x^2 - 2x + 6}} & (1) \\ \log_3(6 - z) = \dfrac{y}{\sqrt{y^2 - 2y + 6}} & (2) \\ \log_3(6 - x) = \dfrac{z}{\sqrt{z^2 - 2z + 6}}. & (3) \end{cases}$$

Nhận thấy $f(x) = \dfrac{x}{\sqrt{x^2 - 2x + 6}}$ là hàm tăng (do $f'(x) = \dfrac{6 - x}{(x^2 - 2x + 6)\sqrt{x^2 - 2x + 6}} > 0$ với $x < 6$), còn $g(x) = \log_3(6 - x)$ là hàm giảm với $x < 6$.

Nếu $(x, y, z)$ là một nghiệm của hệ, không mất tổng quát giả sử $x = \max\{x, y, z\}$:
1. $x \ge y \ge z$: Do $g$ giảm suy ra $\log_3(6 - y) \ge \log_3(6 - z) \ge \log_3(6 - x) \implies f(x) \ge f(y) \ge f(z) \implies x \ge z \ge y$ (do $f$ tăng). Kết hợp $y \ge z$ suy ra $y = z$, từ (1) và (2) suy ra $x = y = z$.
2. $x \ge z \ge y$: Tương tự $\log_3(6 - y) \ge \log_3(6 - x) \ge \log_3(6 - z) \implies z \ge x \ge y$. Do $x \ge z$ nên $z = x$, từ (1) và (3) lại có $x = y = z$.

Phương trình $f(x) = g(x)$ có nghiệm duy nhất $x = 3$ (vì vế trái tăng, vế phải giảm). Vậy hệ có nghiệm duy nhất $(x, y, z) = (3, 3, 3)$.

### Bài 2

*Cho tứ giác lồi $ABCD$. Xét một điểm $M$ di động trên đường thẳng $AB$ sao cho $M$ không trùng với $A$ và $B$. Gọi $N$ là giao điểm thứ hai khác $M$ của đường tròn $(MAC)$ và đường tròn $(MBD)$. Chứng minh rằng:*
1. *Điểm $N$ di động trên một đường tròn cố định;*
2. *Đường thẳng $MN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/hsgqg-a-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ giác lồi ABCD và hai đường tròn (MAC), (MBD)">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $I$ là giao điểm hai đường chéo của tứ giác $ABCD$ (h. 1; các vị trí khác của $M$ chứng minh hoàn toàn tương tự, có thể thay góc bằng nhau bởi góc bù nhau).
1. Thấy $DCIN$ là tứ giác nội tiếp vì $\widehat{ICN} = \widehat{IDN}\; (= \widehat{AMN})$. Do đó $N$ chạy trên đường tròn cố định $(ICD)$.
2. Qua $I$ kẻ đường thẳng $l \parallel AB$ cắt đường thẳng $MN$ tại $K$. Tứ giác $IKCN$ nội tiếp do $\widehat{ICN} = \widehat{IKN}\; (= \widehat{AMN})$. Do đó $K$ là giao điểm thứ hai của $l$ với đường tròn $(IDC)$ nên $K$ cố định. Vậy đường thẳng $MN$ luôn đi qua điểm $K$ cố định.

### Bài 3

*Cho $m, n > 3$ là các số nguyên và bảng ô vuông kích thước $m \times n$ ($m$ hàng, $n$ cột). Mỗi lần đặt $4$ viên bi vào $4$ ô vuông con (mỗi ô $1$ viên) tạo thành một trong bốn cấu hình chữ Z/S như hình 2. Hỏi có thể đặt bi sao cho số bi trong mọi ô vuông con đều bằng nhau hay không, nếu:*
1. *$m = 2004$ và $n = 2006$?*
2. *$m = 2005$ và $n = 2006$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/hsgqg-a-hinh-2.svg' | relative_url }}" alt="Hình 2 — Cấu hình 4 ô vuông">
  <figcaption>Hình 2: Cấu hình 4 ô vuông</figcaption>
</figure>

**Lời giải.**
1. Bằng cách thực hiện hai lần phép đặt bi (ghép hai cấu hình nằm ngang đối xứng nhau), ta đặt được vào mỗi ô vuông con của bảng $4 \times 2$ đúng $1$ viên bi. Vì $2004 \;\vdots\; 4$ và $2006 \;\vdots\; 2$, ta phân chia bảng $2004 \times 2006$ thành các bảng $4 \times 2$, suy ra có thể đặt vào mọi ô vuông con đúng $1$ viên bi. Câu trả lời là **Có**.
2. Giả sử có thể đặt vào mỗi ô vuông con của bảng $2005 \times 2006$ đúng $k$ viên bi ($k > 0$). Tô đen tất cả các ô thuộc các hàng lẻ và tô trắng các ô thuộc các hàng chẵn. Số ô đen là $1003 \times 2006$, số ô trắng là $1002 \times 2006$.
   Nhận thấy mỗi cấu hình 4 ô vuông bất kì luôn phủ đúng $2$ ô đen và $2$ ô trắng. Do đó tổng số bi trên các ô đen luôn bằng tổng số bi trên các ô trắng:
   $$1003 \cdot 2006 \cdot k = 1002 \cdot 2006 \cdot k \implies k = 0,$$
   vô lí. Vậy câu trả lời là **Không**.

## Ngày thứ hai

### Bài 4

*Cho hàm số $f(x) = -x + \sqrt{(a + x)(b + x)}$, trong đó $a, b$ là hai số thực dương khác nhau cho trước. Chứng minh rằng với mỗi số thực $s \in (0; 1)$ đều tồn tại duy nhất số thực dương $\alpha$ sao cho $f(\alpha) = \left(\dfrac{a^s + b^s}{2}\right)^{\frac{1}{s}}$.*

**Lời giải.** Hàm $f(x)$ liên tục trên $[0; +\infty)$. Ta chứng minh ba khẳng định:
- **a) $f(x)$ tăng ngặt trên $[0; +\infty)$:**
  $$f'(x) = -1 + \frac{2x + a + b}{2\sqrt{(a + x)(b + x)}} = \frac{(\sqrt{a + x} - \sqrt{b + x})^2}{2\sqrt{(a + x)(b + x)}} > 0 \quad (\text{vì } a \ne b).$$
- **b) $f(0) = \sqrt{ab}$ và $\displaystyle\lim_{x \to +\infty} f(x) = \dfrac{a + b}{2}$:**
  $$\lim_{x \to +\infty} f(x) = \lim_{x \to +\infty} \frac{-x^2 + (a + x)(b + x)}{x + \sqrt{(a + x)(b + x)}} = \lim_{x \to +\infty} \frac{a + b + \frac{ab}{x}}{1 + \sqrt{\left(\frac{a}{x} + 1\right)\left(\frac{b}{x} + 1\right)}} = \frac{a + b}{2}.$$
- **c) Với mọi $0 < s < 1$, ta có $\sqrt{ab} < \left(\dfrac{a^s + b^s}{2}\right)^{\frac{1}{s}} < \dfrac{a + b}{2}$:**
  BĐT trái hiển nhiên theo BĐT Cauchy (dấu bằng không xảy ra vì $a \ne b$). Đặt $m = \left(\dfrac{a^s + b^s}{2}\right)^{\frac{1}{s}}$, $x = \dfrac{a}{m},\; y = \dfrac{b}{m}$ thì $x^s + y^s = 2$. Theo BĐT Bernoulli (với $\dfrac{1}{s} > 1$):
  $$x = (1 + x^s - 1)^{\frac{1}{s}} \ge 1 + \frac{x^s - 1}{s}, \qquad y = (1 + y^s - 1)^{\frac{1}{s}} \ge 1 + \frac{y^s - 1}{s}$$
  (không đồng thời xảy ra đẳng thức). Cộng theo vế được $x + y > 2$, suy ra $m < \dfrac{a + b}{2}$.

Từ a), b), c) và định lí giá trị trung gian, phương trình $f(\alpha) = m$ có nghiệm dương duy nhất $\alpha$.

### Bài 5

*Hãy xác định tất cả các đa thức $P(x)$ với hệ số thực thỏa mãn hệ thức:*

$$P(x^2) + x(3P(x) + P(-x)) = (P(x))^2 + 2x^2 \qquad (1)$$

*với mọi số thực $x$.*

**Lời giải.** Dễ thấy $\deg P > 0$.
1. **Xét $\deg P = 1$:** Đặt $P(x) = ax + b$ ($a \ne 0$), thay vào (1) được:
   $$(a^2 - 3a + 2)x^2 + 2b(a - 2b)x + b^2 - b \equiv 0. \qquad (2)$$
   Từ (2) tìm được $(a, b) \in \{(1, 0),\; (2, 0),\; (2, 1)\}$, cho các đa thức $P(x) = x$, $P(x) = 2x$ và $P(x) = 2x + 1$.
2. **Xét $\deg P = n > 1$:** Đặt $P(x) = ax^n + S(x)$ ($a \ne 0$, $\deg S = k < n$) (3). Thế (3) vào (1):
   $$(a^2 - a)x^{2n} + (S(x))^2 - S(x^2) + 2ax^n S(x) \equiv (3 + (-1)^n)ax^{n+1} + (3S(x) + S(-x))x - 2x^2. \qquad (4)$$
   Vì bậc vế phải bằng $n + 1 < 2n$ nên $a^2 - a = 0 \implies a = 1$. Khi đó (4) trở thành:
   $$2x^n S(x) + (S(x))^2 - S(x^2) \equiv (3 + (-1)^n)x^{n+1} + (3S(x) + S(-x))x - 2x^2. \qquad (5)$$
   So sánh bậc hai vế của (5): $n + k = n + 1 \implies k = 1$. Thay $x = 0$ vào (5) được $(S(0))^2 - S(0) = 0 \implies S(0) \in \{0, 1\}$, nên $S(x) = px$ hoặc $S(x) = px + 1$.
   - *Trường hợp 1:* $S(x) = px$. Thế vào (5) được $(3 + (-1)^n - 2p)x^{n+1} - (p^2 - 3p + 2)x^2 \equiv 0$, suy ra $p = 1$ với $n$ lẻ, hoặc $p = 2$ với $n$ chẵn. Ta thu được $P(x) = x^{2m+1} + x$ và $P(x) = x^{2m} + 2x$ (thử lại đều thỏa mãn).
   - *Trường hợp 2:* $S(x) = px + 1$. Thế vào (5) thu được hệ số tự do (hoặc hệ số của $x^n$) dẫn đến $2 = 0$, vô lí.

Tóm lại, tất cả các đa thức cần tìm là $P(x) = x$, $P(x) = x^{2n} + 2x$, $P(x) = x^{2n+1} + x$ với $n \in \mathbb{N}$ tùy ý (chú ý $n = 0$ cho $P(x) = 2x + 1$ khi $2x^0 = 2$ — chính xác hơn là $P(x) = x,\; P(x) = 2x,\; P(x) = 2x + 1$ cùng hai họ $P(x) = x^{2n} + 2x$ và $P(x) = x^{2n+1} + x$ với $n \in \mathbb{N}^*$).

### Bài 6

*Xét tập hợp số $S$ có $2006$ phần tử. Ta gọi một tập con $T$ của $S$ là tập con "bướng bỉnh" nếu với hai số $u, v$ tùy ý (có thể $u = v$) thuộc $T$ luôn có $u + v \notin T$. Chứng minh rằng:*
1. *Nếu $S = \{1, 2, \dots, 2006\}$ thì mỗi tập con "bướng bỉnh" của $S$ đều có không quá $1003$ phần tử.*
2. *Nếu $S$ là tập hợp gồm $2006$ số nguyên dương tùy ý thì tồn tại một tập con "bướng bỉnh" của $S$ có $669$ phần tử.*

**Lời giải.**
1. Xét tập con "bướng bỉnh" $A = \{a_1 < a_2 < \dots < a_x\} \subset S = \{1, 2, \dots, 2006\}$. Khi đó tập $B = \{a_2 - a_1,\; a_3 - a_1, \dots,\; a_x - a_1\} \subset S$ có $x - 1$ phần tử. Vì $A$ "bướng bỉnh" nên $A \cap B = \varnothing$, suy ra $x + (x - 1) \le 2006 \implies x \le 1003$.
2. Giả sử $S = \{a_1, \dots, a_{2006}\}$. Gọi $P$ là tích tất cả các ước số lẻ của $\prod_{i=1}^{2006} a_i$. Dễ thấy tồn tại số nguyên tố $p = 3r + 2$ là ước của $3P + 2$; khi đó $p$ nguyên tố cùng nhau với mọi $a_i \in S$.
   Với mỗi $a \in S$, dãy $a, 2a, \dots, (p - 1)a$ là một hoán vị của $1, 2, \dots, p - 1$ theo $\bmod\, p$, nên tồn tại tập $A_a \subset \{1, 2, \dots, p - 1\}$ gồm đúng $r + 1$ số $x$ sao cho $xa \bmod p \in A = \{r + 1, \dots, 2r + 1\}$.
   Với mỗi $x \in \{1, 2, \dots, p - 1\}$, đặt $S_x = \{a \in S : xa \bmod p \in A\}$. Ta có:
   $$|S_1| + |S_2| + \dots + |S_{p-1}| = \sum_{a \in S} |A_a| = 2006(r + 1).$$
   Do đó tồn tại $x_0$ sao cho $|S_{x_0}| \ge \dfrac{2006(r + 1)}{3r + 1} > 668$, nên $|S_{x_0}| \ge 669$. Chọn $B \subset S_{x_0}$ gồm $669$ phần tử. Với mọi $u, v, w \in B$, ta có $x_0 u, x_0 v, x_0 w \bmod p \in \{r + 1, \dots, 2r + 1\}$, suy ra $x_0 u + x_0 v \not\equiv x_0 w \pmod p$, do đó $u + v \ne w$. Vậy $B$ là tập con "bướng bỉnh" gồm $669$ phần tử của $S$.
