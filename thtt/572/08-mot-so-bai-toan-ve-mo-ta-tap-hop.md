---
layout: thtt_article
title: "Một số bài toán về mô tả tập hợp"
slug: "mot-so-bai-toan-ve-mo-ta-tap-hop"
section: "Phương pháp giải toán"
author: "Võ Hoàng Thành (Trường Đại học Sư phạm TP. Hồ Chí Minh)"
issue: 572
month: 2
year: 2025
magazine_pages: "35–42"
pages: "35–42"
lang: vi
permalink: /thtt/572/mot-so-bai-toan-ve-mo-ta-tap-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong nhiều đề thi học sinh giỏi không ít lần xuất hiện các bài toán liên quan đến tập hợp. Cụ thể trong bài viết này, tác giả muốn giới thiệu một số bài toán đã sưu tầm về vấn đề mô tả tập hợp, tức là khi đã biết một số điều kiện giữa các phần tử thì có thể biết thêm tính chất gì về tập hợp đó. Ta bắt đầu với một bài toán nhẹ nhàng sau.

**Bài 1.** *Trên bảng có ghi hai số $1$ và $5$. Ta ghi các số tiếp theo lên bảng theo quy tắc: nếu có hai số $x, y$ phân biệt trên bảng thì ghi thêm số $z = x + y + xy$. Chứng minh rằng các số trên bảng (trừ số $1$) đều có dạng $3k + 2$ (với $k$ là một số tự nhiên).*

*Lời giải.* Số hạng thứ ba được viết là $11$. Giả sử có $n$ số trên bảng, trong đó có $n - 1$ số chia cho $3$ dư $2$ và một số $1$. Số thứ $n + 1$ được viết trên bảng đều tạo bởi hai số $x, y$ có trong $n$ số trước đó. Có hai trường hợp: $x = 1$ và $y \equiv 2 \pmod{3}$ hoặc $x, y \equiv 2 \pmod{3}$. Rõ ràng cả hai trường hợp này đều tạo thành số $z = x + y + xy$ chia cho $3$ dư $2$. Theo nguyên lý quy nạp, ta có điều phải chứng minh.

*Bình luận.* Đây là một bài trong đề thi học sinh giỏi cấp THCS tỉnh Nghệ An năm 2016–2017. Đề bài có thể phát biểu lại: Cho tập hợp $S$ có các phần tử là số nguyên dương. Biết rằng $1; 5 \in S$ và với mọi $x, y \in S$ thì $x + y + xy \in S$. Chứng minh rằng các phần tử của tập $S \setminus \{1\}$ đều chia cho $3$ dư $2$. Dưới dạng phát biểu này, ta thấy trên $S$ có một phép toán $x * y = x + y + xy$.

Nói đơn giản, "phép toán" trên một tập hợp $S$ có thể coi là một "quy tắc" $*$ đặt tương ứng mỗi cặp phần tử $(a, b) \in S \times S$ với duy nhất phần tử $c \in S$, thường được ký hiệu $c = a * b$. Trong một số trường hợp, ta có thể mô tả khá tường minh một tập hợp từ các phép toán. Ví dụ bài toán sau:

**Bài 2.** *Cho trước hai số nguyên dương $a, b \ge 2$. Đặt $T = \{ax + by : x, y \in \mathbb{N}\}$. Tập hợp $\mathbb{N} \setminus T$ có phần tử lớn nhất không?*

*Lời giải.* Nếu $d = (a, b) \ge 2$ thì mọi phần tử của $T$ đều là bội của $d$, do đó $kd + 1 \notin T$ với mọi số tự nhiên $k$, dẫn đến $\mathbb{N} \setminus T$ không có phần tử lớn nhất. Ta chứng minh $d = 1$ thì $\mathbb{N} \setminus T$ hữu hạn, do đó có phần tử lớn nhất.

Vì $1 \notin T$ nên $\mathbb{N} \setminus T$ khác rỗng. Theo bổ đề Bézout, do $(a, b) = 1$ nên tồn tại các số nguyên $m, n \ge 0$ sao cho $am - bn = 1$, suy ra $1 + bn = am \in T$.

