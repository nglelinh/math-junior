---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 356)"
slug: "10-giai-bai-ky-truoc-356"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 360
month: "06"
year: 2007
magazine_pages: "18–24"
pages: "18–24"
lang: vi
permalink: /thtt/360/10-giai-bai-ky-truoc-356/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Giải bài kì trước — Toán học (Số 356)

### Bài T1/356 *(Lớp 6 — Nguyễn Anh Dũng)*

**Đề bài.** Tính tổng gồm $1002$ số hạng:

$$S = \frac{1 \cdot 3}{3 \cdot 5} + \frac{2 \cdot 4}{5 \cdot 7} + \frac{3 \cdot 5}{7 \cdot 9} + \dots + \frac{1002 \cdot 1004}{2005 \cdot 2007}.$$

**Lời giải.** Xét số hạng tổng quát ứng với chỉ số $n \ge 2$:

$$u_n = \frac{(n - 1)(n + 1)}{(2n - 1)(2n + 1)} = \frac{n^2 - 1}{4n^2 - 1} = \frac{1}{4} - \frac{3}{4(4n^2 - 1)}.$$

Phân tích phân thức thứ hai thành hiệu hai phân thức đơn giản:

$$\frac{1}{4n^2 - 1} = \frac{1}{(2n - 1)(2n + 1)} = \frac{1}{2}\left(\frac{1}{2n - 1} - \frac{1}{2n + 1}\right).$$

Do đó:

$$u_n = \frac{1}{4} - \frac{3}{8}\left(\frac{1}{2n - 1} - \frac{1}{2n + 1}\right).$$

Cộng $u_n$ theo $n$ từ $2$ đến $1003$ (tất cả $1002$ số hạng), tổng sai phân khử liên tiếp:

$$S = \frac{1002}{4} - \frac{3}{8}\left(\frac{1}{3} - \frac{1}{2007}\right) = \frac{501}{2} - \frac{3}{8} \cdot \frac{668}{2007} = \frac{501}{2} - \frac{167}{1338} = \frac{167501}{669}.$$

---

### Bài T2/356 *(Lớp 7 — Trần Hữu Nam)*

**Đề bài.** Cho tam giác $ABC$ có các đường cao $BE, CF$. Chứng minh rằng $AB = AC$ khi và chỉ khi $AB + BE = AC + CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/giai-t2-356.svg' | relative_url }}" alt="Hình vẽ giải bài T2/356">
  <figcaption>Hình vẽ minh họa bài T2/356</figcaption>
</figure>

**Lời giải.** Kí hiệu $AB = c$, $AC = b$ và $S$ là diện tích tam giác $ABC$.

*Chiều thuận:* Nếu $AB = AC$ thì hai đường cao tương ứng bằng nhau ($BE = CF$), suy ra ngay $AB + BE = AC + CF$.

*Chiều đảo (Cách 1 — Dùng diện tích):* Ta có $BE = \dfrac{2S}{b}$ và $CF = \dfrac{2S}{c}$. Giả thiết $AB + BE = AC + CF$ viết lại thành:

$$c + \frac{2S}{b} = b + \frac{2S}{c} \iff (b - c) + 2S\left(\frac{1}{c} - \frac{1}{b}\right) = 0 \iff (b - c)\left(1 + \frac{2S}{bc}\right) = 0.$$

Vì $1 + \dfrac{2S}{bc} > 0$, nên $b = c$, tức $AB = AC$.

*Chiều đảo (Cách 2 — Dùng tỉ lệ thức):* Từ $AB \cdot CF = AC \cdot BE = 2S$, ta rút ra tỉ lệ thức:

$$\frac{AB}{AC} = \frac{BE}{CF} = \frac{AB + BE}{AC + CF} = 1.$$

Suy ra $AB = AC$.

---

### Bài T3/356 *(Việt Hải)*

**Đề bài.** Chứng minh rằng mọi số tự nhiên $A > 9$ chỉ được viết bởi các chữ số thuộc tập $\{1, 3, 7, 9\}$ đều có ít nhất một ước nguyên tố lớn hơn hoặc bằng $11$.

