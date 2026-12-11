---
layout: thtt_article
title: "Giải bài kì trước (T1/565 – T12/565, L1/565 – L2/565)"
slug: "07-giai-bai-ki-truoc-565"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 569
month: 11
year: 2024
magazine_pages: "20–28"
lang: vi
permalink: /thtt/569/07-giai-bai-ki-truoc-565/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/565
**Đề bài.** Tìm số tự nhiên có ba chữ số $\overline{abc}$ sao cho $c^2 = \overline{ab}$ và $\overline{ab} \cdot c = \overline{bc}$.

**Lời giải.** Từ $c^2 = \overline{ab} > 9$ suy ra $c > 3$. Mặt khác $125 > \overline{bc} = \overline{ab} \cdot c = c^3$, nên $c < 5$. Do đó $c = 4$.
Khi đó $\overline{ab} = c^2 = 16$, suy ra $\overline{abc} = 164$. Kiểm tra lại: $\overline{ab} \cdot c = 16 \cdot 4 = 64 = \overline{bc}$ (đúng).
Vậy số cần tìm là $164$.

*Nhận xét (Nguyễn Việt Hải):* Đánh giá $c^3 < 125$ giúp rút gọn việc thử giá trị $c$. Nhiều học sinh ở Nghệ An, Quảng Ngãi, TP. HCM và Cộng hòa Áo đã gửi lời giải chính xác.

---

### Bài T2/565
**Đề bài.** Cho hai số thực $a, b$ thỏa mãn $a^3 + b^3 = 3191$ và $(a + b)(a + 1)(b + 1) = 2023$. Tính tổng $S = a + b$.

**Lời giải.** Đặt $P = ab$. Khi đó $a^3 + b^3 = S^3 - 3SP = 3191$ $(1)$, và
$$(a + b)(a + 1)(b + 1) = S(P + S + 1) = S^2 + SP + S = 2023 \Rightarrow 3S^2 + 3SP + 3S + 1 = 6070 \quad (2).$$
Cộng $(1)$ và $(2)$ theo vế:
$$S^3 + 3S^2 + 3S + 1 = 9261 \Leftrightarrow (S + 1)^3 = 21^3 \Leftrightarrow S + 1 = 21 \Leftrightarrow S = 20.$$

*Nhận xét (Phạm Thị Bạch Ngọc):* Đông đảo bạn đọc từ Vĩnh Phúc, Nghệ An, Quảng Ngãi, Hà Nội và Áo đã gửi lời giải gọn và đúng.

---

### Bài T3/565
**Đề bài.** Tìm các nghiệm tự nhiên $(x; y)$ của phương trình
$$x^2(x^3 + 2xy^3 + 68x - 4y) = 8y^4 + 272y + 1817.$$

**Lời giải.** Biến đổi tương đương thành dạng tích:
$$(x^5 - 4x^2y) + (2x^3y^3 - 8y^4) + (68x^3 - 272y) = 1817 \Leftrightarrow (x^3 - 4y)(x^2 + 2y^3 + 68) = 1817 \quad (1).$$
Phân tích $1817 = 23 \cdot 79 = 1 \cdot 1817$. Nếu $x$ chẵn thì vế trái chẵn (vô lí), nên $x$ lẻ. Vì $x^2 + 2y^3 + 68 > 68$, chỉ có hai khả năng:
- **TH1:** $\begin{cases} x^2 + 2y^3 + 68 = 79 \\ x^3 - 4y = 23. \end{cases}$ Từ phương trình đầu, $2y^3 = 11 - x^2 \le 11 \Rightarrow y \in \{0; 1\}$. Với $y = 0$ thì $x^3 = 23$ (loại); với $y = 1$ thì $x^3 = 27 \Rightarrow x = 3$, thỏa mãn cả hệ.
- **TH2:** $\begin{cases} x^2 + 2y^3 + 68 = 1817 \\ x^3 - 4y = 1. \end{cases}$ Nếu $x \ge 5$ thì $4y = x^3 - 1 \ge 124 \Rightarrow y > 30 \Rightarrow x^2 + 2y^3 + 68 > 1817$ (loại). Với $x$ lẻ nhỏ hơn $5$, ta thử $x = 1 \Rightarrow y = 0$ (không thỏa) và $x = 3 \Rightarrow 4y = 26$ (loại).

Vậy nghiệm tự nhiên duy nhất là $(x; y) = (3; 1)$.

