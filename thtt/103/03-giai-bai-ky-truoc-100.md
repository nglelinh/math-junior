---
layout: thtt_article
title: "Giải các bài toán số 100 (Bài 1/100 – Bài 10/100)"
slug: "03-giai-bai-ky-truoc-100"
section: "Giải bài kỳ trước"
issue: 103
month: "7-8"
year: 1978
magazine_pages: "4–7"
lang: vi
permalink: /thtt/103/03-giai-bai-ky-truoc-100/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Tranh tiêu mục Giải bài kỳ trước">
  <figcaption>Tiêu mục Giải bài kỳ trước — THTT Số 103 (1978)</figcaption>
</figure>

## Bài 1/100

**Đề bài.** Đầu năm 1978, khi được học sinh hỏi tuổi, một thầy giáo dạy toán nói: *«Số tuổi của tôi và năm sinh ra tôi có tỉ số giữa BCNN và ƯCLN là $23160$»*. Bạn hãy tính xem thầy giáo đó năm nay bao nhiêu tuổi.

**Lời giải.** Gọi số tuổi và năm sinh của người thầy giáo là $a$ và $b$, thế thì $a + b = 1978$.

Giả sử $d$ là ƯCLN của $a$ và $b$, thế thì $a' = a : d$ và $b' = b : d$ là hai số nguyên tố cùng nhau. Từ $a + b = 1978$ suy ra $a' + b'$ là ước số của $1978$ (vì $a' + b' = (a + b) : d = 1978 : d$).

Giả sử $M$ là BCNN của $a$ và $b$. Ta có $M = ab : d = da' \cdot db' : d = d \cdot a'b'$. Từ đó:

$$a'b' = M : d = 23160 = 2^3 \cdot 3 \cdot 5 \cdot 193.$$

Hai số $a', b'$ nguyên tố cùng nhau có tích bằng $23160$ và $a' < b'$ (do $a < b$), vì vậy, chỉ có thể xảy ra các khả năng sau:

1. $a' = 1$, $b' = 23160$.
2. $a' = 2^3$, $b' = 3 \cdot 5 \cdot 193$.
3. $a' = 3$, $b' = 2^3 \cdot 5 \cdot 193$.
4. $a' = 5$, $b' = 2^3 \cdot 3 \cdot 193$.
5. $a' = 2^3 \cdot 3$, $b' = 5 \cdot 193$.
6. $a' = 2^3 \cdot 5$, $b' = 3 \cdot 193$.
7. $a' = 2^3 \cdot 3 \cdot 5$, $b' = 193$.

Trong tất cả các cặp $a', b'$ trên chỉ có cặp $a' = 2^3 \cdot 3 = 24$, $b' = 5 \cdot 193 = 965$ thỏa mãn điều kiện tổng $a' + b'$ là ước của $1978$. Ta có:

$$d = 1978 : (a' + b') = 1978 : 989 = 2,$$

$$a = da' = 2 \cdot 24 = 48.$$

Tuổi của người thầy giáo là $48$.

---

## Bài 2/100

**Đề bài.** Tìm sự liên hệ giữa các bán kính các đường tròn bàng tiếp của một tam giác và các cạnh để tổng các bán kính đó nhỏ hơn chu vi của tam giác.

**Lời giải.** Gọi $S$ là diện tích; $a, b, c$ là độ dài các cạnh; $r_a, r_b, r_c$ là các bán kính các đường tròn bàng tiếp; $p = (a + b + c)/2$. Trước hết ta chứng minh

$$p^2 = r_a r_b + r_b r_c + r_c r_a.$$

Từ công thức $S = (p - a)r_a = (p - b)r_b = (p - c)r_c$ suy ra $r_a = S/(p - a)$, $r_b = S/(p - b)$, $r_c = S/(p - c)$.

Dùng công thức Hêrông $S^2 = p(p - a)(p - b)(p - c)$, ta có:

$$r_a r_b = p(p - c), \qquad r_b r_c = p(p - a), \qquad r_c r_a = p(p - b).$$

Vậy

$$r_a r_b + r_b r_c + r_c r_a = p(p - c + p - a + p - b) = p(3p - 2p) = p^2.$$

Như vậy:

$$\begin{aligned}
(r_a + r_b + r_c) < 2p &\iff r_a^2 + r_b^2 + r_c^2 + 2r_a r_b + 2r_b r_c + 2r_c r_a < 4p^2 \\
&\iff r_a^2 + r_b^2 + r_c^2 + 2r_a r_b + 2r_b r_c + 2r_c r_a < 4(r_a r_b + r_b r_c + r_c r_a) \\
&\iff 2r_a r_b + 2r_b r_c + 2r_c r_a - r_a^2 - r_b^2 - r_c^2 > 0 \\
&\iff r_a(r_b + r_c - r_a) + r_b(r_c + r_a - r_b) + r_c(r_a + r_b - r_c) > 0. \qquad (*)
\end{aligned}$$

Với điều kiện sau đây thì $(*)$ sẽ xảy ra:

$$\begin{cases} r_a + r_b > r_c \\ r_b + r_c > r_a \\ r_c + r_a > r_b. \end{cases}$$

Tức là: Nếu các bán kính đường tròn bàng tiếp thỏa mãn bất đẳng thức tam giác (có thể chọn chúng làm độ dài $3$ cạnh một tam giác) thì tổng của chúng sẽ nhỏ hơn chu vi của tam giác.

*(L.H.)*

---

## Bài 3/100

**Đề bài.** Cho $D_1$ và $D_2$ là hai đa giác đều. Biết rằng tỷ số hai góc trong của chúng là $5 : 7$, tìm số cạnh của $D_1, D_2$.

*Nhận xét.* Nói chung các bạn đều đã tìm được đáp số của bài toán. Nhiều bạn có lời giải tốt như: *Lưu Quang Thụy* (10T trường văn hóa Hải quân); *Trần Quốc Quang* (1Đ Sư phạm Hà Nội); *Hoàng Minh Tuấn* (c. III Nguyễn Huệ, Hà Đông); Tập thể các bạn lớp 8E trường c. III Hùng Vương, Vĩnh Phú; *Trần Văn Tài, Phan Thanh Tòng* (c. III Lái Thiêu, Sông Bé); nhiều bạn ở lớp chuyên toán Đ.H. Sư phạm Vinh... Dưới đây là lời giải của bạn *Ngô Văn Minh* (lớp 8H trường Chu Văn An, Hà Nội).

**Lời giải.** Gọi số cạnh của đa giác đều $D_1$ là $n$, số cạnh của đa giác đều $D_2$ là $m$, $3 \le n < m$; $n, m$ là nguyên dương.

Ta có độ lớn mỗi góc của $D_1$ là $\dfrac{(n - 2)\pi}{n}$ và của $D_2$ là $\dfrac{(m - 2)\pi}{m}$.

Theo đề bài ta có:

$$\frac{(n - 2)\pi}{n} : \frac{(m - 2)\pi}{m} = 5 : 7 \Rightarrow \frac{(n - 2)m}{(m - 2)n} = \frac{5}{7} \Rightarrow 7nm - 14m = 5nm - 10n$$

$$\Rightarrow 7m = n(m + 5) \Rightarrow n = \frac{7m}{m + 5} = 7 - \frac{35}{m + 5}.$$

Vì $n$ là nguyên dương nên $35 \;\vdots\; (m + 5)$, do đó $m + 5$ phải bằng $1, 5, 7$ hoặc $35$. Nhưng các giá trị $1, 5, 7$ được loại bỏ vì khi đó $m < 3$. Với $m + 5 = 35$ ta có $m = 30$ và do đó $n = 6$.

