---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 381 và Cuộc thi Kỉ niệm 45 năm THTT)"
slug: "11-giai-bai-ky-truoc-381"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 385
month: "07"
year: 2009
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/385/11-giai-bai-ky-truoc-381/
---

## Các bài của số 381

### ★ Bài T1/381

*Hãy sắp xếp các phân số sau theo thứ tự từ nhỏ đến lớn:*

$$\frac{1005}{2002},\quad \frac{1007}{2006},\quad \frac{1009}{2010},\quad \frac{1011}{2014}.$$

**Lời giải.** Biến đổi:

$$\frac{1005}{2002} = \frac{1001}{2002} + \frac{4}{2002} = \frac{1}{2} + \frac{2}{1001}.$$

Tương tự có:

$$\frac{1007}{2006} = \frac{1}{2} + \frac{2}{1003};\qquad \frac{1009}{2010} = \frac{1}{2} + \frac{2}{1005};\qquad \frac{1011}{2014} = \frac{1}{2} + \frac{2}{1007}.$$

Do $\dfrac{2}{1001} > \dfrac{2}{1003} > \dfrac{2}{1005} > \dfrac{2}{1007}$ nên

$$\frac{1011}{2014} < \frac{1009}{2010} < \frac{1007}{2006} < \frac{1005}{2002}. \qquad \square$$

**Nhận xét.** 1) Bài toán tổng quát hơn đòi hỏi so sánh hai phân số $\dfrac{a}{b}$ và $\dfrac{a+2}{b+4}$ với $a, b$ là các số nguyên dương. Ta có $\dfrac{a}{b} - \dfrac{a+2}{b+4} = \dfrac{2(2a - b)}{b(b+4)}$, suy ra $\dfrac{a}{b} > \dfrac{a+2}{b+4} \Leftrightarrow 2a > b$. Từ đó cũng dẫn đến kết quả như trên. Nhiều bạn đọc ở Vĩnh Phúc, Phú Thọ, Nghệ An, Nam Định, Hải Phòng, Hà Tĩnh, Đà Nẵng, Bình Định có lời giải tổng quát và gọn đẹp. *(Việt Hải)*

---

### ★ Bài T2/381

*Cho tam giác $ABC$ cân tại $A$. Lấy điểm $M$ trong tam giác sao cho $\widehat{MAC} = \widehat{MBA} = \widehat{MCB}$. Hãy so sánh diện tích hai tam giác $ABM$ và $CBM$.*

**Lời giải.** Vì $\triangle ABC$ cân tại $A$, từ giả thiết suy ra $\widehat{MBC} = \widehat{MCA}$, do đó $\widehat{BMC} = \widehat{AMC}$. Kéo dài $BM$ cắt $AC$ tại $N$, hạ $CH \perp BN$, $AI \perp BN$, $CK \perp AM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/11-t2-381.svg' | relative_url }}" alt="Hình vẽ Bài T2/381 — Tam giác cân ABC với điểm M bên trong">
  <figcaption>Hình vẽ Bài T2/381</figcaption>
</figure>

Ta thấy $\triangle ABI = \triangle CAK$ (cạnh huyền, góc nhọn), suy ra $AI = CK$ $(1)$.

Mặt khác, $\widehat{BMC} = \widehat{AMC} \Rightarrow \widehat{CMH} = \widehat{CMK} \Rightarrow CH = CK$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $CH = AI$, từ đó ta có $S_{ABM} = S_{CBM}$. $\square$

**Nhận xét.** 1) Tất cả các bạn tham gia giải đều cho kết quả đúng. 2) Từ $CH = AI$ ta thấy $M$ phải thuộc trung tuyến kẻ từ đỉnh $B$, từ đó dễ dàng xác định được vị trí $M$. Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Nghệ An, Bình Định có lời giải tốt. *(Nguyễn Xuân Bình)*

---

### ★ Bài T3/381

*Tính tổng của tất cả các phân số có dạng $\dfrac{a}{b}$ trong đó $a, b$ là các ước số tự nhiên của $27000$ và $\text{ƯSCLN}(a, b) = 1$.*

**Lời giải.** Ta có $27000 = 2^3 \cdot 3^3 \cdot 5^3$. Do đó $\dfrac{a}{b}$ có dạng $2^i \cdot 3^j \cdot 5^k$ với $i, j, k \in D$, trong đó $D = \{-3, -2, -1, 0, 1, 2, 3\}$.

Vậy tổng của tất cả các phân số có dạng $\dfrac{a}{b}$ với $a, b$ thỏa mãn đầu bài là:

$$\begin{aligned}
\sum_{i,j,k \in D} 2^i \cdot 3^j \cdot 5^k &= (2^{-3} + 2^{-2} + \dots + 2^3)(3^{-3} + 3^{-2} + \dots + 3^3)(5^{-3} + 5^{-2} + \dots + 5^3) \\
&= 2^{-3}\cdot\frac{2^7 - 1}{2 - 1} \cdot 3^{-3}\cdot\frac{3^7 - 1}{3 - 1} \cdot 5^{-3}\cdot\frac{5^7 - 1}{5 - 1} = \frac{(2^7 - 1)(3^7 - 1)(5^7 - 1)}{2^6 \cdot 3^3 \cdot 5^3}. \qquad \square
\end{aligned}$$

**Nhận xét.** Điều mấu chốt của lời giải bài toán là: từ phân tích $27000 = 2^3 \cdot 3^3 \cdot 5^3$, các ước có dạng $2^m \cdot 3^n \cdot 5^p$ với $m, n, p \in \{0; 1; 2; 3\}$, do đó phân số $\dfrac{a}{b}$ tối giản có dạng $2^i \cdot 3^j \cdot 5^k$ với $i, j, k \in \{-3, -2, -1, 0, 1, 2, 3\}$. *(Trần Hữu Nam)*

---

### ★ Bài T4/381