Với mọi $t \ge bn(bn - 1) + (bn - 1)$, đặt $t = qbn + r$ với $0 \le r < bn, r \in \mathbb{N}$. Do $t \ge bn(bn - 1) + (bn - 1)$ nên $q \ge bn - 1 \ge r$. Ta có:
$$t = qbn + r = bn(q - r) + r(bn + 1) = bn(q - r) + ram \in T.$$
Vậy $\mathbb{N} \setminus T$ bị chặn trên bởi $bn(bn - 1) + (bn - 1)$, mà tập này cũng khác rỗng nên tồn tại phần tử lớn nhất.

*Nhận xét.* Một cách tổng quát, ta chứng minh được $\{ax + by : x, y \in \mathbb{Z}\} = \{dx : x \in \mathbb{Z}\}$, $d = (a, b)$. Tức là ta đã "biết rõ" tập hợp bên trái thực chất là tập tất cả các bội số nguyên của $d$.

**Bài 3.** *Có bao nhiêu cặp số nguyên dương khác nhau $(a, b)$ thỏa mãn có đúng $2018$ số thực thuộc đoạn $[0, 1]$ có thể viết dưới dạng $\dfrac{x}{a} + \dfrac{y}{b}$ với $x, y$ là các số nguyên?*

*Lời giải.* Ta có:
$$S = \left\{\frac{x}{a} + \frac{y}{b} : x, y \in \mathbb{Z}\right\} = \left\{\frac{bx + ay}{ab} : x, y \in \mathbb{Z}\right\} = \left\{\frac{k(a, b)}{ab} : k \in \mathbb{Z}\right\} = \left\{\frac{k}{[a, b]} : k \in \mathbb{Z}\right\},$$
trong đó $[a, b]$ là bội chung nhỏ nhất của $a, b$. Ta thấy rằng $S \cap [0, 1]$ có đúng $2018$ phần tử khi và chỉ khi có đúng $2018$ số tự nhiên $k$ thỏa $k \le [a, b]$, tức là khi $[a, b] = 2017$. Từ đây ta tìm được các cặp số thỏa mãn là $(a, b) = (1, 2017), (2017, 1), (2017, 2017)$.

**Bài 4.** *Xét tập $S = \{a^2 + 3b^2 : a, b \in \mathbb{N}\}$. Nếu $25n \in S$ với $n$ là một số tự nhiên, chứng minh rằng $2023n$ cũng là phần tử của $S$.*

*Lời giải.* Do $25n \in S$ nên tồn tại các số $c, d \in \mathbb{N}$ sao cho $25n = c^2 + 3d^2$. Vì $c^2 + 3d^2 \vdots 5$ nên $c, d \vdots 5$, đặt $c = 5c_0, d = 5d_0$ ($c_0, d_0 \in \mathbb{N}$) thì $n = c_0^2 + 3d_0^2 \in S$. Vậy nên:
$$2023n = (34^2 + 3 \cdot 17^2)(c_0^2 + 3d_0^2) = (34c_0 - 51d_0)^2 + 3(34d_0 + 17c_0)^2 \in S.$$
Hoàn tất chứng minh.

*Nhận xét.* Trong bài toán trên thấy rằng nếu $m, n \in S$ thì $mn \in S$. Điều này được dự đoán từ đẳng thức $(x^2 + py^2)(z^2 + pt^2) = (xz - pyt)^2 + p(xt + yz)^2, \ \forall x, y, z, t, p \in \mathbb{R}$.

**Bài 5.** *Xét tập hợp $A = \{2^n - 1 : n \in \mathbb{N}^*\}$ và tập $S$ chứa $A$. Biết rằng nếu $a, b \in A$ và $\dfrac{a}{b}$ nguyên thì $\dfrac{a}{b} \in S$. Hỏi $S$ có chứa tất cả các số nguyên dương lẻ không?*