*Nhận xét (Nguyễn Anh Dũng):* Ngoài cách phân tích thành tích, có thể chặn $y \in \{0, 1, \ldots, 9\}$ từ $x^2 + 2y^3 + 68 \le 1817$ rồi thử trực tiếp. Nhiều học sinh ở Nghệ An, Lâm Đồng, Hà Nội có lời giải tốt.

---

### Bài T4/565
**Đề bài.** Cho $\triangle ABC$ vuông tại $A$ với $AC = 2AB$, đường cao $AH$. Lấy $D \in BC$ sao cho $BD = BA$. Tính tỉ số $\dfrac{DH}{AH}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/565">
  <figcaption>Hình vẽ Bài T4/565</figcaption>
</figure>

**Lời giải.** Đặt $AB = a \Rightarrow AC = 2a$. Theo định lí Pythagoras, $BC = \sqrt{a^2 + 4a^2} = a\sqrt{5}$.
Áp dụng hệ thức lượng trong tam giác vuông $ABC$:
$$AH = \frac{AB \cdot AC}{BC} = \frac{2a\sqrt{5}}{5}, \qquad BH = \frac{AB^2}{BC} = \frac{a\sqrt{5}}{5}.$$
Suy ra $DH = BD - BH = a - \dfrac{a\sqrt{5}}{5} = \dfrac{a(5 - \sqrt{5})}{5}$. Do đó:
$$\frac{DH}{AH} = \frac{5 - \sqrt{5}}{2\sqrt{5}} = \frac{\sqrt{5} - 1}{2}.$$

*Nhận xét (Nguyễn Thanh Hồng):* Nhiều bạn học sinh ở Lâm Đồng, Kiên Giang, Nghệ An, Hải Phòng, Phú Thọ gửi lời giải ngắn gọn và chính xác.

---

### Bài T5/565
**Đề bài.** Cho các số thực dương $a, b, c$ thỏa mãn $abc = 2$. Tìm GTNN của biểu thức
$$P = \frac{a^5}{\sqrt{b + c}} + \frac{b^5}{\sqrt{c + a}} + \frac{c^5}{\sqrt{a + b}}.$$

**Lời giải.** Theo bất đẳng thức Cauchy–Schwarz:
$$P = \frac{a^6}{a\sqrt{b + c}} + \frac{b^6}{b\sqrt{c + a}} + \frac{c^6}{c\sqrt{a + b}} \ge \frac{(a^3 + b^3 + c^3)^2}{a\sqrt{b + c} + b\sqrt{c + a} + c\sqrt{a + b}} \quad (1).$$

*Cách 1 (Tác giả đề bài).* Dùng $a^3 + b^3 \ge ab(a + b)$ và AM–GM với $abc = 2$:
$$a^3 + b^3 + 2c^3 \ge ab(a + b) + 2c^3 \ge 2\sqrt{ab(a + b) \cdot 2c^3} = 4c\sqrt{a + b}.$$
Thiết lập hai bất đẳng thức tương tự rồi cộng lại và chia cho $4$, thu được:
$$a^3 + b^3 + c^3 \ge a\sqrt{b + c} + b\sqrt{c + a} + c\sqrt{a + b} \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $P \ge a^3 + b^3 + c^3 \ge 3abc = 6$.

*Cách 2 (Nguyễn Chánh Thiện).* Theo bất đẳng thức Chebyshev, $3(a^3 + b^3 + c^3) \ge (a + b + c)(a^2 + b^2 + c^2)$ $(3)$.
Kết hợp $(1)$, $(3)$ và Bunyakovsky:
$$a\sqrt{b + c} + b\sqrt{c + a} + c\sqrt{a + b} \le \sqrt{(a^2 + b^2 + c^2) \cdot 2(a + b + c)} \le \sqrt{6(a^3 + b^3 + c^3)},$$
nên $P \ge \dfrac{1}{\sqrt{6}}(a^3 + b^3 + c^3)^{3/2} \ge \dfrac{1}{\sqrt{6}}(3abc)^{3/2} = 6$.

Đẳng thức xảy ra khi $a = b = c = \sqrt[3]{2}$. Vậy $\min P = 6$.

*Nhận xét (Như Hoàng):* Nhiều bạn học sinh ở Sóc Trăng, Hà Nội, TP. HCM, Hưng Yên, Nghệ An đã giải đúng bằng các bất đẳng thức cổ điển.