*Cho $a, b, c$ thỏa mãn $a > 0$, $b \ge c$, $a^2 = bc$, $a + b + c = abc$. Chứng minh rằng $a \ge \sqrt{3}$, $b \ge \sqrt{3}$, $0 < c \le \sqrt{3}$.*

**Lời giải.**

**Cách 1.** Giả sử $c \le 0$ thì từ $a^2 = bc$ và $b \ge c$, $a > 0$ suy ra $c \le b < 0$. Ta có $a + b + c = abc = a^3$ nên $a - a^3 = -b - c \ge 2\sqrt{(-b)(-c)} = 2a$. Do đó $a^3 + a \le 0$, mâu thuẫn với $a > 0$. Vậy $c > 0$.

Kết hợp với $b \ge c$, $a^2 = bc$ suy ra $0 < c \le a \le b$.

$c^2 b \le abc = a + b + c \le 3b \Rightarrow c^2 \le 3 \Rightarrow 0 < c \le \sqrt{3}$.

Lại có $a^3 = abc = a + b + c \ge a + 2\sqrt{bc} = a + 2a$ nên $a^3 \ge 3a \Rightarrow a \ge \sqrt{3}$. Mà $b \ge a$ nên $b \ge \sqrt{3}$.

**Cách 2.** Từ giả thiết suy ra $\begin{cases} bc = a^2 \\ b + c = abc - a = a^3 - a. \end{cases}$

Vậy $b, c$ là nghiệm của phương trình $X^2 - (a^3 - a)X + a^2 = 0$, suy ra

$$\Delta = (a^3 - a)^2 - 4a^2 \ge 0 \Leftrightarrow (a^2 - 1)^2 \ge 4 \Rightarrow a \ge \sqrt{3} \quad (\text{do } a > 0).$$

Do đó $b + c = a(a - 1)(a + 1) > 0$, suy ra $b \ge c > 0$. Từ $b \ge c \Rightarrow b^2 \ge bc = a^2 \ge 3$ suy ra $b \ge \sqrt{3}$.

Mặt khác $a + b + c = abc \Leftrightarrow 1 = \dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca} \le \dfrac{1}{3} + \dfrac{1}{\sqrt{3}\,c} + \dfrac{1}{\sqrt{3}\,c} \Leftrightarrow \dfrac{2}{3} \le \dfrac{2}{\sqrt{3}\,c} \Leftrightarrow c \le \sqrt{3}$.

Vậy $a \ge \sqrt{3}$, $b \ge \sqrt{3}$, $0 < c \le \sqrt{3}$. $\square$

**Nhận xét.** Do sơ suất đề bài in nhầm thành $b > c$, hầu hết các bạn đều nhận xét rằng $b \ge c$. Các bạn có lời giải ngắn gọn, chính xác: Phạm Huy Hoàng, Lý Phụng Hoàng (Hà Nội), Hoàng Thị Kiều Oanh, Phạm Mỹ Linh (Vĩnh Phúc), Chu Hương Giang (Bắc Ninh), Trịnh Hồng Ngọc, Vũ Tuấn Linh (Phú Thọ), Nguyễn Thị Bạch Tuyết (Bình Định). *(Phạm Thị Bạch Ngọc)*

---

### ★ Bài T5/381

*Cho tứ giác $ABCD$ có $\widehat{ABC} = \widehat{ADC} = 90^\circ$ và $\widehat{BCD} < 90^\circ$. Trên tia đối của tia $AC$ lấy điểm $E$ sao cho $DA$ là tia phân giác của góc $BDE$. Gọi $M$ là điểm tùy ý nằm giữa $D$ và $E$, trên tia đối của tia $BE$ lấy điểm $N$ sao cho $\widehat{NCB} = \widehat{MCD}$. Chứng minh rằng $MC$ là tia phân giác của góc $DMN$.*

**Lời giải.** Gọi $O$ là tâm của đường tròn ngoại tiếp tứ giác $ABCD$, $O$ chính là trung điểm của $AC$. Ta có $\widehat{EDB} = 2\widehat{D_1} = 2\widehat{C_1} = \widehat{EOB}$, do đó tứ giác $EBOD$ nội tiếp, mà $OB = OD$, suy ra $EO$ là phân giác của góc $\widehat{DEB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/11-t5-381.svg' | relative_url }}" alt="Hình vẽ Bài T5/381 — Tứ giác ABCD và tâm đường tròn bàng tiếp C">
  <figcaption>Hình vẽ Bài T5/381</figcaption>
</figure>

Lại có $DA$ là phân giác của $\widehat{EDB}$, $DA \perp DC$ nên $DC$ là phân giác ngoài của góc $D$ của tam giác $EDB$. Như vậy $C$ chính là tâm đường tròn bàng tiếp góc $E$ của $\triangle DEB$, suy ra

$$\widehat{BCD} = 90^\circ - \frac{\widehat{BED}}{2}. \qquad (1)$$

Từ $M$ kẻ tiếp tuyến $MN'$ của đường tròn $(C)$ ($N'$ thuộc tia đối của tia $BE$), ta cũng có

