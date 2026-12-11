---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 268)"
slug: "11-giai-bai-ky-truoc-268"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 272
month: "02"
year: 2000
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/272/11-giai-bai-ky-truoc-268/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/268

Tìm số nguyên dương $n$ nhỏ nhất thỏa mãn điều kiện: với mỗi số nguyên dương $m < 1999$ đều tồn tại số nguyên $k$ sao cho
$$\frac{m}{1999} < \frac{k}{n} < \frac{m + 1}{2000}.$$

**Lời giải** *(Dựa theo lời giải của Bùi Văn Tuấn, 9A, THCS Tự Cường, Tiên Lãng, Hải Phòng).*

Ta để ý: Với các số dương $a, b, c, d$ nếu ta có $\dfrac{a}{b} < \dfrac{c}{d}$ thì ta có thể suy ra
$$\frac{a}{b} < \frac{a + c}{b + d} < \frac{c}{d}. \tag{1}$$

Với $a = m < 1999$, $b = 1999$, $c = m + 1$, $d = 2000$. Theo $(1)$, ta có:
$$\frac{m}{1999} < \frac{2m + 1}{3999} < \frac{m + 1}{2000}. \tag{2}$$

Như vậy với $n = 3999$ thì với mỗi số nguyên dương $m < 1999$ luôn tồn tại số nguyên $k = 2m + 1$ để có
$$\frac{m}{1999} < \frac{k}{n} < \frac{m + 1}{2000}. \tag{3}$$

Nếu $n < 3999$ hay $n \le 3998$ thì với $m = 1998$ ta có:
$$\frac{1998}{1999} < \frac{k}{n} < \frac{1999}{2000} \iff \frac{1}{1999} > \frac{n - k}{n} > \frac{1}{2000}. \tag{4}$$

Đặt $k' = n - k$ ta có:
$$(4) \iff 1999k' < n < 2000k'. \tag{5}$$

- Nếu $k' = 1$ không tồn tại $n$ để có $(5)$.
- Nếu $k' = 2$ có $3998 < n < 4000 \implies n = 3999$ *(bản in ghi $3998 < n < 2000$)*.

Vậy số nguyên dương $n$ nhỏ nhất thỏa mãn $(3)$ với mỗi số nguyên dương $m < 1999$ luôn tồn tại số $k = 2m + 1$ là $3999$.

*Nhận xét:* Nhiều bạn học sinh ở các tỉnh Phú Thọ, Hà Tây, Hà Nam, Hà Nội, Hải Dương, Hưng Yên, Nam Định, Ninh Bình, Nghệ An, Hà Tĩnh, Tây Ninh, Vũng Tàu, TP Hồ Chí Minh, Đồng Nai, Bến Tre cũng có lời giải đúng.

**TỐ NGUYÊN**

## Bài T2/268

Giải phương trình
$$x^5 - 15x^3 + 45x - 27 = 0. \tag{1}$$

**Lời giải.** Nếu phương trình $(1)$ có nghiệm nguyên $x_0$ thì $27$ chia hết cho $x_0$. Thử thấy $x = -3$ là nghiệm của $(1)$. Ta có:
$$(1) \iff (x + 3)(x^4 - 3x^3 - 6x^2 + 18x - 9) = 0.$$

Ta giải phương trình:
$$x^4 - 3x^3 - 6x^2 + 18x - 9 = 0. \tag{2}$$

Biến đổi:
$$(2) \iff x^4 - 3x^2(x - 1) - 9(x - 1)^2 = 0. \tag{3}$$

Đặt $x - 1 = y$ ta được $x^4 - 3x^2y - 9y^2 = 0$ dẫn đến $2x^2 = 3y \pm 3y\sqrt{5}$. Giải các phương trình này theo $x$:

a) $2x^2 - 3(\sqrt{5} + 1)x + 3(\sqrt{5} + 1) = 0$ có các nghiệm:
$$x_1 = \frac{1}{4}\left(3 + 3\sqrt{5} + \sqrt{30 - 6\sqrt{5}}\right), \quad x_2 = \frac{1}{4}\left(3 + 3\sqrt{5} - \sqrt{30 - 6\sqrt{5}}\right).$$

b) $2x^2 + 3(\sqrt{5} - 1)x - 3(\sqrt{5} - 1) = 0$ có các nghiệm:
$$x_3 = \frac{1}{4}\left(3 - 3\sqrt{5} + \sqrt{30 + 6\sqrt{5}}\right), \quad x_4 = \frac{1}{4}\left(3 - 3\sqrt{5} - \sqrt{30 + 6\sqrt{5}}\right).$$

Bốn nghiệm $x_1, x_2, x_3, x_4$ đều thỏa mãn $(2)$. Vậy phương trình $(1)$ có $5$ nghiệm $x_1, x_2, x_3, x_4$ và $x_5 = -3$ như đã nêu trên.

**Nhận xét.**

1. Trong 92 bài giải gửi đến Tòa soạn có 40 bài cho rằng PT $(1)$ chỉ có 1 nghiệm $x = -3$! Nhiều bạn cho đáp số chưa rút gọn.
2. Có nhiều cách giải phương trình $(2), (3)$. Chẳng hạn:
   - $(2) \iff 5x^4 = (x^2 + 6x - 6)^2$, hoặc
   - $(2) \iff (2x^2 - 3x + 3)^2 = 45(x - 1)^2$, hoặc
   - Chia $(3)$ cho $(x - 1)^2$ và đặt ẩn phụ $t = \dfrac{x}{x - 1}$ với $x \ne 1$, hoặc
   - Đặt ẩn phụ $x = y + 1$ thì $(2) \iff y^4 + y^3 - 9y^2 + y + 1 = 0$ rồi đặt ẩn phụ $t = y + \dfrac{1}{y}$ với $y \ne 0$.
