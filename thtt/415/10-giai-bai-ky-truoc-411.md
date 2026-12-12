---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 411)"
slug: "10-giai-bai-ky-truoc-411"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 415
month: "01"
year: 2012
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/415/10-giai-bai-ky-truoc-411/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/photos/header-giaibai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/411

*Đặt các số tự nhiên $1, 2, \dots, 2011^2$ trên một bảng ô vuông kích thước $2011 \times 2011$, mỗi số ở một ô. Chứng minh rằng tồn tại hai ô vuông kề nhau (là hai ô vuông hoặc có chung một cạnh, hoặc có chung một đỉnh) mà hiệu của hai số đặt ở đó không nhỏ hơn $2012$.*

**Lời giải.** Trong bảng có $2011 \times 2011$ ô vuông giả sử số $1$ đặt ở ô $A$ và số $2011^2$ đặt ở ô $B$ như hình vẽ. Ta gọi sự di chuyển từ một ô sang ô kề bên (theo cột dọc, hoặc theo hàng ngang, hoặc theo đường chéo của ô) là một bước.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-10-t1-411.svg' | relative_url }}" alt="Hình vẽ Bài T1/411 — Đường đi trên bảng ô vuông">
</figure>

Xét ô $C$ sao cho $AC$ nằm theo cột dọc và $CB$ nằm theo hàng ngang. Gọi số bước từ $A$ đến $C$ là $m$ và số bước từ $C$ đến $B$ là $n$.

- Nếu $m \le n$ thì tìm được ô $D$ nằm trên $BC$ sao cho số bước đi từ ô $C$ đến ô $D$ bằng $m$ (hình vẽ). Vì số bước đi theo đường chéo $AD$ bằng số bước đi từ ô $C$ đến ô $D$ và bằng $m$, nên khi chọn cách đi từ ô $A$ đến ô $D$ (theo đường chéo) rồi từ ô $D$ đến ô $B$ thì đi từ ô $A$ đến ô $B$ chỉ cần $n$ bước. Rõ ràng $n \le 2011 - 1 = 2010$. Nếu hiệu hai số ở hai ô kề nhau bất kì trong cách đi đã chọn đều không lớn hơn $2011$ thì số ở ô cuối cùng không thể lớn hơn $1 + 2011n \le 1 + 2011(2011 - 1) < 2011^2$. Điều này trái với giả thiết là ô $B$ chứa số $2011^2$. Như vậy trong cách đi đã chọn thì phải tồn tại hai ô kề nhau có hiệu số lớn hơn $2011$, tức là hiệu của hai số ở hai ô đó không nhỏ hơn $2012$.
- Nếu $m > n$, ta lấy ô $E$ nằm trên $AC$ sao cho số bước từ ô $E$ đến ô $C$ bằng số bước từ ô $C$ đến ô $B$ và bằng $n$. Chọn cách đi từ ô $A$ đến ô $E$, rồi đi từ ô $E$ đến ô $B$ theo đường chéo thì đi từ ô $A$ đến ô $B$ chỉ cần $m$ bước với $m \le 2010$. Lại lập luận tương tự như trên cũng dẫn đến kết quả. $\square$

*Nhận xét.* Chỉ có một bạn giải đúng bài này là *Nguyễn Văn Quân* (lớp 6, THCS Lý Nhật Quang, Đô Lương, Nghệ An). — *Việt Hải*

---

## Bài T2/411

*Tính tích gồm $2009$ thừa số sau:*

$$S = \left(1 + \frac{1}{1 \cdot 3}\right)\left(1 + \frac{1}{2 \cdot 4}\right)\left(1 + \frac{1}{3 \cdot 5}\right)\dots\left(1 + \frac{1}{2009 \cdot 2011}\right).$$

**Lời giải.** Với $n$ là số nguyên dương, ta có:

$$1 + \frac{1}{n(n + 2)} = \frac{n(n + 2) + 1}{n(n + 2)} = \frac{n^2 + 2n + 1}{n(n + 2)} = \frac{(n + 1)^2}{n(n + 2)}.$$

Cho $n$ các giá trị lần lượt từ $1$ đến $2009$ ta được:

$$S = \left(1 + \frac{1}{1 \cdot 3}\right)\left(1 + \frac{1}{2 \cdot 4}\right)\left(1 + \frac{1}{3 \cdot 5}\right)\dots\left(1 + \frac{1}{2008 \cdot 2010}\right)\left(1 + \frac{1}{2009 \cdot 2011}\right)$$

$$= \frac{(1 + 1)^2}{1 \cdot 3} \cdot \frac{(2 + 1)^2}{2 \cdot 4} \cdot \frac{(3 + 1)^2}{3 \cdot 5} \dots \frac{(2008 + 1)^2}{2008 \cdot 2010} \cdot \frac{(2009 + 1)^2}{2009 \cdot 2011}$$