Vậy đa giác đều $D_1$ có số cạnh là $6$, $D_2$ có số cạnh là $30$.

*(L.K.)*

---

## Bài 4/100

**Đề bài.** Dãy số $\{u_n\}$ cho bởi các công thức $u_1 = p + q - 1$, $u_{k+1} = p + q - \dfrac{pq}{u_k}$ với $k \ge 1$, trong đó $p, q$ là các số tự nhiên. Chứng minh rằng tích $u_1 u_2 \dots u_n$ là một số nguyên.

**Lời giải** *(của các bạn Đặng Ngọc Thủy, lớp 10 chuyên toán Đ.H.S.P. Vinh; Nguyễn Văn Tiện, Yên Phong, Hà Bắc; Vũ Hải Sơn, lớp 9 chuyên toán Hà Sơn Bình).*

Ký hiệu $P_n = u_1 u_2 \dots u_n$. Ta chứng minh $P_n$ nguyên bằng phương pháp quy nạp.

- Với $n = 1$ thì $P_1 = u_1 = p + q - 1$ là số nguyên.
- Với $n = 2$ thì $P_2 = u_1 u_2 = u_1(p + q) - pq$ là số nguyên (do $p, q$ là số tự nhiên, $u_1$ nguyên).
- Giả thiết $P_{k-1}, P_k$ đều là các số nguyên ($k \ge 2$). Ta sẽ chứng minh $P_{k+1}$ cũng là số nguyên.

Thật vậy:

$$P_{k+1} = P_k \cdot u_{k+1} = P_k(p + q) - P_k \cdot \frac{pq}{u_k} = P_k(p + q) - P_{k-1} \cdot pq \quad (k \ge 2).$$

Theo giả thiết quy nạp $P_{k-1}, P_k$ là nguyên nên $P_{k+1} = P_k(p + q) - P_{k-1} \cdot pq$ cũng nguyên.

Phép quy nạp chứng tỏ $P_n = u_1 u_2 \dots u_n$ là một số nguyên.

*(T.T.)*

---

## Bài 5/100

**Đề bài.** Giả sử $a, b, c$ là ba số dương thỏa mãn điều kiện

$$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} \ge 2.$$

Chứng minh rằng $abc \le \dfrac{1}{8}$.

**Lời giải** *(của bạn Nguyễn Duy Quân, lớp 9N Hồng Quang, Hải Hưng; Nguyễn Văn Nam, lớp 9E, Nguyễn Huệ, Hà Sơn Bình và nhiều bạn khác).*

Vì $a, b, c$ là những số dương nên bất đẳng thức đã cho tương đương với:

$$(1 + a)(1 + b) + (1 + b)(1 + c) + (1 + c)(1 + a) \ge 2(1 + a)(1 + b)(1 + c),$$

hay sau khi khai triển hai vế và giản ước:

$$1 \ge 2abc + ab + bc + ca.$$

Áp dụng bất đẳng thức Côsi cho $4$ số dương $2abc, ab, bc$ và $ca$, ta được:

$$1 = 1^4 \ge (2abc + ab + bc + ca)^4 \ge 4^4 \cdot 2abc \cdot ab \cdot bc \cdot ca = 2^9 (abc)^3;$$

từ đó suy ra

$$abc \le \frac{1}{2^3} = \frac{1}{8}.$$

Đẳng thức $abc = \dfrac{1}{8}$ xảy ra khi và chỉ khi $2abc = ab = bc = ca$, tức là khi $a = b = c = \dfrac{1}{2}$ (rất nhiều bạn không chú ý tới nhận xét này).

*Nhận xét.* Bài toán này có thể mở rộng như sau: Cho $n$ số dương $a_1, a_2, \dots, a_n$ ($n \ge 2$) thỏa mãn điều kiện

$$\frac{1}{1 + a_1} + \frac{1}{1 + a_2} + \dots + \frac{1}{1 + a_n} \ge n - 1.$$

