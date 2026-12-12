---
layout: thtt_article
title: "Sử dụng hệ thức Viète trong số học"
slug: "su-dung-he-thuc-viete-trong-so-hoc"
section: "Dành cho Trung học Cơ sở"
author: "Hoàng Việt Dũng (GV THCS Đặng Thai Mai, TP. Vinh, Nghệ An) – Nguyễn Công Lợi (GV THCS Thị trấn Quỳ Hợp, H. Quỳ Hợp, Nghệ An)"
issue: 573
month: 3
year: 2025
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/573/su-dung-he-thuc-viete-trong-so-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Hệ thức Viète được sử dụng ở một số bài toán liên quan đến phương trình bậc hai để giải quyết các bài toán liên quan. Ngoài ra, hệ thức này cũng khá hữu hiệu ở các dạng toán khác... Chúng tôi xin giới thiệu một ứng dụng của hệ thức Viète trong các bài toán số học.

### Thí dụ 1

*Cho các số nguyên $x$ thỏa mãn $x^2 + 2$ chia hết cho $x - 1$. Chứng minh rằng*
$$A = \frac{x^2 + 2025x - 2023}{x - 1}$$
*là hiệu của hai số chính phương.*

**Hướng dẫn giải.** Trước hết ta viết lại $A$ như sau:
$$A = \frac{x^2 + 2025x - 2023}{x - 1} = \frac{x^2 + 2 + 2025(x - 1)}{x - 1} = \frac{x^2 + 2}{x - 1} + 2025.$$

Như vậy để chứng minh được $A$ là hiệu của hai số chính phương ta cần phải tính được giá trị của $\dfrac{x^2 + 2}{x - 1}$. Do $x^2 + 2$ chia hết cho $x - 1$ nên tồn tại số nguyên $m$ thỏa mãn $\dfrac{x^2 + 2}{x - 1} = m$. Đến đây ta quy bài toán về tìm các số nguyên $m$ để phương trình $x^2 - mx + m + 2 = 0$ có các nghiệm đều nguyên.

Xem phương trình trên là phương trình bậc hai ẩn $x$ và tham số $m$, khi đó để phương trình có nghiệm thì ta cần có $\Delta_x = m^2 - 4(m + 2) \ge 0$.

Giả sử phương trình có các nghiệm nguyên là $x_1, x_2$. Chú ý rằng phương trình trên có hệ số $a = 1$ nên theo hệ thức Viète thì ta có:
$$x_1 + x_2 = m; \quad x_1 x_2 = m + 2.$$

Như vậy chỉ cần tìm được các giá trị nguyên của hai nghiệm thì sẽ tìm được giá trị của $m$ tương ứng. Từ các hệ thức Viète như trên ta có:
$$x_1 x_2 - (x_1 + x_2) = 2 \quad \text{hay} \quad (x_1 - 1)(x_2 - 1) = 3.$$

Khi đó $x_1 - 1$ và $x_2 - 1$ là các ước của $3$, mà ta lại có $3 = 1 \cdot 3 = (-1) \cdot (-3)$ nên việc tìm hai nghiệm $x_1; x_2$ hoàn toàn đơn giản. Qua đó ta tìm được các giá trị $m$ là $m = -2$ và $m = 6$.

Do các giá trị $m$ đều là số chẵn nên $A = m + 2025$ là số lẻ. Đặt $A = 2k + 1$ với $k$ là số nguyên dương. Khi đó ta có:
$$A = 2k + 1 = (k + 1)^2 - k^2$$
là hiệu của hai số chính phương. Vậy bài toán được chứng minh hoàn tất.

**Nhận xét.** Quá trình phân tích, suy luận như trên tập trung chủ yếu theo hướng sử dụng hệ thức Viète để giải quyết bài toán. Ngoài ra ta cũng có thể giải quyết bài toán theo hướng khác như sau:

- *Hướng 1.* Do phương trình có nghiệm nguyên nên ta cần có $\Delta_x$ là số chính phương. Từ đó ta quy về giải phương trình nghiệm nguyên
  $$m^2 - 4(m + 2) = k^2 \quad \text{hay} \quad (m - 2 + k)(m - 2 - k) = 12.$$
- *Hướng 2.* Ta có biến đổi
  $$m = \frac{x^2 + 2}{x - 1} = \frac{x^2 - 1 + 3}{x - 1} = x + 1 + \frac{3}{x - 1},$$
  như vậy để tìm giá trị của $m$ nguyên ta đi tìm $x$ nguyên thỏa mãn $x - 1 \in \{-3; -1; 1; 3\}$.