3. Nhiều bạn học sinh ở Hà Giang, Phú Thọ, Vĩnh Phúc, Hưng Yên, Hà Tây, Hà Nội, Bắc Ninh, Nam Định, Hải Dương, Hải Phòng, Nghệ An, Thừa Thiên – Huế, Khánh Hòa, Đồng Nai, Bến Tre, Đồng Tháp, Tiền Giang có lời giải đúng và gọn.

**VIỆT HẢI**

## Bài T3/268

Chứng minh bất đẳng thức với $n$ nguyên dương:
$$\frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \dots + \frac{n}{3^n} < \frac{3}{4}.$$

**Lời giải.** Với $k$ nguyên dương thì
$$\frac{k + 0{,}5}{2 \cdot 3^{k-1}} - \frac{k + 1{,}5}{2 \cdot 3^k} = \frac{k}{3^k}.$$

Lần lượt thay $k = 1; 2; \dots; n$ ta có:
$$\frac{1}{3} = \frac{1{,}5}{2} - \frac{2{,}5}{2 \cdot 3}, \quad \frac{2}{3^2} = \frac{2{,}5}{2 \cdot 3} - \frac{3{,}5}{2 \cdot 3^2}, \quad \dots, \quad \frac{n}{3^n} = \frac{n + 0{,}5}{2 \cdot 3^{n-1}} - \frac{n + 1{,}5}{2 \cdot 3^n}.$$

Cộng từng vế của $n$ đẳng thức trên thì được:
$$\frac{1}{3} + \frac{2}{3^2} + \dots + \frac{n}{3^n} = \frac{1{,}5}{2} - \frac{n + 1{,}5}{2 \cdot 3^n} < \frac{1{,}5}{2} = \frac{3}{4}.$$

**Nhận xét.**

1. Nhiều bạn sử dụng phương pháp quy nạp toán học và cho lời giải đúng.
2. Với cách làm trên, một số bạn đã chứng minh bất đẳng thức tổng quát hơn: *"Với $n$ nguyên dương và $a > 1$ thì $\dfrac{1}{a} + \dfrac{2}{a^2} + \dfrac{3}{a^3} + \dots + \dfrac{n}{a^n} < \dfrac{a}{(a - 1)^2}$."*
3. Nhiều bạn đã sử dụng phương pháp tính tổng các số hạng của một cấp số nhân để tìm cách tính tổng của vế trái của bất đẳng thức. Tuy nhiên, lời giải như thế khá phức tạp.
4. Nhiều bạn học sinh ở Quảng Nam, Hà Giang, Gia Lai, Hà Nội, Cà Mau, Khánh Hòa, Đắc Lắc, Đồng Nai, Vĩnh Phúc, Nghệ An, Ninh Thuận, Bến Tre, Phú Thọ, Hải Phòng, TP Hồ Chí Minh, Vĩnh Long, Hải Dương, Thái Bình, Nam Định, Quảng Ngãi, Hà Tây có lời giải tốt và nhận xét đúng để tổng quát bài toán.

**LÊ THỐNG NHẤT**

## Bài T4/268

Cho hai tam giác đồng dạng $ABC$ và $A'B'C'$ (các đỉnh mỗi tam giác đều viết ngược chiều kim đồng hồ). Gọi $A_1, B_1, C_1$ lần lượt là trung điểm các đoạn thẳng $AA', BB', CC'$. Chứng minh rằng $\triangle A_1B_1C_1$ đồng dạng với $\triangle ABC$.

**Lời giải.**

**Bổ đề:** Cho hai tam giác đồng dạng $ABC$ và $A'B'C'$ (các đỉnh mỗi tam giác đều viết ngược chiều kim đồng hồ). Khi đó:
$$(BC, B'C') = (CA, C'A') = (AB, A'B').$$
Góc $(AB, A'B')$ giữa hai tia $AB$ và $A'B'$ xem là góc $BAD$, trong đó tia $AD$ song song cùng chiều với tia $A'B'$.

