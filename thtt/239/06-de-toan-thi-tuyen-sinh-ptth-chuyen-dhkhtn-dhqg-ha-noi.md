---
layout: thtt_article
title: "Đề toán thi tuyển sinh phổ thông trung học chuyên Trường Đại học Khoa học Tự nhiên ĐHQG Hà Nội"
slug: "06-de-toan-thi-tuyen-sinh-ptth-chuyen-dhkhtn-dhqg-ha-noi"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Nguyễn Vũ Lương"
issue: 239
month: "05"
year: 1997
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/239/06-de-toan-thi-tuyen-sinh-ptth-chuyen-dhkhtn-dhqg-ha-noi/
---

## Vòng I — Chung cho các môn *(Thời gian: 180 phút)*

### Đề bài

**Câu I.** Cho $x > 0$, hãy tìm giá trị nhỏ nhất của biểu thức:
$$P = \frac{\left(x + \dfrac{1}{x}\right)^6 - \left(x^6 + \dfrac{1}{x^6}\right) - 2}{\left(x + \dfrac{1}{x}\right)^3 + x^3 + \dfrac{1}{x^3}}.$$

**Câu II.** Giải hệ phương trình:
$$\begin{cases} \dfrac{1}{\sqrt{x}} + \sqrt{2 - \dfrac{1}{y}} = 2 \\[6pt] \dfrac{1}{\sqrt{y}} + \sqrt{2 - \dfrac{1}{x}} = 2 \end{cases}$$

**Câu III.** Chứng minh rằng với mọi $n$ nguyên dương ta có:
$$n^3 + 5n \;\vdots\; 6.$$

**Câu IV.** Cho $a, b, c > 0$, chứng minh rằng:
$$\frac{a^3}{b} + \frac{b^3}{c} + \frac{c^3}{a} \ge ab + bc + ca.$$

**Câu V.** Cho hình vuông $ABCD$ cạnh bằng $a$. Gọi $M, N, P, Q$ là các điểm bất kỳ lần lượt nằm trên các cạnh $AB, BC, CD, DA$.
1) Chứng minh rằng:
   $$2a^2 \le MN^2 + NP^2 + PQ^2 + QM^2 \le 4a^2.$$
2) Giả sử $M$ là một điểm cố định cho trước trên cạnh $AB$. Hãy xác định vị trí của các điểm $N, P, Q$ lần lượt trên các cạnh $BC, CD, DA$ sao cho $MNPQ$ là một hình vuông.

---

### Đáp án Vòng I

**Câu I.** Ta có:
$$P = \frac{\left(x + \dfrac{1}{x}\right)^6 - \left(x^3 + \dfrac{1}{x^3}\right)^2}{\left(x + \dfrac{1}{x}\right)^3 + \left(x^3 + \dfrac{1}{x^3}\right)} = \left(x + \frac{1}{x}\right)^3 - \left(x^3 + \frac{1}{x^3}\right) = 3\left(x + \frac{1}{x}\right) \ge 6 \quad (x > 0).$$
Vậy $P_{\min} = 6$, đạt được khi $x = 1$.

**Câu II.** Đặt $X = \dfrac{1}{x}$, $Y = \dfrac{1}{y}$ ($x > 0, y > 0$).

Ta có $\sqrt{X} + \sqrt{2 - Y} = \sqrt{Y} + \sqrt{2 - X}$. Nhận thấy:
- nếu $X > Y$ thì $\sqrt{X} + \sqrt{2 - Y} > \sqrt{Y} + \sqrt{2 - X}$;
- nếu $X < Y$ thì $\sqrt{X} + \sqrt{2 - Y} < \sqrt{Y} + \sqrt{2 - X}$.

Vậy phải có $X = Y$. Với $X = Y$:
$$\sqrt{X} + \sqrt{2 - X} = 2 \Leftrightarrow X + (2 - X) + 2\sqrt{X(2 - X)} = 4 \Leftrightarrow \sqrt{X(2 - X)} = 1 \Leftrightarrow X^2 - 2X + 1 = 0 \Leftrightarrow X = 1.$$
Suy ra $X = Y = 1 \Rightarrow x = y = 1$. Vậy nghiệm của hệ là $x = y = 1$.

**Câu III.** Ta có:
$$n^3 + 5n = n^3 - n + 6n = n(n^2 - 1) + 6n = (n - 1)n(n + 1) + 6n.$$
Vậy $n^3 + 5n \;\vdots\; 6$.

