---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 568 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-568"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 572
month: 2
year: 2025
magazine_pages: "25–34"
pages: "25–34"
lang: vi
permalink: /thtt/572/giai-bai-ky-truoc-568/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/568

*Tìm số nguyên dương $n$ nhỏ nhất sao cho $S(n) \cdot S(n + 1) = 155$, trong đó ký hiệu $S(m)$ là tổng các chữ số của số nguyên dương $m$.*

**Lời giải.** Ta thấy:
$$S(n) \cdot S(n + 1) = 155 = 1 \cdot 155 = 5 \cdot 31 \quad (*).$$
Giả sử số $n = \overline{a_1 a_2 \dots a_k}$ có $k$ chữ số $a_1, a_2, \dots, a_k$ đều không lớn hơn $9$. Nếu $a_k$ khác $9$ thì $n + 1 = \overline{a_1 a_2 \dots (a_k + 1)}$ nên $S(n + 1) = S(n) + 1$, lúc đó $S(n)$ và $S(n + 1)$ là hai số nguyên dương liên tiếp nên tích của chúng là số chẵn, không thỏa mãn $(*)$.

Xét $a_k = 9$. Giả sử số $n = \overline{a_1 a_2 \dots a_t 9 \dots 9}$ với $h$ chữ số $9$ và $a_t$ khác $9$ $(**)$. Do $h \ge 1$ thì $S(n) \ge 9h \ge 9$, từ đó và $(*)$ suy ra $S(n)$ chỉ có thể là $31$ hoặc $155$. Nếu $S(n) = 155$ thì $S(n + 1)$ khác $1$, trái với $(*)$. Vậy $S(n) = 31$. Số $n$ có dạng $(**)$ với $h$ chữ số $9$ thì $S(n) = 31 = a_1 + a_2 + \dots + a_t + 9h$ nên:
$$a_1 + a_2 + \dots + a_t = 9(3 - h) + 4.$$
Số $n = \overline{a_1 a_2 \dots a_t 9 \dots 9}$ nhỏ nhất khi $t = 1$, lúc đó $a_1 - 4 = 9(3 - h)$. Do $0 \le a_1 \le 9$ nên $a_1 = 4$ và $h = 3$. Lúc đó $n = 4999$ và $S(n) = 31$, còn $n + 1 = 5000$ và $S(n + 1) = 5$, thỏa mãn $(*)$.

*Nhận xét.* Các bạn lớp 6 có lời giải đúng: Bùi Hữu Anh Quân, Đinh Trí Dũng (Nghệ An). — *Nguyễn Việt Hải*

### Bài T2/568

*Cho đoạn thẳng $AB$. Trên cùng một nửa mặt phẳng bờ $AB$ vẽ các tia $Ax, By$ sao cho $\widehat{BAx} = 140^\circ$, $\widehat{ABy} = 100^\circ$. Trên các tia $Ax, By$ lần lượt lấy các điểm $C, D$ sao cho $AC = BD = AB$. Tính số đo góc $BCD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a07-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/568">
</figure>

**Lời giải.** Gọi $E$ là giao điểm các tia phân giác của các góc $\widehat{BAx}, \widehat{ABy}$. Ta có:
$$\widehat{BAE} = \widehat{CAE} = 70^\circ; \quad \widehat{ABE} = \widehat{DBE} = 50^\circ.$$
Do đó $\widehat{AEB} = 180^\circ - \widehat{BAE} - \widehat{ABE} = 180^\circ - 70^\circ - 50^\circ = 60^\circ$.

Ta có $\triangle ABE = \triangle ACE$ (c.g.c), suy ra $\widehat{AEC} = \widehat{AEB} = 60^\circ$. Tương tự có $\widehat{BED} = \widehat{AEB} = 60^\circ$, ta thu được ba điểm $C, E, D$ thẳng hàng. Vậy $\widehat{ACD} = \widehat{ACE} = \widehat{ABE} = 50^\circ$.

Vì tam giác $ABC$ cân tại $A$ nên $\widehat{ACB} = \dfrac{180^\circ - \widehat{BAC}}{2} = 20^\circ$.

Từ đó $\widehat{BCD} = \widehat{ACD} - \widehat{ACB} = 50^\circ - 20^\circ = 30^\circ$.

*Nhận xét.* Số bài giải gửi về Toà soạn không nhiều. Các bạn học sinh có lời giải tốt đến từ Vĩnh Phúc, Nghệ An, Cộng hoà Áo, Nam Định. — *Hồ Hải*

### Bài T3/568

*Cho dãy số $a_1, a_2, \dots, a_n, \dots$ xác định bởi $a_n = \dfrac{1}{n(n + 1)}$ với mọi $n \in \mathbb{N}^*$. Hỏi có bao nhiêu cách biểu diễn phân số $\dfrac{1}{2024}$ thành tổng của một số hữu hạn các số hạng liên tiếp (từ 2 số trở lên) của dãy số trên?*