Chứng minh bổ đề dành cho bạn đọc. Trở lại bài toán của ta: Gọi $D, E$ lần lượt là trung điểm của $A'B, A'C$ (h.1, h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/figures/fig-t4-268-h1.svg' | relative_url }}" alt="Hình 1 Bài T4/268">
  <figcaption>Hình 1 (h.1) — Bài T4/268</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/figures/fig-t4-268-h2.svg' | relative_url }}" alt="Hình 2 Bài T4/268">
  <figcaption>Hình 2 (h.2) — Bài T4/268</figcaption>
</figure>

Ta thấy:
$$\begin{aligned}
A_1D \parallel AB &\quad \text{và} \quad A_1D = \frac{1}{2}AB, \\
B_1D \parallel B'A' &\quad \text{và} \quad B_1D = \frac{1}{2}B'A', \\
A_1E \parallel AC &\quad \text{và} \quad A_1E = \frac{1}{2}AC, \\
C_1E \parallel C'A' &\quad \text{và} \quad C_1E = \frac{1}{2}C'A'.
\end{aligned} \tag{*}$$

Từ $(*)$ với chú ý các tam giác $ABC, A'B'C'$ đồng dạng ta có:
$$\frac{A_1D}{B_1D} = \frac{AB}{B'A'} = \frac{AC}{C'A'} = \frac{A_1E}{C_1E}. \tag{1}$$

Mặt khác, từ $(*)$ với chú ý các tam giác $ABC, A'B'C'$ đồng dạng cùng chiều ta có:
$$\begin{cases} \angle A_1DB_1 = 180^\circ - (AB, A'B') \\ \angle A_1EC_1 = 180^\circ - (AC, A'C') \end{cases} \text{(h.1)} \quad \text{hoặc} \quad \begin{cases} \angle A_1DB_1 = (AB, A'B') \\ \angle A_1EC_1 = (AC, A'C') \end{cases} \text{(h.2)}.$$

Theo bổ đề trên ta có:
$$\angle A_1DB_1 = \angle A_1EC_1. \tag{2}$$

Từ $(1), (2)$ suy ra $\triangle A_1DB_1 \sim \triangle A_1EC_1$
$$\implies \begin{cases} \dfrac{A_1B_1}{A_1C_1} = \dfrac{A_1D}{A_1E} \\[6pt] \angle B_1A_1D = \angle C_1A_1E \end{cases} \implies \begin{cases} \dfrac{A_1B_1}{A_1C_1} = \dfrac{A_1D}{A_1E} \\[6pt] \angle B_1A_1C_1 = \angle DA_1E. \end{cases}$$

Mặt khác theo $(*)$, suy ra:
$$\begin{cases} \dfrac{A_1B_1}{A_1C_1} = \dfrac{AB}{AC} \\[6pt] \angle B_1A_1C_1 = \angle BAC \end{cases} \implies \triangle A_1B_1C_1 \sim \triangle ABC.$$

**Nhận xét.**

1. Không có bạn nào cho lời giải hoàn chỉnh. Nguyên nhân là bài toán đang xét liên quan đến vấn đề định hướng góc.
2. Các bạn có lời giải tương đối tốt đến từ Hà Nội, Quảng Bình, Nghệ An, Phú Thọ, Hà Tĩnh, Khánh Hòa, Yên Bái, Hải Dương.

**NGUYỄN MINH HÀ**

## Bài T5/268

Dùng $3$ hình tròn đường kính $d$ có thể phủ kín hình vuông có cạnh bằng $1$ được không, khi:

a) $d = 1$?

b) $d = 1{,}04$?

**Lời giải.**

a) Ta chứng minh bằng phản chứng. Giả sử có thể phủ được hình vuông đơn vị $ABCD$ bởi ba đường tròn $(O_1), (O_2)$ và $(O_3)$ đường kính $d = 1$. Theo nguyên lý Đirichlê thì có $2$ trong số $4$ đỉnh $A, B, C, D$ thuộc một đường tròn kể trên, và do đường chéo của $ABCD$ là $\sqrt{2}$ cho nên hai đỉnh này chỉ có thể là hai đỉnh kề nhau, giả sử $A$ và $B$ thuộc $(O_1)$. Do $AB = 1$, nên $(O_1)$ phải là đường tròn đường kính $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/figures/fig-t5-268-a.svg' | relative_url }}" alt="Hình vẽ câu a Bài T5/268">
  <figcaption>Hình vẽ câu a) — Bài T5/268</figcaption>
</figure>

Ta xét hai trường hợp:

- **a1)** Hai đỉnh còn lại $C$ và $D$ cùng thuộc một hình tròn, chẳng hạn hình tròn $(O_2)$. Tương tự, do $CD = 1$ cho nên $(O_2)$ là hình tròn đường kính $CD$. Khi đó trung điểm $P$ của cạnh $BC$ và trung điểm $Q$ của cạnh $DA$ phải thuộc hình tròn $(O_3)$, do chúng không thuộc $(O_1)$ cũng như $(O_2)$. Do $PQ = 1$ cho nên $(O_3)$ là hình tròn đường kính $PQ$. Dễ thấy ba hình tròn này không thể phủ kín được hình vuông $ABCD$.
- **a2)** $C$ và $D$ thuộc hai hình tròn khác nhau: $C$ thuộc $(O_2)$ và $D$ thuộc $(O_3)$ chẳng hạn. Khi đó điểm $M$ tùy ý khác $A$ của $DA$ phải thuộc hình tròn $(O_3)$ vì $MC > 1$ cho mọi $M \ne A, D$. Dễ thấy như vậy thì $(O_3)$ phải là hình tròn đường kính $DA$. Tương tự $(O_2)$ là hình tròn đường kính $BC$. Dễ thấy ba hình tròn này không thể phủ được hình vuông $ABCD$.

b) Ta chia hình vuông $ABCD$ thành $3$ hình chữ nhật như trong hình vẽ. Hình chữ nhật $CDMN$ có cạnh $DM = CN = 0{,}2$, $AM = PQ = BN = 0{,}8$, $AP = PB = 0{,}5$, $MQ = QN = 0{,}5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/figures/fig-t5-268-b.svg' | relative_url }}" alt="Hình vẽ câu b Bài T5/268">
  <figcaption>Hình vẽ câu b) — Bài T5/268</figcaption>
</figure>