---

### Bài T6/565
**Đề bài.** Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Tìm GTNN của
$$P = 6\left[\frac{1}{a^2(b + c)} + \frac{1}{b^2(c + a)} + \frac{1}{c^2(a + b)}\right] - 5(a^2 + b^2 + c^2).$$

**Lời giải.** *(Dựa trên bài giải của Huỳnh Trần Gia Huy, THPT chuyên Lương Văn Chánh, Phú Yên).*
Theo AM–GM: $\dfrac{1}{a^2(b + c)} + \dfrac{b + c}{4} \ge \dfrac{1}{a}$, tương tự cho $b, c$. Cộng lại được:
$$\sum_{\text{cyc}} \frac{1}{a^2(b + c)} + \frac{a + b + c}{2} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$
Do $a + b + c = 3$, suy ra $P \ge 6\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) - 5(a^2 + b^2 + c^2) - 9 =: F(a, b, c)$.
Không mất tổng quát giả sử $a \ge b \ge c$, suy ra $a \ge 1$ và $b + c \le 2$. Khi đó:
$$F(a, b, c) - F\left(a, \frac{b + c}{2}, \frac{b + c}{2}\right) = (b - c)^2\left[\frac{6}{bc(b + c)} - \frac{5}{2}\right] \ge 0$$
vì $bc(b + c) \le 2bc \le \dfrac{1}{2}(b + c)^2 \le 2$.
Lại có:
$$F\left(a, \frac{3 - a}{2}, \frac{3 - a}{2}\right) = \frac{3(a - 1)^2\left[5\left(a - \frac{3}{2}\right)^2 + \frac{3}{4}\right]}{2a(3 - a)} - 6 \ge -6.$$
Vậy $\min P = -6$, đạt tại $a = b = c = 1$. *(Nhận xét: Hoàng Ngọc Minh).*

---

### Bài T7/565
**Đề bài.** Giải hệ phương trình
$$\begin{cases}
x^4 - y^4 = \dfrac{1562x - 1563y}{4xy} \\
x^4 + 14x^2y^2 + y^4 = \dfrac{1563x + 1562y}{x^2 + y^2}.
\end{cases}$$

**Lời giải.** *(Nguyễn Gia Văn, THCS & THPT Lê Thánh Tông, TP. HCM).*
Điều kiện $xy \neq 0$, $x \neq \pm y$. Viết lại hệ (nhân hai vế PT đầu với $\dfrac{4xy}{x^2+y^2}$):
$$\begin{cases}
4xy(x^2 - y^2) - \dfrac{1562x - 1563y}{x^2 + y^2} = 0 & (1) \\
x^4 + 14x^2y^2 + y^4 - \dfrac{1563x + 1562y}{x^2 + y^2} = 0 & (2).
\end{cases}$$
Lấy $x \cdot (1) + y \cdot (2)$ và $x \cdot (2) - y \cdot (1)$ rồi rút gọn mẫu $x^2 + y^2$:
$$\begin{cases}
y^5 + 5x^4y + 10x^2y^3 - 1562 = 0 & (3) \\
x^5 + 10x^3y^2 + 5xy^4 - 1563 = 0 & (4).
\end{cases}$$
Cộng và trừ $(3)$ với $(4)$:
$$\begin{cases}
(x + y)^5 = 3125 \\
(y - x)^5 = -1
\end{cases} \Leftrightarrow \begin{cases}
x + y = 5 \\
y - x = -1
\end{cases} \Leftrightarrow \begin{cases}
x = 3 \\
y = 2.
\end{cases}$$
Thử lại thấy $(x; y) = (3; 2)$ thỏa mãn. Vậy hệ có nghiệm duy nhất $(3; 2)$. *(Nhận xét: Trần Hữu Nam).*

---