*Lời giải.* Xét các số $a, b \in S$ với $a = 2^m - 1, b = 2^n - 1$ sao cho $\dfrac{a}{b} \in \mathbb{Z}$. Ta chứng minh $m$ chia hết cho $n$. Thật vậy, đặt $m = kn + r$ ($k \in \mathbb{N}, 0 \le r < n$), khi đó:
$$2^m - 1 = (2^m - 2^r) + (2^r - 1) \vdots 2^n - 1 \Rightarrow 2^r - 1 \vdots 2^n - 1 \Rightarrow 2^r - 1 = 0 \Rightarrow r = 0.$$
Vậy nếu $a, b \in S$, $\dfrac{a}{b}$ là số nguyên thì có các số tự nhiên $k, n$ sao cho:
$$\frac{a}{b} = \frac{2^{kn} - 1}{2^n - 1} = 2^{(k - 1)n} + 2^{(k - 2)n} + \dots + 2^n + 1.$$
Rõ ràng các phần tử của $S$ đều có thể biểu diễn dưới dạng trên. Giả sử $13 \in S$, khi đó tồn tại các số tự nhiên $k, n$ thỏa mãn $2^{(k - 1)n} + 2^{(k - 2)n} + \dots + 2^n + 1 = 13$. Suy ra $(k - 1)n \le 3$. Thử trực tiếp các trường hợp có thể xảy ra, ta thấy không có trường hợp nào thỏa mãn. Vậy $13 \notin S$, hay $S$ không chứa hết tất cả các số tự nhiên lẻ.

*Nhận xét.* Trong hệ nhị phân, mỗi phần tử của $S$ có dạng $\overline{10\dots010\dots01}_2$ (có $n + 1$ chữ số $1$, giữa hai số $1$ liên tiếp có đúng $k$ chữ số $0$).

**Bài 6.** *Đặt $M = \{a + b\sqrt{3} : a, b \in \mathbb{Z}, a^2 - 3b^2 = 1\}$. Chứng minh rằng tập hợp $M \cap (-0{,}001; 0)$ có vô hạn phần tử.*

*Lời giải.* Xét phương trình nghiệm nguyên dương $x^2 - 3y^2 = 1$. Theo công thức nghiệm của phương trình Pell, tất cả nghiệm của phương trình này là $(x_n, y_n)_{n \ge 1}$, trong đó:
$$\begin{cases} x_0 = 1, x_1 = 2, x_{n + 2} = 4x_{n + 1} - x_n \\ y_0 = 0, y_1 = 1, y_{n + 2} = 4y_{n + 1} - y_n \end{cases}, \quad n \ge 1.$$
Xét dãy $(a_n), (b_n)$ xác định bởi $a_n = -x_n, b_n = y_n$ với mọi $n \ge 1$. Khi đó $a_n + b_n\sqrt{3} \in M$. Ta sẽ chứng minh tồn tại số $N$ để $(a_n + b_n\sqrt{3})_{n \ge N} \subset (-0{,}001; 0)$.

Đặt $u = 2 + \sqrt{3}$ và $v = 2 - \sqrt{3}$. Từ công thức truy hồi của $(x_n), (y_n)$, ta tính được:
$$a_n = -\frac{u^n + v^n}{2}, \quad b_n = \frac{u^n - v^n}{2\sqrt{3}}, \quad \forall n \ge 1.$$
Khi đó $a_n + b_n\sqrt{3} = -v^n < 0$ với mọi $n \ge 1$, và $a_n - b_n\sqrt{3} = -u^n \to -\infty$ khi $n \to +\infty$. Do đó tồn tại số $N$ để với mọi $n \ge N$, ta có:
$$a_n - b_n\sqrt{3} < -1000 \Rightarrow a_n + b_n\sqrt{3} = \frac{1}{a_n - b_n\sqrt{3}} > -\frac{1}{1000}.$$
Vậy ta có điều phải chứng minh.

*Nhận xét.* Câu hỏi của bài toán có thể tổng quát hơn: Với mọi $\delta > 0$ thì $(x - \delta, x + \delta) \cap M$ có vô hạn phần tử.

**Bài 7 (EGMO 2021).** *Số $2021$ là một số fantabulous. Với số nguyên dương $m$ bất kỳ, nếu có phần tử trong tập $\{m, 2m + 1, 3m\}$ là số fantabulous thì cả ba phần tử đều là số fantabulous. Hỏi $2021^{2021}$ có phải là số fantabulous không?*