Ta có:
$$MC = \sqrt{1 + 0{,}2^2} = \sqrt{1{,}04} < 1{,}04 \quad \text{và} \quad \sqrt{0{,}8^2 + 0{,}5^2} = \sqrt{0{,}89} < 1.$$

Như vậy có thể phủ được hình vuông $ABCD$ bởi ba hình tròn đường kính không vượt quá $1{,}04$.

**Nhận xét.** Có bạn giải sai vì quy việc phủ hình vuông bởi ba hình tròn về việc so sánh diện tích hình vuông với tổng diện tích của ba hình tròn. Bạn Hoàng Ngọc Minh lớp 9C trường THCS Việt Trì đã tìm cách tính bán kính nhỏ nhất của hình tròn có thể phủ hình vuông đơn vị và nhận thấy có thể thay đường kính $1{,}04$ bằng $\sqrt{6} - \sqrt{2}$.

Bằng cách xếp ba hình chữ nhật như trong hình vẽ của ta, các bạn có thể thấy $3$ hình tròn đường kính $1{,}015625$ phủ kín được hình vuông đơn vị. Hai bạn Hoàng Ngọc Minh (lớp 9C, THCS Việt Trì) và Trần Minh Bình (THCS Thái Nguyên, Nha Trang – Khánh Hòa) có lời giải ngắn gọn và chính xác.

**VŨ ĐÌNH HÒA**

## Bài T6/268