$$= \frac{2^2}{1 \cdot 3} \cdot \frac{3^2}{2 \cdot 4} \cdot \frac{4^2}{3 \cdot 5} \dots \frac{2009^2}{2008 \cdot 2010} \cdot \frac{2010^2}{2009 \cdot 2011} = 2 \cdot \frac{2010}{2011} = \frac{4020}{2011}. \quad \square$$

*Nhận xét.* 1) Ta chứng minh được kết quả tổng quát: Với $n$ nguyên dương ta có $S_n = \left(1 + \dfrac{1}{1 \cdot 3}\right)\left(1 + \dfrac{1}{2 \cdot 4}\right)\dots\left(1 + \dfrac{1}{n(n + 2)}\right) = \dfrac{2(n + 1)}{n + 2}$.
2) Nhiều bạn học sinh ở Phú Thọ, Vĩnh Phúc, Nam Định, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định, TP. Hồ Chí Minh, Tiền Giang có lời giải tốt. — *Nguyễn Xuân Bình*

---

## Bài T3/411

*Tìm các số nguyên $x, y$ thỏa mãn đẳng thức*

$$x^3 + x^2 y + xy^2 + y^3 = 4(x^2 + y^2 + xy + 3). \qquad (1)$$

**Lời giải.**

$$(1) \Leftrightarrow (x + y)^3 - 2xy(x + y) = 4(x + y)^2 - 4xy + 12.$$

Đặt $x + y = a$, $xy = b$ ($a, b \in \mathbb{Z}$). Khi đó PT (1) có dạng:

$$a^3 - 2ab - 4a^2 + 4b = 12 \Leftrightarrow 2b(a - 2) = a^3 - 4a^2 - 12 \Leftrightarrow 2b = \frac{a^3 - 4a^2 - 12}{a - 2} = a^2 - 2a - 4 - \frac{20}{a - 2}$$

(dễ thấy $a \ne 2$). Do $a, b \in \mathbb{Z}$ nên $a - 2 \in \text{Ư}(20) = \{\pm 1, \pm 2, \pm 4, \pm 5, \pm 10, \pm 20\}$. Ta tìm được các cặp:
- $a = 4, b = -3 \Rightarrow \begin{cases} x + y = 4 \\ xy = -3 \end{cases}$: Hệ không có nghiệm nguyên.
- $a = 0, b = 3 \Rightarrow \begin{cases} x + y = 0 \\ xy = 3 \end{cases}$: Hệ vô nghiệm.
- $a = 12, b = 57 \Rightarrow \begin{cases} x + y = 12 \\ xy = 57 \end{cases}$: Hệ vô nghiệm.
- $a = -8, b = 30 \Rightarrow \begin{cases} x + y = -8 \\ xy = 39 \end{cases}$: Hệ vô nghiệm.

Vậy không có các số nguyên $x, y$ nào thỏa mãn PT (1). $\square$

*Nhận xét.* 1) Nếu viết PT (1) dưới dạng $(x^2 + y^2)(x + y - 4) = 4xy + 12$ $(2)$ thì ta thấy ngay $x, y$ có cùng tính chẵn lẻ và $x + y - 4$ chẵn. Khi đó có thể giải bằng cách xét ba trường hợp:
- *TH1.* $x + y - 4 \ge 4 \Leftrightarrow x + y \ge 8$. Khi đó $x^2 + y^2 \ge \dfrac{(x + y)^2}{2} \ge 32 \Rightarrow (x^2 + y^2)(x + y - 4) \ge 4(x^2 + y^2) = 2(x^2 + y^2) + 2(x^2 + y^2) \ge 2(x^2 + y^2) + 4xy \ge 64 + 4xy > 4xy + 12$. Do đó PT (2) vô nghiệm.
- *TH2.* $x + y - 4 \le -2 \Leftrightarrow x + y \le 2$. Khi đó $(x^2 + y^2)(x + y - 4) \le -2(x^2 + y^2) \le 4xy < 4xy + 12$. Vậy PT (2) vô nghiệm.
- *TH3.* $-2 < x + y - 4 < 4$. Do $x + y - 4$ chẵn nên $x + y - 4 = 0$ (khi đó $xy = -3$, không có nghiệm nguyên) hoặc $x + y - 4 = 2$ (khi đó $2(x^2 + y^2) = 4xy + 12 \Rightarrow xy = \dfrac{15}{2}$, không có nghiệm nguyên).

Vậy PT (1) không có nghiệm nguyên.
2) Nhiều bạn ở Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Ngãi có lời giải tốt. — *Trần Hữu Nam*

---

## Bài T4/411

*Cho tam giác $ABC$. $M$ là điểm nằm trong tam giác. Gọi $P, Q, R, H, G$ lần lượt là trọng tâm của các tam giác $MBC, MAC, MAB, PQR, ABC$. Chứng minh rằng ba điểm $M, H, G$ thẳng hàng.*