### Bài T8/565
**Đề bài.** Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ vuông tại $A$. Gọi $S$ là trung điểm $AA'$. Chứng minh
$$(SBC) \perp (SB'C') \Leftrightarrow \frac{1}{AB^2} + \frac{1}{AC^2} = \frac{4}{AA'^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ lăng trụ đứng ABC.A'B'C' của Bài T8/565">
  <figcaption>Hình vẽ Bài T8/565</figcaption>
</figure>

**Lời giải.** Hạ đường cao $AD$ của $\triangle ABC$ và $A'D'$ của $\triangle A'B'C'$. Khi đó $DD' \parallel AA'$, $DD' = AA'$, $A'D' = AD$, $SD' = SD$.
Vì $BC \perp AD$ và $BC \perp AA'$ nên $BC \perp (ADD'A') \Rightarrow SD \perp BC$; tương tự $SD' \perp B'C'$.
Giao tuyến $\Delta$ của $(SBC)$ và $(SB'C')$ đi qua $S$ và song song với $BC, B'C'$, do đó $\Delta \perp SD$ và $\Delta \perp SD'$. Suy ra góc giữa $(SBC)$ và $(SB'C')$ chính là góc giữa $SD$ và $SD'$.
Vậy:
$$\begin{aligned}
(SBC) \perp (SB'C') &\Leftrightarrow SD \perp SD' \Leftrightarrow SD^2 + SD'^2 = DD'^2 \Leftrightarrow 2SD^2 = AA'^2 \\
&\Leftrightarrow 2\left(\frac{1}{4}AA'^2 + AD^2\right) = AA'^2 \Leftrightarrow 4AD^2 = AA'^2 \\
&\Leftrightarrow \frac{1}{AD^2} = \frac{4}{AA'^2} \Leftrightarrow \frac{1}{AB^2} + \frac{1}{AC^2} = \frac{4}{AA'^2}.
\end{aligned}$$
*(Nhận xét: Hồ Quang Vinh).*

---

### Bài T9/565
**Đề bài.** Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh
$$a^2b^2c^2 \ge \frac{(a + b - c)(b + c - a)(c + a - b)(a + b)(b + c)(c + a)}{8}.$$

**Lời giải.**

*Cách 1.* Dùng bổ đề $(x + y)(y + z)(z + x) \ge \dfrac{8}{9}(x + y + z)(xy + yz + zx)$ với $x, y, z > 0$ (tương đương $(x + y + z)(xy + yz + zx) \ge 9xyz$, đúng theo AM–GM).
Đặt $x = a + b - c$, $y = b + c - a$, $z = c + a - b$ ($x, y, z > 0$), ta viết lại bất đẳng thức cần chứng minh thành:
$$(x + y)^2(y + z)^2(z + x)^2 \ge xyz(x + y + 2z)(y + z + 2x)(z + x + 2y) \quad (1).$$
Theo AM–GM và bổ đề kết hợp $(xy + yz + zx)^2 \ge 3xyz(x + y + z)$:
$$\text{VP}(1) \le xyz \cdot \left(\frac{4(x + y + z)}{3}\right)^3 = \frac{64}{27}xyz(x + y + z)^3 \le \frac{64}{81}(x + y + z)^2(xy + yz + zx)^2 \le \text{VT}(1).$$

*Cách 2.* Từ công thức Heron $S = \sqrt{p(p - a)(p - b)(p - c)} = \dfrac{abc}{4R}$ suy ra $a^2b^2c^2 = R^2(a + b + c)(a + b - c)(b + c - a)(c + a - b)$. Cần chứng minh $8R^2(a + b + c) \ge (a + b)(b + c)(c + a)$.
Thật vậy, theo $9R^2 \ge a^2 + b^2 + c^2 \ge \dfrac{1}{3}(a + b + c)^2$ và AM–GM:
$$8R^2(a + b + c) \ge \frac{8}{27}(a + b + c)^3 \ge (a + b)(b + c)(c + a).$$

*Cách 3.* Vì $(a - b)^2[(a + b)^2 - c^2] \ge 0$, viết $(a - b)^2 = (a + b)^2 - 4ab$ ta được:
$$4abc^2 \ge (a + b)^2[c^2 - (a - b)^2] = (a + b)^2(c - a + b)(c + a - b).$$
Nhân ba bất đẳng thức tương tự rồi khai căn hai vế ta có đpcm. Dấu bằng xảy ra khi $a = b = c$. *(Nhận xét: Nguyễn Tiến Lâm).*

---

### Bài T10/565
**Đề bài.** Tìm tất cả các số nguyên tố $p$ sao cho $p \mid (1^{p-1} + 2^{p-1} + \dots + 2012^{p-1})$.

**Lời giải.** *(Dựa trên bài giải của Huỳnh Trần Gia Huy).*
Theo định lý Fermat bé, $k^{p-1} \equiv 1 \pmod{p}$ nếu $p \nmid k$ và $\equiv 0 \pmod{p}$ nếu $p \mid k$. Số các số $k \le 2012$ không chia hết cho $p$ là $2012 - \left\lfloor\dfrac{2012}{p}\right\rfloor$, nên điều kiện tương đương với:
$$\left\lfloor\frac{2012}{p}\right\rfloor \equiv 2012 \pmod{p} \quad (1).$$
Viết $2012 = kp + r$ ($0 \le r < p$), khi đó $\left\lfloor\dfrac{2012}{p}\right\rfloor = k$, nên $(1) \Leftrightarrow r \equiv k \pmod{p}$ $(2)$.
- Nếu $p > 2012$: $k = 0$, $r = 2012 \not\equiv 0 \pmod{p}$ (loại).
- Nếu $p < 2012$ và $k < p$: từ $(2)$ suy ra $k = r$, nên $2012 = r(p + 1) \le (p - 1)(p + 1) = p^2 - 1 \Rightarrow p > 45$. Do $p + 1 \mid 2012 = 2^2 \cdot 503$, chỉ có $p + 1 = 1006$ ($p = 1005$ hợp số) hoặc $p + 1 = 2012 \Rightarrow p = 2011$ (nguyên tố, thỏa mãn).
- Nếu $k \ge p$: $2012 \ge kp \ge p^2 \Rightarrow p \le 44$. Thử trực tiếp các số nguyên tố $p \le 43$ vào $(1)$ thu được $p \in \{2, 5, 29\}$.

Vậy $p \in \{2, 5, 29, 2011\}$. *(Nhận xét: Đặng Hùng Thắng).*

---

### Bài T11/565
**Đề bài.** Có tồn tại đa thức hệ số thực $P(x)$ bậc $2024$ có $2024$ nghiệm thực phân biệt thỏa mãn $P^3(a) + P^3(b) + P^3(c) \ge 3P(a)P(b)P(c)$ với mọi $a, b, c \in \mathbb{R}$ có $a + b + c = 0$ hay không?

**Lời giải.** *(Nguyễn Trí Hậu, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam).*
Câu trả lời là **có**. Chọn $2024$ số phân biệt $x_1, x_2, \ldots, x_{2024} \in (2, 3)$ và đặt
$$P(x) = (x - x_1)(x - x_2)\ldots(x - x_{2024}).$$
Với $a + b + c = 0$, giả sử $a = \min\{a, b, c\} \le 0$. Khi đó mỗi thừa số $a - x_i < -2$, nên $P(a) = \prod_{i=1}^{2024}(a - x_i) > 2^{2024}$.
Mặt khác, với mọi $x \in \mathbb{R}$: nếu $x \le 2$ hoặc $x \ge 3$ thì $P(x) > 0$; nếu $x \in (2, 3)$ thì $|x - x_i| < 1 \Rightarrow |P(x)| < 1 \Rightarrow P(x) > -1$.
Do đó $P(a) + P(b) + P(c) > 2^{2024} - 2 > 0$, kéo theo:
$$P^3(a) + P^3(b) + P^3(c) - 3P(a)P(b)P(c) = (P(a) + P(b) + P(c))\big[P^2(a) + P^2(b) + P^2(c) - P(a)P(b) - P(b)P(c) - P(c)P(a)\big] \ge 0.$$
*(Nhận xét — Nguyễn Văn Mậu: Có thể xây dựng nhiều lớp đa thức khác, ví dụ $Q(x) = \prod_{k=1}^{2024}\left(x - 1 - \frac{k}{2\cdot 2023}\right)$.)*

---

### Bài T12/565
**Đề bài.** Cho $\triangle ABC$ nội tiếp $(O)$ và góc $\alpha$ thay đổi. Phép quay tâm $O$ góc $\alpha$ biến $A, B, C$ thành $D, E, F$. Đường tròn $(D; DA)$ cắt $AC, AB$ tại $A_c, A_b$; $(E; EB)$ cắt $BA, BC$ tại $B_a, B_c$; $(F; FC)$ cắt $CA, CB$ tại $C_a, C_b$. Chứng minh tâm đường tròn ngoại tiếp tam giác tạo bởi ba đường thẳng $A_cA_b$, $B_aB_c$, $C_aC_b$ di chuyển trên một đường tròn cố định.

**Lời giải.** Ta dùng bốn bổ đề hình học:

**Bổ đề 1.** *Hai đường tròn $(O), (O')$ cùng đi qua $A$. Hai đường thẳng $m, n$ qua $A$ cắt $(O), (O')$ lần lượt tại $M, M'$ và $N, N'$. Gọi $H, H'$ là trực tâm $\triangle AMN, \triangle AM'N'$. Khi đó $\triangle AOO'$ và $\triangle AHH'$ đồng dạng ngược hướng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t12-bd1.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề 1 của Bài T12/565">
  <figcaption>Minh họa Bổ đề 1 (Bài T12/565)</figcaption>
</figure>

*Chứng minh.* Gọi $K = NH \cap AM$, $K' = M'H' \cap AN'$, và $L, L'$ là hình chiếu của $O, O'$ trên $AN, AM'$. Do $AO, AH$ đẳng giác trong $\widehat{(AM, AN)}$ và $AO', AH'$ đẳng giác trong $\widehat{(AM', AN')}$, hai cặp tam giác vuông $\triangle AHK, \triangle AOL$ và $\triangle AH'K', \triangle AO'L'$ đồng dạng ngược hướng. Tương tự $\triangle ANK, \triangle AM'K'$ đồng dạng ngược hướng. Từ đó:
$$\frac{AH}{AH'} = \frac{AH}{AK}\cdot\frac{AK}{AK'}\cdot\frac{AK'}{AH'} = \frac{AO}{AL}\cdot\frac{AN}{AM'}\cdot\frac{AL'}{AO'} = \frac{AO}{AL}\cdot\frac{2AL}{2AM'}\cdot\frac{AL'}{AO'} = \frac{AO}{AO'},$$
và về góc định hướng $(\overrightarrow{AH}, \overrightarrow{AH'}) \equiv -(\overrightarrow{AO}, \overrightarrow{AO'}) \pmod{2\pi}$, suy ra đpcm.

**Bổ đề 2.** *Nếu $\triangle ABC, \triangle A'B'C'$ đồng dạng cùng hướng và $A'', B'', C''$ chia $AA', BB', CC'$ theo cùng tỉ số $k$ thì $\triangle A''B''C''$ đồng dạng cùng hướng với $\triangle ABC$ và trực tâm của nó chia đoạn nối hai trực tâm theo tỉ số $k$.*

**Bổ đề 3.** *Trong $\triangle ABC$ có tâm ngoại tiếp $O$, trực tâm $H$, $K$ là trung điểm $OH$, $L$ đối xứng với $A$ qua $K$, thì $OL$ và $BC$ có cùng trung điểm và $OL \perp BC$.*

**Bổ đề 4.** *Cho $\triangle ABC$ trực tâm $H$. Ba đường thẳng $x, y, z$ qua $A, B, C$ thỏa $(AH, x) \equiv (BH, y) \equiv (CH, z) \pmod{2\pi}$ tạo thành $\triangle MNP$. Khi đó $H$ là tâm đường tròn ngoại tiếp $\triangle MNP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t12-bd4.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề 4 của Bài T12/565">
  <figcaption>Minh họa Bổ đề 4 (Bài T12/565)</figcaption>
</figure>

*Chứng minh.* Đặt $M = y \cap z$, $N = z \cap x$, $P = x \cap y$. Ta có $(AH, AN) \equiv (CH, CN) \pmod{\pi}$ nên $A, H, C, N$ đồng viên; tương tự $B, H, C, M$ đồng viên. Vì $BH \perp AC$ và $BC \perp AH$, ta có $(MH, MN) \equiv (MH, MC) \equiv (BH, BC) \equiv (AC, AH) \equiv (NC, NH) \equiv (NM, NH) \pmod{\pi}$, nên $\triangle HMN$ cân tại $H$. Tương tự $\triangle HMP$ cân tại $H$, suy ra $H$ là tâm ngoại tiếp $\triangle MNP$.

**Trở lại bài toán T12/565.** Đặt $X = B_cB_a \cap C_aC_b$, $Y = C_aC_b \cap A_bA_c$, $Z = A_bA_c \cap B_cB_a$. Gọi $H, K, H_a, H_b, H_c$ là trực tâm của $\triangle ABC, \triangle DEF, \triangle AA_bA_c, \triangle BB_cB_a, \triangle CC_aC_b$; $A', B', C'$ là trung điểm $DH_a, EH_b, FH_c$; $L$ là trung điểm $HK$; $D', E', F'$ đối xứng với $A, B, C$ qua $A', B', C'$; $D'', E'', F''$ là trung điểm $DD', EE', FF'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-07-t12-main.svg' | relative_url }}" alt="Hình vẽ tổng thể lời giải Bài T12/565">
  <figcaption>Cấu hình tổng thể Bài T12/565</figcaption>
</figure>

Áp dụng Bổ đề 1 cho $(O)$, $(D; DA)$ và hai đường thẳng $AB, AC$ ta được $\triangle AOD, \triangle AHH_a$ đồng dạng ngược hướng. Vì $\frac{HA}{HH_a} = \frac{OA}{OD} = 1$, phép quay tâm $H$ góc $\alpha$ biến $H_a, H_b, H_c$ thành $A, B, C$. Suy ra $\triangle H_aH_bH_c$, $\triangle ABC$, $\triangle DEF$ bằng nhau cùng hướng và $H$ là trực tâm $\triangle H_aH_bH_c$ $(1)$.
Áp dụng liên tiếp Bổ đề 2 cho các bộ tam giác đồng dạng cùng hướng suy ra $\triangle DEF$ và $\triangle D''E''F''$ đồng dạng cùng hướng và $K$ đồng thời là trực tâm $\triangle D''E''F''$, kéo theo $\triangle KD''D, \triangle KE''E, \triangle KF''F$ đồng dạng cùng hướng $(2)$.
Áp dụng Bổ đề 3 cho $\triangle AA_bA_c, \triangle BB_cB_a, \triangle CC_aC_b$ cho $D'', E'', F''$ lần lượt thuộc $YZ, ZX, XY$ và $DD' \perp YZ, EE' \perp ZX, FF' \perp XY$ $(3)$.
Từ $(2)$ và $(3)$ suy ra $(D''K, YZ) \equiv (E''K, ZX) \equiv (F''K, XY) \pmod{\pi}$. Theo Bổ đề 4, $K$ chính là tâm đường tròn ngoại tiếp $\triangle XYZ$. Vì phép quay tâm $O$ góc $\alpha$ biến $H$ thành $K$, nên $K$ chuyển động trên đường tròn cố định $(O; OH)$. *(Nhận xét: Nguyễn Minh Hà).*

---

### Bài L1/565
**Đề bài.** Một điện tích điểm đứng yên tại $O$ có giá trị biến thiên $q = 10^{-6}\cos(10^5 t)\text{ (C)}$.
a) Tính cường độ điện trường tại $M$ cách $O$ một khoảng $r = OM = 30\text{ km}$.
b) Tại mọi điểm trong không gian có từ trường biến thiên không? Vì sao?

**Lời giải.**
a) $E_M = k\dfrac{q}{r^2} = 9 \cdot 10^9 \cdot \dfrac{10^{-6}\cos(10^5 t)}{9 \cdot 10^8} = 10^{-5}\cos(10^5 t)\text{ (V/m)}$.
b) Vì điện trường tại mọi điểm đều biến thiên điều hòa theo thời gian, theo lý thuyết Maxwell, mọi nơi trong không gian đều xuất hiện từ trường xoáy biến thiên. *(Nhận xét: Nguyễn Xuân Quang).*