### Thí dụ 2

*Tìm nghiệm nguyên của phương trình*
$$\frac{x + y}{x^2 - xy + y^2} = \frac{3}{7}.$$

**Hướng dẫn giải.** Ta có $(3, 7) = 1$ nên từ phương trình đã cho ta thấy tồn tại số nguyên $m$ thỏa mãn $x + y = 3m$; $x^2 + y^2 - xy = 7m$. Biến đổi tiếp ta được $x + y = 3m$; $xy = \dfrac{9m^2 - 7m}{3}$. Theo hệ thức Viète thì $x$ và $y$ là các nghiệm của phương trình
$$3X^2 - 9mX + (9m^2 - 7m) = 0.$$

Thế thì ta có $\Delta = -27m^2 + 84m$ và phương trình trên chỉ có nghiệm khi $\Delta = -27m^2 + 84m \ge 0$ hay $0 \le 9m \le 28$. Do $m$ là số nguyên nên $m \in \{0; 1; 2; 3\}$. Ta xét các trường hợp sau:

- Với $m = 0$ suy ra $x + y = 0$, khi đó ta được phương trình:
  $$x^2 - xy + y^2 = 0 \Leftrightarrow (x + y)^2 - 3xy = 0 \Leftrightarrow 3xy = 0 \Leftrightarrow x = y = 0.$$
- Với $m = 1$ suy ra $x + y = 3$, khi đó ta được phương trình:
  $$x^2 - xy + y^2 = 7 \Leftrightarrow (x + y)^2 - 3xy = 7 \Leftrightarrow 3xy = 2.$$
  Trường hợp này phương trình không có nghiệm nguyên.
- Với $m = 2$ suy ra $x + y = 6$, khi đó ta được phương trình:
  $$x^2 - xy + y^2 = 14 \Leftrightarrow (x + y)^2 - 3xy = 14 \Leftrightarrow 3xy = 22.$$
  Trường hợp này phương trình không có nghiệm nguyên.