**Lời giải.** Gọi $D, E, F$ lần lượt là trung điểm của $BC, CA, AB$ thì $AG$ đi qua trung điểm của $EF$, $BG$ đi qua trung điểm $I$ của $FD$ nên $G$ cũng là trọng tâm của tam giác $DEF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-10-t4-411.svg' | relative_url }}" alt="Hình vẽ Bài T4/411 — Trọng tâm tam giác và định lí Thales">
</figure>

Giả sử $MI$ cắt $RP$ tại $J$. Theo giả thiết, ta có $\dfrac{MR}{MF} = \dfrac{MP}{MD} = \dfrac{2}{3}$ nên $RP \parallel FD$, áp dụng định lí Thales, suy ra $J$ là trung điểm của $RP$ và $\dfrac{MJ}{MI} = \dfrac{2}{3}$. Kết hợp với $\dfrac{MQ}{ME} = \dfrac{2}{3}$ (giả thiết) suy ra $JQ \parallel IE$. Vậy nếu $JQ$ cắt $MG$ tại $K$ thì từ định lí Thales suy ra $\dfrac{JK}{KQ} = \dfrac{IG}{GE} = \dfrac{1}{2}$.

Hơn nữa $QJ$ là đường trung tuyến của tam giác $PQR$, suy ra $K$ là trọng tâm tam giác đó hay $K \equiv H$. Vậy ba điểm $M, H, G$ thẳng hàng. $\square$

*Nhận xét.* Đa số các bạn chứng minh $\triangle PQR \sim \triangle ABC$ theo tỉ số $\dfrac{1}{3}$, từ đó có hai trung tuyến song song $PH$ và $AD$ rồi áp dụng định lí Thales. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nam, Hải Phòng, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, TP. Hồ Chí Minh có lời giải tốt. — *Phan Thị Minh Nguyệt*

---

## Bài T5/411

*Cho $a, b, c$ là các số thực dương có tổng bằng $3$. Chứng minh rằng*

$$\frac{4}{(a + b)^3} + \frac{4}{(b + c)^3} + \frac{4}{(c + a)^3} \ge \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}. \qquad (1)$$

**Lời giải.** Đặt $a + b = x$, $b + c = y$, $c + a = z$. Do $a, b, c$ là các số dương và $a + b + c = 3$ nên $x, y, z$ là các số dương và $a = 3 - y$, $b = 3 - z$, $c = 3 - x$. Khi đó BĐT (1) có dạng:

$$\frac{4}{x^3} + \frac{4}{y^3} + \frac{4}{z^3} \ge \frac{3 - y}{y} + \frac{3 - z}{z} + \frac{3 - x}{x}. \qquad (2)$$

Xét hiệu:

$$A = \frac{4}{x^3} + \frac{4}{y^3} + \frac{4}{z^3} - \left(\frac{3 - y}{y} + \frac{3 - z}{z} + \frac{3 - x}{x}\right)$$

$$= \left(\frac{4}{x^3} - \frac{3 - x}{x}\right) + \left(\frac{4}{y^3} - \frac{3 - y}{y}\right) + \left(\frac{4}{z^3} - \frac{3 - z}{z}\right)$$

$$= \frac{(x + 1)(x - 2)^2}{x^3} + \frac{(y + 1)(y - 2)^2}{y^3} + \frac{(z + 1)(z - 2)^2}{z^3}.$$

Do $x, y, z$ là các số dương nên $A \ge 0$, suy ra BĐT (2) đúng. Vì vậy BĐT (1) được chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 2 \Leftrightarrow a = b = c = 1$. $\square$

*Nhận xét.* 1) Một số bạn chứng minh bổ đề BĐT Cauchy cho ba số không âm rồi áp dụng cho các bộ $\left(\dfrac{4}{(a + b)^3}, \dfrac{1}{2}, \dfrac{1}{2}\right)$, $\left(\dfrac{4}{(b + c)^3}, \dfrac{1}{2}, \dfrac{1}{2}\right)$, $\left(\dfrac{4}{(c + a)^3}, \dfrac{1}{2}, \dfrac{1}{2}\right)$ cũng suy ra BĐT (1). Bạn *Nguyễn Thế Duy* (9B, THCS Xuân Diệu, Can Lộc, Hà Tĩnh) nêu được bài toán tổng quát: *Cho $n$ số thực dương $k_1, k_2, \dots, k_n$ có tổng bằng $n$. Chứng minh rằng*

$$\frac{(n - 1)^{n-1}}{(k_1 + k_2 + \dots + k_{n-1})^n} + \dots + \frac{(n - 1)^{n-1}}{(k_n + k_1 + \dots + k_{n-2})^n} \ge \frac{k_1}{k_2 + \dots + k_n} + \dots + \frac{k_n}{k_1 + \dots + k_{n-1}}.$$

2) Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Nghệ An, Hà Tĩnh, Thanh Hóa, Quảng Ngãi, TP. Hồ Chí Minh, Vĩnh Phúc. — *Phạm Thị Bạch Ngọc*

---

## Bài T6/411