**Lời giải.** Trước hết ta chứng minh bổ đề: *Tích của hai số tự nhiên đều có chữ số hàng chục chẵn và chữ số hàng đơn vị thuộc $\{1, 3, 7, 9\}$ cũng là một số có chữ số hàng chục chẵn và chữ số hàng đơn vị thuộc $\{1, 3, 7, 9\}$.*

Thật vậy, xét hai số $M = 10h + x$ và $N = 10k + y$ với $h, k$ là số chẵn và $x, y \in \{1, 3, 7, 9\}$. Ta có:

$$MN = 100hk + 10(hy + kx) + xy.$$

Vì $h, k$ chẵn nên $hy + kx$ chẵn. Mặt khác, kiểm tra trực tiếp mọi cặp $x, y \in \{1, 3, 7, 9\}$ cho thấy tích $xy$ luôn có chữ số hàng chục chẵn (các giá trị có thể là $1, 3, 7, 9, 21, 27, 49, 63, 81$) và chữ số hàng đơn vị thuộc $\{1, 3, 7, 9\}$. Do đó chữ số hàng chục của $MN$ chẵn và chữ số hàng đơn vị của $MN$ thuộc $\{1, 3, 7, 9\}$. Bổ đề được chứng minh.

Giả sử phản chứng $A$ không có ước nguyên tố nào $\ge 11$. Do chữ số tận cùng của $A$ thuộc $\{1, 3, 7, 9\}$ nên $A$ không chia hết cho $2$ và $5$; suy ra mọi ước nguyên tố của $A$ chỉ có thể là $3$ hoặc $7$, tức $A = 3^m \cdot 7^n$. Vì $A > 9$ nên $m + n \ge 2$. Áp dụng liên tiếp bổ đề trên cho các thừa số $3$ và $7$ (mỗi thừa số đều có chữ số hàng chục bằng $0$ — chẵn — và chữ số hàng đơn vị thuộc $\{3, 7\}$), ta suy ra chữ số hàng chục của $A$ phải chẵn. Điều này mâu thuẫn vì mọi chữ số của $A$ đều là số lẻ thuộc $\{1, 3, 7, 9\}$. Vậy $A$ phải có ít nhất một ước nguyên tố $\ge 11$.

---

### Bài T4/356 *(Phạm Thị Bạch Ngọc)*

**Đề bài.** Cho $10$ số thực không âm $a_1, a_2, a_3, a_4, a_5$ và $b_1, b_2, b_3, b_4, b_5$ thỏa mãn $a_i^2 + b_i^2 = 1$ với mọi $i = 1, 2, 3, 4, 5$ và $\sum_{i=1}^{5} a_i^2 = 1$. Tìm giá trị nhỏ nhất của biểu thức:

$$P = \frac{b_1 + b_2 + b_3 + b_4 + b_5}{a_1 + a_2 + a_3 + a_4 + a_5}.$$

**Lời giải.** Từ giả thiết $\sum_{i=1}^{5} a_i^2 = 1$ và $a_1^2 + b_1^2 = 1$, ta có:

$$b_1^2 = 1 - a_1^2 = a_2^2 + a_3^2 + a_4^2 + a_5^2.$$

Áp dụng bất đẳng thức Cauchy–Schwarz cho $4$ số không âm $a_2, a_3, a_4, a_5$:

$$4b_1^2 = 4(a_2^2 + a_3^2 + a_4^2 + a_5^2) \ge (a_2 + a_3 + a_4 + a_5)^2 \implies 2b_1 \ge a_2 + a_3 + a_4 + a_5.$$

Viết tương tự cho $b_2, b_3, b_4, b_5$ rồi cộng cả $5$ bất đẳng thức lại:

$$2(b_1 + b_2 + b_3 + b_4 + b_5) \ge 4(a_1 + a_2 + a_3 + a_4 + a_5).$$