$$\widehat{MCN'} = 90^\circ - \frac{\widehat{BED}}{2}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta có $\widehat{DCM} = \widehat{BCN'}$ nên $\widehat{BCN} = \widehat{BCN'}$, suy ra $N \equiv N'$. Vậy $MC$ là phân giác của góc $\widehat{DMN}$. $\square$

**Nhận xét.** Hai bạn Nguyễn Hữu Sơn (Thái Nguyên) và Phạm Quốc Việt (Quảng Ngãi) còn nhận xét rằng trong bài toán trên, $3$ đường thẳng $BD, MN, PQ$ đồng quy ($P, Q$ lần lượt là giao điểm của $AD$ và $CM$, $AB$ và $CN$). *(Phan Thị Minh Nguyệt)*

---

### ★ Bài T6/381

*Chứng minh rằng phương trình $x^3 + 3y^3 = 5$ có vô số nghiệm hữu tỉ.*

**Lời giải.** Xét các dãy số nguyên $(x_n), (y_n)$ và $(z_n)$ được xác định bằng truy hồi như sau:

$$x_0 = 2,\; y_0 = -1,\; z_0 = 1;\qquad x_{n+1} = x_n(x_n^3 + 6y_n^3);\qquad y_{n+1} = -y_n(2x_n^3 + 3y_n^3);\qquad z_{n+1} = z_n(x_n^3 - 3y_n^3).$$

Ta sẽ chứng minh bằng quy nạp rằng

$$x_n^3 + 3y_n^3 = 5z_n^3. \qquad (1)$$

Với $n = 0$ thì đẳng thức $(1)$ đúng. Giả sử đẳng thức $(1)$ đúng với $n$. Ta phải chứng minh $(1)$ đúng với $n + 1$, tức là chứng minh $x_{n+1}^3 + 3y_{n+1}^3 = 5z_{n+1}^3$ $(2)$. Thật vậy:

$$(2) \Leftrightarrow x_n^3(x_n^3 + 6y_n^3)^3 - 3y_n^3(2x_n^3 + 3y_n^3)^3 = 5z_n^3(x_n^3 - 3y_n^3)^3$$

$$\Leftrightarrow x_n^3(x_n^3 + 6y_n^3)^3 - 3y_n^3(2x_n^3 + 3y_n^3)^3 = (x_n^3 + 3y_n^3)(x_n^3 - 3y_n^3)^3. \qquad (3)$$

Biến đổi $(3)$ ta thấy vế trái bằng vế phải. Vậy $(1)$ được chứng minh. Từ đó dễ thấy $z_n \neq 0$, $\forall n$ và $\left(\dfrac{x_n}{z_n};\, \dfrac{y_n}{z_n}\right)$ ($n = 1, 2, \dots$) là nghiệm hữu tỉ của phương trình $x^3 + 3y^3 = 5$.

Ta sẽ chứng minh $\left(\dfrac{x_n}{z_n};\, \dfrac{y_n}{z_n}\right) \neq \left(\dfrac{x_m}{z_m};\, \dfrac{y_m}{z_m}\right)$ nếu $n \neq m$.

Thật vậy bằng quy nạp ta thấy $x_n$ chẵn và $y_n, z_n$ lẻ với mọi $n$. Do đó $x_n^3 + 6y_n^3 \equiv 2 \pmod{4}$. Từ đó ta thấy $x_n = 2^{n+1} A_n$ với $A_n$ là số lẻ.

Giả sử $\exists m > n$ sao cho $\left(\dfrac{x_n}{z_n};\, \dfrac{y_n}{z_n}\right) = \left(\dfrac{x_m}{z_m};\, \dfrac{y_m}{z_m}\right)$, khi đó $\dfrac{x_n}{z_n} = \dfrac{x_m}{z_m} \Leftrightarrow x_n z_m = x_m z_n$. Suy ra $2^{n+1} A_n z_m = 2^{m+1} A_m z_n \Rightarrow A_n z_m = 2^{m-n} A_m z_n$. Đây là điều vô lí vì vế trái lẻ. Vậy phương trình $x^3 + 3y^3 = 5$ có vô số nghiệm hữu tỉ. $\square$

**Nhận xét.** Đây là một bài toán khó nên chỉ có ít bạn gửi bài tham gia giải. Rất tiếc không bạn nào giải được đúng bài toán này. *(Đặng Hùng Thắng)*

---

### ★ Bài T7/381

*Giả sử $a, b, c$ là độ dài ba cạnh của một tam giác, chứng minh bất đẳng thức*

$$\frac{1}{\sqrt{ab + ac}} + \frac{1}{\sqrt{bc + ba}} + \frac{1}{\sqrt{ca + cb}} \ge \frac{1}{\sqrt{a^2 + bc}} + \frac{1}{\sqrt{b^2 + ac}} + \frac{1}{\sqrt{c^2 + ab}}.$$

**Lời giải.** Không giảm tính tổng quát có thể giả sử $a \le b \le c$.

**Cách 1.** Áp dụng BĐT Cauchy cho hai số dương ta có

$$\frac{1}{\sqrt{ab + ac}} = \frac{\sqrt{a^2 + bc}}{\sqrt{(ab + ac)(a^2 + bc)}} \ge \frac{2\sqrt{a^2 + bc}}{a^2 + bc + ab + ac}.$$

Suy ra $\dfrac{1}{\sqrt{ab + ac}} - \dfrac{1}{\sqrt{a^2 + bc}} \ge \dfrac{(a - b)(a - c)}{\sqrt{a^2 + bc}\,(a + b)(a + c)}$.

Tương tự có các BĐT hoán vị vòng quanh. Như vậy, ta chỉ cần chứng minh BĐT mạnh hơn sau:

$$x(a - b)(a - c) + y(b - a)(b - c) + z(c - a)(c - b) \ge 0 \qquad (*)$$

trong đó $x = \dfrac{1}{\sqrt{a^2+bc}\,(a+b)(a+c)}$, $y = \dfrac{1}{\sqrt{b^2+ac}\,(b+a)(b+c)}$, $z = \dfrac{1}{\sqrt{c^2+ab}\,(c+a)(c+b)}$.

Do $a \le b \le c$ nên $(a+b)(a+c) \le (b+c)(b+a) \le (c+a)(c+b)$. Ngoài ra, vì $a, b, c$ là ba cạnh của một tam giác ta có

$$(a - b)(a + b - c) \le 0 \Leftrightarrow a^2 + bc \le b^2 + ca; \qquad (b - c)(b + c - a) \le 0 \Leftrightarrow b^2 + ca \le c^2 + ab.$$

Do đó $x \ge y \ge z$. Theo BĐT Schur suy rộng ta được BĐT $(*)$ đúng *(xem thêm THTT số 348, tháng 6/2006)*. Từ đó nhận được BĐT cần chứng minh.

**Cách 2.** *(Theo bạn Trần Trung Kiên, 11 Toán, THPT chuyên Hà Nam, Hà Nam).* Ta có

$$(c - a)(c - b) \ge 0 \Leftrightarrow c^2 + ab \ge ca + cb \Leftrightarrow \frac{1}{\sqrt{ca + cb}} \ge \frac{1}{\sqrt{c^2 + ab}}. \qquad (1)$$

Ta sẽ chứng minh

$$\frac{1}{\sqrt{bc + ba}} + \frac{1}{\sqrt{ab + ac}} \ge \frac{1}{\sqrt{a^2 + bc}} + \frac{1}{\sqrt{b^2 + ac}} \Leftrightarrow \frac{1}{\sqrt{ab + ac}} - \frac{1}{\sqrt{b^2 + ac}} \ge \frac{1}{\sqrt{a^2 + bc}} - \frac{1}{\sqrt{bc + ba}}. \qquad (2)$$

Thật vậy, quy đồng mẫu số rồi nhân với biểu thức liên hợp tương ứng, ta biến đổi được BĐT trên về dạng tương đương sau:

$$\frac{(b - a)b}{\sqrt{b^2 + ac}\sqrt{ab + ac}\left(\sqrt{b^2 + ac} + \sqrt{ab + ac}\right)} \ge \frac{(b - a)a}{\sqrt{a^2 + bc}\sqrt{bc + ba}\left(\sqrt{a^2 + bc} + \sqrt{bc + ba}\right)}. \qquad (3)$$

Thật vậy, ta có $(c - a)(b - a) \ge 0 \Leftrightarrow a^2 + bc \le ab + ac \Leftrightarrow \sqrt{a^2 + bc} \le \sqrt{ab + ac}$ $(4)$, và $(b - a)(b - c) \le 0 \Leftrightarrow \sqrt{b^2 + ac} \le \sqrt{ab + bc}$ $(5)$.

Từ $(4)$ và $(5)$ suy ra $a\sqrt{b^2+ac}\sqrt{ab+ac}\left(\sqrt{b^2+ac}+\sqrt{ab+ac}\right) \le b\sqrt{a^2+bc}\sqrt{bc+ba}\left(\sqrt{a^2+bc}+\sqrt{bc+ba}\right)$. Từ đây, vì $b \ge a$ nên ta có BĐT $(3)$ đúng, do đó BĐT $(2)$ đúng. Từ $(1)$ và $(2)$ ta được BĐT cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\square$

**Nhận xét.** Theo cách 2, chỉ cần $a, b, c$ là ba số dương. Theo cách 1, có thể tổng quát cho căn bậc $n$. Các bạn có lời giải tốt: Trần Anh Tuấn (Bắc Ninh), Lê Thanh Nhàn (Đồng Tháp), Chu Khánh Dư (Thái Bình), Lê Thanh Phúc (TT. Huế), Phạm Ngọc Điệp (Lào Cai), Nguyễn Mạnh Quân (Vĩnh Phúc), Nguyễn An Tịnh (Nghệ An). *(Nguyễn Thanh Hồng)*

---

### ★ Bài T8/381

*Cho hình hộp $ABCD.A'B'C'D'$. Gọi $S_1, S_2, S_3$ lần lượt là diện tích của các mặt $ABCD, ABB'A', ADD'A'$. Biết tổng bình phương diện tích của tất cả các mặt của tứ diện $AB'CD'$ bằng $3$. Tìm giá trị nhỏ nhất của biểu thức*

$$T = 2\left(\frac{1}{S_1} + \frac{1}{S_2} + \frac{1}{S_3}\right) + 3(S_1 + S_2 + S_3).$$

**Lời giải.**

**Bổ đề 1.** *Trong một tứ diện, giả sử $S_1, S_2$ là diện tích của hai mặt có chung cạnh $a$; $\alpha$ là số đo của góc phẳng nhị diện cạnh $a$; $b$ là cạnh đối diện với $a$; $\varphi$ là góc giữa hai cạnh $a$ và $b$. Khi đó ta có hệ thức*

$$S_1^2 + S_2^2 - 2S_1 S_2 \cos\alpha = \frac{(ab\sin\varphi)^2}{4}.$$

*Chứng minh.* Gọi $h_1, h_2$ là độ dài các đường cao kẻ xuống cạnh đáy $a$ tương ứng với các tam giác có diện tích $S_1, S_2$. Chiếu tứ diện lên một mặt phẳng vuông góc với cạnh $a$, ta được ảnh của tứ diện là tam giác có độ dài các cạnh lần lượt là $h_1, h_2$ và $b\sin\varphi$; góc xen giữa các cạnh $h_1, h_2$ là $\alpha$. Áp dụng định lí côsin cho tam giác này, ta được $h_1^2 + h_2^2 - 2h_1h_2\cos\alpha = (b\sin\varphi)^2$, nhân hai vế với $\dfrac{a^2}{4}$ ta được điều phải chứng minh.

**Bổ đề 2.** *Theo kí hiệu trong đề bài, gọi $S_a, S_b, S_c, S_d$ tương ứng là diện tích các mặt đối diện với các đỉnh $A, B', C, D'$ của tứ diện $AB'CD'$. Ta có hệ thức $S_a^2 + S_b^2 + S_c^2 + S_d^2 = S_1^2 + S_2^2 + S_3^2$.*

*Chứng minh.* Gọi $\alpha, \beta, \gamma$ là các góc phẳng nhị diện cạnh $CD', D'B', B'C$ của tứ diện $AB'CD'$. Từ Bổ đề 1 ta có:

$$S_a^2 + S_b^2 - 2S_a S_b \cos\alpha = \frac{\left(AB' \cdot CD' \sin(AB', CD')\right)^2}{4} = S_2^2,$$

và tương tự $S_a^2 + S_c^2 - 2S_a S_c \cos\beta = S_1^2$, $S_a^2 + S_d^2 - 2S_a S_d \cos\gamma = S_3^2$. Cộng theo vế ba hệ thức trên và lưu ý rằng $S_b\cos\alpha + S_c\cos\beta + S_d\cos\gamma = S_a$, ta được $S_a^2 + S_b^2 + S_c^2 + S_d^2 = S_1^2 + S_2^2 + S_3^2$.

Trở lại bài toán. Từ Bổ đề 2 và giả thiết ta có $S_1^2 + S_2^2 + S_3^2 = 3 \Rightarrow S_1, S_2, S_3 \in (0;\, \sqrt{3})$.

Ta chứng minh bất đẳng thức:

$$\frac{2}{x} + 3x \ge \frac{1}{2}x^2 + \frac{9}{2}, \qquad \forall x \in (0;\, \sqrt{3}). \qquad (1)$$

Thật vậy, $(1) \Leftrightarrow x^3 - 6x^2 + 9x - 4 \le 0 \Leftrightarrow (x - 1)^2(x - 4) \le 0$, đúng với mọi $x \in (0;\, \sqrt{3})$. Đẳng thức xảy ra khi và chỉ khi $x = 1$.

Áp dụng $(1)$ cho $S_1, S_2, S_3$ ta có

$$T = 2\left(\frac{1}{S_1} + \frac{1}{S_2} + \frac{1}{S_3}\right) + 3(S_1 + S_2 + S_3) \ge \frac{1}{2}(S_1^2 + S_2^2 + S_3^2) + \frac{27}{2} = 15.$$

Vậy $\min T = 15$ khi $S_1 = S_2 = S_3 = 1$. $\square$

**Nhận xét.** Hai bạn có lời giải tốt: Trần Trung Kiên (Hà Nam), Lê Văn Huỳnh (Hải Dương). *(Nguyễn Anh Dũng)*

---

### ★ Bài L1/381

*Trên mặt phẳng nằm ngang có hệ như hình vẽ. Cho biết nguồn điện có suất điện động $E$, tụ điện có điện dung $C$. $AP$ và $DF$ là hai thanh kim loại dài, đặt song song với nhau, cách nhau một khoảng $d$. Thanh dẫn $MN$ có khối lượng $m$, chiều dài $d$, tựa trên hai thanh kim loại và có thể chuyển động tịnh tiến dọc theo hai thanh đó. Hệ được đặt trong từ trường đều có cảm ứng từ $\vec{B}$ hướng thẳng đứng vuông góc với mặt phẳng khung dây. Ban đầu khóa $K$ ở chốt $Q$. Sau khoảng thời gian đủ lớn chuyển khóa $K$ sang chốt $A$.*

1. *Khóa $K$ chuyển sang chốt $A$, sau một thời gian ngắn thì thanh $MN$ đạt vận tốc ổn định. Giải thích hiện tượng trên và tính vận tốc ổn định của thanh $MN$ khi đó.*
2. *Tính nhiệt lượng tổng cộng tỏa ra trong mạch sau khi đóng khóa $K$ vào chốt $A$. Bỏ qua mọi ma sát, xem điện trở của mạch là đủ lớn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/11-l1-381.svg' | relative_url }}" alt="Hình vẽ Bài L1/381 — Khung dây APDF, thanh dẫn MN, nguồn E và tụ điện C">
  <figcaption>Hình vẽ Bài L1/381</figcaption>
</figure>

**Lời giải.**
- Khi khóa $K$ ở chốt $Q$, tụ điện được tích điện. Sau một thời gian đủ lớn, điện tích trên tụ điện là $q_0 = CE$.
- Khi khóa $K$ ở chốt $A$, tụ điện phóng điện qua thanh $MN$. Lực từ xuất hiện tác dụng lên thanh $MN$ làm thanh dịch chuyển về bên phải. Trong suốt quá trình tụ phóng điện, điện áp của tụ giảm dần nên cường độ dòng điện qua thanh $MN$ cũng giảm dần, do đó lực từ tác dụng lên thanh cũng giảm dần. Thanh $MN$ đạt được vận tốc ổn định ($v_c$) khi dòng điện qua thanh bằng không. Tại thời điểm này suất điện động cảm ứng trên thanh $MN$ có giá trị bằng điện áp ổn định $U_c$ của tụ điện: $U_c = E_c = Bv_c d$.
- Xét tại thời điểm $t$ (khi khóa $K$ đã ở chốt $A$), thanh $MN$ chuyển động với vận tốc $v$, cường độ dòng điện trong mạch là $i$. Áp dụng định luật II Newton: $a = \dfrac{F}{m} = \dfrac{iBd}{m}$, suy ra $\Delta v = \dfrac{iBd}{m}\Delta t$, ở đây $i\Delta t = -\Delta q = -(q - q_0)$ (vì tụ đang phóng điện). Do đó

$$\Delta v = -\frac{Bd(q - q_0)}{m} = v - v_0 = v. \qquad (1)$$

- Khi đạt vận tốc ổn định $v_c$, điện tích trên tụ là $q = Bv_c d C$. Từ $(1)$ suy ra $mv_c = -Bd(Bv_c d C - CE)$, hay

$$v_c = \frac{BdCE}{m + B^2 d^2 C}.$$

- Áp dụng định luật bảo toàn năng lượng ta có nhiệt lượng tỏa ra:

$$Q = \frac{1}{2}CE^2 - \left(\frac{1}{2}mv_c^2 + \frac{1}{2}CB^2 v_c^2 d^2\right) = \frac{mCE^2}{2(m + B^2 d^2 C)}. \qquad \square$$

**Nhận xét.** Các bạn có lời giải tốt ở Quảng Ngãi, Hải Dương, Cà Mau, Nghệ An. *(Nguyễn Văn Thuận)*

---

### ★ Bài L2/381

*Hai pittông có chiều dài không đáng kể, khối lượng bằng nhau và bằng $m$ được đặt trong một xilanh thẳng đứng chứa khí và đang ở trạng thái cân bằng nhiệt động như hình vẽ. Pittông trên được đẩy chậm để nén khí cho đến khi nó đi qua vị trí ban đầu của pittông dưới.*

1. *Hỏi khi đó pittông dưới đang ở vị trí nào? Cho tiết diện ngang của xilanh là $S$, áp suất khí quyển là $p_0$. Bỏ qua mọi ma sát, coi nhiệt độ khí không thay đổi.*
2. *Tính công đã thực hiện.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/11-l2-381.svg' | relative_url }}" alt="Hình vẽ Bài L2/381 — Hai pittông trong xilanh thẳng đứng">
  <figcaption>Hình vẽ Bài L2/381</figcaption>
</figure>

**Lời giải.**

1) Ở trạng thái ban đầu áp suất và thể tích khí của các ngăn như sau:
- Ngăn trên: $p_1 = p_0 + \dfrac{mg}{S}$, $V_1 = Sl$.
- Ngăn dưới: $p_2 = p_0 + \dfrac{2mg}{S}$, $V_2 = Sl$.

