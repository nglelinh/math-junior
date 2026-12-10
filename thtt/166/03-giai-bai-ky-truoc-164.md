---
layout: thtt_article
title: "Giải các bài toán kỳ trước (Bài 1/164 – Bài 12/164)"
slug: "03-giai-bai-ky-truoc-164"
section: "Giải bài kỳ trước"
issue: 166
month: "5–6"
year: 1989
magazine_pages: "5–10"
lang: vi
permalink: /thtt/166/03-giai-bai-ky-truoc-164/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 166, tr. 5)</figcaption>
</figure>

## Lớp cuối cấp PTCS

### Bài 1/164

**Đề bài.** Tìm tất cả các số nguyên tố dạng $\dfrac{n(n+1)(n+2)}{6} + 1$ với $n$ là số tự nhiên.

*Lời giải (Dựa theo lời giải của bạn Vũ Xuân Hạ, 11T, Lam Sơn, Thanh Hóa).*

Ta có:

$$\frac{n(n+1)(n+2)}{6} + 1 = \frac{n^3 + 3n^2 + 2n + 6}{6} = \frac{n^2(n+3) + 2(n+3)}{6} = \frac{(n+3)(n^2+2)}{6}.$$

Có thể phân tích thành bốn dạng tích sau đây:

$$\frac{n+3}{6} \cdot (n^2 + 2); \qquad \frac{n+3}{3} \cdot \frac{n^2 + 2}{2}; \qquad \frac{n+3}{2} \cdot \frac{n^2 + 2}{3}; \qquad (n+3) \cdot \frac{n^2 + 2}{6}.$$

Điều kiện cần để mỗi tích này nguyên tố là có một thừa số bằng đơn vị. Vì $n + 3$ và $n^2 + 2$ đều lớn hơn $2$ nên chỉ có thể xảy ra:

$$\frac{n+3}{6}, \qquad \frac{n^2+2}{3}, \qquad \frac{n^2+2}{6} \quad \text{bằng } 1.$$

Các giá trị tương ứng của $n$ là $3, 1$ và $2$; các số tương ứng là: $11, 2$ và $5$. Các số này đều nguyên tố và là toàn bộ các số phải tìm.

*Nhận xét:* Bạn Lê Cẩm Hà (nữ) (6E chuyên toán, PTCS Ba Đình, thị xã Thanh Hóa) bỏ sót trường hợp $n = 1$. — **Đ. V.**

### Bài 2/164

**Đề bài.** Tô màu đỏ các cung của một đường tròn một cách tùy ý, biết rằng tổng độ dài các cung bị tô màu nhỏ hơn nửa chu vi đường tròn. Chứng minh rằng luôn vẽ được một dây cung của đường tròn có độ dài cho trước bé hơn đường kính mà hai đầu của dây ấy không bị tô màu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-03-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2/164: Đường tròn với cung đỏ AB, cung xanh A'B' và dây cung NN' = a">
  <figcaption>Hình vẽ Bài 2/164</figcaption>
</figure>

*Lời giải.*

Giả sử độ dài cho trước đó là $a$. Ta tô màu xanh các cung của đường tròn bằng cách sau: Giả sử $\wideparen{AB}$ là một cung tô màu đỏ của đường tròn, ta lấy trên đường tròn theo chiều kim đồng hồ hai điểm $A', B'$ sao cho $AA' = a$ và $\wideparen{AB} = \wideparen{A'B'}$. Ta tô màu xanh cung $\wideparen{A'B'}$. Như vậy ứng với mỗi cung tô màu đỏ ta được một cung tô màu xanh có cùng độ dài. Các cung tô màu xanh có tổng độ dài bé hơn hoặc bằng tổng độ dài các cung tô màu đỏ (vì có thể có một số cung tô màu xanh chờm lên cung đã tô màu đỏ).

Theo đầu bài tổng độ dài các cung tô màu đỏ nhỏ hơn nửa chu vi đường tròn nên tổng độ dài các cung được tô màu (xanh và đỏ) nhỏ hơn chu vi đường tròn. Như thế ắt phải có điểm $N'$ của đường tròn không được tô màu xanh hoặc đỏ. Lấy trên đường tròn một điểm $N$ về phía ngược chiều kim đồng hồ đối với $N'$ sao cho $NN' = a$. Ta thấy $N$ sẽ không thuộc một cung tô màu đỏ nào vì rằng nếu $N$ thuộc cung tô màu đỏ nào đấy thì theo cách tô màu xanh nêu trên $N'$ phải thuộc cung tô màu xanh. Vậy $NN'$ chính là dây cung có độ dài cho trước $a$ mà hai đầu $N, N'$ của nó không bị tô màu.