**Câu IV.** Dễ dàng chứng minh với $a, b > 0$: $a^3 + b^3 \ge ab(a + b)$, suy ra:
$$\frac{a^3}{b} + b^2 \ge a(a + b) \tag{1}$$
Hoàn toàn tương tự:
$$\frac{b^3}{c} + c^2 \ge b(b + c) \tag{2}$$
$$\frac{c^3}{a} + a^2 \ge c(c + a) \tag{3}$$
Cộng (1), (2), (3) theo từng vế và rút gọn $a^2 + b^2 + c^2$ ta được điều phải chứng minh.

**Câu V.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-06-vong1-cau5-1.svg' | relative_url }}" alt="Hình vuông ABCD và tứ giác MNPQ có đỉnh trên các cạnh">
  <figcaption>Hình vẽ Câu V.1 — Vòng I</figcaption>
</figure>

1) Chú ý rằng $\forall x, y \ge 0$ ta luôn có:
$$(x + y)^2 \ge x^2 + y^2 \ge \frac{1}{2}(x + y)^2 \tag{*}$$

Ta có:
$$\begin{cases} MN^2 = MB^2 + NB^2 \\ NP^2 = NC^2 + PC^2 \\ PQ^2 = PD^2 + QD^2 \\ QM^2 = QA^2 + MA^2 \end{cases}$$
$$\Rightarrow MN^2 + NP^2 + PQ^2 + QM^2 = (MB^2 + MA^2) + (NB^2 + NC^2) + (PC^2 + PD^2) + (QD^2 + QA^2).$$
Áp dụng bất đẳng thức $(*)$ ta được:
$$2a^2 \le MN^2 + NP^2 + PQ^2 + QM^2 \le 4a^2.$$

2) Giả sử $MB = x$. Ta chọn $N, P, Q$ sao cho:
$$NC = x, \qquad DP = x, \qquad QA = x.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-06-vong1-cau5-2.svg' | relative_url }}" alt="Hình vuông MNPQ nội tiếp hình vuông ABCD với MB = NC = DP = QA = x">
  <figcaption>Hình vẽ Câu V.2 — Vòng I</figcaption>
</figure>

Dễ dàng chứng minh $MNPQ$ là hình vuông. Bài toán có duy nhất nghiệm.

---

## Vòng II — Riêng cho Chuyên Toán và Chuyên Tin *(Thời gian: 180 phút)*

### Đề bài

**Câu I.** Giải phương trình:
$$(\sqrt{x - 1} + 1)^3 + 2\sqrt{x - 1} = 2 - x.$$

**Câu II.** Giải hệ phương trình:
$$\begin{cases} x - \sqrt{y} = 1 \\ y - \sqrt{z} = 1 \\ z - \sqrt{x} = 1 \end{cases}$$

**Câu III.** Cho $x, y$ là những số nguyên dương thay đổi thỏa mãn điều kiện $x + y = 201$. Hãy tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức:
$$P = x(x^2 + y) + y(y^2 + x).$$

**Câu IV.** Cho đoạn thẳng $BC$ và đường thẳng $(d)$ song song với $BC$. Biết rằng khoảng cách giữa đường thẳng $(d)$ và đường thẳng đi qua $BC$ nhỏ hơn $\dfrac{BC}{2}$.

Giả sử $A$ là một điểm thay đổi trên đường thẳng $(d)$.
1) Hãy xác định vị trí của điểm $A$ để bán kính vòng tròn ngoại tiếp $\triangle ABC$ là nhỏ nhất.
2) Gọi $h_a, h_b, h_c$ là độ dài các đường cao của $\triangle ABC$. Hãy xác định vị trí của điểm $A$ để tích $h_a \cdot h_b \cdot h_c$ là lớn nhất.

**Phần dành cho Chuyên Toán — Câu V.** Cho $x, y, z > 0$ và $x + y + z \le \dfrac{3}{2}$. Chứng minh rằng:
$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \frac{3}{2}\sqrt{17}.$$