Lúc sau, giả sử pittông dưới đi xuống một đoạn $x$ ($0 < x < l$):
- Ngăn trên: $p'_1$, $V'_1 = Sx$.
- Ngăn dưới: $p'_2$, $V'_2 = S(l - x)$, với $p'_2 = p'_1 + \dfrac{mg}{S}$.

Áp dụng định luật Bôilơ – Mariốt cho khí ở mỗi ngăn ta đi đến phương trình

$$x^2 + 2\left(\frac{p_0 S}{mg} + 1\right)lx - \left(\frac{p_0 S}{mg} + 1\right)l^2 = 0.$$

Giải PT này, loại nghiệm âm ta được

$$x = l\sqrt{\left(\frac{p_0 S}{mg} + 1\right)^2 + \left(\frac{p_0 S}{mg} + 1\right)} - l\left(\frac{p_0 S}{mg} + 1\right).$$

2) Khí ở hai ngăn đã nhận được một công là $A = p_1 V_1 \ln\dfrac{V_1}{V'_1} + p_2 V_2 \ln\dfrac{V_2}{V'_2}$.

Công mà trọng lực thực hiện lên hai pittông là $A_1 = mg(2l - x)$ *(trên bản in gốc ghi $mg(2l - x)$; cụ thể pittông trên đi xuống $l$, pittông dưới đi xuống $x$, nên tổng công trọng lực là $mg(l + x)$)*.