*Lời giải.* Đặt $T$ là tập hợp tất cả các số fantabulous. Ký hiệu $x \sim y$ nếu $x \in T \Leftrightarrow y \in T$. Ta có $2n \sim n$. Thật vậy:
$$2n \sim 4n + 1 \sim 12n + 3 \sim 6n + 1 \sim 3n \sim n.$$
Do đó $2021 \sim 1010 \sim 505 \sim 252 \sim 84 \sim 28 \sim 14 \sim 7 \sim 3 \sim 1$.

Đặt $S = \mathbb{N}^* \setminus T$. Nếu $S$ khác rỗng thì tồn tại phần tử $n = \min S$. Giả sử $n$ chẵn thì $\dfrac{n}{2} \notin T$ (vì nếu không thì $n \in T$), kéo theo $\dfrac{n}{2} \in S$. Mà $n > 0$ nên $\dfrac{n}{2} < n$, vô lý với tính nhỏ nhất của $n$. Tương tự, nếu $n$ lẻ thì ta cũng lập luận được $\dfrac{n - 1}{2} \in S$, cũng vô lý với $n = \min S$. Vậy $S = \varnothing$, tức là $\mathbb{N}^* \subset T$, dẫn đến $2021^{2021}$ cũng là một số fantabulous.

**Bài 8 (Indonesia Regional MO 2021).** *Cho $X$ là tập hợp gồm các phần tử là các số hữu tỉ dương thỏa mãn:*
*i) Nếu $x$ là số hữu tỉ và $2021 \le x \le 2022$ thì $x \in X$.*
*ii) Nếu $x, y \in X$ thì $\dfrac{x}{y} \in X$.*
*Chứng minh rằng tất cả các số hữu tỉ dương là phần tử của $X$.*

*Lời giải.* Ta có $2021 \in X$ nên $1 = \dfrac{2021}{2021} \in X$. Theo điều kiện ii), với mọi $x \in X$ ta có $\dfrac{1}{x} \in X$, và với $x, y \in X$ thì $xy = \dfrac{x}{1/y} \in X$.

Với mọi số hữu tỉ $x \in \left(1, \dfrac{2022}{2021}\right)$, ta có $2021x \in \mathbb{Q} \cap (2021, 2022) \subset X$, mà $2021 \in X$ nên $x \in X$. Vậy $\mathbb{Q} \cap \left(1, \dfrac{2022}{2021}\right) \subset X$.

Với mọi số hữu tỉ $\dfrac{p}{q} > 1$ ($p, q$ là các số nguyên, $p > q > 2021$), ta viết:
$$\frac{p}{q} = \frac{p}{p - 1} \cdot \frac{p - 1}{p - 2} \cdot \frac{p - 2}{p - 3} \cdots \frac{q + 1}{q}.$$
Chú ý hàm số $x \mapsto \dfrac{x + 1}{x}$ giảm trên $(1, +\infty)$ nên $\dfrac{p}{p - 1} < \dfrac{p - 1}{p - 2} < \dots < \dfrac{q + 1}{q} < \dfrac{2022}{2021}$. Do đó từng thừa số đều thuộc $X$, kéo theo $\dfrac{p}{q} \in X$. Từ đây ta kết luận $\mathbb{Q} \cap (1, +\infty) \subset X$. Chú ý rằng nếu $x \in X$ thì $\dfrac{1}{x} \in X$ nên ta có điều phải chứng minh.

**Bài 9 (APMO 2006).** *Chứng minh rằng mọi số nguyên dương đều có thể viết được dưới dạng tổng hữu hạn các lũy thừa nguyên khác nhau của số tỉ lệ vàng $\tau = \dfrac{1 + \sqrt{5}}{2}$.*

*Lời giải.* Ta sẽ chứng minh mệnh đề đúng bằng quy nạp. Trước tiên, $1 = \tau^0$. Ký hiệu $x = \overline{x_k x_{k - 1} \dots x_0 x_{-1} \dots x_{-k}}$ nếu có biểu diễn $x = \sum_{i = -k}^{k} x_i \tau^i$, $x_i \in \{0, 1\}$, $k \in \mathbb{N}$.