**Lời giải.** Giả sử phân số $\dfrac{1}{2024}$ được biểu diễn thành tổng của một số hữu hạn các số hạng liên tiếp của dãy $a_1, a_2, \dots, a_n, \dots$, nghĩa là:
$$\frac{1}{2024} = a_k + a_{k + 1} + \dots + a_{m - 1}; \quad k, m \in \mathbb{N}^*, k < m - 1, m \ge 3.$$
Ta có:
$$\frac{1}{2024} = \frac{1}{k(k + 1)} + \frac{1}{(k + 1)(k + 2)} + \dots + \frac{1}{(m - 1)m} = \frac{1}{k} - \frac{1}{k + 1} + \frac{1}{k + 1} - \frac{1}{k + 2} + \dots + \frac{1}{m - 1} - \frac{1}{m} = \frac{1}{k} - \frac{1}{m}.$$
Suy ra $km = 2024(m - k)$, do đó $(2024 - k)(2024 + m) = 2024^2$.

Do $k, m \in \mathbb{N}^*$ nên $2024 - k$, $2024 + m$ đều là số tự nhiên và là ước của $2024^2$. Hơn nữa $2024 + m > 2024 > 2024 - k$. Từ đó ta có:
$$\begin{cases} 2024 - k = a \\ 2024 + m = \dfrac{2024^2}{a} \end{cases} \Leftrightarrow \begin{cases} k = 2024 - a \\ m = \dfrac{2024^2}{a} - 2024 \end{cases} \quad (*)$$
(với $a$ là một ước số tự nhiên nhỏ hơn $2024$ của $2024^2$).

Vì $2024^2 = 2^6 \cdot 11^2 \cdot 23^2$ nên số các ước số tự nhiên của $2024^2$ là $(6 + 1)(2 + 1)(2 + 1) = 63$, trong đó có một ước số là $2024$. Vì vậy sẽ có $\dfrac{63 - 1}{2} = 31$ ước số tự nhiên của $2024^2$ nhỏ hơn $2024$, tức là có 31 cách chọn $a$. Mỗi cách chọn $a$, theo $(*)$ ta tìm được một cặp số $(k, m)$, nên sẽ có một cách biểu diễn phân số $\dfrac{1}{2024}$ thành tổng của một số hữu hạn các số hạng liên tiếp của dãy. Chẳng hạn, khi $a = 1$ thì $k = 2023$, $m = 2024^2 - 2024 = 2024 \cdot 2023$ (gồm $2023^2$ số hạng liên tiếp).

Vậy có 31 cách biểu diễn phân số $\dfrac{1}{2024}$ thành tổng của một số hữu hạn các số hạng liên tiếp (từ 2 số trở lên) của dãy trên.

*Nhận xét.* Bài toán liên quan đến công thức tính số ước số của một số tự nhiên. Có rất ít bạn tham gia gửi bài và cho đáp số không đúng. — *Phạm Thị Bạch Ngọc*

### Bài T4/568

*Cho đường tròn $(O; R)$, dây cung $BC < 2R$. Trên cung lớn $BC$ lấy điểm $A$ sao cho $AB < AC$. Gọi $M$ là điểm chính giữa của cung nhỏ $BC$. Kẻ đường kính $MN$ của $(O)$ cắt $BC$ tại $H$. Đường thẳng qua $H$ song song với $AM$ cắt cung lớn $BC$ tại $I$. Đường thẳng $MI$ cắt các đường thẳng $AB, AC$ lần lượt tại $P, Q$. Chứng minh rằng $NP = NQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/568">
</figure>

**Lời giải.** Gọi $D$ là điểm đối xứng với $B$ qua $I$. Dễ thấy $HI$ là đường trung bình của tam giác $BCD$, nên $HI \parallel CD$, từ đó $AM \parallel CD$. Ta có $\widehat{DCQ} = \widehat{CAM}$.

Lại có $M$ là điểm chính giữa cung $BC$ nên $IM$ là tia phân giác góc $\widehat{BIC}$, kết hợp tính chất góc nội tiếp ta có $\widehat{CAM} = \widehat{CIM} = \widehat{QIB}$. Do đó $\widehat{DCQ} = \widehat{QIB}$, nên tứ giác $CDIQ$ nội tiếp. Từ đó suy ra $\widehat{QDI} = \widehat{QCI}$. Mà $\widehat{ICA} = \widehat{IBA}$, dẫn tới $AB \parallel QD$. Áp dụng hệ quả định lí Thales, ta có $\dfrac{IQ}{IP} = \dfrac{ID}{IB} = 1$, nên $I$ là trung điểm của $PQ$.

Mặt khác, do $MN$ là đường kính của đường tròn $(O)$ nên $\widehat{NIM} = 90^\circ$. Do đó tam giác $PNQ$ cân tại $N$ (vì có $NI$ là trung tuyến đồng thời là đường cao). Vậy $NP = NQ$.

*Nhận xét.* Không có bạn nào có lời giải đúng cho bài toán trên. — *Nguyễn Thanh Hồng*

### Bài T5/568

