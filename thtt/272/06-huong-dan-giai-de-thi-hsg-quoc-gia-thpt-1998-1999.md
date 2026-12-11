---
layout: thtt_article
title: "Hướng dẫn giải đề thi học sinh giỏi toán quốc gia THPT năm học 1998–1999 (Bảng A)"
slug: "06-huong-dan-giai-de-thi-hsg-quoc-gia-thpt-1998-1999"
section: "Các kì thi toán"
author: "Đặng Hùng Thắng (Hà Nội)"
issue: 272
month: "02"
year: 2000
magazine_pages: "5–6, 8"
pages: "5–6, 8"
lang: vi
permalink: /thtt/272/06-huong-dan-giai-de-thi-hsg-quoc-gia-thpt-1998-1999/
---

## BẢNG A

### Bài 1

Giải hệ phương trình
$$\begin{cases} (1 + 4^{2x - y}) \cdot 5^{1 - 2x + y} = 1 + 2^{2x - y + 1} \\ y^3 + 4x + 1 + \ln(y^2 + 2x) = 0. \end{cases}$$

**Giải.** Điều kiện để biểu thức có nghĩa là $y^2 + 2x > 0$.

Đặt $t = 2x - y$ thì phương trình thứ nhất của hệ trở thành:
$$(1 + 4^t) \cdot 5^{1 - t} = 1 + 2^{t + 1} \tag{1}$$
$$\iff \frac{1 + 4^t}{5^t} = \frac{1 + 2^{t + 1}}{5}.$$

Vế trái là hàm nghịch biến, vế phải là hàm đồng biến nên $t = 1$ là nghiệm duy nhất của $(1)$.

Vậy $2x - y = 1 \implies x = \dfrac{y + 1}{2}$. Thế vào phương trình thứ hai của hệ ta được:
$$y^3 + 2y + 3 + \ln(y^2 + y + 1) = 0. \tag{2}$$

Vế trái là hàm đồng biến do đó $y = -1$ là nghiệm duy nhất của $(2)$.

**Đáp số:** $x = 0, y = -1$.

### Bài 2

Gọi $A', B', C'$ lần lượt là trung điểm của các cung $BC, CA, AB$ không chứa các điểm $A, B, C$ của đường tròn ngoại tiếp tam giác $ABC$. Các cạnh $BC, CA$ và $AB$ cắt các cặp đoạn thẳng $C'A', A'B'$; $A'B', B'C'$ và $B'C', C'A'$ lần lượt ở các cặp điểm $M, N$; $P, Q$ và $R, S$. Chứng minh rằng $MN = PQ = RS$ khi và chỉ khi tam giác $ABC$ là tam giác đều.

**Giải.** Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Từ giả thiết suy ra $AA', BB'$ và $CC'$ đồng quy ở $I$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/figures/fig-hsg-qg-1999-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2 đề thi HSG quốc gia 1998–1999">
  <figcaption>Hình minh họa Bài 2 (Bảng A)</figcaption>
</figure>

Dễ thấy tứ giác $IQB'C$ là tứ giác nội tiếp. Suy ra $\angle QIB' = \angle ABB'$ ($= \angle ACB'$) $\implies IQ \parallel AB$.

Tương tự ta chứng minh được $IM \parallel AB$, $IP \parallel BC$, $IS \parallel BC$, $IN \parallel CA$ và $IR \parallel CA$. Từ các kết quả trên suy ra
$$\triangle IMN \sim \triangle QIP \sim \triangle RSI \sim \triangle ABC.$$
Các tứ giác $IQAR$, $ISBM$ và $INCP$ là các hình thoi. Do đó:
$$\frac{MN}{BC} = \frac{IM}{AB} = \frac{IN}{AC} = \frac{MN + IM + IN}{2p} = \frac{MN + BM + NC}{2p} = \frac{BC}{2p}.$$
Suy ra $MN = \dfrac{BC^2}{2p}$.

Tương tự $PQ = \dfrac{CA^2}{2p}$, $RS = \dfrac{AB^2}{2p}$.

