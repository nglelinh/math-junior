---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/533 – T12/533, L1/533 – L2/533)"
slug: "07-giai-bai-ky-truoc-533"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 537
month: 3
year: 2022
magazine_pages: "23–32, 38"
pages: "23–32, 38"
lang: vi
permalink: /thtt/537/07-giai-bai-ky-truoc-533/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

**Bài T1/533.** *Cho $A = \dfrac{1}{2021} + \dfrac{1}{2022} + \dfrac{1}{2023} + \dots + \dfrac{1}{8082} + \dfrac{1}{8083}$, trong đó mẫu số của các phân số lấy các giá trị nguyên liên tiếp từ $2021$ đến $8083$. Hãy so sánh $A$ với $\dfrac{11}{6}$.*

**Lời giải.** Tổng $A$ có $6063$ số hạng.

**Cách 1.** Chia $A$ thành $3$ nhóm $B, C, D$, mỗi nhóm $2021$ số hạng:
$$B = \frac{1}{2021} + \dots + \frac{1}{4041} < \frac{2021}{2021} = 1, \quad C = \frac{1}{4042} + \dots + \frac{1}{6062} < \frac{2021}{4042} = \frac{1}{2}, \quad D = \frac{1}{6063} + \dots + \frac{1}{8083} < \frac{2021}{6063} = \frac{1}{3}.$$
Do đó $A = B + C + D < 1 + \dfrac{1}{2} + \dfrac{1}{3} = \dfrac{11}{6}$.

**Cách 2.** Thêm bớt $\dfrac{1}{2020}$ và chia thành $6$ nhóm $E, F, G, H, K, M$ (mỗi nhóm $1010$ số hạng từ $\dfrac{1}{2020}$ đến $\dfrac{1}{8079}$) cùng phần dư $N = \left(\dfrac{1}{8080} + \dots + \dfrac{1}{8083}\right) - \dfrac{1}{2020} < \dfrac{4}{8080} - \dfrac{1}{2020} = 0$. Đánh giá từng nhóm ta được:
$$A < \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6} + \frac{1}{7} = 1 + \frac{83}{140} < 1 + \frac{3}{5} < \frac{11}{6}.$$

*NGUYỄN VIỆT HẢI*

---

**Bài T2/533.** *Tìm các số nguyên tố $p, q$ thỏa mãn: $p + 4q$ và $q + 4p$ đều là các số chính phương.*

**Lời giải.** Nếu $p = 2$ hoặc $q = 2$ thì một trong hai số chẵn nhưng không chia hết cho $4$, loại. Vậy $p, q$ là số nguyên tố lẻ, suy ra $p \equiv q \equiv 1 \pmod 4$, nên $p > 4,\ q > 4 \ (*)$.

Đặt $p + 4q = x^2,\ q + 4p = y^2$ và $a = xy$, ta có $(2p + 2q)^2 + 9pq = a^2 \Rightarrow [a - (2p + 2q)][a + (2p + 2q)] = 9pq$. Giả sử $p \ge q$, xét các ước lớn của $9pq$ cho $a + (2p + 2q)$:
- Với $a + 2p + 2q = 9pq,\ a - 2p - 2q = 1$: $(p - 4)(q - 4) + (8pq - 17) = 0$, loại theo $(*)$.
- Với $a + 2p + 2q = 3pq,\ a - 2p - 2q = 3$: $(p - 4)(q - 4) + (2pq - 19) = 0$, loại theo $(*)$.
- Với $a + 2p + 2q = pq,\ a - 2p - 2q = 9$: $(p - 4)(q - 4) = 25 \Rightarrow (p, q) \in \{(29, 5), (5, 29)\}$.
- Với $a + 2p + 2q = 9p$ hoặc $9q$: suy ra $p = q$, khi đó $5p$ chính phương $\Leftrightarrow p = q = 5$.
- Với $3p, 3q$ hoặc $p, 9q$: dẫn đến $p + 7q = 0$ hoặc $3p + 13q = 0$, vô lý.

Vậy các cặp số nguyên tố cần tìm là $(5, 5), (5, 29), (29, 5)$.

*VŨ ĐÌNH HÒA*

---

**Bài T3/533.** *Tìm tất cả các số $(x; y; p)$ thỏa mãn phương trình $x^5 + x^4 + 1 = p^y$, trong đó $x, y$ là hai số nguyên dương và $p$ là số nguyên tố.*

**Lời giải.** Với $x = 1$: $p^y = 3 \Rightarrow (x, y, p) = (1, 1, 3)$.