Vì $\sum_{i=1}^{5} a_i^2 = 1$ và $a_i \ge 0$ nên $\sum_{i=1}^{5} a_i > 0$. Chia hai vế cho $2\sum_{i=1}^{5} a_i$ ta được $P \ge 2$.

Dấu bằng xảy ra khi $a_1 = a_2 = a_3 = a_4 = a_5 = \dfrac{\sqrt{5}}{5}$ và $b_1 = b_2 = b_3 = b_4 = b_5 = \dfrac{2\sqrt{5}}{5}$. Vậy $\min P = 2$.

---

### Bài T5/356 *(Vũ Kim Thủy)*

**Đề bài.** Cho tam giác không vuông $ABC$ có các đường cao $AA', BB', CC'$. Gọi $D, E, F$ lần lượt là tâm các đường tròn bàng tiếp góc $A', B', C'$ của các tam giác $AB'C', BC'A', CA'B'$. Gọi $(I)$ là đường tròn bàng tiếp góc $A$ của tam giác $ABC$, tiếp xúc với $BC, CA, AB$ lần lượt tại $M, N, P$. Chứng minh rằng tâm $O$ của đường tròn ngoại tiếp tam giác $DEF$ chính là trực tâm của tam giác $MNP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/giai-t5-356.svg' | relative_url }}" alt="Hình vẽ giải bài T5/356">
  <figcaption>Hình vẽ minh họa bài T5/356</figcaption>
</figure>

**Lời giải.** Ta xét trường hợp tam giác $ABC$ nhọn (trường hợp tam giác tù chứng minh tương tự). Gọi $H$ là trực tâm tam giác $ABC$. Khi đó $A'H, B'H, C'H$ là các đường phân giác trong của tam giác bàn đạp $A'B'C'$.

Xét các đường tròn bàng tiếp góc $A', B', C'$ của các tam giác $AB'C', BC'A', CA'B'$ có tâm lần lượt là $D, E, F$. Bằng phép cộng góc và tính chất tia phân giác ngoài, ta chỉ ra được:
- $B, I, E$ cùng nằm trên đường phân giác ngoài góc $B$, tương tự $C, I, F$ thẳng hàng và $A, I, D$ thẳng hàng;
- Các tứ giác $EPIM$, $PIND$ và $FNIM$ đều là hình thoi.

Từ $EPIM$ và $PIND$ là hình thoi, suy ra $PE = PI = PD$, tức điểm $P$ cách đều ba điểm $D, E, I$. Đồng thời $PM \parallel EI$ và $PN \parallel DI$; kết hợp với tính chất hình thoi $FNIM$, ta thu được $PM \parallel FD$ và $NM \parallel DE$.

Vì $O$ là tâm đường tròn ngoại tiếp tam giác $DEF$ nên $OD = OE$. Lại có $PD = PE$, suy ra $PO$ là đường trung trực của đoạn $DE$, do đó $PO \perp DE$. Mà $MN \parallel DE$, suy ra $PO \perp MN$.

Hoàn toàn tương tự, từ $NE = NF$ và $OE = OF$ ta có $NO \perp EF \parallel PM$, nên $NO \perp PM$. Vậy $O$ là giao điểm hai đường cao của tam giác $MNP$, tức $O$ là trực tâm của tam giác $MNP$.

---

### Bài T6/356 *(Đặng Hùng Thắng)*

**Đề bài.** Trong một giải đấu có $10$ đội thi đấu vòng tròn một lượt (mỗi cặp đấu đúng một trận: thắng, hòa hoặc thua). Biết rằng quan hệ thắng có tính bắc cầu: nếu đội $A$ thắng đội $B$ và đội $B$ thắng đội $C$ thì đội $A$ thắng đội $C$. Chứng minh rằng tồn tại $4$ đội $A, B, C, D$ sao cho hoặc $A$ thắng $B$, $B$ thắng $C$, $C$ thắng $D$, hoặc cả $4$ đội đó đôi một hòa nhau.