Giả sử $n - 1 = \overline{a_k a_{k - 1} \dots a_0 a_{-1} \dots a_{-k}}$ ($n \ge 2, a_i \in \{0, 1\}$), ta chứng minh $n$ cũng có thể biểu diễn như vậy. Có thể giả sử $a_{i + 1} a_i = 0$ với $i = k - 1, k - 2, \dots, -k$. Thật vậy, nếu có $a_{i + 1} = a_i = 1$, chọn chỉ số $i$ lớn nhất; chú ý rằng $\tau^i + \tau^{i + 1} = \tau^{i + 2}$ và $a_{i + 2} = 0$ nên $\overline{\dots a_{i + 2} a_{i + 1} a_i \dots} = \overline{\dots 011 \dots} = \overline{\dots 100 \dots}$. Lặp lại các thao tác tương tự, ta nhận được biểu diễn $n - 1$ mà không có hai chữ số $1$ nào đứng cạnh nhau.

Nếu $a_0 = 1$ thì $a_{-1} = 0$. Giả sử $a_{-2} = 0$ thì $\overline{\dots a_0 a_{-1} a_{-2} \dots} = \overline{\dots a_1 100 a_{-3} \dots} = \overline{\dots a_1 011 a_{-3}}$. Tiếp theo, xét trường hợp $a_{-2} = 1$ và bằng thao tác tương tự, ta đưa $n - 1$ về dạng $\overline{\dots a_1 101010\dots 100}$, rồi dùng liên tiếp $\overline{\dots 100 \dots} = \overline{\dots 011 \dots}$ sẽ được trường hợp $a_0 = 0$.

Tóm lại, trong mọi trường hợp ta đều đưa được về biểu diễn có $a_0 = 0$. Khi đó $n = \overline{a_k a_{k - 1} \dots a_0 a_{-1} \dots a_{-k}} + 1 = \overline{a_k a_{k - 1} \dots 1 a_{-1} \dots a_{-k}}$. Theo nguyên lý quy nạp, ta có điều phải chứng minh.

**Bài 10.** *Cho tập $A \subset \mathbb{R}$ có ít nhất hai phần tử và có tính chất: nếu $x \in A, y \in \mathbb{R} \setminus A$ thì $x + y \notin A$. Chứng minh rằng $A$ chứa vô hạn phần tử.*

*Lời giải.* Giả sử $0 \notin A$ thì $x \in A$ kéo theo $x = x + 0 \notin A$, vô lý. Vậy $0 \in A$. Nếu tồn tại $x \in A$ mà $-x \notin A$ thì $0 = x + (-x) \notin A$, vô lý. Do đó $-x \in A$ với mọi $x \in A$. Giả sử có $x, y \in A$ nhưng $x + y \notin A$. Vì $y \in A$ nên $-y \in A$, kéo theo $x = (-y) + (x + y) \notin A$, vô lý. Vậy $x + y \in A$ với mọi $x, y \in A$.

Do $A$ có ít nhất hai phần tử nên có $d \in A \setminus \{0\}$. Từ chứng minh trên, bằng quy nạp ta được $\{nd : n \in \mathbb{N}\} \subset A$ nên $A$ có vô hạn phần tử.

**Bài 11.** *Tìm tất cả các tập hợp $A$ khác rỗng gồm hữu hạn các số thực sao cho với mọi $x \in A$ thì $x + 1 - x^2 \in A$ và $x - 1 + x^2 \in A$.*

*Lời giải.* Giả sử có tập $A$ thỏa mãn đề bài. Xét dãy $(u_n)$ và $(v_n)$ xác định bởi:
$$\begin{cases} u_{n + 1} = u_n^2 + u_n - 1, & \forall n \ge 1 \\ v_{n + 1} = -v_n^2 + v_n + 1, & \forall n \ge 1. \end{cases}$$
Rõ ràng nếu $u_1, v_1 \in A$ thì $(u_n), (v_n) \subset A$. Lấy $a \in A$ bất kỳ. Nếu $a > 1$ thì chọn $u_1 = a$, dãy $(u_n) \subset A$ tăng ngặt, vô lý do $A$ hữu hạn. Tương tự, nếu $a < -1$ thì chọn $v_1 = a$ cũng nhận điều vô lý. Nếu $a \in (0, 1)$, chọn $v_1 = a$ ta được $v_2 = -a^2 + a + 1 \in \left(1, \dfrac{5}{4}\right)$, chọn $u_1 = v_2 > 1$ lại dẫn đến vô lý. Tương tự cho $a \in (-1, 0)$.