Chứng minh rằng $a_1 a_2 \dots a_n \le \dfrac{1}{(n - 1)^n}$ (dấu bằng xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n = \dfrac{1}{n - 1}$).

*(T.T.)*

---

## Bài 6/100

**Đề bài.** Chứng minh rằng nếu $x_1, x_2, \dots, x_n$ là $n$ số dương có tổng bằng $1$, thì

$$\left(1 + \frac{1}{x_1}\right)\left(1 + \frac{1}{x_2}\right)\dots\left(1 + \frac{1}{x_n}\right) \ge (n + 1)^n.$$

**Lời giải.** Nhiều bạn đã có lời giải đúng. Sau đây là cách giải của các bạn *Lê Anh Dũng*, lớp 10 chuyên toán Thái Phiên, Hải Phòng; *Nguyễn Văn Tiến*, cấp 3 Lục Yên, Hoàng Liên Sơn; *Nguyễn Thành Vân*, lớp 9N trường cấp 3 Thanh Hà, Hải Hưng.

Áp dụng bất đẳng thức Côsi cho $n + 1$ số dương ta có:

$$\begin{aligned}
1 + x_1 &= x_1 + x_2 + \dots + x_n + x_1 \ge (n + 1)\sqrt[n+1]{x_1^2 x_2 \dots x_n}, \\
1 + x_2 &= x_1 + x_2 + \dots + x_n + x_2 \ge (n + 1)\sqrt[n+1]{x_1 x_2^2 \dots x_n}, \\
&\vdots \\
1 + x_n &= x_1 + x_2 + \dots + x_n + x_n \ge (n + 1)\sqrt[n+1]{x_1 x_2 \dots x_n^2}.
\end{aligned}$$

Vì hai vế của các bất đẳng thức trên đều dương nên ta có (bằng cách nhân từng vế các bất đẳng thức):

$$(1 + x_1)(1 + x_2)\dots(1 + x_n) \ge (n + 1)^n \sqrt[n+1]{(x_1 x_2 \dots x_n)^{n+1}} = (n + 1)^n x_1 x_2 \dots x_n.$$

Do đó

$$\frac{(1 + x_1)(1 + x_2)\dots(1 + x_n)}{x_1 x_2 \dots x_n} \ge (n + 1)^n,$$

hay

$$\left(1 + \frac{1}{x_1}\right)\left(1 + \frac{1}{x_2}\right)\dots\left(1 + \frac{1}{x_n}\right) \ge (n + 1)^n.$$

*(T.T.)*

---

## Bài 7/100

**Đề bài.** Chứng minh rằng nếu $\alpha$ và $\beta$ là những góc nhọn thỏa mãn điều kiện $\dfrac{\operatorname{tg}\beta}{\operatorname{tg}\alpha} = 3$, thì $\beta \le \alpha + 30^\circ$.

**Lời giải.** Từ điều kiện của bài toán suy ra $0 < \beta - \alpha < 90^\circ$. Ta có:

$$\operatorname{tg}(\beta - \alpha) = \frac{\operatorname{tg}\beta - \operatorname{tg}\alpha}{1 + \operatorname{tg}\beta \operatorname{tg}\alpha} = \frac{2\operatorname{tg}\alpha}{1 + 3\operatorname{tg}^2\alpha} \le \frac{2\operatorname{tg}\alpha}{2\sqrt{1 \cdot 3\operatorname{tg}^2\alpha}} = \frac{1}{\sqrt{3}} = \operatorname{tg} 30^\circ$$

(áp dụng bất đẳng thức Côsi cho $2$ số dương ở mẫu số). Từ đây suy ra $\beta - \alpha \le 30^\circ$ hay $\beta \le \alpha + 30^\circ$.