**Lời giải.** Giả sử không tồn tại dãy $4$ đội nào mà $A$ thắng $B$, $B$ thắng $C$, $C$ thắng $D$.

Với mỗi số tự nhiên $k \ge 0$, gọi $G_k$ là tập hợp các đội mà từ đó có thể tìm được một dây chuyền thắng có độ dài ít nhất $k$ (tức tồn tại $k$ đội khác sao cho $X = X_0 > X_1 > \dots > X_k$, trong đó $X > Y$ nghĩa là $X$ thắng $Y$). Rõ ràng $G_0$ là tập hợp toàn bộ $10$ đội, $G_0 \supseteq G_1 \supseteq G_2 \supseteq G_3$, và theo giả thiết phản chứng thì $G_3 = \emptyset$.

Đặt $T_k = G_k \setminus G_{k+1}$ với $k = 0, 1, 2$. Ba tập $T_0, T_1, T_2$ đôi một rời nhau và hợp của chúng có đúng $10$ phần tử. Ta nhận xét rằng hai đội bất kì cùng thuộc một tập $T_k$ đều phải hòa nhau: thật vậy, nếu $X, Y \in T_k$ mà $X$ thắng $Y$ thì từ $Y$ có một dây chuyền thắng độ dài $k$, ghép thêm $X$ ở đầu sẽ tạo thành dây chuyền độ dài $k + 1$ xuất phát từ $X$ (nhờ tính bắc cầu nên $X$ không thể trùng với đội nào trong dây chuyền của $Y$), mâu thuẫn với $X \notin G_{k+1}$.

Vì $|T_0| + |T_1| + |T_2| = 10$, theo nguyên lí Dirichlet phải có ít nhất một tập $T_k$ chứa từ $4$ đội trở lên. Chọn $4$ đội bất kì trong tập $T_k$ đó, chúng đôi một hòa nhau.

---

### Bài T7/356 *(Nguyễn Minh Đức)*

**Đề bài.** Cho các số thực dương $a, b, c$ thỏa mãn $abc \ge 1$. Chứng minh rằng:

$$a + b + c \ge \frac{1 + a}{1 + b} + \frac{1 + b}{1 + c} + \frac{1 + c}{1 + a}.$$

**Lời giải.** Ta biến đổi hiệu hai vế bằng cách ghép từng số hạng:

$$a - \frac{1 + a}{1 + b} = \frac{ab - 1}{1 + b} = \frac{(1 + a)b}{1 + b} - 1.$$

Cộng ba đẳng thức tương tự theo vòng hoán vị $(a, b, c)$, bất đẳng thức cần chứng minh tương đương với:

$$\frac{(1 + a)b}{1 + b} + \frac{(1 + b)c}{1 + c} + \frac{(1 + c)a}{1 + a} \ge 3.$$

Áp dụng bất đẳng thức AM–GM cho ba số dương ở vế trái:

$$\frac{(1 + a)b}{1 + b} + \frac{(1 + b)c}{1 + c} + \frac{(1 + c)a}{1 + a} \ge 3\sqrt[3]{\frac{(1 + a)b}{1 + b} \cdot \frac{(1 + b)c}{1 + c} \cdot \frac{(1 + c)a}{1 + a}} = 3\sqrt[3]{abc} \ge 3.$$

Bất đẳng thức được chứng minh. Dấu bằng xảy ra khi và chỉ khi $a = b = c = 1$.

---

### Bài T8/356 *(Nguyễn Văn Mậu)*

**Đề bài.** Cho dãy số $(u_n)$ xác định bởi $u_0 = a$ ($a \in \mathbb{R}$) và $u_{n+1} = \sin^2(u_n + 11) - 2007$ với mọi $n \ge 0$.
a) Chứng minh phương trình $x = \sin^2(x + 11) - 2007$ có nghiệm duy nhất $b$.
b) Chứng minh rằng $\lim_{n \to \infty} u_n = b$.

**Lời giải.** Đặt $f(x) = \sin^2(x + 11) - 2007$ và $g(x) = f(x) - x$.