*Nhận xét:* Bạn Vũ Xuân Hạ có lời giải giống như lời giải trên nhưng sử dụng kiến thức vượt quá mức PTCS. Có quá ít bạn giải được bài toán này. — **Đ. V.**

## Các lớp PTTH

### Bài 3/164

**Đề bài.** Cho $a_1 \in \mathbb{R}$ và $a_{n+1} = a_n(1 - a_n)\; \forall n \ge 1$. Hỏi rằng với giá trị nào của $a_1$ thì dãy $(a_n)$ hội tụ?

*Lời giải (Của bạn Vũ Xuân Hạ, 11T, Lam Sơn, Thanh Hóa).*

1. Nếu $0 \le a_1 \le 1$ thì bằng quy nạp dễ dàng chứng minh rằng $0 \le a_{n+1} = a_n(1 - a_n) \le a_n \le 1$.
   Dãy $\{a_n\}$ giảm, bị chặn dưới bởi $0$ nên hội tụ (dễ thấy hội tụ tại $0$).
2. Nếu $a_1 < 0$ hoặc $a_1 > 1$ thì $a_2 < 0$. Đặt $b_n = -a_n$, ta có $b_{n+1} = b_n(1 + b_n)$ và $b_n > 0$ (với $n \ge 2$), và dễ thấy dãy $\{b_n\}$ tăng. Nếu nó có giới hạn $\alpha$ thì có $\alpha = \alpha(1 + \alpha) \Rightarrow \alpha^2 = 0 \Rightarrow \alpha = 0$, vô lý.

Tóm lại dãy $\{a_n\}$ hội tụ khi và chỉ khi $a_1 \in [0, 1]$.

*Nhận xét:* Nhiều bạn tham gia giải và giải tốt bài toán này. — **V. Đ. H.**

### Bài 4/164

**Đề bài.** Chứng minh rằng mỗi phần tử của tập hợp $M = \{1, 2, \dots, 1987\}$ có thể tô bằng một trong $4$ màu sao cho mỗi dãy lập thành cấp số cộng bởi $10$ phần tử của tập hợp $M$ không đồng màu.

*Lời giải (Dựa theo Đoàn Hồng Nghĩa, 12CT, Lê Hồng Phong, thành phố Hồ Chí Minh).*

Gọi $S$ là số cách tô màu mỗi phần tử của $M$ bằng một trong $4$ màu thì:

$$S = 4^{1987}. \tag{1}$$

Xét các cấp số cộng trong $M$ có $10$ số hạng với số hạng thứ nhất là $k$ và công sai $d$ thì $1 \le k \le 1978$ và $d \le \left\lfloor (1987 - k)/9 \right\rfloor$. Gọi $R$ là số các cấp số cộng này thì:

$$R = \sum_{k=1}^{1987} \left\lfloor (1987 - k)/9 \right\rfloor < (1986 + 1985 + \dots + 9)/9 = (997{,}5 \times 1978)/9 < 2^{10} \cdot 2^{11} / 2^3 = 4^9,$$

hay

$$R < 4^9. \tag{2}$$

Số cách tô màu $M$ sao cho có ít nhất một cấp số cộng gồm $10$ số hạng đồng màu là (không vượt quá):

$$N \le 4 \cdot R \cdot 4^{1977}. \tag{3}$$

Từ (1), (2) và (3) ta thấy $N < S$ nên sẽ tồn tại cách tô màu các phần tử của $M$ bằng một trong $4$ màu sao cho mỗi dãy lập thành cấp số cộng $10$ số hạng của $M$ không đồng màu.

*Nhận xét:* Các bạn Vũ Xuân Hạ (Lam Sơn, Thanh Hóa), Võ Đức Khánh (Lê Hồng Phong, TP. Hồ Chí Minh), Võ Văn Quang (Quốc học Huế) cũng có lời giải tốt song không được gọn và sáng sủa như lập luận trong lời giải trên. — **L. T. H.**

### Bài 5/164

**Đề bài.** Cho năm số dương $a, b, c, p, q$. Chứng minh rằng:

$$\frac{a}{pb + qc} + \frac{b}{pc + qa} + \frac{c}{pa + qb} \ge \frac{3}{p + q}.$$

*Lời giải.*

**Cách 1** *(của bạn Đoàn Hồng Nghĩa, 12CT, Lê Hồng Phong, TP. Hồ Chí Minh; Võ Văn Quang, Phó Đức Tài, Quốc học Huế).*

Áp dụng bất đẳng thức Bunhiacôpxki ta có:

$$\begin{aligned}
(a + b + c)^2 &= \left[\sqrt{a(pb+qc)}\sqrt{\frac{a}{pb+qc}} + \sqrt{b(pc+qa)}\sqrt{\frac{b}{pc+qa}} + \sqrt{c(pa+qb)}\sqrt{\frac{c}{pa+qb}}\right]^2 \\
&\le \big[a(pb+qc) + b(pc+qa) + c(pa+qb)\big]\left(\frac{a}{pb+qc} + \frac{b}{pc+qa} + \frac{c}{pa+qb}\right) \\
&= (p + q)(ab + bc + ca)\left(\frac{a}{pb+qc} + \frac{b}{pc+qa} + \frac{c}{pa+qb}\right) \\
&\le (p + q)\left(\frac{a+b+c}{\sqrt{3}}\right)^2 \left(\frac{a}{pb+qc} + \frac{b}{pc+qa} + \frac{c}{pa+qb}\right).
\end{aligned}$$

Vậy

$$\frac{a}{pb + qc} + \frac{b}{pc + qa} + \frac{c}{pa + qb} \ge \frac{3}{p + q}.$$

Dấu bằng xảy ra khi và chỉ khi $a = b = c$.

**Cách 2** *(của bạn Hà Huy Tài, 10CT, ĐHTH Hà Nội; Trần Minh Anh, Quảng Nam – Đà Nẵng).*

Đặt $x = pb + qc$, $y = pc + qa$, $z = pa + qb$. Khi đó:

$$\begin{aligned}
a(p^3 + q^3) &= p^2 z + q^2 y - pqx, \\
b(p^3 + q^3) &= p^2 x + q^2 z - pqy, \\
c(p^3 + q^3) &= p^2 y + q^2 x - pqz.
\end{aligned}$$

Bất đẳng thức cần chứng minh tương đương với:

$$p^2\left(\frac{x}{y} + \frac{y}{z} + \frac{z}{x}\right) + q^2\left(\frac{x}{z} + \frac{z}{y} + \frac{y}{x}\right) \ge 3p^2 + 3q^2.$$

Song điều này suy từ bất đẳng thức Côsy: $\dfrac{x}{y} + \dfrac{y}{z} + \dfrac{z}{x} \ge 3$.

*Nhận xét:* Tất cả các bạn tham gia giải bài này đều giải đúng. — **Đ. H. T.**

### Bài 6/164

**Đề bài.** Tìm tất cả các nghiệm tự nhiên của phương trình:

$$y^3 z^2 + (y^3 - 2xy)z + x(x - y) = 0. \tag{1}$$

*Lời giải.*

**Cách 1** *(của Vũ Xuân Hạ, 11T, Lam Sơn, Thanh Hóa).*

Viết lại (1) dưới dạng:

$$\begin{aligned}
(yz - x)^2 + y(yz - x) &= -y^3 z^2 - y^3 z + y^2 z^2 + y^2 z \\
\Leftrightarrow \left(yz - x + \frac{y}{2}\right)^2 &= (z + 1)(1 - y)y^2 z + \frac{y^2}{4}. \tag{2}
\end{aligned}$$

Từ đó suy ra để các số tự nhiên $(x, y, z)$ là nghiệm của (1) ta phải có:

$$\frac{y^2}{4} \ge y^2(z + 1)(y - 1)z \Leftrightarrow y = 1 \quad (\text{do } y, z \in \mathbb{N}).$$

Với $y = 1$, từ (2) ta có:

$$\left(z - x + \frac{1}{2}\right)^2 = \frac{1}{4} \Leftrightarrow \begin{cases} z - x = 0 \\ \text{hoặc } z - x = -1 \end{cases} \Leftrightarrow \begin{cases} z = x \\ \text{hoặc } z = x - 1. \end{cases}$$

Vậy tất cả các nghiệm tự nhiên của (1) là tất cả các bộ số có dạng $(x = n, y = 1, z = n)$ và $(x = n + 1, y = 1, z = n)$ với $n \in \mathbb{N}$.

**Cách 2** *(Dựa theo Hà Huy Tài, A0 10 Đại học Tổng hợp Hà Nội và Đoàn Hồng Nghĩa, 12CT, Lê Hồng Phong, TP. Hồ Chí Minh).*

Viết lại (1) dưới dạng:

$$x^2 - (y + 2yz)x + y^3 z^2 + y^3 z = 0. \tag{2}$$

Coi (2) là phương trình bậc hai đối với $x$, ta thấy để các số tự nhiên $(x, y, z)$ là nghiệm của (1) ta phải có biệt thức $\Delta$ của (2) không âm. Do:

$$\Delta = y^2(1 + 2z)^2 - 4y^3 z(z + 1) = y^2\big[1 + 4z(z + 1)(1 - y)\big]$$

nên $\Delta \ge 0$ khi và chỉ khi $y = 1$ (do $y \in \mathbb{N}^*$). Với $y = 1$, từ (2) ta có:

$$x_{1,2} = \frac{2z + 1 \pm 1}{2} \Rightarrow x_1 = z + 1,\; x_2 = z.$$

Vậy tập hợp tất cả các nghiệm tự nhiên của (1) là:

$$\{(n, 1, n) \mid n \in \mathbb{N}\} \cup \{(n + 1, 1, n) \mid n \in \mathbb{N}\}.$$

*Nhận xét:* Các bạn Phó Đức Tài, Võ Văn Quang (11CT, Quốc học Huế), Đỗ Nguyên Tín (10A, PTTH Hoài Ân, Nghĩa Bình), Phạm Huy Hoàng (A0 10 ĐHTH, Hà Nội) và Nguyễn Thanh Hải (11T, Lam Sơn, Thanh Hóa) cũng có lời giải đúng. Nhiều bạn khác tỏ ra nắm chưa vững khái niệm nghiệm của phương trình hoặc khái niệm số tự nhiên. — **N. K. M.**

### Bài 7/164

**Đề bài.** Giải phương trình:

$$\cos x - 3\sqrt{3}\,\sin x = \cos 7x. \tag{1}$$

*Lời giải (của Trần Minh Anh, 11T, trường Năng khiếu Quảng Nam – Đà Nẵng).*

Ta có:

$$\begin{aligned}
(1) &\Leftrightarrow \cos x - \cos 7x - 3\sqrt{3}\,\sin x = 0 \\
&\Leftrightarrow 2\sin 3x \sin 4x - 3\sqrt{3}\,\sin x = 0 \\
&\Leftrightarrow 2\sin 4x \sin x (3 - 4\sin^2 x) - 3\sqrt{3}\,\sin x = 0 \\
&\Leftrightarrow \sin x \big[2\sin 4x(1 + 2\cos 2x) - 3\sqrt{3}\big] = 0 \\
&\Leftrightarrow \left[\begin{aligned}
\sin x &= 0 & (2) \\
2\sin 4x (1 + 2\cos 2x) &= 3\sqrt{3} & \text{hay } \sin 4x (1 + 2\cos 2x) = \frac{3\sqrt{3}}{2}. & (3)
\end{aligned}\right.
\end{aligned}$$

Ta có: $(2) \Leftrightarrow x = k\pi$, $k = 0, \pm 1, \pm 2, \dots$.

$$(3) \Leftrightarrow 2\sin 4x \cos 2x + \sin 4x = \frac{3\sqrt{3}}{2} \Leftrightarrow 4\sin 2x \cos^2 2x + \sin 4x = \frac{3\sqrt{3}}{2}. \tag{4}$$

Áp dụng bất đẳng thức Côsi cho ba số $\sin^2 2x$, $\dfrac{\cos^2 2x}{2}$ và $\dfrac{\cos^2 2x}{2}$ ta được:

$$1 = \sin^2 2x + \frac{\cos^2 2x}{2} + \frac{\cos^2 2x}{2} \ge 3\sqrt[3]{\frac{(\sin 2x \cos^2 2x)^2}{4}}.$$

Suy ra:

$$\sin 2x \cos^2 2x \le |\sin 2x \cos^2 2x| \le \frac{2}{3\sqrt{3}}.$$

Do đó:

$$4\sin 2x \cos^2 2x + \sin 4x \le \frac{8}{3\sqrt{3}} + 1 < \frac{3\sqrt{3}}{2}. \tag{5}$$

Từ (4) và (5) suy ra phương trình (3) vô nghiệm. Vậy phương trình đã cho chỉ có duy nhất một họ nghiệm $x = k\pi$, $k = 0, \pm 1, \pm 2, \dots$.

*Nhận xét:* Các bạn Võ Đức Khánh, Đào Đức Minh, Đoàn Hồng Nghĩa (PTTH Lê Hồng Phong, TP. Hồ Chí Minh); Phó Đức Tài (Quốc học Huế), Vũ Xuân Hạ (PTTH Lam Sơn, Thanh Hóa) và Hà Huy Tài (A0 10 ĐHTH Hà Nội) cũng có lời giải đúng. Nhiều bạn khác giải sai phần chứng minh phương trình (3) vô nghiệm. — **N. K. M.**

### Bài 8/164

**Đề bài.** Trong một ngày hội tham dự có $n$ cặp vợ chồng. Mỗi người trò chuyện với tất cả các người khác, trừ vợ hoặc chồng của mình (vợ hay chồng tùy từng trường hợp). Các cuộc trò chuyện lập thành các cụm hay các nhóm người $C_1, C_2, \dots, C_k$ với các tính chất sau: không có một cặp vợ chồng nào nói chuyện trong cùng một nhóm, nhưng với bất kỳ một cặp hai người nào khác cũng có đúng một nhóm để họ trò chuyện. Chứng minh rằng nếu $n \ge 4$ thì $k \ge 2n$.

*Lời giải (của bạn Võ Đức Khánh, 11CT, PTTH Lê Hồng Phong, TP. Hồ Chí Minh).*

Gọi $g_i$ là số nhóm có người thứ $i$ tham gia trò chuyện ($i = \overline{1, 2n}$). Ta có $g_i \ge 2,\; \forall i = \overline{1, 2n}$ (vì người thứ $i$ nói chuyện ít nhất với $1$ cặp vợ chồng $(A, B)$ và tồn tại hai nhóm khác nhau chứa $A$, chứa $B$).

Như vậy chỉ xảy ra hai trường hợp:

**Trường hợp 1:** $\exists i$ sao cho $g_i = 2$. Giả sử $C_m \cap C_n = \{i\}$ ($C_t$ xem như là $1$ tập hợp). Khi đó mỗi đôi vợ chồng không kể đôi vợ chồng của $i$ có một người tham gia vào $C_m$ và người kia trong $C_n$. Ký hiệu $|C|$ là số phần tử của tập $C$ và đặt $C_m^* = C_m \setminus \{i\}$, $C_n^* = C_n \setminus \{i\}$, thì $|C_m^*| = n - 1$, $|C_n^*| = n - 1$.

Mỗi người thuộc $C_m^*$ sẽ nói chuyện với người không phải là bạn đời của mình của nhóm $C_n^*$. Do các nhóm này phân biệt cho nên có tất cả $(n - 1)(n - 2)$ nhóm như vậy. Khi đó:

$$k \ge (n - 1)(n - 2) + 2 = 2n + (n - 1)(n - 4).$$

Vậy $k \ge 2n$ (vì $n \ge 4$).

**Trường hợp 2:** Với mọi $i = \overline{1, 2n}$ có $g_i \ge 3$. Khi đó gán cho người thứ $i$ biến số $x_i$ ($\forall i = \overline{1, 2n}$). Xét hệ phương trình $2n$ ẩn $(x_1, \dots, x_{2n})$:

$$\sum_{i \in C_t} x_i = 0 \qquad (t = \overline{1, k}). \tag{1}$$

Giả sử $k < 2n$, nghĩa là số phương trình của (1) ít hơn số ẩn. Khi đó hệ (1) có nghiệm không tầm thường (các $x_i$ không phải tất cả đều bằng $0$) (2). Mặt khác nếu đặt:

$$y_t = \sum_{i \in C_t} x_i,$$

$$M = \{(i, j) \mid i \text{ và } j \text{ là vợ chồng}\}, \qquad M^* = \{(i, j) \mid i \ne j \text{ và } i, j \text{ không là vợ chồng}\}.$$

Ta có:

$$\begin{aligned}
\sum_{t=1}^k y_t^2 &= \sum_{t=1}^k \left(\sum_{i \in C_t} x_i\right)^2 = \sum_{i=1}^{2n} g_i x_i^2 + 2 \sum_{(i,j) \in M^*} x_i x_j \\
&= \sum_{i=1}^{2n} x_i^2 (g_i - 1) + \sum_{i=1}^{2n} x_i^2 + 2\sum_{i \ne j} x_i x_j - 2\sum_{(i,j) \in M} x_i x_j \\
&= \sum_{i=1}^{2n} x_i^2 (g_i - 1) + \left(\sum_{i=1}^{2n} x_i\right)^2 - 2\sum_{(i,j) \in M} x_i x_j \\
&= \sum_{i=1}^{2n} x_i^2 (g_i - 2) + \left(\sum_{i=1}^{2n} x_i\right)^2 + \sum_{(i,j) \in M} (x_i - x_j)^2.
\end{aligned}$$

Do đó:

$$\sum_{t=1}^k y_t^2 = 0 \Leftrightarrow x_i = 0 \quad (\forall i),$$

hay là $y_t^2 = 0 \Leftrightarrow x_i = 0$ (3).

Từ (2), (3) ta có mâu thuẫn. Vậy có $k \ge 2n$. Tóm lại: khi $n \ge 4$ ta luôn có $k \ge 2n$.

*Nhận xét:* Chỉ có hai bạn Võ Đức Khánh và Đoàn Hồng Nghĩa giải bài toán này. — **V. Đ. H.**

### Bài 9/164

**Đề bài.** Chứng minh rằng điều kiện cần và đủ để tam giác có ba góc nhọn là các cạnh của nó thỏa mãn hệ thức:

$$a^8 + b^8 + c^8 < 2(a^4 b^4 + b^4 c^4 + c^4 a^4).$$

*Lời giải (Của Phạm Lực Thắng, 10CT ĐHTH; Nguyễn Hữu Chí, 11CT – Phan Bội Châu, Nghệ Tĩnh).*

Ta có:

$$a^8 + b^8 + c^8 < 2(a^4 b^4 + b^4 c^4 + c^4 a^4) \Leftrightarrow (a^2 + b^2 + c^2)(a^2 + c^2 - b^2)(a^2 + b^2 - c^2)(b^2 + c^2 - a^2) > 0. \tag{1}$$

Nếu tam giác có ba góc nhọn thì $a^2 + c^2 > b^2$, $a^2 + b^2 > c^2$, $b^2 + c^2 > a^2$, do đó (1) thỏa mãn.

Ngược lại nếu (1) thỏa mãn và $a, b, c$ là ba cạnh của tam giác thì ta thấy hoặc cả ba số $A, B, C$ đều dương hoặc hai trong ba số $A, B, C$ là âm, với:

$$A = a^2 - b^2 + c^2, \qquad B = a^2 + b^2 - c^2, \qquad C = b^2 + c^2 - a^2.$$

Trường hợp thứ nhất xảy ra cho ta thấy tam giác có ba góc nhọn. Trường hợp thứ hai không xảy ra vì trong một tam giác không thể có hai góc tù. Vậy ta có đ.p.c.m.

*Nhận xét:* Đa số các bạn giải đúng nhưng còn dài. — **Đ. H. T.**

### Bài 10/164

**Đề bài.** Cho tam giác $ABC$ và hai số thực dương $a, b$. Một đường thẳng $d$ thay đổi cắt các cạnh $AB$ và $AC$ tại $M$ và $N$ sao cho $b \cdot \dfrac{MB}{MA} + a \cdot \dfrac{NC}{NA} = 1$. Chứng minh rằng đường thẳng $d$ luôn luôn đi qua một điểm cố định.

*Lời giải (Của Trần Minh Anh, 11T, trường Năng khiếu, Quảng Nam – Đà Nẵng).*

Trên $BC$ lấy điểm $D$ sao cho $\dfrac{DB}{DC} = \dfrac{a}{b}$ (1). Đường thẳng $d$ lần lượt cắt $AB, AC, AD$ và $BC$ kéo dài tại $M, N, E$ và $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-03-bai10.svg' | relative_url }}" alt="Hình vẽ Bài 10/164: Đường thẳng d cắt các cạnh tam giác ABC tại M, N, E, F">
  <figcaption>Hình vẽ Bài 10/164</figcaption>
</figure>

Theo định lý Mênêlaus cho đường thẳng $d$ với các tam giác $ABC$ và $ABD$ ta được:

$$\frac{FC}{FB} \cdot \frac{MB}{MA} \cdot \frac{NA}{NC} = 1, \tag{2}$$

$$\frac{ED}{EA} \cdot \frac{MA}{MB} \cdot \frac{FB}{FD} = 1. \tag{3}$$

Đặt $\dfrac{MB}{MA} = x$, $\dfrac{NC}{NA} = y$. Theo đầu bài ta có:

$$bx + ay = 1. \tag{4}$$

Từ (1), (2) và (4) ta tính được:

$$\frac{FB}{FC} = \frac{x}{y}; \qquad \frac{FB}{BC} = \frac{x}{y - x}; \qquad \frac{FB}{BD} = \frac{x(a+b)}{a(y-x)}$$

và

$$\frac{FB}{FD} = \frac{x(a+b)}{a(y-x) + x(a+b)} = x(a+b).$$

Từ đây và (3) ta có:

$$\frac{ED}{EA} = \frac{FD}{FB} \cdot \frac{MB}{MA} = \frac{1}{a+b}. \tag{5}$$

Vì $A, D$ cố định nên từ (5) suy ra $E$ cố định (đ.p.c.m.). — **L. T. H.**

### Bài 11/164

**Đề bài.** Cho tam giác $ABC$ và $2$ điểm $M, N$ chuyển động trên $2$ cạnh $AB$ và $AC$ sao cho $BM = CN$. Gọi $P$ là điểm đối xứng của $N$ qua $C$. Tìm quỹ tích trọng tâm của các tam giác $AMN$ và $AMP$.

*Lời giải.*

#### 1. Quỹ tích trọng tâm $\triangle AMN$

Trước hết ta tìm quỹ tích trung điểm $I$ của $MN$. Gọi $I, J, K, L$ lần lượt là trung điểm của $MN, NB, BC$ và $MC$. Gọi $AA_1$ là đường phân giác trong của $\widehat{BAC}$; $I_0$ là giao điểm của đường thẳng đi qua $K$ song song với $AA_1$ với cạnh $AB$ hoặc $AC$.

**Phần thuận:** Ta có $IJ = \dfrac{1}{2}MB = LK$; $IL = \dfrac{1}{2}NC = JK$ mà $BM = NC$ nên tứ giác $IJKL$ là hình thoi và từ đó có $KI \parallel AA_1$. Do $K$ cố định nên $I$ nằm trên đường thẳng cố định $KI_0$.

**Giới hạn:** $I$ nằm trên đoạn thẳng $KI_0$.

**Phần đảo:** Lấy điểm $I$ tùy ý thuộc đoạn $KI_0$, qua $I$ kẻ đường thẳng song song với $AB$ cắt $AC$ ở $I'$. Gọi $N$ là điểm đối xứng của $A$ đối với $I'$ ($N$ thuộc cạnh $AC$), đường thẳng $NI$ cắt cạnh $AB$ ở $M$. Ta sẽ chứng minh $I$ là trung điểm của $MN$ và $BM = CN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-03-bai11a.svg' | relative_url }}" alt="Hình vẽ Bài 11/164 phần 1: Quỹ tích trọng tâm tam giác AMN">
  <figcaption>Hình vẽ Bài 11/164 (Phần 1)</figcaption>
</figure>

Thực vậy, $I$ là trung điểm $MN$ do $I'A = I'N$, $II' \parallel AB$. Gọi $J, L$ là trung điểm $BN, CM$ ta có $IJ \parallel LK \parallel AB$; $IL \parallel AC \parallel JK$ nên $IJKL$ là hình bình hành mà $KI_0 \parallel AA_1$ nên $IK$ là đường phân giác $\widehat{JIL}$, nên $IJKL$ là hình thoi. Từ đó $BM = CN$.

**Kết luận:** Quỹ tích của $I$, trung điểm của $MN$, là đoạn thẳng $I_0K$. Từ quỹ tích của $I$ ta suy ra quỹ tích trọng tâm tam giác $AMN$ là đoạn thẳng $GI_1$, ảnh của đoạn thẳng $I_0K$ qua phép vị tự tâm $A$, tỷ số $2/3$ ($G$ là trọng tâm $\triangle ABC$, $AI_1 = 2I_1I_0$).

#### 2. Quỹ tích trọng tâm $\triangle AMP$

Trước hết ta tìm quỹ tích của $E$, trung điểm của $MP$. Gọi $K, L, E, D$ lần lượt là trung điểm các đoạn thẳng $BC, MC, MP, BP$. $Ax$ là đường phân giác ngoài của $\widehat{BAC}$. Gọi $E_0$ là giao của đường thẳng $AC$ với đường thẳng qua $K$ và song song $Ax$. Tương tự phần trên ta có tứ giác $KLED$ là hình thoi, $KE \parallel Ax$ và $E$ nằm trên đoạn thẳng $KE_0$.

**Đảo lại:** Lấy điểm $E$ tùy ý thuộc $KE_0$, kẻ $EE' \parallel AB$, $E' \in AC$. Lấy $P$ đối xứng của $A$ qua $E'$ (có $P$ thuộc đường thẳng $AC$), đường thẳng $PE$ cắt đoạn $AB$ ở $M$. Ta chứng minh $E$ là điểm giữa $MP$ và $MB = CP$. Thực vậy: $E$ là điểm giữa $MP$ do $E'P = E'A$, $EE' \parallel AB$. Gọi $K, D$ là trung điểm $BC$ và $BP$ (và $L$ là trung điểm $MC$), ta có $KLED$ là hình bình hành mà $KE \parallel Ax$ nên $KE$ là đường phân giác $\widehat{DKL}$. Vậy $KLED$ là hình thoi, suy ra $MB = CP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-03-bai11b.svg' | relative_url }}" alt="Hình vẽ Bài 11/164 phần 2: Quỹ tích trọng tâm tam giác AMP">
  <figcaption>Hình vẽ Bài 11/164 (Phần 2)</figcaption>
</figure>

Vậy quỹ tích của $E$, trung điểm của $MP$, là đoạn thẳng $KE_0$. Từ đó quỹ tích trọng tâm $\triangle MAP$ là đoạn thẳng $GE_1$ ảnh của đoạn $KE_0$ qua phép vị tự tâm $A$ tỷ số $2/3$ ($G$ là trọng tâm $\triangle BAC$, $AE_1 = 2E_1E_0$).

*Nhận xét:* Có nhiều bạn dùng kiến thức về véctơ để giải bài toán này cũng cho lời giải tốt. Một số bạn giải tốt bài toán này là: Vũ Xuân Hạ (11T, Lam Sơn, Thanh Hóa), Đỗ Nguyên Tín (10A, Hoài Ân, Nghĩa Bình). — **T. V. T.**

### Bài 12/164

**Đề bài.** Cho hai hình cầu đồng tâm bán kính $1$ và $4$. Xét hình chóp $S.A_1A_2\dots A_n$ có đỉnh $S$ thuộc mặt cầu nhỏ, $A_i$ ($i = \overline{1, n}$) thuộc mặt cầu lớn. Hãy xác định $S$ và $A_i$ ($i = \overline{1, n}$) để thể tích hình chóp là lớn nhất.

*Lời giải.*

Ta có kết quả quen biết sau: trong số các đa giác $n$ cạnh nội tiếp cùng một đường tròn thì đa giác đều có diện tích lớn nhất.

Gọi $O$ là tâm hình cầu, $H$ là chân đường vuông góc hạ từ $O$ xuống mặt phẳng $A_1A_2\dots A_n$. Gọi $S_1$ là giao điểm của đường thẳng $OH$ với mặt cầu nhỏ cách xa mặt phẳng $A_1A_2\dots A_n$ nhất. Đặt $x = OH$ ta có $0 \le x \le 4$. Với mỗi $x$ ta có quan hệ thể tích:

$$V_{S.A_1A_2\dots A_n} \le V_{S_1.A_1A_2\dots A_n} = \frac{1}{3} S_1H \cdot \mathrm{dt}(A_1A_2\dots A_n) \le \frac{1}{3} S_1H \cdot \mathrm{dt}(B_1B_2\dots B_n),$$

ở đó $B_1B_2\dots B_n$ là đa giác đều $n$ cạnh nội tiếp trong cùng một đường tròn ngoại tiếp đa giác $A_1A_2\dots A_n$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-03-bai12.svg' | relative_url }}" alt="Hình vẽ Bài 12/164: Hai mặt cầu đồng tâm bán kính 1 và 4 với hình chóp S.A1A2...An">
  <figcaption>Hình vẽ Bài 12/164</figcaption>
</figure>

Có $S_1H = x + 1$; $R^2 = HA_1^2 = OA_1^2 - OH^2 = 16 - x^2$; $\mathrm{dt}(B_1\dots B_n) = \dfrac{n}{2}(16 - x^2)\sin\left(\dfrac{2\pi}{n}\right)$.

Vậy

$$V_{S.A_1\dots A_n} \le \frac{n}{6}\sin\left(\frac{2\pi}{n}\right)(x + 1)(16 - x^2), \qquad x \in [0, 4].$$

Xét $f(x) = (x + 1)(16 - x^2) = -x^3 - x^2 + 16x + 16$ với $x \in [0, 4]$.

$$f'(x) = -3x^2 - 2x + 16; \qquad f'(x) = 0 \Leftrightarrow x_1 = 2 \quad (\text{do } x \in [0, 4]).$$

Vậy: $f_{\max} = \max\{f(0), f(2), f(4)\} = f(2) = 36$. Từ đó:

$$V_{S.A_1A_2\dots A_n} \le 6n\sin\left(\frac{2\pi}{n}\right)$$

và thể tích hình chóp $S.A_1A_2\dots A_n$ lớn nhất bằng $6n\sin(2\pi/n)$ đạt được khi $A_1\dots A_n$ là đa giác đều nội tiếp trong đường tròn thiết diện cách tâm $O$ một khoảng $x = 2$, còn $S$ trên mặt cầu nhỏ cách xa thiết diện nhất.

*Nhận xét:* Có nhiều bạn giải được bài toán này, trong số đó các bạn sau đây có lời giải tốt hơn cả: Đoàn Hồng Nghĩa, Đào Đức Minh, Võ Đức Khánh (CT Lê Hồng Phong, TP. Hồ Chí Minh), Vũ Xuân Hạ (11T, Lam Sơn, Thanh Hóa), Lê Trường Lân (11CT, ĐHSP Hà Nội I) và Hà Huy Tài (A0 10 CT, ĐHTH Hà Nội). — **T. V. T.**