*Nhận xét.* Các bạn: *Lê Anh Dũng* (10CT – Thái Phiên, Hải Phòng), *Bùi Hưng* (Sư phạm Hà Nội 2) có cách giải tương tự như cách giải trên. Nhiều bạn khác có những cách giải khác tương đối tốt.

*(C.T.)*

---

## Bài 8/100

**Đề bài.** Cho hai đường thẳng $a$ và $b$ không cùng nằm trong một mặt phẳng và hai điểm $A$ và $B$ lần lượt trên $a$ và $b$. Chứng minh rằng tồn tại duy nhất một mặt cầu tiếp xúc với $a$ và $b$ tại $A$ và $B$.

**Lời giải.** Giả sử tồn tại mặt cầu tâm $O$ thỏa mãn điều kiện của bài toán. Khi đó điểm $O$ phải thỏa mãn các tính chất sau đây:

1. $O$ nằm trong mặt phẳng $(P)$ vuông góc với $a$ tại $A$;
2. $O$ nằm trong mặt phẳng $(Q)$ vuông góc với $b$ tại $B$;
3. $O$ nằm trong mặt phẳng $(R)$ trung trực của đoạn $AB$.

Để chứng minh sự tồn tại duy nhất của một mặt cầu tiếp xúc với $a$ và $b$ tại $A$ và $B$, ta chỉ cần chứng minh sự tồn tại duy nhất một điểm $O$ thỏa mãn ba tính chất trên đây. Như vậy ta chỉ cần chứng minh các mặt phẳng $(P)$ và $(Q)$ cắt nhau theo đường thẳng $c$. Sau đó chứng minh $(R)$ cắt $c$ tại một điểm $O$.

Giả sử $(P) \parallel (Q)$. Khi đó, do $a \perp (P)$, $b \perp (Q)$ nên $a \parallel b$. Vì vậy $a$ và $b$ cùng nằm trong một mặt phẳng; điều này trái với giả thiết. Vậy $(P)$ và $(Q)$ cắt nhau, chẳng hạn theo đường thẳng $c$.

Giả sử $c \parallel (R)$ (hoặc $c$ nằm trong $(R)$). Vì $AB \perp (R)$ nên $c \perp AB$. Mặt khác, vì $a \perp (P)$, $b \perp (Q)$ và $c$ là giao tuyến của $(P)$ và $(Q)$, cho nên $c \perp a$, $c \perp b$. Suy ra $c$ vuông góc với hai mặt phẳng $(AB, a)$ và $(AB, b)$. Vì vậy hai mặt phẳng đó trùng nhau và, do đó, $a$ và $b$ cùng nằm trong một mặt phẳng. Điều này trái với giả thiết. Vậy $c$ cắt $(R)$ tại một điểm duy nhất. Bài toán được giải xong.

Các bạn *Nguyễn Văn Tiện* (Yên Phong, Hà Bắc); *Đặng Thanh Hải* (9 ct ĐHSP Vinh); *Nguyễn Văn Thanh* (Nghi Lộc, Nghệ Tĩnh); *Vũ Đức Minh, Nguyễn Duy Quân* và *Đào Xuân Nghiệp* (9N Hồng Quang, Hải Hưng) có cách giải tốt, tương tự như cách trên.

---

## Bài 9/100

**Đề bài.** Tìm $a$ sao cho số

$$A = \overline{\underbrace{4\dots 4}_{n}3\underbrace{5\dots 5}_{n}a}$$

là số chính phương.

**Lời giải** *(của nhiều bạn).* Ta có:

$$\begin{aligned}
A &= 4 \cdot \frac{10^n - 1}{9} \cdot 10^{n+2} + 3 \cdot 10^{n+1} + 5 \cdot \frac{10^n - 1}{9} \cdot 10 + a \\
&= \frac{1}{9}\left(4 \cdot 10^{2n+2} - 4 \cdot 10^{n+2} + 27 \cdot 10^{n+1} + 5 \cdot 10^{n+1} - 50\right) + a \\
&= \frac{1}{9}\left(4 \cdot 10^{2(n+1)} - 8 \cdot 10^{n+1} + 4\right) + (a - 6) \\
&= \left(\frac{2 \cdot 10^{n+1} - 2}{3}\right)^2 + (a - 6) \\
&= \overline{\underbrace{6\dots 6}_{n+1}}^2 + (a - 6).
\end{aligned}$$