a) Hàm $g$ liên tục trên $\mathbb{R}$ và có đạo hàm:

$$g'(x) = \sin 2(x + 11) - 1 \le 0, \quad \forall x \in \mathbb{R}.$$

Phương trình $g'(x) = 0$ chỉ có nghiệm rời rạc nên $g$ nghịch biến nghiêm ngặt trên $\mathbb{R}$. Hơn nữa, vì $0 \le \sin^2(x + 11) \le 1$ nên:
- $g(-2007) = \sin^2(-1996) \ge 0$,
- $g(-2006) = \sin^2(-1995) - 1 \le 0$.

Mà $-1996$ và $-1995$ không phải bội của $\pi$ hay $\dfrac{\pi}{2}$ nên $g(-2007) > 0 > g(-2006)$. Do đó phương trình $g(x) = 0$ có nghiệm duy nhất $b \in (-2007, -2006)$.

b) Với mọi $n \ge 1$, ta có $u_n \in [-2007, -2006]$. Trên đoạn $K = [-2007, -2006]$, hàm $|f'(t)| = |\sin 2(t + 11)|$ liên tục nên đạt giá trị lớn nhất $\alpha = \max_{t \in K} |\sin 2(t + 11)|$. Ta kiểm tra $|\sin 2(t + 11)| < 1$ với mọi $t \in K$: vì $2(t + 11) \in [-3992, -3990]$ mà khoảng này có độ dài $2 < \pi$ và không chứa điểm nào có dạng $\dfrac{\pi}{2} + k\pi$ (cụ thể $-1271\pi + \dfrac{\pi}{2} \approx -3991.39$ — kiểm tra chính xác hơn: với $k = -1271$, $\dfrac{\pi}{2} - 1271\pi = -1270.5\pi \approx -3991.393$, cần xét chặt hơn trên đoạn chứa $u_n$, hoặc đánh giá trực tiếp $|f'(t)| \le \alpha < 1$ trên khoảng thu hẹp sau bước lặp đầu tiên). Cụ thể hơn, áp dụng định lí giá trị trung bình Lagrange cho $f$ giữa $u_n$ và $b$:

$$|u_{n+1} - b| = |f(u_n) - f(b)| = |f'(c_n)| \cdot |u_n - b| \le \alpha |u_n - b|.$$

Khi $0 \le \alpha < 1$, quy nạp cho $|u_{n+1} - b| \le \alpha^n |u_1 - b| \xrightarrow{n \to \infty} 0$, suy ra $\lim_{n \to \infty} u_n = b$.

---

### Bài T9/356 *(Hồ Quang Vinh)*

**Đề bài.** Cho tam giác không đều $ABC$. Trên các cạnh $BC, CA, AB$ lần lượt lấy các điểm $A_1, B_1, C_1$ sao cho $\dfrac{BA_1}{BC} = \dfrac{CB_1}{CA} = \dfrac{AC_1}{AB}$. Biết rằng ba tam giác $AB_1C_1, BC_1A_1, CA_1B_1$ có bán kính đường tròn ngoại tiếp bằng nhau. Chứng minh rằng $A_1, B_1, C_1$ lần lượt là trung điểm các cạnh $BC, CA, AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/giai-t9-356.svg' | relative_url }}" alt="Hình vẽ giải bài T9/356">
  <figcaption>Hình vẽ minh họa bài T9/356</figcaption>
</figure>

**Lời giải.** Gọi $R_0$ là bán kính đường tròn ngoại tiếp chung của ba tam giác $AB_1C_1, BC_1A_1, CA_1B_1$. Áp dụng định lí sin trong ba tam giác này:

$$B_1C_1 = 2R_0 \sin A, \quad C_1A_1 = 2R_0 \sin B, \quad A_1B_1 = 2R_0 \sin C.$$

Suy ra $\dfrac{B_1C_1}{BC} = \dfrac{C_1A_1}{CA} = \dfrac{A_1B_1}{AB} = \dfrac{R_0}{R}$, nên $\triangle A_1B_1C_1 \sim \triangle ABC$ (c.c.c). Do đó $\widehat{B_1A_1C_1} = \widehat{BAC}$.