**Phần dành cho Chuyên Tin — Câu V.** Chia một hình tròn thành $14$ hình quạt bằng nhau. Trong mỗi hình quạt đặt một viên bi (xem hình vẽ). Gọi $I$ là phép biến đổi: Lấy hai hình quạt bất kỳ có bi và chuyển từ mỗi hình quạt đó một viên bi sang hình quạt liền kề nhưng theo hai chiều ngược nhau (ví dụ, nếu viên bi ở một hình quạt được chuyển theo chiều kim đồng hồ thì viên bi ở hình quạt kia được chuyển theo chiều ngược lại).

Hỏi bằng việc thực hiện phép biến đổi trên, sau một số hữu hạn bước ta có thể chuyển được tất cả các viên bi vào một hình quạt được không? Nếu có, hãy chỉ ra quá trình biến đổi. Nếu không, hãy giải thích tại sao?

---

### Đáp án Vòng II

**Câu I.** Điều kiện $x \ge 1$. Phương trình đã cho tương đương với:
$$(\sqrt{x - 1} + 1)^3 + (x - 1) + 1 + 2\sqrt{x - 1} = 2 \Leftrightarrow (\sqrt{x - 1} + 1)^3 + (\sqrt{x - 1} + 1)^2 = 2.$$
Đặt $\sqrt{x - 1} + 1 = t$ ta được:
$$t^3 + t^2 - 2 = 0 \Leftrightarrow (t - 1)(t^2 + 2t + 2) = 0 \Leftrightarrow t = 1.$$
Với $t = 1 \Rightarrow x = 1$.

**Câu II.** Hệ đã cho tương đương với:
$$\begin{cases} x = \sqrt{y} + 1 \\ y = \sqrt{z} + 1 \\ z = \sqrt{x} + 1 \end{cases}$$
Điều kiện: $x, y, z \ge 1$. Giả sử $(x, y, z)$ là một nghiệm với $x = \min\{x, y, z\}$ (các trường hợp khác tương tự). Từ $\begin{cases} x \le y \\ x \le z \end{cases} \Rightarrow y \le z \Rightarrow z \le x \Rightarrow x = y = z$.

Với $x = y$ ta có: $x = \sqrt{x} + 1 \Rightarrow x = \dfrac{3 + \sqrt{5}}{2}$ ($x \ge 1$).

Vậy $x = y = z = \dfrac{3 + \sqrt{5}}{2}$.

**Câu III.** Ta có:
$$P = x^3 + y^3 + 2xy = (x + y)^3 - 3xy(x + y) + 2xy = 201^3 - 601xy.$$
Rõ ràng:
$$\begin{cases} P_{\max} \Leftrightarrow xy \text{ min} \\ P_{\min} \Leftrightarrow xy \text{ max} \end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-06-vong2-cau3-parabol.svg' | relative_url }}" alt="Đồ thị parabol A = -x^2 + 201x với trục đối xứng x = 201/2">
  <figcaption>Đồ thị hàm $A(x) = -x^2 + 201x$</figcaption>
</figure>

Ta giải quyết bài toán: "$x, y \in \mathbb{Z}^+$, $x + y = 201$. Tìm max, min $A = xy$."

Có $A = x(201 - x) = -x^2 + 201x$.
- $A_{\max}$ khi $\begin{cases} x = 100 \\ y = 101 \end{cases}$ hoặc $\begin{cases} x = 101 \\ y = 100 \end{cases}$.
- $A_{\min}$ khi $\begin{cases} x = 1 \\ y = 200 \end{cases}$ hoặc $\begin{cases} x = 200 \\ y = 1 \end{cases}$.

Từ đó suy ra $P_{\max} = 201^3 - 601 \cdot 200 = 8\,000\,401$ và $P_{\min} = 201^3 - 601 \cdot 10100 = 2\,050\,501$.

**Câu IV.**

1) Do $BC$ cố định $\Rightarrow$ tâm $O$ của vòng tròn ngoại tiếp $\triangle ABC$ luôn luôn chạy trên đường trung trực của $BC$ $\Rightarrow$ bán kính ngoại tiếp $\triangle ABC$ đạt min khi $O$ trùng với $I$ là điểm giữa của $BC$. (Do $d(BC, (d)) < \dfrac{BC}{2} \Rightarrow$ đường tròn tâm $I$ bán kính $\dfrac{BC}{2}$ cắt $(d)$ tại hai điểm phân biệt.)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-06-vong2-cau4-1.svg' | relative_url }}" alt="Đoạn BC, đường thẳng (d) song song BC và đường trung trực chứa tâm O">
  <figcaption>Hình vẽ Câu IV.1 — Vòng II</figcaption>