*Giả sử đường tròn $(I)$ nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ theo thứ tự tại $D, E, F$. Đường thẳng qua $A$ và song song với $BC$ cắt $EF$ tại $K$. Gọi $M$ là trung điểm của $BC$. Chứng minh rằng $IM$ vuông góc với $DK$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-10-t6-411.svg' | relative_url }}" alt="Hình vẽ Bài T6/411 — Đường tròn nội tiếp (I) và trực tâm N">
</figure>

Gọi $N$ là giao điểm của $ID$ và $EF$. Qua $N$ kẻ đường thẳng song song với $BC$ cắt $AB, AC$ theo thứ tự tại $P$ và $Q$. Vì hai tứ giác $IFPN$ và $IQEN$ nội tiếp nên $\widehat{IFN} = \widehat{IPN}$; $\widehat{IEN} = \widehat{IQN}$.

Mặt khác $\widehat{IEN} = \widehat{IFN}$, suy ra $\widehat{IPN} = \widehat{IQN}$. Do đó tam giác $IPQ$ cân tại $I$. Vậy $N$ là trung điểm của $PQ$. Từ đó ba điểm $A, N, M$ thẳng hàng. Lại có $IN \perp AK$, $KN \perp IA$ nên $N$ là trực tâm tam giác $AIK$. Do vậy $AM \perp IK$.

Gọi $H$ là giao điểm của $AM$ và $IK$; $J$ là giao điểm của $IA$ và $EF$ thì $\overline{IH} \cdot \overline{IK} = \overline{IJ} \cdot \overline{IA} = IE^2 = ID^2$. Từ đó $\triangle IHD \sim \triangle IDK$ (c.g.c) $\Rightarrow \widehat{IDH} = \widehat{IKD}$, mà tứ giác $IHMD$ nội tiếp nên $\widehat{IDH} = \widehat{IMH}$. Dẫn đến $\widehat{IKD} = \widehat{IMH}$. Từ đây ta dễ dàng suy ra $IM \perp DK$ (đpcm). $\square$

*Nhận xét.* Nhiều bạn tham gia với các cách giải phong phú (phương tích, trục đẳng phương, phương pháp vectơ, hàng điểm điều hòa, cực – đối cực...). Tất cả các lời giải gửi về đều đúng; tuyên dương nhiều bạn ở Hà Nội, Vĩnh Phúc, Hưng Yên, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Đồng Nai, TP. Hồ Chí Minh. — *Hồ Quang Vinh*

---

## Bài T7/411

*Tìm các giá trị thực của $m$ để hệ phương trình sau có nghiệm:*

$$\begin{cases} x^3 - y^3 + 3y^2 - 3x - 2 = 0 & (1) \\ x^2 + \sqrt{1 - x^2} - 3\sqrt{2y - y^2} + m = 0. & (2) \end{cases}$$

**Lời giải.** ĐK $\begin{cases} 1 - x^2 \ge 0 \\ 2y - y^2 \ge 0 \end{cases} \Leftrightarrow \begin{cases} -1 \le x \le 1 \\ 0 \le y \le 2. \end{cases}$

Ta có $(1) \Leftrightarrow x^3 - 3x = (y - 1)^3 - 3(y - 1)$ $(3)$.

Hàm số $f(t) = t^3 - 3t$ có $f'(t) = 3t^2 - 3 < 0, \; \forall t \in (-1; 1)$ nên $f(t)$ là hàm số liên tục và nghịch biến trong đoạn $-1 \le t \le 1$.

Từ (3) ta có $f(x) = f(y - 1)$ với $-1 \le x \le 1$; $-1 \le y - 1 \le 1$, suy ra $x = y - 1 \Leftrightarrow y = x + 1$.

Thay $y = x + 1$ vào PT (2) và rút gọn, ta được:

$$x^2 - 2\sqrt{1 - x^2} + m = 0 \Leftrightarrow m = -x^2 + 2\sqrt{1 - x^2}.$$

Dễ thấy hàm số $g(t) = -t + 2\sqrt{1 - t}$ liên tục và nghịch biến khi $t \le 1$ nên với $0 \le x^2 \le 1$ ta có $2 \ge -x^2 + 2\sqrt{1 - x^2} \ge -1$.

Vậy hệ phương trình đã cho có nghiệm khi $-1 \le m \le 2$. $\square$

*Nhận xét.* Điều mấu chốt của lời giải là biến đổi PT (1) về dạng $f(u) = f(v)$ với hàm đơn điệu. Tuyên dương các bạn có lời giải tốt ở Hưng Yên, Hà Tĩnh, Quảng Bình, Phú Yên, Bến Tre, Đồng Tháp, Cần Thơ, Cà Mau. — *Nguyễn Anh Dũng*

---

## Bài T8/411

*Xét các số thực $a, b, c$ sao cho phương trình bậc hai $ax^2 + bx + c = 0$ có hai nghiệm thực thuộc đoạn $[0; 1]$. Hãy tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*