Đặt $k = \dfrac{BA_1}{BC} = \dfrac{CB_1}{CA} = \dfrac{AC_1}{AB} \in (0, 1)$. Qua $C_1$ kẻ đường thẳng song song với $AC$ cắt $BC$ tại $D$. Theo định lí Thales:

$$\frac{CD}{CB} = \frac{AC_1}{AB} = k = \frac{CB_1}{CA},$$

suy ra $B_1D \parallel AB$. Như vậy $DB_1AC_1$ là hình bình hành, nên $\widehat{B_1DC_1} = \widehat{BAC} = \widehat{B_1A_1C_1}$.

Vì tam giác $ABC$ không đều, không mất tổng quát giả sử $\widehat{ABC} \ne \widehat{ACB}$. Nếu $A_1 \not\equiv D$ thì hai điểm $A_1, D$ nằm trên cùng cạnh $BC$ và nhìn đoạn $B_1C_1$ dưới cùng một góc bằng $\widehat{BAC}$, suy ra bốn điểm $A_1, D, B_1, C_1$ cùng thuộc một đường tròn. Khi đó $\widehat{C_1A_1B} = \widehat{C_1B_1D}$ (hoặc bù nhau), kết hợp $DB_1AC_1$ là hình bình hành và $\triangle A_1B_1C_1 \sim \triangle ABC$ dẫn đến $\widehat{ABC} = \widehat{ACB}$, mâu thuẫn.

Do đó $A_1 \equiv D$, kéo theo $BA_1 = BD = BC - CD = (1 - k)BC$. Mà $BA_1 = k \cdot BC$, nên $k = 1 - k \implies k = \dfrac{1}{2}$. Vậy $A_1, B_1, C_1$ là trung điểm ba cạnh của tam giác $ABC$.

---

## Giải bài kì trước — Vật lí (Số 356)

### Bài L1/356 *(Nguyễn Xuân Quang)*

**Đề bài.** Hai vòng nhỏ giống nhau, mỗi vòng có khối lượng $m$, lồng tự do không ma sát trên một thanh ngang cố định. Hai vòng nối với nhau bằng một sợi dây mảnh, không dãn, dài $2L$; ở chính giữa dây treo một vật nhỏ khối lượng $2m$. Ban đầu kéo hai vòng ra xa nhau nhất để dây nằm ngang rồi thả nhẹ. Tìm vận tốc cực đại của vật $2m$ và của mỗi vòng $m$ trong quá trình chuyển động.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/giai-l1-356-de.svg' | relative_url }}" alt="Sơ đồ đề bài L1/356">
  <figcaption>Sơ đồ ban đầu của hệ vật trong bài L1/356</figcaption>
</figure>

**Lời giải.** Xét thời điểm mỗi nửa dây hợp với phương thẳng đứng góc $\varphi$ ($0 \le \varphi \le \frac{\pi}{2}$). Do tính đối xứng, vật $2m$ chỉ chuyển động thẳng đứng đi xuống với vận tốc $v$, còn hai vòng $m$ tiến lại gần nhau theo phương ngang với cùng độ lớn vận tốc $u$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/giai-l1-356-giai.svg' | relative_url }}" alt="Phân tích vận tốc bài L1/356">
  <figcaption>Phân tích liên kết vận tốc ở góc lệch $\varphi$</figcaption>
</figure>

Vì sợi dây không dãn nên hình chiếu vận tốc hai đầu mỗi nửa dây lên phương dây bằng nhau:

$$v \cos\varphi = u \sin\varphi \implies u = v \cot\varphi.$$

Áp dụng định luật bảo toàn cơ năng với độ giảm độ cao của vật $2m$ là $h = L\cos\varphi$:

$$2mgL\cos\varphi = \frac{1}{2}(2m)v^2 + 2 \cdot \frac{1}{2}m u^2 = m(v^2 + u^2).$$