Công mà khí quyển đã thực hiện là $A_2 = p_0 l S$.

Do vậy, công cần phải đẩy pittông bên trên là $A_0 = A - A_1 - A_2$. $\square$

**Nhận xét.** Hầu hết các bạn chỉ giải đúng câu 1). Trong câu 2) đa số bạn không tính đến công của khí quyển thực hiện trong quá trình. *(Nguyễn Xuân Quang)*

---

## Cuộc thi giải toán Kỉ niệm 45 năm Tạp chí Toán học & Tuổi trẻ

### ★ Bài T1/THCS

*Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $5a^2 + 4b^2 + 3c^2 + 2abc = 60$. Chứng minh rằng $a + b + c \le 6$.*

**Lời giải.** *(Theo đa số các bạn)* Từ giả thiết, suy ra $4b^2 < 60$ và $3c^2 < 60$, tức là $b^2 < 15$ và $c^2 < 20$. Ta coi điều kiện bài ra $5a^2 + 4b^2 + 3c^2 + 2abc = 60$ như phương trình bậc hai ẩn $a$, khi đó

$$a = \frac{-bc + \sqrt{(15 - b^2)(20 - c^2)}}{5}.$$

Áp dụng bất đẳng thức giữa trung bình cộng và trung bình nhân (Cauchy) cho hai số dương $15 - b^2$ và $20 - c^2$, ta được