Với $x \ge 2$: phân tích $x^5 + x^4 + 1 = (x^2 + x + 1)(x^3 - x + 1) = p^y$. Vì $x^3 - x + 1 \ge x^2 + x + 1 > 1$ nên $x^3 - x + 1 = p^a,\ x^2 + x + 1 = p^b$ ($a \ge b \ge 1$), suy ra $x^3 - x + 1 \vdots x^2 + x + 1$.

Do $x^3 - x + 1 = (x - 1)(x^2 + x + 1) - (x - 2)$ nên $x - 2 \vdots x^2 + x + 1$. Mà $0 \le x - 2 < x^2 + x + 1$ nên $x = 2$, dẫn đến $49 = p^y \Rightarrow p = 7, y = 2$.

Vậy $(x, y, p) \in \{(1, 1, 3); (2, 2, 7)\}$.

*NGUYỄN ANH DŨNG*

---

**Bài T4/533.** *Cho $AB$ là dây cung cố định của đường tròn $(O; R)$ ($AB \ne 2R$). $M$ là điểm di động trên cung lớn $AB$ ($MA < MB$), $N$ là hình chiếu vuông góc của $O$ trên tia phân giác của góc $AMB$. Đường tròn ngoại tiếp tam giác $AMN$ cắt $MB$ tại $K$, cắt $AB$ tại $D$. Chứng minh rằng đường thẳng qua $K$ và song song với $MN$ đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ giải bài T4/533">
</figure>

**Lời giải.** Gọi $E$ là giao điểm thứ hai của $MN$ với $(O)$; gọi $F, P$ lần lượt là trung điểm $AB, AE$ ($F$ cố định). Do $ON \perp ME$ nên $N$ là trung điểm $ME$. Tứ giác $AMKN$ nội tiếp nên $\widehat{ANE} = \widehat{AKB}$, lại có $\widehat{AEM} = \widehat{ABM}$, suy ra $\triangle ANE \sim \triangle AKB$ (g.g). Vì $P, F$ là trung điểm $AE, AB$ nên $\triangle PNE \sim \triangle FKB \Rightarrow \widehat{PNE} = \widehat{FKB}$. Mặt khác $PN \parallel AM$ nên $\widehat{PNE} = \widehat{AME}$. Do đó $\widehat{AME} = \widehat{FKB}$ (đồng vị), suy ra $KF \parallel MN$, hay đường thẳng qua $K$ song song $MN$ luôn đi qua trung điểm $F$ cố định của $AB$.

*NGUYỄN THANH HỒNG*

---

**Bài T5/533.** *Cho các số thực dương $a, b, c, d$ thỏa mãn $\dfrac{1}{a+3} + \dfrac{1}{b+3} + \dfrac{1}{c+3} + \dfrac{1}{d+3} = 1 \ (*)$. Chứng minh $\sqrt{ab} + \sqrt{ac} + \sqrt{ad} + \sqrt{bc} + \sqrt{bd} + \sqrt{cd} \le 6$.*

**Lời giải.**

**Cách 1.** Từ $(*)$ suy ra $\dfrac{a}{a+3} + \dfrac{b}{b+3} + \dfrac{c}{c+3} + \dfrac{d}{d+3} = 1$. Theo Cauchy–Schwarz:
$$\left(\sqrt{a} + \sqrt{b} + \sqrt{c} + \sqrt{d}\right)^2 \le \left(\sum \frac{a}{a+3}\right)(a + b + c + d + 12) = a + b + c + d + 12.$$
Rút gọn thu được $\sqrt{ab} + \sqrt{ac} + \sqrt{ad} + \sqrt{bc} + \sqrt{bd} + \sqrt{cd} \le 6$. Đẳng thức xảy ra khi $a = b = c = d = 1$.

**Cách 2.** Đặt $a = \dfrac{3x}{y+z+t},\ b = \dfrac{3y}{z+t+x},\ c = \dfrac{3z}{t+x+y},\ d = \dfrac{3t}{x+y+z}$ với $x, y, z, t > 0$. Áp dụng AM–GM cho từng số hạng $\sqrt{ab} \le \dfrac{3}{2}\left(\dfrac{x}{z+t+x} + \dfrac{y}{y+z+t}\right)$ rồi cộng $6$ bất đẳng thức tương tự, ta có đpcm.

*PHẠM THỊ BẠCH NGỌC*

---