Vậy $MN = PQ = RS \iff \triangle ABC$ đều.

### Bài 3

Cho hai dãy số $\{x_n\}_{n=0}^{\infty}$ và $\{y_n\}_{n=0}^{\infty}$ được xác định như sau:
$$x_0 = 1,\; x_1 = 4 \text{ và } x_{n+2} = 3x_{n+1} - x_n \text{ với mọi } n = 0, 1, 2, \dots$$
$$y_0 = 1,\; y_1 = 2 \text{ và } y_{n+2} = 3y_{n+1} - y_n \text{ với mọi } n = 0, 1, 2, \dots$$

1. Chứng minh rằng $x_n^2 - 5y_n^2 + 4 = 0$ với mọi $n = 0, 1, 2, \dots$
2. Giả sử $a, b$ là các số nguyên dương mà $a^2 - 5b^2 + 4 = 0$. Chứng minh rằng tồn tại số tự nhiên $k$ sao cho $x_k = a$ và $y_k = b$.

**Giải.**

a) Từ công thức xác định dãy $(x_n)$ suy ra
$$x_n^2 - 3x_nx_{n-1} + x_{n-1}^2 = x_{n-1}^2 - 3x_{n-1}x_{n-2} + x_{n-2}^2.$$
Từ đó với mọi $n \ge 1$ có:
$$x_n^2 - 3x_nx_{n-1} + x_{n-1}^2 = 5.$$
Do đó:
$$x_n^2 = 7x_{n-1}^2 - x_{n-2}^2 + 10. \tag{1}$$
Tương tự:
$$y_n^2 = 7y_{n-1}^2 - y_{n-2}^2 - 2. \tag{2}$$
Từ $(1)$ và $(2)$ suy ra:
$$x_n^2 - 5y_n^2 + 4 = 7(x_{n-1}^2 - 5y_{n-1}^2) - (x_{n-2}^2 - 5y_{n-2}^2) + 24. \tag{3}$$
Từ hệ thức $(3)$ bằng phương pháp quy nạp dễ thấy $x_n^2 - 5y_n^2 + 4 = 0$ với mọi $n = 0, 1, 2, \dots$

b) Trước hết bằng phương pháp quy nạp ta chứng minh được:
$$\begin{cases} x_{n+1} = \dfrac{3x_n + 5y_n}{2} & (4) \\[6pt] y_{n+1} = \dfrac{x_n + 3y_n}{2} & (5) \end{cases}$$

Nếu $a = 1 \implies b = 1$. Vậy $x_0 = a, y_0 = b$.

Nếu $a > 1 \implies b > 1$. Xét $a_1 = \dfrac{3a - 5b}{2}$, $b_1 = \dfrac{3b - a}{2}$.

Vì $a^2 - 5b^2 = -4 \implies a \equiv b \pmod{2} \implies a_1, b_1 \in \mathbb{Z}$.

Ta có thể kiểm tra được rằng $a_1, b_1 \in \mathbb{N}^*$ và
$$\begin{cases} a_1^2 - 5b_1^2 = a^2 - 5b^2 = -4 \\ a_1 < a. \end{cases}$$

Tiếp tục như vậy sau $k$ bước ta sẽ thu được $k + 1$ cặp số nguyên dương $(a_0, b_0), (a_1, b_1), \dots, (a_k, b_k)$ với
$$\begin{cases} a_0 = a,\; b_0 = b \\ a_i^2 - 5b_i^2 + 4 = 0,\; a_{i+1} < a_i \quad (i = 0, 1, 2, \dots, k - 1) \\ a_{i+1} = \dfrac{3a_i - 5b_i}{2},\; b_{i+1} = \dfrac{3b_i - a_i}{2} \end{cases} \tag{6}$$
và $a_k = b_k = 1$.

Vậy $a_k = x_0, b_k = y_0$.

Từ $(6)$ ta có:
$$a_i = \frac{3a_{i+1} + 5b_{i+1}}{2},\quad b_i = \frac{a_{i+1} + 3b_{i+1}}{2}. \tag{7}$$