*Cho ba số thực không âm $x, y, z$ thỏa mãn $x + y + z = 3$. Chứng minh các bất đẳng thức:*
$$x^2 + y^2 + z^2 \ge \sqrt{x} + \sqrt{y} + \sqrt{z} \ge xy + yz + zx.$$
*Hỏi mỗi dấu đẳng thức xảy ra khi nào?*

**Lời giải.** Áp dụng bất đẳng thức quen thuộc $(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$ ta có:
$$x^2 + y^2 + z^2 \ge \frac{1}{3}(x + y + z)^2 = 3; \qquad (\sqrt{x} + \sqrt{y} + \sqrt{z})^2 \le 3(x + y + z) = 9 \Rightarrow \sqrt{x} + \sqrt{y} + \sqrt{z} \le 3.$$
Do đó $x^2 + y^2 + z^2 \ge \sqrt{x} + \sqrt{y} + \sqrt{z}$. Phần thứ nhất của bài toán được chứng minh.

Xét bất đẳng thức thứ hai:
$$\sqrt{x} + \sqrt{y} + \sqrt{z} \ge xy + yz + zx \Leftrightarrow 2(\sqrt{x} + \sqrt{y} + \sqrt{z}) \ge (x + y + z)^2 - (x^2 + y^2 + z^2) \Leftrightarrow x^2 + y^2 + z^2 + 2(\sqrt{x} + \sqrt{y} + \sqrt{z}) \ge 9.$$
Áp dụng bất đẳng thức Cauchy cho ba số không âm, ta có $x^2 + \sqrt{x} + \sqrt{x} \ge 3\sqrt[3]{x^2 \cdot \sqrt{x} \cdot \sqrt{x}} = 3x$. Tương tự: $y^2 + \sqrt{y} + \sqrt{y} \ge 3y$; $z^2 + \sqrt{z} + \sqrt{z} \ge 3z$.

Cộng theo vế ba bất đẳng thức trên và sử dụng giả thiết $x + y + z = 3$, ta được $x^2 + y^2 + z^2 + 2(\sqrt{x} + \sqrt{y} + \sqrt{z}) \ge 9 \Leftrightarrow \sqrt{x} + \sqrt{y} + \sqrt{z} \ge xy + yz + zx$.

Vậy ta đã chứng minh xong $x^2 + y^2 + z^2 \ge \sqrt{x} + \sqrt{y} + \sqrt{z} \ge xy + yz + zx$. Mỗi dấu đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

*Nhận xét.* Có thể chứng minh $\sqrt{x} + \sqrt{y} + \sqrt{z} \le 3$ bằng cách dùng Cauchy $\sqrt{x} \le \dfrac{x + 1}{2}$. Nhiều bạn ở Hà Tĩnh, TP. Hồ Chí Minh, Kiên Giang, Thái Bình, Cộng hòa Áo có bài giải tốt. — *Nguyễn Anh Dũng*

### Bài T6/568

*Giải phương trình*
$$\frac{16(2x + \sqrt{x}) - 1}{4(3\sqrt{x} + 1)} + \frac{8(2x + 3\sqrt{x}) - 1}{5(2\sqrt{x} + 1)} + \frac{8(x + 2\sqrt{x}) + 5}{6\sqrt{x} + 7} = 7\sqrt{x} + 1.$$

**Lời giải.** Điều kiện xác định: $x \ge 0$. Phương trình đã cho tương đương với:
$$\left(\frac{16(2x + \sqrt{x}) - 1}{4(3\sqrt{x} + 1)} + 1\right) + \left(\frac{8(2x + 3\sqrt{x}) - 1}{5(2\sqrt{x} + 1)} + 1\right) + \left(\frac{8(x + 2\sqrt{x}) + 5}{6\sqrt{x} + 7} + 1\right) = 7\sqrt{x} + 4$$
$$\text{hay } \frac{32x + 28\sqrt{x} + 3}{12\sqrt{x} + 4} + \frac{16x + 34\sqrt{x} + 4}{10\sqrt{x} + 5} + \frac{8x + 22\sqrt{x} + 12}{6\sqrt{x} + 7} = 7\sqrt{x} + 4.$$
Phân tích các tử số thành nhân tử, ta viết lại phương trình trên thành:
$$\frac{(4\sqrt{x} + 3)(8\sqrt{x} + 1)}{(4\sqrt{x} + 3) + (8\sqrt{x} + 1)} + \frac{(8\sqrt{x} + 1)(2\sqrt{x} + 4)}{(8\sqrt{x} + 1) + (2\sqrt{x} + 4)} + \frac{(2\sqrt{x} + 4)(4\sqrt{x} + 3)}{(2\sqrt{x} + 4) + (4\sqrt{x} + 3)} = 7\sqrt{x} + 4.$$
Đặt $a = 4\sqrt{x} + 3, b = 8\sqrt{x} + 1, c = 2\sqrt{x} + 4$ thì phương trình trở thành:
$$\frac{ab}{a + b} + \frac{bc}{b + c} + \frac{ca}{c + a} = \frac{a + b + c}{2} \quad (1).$$
Bất đẳng thức $xy \le \dfrac{1}{4}(x + y)^2$ cho ta $\dfrac{xy}{x + y} \le \dfrac{1}{4}(x + y)$. Áp dụng bất đẳng thức này, ta suy ra:
$$\frac{ab}{a + b} + \frac{bc}{b + c} + \frac{ca}{c + a} \le \frac{1}{4}(a + b + b + c + c + a) = \frac{a + b + c}{2}.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c$. Theo (1), ta phải có $4\sqrt{x} + 3 = 8\sqrt{x} + 1 = 2\sqrt{x} + 4$. Giải ra ta tìm được $x = \dfrac{1}{4}$ và đây là nghiệm duy nhất của phương trình đã cho.

*Nhận xét.* Do lỗi đánh máy ở đề đăng trong số 568, ở mẫu phân thức đầu tiên thiếu hệ số $3$ trước $\sqrt{x}$. Bản chất bài toán là bất đẳng thức $\dfrac{ab}{a + b} + \dfrac{bc}{b + c} + \dfrac{ca}{c + a} \le \dfrac{a + b + c}{2}$ với $a, b, c > 0$. — *Nguyễn Tiến Lâm*

### Bài T7/568

*Cho tam giác $ABC$ có độ dài ba cạnh $AB = c, BC = a, CA = b$ thỏa mãn $2b = a + c$ ($a < b < c$). Biết rằng $R \cdot r = 130$ (với $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp tam giác $ABC$). Tìm bộ ba số nguyên $(a, b, c)$ nhỏ nhất thỏa mãn điều kiện bài toán.*

**Lời giải.** Gọi $S, p$ lần lượt là diện tích và nửa chu vi của tam giác $ABC$. Sử dụng giả thiết $a + c = 2b$ (1) và $Rr = 130$ ta có:
$$S = pr = \frac{abc}{4R} \Leftrightarrow \frac{(a + b + c)r}{2} = \frac{abc}{4R} \Leftrightarrow \frac{3br}{2} = \frac{abc}{4R} \Leftrightarrow ac = 6Rr \Leftrightarrow ac = 780 \quad (2).$$
- *Cách 1 (Nguyễn Hoài Nhanh, Kiên Giang):* Do (1) và (2) nên $a$ và $c$ là nghiệm phương trình $x^2 - 2bx + 780 = 0$ (3). PT (3) có nghiệm $\Leftrightarrow \Delta' = b^2 - 780 \ge 0 \Leftrightarrow b \ge \sqrt{780} \approx 27{,}9$. Do $b \in \mathbb{N}^*$ nên $b \ge 28$. Xét $b = 28$, PT (3) thành $x^2 - 56x + 780 = 0 \Leftrightarrow x_1 = 26, x_2 = 30$. Do $a < b < c$ nên $a = 26, c = 30$. Thử lại bộ $(a, b, c) = (26, 28, 30)$ thỏa mãn bài toán.
- *Cách 2 (Đỗ Quang Anh, Hưng Yên):* Vì $a, b, c \in \mathbb{Z}^+$ và $a + c = 2b$ nên $a, c$ cùng tính chẵn lẻ, lại do (2) nên $a, c$ cùng chẵn. Đặt $a = 2m, c = 2n$ ($m < n$). Theo BĐT tam giác $a + b > c \Rightarrow 3m > n$. Từ $mn = 195$ suy ra $m^2 < 195 < 3m^2 \Rightarrow 8 < m < 14$, mà $m \in U(195)$ nên $m = 13, n = 15 \Rightarrow a = 26, c = 30, b = 28$.
- *Cách 3:* Phân tích $ac = 780 = 2^2 \cdot 3 \cdot 5 \cdot 13$ với $a, c$ chẵn và $a < b < c$, kiểm tra BĐT tam giác $a + b > c$ loại các bộ $(6, 68, 130)$, $(10, 44, 78)$, $(2, 196, 390)$, chỉ còn duy nhất $(26, 28, 30)$.

*Nhận xét.* Nhiều bạn từ Đồng Tháp, Long An, Kiên Giang, TP. Hồ Chí Minh, Thái Bình, Lâm Đồng, Sóc Trăng, Nghệ An có lời giải đúng. — *Trần Hữu Nam*

### Bài T8/568

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$. Đường tròn $(K)$ qua $B$ và tiếp xúc với $AI$ tại $I$, đường tròn $(L)$ qua $C$ và cùng tiếp xúc với $AI$ tại $I$. Biết rằng đường tròn $(K)$ cắt $AB$ tại điểm thứ hai là $P$ và đường tròn $(L)$ cắt $AC$ tại điểm thứ hai là $Q$. Chứng minh $BCQP$ vừa là tứ giác ngoại tiếp vừa là tứ giác nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/568">
</figure>

**Lời giải.** *(Theo bạn Nguyễn Tấn Nguyên Chương, Phú Yên).*
Vì hai đường tròn $(K)$ và $(L)$ cùng tiếp xúc với $AI$ tại $I$ nên $\overline{AP} \cdot \overline{AB} = AI^2 = \overline{AQ} \cdot \overline{AC}$. Suy ra tứ giác $BCQP$ là tứ giác nội tiếp.

Giả sử tiếp tuyến đi qua $P$ của đường tròn $(I)$ khác với $PB$ cắt $AC$ tại $Q'$. Ta có:
$$\widehat{Q'PB} = 2\widehat{BPI} = 2(\widehat{PAI} + \widehat{AIP}) = 180^\circ - \widehat{Q'CB}$$
nên tứ giác $BCQ'P$ nội tiếp. Do đó $Q'$ là giao điểm của $AC$ với đường tròn ngoại tiếp tam giác $BCP$, hay $Q \equiv Q'$, ta thu được tứ giác $BCQP$ ngoại tiếp đường tròn $(I)$.

Vậy tứ giác $BCPQ$ vừa là tứ giác ngoại tiếp, vừa là tứ giác nội tiếp (đpcm).

*Nhận xét.* Ngoài bạn Chương, nhiều bạn ở Hưng Yên, Thái Bình, Thừa Thiên Huế, Gia Lai, Lâm Đồng, Đồng Tháp, Bà Rịa – Vũng Tàu, Long An, Kiên Giang, TP. Hồ Chí Minh cũng có lời giải đúng. — *Hồ Quang Vinh*

### Bài T9/568

*Cho các số thực $x, y, z$ thỏa mãn $xy + yz + zx = 1$. Tìm hệ thức liên hệ giữa hai số dương $a$ và $b$ để biểu thức $P = a(x^2 + y^2) + bz^2$ đạt giá trị nhỏ nhất bằng $2024$.*

**Lời giải.** Với $c$ là một số thực dương nhỏ hơn $a$ (sẽ chọn sau), áp dụng bất đẳng thức $m^2 + n^2 \ge 2mn$ ta có:
$$P = (a - c)(x^2 + y^2) + \left(cx^2 + \frac{b}{2} z^2\right) + \left(cy^2 + \frac{b}{2} z^2\right) \ge 2(a - c)xy + 2xz\sqrt{\frac{bc}{2}} + 2yz\sqrt{\frac{bc}{2}}.$$
Ta cần chọn $c$ sao cho $a - c = \sqrt{\dfrac{bc}{2}}$ hay $(a - c)^2 = \dfrac{bc}{2}$, tức $c$ là nghiệm của phương trình bậc hai $2c^2 - (4a + b)c + 2a^2 = 0$. Chọn nghiệm:
$$c = \frac{4a + b - \sqrt{8ab + b^2}}{4} = a - \frac{\sqrt{8ab + b^2} - b}{4} < a.$$
Khi đó $P \ge 2(a - c)(xy + yz + zx) = 2(a - c)$. Dấu bằng xảy ra khi $x = y$ và $\sqrt{c}x = \sqrt{\dfrac{b}{2}} z$ hay $z = \sqrt{\dfrac{2c}{b}} x$. Thay vào giả thiết ta được $x^2\left(1 + \sqrt{\dfrac{8c}{b}}\right) = 1$, tìm được $x = y = \sqrt{\dfrac{\sqrt{b}}{\sqrt{b} + \sqrt{8c}}}$, $z = \sqrt{\dfrac{2c}{b + \sqrt{8bc}}}$.

Biểu thức $P$ đạt giá trị nhỏ nhất bằng $2024$ khi và chỉ khi $2(a - c) = 2024$:
$$\Leftrightarrow \frac{\sqrt{8ab + b^2} - b}{4} = 1012 \Leftrightarrow \sqrt{8ab + b^2} = b + 4048 \Leftrightarrow 8ab + b^2 = b^2 + 8096b + 4048^2 \Leftrightarrow a = 1012\left(1 + \frac{2024}{b}\right).$$

*Nhận xét.* Nhiều bạn ở Phú Yên, TP. Hồ Chí Minh, Lâm Đồng, Nghệ An, Long An có lời giải đúng theo các hướng đại số, lượng giác hoặc Cauchy–Schwarz. — *Hoàng Ngọc Minh*

### Bài T10/568

*Tìm tất cả các bộ số nguyên không âm $(a, b, c)$ sao cho $\lfloor \sqrt{an + b} \rfloor = \lfloor \sqrt{n} + \sqrt{n + c} \rfloor$ $(1)$ với mọi số nguyên không âm $n$, trong đó ký hiệu $[x]$ (hay $\lfloor x \rfloor$) là số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** *(Dựa theo lời giải của tác giả).* Từ giả thiết suy ra $\sqrt{n} + \sqrt{n + c} - 1 < \sqrt{an + b} < \sqrt{n} + \sqrt{n + c} + 1 \Rightarrow 1 + \sqrt{1 + \dfrac{c}{n}} - \dfrac{1}{\sqrt{n}} < \sqrt{a + \dfrac{b}{n}} < 1 + \sqrt{1 + \dfrac{c}{n}} + \dfrac{1}{\sqrt{n}}$.

Cho $n \to \infty$ ta suy ra $\sqrt{a} = 2 \Rightarrow a = 4$. Khi đó $[\sqrt{4n + b}] = [\sqrt{n} + \sqrt{n + c}]$ với mọi $n \in \mathbb{N}$. Cho $n$ lần lượt bằng $0, 1, 4$ ta được $[\sqrt{b}] = [\sqrt{c}] = k$, $[\sqrt{b + 4}] = 1 + [\sqrt{c + 1}]$, $[\sqrt{b + 16}] = 2 + [\sqrt{c + 4}]$ với $k \in \mathbb{N}$.
- Nếu $c = 0$ thì $[\sqrt{b}] = 0$ nên $b = 0$ (thỏa mãn).
- Nếu $c \ge 1$ thì $k \ge 1$, $k^2 \le b, c \le (k + 1)^2 - 1$ và $k < \sqrt{c + 4} < k + 2$, nên $[\sqrt{c + 4}] \in \{k, k + 1\}$.
  - *TH1:* $[\sqrt{c + 4}] = k + 1 \Rightarrow [\sqrt{b + 16}] = k + 3 \Rightarrow b + 16 \ge (k + 3)^2 \Rightarrow (k + 1)^2 - 1 + 16 > (k + 3)^2 \Rightarrow 4k < 7 \Rightarrow k = 1$, $1 \le b, c \le 3$. Từ $5 \le b + 4 \le 7 \Rightarrow [\sqrt{c + 1}] = 1 \Rightarrow c \in \{1, 2\}$. Kiểm tra trực tiếp được 6 bộ $(4, 1, 1); (4, 2, 1); (4, 3, 1); (4, 1, 2); (4, 2, 2); (4, 3, 2)$.
  - *TH2:* $[\sqrt{c + 4}] = k \Rightarrow [\sqrt{b + 16}] = k + 2 \Rightarrow 2k < 12 \Rightarrow k \in \{1, 2, 3, 4, 5, 6\}$. Với $k = 1$ loại; với $k = 2$ có $c = 4$, $b \in \{5, 6, 7, 8\}$, thử thấy $b \in \{5, 6, 7\}$ thỏa mãn (với $b = 8$ sai tại $n = 2$), được 3 bộ $(4, 5, 4); (4, 6, 4); (4, 7, 4)$. Với $k = 3, 4, 5, 6$ đẳng thức (1) lần lượt không xảy ra tại $n = 12, 6, 7, 8$.

*Kết luận:* Có 10 bộ $(a, b, c)$ thỏa mãn: $(4, 0, 0); (4, 1, 1); (4, 2, 1); (4, 3, 1); (4, 1, 2); (4, 2, 2); (4, 3, 2); (4, 5, 4); (4, 6, 4); (4, 7, 4)$.

*Nhận xét.* Chỉ có duy nhất một bạn tham gia giải nhưng mới tìm được 4 bộ. — *Đặng Hùng Thắng*

### Bài T11/568

*Cho dãy số $(x_n)$ xác định như sau:*
$$\begin{cases} x_1 = a > 0 \\ x_{n + 1} = x_n + \dfrac{x_n^2}{n^2}, \quad \forall n \in \mathbb{N}^* \end{cases} \quad (1).$$
*Tìm tất cả các giá trị của $a$ để dãy $(x_n)$ hội tụ.*

**Lời giải.** Để ý rằng $x_{n + 1} - x_n > 0$ với mọi $n \in \mathbb{N}^*$ nên $(x_n)$ là dãy đơn điệu tăng. Ta chứng minh bằng quy nạp:
$$x_n + n^2 \ge n(n + 1)\sqrt{a}, \quad \forall n \in \mathbb{N}^* \quad (2).$$
Với $n = 1$ thì $x_1 + 1 \ge 2\sqrt{x_1} = 2\sqrt{a}$. Giả sử (2) đúng với $n \in \mathbb{N}^*$, khi đó:
$$x_{n + 1} + (n + 1)^2 = (x_n + n^2) + \frac{x_n^2}{n^2} + 1 + 2n \ge n(n + 1)\sqrt{a} + 2\frac{x_n}{n} + 2n = n(n + 1)\sqrt{a} + \frac{2}{n}(x_n + n^2)$$
$$\ge n(n + 1)\sqrt{a} + \frac{2}{n}[n(n + 1)\sqrt{a}] = (n + 1)(n + 2)\sqrt{a}.$$
Suy ra (2) đúng với mọi $n \in \mathbb{N}^*$. Từ (2) suy ra khi $a \ge 1$ thì $x_n \ge n$ và dãy $(x_n)$ phân kỳ.

Xét $0 < a < 1$. Từ (1) và (2) suy ra:
$$\frac{1}{x_k} - \frac{1}{x_{k + 1}} = \frac{1}{x_k + k^2} \le \frac{1}{k(k + 1)\sqrt{a}} = \left(\frac{1}{k} - \frac{1}{k + 1}\right)\frac{1}{\sqrt{a}}, \quad k = 1, 2, \dots$$
Lấy tổng từ $k = 1$ đến $n$ được $\dfrac{1}{x_1} - \dfrac{1}{x_{n + 1}} \le \left(1 - \dfrac{1}{n + 1}\right)\dfrac{1}{\sqrt{a}}$, hay $\dfrac{1}{x_{n + 1}} > \dfrac{1}{a} - \dfrac{1}{\sqrt{a}}$, suy ra $x_{n + 1} < \dfrac{a\sqrt{a}}{\sqrt{a} - a}$. Vậy dãy $(x_n)$ bị chặn trên và đơn điệu tăng nên hội tụ.

*Kết luận:* Dãy $(x_n)$ hội tụ khi và chỉ khi $0 < a < 1$.

*Nhận xét.* Đa số các bạn gửi bài từ Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh, Kiên Giang, Nghệ An, Long An, Quảng Bình đều cho kết quả đúng. — *Nguyễn Văn Mậu*

### Bài T12/568

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $M$ là điểm chính giữa của cung $BC$ không chứa $A$, $K$ là điểm bất kỳ trên $AM$. Gọi $(U), (V)$ lần lượt là đường tròn ngoại tiếp các tam giác $ABK$ và $ACK$; $P, Q$ theo thứ tự là giao điểm thứ hai của $BK, CK$ và $(O)$. $N$ là giao điểm của $QU$ và $PV$. $S$ là giao điểm của $PQ$ và $UV$. Chứng minh rằng:*
*a) $N$ là điểm chính giữa của cung $BC$ chứa $A$.*
*b) $SK$ song song với $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/568">
</figure>