$$a \le \frac{-bc + \frac{1}{2}(15 - b^2 + 20 - c^2)}{5} = \frac{35 - (b + c)^2}{10}.$$

Từ đó suy ra

$$a + b + c \le \frac{35 - (b + c)^2 + 10(b + c)}{10} = \frac{60 - (b + c - 5)^2}{10} \le 6.$$

Đẳng thức xảy ra khi và chỉ khi $\begin{cases} b + c - 5 = 0 \\ 15 - b^2 = 20 - c^2 \\ a + b + c = 6 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = 2 \\ c = 3. \end{cases}$ $\square$

**Nhận xét.** Do đề bài in nhầm thành $a + b + c \le 60$ nên nhiều em chứng minh trực tiếp. Với đề đúng $a + b + c \le 6$, nhiều bạn còn nêu được bài toán tổng quát của Bùi Thế Bun (Hải Dương) và Nguyễn Thế Bảo, Lê Văn Tú (Vĩnh Phúc). *(Nguyễn Văn Mậu)*

---

### ★ Bài T2/THCS

*Cho tứ giác $ABCD$ ngoại tiếp được một đường tròn và điểm $P$ nằm trong tứ giác sao cho $AP, DP$ tương ứng cắt đoạn $BC$ tại $S, R$. Chứng minh rằng tâm đường tròn nội tiếp của các tam giác $ABS, DCR, PAD, PSR$ cùng nằm trên một đường tròn.*

**Lời giải.** Để giải bài toán ta cần các kết quả sau *(bạn đọc tự chứng minh)*:
- **Bổ đề 1.** Nếu tứ giác $ABCD$ ngoại tiếp đường tròn tâm $O$ thì $\widehat{AOB} + \widehat{COD} = 180^\circ$.
- **Bổ đề 2.** Giả sử $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Khi đó $\widehat{BIC} = 90^\circ + \dfrac{\widehat{BAC}}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/11-t2-thcs.svg' | relative_url }}" alt="Hình vẽ Bài T2/THCS — Bốn tâm đường tròn nội tiếp O1, O2, O3, O4 đồng viên">
  <figcaption>Hình vẽ Bài T2/THCS</figcaption>