Vậy $a \in \{-1, 0, 1\}$. Thử trực tiếp, ta kết luận các tập thỏa mãn là $\{-1\}, \{1\}, \{\pm 1\}, \{\pm 1, 0\}$.

**Bài 12 (Bulgaria 1998).** *Tìm tất cả các tập hợp $A$ gồm hữu hạn các số thực không âm khác nhau sao cho:*
*i) chứa ít nhất 4 phần tử;*
*ii) với bất kỳ 4 phần tử đôi một khác nhau $a, b, c, d \in A$, ta có $ab + cd \in A$.*

*Lời giải.* Giả sử tồn tại tập hợp $A$ thỏa mãn đề bài. Đặt $A = \{a_1, a_2, \dots, a_n\}$ với $a_1 > a_2 > \dots > a_n \ge 0$ và $n \ge 4$.
- Giả sử $a_1 < 1$, khi đó $a_n > 0$ (vì nếu $a_n = 0$ thì $a_{n - 1} a_{n - 2} = a_{n - 1} a_{n - 2} + a_n a_1 \in A$, nhưng sẽ mâu thuẫn). Xét $x = a_1 a_2 + a_3 a_4$, $y = a_1 a_3 + a_2 a_4$, $z = a_1 a_4 + a_2 a_3 \in A$, ta có $x > y > z$.
  - Nếu $z > a_4$ thì $x = a_1, y = a_2, z = a_3$, mà $x = a_1$ và $z = a_3$ kéo theo $a_1 = a_3$, vô lý.
  - Nếu $z = a_4$ thì $a_4(1 - a_1) = a_2 a_3 > a_2 a_4 \Rightarrow a_1 + a_2 < 1 \Rightarrow a_2 < \dfrac{1}{2} \Rightarrow x < 2a_1 a_2 < a_1$, suy ra $x = a_2, y = a_3, z = a_4 \Rightarrow a_3(1 - a_1) = a_2 a_4$ và $a_4(1 - a_1) = a_2 a_3 \Rightarrow a_3 = a_4$, vô lý.
  - Do đó $z < a_4$, tức $A$ có ít nhất 5 phần tử là $a_1, a_2, a_3, a_4, z$. Lập luận tương tự, dãy kéo dài mãi, vô lý vì $A$ hữu hạn.
- Vậy $a_1 \ge 1$. Lúc này $z > a_4$ nên $x = a_1, y = a_2, z = a_3$. Ta có $a_1 = a_1 a_2 + a_3 a_4$, $a_3 = a_1 a_4 + a_2 a_3$, suy ra $(1 - a_2)a_1 = a_3 a_4 \le a_1 a_4 = a_3 - a_2 a_3 = a_3(1 - a_2) \Rightarrow a_2 = 1 \Rightarrow a_4 = 0$. Kết hợp với $a_2 = y = a_1 a_3 + a_2 a_4$ suy ra $a_3 = \dfrac{1}{a_1}$.

Thử lại, tất cả tập hợp thỏa mãn đề bài là $A = \left\{0, 1, x, \dfrac{1}{x}\right\}$ với $x \in \mathbb{R}_{>0} \setminus \{1\}$ bất kỳ.

**Bài 13.** *Tồn tại hay không tập hợp $A \subset \mathbb{R} \setminus \{0\} = \mathbb{R}^*$ có ít nhất hai phần tử thỏa mãn:*
*i) $\forall x, y \in A, x \ne y \Rightarrow \dfrac{x}{y} \in \mathbb{R} \setminus \mathbb{Q}$.*
*ii) $\forall x \in \mathbb{R}, \exists y \in A : \dfrac{x}{y} \in \mathbb{Q}$?*