**Bài T6/533.** *Giải hệ phương trình*
$$\begin{cases} \sqrt{x^2 + 1} = y + 2\sqrt{2} & (1) \\ 9y^2(x + 3y) = 1 - x^3 y^3 & (2) \end{cases} \quad (\text{I}).$$

**Lời giải.** Đặt $a = xy,\ b = 3y$, phương trình $(2)$ trở thành $a^3 + b^3 + 3ab - 1 = 0 \Leftrightarrow (a + b - 1)(a^2 + b^2 - ab + a + b + 1) = 0$.
- **TH1:** $a^2 + b^2 - ab + a + b + 1 = 0 \Leftrightarrow (a - \frac{b-1}{2})^2 + \frac{3}{4}(b + 1)^2 = 0 \Leftrightarrow a = b = -1 \Rightarrow y = -\frac{1}{3},\ x = 3$, không thỏa mãn $(1)$.
- **TH2:** $a + b = 1 \Leftrightarrow y = \dfrac{1}{x + 3}$. Thay vào $(1)$ và biến đổi:
$$(x - 2\sqrt{2})\left(\frac{x + 2\sqrt{2}}{\sqrt{x^2 + 1} + 3} + \frac{1}{(x + 3)(2\sqrt{2} + 3)}\right) = 0.$$
Xét $f(x) = \dfrac{x + 2\sqrt{2}}{\sqrt{x^2 + 1} + 3} + \dfrac{1}{(x + 3)(2\sqrt{2} + 3)}$. Với $x < -3$ thì $f(x) < 0$; với $x > -3$ thì
$$f(x) > \frac{2\sqrt{2} - 3}{\sqrt{x^2 + 1} + 3} + \frac{1}{(x + 3)(2\sqrt{2} + 3)} = \frac{\sqrt{x^2 + 1} - x}{(\sqrt{x^2 + 1} + 3)(x + 3)(2\sqrt{2} + 3)} > 0.$$
Do đó $f(x) \ne 0$ với mọi $x \ne -3$. Hệ $(\text{I})$ có duy nhất nghiệm $(x; y) = (2\sqrt{2}; 3 - 2\sqrt{2})$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-07-t6.svg' | relative_url }}" alt="Đồ thị hàm số f(x) kiểm chứng bằng GeoGebra">
  <figcaption>Đồ thị hàm số $y = f(x)$ không cắt trục hoành</figcaption>
</figure>

*TẠ DUY PHƯỢNG*

---

**Bài T7/533.** *Cho ba số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng:*
$$\frac{3}{2}\max\{a, b, c\} \ge \frac{1}{1 + a^2} + \frac{1}{1 + b^2} + \frac{1}{1 + c^2} \ge \frac{3}{2}\min\{a, b, c\}.$$

**Lời giải.** Không mất tổng quát, giả sử $a \ge b \ge c$. Từ $abc = 1$ suy ra $a \ge 1 \ge c$, kéo theo $bc = \dfrac{1}{a} \le 1$ và $ab = \dfrac{1}{c} \ge 1$.

Ta sử dụng đồng nhất thức sau cho hai số dương $x, y$:
$$\frac{1}{1 + x^2} + \frac{1}{1 + y^2} - \frac{2}{1 + xy} = \frac{(x - y)^2(xy - 1)}{(1 + x^2)(1 + y^2)(1 + xy)}.$$
Do đó tổng $\dfrac{1}{1 + x^2} + \dfrac{1}{1 + y^2}$ không nhỏ hơn $\dfrac{2}{1 + xy}$ khi $xy \ge 1$ và không lớn hơn $\dfrac{2}{1 + xy}$ khi $xy \le 1$.

Áp dụng cho cặp $(a, b)$ với $ab \ge 1$ và kết hợp $c \le 1$:
$$\frac{1}{1 + a^2} + \frac{1}{1 + b^2} + \frac{1}{1 + c^2} \ge \frac{2}{1 + ab} + \frac{1}{2} = \frac{2c}{c + 1} + \frac{1}{2} \ge c + \frac{c}{2} = \frac{3c}{2}.$$
Áp dụng cho cặp $(b, c)$ với $bc \le 1$ và kết hợp $a \ge 1$:
$$\frac{1}{1 + a^2} + \frac{1}{1 + b^2} + \frac{1}{1 + c^2} \le \frac{1}{2} + \frac{2}{1 + bc} = \frac{1}{2} + \frac{2a}{a + 1} \le \frac{a}{2} + a = \frac{3a}{2}.$$
Dấu bằng ở cả hai bất đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*NGUYỄN MINH ĐỨC*