Do đó, với $a = 6$ thì $A$ là một số chính phương. Mặt khác dễ thấy các hiệu

$$\overline{\underbrace{6\dots 6}_{n+1}}^2 - \overline{\underbrace{6\dots 6}_{n}5}^2 \quad \text{và} \quad \overline{\underbrace{6\dots 6}_{n}7}^2 - \overline{\underbrace{6\dots 6}_{n+1}}^2$$

đều $> 10$ với mọi $n$, còn $|a - 6| < 10$, do đó với $a \neq 6$ thì $A$ không phải là số chính phương.

*(C.T.)*

---

## Bài 10/100

**Đề bài.** Cho đường tròn $O$, dây cung $AC$. Trên cung nhỏ $AC$ lấy điểm $M$ sao cho hình chiếu $H$ của nó trên $AC$ thỏa mãn

$$\frac{AC}{4} < AH < \frac{3AC}{4}.$$

Điểm $N$ chạy trên $AC$, đường $MN$ cắt đường tròn tại điểm thứ hai $K$. Gọi $I$ là điểm giữa của $KN$. Tìm vị trí của $N$ để góc $AIC$ có giá trị nhỏ nhất.

**Lời giải.** Gọi $N'$ là điểm đối xứng của $N$ qua $M$. Ta có:

$$NA \cdot NC = NM \cdot NK = NN' \cdot IN.$$

Do đó tứ giác $AICN'$ nội tiếp được đường tròn. Vậy $\widehat{AIC} + \widehat{AN'C} = 180^\circ$. Góc $AIC$ sẽ nhỏ nhất khi góc $AN'C$ lớn nhất. Bài toán chuyển về tìm vị trí của $N'$ trên $A'C'$ ($A'C'$ là ảnh của $AC$ qua phép đối xứng tâm $M$) sao cho góc $AN'C$ lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-bai10-100-h1.svg' | relative_url }}" alt="Hình 1 (Bài 10/100): Tứ giác nội tiếp AICN' và đường thẳng A'C'">
  <figcaption>Hình minh họa Bài 10/100 (trái)</figcaption>
</figure>

Ta sẽ chứng minh rằng $\widehat{AN'C}$ lớn nhất khi $N'$ trùng với $N_1'$ mà tam giác $N_1'AC$ cân ($N_1'A = N_1'C$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-bai10-100-h2.svg' | relative_url }}" alt="Hình 2 (Bài 10/100): Vị trí tối ưu N1 trên AC và N1' trên A'C'">
  <figcaption>Hình minh họa Bài 10/100 (phải)</figcaption>
</figure>

Thật vậy, vẽ đường tròn ngoại tiếp tam giác $N_1'AC$ ta sẽ có $A'C'$ là tiếp tuyến của đường tròn tại $N_1'$. Các điểm $N'$ khác $N_1'$ đều nằm ngoài đường tròn nên ta so sánh ngay được và có $\widehat{AN'C} < \widehat{AN_1'C}$.

Vấn đề còn lại là phải chứng minh điểm đối xứng với $N_1'$ qua $M$ là $N_1$ nằm trên $AC$.

Ta có (hình trên): $N_1 R = 2HR$ ($R$ là điểm giữa của $AC$). Từ điều kiện của đầu bài suy ra $HR < \dfrac{AC}{4}$. Vậy $N_1 R = 2HR < \dfrac{AC}{2}$, tức là $N_1$ nằm trong đoạn $AC$ (đpcm).