Dãy số $(a_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi: $a_0 = a$, $a_1 = b$, $a_{n+2} = d a_{n+1} - a_n$ với mọi $n = 0, 1, 2, \dots$ trong đó $a, b$ là hai số nguyên khác không còn $d$ là số thực. Tìm mọi giá trị của $d$ để $a_n$ là số nguyên với mọi $n = 0, 1, 2, \dots$

**Lời giải** *(của bạn Phạm Tuấn Anh, 11 Toán, ĐHKHTN–ĐHQG Tp Hồ Chí Minh).*

Giả sử $d$ thỏa mãn đề bài. Dễ dàng chứng minh bằng quy nạp rằng:
$$a_{n+2}a_n - a_{n+1}^2 = c \quad \forall n = 0, 1, 2, \dots \tag{1}$$
ở đó $c$ là hằng số.

Dễ thấy $d \in \mathbb{Q}$. Đặt $d = \dfrac{p}{q}$, $(p, q) = 1$. Ta chứng minh $a_n \;\vdots\; q^k$ $\forall n \ge k$. Thật vậy với $k = 1$:
$$a_{n+1} + a_{n-1} = da_n \implies q(a_{n+1} + a_{n-1}) = pa_n \implies a_n \;\vdots\; q \quad \forall n \ge 1.$$

Giả sử khẳng định đã đúng với $k$. Ta có $q(a_{n+2} + a_n) = pa_{n+1}$. Theo giả thiết quy nạp $\forall n \ge k$ thì $a_{n+2} + a_n = q^k s$. Suy ra $pa_{n+1} = q^{k+1} s \implies a_{n+1} \;\vdots\; q^{k+1}$ $\forall n \ge k$, tức là $a_n \;\vdots\; q^{k+1}$ $\forall n \ge k + 1$.

Từ hệ thức $(1)$ suy ra $c \;\vdots\; q^{2k}$ với mọi $k$.

- **Trường hợp 1.** Nếu $c \ne 0$ suy ra $q = 1$, tức là $d \in \mathbb{Z}$.
- **Trường hợp 2.** Nếu $c = 0 \iff d = \dfrac{r^2 + 1}{r}$ ở đó $r = \dfrac{b}{a}$.

Từ đẳng thức $a_{n+2}a_n = a_{n+1}^2$ bằng quy nạp suy ra $a_n = r^n a$. Đặt $r = \dfrac{u}{v}$, $(u, v) = 1$ ta suy ra:
$$a \;\vdots\; v^n \implies v = 1 \implies r \in \mathbb{Z} \implies b \;\vdots\; a.$$

Thử lại ta thấy nếu $d \in \mathbb{Z}$ hoặc $d = r + \dfrac{1}{r} = \dfrac{a^2 + b^2}{ab}$ với $b \;\vdots\; a$ thì $a_n \in \mathbb{Z}$.

**Kết luận:**

1. Nếu $b$ không chia hết cho $a$ thì $d \in \mathbb{Z}$.
2. Nếu $b \;\vdots\; a$ thì $d \in \mathbb{Z}$ hoặc $d = \dfrac{a^2 + b^2}{ab}$.

**Nhận xét.** Trong số 62 bài gửi đến chỉ có 17 bài có lời giải đúng. Các bài giải không đúng đã bỏ sót trường hợp "thú vị" là $d = \dfrac{a^2 + b^2}{ab}$ với $b \;\vdots\; a$. Các bạn có lời giải tốt gồm Đỗ Thị Thu Hà (Hòa Bình), Phạm Đức Hiệp (Hải Phòng), Trần Đình Nguyên (TP Hồ Chí Minh), Vũ Ngọc Minh (ĐHSP Hà Nội), Trần Mạnh Hùng (Thanh Hóa), Trần Tuấn Anh (Khánh Hòa), Nguyễn Trung Lập (Vĩnh Phúc), Tô Minh Hoàng (Hải Dương).

**ĐẶNG HÙNG THẮNG**

## Bài T7/268

Tìm giới hạn của $\dfrac{S_n}{n^2}$ khi $n \to +\infty$, trong đó
$$S_n = \sum_{k=1}^{n} k \cdot \cos\frac{\pi}{k}.$$

**Lời giải.** Chúng ta sẽ đưa ra đánh giá $a_n \le S_n \le b_n$ với mọi $n = 1, 2, 3, \dots$ thỏa mãn
$$\lim_{n \to +\infty} \frac{a_n}{n^2} = \lim_{n \to +\infty} \frac{b_n}{n^2} = \frac{1}{2}, \quad \text{do đó } \lim_{n \to +\infty} \frac{S_n}{n^2} = \frac{1}{2}.$$

Thật vậy chúng ta có ngay
$$S_n \le \sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$$
và $b_n = \dfrac{n(n + 1)}{2}$ thỏa mãn $\displaystyle\lim_{n \to +\infty} \frac{b_n}{n^2} = \frac{1}{2}$.

Có ba cách đưa ra $a_n$:

- **Cách 1** *(của các bạn Phạm Gia Vĩnh Anh, Chu Ngọc Hưng, Bùi Duy Thịnh và một số bạn).* Chú ý ta có $x > \sin x$ với mọi $x > 0$. Do đó
$$\cos x = 1 - 2\sin^2\frac{x}{2} > 1 - 2\left(\frac{x}{2}\right)^2 = 1 - \frac{x^2}{2} \quad \text{với mọi } x \in (0, 2\pi).$$
Áp dụng bất đẳng thức trên ta có:
$$S_n > \sum_{k=1}^{n} k\left(1 - \frac{\pi^2}{2k^2}\right) \ge \sum_{k=1}^{n} k\left(1 - \frac{\pi^2}{2k}\right) = \frac{n(n + 1)}{2} - \frac{n\pi^2}{2}.$$
Ta có $a_n = \dfrac{n(n + 1)}{2} - \dfrac{n\pi^2}{2}$ thỏa mãn $\displaystyle\lim_{n \to +\infty} \frac{a_n}{n^2} = \frac{1}{2}$.

- **Cách 2** *(của các bạn Trần Đức, Trần Đoàn Việt và một số bạn).* Xét hàm số $f(x) = x + \cos x$, $x \ge 0$. Ta có $f'(x) = 1 - \sin x \ge 0$ với mọi $x$. Do đó $f(x)$ là hàm số đồng biến. Nói riêng với mọi $x \ge 0$ thì $f(x) \ge f(0)$, tức là $\cos x \ge 1 - x$. Áp dụng bất đẳng thức trên:
$$S_n \ge \sum_{k=1}^{n} k\left(1 - \frac{\pi}{k}\right) = \frac{n(n + 1)}{2} - n\pi.$$
Trong trường hợp này ta lấy $a_n = \dfrac{n(n + 1)}{2} - n\pi$. Ta có $\displaystyle\lim_{n \to +\infty} \frac{a_n}{n^2} = \frac{1}{2}$.

- **Cách 3** *(của các bạn Hoàng Ngọc Minh, Nguyễn Tuấn Dương và một số bạn).* Chú ý với mọi $m \in \mathbb{N}, m \ge 2$:
$$(m + 1)\cos\frac{\pi}{m + 1} - m\cos\frac{\pi}{m} > 1$$
(Bài T6/74 Tạp chí THTT). Do đó với mọi $m \in \mathbb{N}, m \ge 3$:
$$m\cos\frac{\pi}{m} = \sum_{k=2}^{m-1} \left((k + 1)\cos\frac{\pi}{k + 1} - k\cos\frac{\pi}{k}\right) > m - 2.$$
Áp dụng bất đẳng thức trên:
$$S_n > \sum_{k=3}^{n} (k - 2) - 1 = \frac{n(n + 1)}{2} - 2n.$$
Và $a_n = \dfrac{n(n + 1)}{2} - 2n$ thỏa mãn $\displaystyle\lim_{n \to +\infty} \frac{a_n}{n^2} = \frac{1}{2}$.

**Nhận xét.** Trong gần 150 bài giải, đa số các bạn dùng đạo hàm để chứng minh bất đẳng thức $\cos x > 1 - \dfrac{x^2}{2}$ với mọi $x \in (0, 2\pi)$. Tất cả các bạn đều giải đúng.

**NGUYỄN MINH ĐỨC**

## Bài T8/268

Hãy tìm tất cả các tập $A$ gồm hữu hạn số thực có tính chất sau: nếu $x$ thuộc $A$ thì $f(x) = x^3 - 3|x| + 4$ cũng thuộc $A$.

**Lời giải.**
$$f(x) = x^3 - 3|x| + 4 = \begin{cases} x^3 - 3x + 4 & \text{nếu } x \ge 0 \\ x^3 + 3x + 4 & \text{nếu } x < 0. \end{cases}$$

Xét phần tử $a$ nào đó thuộc $A$.

1. Nếu $a > 0$, áp dụng BĐT Côsi ta có
$$f(a) - a = a^3 - 3a + 4 - a = a^3 + 2 + 2 - 4a \ge (3\sqrt[3]{4} - 4)a > 0.$$
Bằng quy nạp ta được dãy số dương tăng vô hạn $a, a_1 = f(a), a_2 = f(a_1), \dots \implies$ trái với tính hữu hạn của tập $A$.
2. Nếu $a = 0$ thì $f(a) = 4 \in A$. Quy về trường hợp (1).
3. Nếu $a < 0$. Vì mọi phần tử của $A$ (nếu có) đều phải âm nên chỉ cần xét $f(a) = a_1 < 0$. Gọi $a_2 = f(a_1)$, ta có:
$$a_2 - a_1 = f(a_1) - f(a) = a_1^3 + 3a_1 + 4 - (a^3 + 3a + 4) = a_1^3 - a^3 + 3(a_1 - a) = (a_1 - a)(a_1^2 + a_1a + a^2 + 3).$$
Xảy ra $3$ trường hợp sau:
   - $a_2 > a_1 \iff a_1 > a$. Từ đó ta có dãy số tăng vô hạn $a, a_1 = f(a), a_2 = f(a_1), \dots$ (có thể đến lúc nào đó trong dãy này có số dương thì quy về trường hợp (1)) $\implies$ trái với tính hữu hạn của tập $A$.
   - $a_2 < a_1 \iff a_1 < a$. Bằng quy nạp ta được dãy số âm giảm vô hạn $a, a_1 = f(a), a_2 = f(a_1), \dots \implies$ trái với tính hữu hạn của tập $A$.
   - $a_2 = a_1 \iff a_1 = a \iff f(a) = a$. Lúc đó tập $A$ chỉ có $1$ phần tử là nghiệm âm của phương trình $x^3 + 3x + 4 = x \iff x^3 + 2x + 4 = 0$ (xem cách giải phương trình này ở bài *Một hằng đẳng thức đẹp*). Phương trình này chỉ có $1$ nghiệm thực âm là:
$$a = \sqrt[3]{-2 + \frac{2}{3}\sqrt{\frac{29}{3}}} + \sqrt[3]{-2 - \frac{2}{3}\sqrt{\frac{29}{3}}}.$$

**Kết luận:** Tập $A$ chỉ có $1$ phần tử $a$ được xác định như trên.

**Nhận xét.**

1. Khá nhiều bạn đi đến khẳng định tập $A$ chỉ chứa một phần tử là nghiệm của phương trình bậc 3 nhưng không chỉ ra công thức của nghiệm.
2. Đa số các bạn xét chiều biến thiên của hàm số $f(x) - x$ bằng công cụ đạo hàm đối với hàm số liên tục. Ở bài này về thực chất chỉ xét dãy số nên có thể dùng kiến thức toán lớp 10 như lời giải nêu trên.
3. Nhiều bạn học sinh ở Hà Giang, Vĩnh Phúc, Hà Nội, Hải Dương, Thanh Hóa, Quảng Trị, Thừa Thiên – Huế, Quảng Ngãi, Khánh Hòa, Bình Thuận, TP Hồ Chí Minh, Đồng Tháp có lời giải tốt.

**PHI PHI**

## Bài T9/268

Gọi $a, b, c, r, R$ lần lượt là ba cạnh, bán kính đường tròn nội tiếp, bán kính đường tròn ngoại tiếp của một tam giác. Chứng minh rằng:
$$a(b + c - a)^2 + b(c + a - b)^2 + c(a + b - c)^2 \le 6\sqrt{3}\, R^2(2R - r).$$
Đẳng thức xảy ra khi nào?

**Lời giải.**
$$\begin{aligned}
a(b + c - a)^2 + b(c + a - b)^2 + c(a + b - c)^2 &= 4abc - (b + c - a)(c + a - b)(a + b - c) \\
&= 16RS - \frac{8S^2}{p} = 8S(2R - r) = 8pr(2R - r) \tag{1}
\end{aligned}$$
(Áp dụng các công thức $abc = 4prR$, $pr^2 = \dfrac{S^2}{p} = (p - a)(p - b)(p - c)$ ở đó $p = \dfrac{a + b + c}{2}$ và $S$ là diện tích tam giác).

Mặt khác ta có $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$ nên:
$$\sin A \sin B \sin C \le \left(\frac{3\sqrt{3}}{6}\right)^3 = \frac{3\sqrt{3}}{8}$$
$$\iff 8R^2 \sin A \sin B \sin C \le 3\sqrt{3}\, R^2 \iff 4S \le 3\sqrt{3}\, R^2 \iff 8pr(2R - r) \le 6\sqrt{3}\, R^2(2R - r) \tag{2}$$
(vì $2R > r$).

Từ $(1)$ và $(2)$ suy ra điều cần chứng minh.

Đẳng thức đạt được khi $\sin A + \sin B + \sin C = \dfrac{3\sqrt{3}}{2}$ và $r = \dfrac{R}{2}$, tức $\triangle ABC$ đều.

*Nhận xét:* Nhiều bạn học sinh ở Hòa Bình, Vĩnh Phúc, Bắc Ninh, Hà Tây, Hải Phòng, Hải Dương, Hà Nội, Nam Định, Quảng Trị, Quảng Ngãi, Khánh Hòa, Ninh Thuận, Đồng Nai, TP Hồ Chí Minh, Đồng Tháp, Tiền Giang giải tốt bài này.

**VŨ KIM THỦY**

## Bài T10/268

Cho tứ diện $ABCD$ với $BC = a, CA = b, AB = c, DA = a', DB = b', DC = c'$. Gọi $h_a, h_b, h_c, h_d$ lần lượt là các đường cao của tứ diện xuất phát từ các đỉnh $A, B, C, D$. Gọi $r$ và $R$ tương ứng là bán kính mặt cầu nội và ngoại tiếp tứ diện. Chứng minh rằng:
$$\frac{R}{r} \ge \frac{a + b + c + a' + b' + c'}{\sqrt{h_ah_b + h_bh_c + h_ch_a + h_dh_a + h_dh_b + h_dh_c}}. \tag{*}$$
Đẳng thức xảy ra khi nào?

**Lời giải** *(của Vũ Thành Long, 10A1, PTCT ĐHSP Hà Nội; Nguyễn Trọng Dụng; Đỗ Thị Thu Hà; Hoàng Ngọc Minh; Nguyễn Đình Ngân; Trần Tuấn Anh và nhiều bạn khác).*

Gọi $G$ và $O$ lần lượt là trọng tâm và tâm mặt cầu ngoại tiếp tứ diện $ABCD$. Ta có:
$$BC^2 = (\overrightarrow{OC} - \overrightarrow{OB})^2 = 2R^2 - 2\overrightarrow{OB}\cdot\overrightarrow{OC} \implies 2\overrightarrow{OB}\cdot\overrightarrow{OC} = 2R^2 - a^2.$$

Mặt khác, lại có $4\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}$. Từ đó ta được:
$$\begin{aligned}
16OG^2 &= 4R^2 + (2R^2 - a^2) + (2R^2 - b^2) + (2R^2 - c^2) + (2R^2 - a'^2) + (2R^2 - b'^2) + (2R^2 - c'^2) \\
&= 16R^2 - (a^2 + b^2 + c^2 + a'^2 + b'^2 + c'^2) \ge 0. \tag{1}
\end{aligned}$$

Từ $(1)$ và theo BĐT Bunhiacốpski:
$$6(a^2 + b^2 + c^2 + a'^2 + b'^2 + c'^2) \ge (a + b + c + a' + b' + c')^2, \tag{2}$$
ta được:
$$a + b + c + a' + b' + c' \le 4R\sqrt{6}. \tag{3}$$

Ngoài ra, trong một tứ diện bất kì ta có hệ thức quen thuộc sau:
$$\frac{1}{r} = \frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c} + \frac{1}{h_d} \tag{4}$$
(chứng minh bằng phương pháp thể tích không có gì khó khăn).

Từ $(4)$ rồi sử dụng BĐT Côsi, ta được:
$$\frac{1}{r} \ge \frac{4}{\sqrt[4]{h_ah_bh_ch_d}} = \frac{4\sqrt{6}}{\sqrt{6\sqrt[6]{(h_ah_bh_ch_d)^3}}} \ge \frac{4\sqrt{6}}{\sqrt{h_ah_b + h_bh_c + h_ch_a + h_dh_a + h_dh_b + h_dh_c}}. \tag{5}$$

Cuối cùng, từ $(3)$ và $(5)$ ta thu được BĐT $(*)$ cần tìm.

Đẳng thức xảy ra ở $(1)$ khi và chỉ khi $O \equiv G$ và $ABCD$ là tứ diện gần đều, còn xảy ra ở $(3)$ khi và chỉ khi $a = b = c = a' = b' = c'$ và tứ diện $ABCD$ là đều. Còn đẳng thức xảy ra ở $(5)$ khi và chỉ khi $\dfrac{1}{h_a} = \dfrac{1}{h_b} = \dfrac{1}{h_c} = \dfrac{1}{h_d}$ hay $h_a = h_b = h_c = h_d$, và do đó $S_a = S_b = S_c = S_d$, tứ diện $ABCD$ là gần đều. Vì vậy, muốn có đẳng thức xảy ra đồng thời ở $(1), (3)$ và $(5)$, và do đó xảy ra ở BĐT $(*)$, cần và đủ là $ABCD$ là một tứ diện đều.

**Nhận xét.**

1. Một số bạn có nhận xét rằng BĐT $(3)$ trong lời giải của bài toán đã được nêu ra trong bài toán T10/244 (tháng 10/1997).
2. Nhiều bạn không biết hoặc không sử dụng hệ thức quen thuộc $(4)$ mà lại sử dụng những hệ thức liên quan đến diện tích các mặt của tứ diện nên lời giải dài dòng, không gọn.
3. Một số bạn không chỉ rõ khi nào BĐT $(*)$ cần tìm trở thành đẳng thức. Nhiều bạn kết luận đúng nhưng không lập luận đầy đủ hoặc không chú ý đầy đủ đến tất cả các BĐT đã chứng minh trong lời giải của bài toán.
4. Ngoài các bạn đã nêu tên ở trên, nhiều bạn ở Bắc Ninh, Hải Dương, Hải Phòng, Hà Giang, Tuyên Quang, Vĩnh Phúc, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, Ninh Thuận có lời giải tốt.

**NGUYỄN ĐĂNG PHÁT**

## Bài L1/268

Trên dốc nghiêng $30^\circ$, từ $A$ thả cho viên bi thứ nhất lăn xuống dốc. Hệ số ma sát giữa viên bi thứ nhất và mặt dốc là $k = 0{,}02$. Sau đó $1$ giây, từ $A$ bắn viên bi thứ hai bay theo phương nằm ngang với vận tốc $v\text{ (m/s)}$. Xác định vị trí điểm va chạm của hai viên bi.

**Hướng dẫn giải.** Chọn hệ trục tọa độ $Oxy$ như hình vẽ, gốc $O$ trùng với $A$. Trên đường lăn xuống dốc viên bi $1$ chịu tác dụng của trọng lực, phản lực vuông góc và lực ma sát. Áp dụng định luật II Niutơn dễ dàng suy ra gia tốc của viên bi $1$:
$$a = g(\sin\alpha - k\cos\alpha). \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/272/figures/fig-l1-268.svg' | relative_url }}" alt="Hình vẽ Bài L1/268">
  <figcaption>Hệ trục tọa độ và quỹ đạo hai viên bi — Bài L1/268</figcaption>
</figure>

Phương trình đường đi của viên bi thứ nhất: $s = \dfrac{at^2}{2}$. Phương trình tọa độ thời gian của viên bi thứ nhất:
$$x_1 = \frac{1}{2}a\cos\alpha \cdot t^2; \qquad y_1 = \frac{1}{2}a\sin\alpha \cdot t^2.$$

Phương trình tọa độ thời gian của viên bi thứ hai:
$$x_2 = v(t - 1); \qquad y_2 = \frac{1}{2}g(t - 1)^2.$$

Viên bi thứ hai rơi trúng viên bi thứ nhất khi $x_1 = x_2$; $y_1 = y_2$ hay:
$$v(t - 1) = \frac{1}{2}a\cos\alpha \cdot t^2; \qquad \frac{1}{2}g(t - 1)^2 = \frac{1}{2}a\sin\alpha \cdot t^2.$$

Giải hệ phương trình này ta được:
$$t = \frac{\sqrt{g}}{\sqrt{g} - \sqrt{a\sin\alpha}}; \qquad v = \frac{ag\cos\alpha}{2(\sqrt{ag\sin\alpha} - a\sin\alpha)}.$$

Từ đó:
$$s = \frac{at^2}{2} = \frac{ag}{2(\sqrt{g} - \sqrt{a\sin\alpha})^2}$$
*(bản in ghi $\dfrac{ag}{2(\sqrt{ag\sin\alpha} - a\sin\alpha)^2}$, thay số với $g \approx 9{,}8\,\text{m/s}^2$, $\alpha = 30^\circ$, $k = 0{,}02$ cho kết quả dưới đây)*.

Thay số ta được: $v \approx 8{,}36\,\text{m/s}$, và $s \approx 9{,}32\,\text{m}$. Điểm va chạm cách $A$ khoảng $9{,}32\,\text{m}$.

*Nhận xét:* Các bạn có lời giải đúng đến từ Yên Bái, Nghệ An, Phú Thọ, Thái Nguyên, Đà Nẵng, Vĩnh Long, Đồng Nai, Hà Tây, Vĩnh Phúc, Hà Tĩnh, TP Hồ Chí Minh, Phú Yên, Tiền Giang.

**MAI ANH**

## Bài L2/268

Dùng một ăcquy lần lượt thắp sáng hai bóng đèn $Đ_1, Đ_2$ có cùng công suất định mức. Nếu dùng đèn $Đ_1$ công suất của nguồn là $P_1 = 60\text{W}$. Nếu dùng đèn $Đ_2$ công suất của nguồn là $P_2 = 90\text{W}$. Biết rằng trong cả $2$ trường hợp đèn sáng bình thường.

1) Tìm công suất định mức của mỗi bóng đèn.

2) Xác định công suất lớn nhất mà ăcquy có thể cung cấp cho mạch ngoài.