*Lời giải.* Câu trả lời là khẳng định. Với mỗi số thực $x \ne 0$, ký hiệu $R_x = \left\{y \in \mathbb{R}^* : \dfrac{y}{x} \in \mathbb{Q}\right\}$. Rõ ràng với mọi $x, y \in \mathbb{R}^*$ thì hoặc $R_x \cap R_y = \varnothing$, hoặc $R_x = R_y$. Ở mỗi tập $R_x$ ta lấy đúng một phần tử, ký hiệu $A$ là tập hợp tất cả các phần tử như vậy. Ta kiểm tra được $A$ thỏa mãn cả hai điều kiện: với $x \ne y \in A$ thì $R_x \ne R_y \Rightarrow R_x \cap R_y = \varnothing \Rightarrow \dfrac{x}{y} \notin \mathbb{Q}$; với mọi $x \in \mathbb{R}^*$, chọn $y \in A \cap R_x$ thì $\dfrac{x}{y} \in \mathbb{Q}$ (và với $x = 0$ thì $\dfrac{0}{y} = 0 \in \mathbb{Q}$).

## BÀI TẬP TỰ LUYỆN

**Bài 1.** Tìm tất cả các tập hữu hạn $A \subset \mathbb{N}^*$ sao cho tồn tại một tập hợp hữu hạn $B \subset \mathbb{N}^*$ thỏa mãn $A \subset B$ và $\sum_{x \in B} x = \sum_{x \in A} x^2$.

**Bài 2.** Chứng minh rằng với mọi số nguyên $a, b$ cho trước, luôn tồn tại số nguyên $c$ sao cho hai tập hợp $S = \{x^2 + ax + b : x \in \mathbb{Z}\}$ và $T = \{2x^2 + 2x + c : x \in \mathbb{Z}\}$ là hai tập rời nhau.

**Bài 3.** Cho $A$ là tập con của tập hợp các số nguyên dương. Biết rằng nếu $x, y \in A$ và $x > y$ thì $x - y > \dfrac{xy}{25}$. Tập $A$ có thể có nhiều nhất bao nhiêu phần tử?

**Bài 4.** Một con sâu bò trên một tờ giấy hình vuông. Mỗi lần di chuyển, nó có thể dịch sang phải 2 đơn vị, sang trái 4 đơn vị, dịch lên trên 3 đơn vị, hoặc dịch xuống phía dưới 5 đơn vị. Trong quá trình di chuyển, các hướng ngang và dọc mà nó dịch hợp nhau một góc $90^\circ$. Lập hệ tọa độ vuông góc mà gốc tọa độ trùng với vị trí xuất phát của con sâu, hai trục song song với hai chiều di chuyển ngang và đứng vuông góc nhau của nó. Tìm tất cả điểm nguyên mà con sâu có thể đến trong hệ trục tọa độ này.

**Bài 5.** Giả sử $X$ là tập con của $\{1, 2, \dots, n\}$ thỏa mãn nếu $a, b \in X$ thì $ab \notin X$. Tập $X$ có thể có tối đa bao nhiêu phần tử?

**Bài 6.** Gọi $S$ là tập hợp tất cả các bộ ba số nguyên dương $(a, b, c)$ sao cho $a + c = 2b$.
a) Xét tập hợp $T = \{a_1 b_1 + a_2 b_2 + a_3 b_3 : (a_1, a_2, a_3), (b_1, b_2, b_3) \in S\}$. Chứng minh rằng $\mathbb{N} \setminus T$ là tập hữu hạn.
b) Xét tập hợp $H = \{1 + a_2 b_2 + a_3 b_3 : (1, a_2, a_3), (1, b_2, b_3) \in S\}$. Chứng minh rằng $\mathbb{N} \setminus H$ là tập vô hạn.

**Bài 7.** Cho $A$ là tập con của tập các số hữu tỉ dương thỏa mãn các điều kiện: i) $1 \in A$; ii) Nếu $x \in A$ thì $x + 1 \in A$; iii) Nếu $x \in A$ thì $\dfrac{1}{x} \in A$. Chứng minh rằng $A$ là tập các số hữu tỉ dương.