</figure>

**Trở lại bài toán.** Kí hiệu $O_1, O_2, O_3$ và $O_4$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $ABS, DCR, PAD$ và $PSR$. Gọi $X$ và $Y$ lần lượt là các tiếp điểm của tiếp tuyến chung khác $BC$ của hai đường tròn $(O_1)$ và $(O_2)$; $M$ và $N$ lần lượt là các giao điểm của $XY$ với $PA$ và $PD$; $Z, K, U$ là tiếp điểm của đường tròn $(O_1)$ với các cạnh $AS, AB, SB$; $T, L, V$ là các tiếp điểm của đường tròn $(O_2)$ với các cạnh $DR, DC, RC$ tương ứng. Ta có:

$$BK = BU,\; CV = CL \qquad (1)$$

$$XY = UV,\; AZ = AK,\; DT = DL \qquad (2)$$

$$MX = MZ,\; NY = NT. \qquad (3)$$

Vì tứ giác $ABCD$ ngoại tiếp nên $BC + AD = AB + CD \Rightarrow BU + VU + VC + AD = AK + BK + LC + DL$. Từ $(1)$ ta thấy $UV + AD = AK + DL$. Từ đó theo $(2)$ ta có $XY + AD = AZ + DT$, suy ra

$$XM + MN + NY + AD = AM + MZ + DN + NT.$$

Theo $(3)$ ta được $MN + AD = AM + DN$, suy ra tứ giác $AMND$ ngoại tiếp và đường tròn nội tiếp tứ giác $AMND$ chính là $(O_3)$. Vậy từ Bổ đề 1 ta có $\widehat{MO_3N} = 180^\circ - \widehat{AO_3D}$.

Từ Bổ đề 2:

$$\widehat{O_1O_3O_2} = 180^\circ - \left(90^\circ + \frac{\widehat{APD}}{2}\right) = 180^\circ - \left(90^\circ + \frac{\widehat{SPR}}{2}\right) = 180^\circ - \widehat{SO_4R},$$

hay $\widehat{O_1O_3O_2} = 180^\circ - \widehat{O_1O_4O_2}$. Dẫn đến $\widehat{O_1O_3O_2} + \widehat{O_1O_4O_2} = 180^\circ$, nghĩa là tứ giác $O_1O_2O_3O_4$ nội tiếp. $\square$

**Nhận xét.** Các bạn có lời giải đúng: Bùi Thế Bun (Hải Dương), Hà Nhật Cương (Nghệ An), Trần Minh Bảo (Bình Định). *(Hồ Quang Vinh)*

---

### ★ Bài T1/THPT

*Cho dãy số $(u_n)$ xác định như sau:*

$$\begin{cases} u_1 = -1;\; u_2 = -2 \\ n u_{n+2} - (3n + 1)u_{n+1} + 2(n + 1)u_n = 3 \quad (n \in \mathbb{N}^*). \end{cases}$$

*Đặt $S = \sum_{n=1}^{2009} u_n - 2(2^{2009} - 1)$. Chứng minh rằng $S$ chia hết cho $2009$.*

**Lời giải.** Ta có

$$n u_{n+2} - (3n + 1)u_{n+1} + 2(n + 1)u_n = 3 \Rightarrow n\bigl(u_{n+2} - 2u_{n+1} - (n + 1) + 3\bigr) = (n + 1)(u_{n+1} - 2u_n - n + 3).$$

Do đó

$$\begin{aligned}
u_{n+2} - 2u_{n+1} - (n + 1) + 3 &= \frac{n+1}{n}(u_{n+1} - 2u_n - n + 3) \\
&= \frac{n+1}{n}\cdot\frac{n}{n-1}(u_n - 2u_{n-1} - (n-1) + 3) = \dots \\
&= \frac{n+1}{n}\cdot\frac{n}{n-1}\cdots\frac{2}{1}(u_2 - 2u_1 - 1 + 3) = 2(n + 1).
\end{aligned}$$

Suy ra $u_{n+2} - 2u_{n+1} = 3n$ ($n \in \mathbb{N}^*$) $\Rightarrow u_{n+2} + 3(n + 2) = 2\bigl(u_{n+1} + 3(n + 1)\bigr) = \dots = 2^n(u_2 + 6) = 2^{n+2}$.

Bởi vậy $u_n = 2^n - 3n$ đúng với mọi $n \in \mathbb{N}^*$. Từ đó

$$\begin{aligned}
\sum_{n=1}^{2009} u_n - 2(2^{2009} - 1) &= \sum_{n=1}^{2009} (2^n - 3n) - 2(2^{2009} - 1) \\
&= (2^{2010} - 2) - 3\cdot 2009\cdot 1005 - 2(2^{2009} - 1) \\
&= -3\cdot 2009\cdot 1005 \;\vdots\; 2009 \quad (\text{đpcm}). \qquad \square
\end{aligned}$$

**Nhận xét.** Do sơ suất, đầu bài đã bị in nhầm hai dấu $+, -$. Tòa soạn thành thật xin lỗi bạn đọc. Có duy nhất một bạn học sinh đã phát hiện ra sai sót đó và có lời giải đúng: Nguyễn Tăng Thành, 11A1, THPT chuyên Lê Quý Đôn, Đà Nẵng. *(Nguyễn Minh Đức)*

---

### ★ Bài T2/THPT

*Cho hình chữ nhật $ABCD$ nội tiếp đường tròn $(O)$. Các đường thẳng $a, b$ theo thứ tự là đường trung trực của các đoạn $OC, OD$. Điểm $M$ nằm trên đường tròn $(O)$. Đường thẳng $MA$ cắt $b$ tại $E$, đường thẳng $MB$ cắt $a$ tại $F$. Chứng minh rằng đường thẳng $EF$ luôn tiếp xúc với một đường tròn cố định khi điểm $M$ di động trên đường tròn $(O)$.*