**Hướng dẫn giải.**

1) Kí hiệu $P$ là công suất định mức cần tìm; $E, r$ là suất điện động và điện trở trong của ăcquy; $I_1, I_2$ là cường độ định mức mỗi đèn, ta có các phương trình:
$$P = P_1 - I_1^2 r = P_2 - I_2^2 r; \tag{1}$$
$$E = \frac{P}{I_1} + I_1 r = \frac{P}{I_2} + I_2 r; \tag{2}$$
$$E = \frac{P_1}{I_1} = \frac{P_2}{I_2}. \tag{3}$$

Từ $(1), (2), (3)$ suy ra:
$$r = \frac{P_1 - P_2}{I_1^2 - I_2^2}, \tag{4}$$
$$P = I_1 I_2 r, \tag{5}$$
$$\frac{I_1}{I_2} = \frac{P_1}{P_2}. \tag{6}$$

Thế $(4), (6)$ vào $(5)$ ta được:
$$P = \frac{P_1 P_2}{P_1 + P_2} = 36\text{W}. \tag{7}$$

2) Dễ dàng chứng minh công suất lớn nhất của $P_n$ mà ăcquy có thể cung cấp cho mạch ngoài là:
$$\max P_n = \frac{E^2}{4r}.$$

Từ $(3), (5)$ và $(7)$ rút ra:
$$\max P_n = \frac{P_1 P_2}{4P} = \frac{P_1 + P_2}{4} = 37{,}5\text{W}.$$

*Nhận xét:* Đông đảo các bạn học sinh ở Ninh Thuận, Quảng Trị, Đồng Nai, Khánh Hòa, TP Hồ Chí Minh, Hà Tây, Hà Nội, Vĩnh Phúc, Nghệ An, Yên Bái, Tây Ninh, Nam Định, Thanh Hóa, Đà Nẵng, Hải Phòng, Bắc Giang, Ninh Bình, Bắc Ninh, Quảng Ngãi, Quảng Bình, Hà Tĩnh, Hải Dương có lời giải đúng và gọn.

**MAI ANH**