**Lời giải.**
a) Gọi $N'$ là trung điểm cung $\overparen{BC}$ chứa $A$. Dễ thấy:
$$(UB, UK) \equiv 2(AB, AK) \equiv (AB, AC) \equiv (QB, QC) \equiv (QB, QK) \pmod{\pi}.$$
Do đó bốn điểm $B, K, Q, U$ cùng thuộc một đường tròn. Chú ý $UB = UK$ suy ra $QU$ là một trong hai phân giác của góc $(QB, QK)$, tức là của góc $(QB, QC)$. Do đó hoặc $QU$ đi qua $N'$ hoặc $QU$ đi qua $M$ (1).

Dễ thấy $(\overrightarrow{UB}, \overrightarrow{UK}) \equiv 2(AB, AK) \equiv (\overrightarrow{AB}, \overrightarrow{AC}) \equiv (\overrightarrow{N'B}, \overrightarrow{N'C}) \pmod{2\pi}$, nên $\triangle UBK$ và $\triangle N'BC$ đồng dạng cùng hướng (2). Giả sử $QU$ đi qua $M$, từ (2) ta có $0 \equiv (QU, QM) \equiv (QU, QK) + (QK, QM) \equiv (BU, BK) + (QC, QM) \equiv (BN', BC) + (BC, BM) \equiv (BN', BM) \equiv \dfrac{\pi}{2} \pmod{\pi}$ (mâu thuẫn). Do đó $QU$ không thể đi qua $M$, suy ra $QU$ đi qua $N'$. Tương tự $PV$ cũng đi qua $N'$. Vậy $N = QU \cap PV = N'$ (đpcm).

b) Gọi $S'$ là giao điểm của $PQ$ và tiếp tuyến với $(O)$ tại $A$. Đương nhiên $\triangle ONA$ cân tại $O$. Dễ thấy $UV \perp AK$; $UO \perp AB$; $VO \perp AC$. Do đó $(UV, UO) \equiv (AK, AB) \equiv -(AK, AC) \equiv -(VU, VO) \pmod{\pi}$, nên $\triangle OUV$ cân tại $O$. Vì $NA \perp MA$, $UV \perp MA$ nên $NA \parallel UV$. Vậy $NA$ và $UV$ có đường trung trực chung $d$ ($d$ đi qua $O$ và vuông góc với $NA, UV$), suy ra $O, U, A$ là ảnh đối xứng của $O, V, N$ qua $d$.