**Bài 8.** Cho $S$ là một tập hợp gồm các phần tử là các số dương. Biết rằng với mọi bộ ba số đôi một phân biệt $a, b, c \in S$ thì $a^2 + bc$ là một số nguyên. Chứng minh rằng với mọi $x, y \in S$ thì $\dfrac{x}{y}$ là một số hữu tỉ.

**Bài 9.** Cho tập hợp $A_1 = \{m\}$ với $m$ là một số nguyên dương. Với mọi số nguyên dương $n$, ta xác định tập hợp $A_{n + 1}$ là tập tất cả các số nguyên dương là tổng hoặc tích các chữ số của mỗi số thuộc tập $A_n$. Biết rằng các phần tử thuộc $A_n$ đều là số lẻ với mọi $n$.
a) Có bao nhiêu số $m$ thỏa mãn điều kiện đề bài nếu $m$ có không quá 6 chữ số?
b) Có hay không giá trị lớn nhất của $m$ thỏa mãn đề bài?

**Bài 10 (APMO 2004).** Xác định tất cả các tập hữu hạn $S$ khác rỗng có các phần tử là số nguyên dương thỏa mãn $\dfrac{i + j}{(i, j)} \in S$ với mọi $i, j \in S$, trong đó $(i, j)$ là ước chung lớn nhất của $i$ và $j$.

**Bài 11.** Gọi $A$ là tập mà mỗi phần tử là các số tự nhiên mà trong biểu diễn thập phân của chúng không có chữ số $0$ nào. Biết rằng nếu số $a = \overline{a_1 a_2 \dots a_k} \in A$ (biểu diễn dạng thập phân, $a_i$ là các chữ số) thì số $b = \overline{b_1 b_2 \dots b_k}$, trong đó $b_j$ là số dư của $3a_j$ khi chia cho $10$, cũng thuộc $A$. Ngoài ra, tổng các chữ số của $b$ bằng tổng các chữ số của $a$.
a) Với $a \in A$ là số có $k$ chữ số, tính tổng các chữ số của $a$ theo $k$.
b) Tìm số bé nhất mà có $k$ chữ số.

**Bài 12.** Tìm các số thực $a, b$ sao cho tồn tại tập $X \subset \mathbb{R}$ hữu hạn chứa $a, b$ thỏa mãn: với mọi $x, y \in X$ thì $x + y - xy \in X$.

**Bài 13.** Tìm các tập hợp $A$ khác rỗng gồm các phần tử là các số nguyên dương thỏa mãn nếu $a \in A$ thì $a^3 + a^2 + a + 1 \in A$ và $\sqrt[3]{a} + 1 \in A$.

**Bài 14 (USAMO 2001).** Cho $S$ là tập con của $\mathbb{Z}$ thỏa mãn: i) Tồn tại $a, b \in S$ sao cho $(a, b) = (a - 2, b - 2) = 1$; ii) Nếu $x, y \in S$ thì $x^2 - y \in S$. Chứng minh rằng $S = \mathbb{Z}$.

**Bài 15 (Romania 1996).** Cho các số thực $x, y$. Chứng minh rằng nếu tập hợp $\{\cos(n\pi x) + \cos(n\pi y) : n \in \mathbb{N}\}$ hữu hạn thì $x, y$ là các số hữu tỉ.

**Bài 16 (Romania 2002).** Tìm tất cả các tập $A, B$ thỏa mãn các điều kiện sau: i) $A \cup B = \mathbb{Z}$; ii) Nếu $x \in A$ thì $x - 1 \in B$; iii) Nếu $x, y \in B$ thì $x + y \in A$.

**Bài 17 (VMO 1990).** Cho $2n - 1$ số tự nhiên liên tiếp $1, 2, 3, \dots, 2n - 1$. Hãy gạch đi ít nhất $n - 1$ số theo quy tắc sau:
a) Nếu đã gạch số $a$ thì phải gạch số $2a$.
b) Nếu đã gạch số $a$ và $b$ thì phải gạch số $a + b$.
Hỏi rằng cần phải gạch số nào để tổng các số còn lại lớn nhất?