---

**Bài T8/533.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, đường tròn nội tiếp $(I)$ tiếp xúc với các cạnh $BC, CA, AB$ lần lượt tại $D, E, F$. Tia $AI$ cắt $BC$ tại $S$ và cắt $(O)$ tại $M$ ($M \ne A$). Các đường tròn $(BSM), (CSM)$ lần lượt cắt $MF, ME$ tại $K, L$.*
- a) *Chứng minh bốn điểm $I, L, S, K$ đồng viên.*
- b) *Gọi $T$ là giao điểm thứ hai của $MD$ với $(O)$. Chứng minh đường tròn $(TKL)$ tiếp xúc với $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ giải bài T8/533">
</figure>

**Lời giải.**

a) Ta có $\widehat{BLM} = \widehat{BSM} = \widehat{ABM} \Rightarrow \widehat{BFL} = \widehat{MBL}$, chứng tỏ $MB$ là tiếp tuyến của $(BFL)$. Suy ra $MB^2 = MI^2 = ML \cdot MF$, nên $MI$ tiếp xúc với $(ILF)$, dẫn đến $\widehat{ILF} = \widehat{AIF} = 90^\circ - \dfrac{\widehat{BAC}}{2}$. Mặt khác $\widehat{MLS} = \widehat{MBS} = \dfrac{\widehat{BAC}}{2}$, do đó $\widehat{ILS} = 90^\circ$. Tương tự $\widehat{IKS} = 90^\circ$, nên bốn điểm $I, L, S, K$ cùng nằm trên đường tròn đường kính $IS$.

b) Dễ thấy $\widehat{BTM} = \widehat{MCD} = \dfrac{\widehat{BAC}}{2}$, từ đó $MB^2 = MI^2 = MC^2 = MD \cdot MT = MF \cdot ML = MK \cdot ME$. Xét phép nghịch đảo tâm $M$ phương tích $k = MI^2$: phép biến hình này biến $S \mapsto A,\ B \mapsto B,\ C \mapsto C,\ D \mapsto T,\ E \mapsto K,\ F \mapsto L$. Khi đó đường tròn $(DEF)$ biến thành $(TKL)$ và đường thẳng $BC$ biến thành $(O)$. Vì $(DEF)$ tiếp xúc với $BC$ tại $D$ nên $(TKL)$ tiếp xúc với $(O)$ tại $T$.

*HỒ QUANG VINH*

---

**Bài T9/533.** *Tìm hai số thực $a < b \le 2000{,}2001$ sao cho $(x + y + z - 2000{,}2001)^2 \le \dfrac{xyz}{500{,}2001}$ với mọi $x, y, z \in [a; b]$ và hiệu $b - a$ lớn nhất.*

**Lời giải.** Đặt $x = 500{,}2001(2 + x_2),\ y = 500{,}2001(2 + y_2),\ z = 500{,}2001(2 + z_2)$ với $x_2, y_2, z_2 \in [c; d]$ (trong đó $a = 500{,}2001(c + 2),\ b = 500{,}2001(d + 2)$). Điều kiện bài toán tương đương với:
$$x_2 y_2 z_2 + 4 \ge x_2^2 + y_2^2 + z_2^2, \quad \forall x_2, y_2, z_2 \in [c; d],$$
và ta cần cực đại hóa $d - c$.
- Thay $x_2 = y_2 = z_2 = c$: $c^3 + 4 \ge 3c^2 \Leftrightarrow (c + 1)(c - 2)^2 \ge 0 \Leftrightarrow c \ge -1$.
- Thay $x_2 = y_2 = d,\ z_2 = c$: $d^2(2 - c) \le (2 - c)(2 + c) \Rightarrow d^2 \le 2 + c \Leftrightarrow d - c \le 2 - d^2 + d$.
Nếu $d \ge 1$ thì $d - d^2 \le 0 \Rightarrow d - c \le 2$; nếu $d \le 1$ thì do $c \ge -1$ ta cũng có $d - c \le 2$.

Khi $c = -1,\ d = 1$, mọi $x_2, y_2, z_2 \in [-1; 1]$ đều thỏa mãn $x_2^2 + y_2^2 + z_2^2 \le 3 \le 4 + x_2 y_2 z_2$. Vậy $a = 500{,}2001$ và $b = 1500{,}2001$.

*TRẦN HỮU NAM*

---