---

### Bài L2/565
**Đề bài.** Truyền tải công suất $P = 1{,}2\text{ MW}$ ở điện áp $U = 6\text{ kV}$ trên đường dây có điện trở $R = 4{,}05\;\Omega$, hệ số công suất $\cos\varphi = 0{,}9$. Với giá điện $1800\text{ đồng/kWh}$, tính tiền điện hao phí trong $30$ ngày.

**Lời giải.**
- Công suất hao phí trên đường dây:
  $$\Delta P = \left(\frac{P}{U\cos\varphi}\right)^2 R = \left(\frac{1{,}2 \cdot 10^6}{6 \cdot 10^3 \cdot 0{,}9}\right)^2 \cdot 4{,}05 = 200 \cdot 10^3\text{ W} = 200\text{ kW}.$$
- Điện năng hao phí sau $30$ ngày: $\Delta A = \Delta P \cdot t = 200 \times 30 \times 24 = 144 \cdot 10^3\text{ kWh}$.
- Tiền điện hao phí: $144 \cdot 10^3 \times 1800 = 259{,}2 \cdot 10^6\text{ VNĐ}$ ($259{,}2$ triệu đồng).

*Nhận xét (Đinh Thị Thái Quỳnh):* Ba bạn học sinh ở Hưng Yên và Đồng Nai đã có lời giải đúng.