Từ $(4), (5), (6)$ và $(7)$ rút ra $a = x_k, b = y_k$.

### Bài 4

Xét các số thực dương $a, b, c$ thỏa mãn điều kiện:
$$abc + a + c = b.$$
Tìm giá trị lớn nhất của biểu thức:
$$P = \frac{2}{a^2 + 1} - \frac{2}{b^2 + 1} + \frac{3}{c^2 + 1}.$$

**Giải.** Viết lại các điều kiện của đề bài dưới dạng $ac + \dfrac{a}{b} + \dfrac{c}{b} = 1$.

Vì $a, b, c > 0$ nên suy ra tồn tại $A, B, C \in (0, \pi)$ sao cho $A + B + C = \pi$ và $a = \operatorname{tg}\dfrac{A}{2}$, $\dfrac{1}{b} = \operatorname{tg}\dfrac{B}{2}$, $\dfrac{1}{c} = \operatorname{tg}\dfrac{C}{2}$.

Từ đó tính được:
$$P = -3\sin^2\frac{C}{2} + 2\sin\frac{C}{2}\cos\frac{A - B}{2} + 3.$$

Vậy:
$$P \le \frac{1}{3}\cos^2\frac{A - B}{2} + 3 \le \frac{1}{3} + 3 = \frac{10}{3}.$$

Có thể chỉ ra các giá trị $a, b, c$ thỏa mãn điều kiện đề bài để đạt giá trị $P = \dfrac{10}{3}$. Vậy $\max P = \dfrac{10}{3}$.

### Bài 5

Trong không gian cho bốn tia phân biệt $Ox, Oy, Oz, Ot$ đôi một hợp với nhau những góc bằng nhau.

1. Xác định độ lớn của góc tạo bởi hai tia bất kì trong bốn tia đó.
2. Giả sử $Or$ là một tia khác bốn tia đã cho. Gọi $\alpha, \beta, \gamma, \delta$ lần lượt là các góc tạo bởi $Or$ và $Ox, Oy, Oz, Ot$. Đặt:
$$p = \cos\alpha + \cos\beta + \cos\gamma + \cos\delta,$$
$$q = \cos^2\alpha + \cos^2\beta + \cos^2\gamma + \cos^2\delta.$$
Chứng minh rằng $p$ và $q$ không thay đổi khi $Or$ quay xung quanh $O$.

**Giải.** Trên các tia $Ox, Oy, Oz$ và $Ot$ lần lượt lấy các vectơ đơn vị $\overrightarrow{OA_1} = \overrightarrow{e_1}$, $\overrightarrow{OA_2} = \overrightarrow{e_2}$, $\overrightarrow{OA_3} = \overrightarrow{e_3}$ và $\overrightarrow{OA_4} = \overrightarrow{e_4}$. Gọi $\varphi$ là góc tạo bởi hai tia bất kì trong $4$ tia đã cho.

1) Dễ dàng chứng minh được $A_1A_2A_3A_4$ là một tứ diện đều. Suy ra $\overrightarrow{e_1} + \overrightarrow{e_2} + \overrightarrow{e_3} + \overrightarrow{e_4} = \overrightarrow{0}$.

Vậy $0 = (\overrightarrow{e_1} + \overrightarrow{e_2} + \overrightarrow{e_3} + \overrightarrow{e_4})^2 = 4 + 12\cos\varphi \implies \cos\varphi = -\dfrac{1}{3}$.

2) Kí hiệu lại $\alpha, \beta, \gamma, \delta$ bởi $\alpha_1, \alpha_2, \alpha_3, \alpha_4$. Trên $Or$ lấy vectơ đơn vị $\overrightarrow{e}$. Ta có:
$$p = \sum_{i=1}^{4} \cos\alpha_i = \sum_{i=1}^{4} \overrightarrow{e} \cdot \overrightarrow{e_i} = \overrightarrow{e} \cdot \sum_{i=1}^{4} \overrightarrow{e_i} = 0,$$
$$q = \sum_{i=1}^{4} \cos^2\alpha_i = \sum_{i=1}^{4} (\overrightarrow{e} \cdot \overrightarrow{e_i})^2.$$