**Bài T10/533.** *Cho các số nguyên dương $a, b, c$ sao cho mỗi số $a + 10b,\ b + 10c,\ c + 10a$ đều là lũy thừa của $2$ hoặc lũy thừa của $5$. Chứng minh rằng $abc$ chia hết cho $10$ nhưng không chia hết cho $100$.*

**Lời giải.** *(Theo lời giải của Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh)*

- Nếu cả ba số đều là lũy thừa của $2$ (hoặc đều là lũy thừa của $5$) thì $a, b, c$ cùng chia hết cho $2$ (hoặc $5$). Thực hiện phép lùi vô hạn bằng cách chia liên tiếp cho $2$ (hoặc $5$) sẽ dẫn đến một bộ số thỏa mãn $a_k + 10b_k = 1$, vô lý.
- Nếu có đúng hai số là lũy thừa của $2$ và một số là lũy thừa của $5$, giả sử $a + 10b = 2^x,\ b + 10c = 2^y,\ c + 10a = 5^z$ ($x, y, z > 3$). Dễ thấy $2 \mid a,\ 5 \mid c$ nên $10 \mid abc$. Hơn nữa $5 \nmid a,\ 5 \nmid b \Rightarrow v_5(10a) = 1$, suy ra từ $c + 10a = 5^z$ ($z > 3$) có $v_5(c) = 1$, kéo theo $v_5(abc) = 1$. Do đó $25 \nmid abc$, tức $100 \nmid abc$.
- Nếu có một số là lũy thừa của $2$ và hai số là lũy thừa của $5$: tương tự suy ra $10 \mid abc$ và $v_2(abc) = 1$, nên $4 \nmid abc$, tức $100 \nmid abc$.

*ĐẶNG HÙNG THẮNG*

---

**Bài T11/533.** *Cho ba số thực dương không nguyên $a, b, c$. Xét dãy số $(x_n)_{n \ge 1}$ với $x_1 = a, x_2 = b, x_3 = c$ và quy tắc truy hồi $x_{3n+1} = |x_{3n} - x_{3n-2}|$, $x_{3n+2} = |x_{3n-2} - x_{3n-1}|$, $x_{3n+3} = |x_{3n-1} - x_{3n}|$ ($\forall n \ge 1$). Chứng minh tồn tại bộ $(a, b, c)$ thỏa mãn: 1) $x_n < 1\ (\forall n \ge 1)$; 2) $x_{n+3} < x_n\ (\forall n \ge 1)$; 3) tổng riêng $S_n = x_1 + \dots + x_n$ có giới hạn hữu hạn khi $n \to +\infty$.*

**Lời giải.** Lấy $\alpha = \dfrac{\sqrt{5}-1}{2} \in (0; 1)$ (khi đó $\alpha^2 + \alpha = 1$) và đặt $a = \alpha^2, b = \alpha^3, c = \alpha$.

Bằng tính trực tiếp cho $n = 1$ và quy nạp toán học cho mọi $n \ge 1$, ta nhận được:
$$x_{3n+1} = \alpha^{n+2}, \qquad x_{3n+2} = \alpha^{n+3}, \qquad x_{3n+3} = \alpha^{n+1}.$$
Từ đây $x_n < 1$ và $\dfrac{x_{n+3}}{x_n} = \alpha < 1$ với mọi $n \ge 1$. Mặt khác:
$$S_{3m+3} = (\alpha + \alpha^2 + 1)\sum_{k=1}^m \alpha^{k+1} = 2\alpha \cdot \frac{1 - \alpha^{m+1}}{1 - \alpha} \to \frac{2\alpha}{1 - \alpha} = \frac{2}{\alpha} \quad (m \to \infty).$$
Vì dãy $S_n$ đơn điệu tăng và bị kẹp giữa $S_{3m+3}$ với $S_{3m+6}$ (với $m = \left[\dfrac{n-3}{3}\right]$), suy ra $\lim_{n \to \infty} S_n = \dfrac{2}{\alpha}$.

*NGUYỄN VĂN MẬU*

---

**Bài T12/533.** *Cho tam giác không cân $ABC$ có đường tròn ngoại tiếp $(O)$ và nội tiếp $(I)$. Các tiếp điểm của $(I)$ với $BC, CA, AB$ là $A_0, B_0, C_0$; hình chiếu vuông góc của $A_0, B_0, C_0$ trên $B_0C_0, C_0A_0, A_0B_0$ là $A_1, B_1, C_1$; giao điểm thứ hai của $AA_1, BB_1, CC_1$ với $(O)$ là $A_2, B_2, C_2$. Chứng minh ba đường tròn $(A_0A_1A_2), (B_0B_1B_2), (C_0C_1C_2)$ có chung trục đẳng phương.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ giải bài T12/533">
</figure>