**Lời giải.**

**Cách 1.** *(Theo bạn Vũ Minh Thắng, Khối THPT chuyên ĐHSP Hà Nội)*

Gọi $A', B'$ theo thứ tự là điểm đối xứng của $O$ qua $MA, MB$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/11-t2-thpt-h1.svg' | relative_url }}" alt="Hình 1 Bài T2/THPT — Cách 1 với các điểm đối xứng A', B'">
  <figcaption>Hình 1 (Bài T2/THPT)</figcaption>
</figure>

Dễ thấy $E, F$ theo thứ tự là tâm đường tròn ngoại tiếp của các tam giác $ODA', OCB'$ $(1)$.

Mặt khác, vì $ABCD$ là hình chữ nhật và $OAA'M, OBB'M$ là những hình thoi nên $\overrightarrow{DA} = \overrightarrow{CB}$; $\overrightarrow{AA'} = \overrightarrow{OM} = \overrightarrow{BB'}$.

Suy ra $\overrightarrow{DA'} = \overrightarrow{CB'}$. Do đó $DA' \parallel CB'$ $(2)$.

Đặt $S = (ODA') \cap (OCB')$ ($S \neq O$) $(3)$. Từ $(1)$ suy ra $EF$ là trung trực của $OS$ $(4)$. Gọi $S'$ là điểm đối xứng với $S$ qua $O$ $(5)$. Ta có:

$$(S'A, S'B) \equiv (SC, SD) \pmod{\pi} \quad (\text{theo } (5))$$

$$\equiv (SC, SO) + (SO, SD) \pmod{\pi}$$

$$\equiv (B'C, B'O) + (A'O, A'D) \pmod{\pi} \quad (\text{theo } (3))$$

$$\equiv (A'O, B'O) \pmod{\pi} \quad (\text{theo } (2))$$

$$\equiv (MA, MB) \pmod{\pi} \quad (\text{do } A'O \perp MA;\; B'O \perp MB).$$

Suy ra $S' \in (MAB) \Rightarrow S' \in (O) \Rightarrow S \in (O)$ (theo $(5)$). Vậy $SO = R$ (bán kính của đường tròn $(O)$). Do đó khoảng cách từ $O$ tới $EF$ bằng $\dfrac{R}{2}$. Vậy $EF$ luôn tiếp xúc với đường tròn cố định $\left(O;\, \dfrac{R}{2}\right)$.

**Cách 2.** *(Theo bạn Trần Anh Tuấn, 11A1, THPT Thuận Thành 1 – Bắc Ninh)*

Gọi $N$ là giao điểm của $a$ và $b$ (Hình 2). Dễ thấy $N$ là tâm đường tròn ngoại tiếp của tam giác $OCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/11-t2-thpt-h2.svg' | relative_url }}" alt="Hình 2 Bài T2/THPT — Cách 2 với giao điểm N của a và b">
  <figcaption>Hình 2 (Bài T2/THPT)</figcaption>
</figure>

Từ đó, với chú ý rằng tam giác $OCD$ cân tại $O$, ta có

$$\widehat{CNF} = \widehat{FNO} = \widehat{ONE} = \widehat{END} = \widehat{OCD} = \widehat{CDO} = \alpha. \qquad (1)$$

Từ $(1)$ suy ra $\begin{cases} \widehat{EMD} = \widehat{OCD} = \alpha = \widehat{END} \\ \widehat{FMC} = \widehat{ODC} = \alpha = \widehat{FNC}. \end{cases}$

Suy ra các tứ giác $MEDN, MFCN$ nội tiếp $\Rightarrow \begin{cases} \widehat{DMN} = \widehat{DEN} = \beta \\ \widehat{CMN} = \widehat{CFN} = \gamma \end{cases}$

$$\Rightarrow \beta + \gamma = \widehat{DMC} = \frac{1}{2}\widehat{DOC} = \frac{1}{2}(180^\circ - \widehat{ENF}) = \frac{1}{2}(180^\circ - 2\alpha) = 90^\circ - \alpha. \qquad (2)$$

Từ $(2)$, với chú ý rằng các tứ giác $MEDN, MFCN$ nội tiếp, ta có:

$$\begin{aligned}
\widehat{EOF} &= 360^\circ - \widehat{NOE} - \widehat{NOF} = (180^\circ - \widehat{NOE}) + (180^\circ - \widehat{NOF}) \\
&= \widehat{ONE} + \widehat{OEN} + \widehat{ONF} + \widehat{OFN} = \widehat{ONE} + \widehat{DEN} + \widehat{ONF} + \widehat{CFN} \\
&= \alpha + \beta + \alpha + \gamma = 2\alpha + \beta + \gamma = 90^\circ + \alpha. \qquad (3)
\end{aligned}$$

Từ $(3)$, chú ý tới $(1)$, ta thấy $O$ là tâm đường tròn nội tiếp của tam giác $NEF$. Điều đó có nghĩa là $EF$ luôn tiếp xúc với đường tròn cố định $\left(O;\, \dfrac{R}{2}\right)$. $\square$

**Nhận xét.** Ngoài bạn Thắng, bạn Tuấn, các bạn có lời giải tương đối tốt: Nguyễn Minh Thuận (Vĩnh Phúc), Đào Cơ (Thừa Thiên – Huế), Đỗ Đức Hiếu (Thanh Hóa). *(Nguyễn Minh Hà)*

---

### Đọc lại cho đúng *(tr. 27)*

Trên tạp chí THTT số 384, tháng 6 năm 2009, trang 16 trong bài T1/384 đã in nhầm đẳng thức: $\text{VỀ TRƯỜNG SA} = 22 \times 12 \times 2009$.

Xin đọc lại là:

$$\text{VỀ} + \text{TRƯỜNG} + \text{SA} = 22 \times 12 \times 2009.$$

Thành thật xin lỗi tác giả và các bạn đọc. — **THTT**