- Với $m = 3$ suy ra $x + y = 9$, khi đó ta được phương trình:
  $$x^2 - xy + y^2 = 21 \Leftrightarrow (x + y)^2 - 3xy = 21 \Leftrightarrow 3xy = 60 \Leftrightarrow xy = 20.$$
  Từ đó ta có hệ:
  $$\begin{cases} x + y = 9 \\ xy = 20 \end{cases} \Rightarrow \left[ \begin{aligned} &x = 4;\ y = 5 \\ &x = 5;\ y = 4. \end{aligned} \right.$$

Vậy các nghiệm nguyên của phương trình là: $(x; y) \in \{(0; 0), (4; 5), (5; 4)\}$.

**Nhận xét.** Từ $x + y = 3m$; $x^2 + y^2 - xy = 7m$ ta có thể biến đổi theo một hướng khác là:
$$(x + y)^2 - (x^2 - xy + y^2) = (3m)^2 - 7m \quad \text{hay} \quad 3xy = 9m^2 - 7m.$$
Lại có $4xy \le (x + y)^2$ nên từ hệ thức trên ta được:
$$3 \cdot 9m^2 \ge 4(9m^2 - 7m).$$
Biến đổi bất đẳng thức trên ta cũng thu được $0 \le 9m \le 28$ và đến đây ta giải hoàn toàn tương tự như trình bày ở trên.

### Thí dụ 3

*Tìm các số nguyên dương $x, y$ sao cho $\sqrt{x + y}$ là số hữu tỷ và $\sqrt{x + y} - \sqrt{x} - \sqrt{y} + 2 = 0$.*

**Hướng dẫn giải.** Đây là một phương trình nghiệm nguyên dạng vô tỷ, lẽ dĩ nhiên là khi biến đổi phương trình ta thường sử dụng phép nâng lên lũy thừa để loại bớt dấu căn bậc hai. Để ý rằng khi viết phương trình thành $\sqrt{x + y} + 2 = \sqrt{x} + \sqrt{y}$ thì trong quá trình nâng lên lũy thừa sẽ xuất hiện các đại lượng $x + y$ và $xy$, điều này làm ta liên tưởng đến hệ thức Viète. Thực hiện bình phương hai vế của phương trình ta được:
$$x + y + 4 + 4\sqrt{x + y} = x + y + 2\sqrt{xy} \quad \text{hay} \quad 2\sqrt{x + y} + 2 = \sqrt{xy}.$$

Do $x, y \in \mathbb{Z}^+$ và $\sqrt{x + y} \in \mathbb{Q}$ nên $xy$ là số chính phương và $\sqrt{xy} \in \mathbb{N}$, hơn nữa $\sqrt{xy}$ là số chẵn.

Đặt $\sqrt{xy} = 2a,\ a \in \mathbb{N}^*$. Khi đó từ phương trình trên ta được $\sqrt{x + y} = a - 1$.

Từ đó suy ra $x + y = (a - 1)^2$; $xy = 4a^2$. Từ đó theo hệ thức Viète thì $x$ và $y$ là hai nghiệm của phương trình: $t^2 - (a - 1)^2 t + 4a^2 = 0$.

Thế thì ta lại có:
$$\Delta_t = (a - 1)^4 - 16a^2 = (a + 1)^2 (a^2 - 6a + 1).$$

Để phương trình đã cho có nghiệm nguyên dương ta sử dụng điều kiện $\Delta_t$ phải là số chính phương, ngoài ra từ $\sqrt{x + y} = a - 1$ thì ta được $a \ge 2$.

Đặt $a^2 - 6a + 1 = b^2$ với $b \in \mathbb{N}$, khi đó ta được:
$$(a - b - 3)(a + b - 3) = 8.$$

Như vậy $a - b - 3$; $a + b - 3$ cùng là ước của $8$. Để ý rằng $0 < a - b - 3 < a + b - 3$ và $a - b - 3$; $a + b - 3$ cùng là số chẵn nên ta thu được $a - b - 3 = 2$ và $a + b - 3 = 4$.

Từ đó tìm được $a = 6$ thỏa mãn, do đó ta có phương trình $t^2 - 25t + 144 = 0$ suy ra $t_1 = 9; t_2 = 16$ thỏa mãn.

Vậy các nghiệm nguyên $(x; y)$ của phương trình là: $(9; 16), (16; 9)$.

**Nhận xét.** Ngoài cách sử dụng hệ thức Viète như trên thì ta có thể biến đổi phương trình như sau:
$$\begin{aligned}
2\sqrt{x + y} = \sqrt{xy} - 2 &\Leftrightarrow 4(x + y) = xy - 4\sqrt{xy} + 4 \\
&\Leftrightarrow 4(x + y + 2\sqrt{xy}) = xy + 4\sqrt{xy} + 4 \\
&\Leftrightarrow 4(\sqrt{x} + \sqrt{y})^2 = (\sqrt{xy} + 2)^2 \\
&\Leftrightarrow 2(\sqrt{x} + \sqrt{y}) = \sqrt{xy} + 2 \\
&\Leftrightarrow (\sqrt{x} - 2)(\sqrt{y} - 2) = 2.
\end{aligned}$$

Chú ý rằng từ $\sqrt{xy}$ và $\sqrt{x} + \sqrt{y}$ là số tự nhiên khác $0$ ta suy ra được $\sqrt{x}$ và $\sqrt{y}$ là số tự nhiên khác $0$.

Thật vậy, đặt $m = \sqrt{x} + \sqrt{y}$ ($m \in \mathbb{N}^*$), suy ra $\sqrt{xy} = \sqrt{x}(m - \sqrt{x})$ hay ta được $\sqrt{xy} + x = m\sqrt{x}$. Dẫn đến $\sqrt{x} \in \mathbb{N}^*$, kết hợp với $\sqrt{x} + \sqrt{y} \in \mathbb{N}^*$ ta có $\sqrt{y} \in \mathbb{N}^*$.

Như vậy $\sqrt{x} - 2$ và $\sqrt{y} - 2$ là các ước của $2$. Đến đây ta tìm được kết quả như trên.

### Thí dụ 4

*Cho $a, b, c, d$ là các số thực thỏa mãn*
$$\frac{1 - a^2}{5a} = \frac{1 - b^2}{5b} = \frac{1 - c^2}{4c} = \frac{1 - d^2}{4d} = p$$
*với $p$ là số nguyên dương. Chứng minh rằng $A = (a - c)(b - c)(a + d)(b + d)$ là một số chính phương.*

**Hướng dẫn giải.** Từ giả thiết ta nhận thấy các số thực $a, b, c, d$ khác $0$. Biến đổi giả thiết của bài toán ta thu được:
$$a^2 + 5pa - 1 = 0;\ b^2 + 5pb - 1 = 0;\ c^2 + 4pc - 1 = 0;\ d^2 + 4pd - 1 = 0.$$

Ta thấy hai đẳng thức đầu có dạng giống nhau và hai đẳng thức sau có dạng giống nhau, các đẳng thức trên đều có dạng phương trình bậc hai.

Xét hai phương trình bậc hai ẩn $x$ là $x^2 + 5px - 1 = 0$ và $x^2 + 4px - 1 = 0$. Khi đó ta thấy $a, b$ là hai nghiệm của phương trình $x^2 + 5px - 1 = 0$ và $c, d$ là hai nghiệm của phương trình $x^2 + 4px - 1 = 0$. Lại biến đổi biểu thức $A$ ta được:
$$(a - c)(b - c)(a + d)(b + d) = \big[ab - (a + b)c + c^2\big]\big[ab + (a + b)d + d^2\big].$$

Từ kết quả biến đổi biểu thức $A$ ta thấy có sự xuất hiện tổng và tích các nghiệm của phương trình bậc hai, điều này làm ta liên tưởng đến việc sử dụng hệ thức Viète để xây dựng các hệ thức về nghiệm.

Như vậy theo hệ thức Viète ta được:
$$\begin{cases} a + b = -5p \\ ab = -1 \end{cases} \quad \text{và} \quad \begin{cases} c + d = -4p \\ cd = -1. \end{cases}$$

Thế vào biểu thức $A$ ở trên ta được:
$$\big[ab - (a + b)c + c^2\big]\big[ab + (a + b)d + d^2\big] = (c^2 + 5pc - 1)(d^2 - 5pd - 1).$$

Chú ý rằng:
$$(c^2 + 5pc - 1)(d^2 - 5pd - 1) = (c^2 + 4pc - 1 + pc)(d^2 + 4pd - 1 - 9pd).$$

Kết hợp với $c^2 + 4pc - 1 = d^2 + 4pd - 1 = 0$ ta được:
$$(a - c)(b - c)(a + d)(b + d) = -9p^2 cd = 9p^2 = (3p)^2.$$
Vậy $(a - c)(b - c)(a + d)(b + d)$ là một số chính phương.

**Nhận xét.** Với giả thiết $a, b, c, d$ là số thực nên ta không thể sử dụng các kiến thức số học liên quan để chứng minh $A$ là số chính phương. Như vậy với giả thiết và biểu thức $A$ đã cho thì việc sử dụng hệ thức Viète để giải quyết bài toán là phương án khá tự nhiên và gọn gàng.

### Thí dụ 5

*Tìm tất cả các số nguyên tố $p, q$ sao cho tồn tại số tự nhiên $m$ thỏa mãn hệ thức sau:*
$$\frac{pq}{p + q} = \frac{m^2 + 1}{m + 1}.$$

**Hướng dẫn giải.** Quan sát hệ thức $\dfrac{pq}{p + q} = \dfrac{m^2 + 1}{m + 1}$, hai đại lượng $pq$ và $p + q$ làm ta liên tưởng đến hệ thức Viète.

- **Trường hợp 1:** Nếu $p = q$, khi đó kết hợp với $\dfrac{pq}{p + q} = \dfrac{m^2 + 1}{m + 1}$ ta được:
  $$p = \frac{2(m^2 + 1)}{m + 1} = 2m - 2 + \frac{4}{m + 1}.$$
  Do $m \in \mathbb{N}$ và $p$ là số nguyên tố nên $4 \vdots (m + 1)$, do đó $m \in \{0; 1; 3\}$. Từ đó ta tìm được $p = q = 2$ và $p = q = 5$ thỏa mãn yêu cầu bài toán.

- **Trường hợp 2:** Nếu $p \ne q$ thì $(pq, p + q) = 1$. Khi đó gọi $r$ là một ước chung của $m^2 + 1$ và $m + 1$. Khi đó ta có:
  $$\big[(m + 1)(m - 1)\big] \vdots r \Rightarrow (m^2 - 1) \vdots r.$$
  Do đó $\big[(m^2 + 1) - (m^2 - 1)\big] \vdots r \Rightarrow 2 \vdots r$, suy ra $r = 1$ hoặc $r = 2$.
  - Với $r = 1$ suy ra $p + q = m + 1$; $pq = m^2 + 1$, khi đó $p$ và $q$ là hai nghiệm của phương trình:
    $$x^2 - (m + 1)x + m^2 + 1 = 0.$$
    Ta có: $\Delta = -3m^2 + 2m - 3 = -(m - 1)^2 - (2m^2 + 2) < 0$ nên phương trình trên vô nghiệm.
  - Với $r = 2$ suy ra $2pq = m^2 + 1$; $2(p + q) = m + 1$, khi đó $p$ và $q$ là hai nghiệm của phương trình:
    $$2x^2 - (m + 1)x + m^2 + 1 = 0.$$
    Ta có: $\Delta = -7m^2 + 2m - 7 = -(m - 1)^2 - (6m^2 + 6) < 0$ nên phương trình vô nghiệm.

Vậy bộ các số nguyên tố cần tìm là: $(p; q) \in \{(2; 2); (5; 5)\}$.

**Nhận xét.**
- Có thể nói đây là một bài toán số học khó, tuy nhiên hai đại lượng $pq$ và $p + q$ làm ta liên tưởng đến hệ thức Viète, do đó để tìm được các số nguyên tố $p$ và $q$ là cần làm xuất hiện phương trình bậc hai. Điều may mắn ở đây là các phương trình bậc hai lập được đều vô nghiệm.
- Ta viết lại hệ thức trên thành $(p + q)m^2 - pqm + p + q - pq = 0$, khi đó nếu thay $m = x$ thì ta viết lại được $(p + q)x^2 - pqx + p + q - pq = 0$. Từ đó ta phát biểu được bài toán: *Tìm các số nguyên tố $p$ và $q$ để phương trình sau có nghiệm nguyên dương: $(p + q)x^2 - pqx + p + q - pq = 0$.*

### Thí dụ 6

*Tìm số nguyên tố $p$ để $p^2 - p + 1$ là lập phương của một số nguyên tố khác.*

**Hướng dẫn giải.** Giả sử tồn tại số nguyên tố $q$ thỏa mãn yêu cầu bài toán, khi đó ta có $p^2 - p + 1 = q^3$ hay $p^2 - p + 1 - q^3 = 0$. Có thể xem hệ thức là phương trình bậc hai ẩn $p$ và tham số $q$. Khi đó để phương trình có nghiệm nguyên dương thì ta cần có $\Delta = 1 + 4(q^3 - 1) = 4q^3 - 3$ là số chính phương. Ngoài ra theo hệ thức Viète ta có hai nghiệm $p_1; p_2$ thỏa mãn $p_1 + p_2 = 1$ và $p_1 \cdot p_2 = 1 - q^3$. Nhận thấy rằng các phân tích, suy luận như trên chưa đem lại hiệu quả cho việc tìm lời giải, do đó ta cần biến đổi đẳng thức trên về một dạng khác. Ta có thể viết lại đẳng thức trên thành:
$$p(p - 1) = (q - 1)(q^2 + q + 1).$$

Từ đó suy ra: $(q - 1)(q^2 + q + 1) \vdots p$. Do $p$ là số nguyên tố nên ta suy ra được $q - 1 \vdots p$ hoặc $q^2 + q + 1 \vdots p$.

Nếu $q - 1 \vdots p$ thì do $q$ là số nguyên tố nên $q - 1 \ge p$ hay $q > p$. Điều này dẫn đến:
$$p^2 - p + 1 = q^3 > p^3 \quad \text{hay} \quad p(p - 1) > (p - 1)(p^2 + p + 1)$$
và do vậy ta thu được $p > p^2 + p + 1$, điều này vô lí do $p$ là số nguyên tố.

Như vậy ta phải có $q^2 + q + 1 \vdots p$, tức là tồn tại số nguyên dương $k$ thỏa mãn $q^2 + q + 1 = kp$. Khi đó từ $p(p - 1) = (q - 1)(q^2 + q + 1)$ ta được:
$$p - 1 = k(q - 1).$$

Kết hợp với $q^2 + q + 1 = kp$ ta được:
$$q^2 + (1 - k^2)q + (k^2 - k + 1) = 0.$$

Có thể xem $q^2 + (1 - k^2)q + (k^2 - k + 1) = 0$ là phương trình bậc hai có ẩn $q$ và tham số $k$. Do phương trình có nghiệm nguyên tố nên $\Delta_q = (k^2 - 1)^2 - 4(k^2 - k + 1)$ phải là số chính phương.

Nếu $q$ là số nguyên tố thỏa mãn yêu cầu bài toán thì $q$ là một nghiệm của phương trình trên, như vậy theo hệ thức Viète thì phương trình còn có một nghiệm nữa là $q_1$ thỏa mãn $q + q_1 = k^2 - 1$ và $q \cdot q_1 = k^2 - k + 1$. Từ các hệ thức trên ta suy ra được $q_1$ là số nguyên dương.

Ta có số nguyên tố $q \ge 2$ và như vậy nếu $q_1 \ge 2$ thì dễ thấy $q \cdot q_1 \ge q + q_1$ hay ta có $k^2 - k + 1 \ge k^2 - 1$ nên $k \le 2$. Thử trực tiếp $k = 1$ hoặc $k = 2$ ta đều có $\Delta_q$ không phải là số chính phương. Từ đó dẫn đến $q_1 = 1$.

Thay $q_1 = 1$ vào phương trình trên ta được $1^2 + (1 - k^2) \cdot 1 + (k^2 - k + 1) = 0$, giải phương trình ẩn $k$ ta được $k = 3$ là số nguyên dương thỏa mãn.

Thay trực tiếp $k = 3$ và $q_1 = 1$ vào $q \cdot q_1 = k^2 - k + 1$ ta được $q = 7$. Lại thay $q = 7$ và $k = 3$ vào $p - 1 = k(q - 1)$ ta được $p = 19$ thỏa mãn bài toán.

Vậy số nguyên tố cần tìm là $p = 19$.

**Nhận xét.** Để tìm số nguyên dương $k$ thỏa mãn $\Delta_q = (k^2 - 1)^2 - 4(k^2 - k + 1)$ là số chính phương ta có thể chặn $\Delta_q$ giữa hai số chính phương.

Dễ thấy $k^2 - k + 1 > 0$ nên $\Delta_q < (k^2 - 1)^2$. Mặt khác ta có:
$$\Delta_q = (k^2 - 1)^2 - 4(k^2 - 1) + 4 + 4k - 12 = (k^2 - 3)^2 + 4(k - 3).$$

Nếu $k > 3$ thì ta có $\Delta_q > (k^2 - 3)^2$ và như vậy $(k^2 - 3)^2 < \Delta_q < (k^2 - 1)^2$. Do đó $\Delta_q = (k^2 - 2)^2$ hay $(k^2 - 1)^2 - 4(k^2 - k + 1) = (k^2 - 2)^2$ nên $2k^2 - 4k + 7 = 0$, phương trình không có nghiệm nguyên dương.

Từ đó ta có $k \in \{1; 2; 3\}$ và thử trực tiếp ta thấy với $k = 3$ thì $\Delta_q$ là số chính phương.

### Thí dụ 7

*(Trích đề thi tuyển sinh lớp 10 chuyên Toán ĐHSP Hà Nội 2006 – 2007). Tìm các chữ số $a, b, c, d, e$ thỏa mãn điều kiện*
$$\overline{ab} + \overline{cde} = \sqrt{\overline{abcde} }.$$

**Hướng dẫn giải.** Đặt $x = \overline{ab}$ và $y = \overline{cde}$ với $x, y \in \mathbb{N}^*$ và $10 \le x \le 99$; $100 \le y \le 999$.

Theo bài ra ta có $x + y = \sqrt{1000x + y}$ hay ta được $(x + y)^2 = 1000x + y$. Với cách biến đổi khác ta được $(x + y)^2 - 1000(x + y) + 999y = 0$. Phương trình có dạng bậc hai nên để gọn gàng hơn ta thực hiện phép đặt $t = x + y$ với $t \in \mathbb{N}^*$ và $110 \le t \le 1098$.

Từ đó ta được $t^2 - 1000t + 999y = 0$ và phương trình bậc hai ẩn $t$ có nghiệm khi $\Delta_t' = 250000 - 999y \ge 0$, do đó suy ra $y \le 250$.

Khi đó theo hệ thức Viète thì phương trình có hai nghiệm $t_1$ và $t_2$ thỏa mãn:
$$t_1 + t_2 = 1000;\quad t_1 t_2 = 999y.$$

Từ các hệ thức trên ta suy ra được $t_1 > 0;\ t_2 > 0$ và nếu $t_1 \in \mathbb{N}^*$ thì $t_2 \in \mathbb{N}^*$. Như vậy từ $t_1 t_2 = 999y$ ta được $t_1 t_2 \vdots 3$, đồng thời lại có $t_1 + t_2$ chia $3$ dư $1$ nên trong hai số tự nhiên $t_1$ và $t_2$ thì có một số chia hết cho $3$ và số còn lại không chia hết cho $3$.

Giả sử $t_1$ chia hết cho $3$ và $t_2$ không chia hết cho $3$. Để ý rằng $999 = 27 \cdot 37$ và $(27, 37) = 1$ nên ta được $t_1$ chia hết cho $27$ và $t_2$ không chia hết cho $3$.

Do $37$ là số nguyên tố nên nếu $t_1 \vdots 37$ thì ta có $t_1 \vdots 999$, do đó $t_1 = 999;\ t_2 = 1$. Khi đó thay vào hệ thức Viète trên ta được $y = 1$, điều này vô lí. Do đó $t_1$ chia hết cho $27$ và $t_1$ không chia hết cho $37$ hay $t_2$ chia hết cho $37$.

Khi đó tồn tại các số $m, n \in \mathbb{N}^*$ thỏa mãn $t_1 = 27m;\ t_2 = 37n$. Kết hợp với hệ thức Viète trên ta được $27m + 37n = 1000$ hay $n = 999 - 27m - 36n + 1$ nên $n$ chia $9$ có số dư là $1$. Khi đó ta đặt $n = 9k + 1$ với $k$ là số nguyên dương. Đến đây ta suy ra được:
$$27m + 37(9k + 1) = 1000 \quad \text{hay} \quad 333k = 1000 - 27m - 37 \le 853.$$

Từ đó dẫn đến $k \le 2$. Với $k = 1$ thì $n = 10$ nhưng $m \notin \mathbb{Z}$. Do đó $k = 2$, suy ra $n = 19;\ 27m = 297$ nên $37n = 703$.

Vậy ta được $t_1 = 297;\ t_2 = 703$ và do đó ta có $y = 209$.
- Nếu $x + y = 297$ thì ta được $x = 88$ (thỏa mãn).
- Nếu $x + y = 703$ thì ta được $x = 494$, trường hợp này loại.

Vậy các chữ số cần tìm là: $a = b = 8;\ c = 2;\ d = 0;\ e = 9$.

**Nhận xét.** Ta có một hướng khác để giải phương trình $(x + y)^2 = 1000x + y$. Từ phương trình trên ta có $(x + y)^2 - (x + y) = 999x$ hay $(x + y)(x + y - 1) = 999x$.

Chú ý là $(x + y)^2 \le 99999$ nên ta được: $x + y \le 316$.

Để ý tiếp ta lại thấy $(x + y, x + y - 1) = 1$ và $(27, 37) = 1$, nên kết hợp với kết quả trên ta được $x + y \vdots 27$ và $x + y - 1 \vdots 37$ hoặc $x + y \vdots 37$ và $x + y - 1 \vdots 27$. Đến đây ta đi xét hai trường hợp.

- **Trường hợp 1:** Với $x + y \vdots 27$ và $x + y - 1 \vdots 37$, khi đó tồn tại hai số nguyên dương $m, n$ thỏa mãn $x + y = 27m$ và $x + y - 1 = 37n$. Từ đó suy ra $27m = 37n + 1$, giải phương trình nghiệm nguyên này ta được:
  $$m = 37k + 11;\ n = 27k + 8 \quad \text{với } k \in \mathbb{N}.$$
  Cũng từ $(x + y)(x + y - 1) = 999x$ ta được $27m \cdot 37n = 999x$ nên $mn = x$. Từ đó suy ra $(37k + 11)(27k + 8) = x$. Chú ý rằng $x$ là số nguyên dương có hai chữ số nên từ đẳng thức trên ta suy ra được $k = 0$ và do đó $x = 88$.
- **Trường hợp 2:** Với $x + y \vdots 37$ và $x + y - 1 \vdots 27$, khi đó tồn tại hai số nguyên dương $m, n$ thỏa mãn $x + y = 37m$ và $x + y - 1 = 27n$. Từ đó suy ra $37m = 27n + 1$, giải phương trình nghiệm nguyên này ta được:
  $$m = 27k - 8;\ n = 37k - 11 \quad \text{với } k \in \mathbb{N}^*.$$
  Cũng từ $(x + y)(x + y - 1) = 999x$ ta được $27m \cdot 37n = 999x$ hay $mn = x$. Từ đó suy ra $(37k - 11)(27k - 8) = x$. Trường hợp này không tìm được $x$ thỏa mãn.

---

### Bài tập luyện tập

**Bài 1.** Với mỗi số nguyên $a$, gọi $x_1, x_2$ là các nghiệm của phương trình $x^2 + 2ax - 1 = 0$. Chứng minh $(x_1^{2n} - x_2^{2n})(x_1^{4n} - x_2^{4n})$ chia hết cho $48$ với mọi số tự nhiên $n$.
*(Trích đề thi chọn HSG lớp 9 tỉnh Bắc Ninh, năm học 2022 – 2023)*

**Bài 2.** Tìm tất cả các số nguyên dương $N$ sao cho $N$ có thể biểu diễn một cách duy nhất ở dạng $\dfrac{x^2 y + 1}{xy + 1}$ với $x, y$ là hai số nguyên dương.
*(Trích đề thi TS lớp 10 THPT chuyên ĐHSP Hà Nội, năm học 2021 – 2022)*

**Bài 3.** Tìm tất cả bộ ba số nguyên tố $p, q, r$ thỏa mãn đồng thời các điều kiện:
$$pq = r + 1 \quad \text{và} \quad 2(p^2 + q^2) = r^2 + 1.$$
*(Trích đề thi TS lớp 10 THPT chuyên tỉnh Quảng Nam, năm học 2021 – 2022)*

**Bài 4.** Tìm các số nguyên tố $p$ thỏa mãn $p^3 - 4p + 9$ là số chính phương.
*(Trích đề thi chọn HSG lớp 9 tỉnh Bắc Ninh, năm học 2018 – 2019)*

**Bài 5.** Cho $\overline{abc}$ là số nguyên tố. Chứng minh rằng phương trình $ax^2 + bx + c = 0$ không có nghiệm hữu tỉ.

**Bài 6.** Giả sử phương trình $2x^2 + 2ax + 1 - b = 0$ có $2$ nghiệm nguyên (với $a, b$ là tham số). Chứng minh rằng $a^2 - b^2 + 2$ là số nguyên và không chia hết cho $3$.
*(Trích đề thi TS lớp 10 PTNK TP. Hồ Chí Minh, năm học 2015 – 2016)*

**Bài 7.** Cho $a, b, c$ là ba số nguyên dương sao cho mỗi số trong ba số đó đều biểu diễn được dưới dạng lũy thừa của $2$ với số mũ tự nhiên. Biết rằng phương trình bậc hai $ax^2 - bx + c = 0\ (1)$ có cả hai nghiệm đều là số nguyên. Chứng minh rằng hai nghiệm của phương trình $(1)$ bằng nhau.
*(Trích đề thi TS lớp 10 THPT chuyên ĐHSP Hà Nội, năm học 2021 – 2022)*

**Bài 8.** Cho $p$ là một số nguyên dương. Giả sử phương trình $x^2 + px + 1 = 0$ có hai nghiệm là $a_1; a_2$ và phương trình $x^2 + qx + 1 = 0$ có hai nghiệm $b_1; b_2$. Chứng minh rằng
$$(a_1 - b_1)(a_2 - b_1)(a_1 + b_2)(a_2 + b_2)$$
là hiệu của hai số chính phương.

**Bài 9.** Giả sử bốn số thực $a, b, c, d$ đôi một khác nhau và thỏa mãn hệ điều kiện:
$$\begin{cases} a^2 - 2ac - 5d = b^2 - 2bc - 5d = 0 \\ c^2 - 2ca - 5b = d^2 - 2bd - 5b = 0 \end{cases}$$
Chứng minh rằng $A = a + b + c + d$ là một hợp số.

**Bài 10.** Cho phương trình
$$4x^2 + (a + b)x + 2(a - b) + 16 = 0$$
với $x$ là ẩn số và $a; b$ là các số nguyên. Giả sử phương trình có các nghiệm đều là số nguyên. Chứng minh rằng $\dfrac{a^2 + b^2}{2}$ là hợp số.

**Bài 12.** Tìm nghiệm nguyên của phương trình sau:
$$x^3 + x^2 y + xy^2 + y^3 = 8(x^2 + xy + y^2 + 1).$$

**Bài 13.** Tìm các số nguyên dương $x, y$ sao cho
$$\frac{4x^2 - 2xy + y^2}{2x + y} = \frac{3}{7}.$$

**Bài 14.** Tìm các số nguyên tố $p; q$ để phương trình sau có nghiệm nguyên dương:
$$(p + q)x^2 - pqx + p + q - pq = 0.$$

**Bài 15.** Cho các số tự nhiên $x, p, q$ thỏa mãn $x^2 + px + q = 0$. Chứng minh rằng $p^2 + (q - 1)^2$ là hợp số.

**Bài 16.** Giải phương trình nghiệm nguyên:
$$x^3 y + xy^2 + 2x^2 y^2 - 4x - 4y + 4 = 0.$$