**Lời giải.** Kí hiệu $(O_a) = (A_0A_1A_2)$, $A_3 = BC \cap B_0C_0$, và $O_a$ là trung điểm $A_0A_3$.

Do $(BCA_0A_3) = -1$ và $A_1A_0 \perp A_1A_3$ nên $A_1A_0, A_1A_3$ là phân giác trong và phân giác ngoài của $\triangle A_1BC$, dẫn đến $O_aA_0 = O_aA_1$. Từ $\triangle A_1BC_0 \sim \triangle A_1CB_0$ suy ra $\dfrac{BA_2}{CA_2} = \dfrac{C_0A_1}{B_0A_1} = \dfrac{A_0B}{A_0C}$, nên $A_2A_0, A_2A_3$ cũng là hai phân giác trong và ngoài của $\triangle A_2BC$, kéo theo $O_aA_0 = O_aA_2$. Vậy $O_a$ là tâm đường tròn $(O_a)$.

Vì $IA_0 \perp O_aA_0$ nên $P_{I/(O_a)} = IA_0^2 = r^2$, tương tự cho $(O_b), (O_c)$. Mặt khác theo hệ thức Newton cho $(BCA_0A_3) = -1$ thì $O_aA_2^2 = O_aA_0^2 = \overline{O_aB} \cdot \overline{O_aC}$, nên $O_aA_2$ tiếp xúc $(O)$, suy ra $P_{O/(O_a)} = OA_2^2 = R^2$, tương tự cho $(O_b), (O_c)$. Vậy cả ba đường tròn có chung trục đẳng phương $IO$.

*NGUYỄN MINH HÀ*

---

**Bài L1/533** *(bản in ghi L1/532).* *Xét sóng dừng $u = 2\sin\left(\dfrac{\pi}{4}x\right)\cos\left(20\pi t + \varphi - \dfrac{\pi}{2}\right)$ (cm), trong đó $x$ (cm), $t$ (s). Tìm: a) tốc độ truyền sóng; b) các tọa độ $x$ có biên độ $1\text{ cm}$.*

**Lời giải.** a) Các nút sóng thỏa mãn $\sin\left(\dfrac{\pi}{4}x\right) = 0 \Rightarrow x_k = 4k$, nên $\dfrac{\lambda}{2} = 4 \Rightarrow \lambda = 8\text{ cm}$. Với $f = \dfrac{20\pi}{2\pi} = 10\text{ Hz}$, ta có $v = \lambda f = 80\text{ cm/s}$.

b) Biên độ bằng $1\text{ cm}$ khi $2\left|\sin\left(\dfrac{\pi}{4}x\right)\right| = 1 \Leftrightarrow \dfrac{\pi}{4}x = \pm\dfrac{\pi}{6} + k\pi \Leftrightarrow x_k = \pm\dfrac{2}{3} + 4k$ (cm) ($k \in \mathbb{Z}$, $x_k$ thuộc chiều dài dây).

*NGUYỄN XUÂN QUANG*

---

**Bài L2/533** *(bản in ghi L2/532).* *Mạch xoay chiều gồm điện trở thuần $R$ nối tiếp cuộn dây có điện trở $r$. Điện áp hiệu dụng trên $R$, cuộn dây và cả mạch lần lượt là $35\text{ V},\ 85\text{ V},\ 75\sqrt{2}\text{ V}$. Công suất tỏa nhiệt trên cuộn dây là $40\text{ W}$. Tính tổng điện trở $R + r$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ bài L2/533">
</figure>

**Lời giải.** Theo định lý côsin trong tam giác điện áp:
$$\cos\varphi = \frac{35^2 + (75\sqrt{2})^2 - 85^2}{2 \cdot 35 \cdot 75\sqrt{2}} = \frac{\sqrt{2}}{2} \Rightarrow U_{R+r} = 75\sqrt{2}\cos\varphi = 75\text{ V} \Rightarrow U_r = 75 - 35 = 40\text{ V}.$$
Suy ra cường độ dòng điện $I = \dfrac{\mathscr{P}_r}{U_r} = \dfrac{40}{40} = 1\text{ A}$, do đó $R + r = \dfrac{U_{R+r}}{I} = 75\ \Omega$.

*ĐINH THỊ THÁI QUỲNH*