Chú ý $(AS', AO) \equiv \dfrac{\pi}{2} \equiv (PM, PN) \pmod{\pi}$ và $N, P, V$ thẳng hàng, suy ra:
$$(AS', AU) \equiv (AS', AO) + (AO, AU) \equiv (PM, PN) - (NO, NV) \equiv (PM, PN) + (NP, NM) \equiv (PM, NM) \equiv (PQ, NQ) \equiv (QS', QU) \pmod{\pi}.$$
Do đó $A, S', U, Q$ cùng thuộc một đường tròn; tương tự $A, S', V, P$ cùng thuộc một đường tròn. Suy ra:
$$(S'U, S'V) \equiv (S'U, S'A) + (S'A, S'V) \equiv (QU, QA) + (PA, PV) \equiv (QU, PV) + (PA, QA) \equiv (QN, PN) + (PN, QN) \equiv 0 \pmod{\pi}.$$
Nghĩa là $S' \in UV$, vậy $S = PQ \cap UV = S'$ thuộc tiếp tuyến tại $A$ của $(O)$. Chú ý $A, K$ đối xứng nhau qua $UV$; $UV \perp AM$; $SA \perp AO$; $BC \perp MO$ và $OA = OM$, suy ra:
$$(SK, BC) \equiv (SK, UV) + (UV, BC) \equiv (UV, SA) + (AM, MO) \equiv (AM, AO) + (AO, AM) \equiv 0 \pmod{\pi}.$$
Nói cách khác $SK \parallel BC$.

*Nhận xét.* Cần bổ sung giả thiết $K$ không phải tâm đường tròn nội tiếp $\triangle ABC$. Cái khó của bài toán là lời giải không phụ thuộc hình vẽ. Bốn bạn tham gia gửi bài đến từ Phú Thọ, Nam Định, Gia Lai. — *Nguyễn Minh Hà*

### Bài L1/568

*Hai bình cách nhiệt hình trụ giống nhau, bình thứ nhất đựng nước ở nhiệt độ $t_1 = 5^\circ\text{C}$, bình thứ hai đựng nước đá, cùng tới độ cao $h = 20\text{ cm}$. Người ta rót hết nước ở bình 1 vào bình 2. Khi có cân bằng nhiệt, mực nước trong bình dâng cao thêm $\Delta h = 0{,}3\text{ cm}$ so với lúc vừa rót xong nước. Xác định nhiệt độ ban đầu của nước đá. Biết nhiệt dung riêng của nước $c_1 = 4200\text{ J/kg.K}$, nhiệt dung riêng của nước đá $c_2 = 2000\text{ J/kg.K}$, nhiệt nóng chảy của nước đá $\lambda = 3{,}4 \cdot 10^5\text{ J/kg}$. Khối lượng riêng của nước và nước đá lần lượt là $D_1 = 1000\text{ kg/m}^3$ và $D_2 = 900\text{ kg/m}^3$.*

**Lời giải.** Mực nước dâng lên chứng tỏ có một lượng nước bị đông đặc. Gọi $x$ là chiều cao của lượng nước đó. Sau khi đông đặc, nó có chiều cao $x + \Delta h$ nhưng khối lượng vẫn không đổi:
$$Sx D_1 = S(x + \Delta h) D_2 \quad (S: \text{diện tích đáy bình}) \Rightarrow x = \frac{D_2 \cdot \Delta h}{D_1 - D_2} = 2{,}7\text{ cm}.$$
Phương trình cân bằng nhiệt: $c_1 S h D_1 (t_1 - 0) + \lambda S x D_1 = c_2 S h D_2 (0 - t_2)$. Từ đó:
$$t_2 = -\frac{c_1 h D_1 t_1 + \lambda x D_1}{c_2 h D_2} = -\frac{4200 \cdot 0{,}2 \cdot 1000 \cdot 5 + 3{,}4 \cdot 10^5 \cdot 0{,}027 \cdot 1000}{2000 \cdot 0{,}2 \cdot 900} \approx -37{,}2^\circ\text{C}.$$

*Nhận xét.* Chúc mừng hai bạn có lời giải đúng: Phan Trung Hiếu (Thái Bình), Hoàng Ngọc Gia Huy (Thừa Thiên Huế). — *Nguyễn Xuân Quang*

### Bài L2/568

*Một học sinh quấn một máy biến áp với dự định số vòng dây của cuộn sơ cấp gấp hai lần số vòng dây của cuộn thứ cấp. Do sơ suất nên cuộn thứ cấp bị thiếu một số vòng dây. Muốn xác định số vòng dây thiếu để quấn tiếp thêm vào cuộn thứ cấp cho đủ, học sinh này đặt vào hai đầu cuộn sơ cấp một điện áp xoay chiều có giá trị hiệu dụng không đổi, rồi dùng vôn kế xác định tỉ số điện áp ở cuộn thứ cấp để hở và cuộn sơ cấp. Lúc đầu tỉ số điện áp bằng $0{,}43$. Sau khi quấn thêm vào cuộn thứ cấp $24$ vòng dây thì tỉ số điện áp bằng $0{,}45$. Bỏ qua mọi hao phí trong máy biến áp, để được máy biến áp đúng như dự định, học sinh này phải quấn tiếp vào cuộn thứ cấp bao nhiêu vòng dây?*

**Lời giải.** Gọi số vòng cuộn sơ cấp là $N_1$ và số vòng cuộn thứ cấp ban đầu là $N_2$. Ta có:
$$\begin{cases} \dfrac{N_2}{N_1} = 0{,}43 \\ \dfrac{N_2 + 24}{N_1} = 0{,}45 \end{cases} \Rightarrow \begin{cases} N_1 = 1200 \\ N_2 = 516. \end{cases}$$
Theo đề bài, số vòng cuộn thứ cấp cần có là $N_3 = \dfrac{N_1}{2} = \dfrac{1200}{2} = 600$ vòng. Do đó số vòng cần bổ sung là $\Delta N = 600 - 516 = 84$ vòng. Nhưng học sinh này trước đó đã quấn $24$ vòng rồi nên chỉ cần quấn thêm $84 - 24 = 60$ vòng nữa.

*Nhận xét.* Chúc mừng các bạn ở TP. Hồ Chí Minh, Đồng Tháp, Cần Thơ, Thừa Thiên Huế có lời giải đúng. — *Đinh Thị Thái Quỳnh*