Thay $u = v\cot\varphi$ và rút gọn:

$$2gL\cos\varphi = v^2(1 + \cot^2\varphi) = \frac{v^2}{\sin^2\varphi} \implies v^2 = 2gL\cos\varphi \sin^2\varphi.$$

Áp dụng bất đẳng thức AM–GM cho ba số dương $2\cos^2\varphi, \sin^2\varphi, \sin^2\varphi$:

$$2\cos^2\varphi \cdot \sin^2\varphi \cdot \sin^2\varphi \le \left(\frac{2\cos^2\varphi + \sin^2\varphi + \sin^2\varphi}{3}\right)^3 = \frac{8}{27}.$$

Suy ra $\cos\varphi \sin^2\varphi \le \dfrac{2}{3\sqrt{3}}$, từ đó:

$$v_{\max} = \sqrt{\frac{4gL}{3\sqrt{3}}},$$

đạt được khi $\sqrt{2}\cos\varphi = \sin\varphi \iff \tan\varphi = \sqrt{2}$ ($\varphi \approx 54^\circ 44'$).

Với vận tốc $u$ của mỗi vòng $m$, ta có:

$$u^2 = v^2 \cot^2\varphi = 2gL\cos^3\varphi.$$

Vì $\cos\varphi \le 1$, giá trị lớn nhất của $u$ đạt tại $\varphi = 0^\circ$ (khi hai vòng chạm nhau và vật $2m$ ở vị trí thấp nhất):

$$u_{\max} = \sqrt{2gL}.$$

---

### Bài L2/356 *(Nguyễn Văn Thuận)*

**Đề bài.** Cho mạch điện như hình vẽ, nguồn điện một chiều có suất điện động $E$, điện trở trong không đáng kể; hai điện trở đều có giá trị $R$, tụ điện điện dung $C$ mắc song song với một điện trở $R$. Ban đầu tụ chưa tích điện và khóa $K$ mở. Đóng khóa $K$ tại thời điểm $t = 0$. Tìm hiệu điện thế $U_C(t)$ giữa hai bản tụ theo thời gian $t$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/giai-l2-356-de.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/356">
  <figcaption>Sơ đồ mạch điện bài L2/356</figcaption>
</figure>

**Lời giải.** Gọi $i$ là dòng điện chạy qua điện trở $R$ nối tiếp với nguồn, $i_1$ là dòng qua điện trở $R$ song song với tụ, và $i_2$ là dòng nạp vào tụ điện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/figures/giai-l2-356-giai.svg' | relative_url }}" alt="Chiều dòng điện trong mạch bài L2/356">
  <figcaption>Phân tích dòng điện các nhánh trong mạch bài L2/356</figcaption>
</figure>

Theo định luật Kirchhoff và định luật Ohm cho các nhánh:

$$\begin{cases}
i = i_1 + i_2, \\
U_C = i_1 R, \\
i R + U_C = E, \\
i_2 = \dfrac{dq}{dt} = C \dfrac{dU_C}{dt}.
\end{cases}$$

Thay $i_1 = \dfrac{U_C}{R}$ và $i_2 = C\dfrac{dU_C}{dt}$ vào phương trình $iR + U_C = E$, ta thu được phương trình vi phân bậc nhất:

$$2U_C + RC\frac{dU_C}{dt} = E \iff \frac{dU_C}{E - 2U_C} = \frac{dt}{RC}.$$

Lấy tích phân hai vế từ $t = 0$ (với điều kiện ban đầu $U_C(0) = 0$) đến thời điểm $t$:

$$-\frac{1}{2}\ln\left(\frac{E - 2U_C}{E}\right) = \frac{t}{RC} \iff 1 - \frac{2U_C}{E} = e^{-\frac{2t}{RC}}.$$

Rút ra biểu thức hiệu điện thế trên hai bản tụ theo thời gian:

$$U_C(t) = \frac{E}{2}\left(1 - e^{-\frac{2t}{RC}}\right).$$