$$M = \frac{(a - b)(2a - c)}{a(a - b + c)}.$$

**Lời giải.** *(Theo bạn Dương Quốc Khánh, 11B1, THPT Lê Hồng Phong, Đồng Nai).*

Giả sử phương trình $ax^2 + bx + c = 0$ có hai nghiệm là $m, n$ ($0 \le m \le 1$, $0 \le n \le 1$). Theo định lí Viète, ta có $m + n = -\dfrac{b}{a}$ và $mn = \dfrac{c}{a}$. Từ đó suy ra:

$$M = \frac{\left(1 - \dfrac{b}{a}\right)\left(2 - \dfrac{c}{a}\right)}{1 - \dfrac{b}{a} + \dfrac{c}{a}} = \frac{(1 + m + n)(2 - mn)}{1 + m + n + mn}.$$

- Vì $2 - mn \le 2$, và $mn \ge 0$ nên $M \le \dfrac{(1 + m + n) \cdot 2}{1 + m + n} = 2$. Vậy giá trị lớn nhất của $M$ là $2$, đạt được khi $mn = 0$ hay $c = 0$.
- Do $0 \le m \le 1$, $0 \le n \le 1$ nên $mn \le 1$, suy ra $m(n - 1) + n(m - 1) + (mn - 1) \le 0$, hay $mn \le \dfrac{1}{3}(1 + m + n)$. Do đó:

$$M \ge \frac{1 + m + n}{1 + m + n + \dfrac{1}{3}(1 + m + n)} = \frac{3}{4}.$$

Vậy giá trị nhỏ nhất của $M$ là $\dfrac{3}{4}$, đạt được khi $m = n = 1$ hay $a + b + c = 0$ và $a = c$. $\square$

*Nhận xét.* Có khá đông bạn tham gia giải đúng (nhiều bạn dùng đạo hàm), tiêu biểu ở Bắc Ninh, Hà Nội, Nghệ An, Tiền Giang, Thanh Hóa, Vĩnh Phúc, Phú Thọ, Thái Bình, Quảng Bình, Quảng Nam. — *Nguyễn Thanh Hồng*

---

## Bài T9/411

*Cho hai đa thức với hệ số thực $P(x)$ và $Q(x)$ thỏa mãn*

$$P\big(1 + x + Q(x) + (Q(x))^2\big) = Q\big(1 + x + P(x) + (P(x))^2\big)$$

*với mọi $x \in \mathbb{R}$. Chứng minh rằng nếu phương trình $P(x) = Q(x)$ có nghiệm thực thì $P(x) \equiv Q(x)$.*

**Lời giải.** Giả sử $a \in \mathbb{R}$ mà $P(a) = Q(a)$. Xét $b = 1 + a + Q(a) + (Q(a))^2 = 1 + a + P(a) + (P(a))^2$. Từ giả thiết, suy ra $P(b) = Q(b)$.

Chú ý $b = \dfrac{3}{4} + a + \left(Q(a) + \dfrac{1}{2}\right)^2 > a$.

Do đó nếu xét dãy số $(x_n)$ với $x_0 = a$, $x_{n+1} = 1 + x_n + Q(x_n) + (Q(x_n))^2$, $n = 0, 1, 2, 3, \dots$, chứng minh bằng quy nạp theo $n$ theo cách như trên, ta có $x_0 < x_1 < x_2 < x_3 < \dots < x_n < \dots$ và $P(x_i) = Q(x_i), \; \forall i = 0, 1, \dots, n, \dots$.

Từ đó suy ra $P(x) \equiv Q(x)$. $\square$

*Nhận xét.* Do sơ suất, đề bài bị nhầm lẫn. Xin được sửa lại như trên. Tòa soạn thành thật xin lỗi bạn đọc. — *Nguyễn Minh Đức*

---

## Bài T10/411

*Cho các số dương $a, b, c, d$ thỏa mãn điều kiện $a \ge b \ge c \ge d$ và $abcd = 1$. Tìm hằng số $k$ nhỏ nhất sao cho bất đẳng thức sau đúng:*

$$\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} + \frac{k}{d + 1} \ge \frac{3 + k}{2}.$$

**Lời giải.** *(Theo bạn Dương Quốc Khánh, 11B1, THPT Lê Hồng Phong, Biên Hòa, Đồng Nai).*

Cho $a = b = c = t$, $d = \dfrac{1}{t^3}$ ($t \ge 1$). Khi đó ta có:

$$\frac{3}{t + 1} + \frac{k}{\dfrac{1}{t^3} + 1} \ge \frac{3 + k}{2} \quad \text{với mọi } t \ge 1.$$

Cho $t \to +\infty$ ta được $k \ge \dfrac{3 + k}{2} \Leftrightarrow k \ge 3$.

Tiếp theo ta chứng minh BĐT đã cho đúng với $k = 3$, tức là:

$$\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} + \frac{3}{d + 1} \ge \frac{3 + 3}{2} = 3. \qquad (1)$$