Biểu diễn $\overrightarrow{e}$ dưới dạng $\overrightarrow{e} = x_1\overrightarrow{e_1} + x_2\overrightarrow{e_2} + x_3\overrightarrow{e_3} + x_4\overrightarrow{e_4}$. Ta có:
$$\overrightarrow{e_i} \cdot \overrightarrow{e} = \frac{4}{3}x_i - \frac{1}{3}\sum_{j=1}^{4} x_j.$$
Suy ra $\displaystyle\sum_{i=1}^{4} (\overrightarrow{e_i} \cdot \overrightarrow{e})\overrightarrow{e_i} = \frac{4}{3}\overrightarrow{e}$, nên
$$\sum_{i=1}^{4} (\overrightarrow{e} \cdot \overrightarrow{e_i})^2 = \frac{4}{3}\overrightarrow{e}^2 = \frac{4}{3}.$$

Vậy $p = 0, q = \dfrac{4}{3}$.

### Bài 6

Cho tập hợp $T$ gồm tất cả các số tự nhiên không vượt quá $1999$. Hãy tìm tất cả các hàm số $f$ xác định trên $\mathbb{N}$, lấy giá trị trên $T$ và thỏa mãn đồng thời các điều kiện sau:

i) $f(t) = t$ với mọi $t \in T$.

ii) $f(m + n) = f(f(m) + f(n))$ với mọi $m, n \in \mathbb{N}$. ($\mathbb{N}$ là tập hợp các số tự nhiên).

**Giải.** Giả sử $f$ là hàm số cần tìm. Đặt $f(2000) = a$, $b = 2000 - a$. Ta có $1 \le b \le 2000$.

Ta có các nhận xét sau (dễ chứng minh bằng quy nạp):

- *Nhận xét 1:* Với mọi $r$ mà $0 \le r < b$ ta có $f(2000 + r) = a + r$.
- *Nhận xét 2:* Với mọi $k \in \mathbb{N}$, $0 \le r < b$ ta có $f(2000 + kb + r) = a + r$.

Từ hai nhận xét trên ta suy ra nếu $f$ là hàm cần tìm thì:
$$\begin{cases} f(t) = t & \forall t \in T \\ f(2000) = a \\ f(2000 + m) = a + r \end{cases} \tag{*}$$
ở đó $r \equiv m \pmod{2000 - a}$, $0 \le r < 2000 - a$.

Ngược lại cho $a \in T$. Xét hàm số $f$ xác định trên $\mathbb{N}$ thỏa mãn $(*)$. Dễ thấy $f(n) \in T$ $\forall n \in \mathbb{N}$. Ta cần kiểm tra:
$$f(m + n) = f(f(m) + f(n)) \quad \forall m, n \in \mathbb{N}. \tag{1}$$

Việc kiểm tra này dựa trên các nhận xét sau (dễ chứng minh):

- *Nhận xét 3:* $f(n + b) = f(n)$ $\forall n \ge a$, $b = 2000 - a$.
- *Nhận xét 4:* $n \equiv f(n) \pmod{b}$ $\forall n \in \mathbb{N}$.

Bây giờ, chỉ cần chứng minh $(1)$ cho trường hợp có ít nhất một trong hai số $m, n$ không thuộc $T$. Giả sử $m \ge 2000$. Khi đó $m + n \ge 2000 > a$ và $f(m) + f(n) \ge a$ (do $f(m) \ge a$). Mà $m + n \equiv f(n) + f(m) \pmod{b}$ (theo nhận xét 4). Thành thử do nhận xét 3 $\implies f(m + n) = f(f(m) + f(n))$.

**Kết luận:** Tất cả các hàm thỏa mãn đầu bài được xác định theo công thức $(*)$ với mỗi $a \in T$ cho trước. Thành thử có $2000$ hàm như vậy.