</figure>

Bài toán có hai nghiệm $A$ và $A'$ đều nhìn $BC$ dưới một góc vuông.

2) Chú ý rằng $h_c = \dfrac{2S}{AB}$ ($S$ là diện tích $\triangle ABC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-06-vong2-cau4-2.svg' | relative_url }}" alt="Tam giác ABC với ba đường cao ha, hb, hc">
  <figcaption>Hình vẽ Câu IV.2 — Vòng II</figcaption>
</figure>

Ta có:
$$h_a \cdot h_b \cdot h_c = h_a \cdot h_b \cdot \frac{2S}{AB} = h_a \cdot 2S \cdot \frac{h_b}{AB}.$$
Do $h_a$ và $2S$ luôn luôn không đổi nên $h_a \cdot h_b \cdot h_c$ max $\Leftrightarrow \dfrac{h_b}{AB}$ max.

Song $\dfrac{h_b}{AB} \le 1 \Rightarrow \dfrac{h_b}{AB}$ đạt max bằng $1$ khi $h_b = AB \Leftrightarrow \triangle ABC$ vuông tại $A$. Bài toán có hai nghiệm hình.

**Câu V (Dành cho Chuyên Toán).** Ta có:
$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{9}{x + y + z} \ge 6.$$
Đặt $a = \left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)^2 \ge 6^2$ và $b = (x + y + z)^2 \Rightarrow ab \ge 9^2$.

Ta có:
$$\begin{aligned}
a + b &= \left(\frac{3}{2}\right)^2\left[\frac{a}{6^2} + \frac{b}{\left(\frac{3}{2}\right)^2}\right] + \left[6^2 - \left(\frac{3}{2}\right)^2\right]\frac{a}{6^2} \\
&\ge 2\left(\frac{3}{2}\right)^2\sqrt{\frac{ab}{9^2}} + \left[6^2 - \left(\frac{3}{2}\right)^2\right]\frac{a}{6^2} \\
&\ge 2\left(\frac{3}{2}\right)^2 + 6^2 - \left(\frac{3}{2}\right)^2 = \left(\frac{3}{2}\right)^2 + 6^2.
\end{aligned}$$

Áp dụng bất đẳng thức $\sqrt{a_1^2 + a_2^2} + \sqrt{b_1^2 + b_2^2} + \sqrt{c_1^2 + c_2^2} \ge \sqrt{(a_1 + b_1 + c_1)^2 + (a_2 + b_2 + c_2)^2}$, ta được:
$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2} = \sqrt{b + a} \ge \sqrt{\left(\frac{3}{2}\right)^2 + 6^2} = \frac{3}{2}\sqrt{17}.$$

**Câu V (Dành cho Chuyên Tin).** Ta chứng minh rằng không thể chuyển tất cả các viên bi vào một hình quạt.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-06-vong2-cau5-chuyentin.svg' | relative_url }}" alt="Hình tròn chia 14 hình quạt tô màu xen kẽ đen trắng, mỗi hình quạt đặt một viên bi">
  <figcaption>Tô màu xen kẽ 14 hình quạt để chứng minh tính bất biến chẵn lẻ</figcaption>
</figure>

Thật vậy, ta sơn đen xen kẽ các hình quạt như hình vẽ ($7$ hình quạt đen và $7$ hình quạt trắng). Tại thời điểm ban đầu, tổng số các viên bi trong các hình quạt đen và tổng số các viên bi trong các hình quạt trắng đều là một số lẻ (đều bằng $7$).

Mỗi lần thực hiện phép biến đổi $I$, hai viên bi được chọn đều chuyển sang hình quạt khác màu với hình quạt cũ của nó; vì vậy số viên bi ở các hình quạt đen (cũng như ở các hình quạt trắng) chỉ thay đổi $0$, $+2$ hoặc $-2$. Dễ thấy với mọi thời điểm thì tổng số các viên bi trong các hình quạt đen và trong các hình quạt trắng luôn luôn là một số lẻ.

Nếu chuyển được cả $14$ viên bi vào một hình quạt thì số bi ở màu còn lại sẽ bằng $0$ (số chẵn), mâu thuẫn. Vì vậy không thể chuyển tất cả các viên bi vào một hình quạt được.