Thật vậy do $a \ge b \ge c \ge d$ và $abcd = 1$ nên $\sqrt{ab} \ge 1 \ge \sqrt{cd} \ge d$. Từ đó, ta có $(\sqrt{a} - \sqrt{b})^2(\sqrt{ab} - 1) \ge 0 \Leftrightarrow$

$$\frac{1}{a + 1} + \frac{1}{b + 1} \ge \frac{2}{1 + \sqrt{ab}}. \qquad (2)$$

Lại do $d \le \sqrt{cd}$ nên

$$\frac{2}{1 + \sqrt{ab}} = \frac{2}{1 + \dfrac{1}{\sqrt{cd}}} \ge \frac{2}{1 + \dfrac{1}{d}} = \frac{2d}{d + 1}. \qquad (3)$$

Từ (2) và (3) suy ra:

$$\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{2}{d + 1} \ge \frac{2d}{d + 1} + \frac{2}{d + 1} = 2. \qquad (4)$$

Do $cd \le 1$ nên:

$$\frac{1}{c + 1} + \frac{1}{d + 1} \ge \frac{1}{c + 1} + \frac{1}{\dfrac{1}{c} + 1} = 1. \qquad (5)$$

Từ (4) và (5) ta suy ra (1). Vậy $k_{\min} = 3$. $\square$

*Nhận xét.* Nhiều bạn tham gia giải với cách giải phong phú, tiêu biểu ở Vĩnh Phúc, Hà Nội, Nam Định, Nghệ An, Quảng Trị, Bà Rịa – Vũng Tàu. — *Đặng Hùng Thắng*

---

## Bài T11/411

*Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$\{f(x + y)\} = \{f(x) + f(y)\} \quad \text{với mọi } x, y \in \mathbb{R} \qquad (1)$$

*(trong đó $[t]$ là số nguyên lớn nhất không vượt quá $t$ và $\{t\} = t - [t]$).*

**Lời giải.** Từ giả thiết, ta có:

$$f(x + y) - [f(x + y)] = f(x) + f(y) - [f(x) + f(y)] \quad \text{với mọi } x, y \in \mathbb{R},$$

hay:

$$f(x + y) - f(x) - f(y) = [f(x + y)] - [f(x) + f(y)] \quad \text{với mọi } x, y \in \mathbb{R}. \qquad (2)$$

Nhận xét rằng vế trái của (2) là hàm số liên tục theo $x$ ứng với mọi $y$ cố định cho trước còn vế phải nhận các giá trị nguyên, nên từ (2) suy ra:

$$f(x + y) - f(x) - f(y) = C \in \mathbb{Z} \quad \text{với mọi } x, y \in \mathbb{R}. \qquad (3)$$

Đặt $f(x) = -C + g(x)$, thì $g: \mathbb{R} \to \mathbb{R}$ cũng là hàm liên tục. Thế vào (3), ta thu được phương trình hàm Cauchy $g(x + y) = g(x) + g(y)$ với mọi $x, y \in \mathbb{R}$, có nghiệm $g(t) = at$, $a \in \mathbb{R}$ tùy ý.

Suy ra $f(t) = at - C$, $C \in \mathbb{Z}$. Thử lại ta thấy hàm số $f(t) = at - C$, $C \in \mathbb{Z}$ thỏa mãn (1). $\square$

*Nhận xét.* Rất ít bạn gửi lời giải bài này; các bạn có lời giải đúng đến từ Vĩnh Phúc, Nghệ An, Quảng Trị, Quảng Ngãi. — *Nguyễn Văn Mậu*

---

## Bài T12/411

*Cho tam giác $ABC$, $P$ là điểm bất kì nằm trong tam giác. Gọi $d_a, d_b, d_c$ lần lượt là khoảng cách từ $P$ đến $BC, CA, AB$. Gọi $R_a, R_b, R_c$ lần lượt là bán kính đường tròn ngoại tiếp các tam giác $PBC, PCA, PAB$. Chứng minh rằng*

$$\frac{(d_a + d_b + d_c)^2}{PA \cdot PB \cdot PC} \ge \frac{\sqrt{3}}{2}\left(\frac{\sin A}{R_a} + \frac{\sin B}{R_b} + \frac{\sin C}{R_c}\right).$$

**Lời giải.** Đặt $BC = a$, $CA = b$, $AB = c$.

**Bổ đề.** *Nếu điểm $P$ nằm trong tam giác $ABC$ thì $(PA + PB + PC)^2 \ge \sqrt{3}(aPA + bPB + cPC)$.*

*Chứng minh.* Vì $\widehat{BPC} + \widehat{CPA} + \widehat{APB} = 2\pi$ nên $\cos\widehat{BPC} + \cos\widehat{CPA} + \cos\widehat{APB} \ge -\dfrac{3}{2}$ (kết quả quen thuộc). Theo định lí côsin, BĐT Bunyakovsky, ta có:

$$\begin{aligned}
a^2 PA + b^2 PB + c^2 PC &= PA(PB^2 + PC^2) + PB(PC^2 + PA^2) + PC(PA^2 + PB^2) \\
&\quad - 2PA \cdot PB \cdot PC(\cos\widehat{BPC} + \cos\widehat{CPA} + \cos\widehat{APB}) \\
&\le PA(PB^2 + PC^2) + PB(PC^2 + PA^2) + PC(PA^2 + PB^2) + 3PA \cdot PB \cdot PC \\
&= (PA + PB + PC)(PB \cdot PC + PC \cdot PA + PA \cdot PB) \le \frac{1}{3}(PA + PB + PC)^3.
\end{aligned}$$

Từ đó, lại theo BĐT Bunyakovsky, ta có:

$$(PA + PB + PC)^4 \ge 3(a^2 PA + b^2 PB + c^2 PC)(PA + PB + PC) \ge 3(aPA + bPB + cPC)^2,$$

hay $(PA + PB + PC)^2 \ge \sqrt{3}(aPA + bPB + cPC)$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều và $P$ là tâm của tam giác đều đó.

*Trở lại giải bài toán T12.* Gọi $A', B', C'$ theo thứ tự là hình chiếu của $P$ trên $BC, CA, AB$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-10-t12-411.svg' | relative_url }}" alt="Hình vẽ Bài T12/411 — Tam giác ABC và hình chiếu của điểm P">
</figure>

Ta có $PA' \cdot a = 2S_{PBC} = PB \cdot PC \sin\widehat{BPC}$. Gọi $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$, từ định lí sin ta có:

$$B'C' \cdot PA' = PA\sin A \cdot PA' = PA \cdot \frac{a}{2R} \cdot PA' = \frac{PA \cdot S_{PBC}}{2R} = \frac{1}{2R} PA \cdot PB \cdot PC \sin\widehat{BPC} = \frac{1}{2R} PA \cdot PB \cdot PC \cdot \frac{a}{2R_a} = \frac{1}{2} PA \cdot PB \cdot PC \cdot \frac{\sin A}{R_a}.$$

Tương tự $C'A' \cdot PB' = \dfrac{1}{2} PA \cdot PB \cdot PC \cdot \dfrac{\sin B}{R_b}$, $A'B' \cdot PC' = \dfrac{1}{2} PA \cdot PB \cdot PC \cdot \dfrac{\sin C}{R_c}$.

Theo bổ đề trên (áp dụng cho tam giác $A'B'C'$ và điểm $P$), chú ý rằng $d_a = PA'$, $d_b = PB'$, $d_c = PC'$, ta có:

$$\frac{(d_a + d_b + d_c)^2}{PA \cdot PB \cdot PC} \ge \frac{\sqrt{3}}{2}\left(\frac{\sin A}{R_a} + \frac{\sin B}{R_b} + \frac{\sin C}{R_c}\right). \quad \square$$

*Nhận xét.* Tuyên dương các bạn có lời giải tương đối tốt ở Bắc Ninh và Nghệ An. — *Nguyễn Minh Hà*

---

## Bài L1/411

*Một ống thủy tinh hình trụ thẳng dài $20\text{ cm}$, kín hai đầu, được đặt cố định và nghiêng góc $40^\circ$ so với phương ngang tại nơi có gia tốc trọng trường bằng $9{,}8\text{ m/s}^2$. Bên trong ống có một quả cầu nhỏ nặng $0{,}1\text{ g}$ và tích điện $q = 5\ \mu\text{C}$. Biết đường kính của quả cầu nhỏ hơn đường kính ống thủy tinh và hệ số ma sát giữa quả cầu và thành ống là $0{,}06$. Ban đầu quả cầu nằm yên tại đầu dưới của ống thủy tinh. Người ta tạo ra một điện trường đều nằm ngang và có cường độ $520\text{ V/m}$ ở không gian xung quanh ống thủy tinh làm cho quả cầu chuyển động trong ống. Va chạm giữa quả cầu với hai đầu ống là hoàn toàn đàn hồi. Điện tích của quả cầu không bị ảnh hưởng bởi ma sát và va chạm giữa quả cầu với ống.*
- *a) Tính quãng đường mà quả cầu đi được cho đến khi dừng lại.*
- *b) Sau đó, người ta đột ngột đổi chiều điện trường. Tính quãng đường quả cầu đi thêm được.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-10-l1-411.svg' | relative_url }}" alt="Hình vẽ Bài L1/411 — Các lực tác dụng lên quả cầu trong ống nghiêng">
</figure>

a) Sau một số lần va chạm với đầu trên của ống, quả cầu sẽ dừng lại ở đầu này. Phần thế năng tăng thêm bằng tổng đại số công của lực điện trường và công của lực ma sát:

$$mgL\sin\alpha = qEL\cos\alpha - \mu(qE\sin\alpha + mg\cos\alpha) \cdot s.$$

Suy ra tổng quãng đường quả cầu đi được đến khi dừng là:

$$s = \frac{qEL\cos\alpha - mgL\sin\alpha}{\mu(qE\sin\alpha + mg\cos\alpha)}.$$

Thay số vào ta tính được $s = 1{,}87\text{ m}$.

b) Khi đột ngột đổi hướng điện trường, quả cầu sẽ chuyển động xuống. Sau một số lần va chạm với đáy dưới, quả cầu sẽ dừng lại ở đó. Độ biến thiên thế năng của quả cầu vẫn bằng tổng đại số công của lực điện trường và công của ma sát:

$$-mgL\sin\alpha = qEL\cos\alpha - \mu(qE\sin\alpha - mg\cos\alpha) \cdot s.$$

Suy ra tổng quãng đường quả cầu đi được đến khi dừng là:

$$s = \frac{qEL\cos\alpha + mgL\sin\alpha}{\mu(qE\sin\alpha - mg\cos\alpha)}.$$

Thay số ta tính được $s = 9{,}49\text{ m}$. $\square$

*Nhận xét.* Các bạn có lời giải đúng đến từ Nam Định, Hà Nam, Nghệ An, Đồng Tháp, Thái Bình. — *Nguyễn Xuân Quang*

---

## Bài L2/411

*Cho mạch điện như hình vẽ. Biết $u_{AB} = 150\sin 100\pi t \text{ (V)}$, vôn kế lí tưởng.*
- *a) Khi khóa $K$ đóng: $U_{AM} = 35\text{ V}$, $U_{MN} = 85\text{ V}$, công suất trên đoạn mạch $MN$ bằng $40\text{ W}$. Tính $R_0$, $R$ và độ tự cảm $L$ của cuộn dây.*
- *b) Khi khóa $K$ mở, điều chỉnh tụ điện $C$ để $U_C$ cực đại. Tính $U_{C\max}$ và $U_{AM}, U_{MN}$ khi đó.*
- *c) Khi khóa $K$ mở, điều chỉnh tụ điện $C$ để số chỉ của vôn kế là nhỏ nhất. Tìm $C$ và chỉ số của vôn kế khi đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/figures/fig-10-l2-411.svg' | relative_url }}" alt="Hình vẽ Bài L2/411 — Mạch điện xoay chiều RLC có khóa K và vôn kế">
</figure>

**Lời giải.**

a) Khi khóa $K$ đóng. Ta có:

$$U_{AB}^2 = (U_R + U_{R_0})^2 + U_L^2 = (35 + U_{R_0})^2 + U_L^2 = (75\sqrt{2})^2 \qquad (1)$$

$$U_d^2 = U_{R_0}^2 + U_L^2 = 85^2. \qquad (2)$$

Giải hệ (1) và (2) ta được $U_{R_0} = 40\text{ V}$, $U_L = 75\text{ V}$.

$$\mathcal{P}_{MN} = U_{R_0} I = 40I = 40 \Rightarrow I = 1\text{ A}.$$

Suy ra $R_0 = 40\ \Omega$; $R = 35\ \Omega$; $Z_L = 75\ \Omega \Rightarrow L = \dfrac{0{,}75}{\pi}\text{ H}$.

b) Khi khóa $K$ mở. Điều chỉnh tụ điện $C$ để $U_C = U_{C\max}$ thì khi đó:

$$Z_C = \frac{(R + R_0)^2 + Z_L^2}{Z_L} = 150\ \Omega; \qquad U_{C\max} = \frac{U}{R + R_0}\sqrt{(R + R_0)^2 + Z_L^2} = 150\text{ V}$$

$$\Rightarrow I = \frac{U_{C\max}}{Z_C} = 1\text{ A} \Rightarrow U_{AM} = RI = 35\text{ V}, \quad U_{MN} = IZ_{MN} = 1 \cdot \sqrt{R_0^2 + Z_L^2} = 85\text{ V}.$$

c) Khi khóa $K$ mở. Ta có:

$$U_{MB} = \frac{U}{Z} Z_{MB} = U\sqrt{\frac{R_0^2 + (Z_L - Z_C)^2}{(R + R_0)^2 + (Z_L - Z_C)^2}} = U\sqrt{\frac{1600 + x}{5625 + x}} \quad \text{với } x = (Z_L - Z_C)^2.$$

$U_{MB}$ có cực tiểu khi $x = 0$, hay $Z_L = Z_C = 75\ \Omega \Rightarrow C = \dfrac{10^{-3}}{7{,}5\pi}\text{ F}$. Số chỉ của vôn kế là:

$$U_{MB} = U_{AB}\sqrt{\frac{1600}{5625}} = 40\sqrt{2}\text{ V}. \quad \square$$

*Nhận xét.* Nhiều bạn ở Quảng Nam, Bắc Ninh, Bắc Giang, Tiền Giang, Thái Bình, Hưng Yên, Hà Nam, Vĩnh Phúc, Nam Định, Nghệ An có lời giải tốt. — *Nguyễn Văn Thuận*
