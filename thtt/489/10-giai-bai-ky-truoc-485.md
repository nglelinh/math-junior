---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 485)"
slug: 10-giai-bai-ky-truoc-485
section: "Giải bài kỳ trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 489
month: "03"
year: 2018
magazine_pages: "26–34"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/489/10-giai-bai-ky-truoc-485/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/485
Cho $a = n^3 + 2n$ và $b = n^4 + 3n^2 + 1$. Với mỗi $n \in \mathbb{N}$, hãy tìm ước chung lớn nhất của $a, b$.

**Lời giải.** Đặt $d = (a, b)$ thì $d \mid n(n^3 + 2n) = n^4 + 2n^2$. Do $d \mid b$ nên $d \mid (n^4 + 3n^2 + 1) - (n^4 + 2n^2) = n^2 + 1$ $(*)$, suy ra $d \mid n(n^2 + 1) = n^3 + n$. Lại do $d \mid a$ nên $d \mid (n^3 + 2n) - (n^3 + n) = n \Rightarrow d \mid n^2$. Kết hợp $(*)$ suy ra $d \mid (n^2 + 1) - n^2 = 1$, vậy $d = 1$. $\square$  
*(Việt Hải — Tuyên dương các bạn có lời giải đúng ở Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Gia Lai, Quảng Ngãi.)*

### Bài T2/485
Cho tam giác $ABC$ cân tại $A$ có $\widehat{A} = 100^\circ$, $BC = a, AC = b$. Về phía ngoài tam giác vẽ tam giác $ABD$ cân tại $D$ có $\widehat{ADB} = 140^\circ$. Tính chu vi tam giác $ABD$ theo $a$ và $b$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-10-01.svg' | relative_url }}" alt="Hình minh họa Bài T2/485">
</figure>

**Lời giải.** Vì $\triangle ABC$ cân tại $A$ nên $\widehat{ABC} = \widehat{ACB} = 40^\circ$; $\triangle ABD$ cân tại $D$ nên $\widehat{DBA} = \widehat{DAB} = 20^\circ$, do đó $\widehat{DBC} = 60^\circ$. Lấy $E \in BC$ sao cho $BE = BD$, khi đó $\triangle BDE$ đều nên $BD = BE = DE = DA$ và $\widehat{EDA} = \widehat{BDA} - \widehat{BDE} = 80^\circ$. Tam giác $DAE$ cân tại $D$ nên $\widehat{DAE} = \widehat{DEA} = 50^\circ$. Suy ra $\widehat{EAC} = 20^\circ + 100^\circ - 50^\circ = 70^\circ$ và $\widehat{AEC} = 180^\circ - 50^\circ - 60^\circ = 70^\circ$, nên $\triangle CAE$ cân tại $C \Rightarrow AC = EC$. Do đó $AD = BD = BE = BC - AC = a - b$, và chu vi $\triangle ABD$ là $AD + BD + AB = 2a - b$. $\square$  
*(Nguyễn Thị Trường — Chúc mừng các bạn ở Quảng Ngãi, Thanh Hóa, Vĩnh Phúc, Hà Nội.)*

### Bài T3/485
Tìm các cặp nghiệm nguyên $(x, y)$ thỏa mãn $x^3 y + xy^3 + 2x^2 y^2 - 4x - 4y + 4 = 0$.

**Lời giải.** Phương trình tương đương $xy(x + y)^2 - 4(x + y) + 4 = 0 \Leftrightarrow (x + y)^2(1 - xy) = (x + y - 2)^2$. Do $x + y = 0$ không thỏa nên chia hai vế cho $(x + y)^2$: $1 - xy = \left(1 - \dfrac{2}{x + y}\right)^2$. Suy ra $\dfrac{2}{x + y} \in \mathbb{Z} \Rightarrow x + y \in \{\pm 1; \pm 2\}$.
- $x + y = 1 \Rightarrow xy = 0 \Rightarrow (1; 0), (0; 1)$.
- $x + y = -1 \Rightarrow xy = -8$ (vô nghiệm nguyên).
- $x + y = 2 \Rightarrow xy = 1 \Rightarrow (1; 1)$.
- $x + y = -2 \Rightarrow xy = -3 \Rightarrow (1; -3), (-3; 1)$.

Vậy có $5$ cặp nghiệm nguyên: $(1; 0), (0; 1), (1; 1), (1; -3), (-3; 1)$. $\square$  
*(Phạm Thị Bạch Ngọc — Tuyên dương các bạn ở Hà Nội, Vĩnh Phúc, Phú Thọ, Thanh Hóa, Nghệ An, Quảng Ngãi, Bến Tre.)*

### Bài T4/485
Cho hình thang cân $ABCD$ có $AB \parallel CD$ và $DA = AB = BC$. $(K)$ là đường tròn đi qua $A, B$ và tiếp xúc với $AD, BC$. $P$ là điểm thuộc $(K)$ nằm trong hình thang cân. $PA, PB$ lần lượt cắt $CD$ tại $E, F$. $BE, AF$ theo thứ tự cắt $AD, BC$ tại $M, N$. Chứng minh $PM = PN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-10-02.svg' | relative_url }}" alt="Hình minh họa Bài T4/485">
</figure>

**Lời giải.** Ta có $\widehat{PAB} = \widehat{FBC} = \dfrac{1}{2}\text{sđ}\overset{\frown}{PB}$ và $\widehat{PBA} = \widehat{PFC}$ (so le trong), suy ra $\triangle PAB \sim \triangle CBF$. Gọi $G$ là giao điểm phân giác ngoài đỉnh $P$ của $\triangle PAB$ với $AB$. Theo định lí Thales và tính chất đường phân giác: $\dfrac{NF}{NA} = \dfrac{FC}{AB} = \dfrac{FC}{BC} = \dfrac{PB}{PA} = \dfrac{GB}{GA} \Rightarrow FB \parallel NG$. Tương tự $AE \parallel MG$. Lại theo định lí Thales: $\dfrac{GM}{GN} = \dfrac{GM}{AE}\cdot\dfrac{AE}{BF}\cdot\dfrac{BF}{GN} = \dfrac{GB}{AB}\cdot\dfrac{PA}{PB}\cdot\dfrac{AB}{GA} = \dfrac{PA}{PB}\cdot\dfrac{GB}{GA} = 1 \Rightarrow GM = GN$. Từ đó $\triangle MGP = \triangle NGP$ (c.g.c, vì $\widehat{PGM} = \widehat{GPE} = \widehat{GPB} = \widehat{PGN}$), suy ra $PM = PN$. $\square$  
*(Nguyễn Thanh Hồng — Rất tiếc không có bạn nào giải đúng bài này.)*

### Bài T5/485
Giải hệ phương trình $\begin{cases} x^2 + y^2 = 4y + 1 \\ x^3 + (y - 2)^3 = 7. \end{cases}$

**Lời giải.** Đặt $t = y - 2$, hệ trở thành $\begin{cases} x^2 + t^2 = 5 \\ x^3 + t^3 = 7. \end{cases}$ Đặt $S = x + t, P = xt$ ($S^2 - 4P \ge 0$), ta được $S^2 - 2P = 5$ và $S^3 - 3PS = 7$. Thay $P = \dfrac{S^2 - 5}{2}$ vào phương trình sau: $S^3 - 15S + 14 = 0 \Leftrightarrow (S - 1)(S^2 + S - 14) = 0$.
- $S = 1 \Rightarrow P = -2 \Rightarrow (x; t) \in \{(2; -1), (-1; 2)\} \Rightarrow (x; y) \in \{(2; 1), (-1; 4)\}$.
- $S = \dfrac{-1 \pm \sqrt{57}}{2}$ không thỏa $S^2 - 4P \ge 0$ (loại).

Vậy hệ có hai nghiệm $(2; 1)$ và $(-1; 4)$. $\square$  
*(Nguyễn Anh Dũng — Chúc mừng các bạn ở Quảng Ngãi, Thanh Hóa, Bắc Ninh, Phú Thọ, Nghệ An, Bến Tre.)*

### Bài T6/485
Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh:
$$\frac{a^3(a + b)}{a^2 + b^2} + \frac{b^3(b + c)}{b^2 + c^2} + \frac{c^3(c + a)}{c^2 + a^2} \ge a^2 + b^2 + c^2.$$

**Lời giải.** BĐT tương đương $\sum \dfrac{a^3 b - a^2 b^2}{a^2 + b^2} \ge 0 \Leftrightarrow (a^2 b^2 + b^2 c^2 + c^2 a^2)(a^3 b + b^3 c + c^3 a - a^2 b^2 - b^2 c^2 - c^2 a^2) + [a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a)] \ge 0$ (sau khi quy đồng chú ý đồng nhất thức). Ta có $a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0$ (IMO 1983, chứng minh bằng phép thế Ravi $a = y + z, b = z + x, c = x + y$, đưa về $xy^3 + yz^3 + zx^3 \ge xyz(x + y + z)$ đúng theo Bunyakovsky). Mặt khác $2(a^3 b + b^3 c + c^3 a - a^2 b^2 - b^2 c^2 - c^2 a^2) = a^2(b - c)^2(a + c - b) + b^2(c - a)^2(b + a - c) + c^2(a - b)^2(c + b - a) \ge 0$. Đẳng thức khi $a = b = c$. $\square$  
*(Vũ Đình Hòa — Tuyên dương các bạn ở Thanh Hóa, Vĩnh Phúc, Thừa Thiên Huế, Quảng Bình, Nam Định, Hà Nội.)*

### Bài T7/485
Cho hàm $f(x)$ liên tục trên $[a; b]$ và có đạo hàm trên $(a; b)$. Chứng minh rằng tồn tại $c \in (a; b)$ sao cho:
$$f'(c) = \frac{1}{a - c} + \frac{1}{b - c} + \frac{1}{a + b}.$$

**Lời giải.** Xét hàm số $g(x) = (x - a)(x - b)e^{f(x) - \frac{x}{a + b}}$ trên $[a; b]$. Hàm $g(x)$ liên tục trên $[a; b]$, khả vi trên $(a; b)$ và $g(a) = g(b) = 0$. Theo định lý Rolle tồn tại $c \in (a; b)$ sao cho $g'(c) = 0$:
$$e^{f(c) - \frac{c}{a+b}}\left[(c - a) + (c - b) + (c - a)(c - b)\left(f'(c) - \frac{1}{a + b}\right)\right] = 0 \Leftrightarrow f'(c) = \frac{1}{a - c} + \frac{1}{b - c} + \frac{1}{a + b}. \quad \square$$
*(Trần Hữu Nam — Cũng có thể xét hàm $\ln g(x)$. Chúc mừng các bạn ở Thừa Thiên Huế, Bến Tre, Lâm Đồng, Quảng Bình.)*

### Bài T8/485
Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Kẻ đường cao $AH$. Gọi $M$ là trung điểm của $BC$. $AM$ cắt $OH$ tại $G$. Chứng minh $G$ nằm trên trục đẳng phương của đường tròn ngoại tiếp tam giác $BOC$ và đường tròn Euler của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-10-03.svg' | relative_url }}" alt="Hình minh họa Bài T8/485">
</figure>

**Lời giải.** Gọi $P, Q$ là giao điểm thứ hai của $OM, OH$ với $(BOC)$; $E, F$ là chân đường cao từ $B, C$; $(\omega)$ là đường tròn Euler của $\triangle ABC$; $d$ là trục đẳng phương của $(\omega)$ và $(BOC)$. Xét ba đường tròn $(\omega)$, $(BOC)$ và đường tròn đường kính $BC$, ta thấy các trục đẳng phương $EF, BC, d$ đồng quy tại $I$. Vì $OP$ là đường kính của $(BOC)$ nên $\widehat{HQP} = 90^\circ \Rightarrow H, M, P, Q$ đồng viên. Xét $(\omega)$, $(BOC)$ và $(HMPQ)$ suy ra $PQ, HM, d$ đồng quy tại $I$. Gọi $K$ là giao điểm thứ hai của $AM$ với $(\omega)$, $N$ là trung điểm $AC$, $L = OA \cap EF$. Dễ thấy $ONEL$ nội tiếp $\Rightarrow \overline{AO} \cdot \overline{AL} = \overline{AN} \cdot \overline{AE} = \overline{AM} \cdot \overline{AK} \Rightarrow KMOL$ nội tiếp. Lại có $L, M, Q$ thuộc đường tròn đường kính $OI$ nên $KOMQ$ nội tiếp, suy ra $\overline{GK} \cdot \overline{GM} = \overline{GO} \cdot \overline{GQ}$, tức $G$ thuộc trục đẳng phương của $(BOC)$ và $(\omega)$. $\square$  
*(Hồ Quang Vinh — Tuyên dương các bạn ở Hà Nội, Thái Bình, Quảng Bình, Thừa Thiên Huế, Đồng Tháp, Vĩnh Long.)*

### Bài T9/485
Cho $a, b, c \ge 0$ thỏa mãn $ab + bc + ca = 1$. Tìm GTNN của biểu thức:
$$P = \frac{(a^3 + b^3 + c^3 + 3abc)^2}{a^2 b^2 + b^2 c^2 + c^2 a^2}.$$

**Lời giải.** Theo BĐT Schur bậc 3: $a^3 + b^3 + c^3 + 3abc \ge ab(a + b) + bc(b + c) + ca(c + a)$. Bình phương hai vế và dùng $(X + Y)^2 \ge 4XY$ với $X = a^2 b + b^2 c + c^2 a$, $Y = ab^2 + bc^2 + ca^2$:
$$(a^3 + b^3 + c^3 + 3abc)^2 \ge 4(a^2 b + b^2 c + c^2 a)(ab^2 + bc^2 + ca^2).$$
Mặt khác $(a^2 b + b^2 c + c^2 a)(ab^2 + bc^2 + ca^2) - (a^2 b^2 + b^2 c^2 + c^2 a^2)(ab + bc + ca) = abc[a^3 + b^3 + c^3 + 3abc - ab(a + b) - bc(b + c) - ca(c + a)] \ge 0$ (theo Schur). Do $ab + bc + ca = 1$ nên $P \ge 4$. Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{\sqrt{3}}$ hoặc $(a, b, c) = (1, 1, 0)$ và các hoán vị. $\square$  
*(Nguyễn Minh Đức — Hoan nghênh các bạn ở Hưng Yên, Vĩnh Phúc, Thái Bình, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Ngãi, Thừa Thiên Huế, Lâm Đồng, Đắk Lắk.)*

### Bài T10/485
Tìm số nguyên dương $n \le 40$ và các số thực dương $a, b, c$ thỏa mãn $\begin{cases} \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} = 1 \\ \sqrt[3]{a + n} + \sqrt[3]{b + n} + \sqrt[3]{c + n} \in \mathbb{Z}. \end{cases}$

**Lời giải** *(Lê Ngọc Hoa, 10A1, THPT chuyên Vĩnh Phúc).* Từ điều kiện đầu suy ra $0 < a, b, c < 1$ và $a < \sqrt[3]{a}, b < \sqrt[3]{b}, c < \sqrt[3]{c}$. Đặt $A = \sqrt[3]{a + n} + \sqrt[3]{b + n} + \sqrt[3]{c + n} \in \mathbb{Z}$. Áp dụng BĐT $\left(\dfrac{x + y + z}{3}\right)^3 \le \dfrac{x^3 + y^3 + z^3}{3}$ ta có $A^3 \le 9(a + b + c + 3n) < 27n + 9$, và $A > 3\sqrt[3]{n} \Rightarrow 27n < A^3 < 27n + 9$. Xét số dư của $A^3$ mod $27$, ta có $A^3 = 27n + 1$ hoặc $A^3 = 27n + 8$. Với $n \le 40 \Rightarrow A \le 10$, thử trực tiếp chỉ có $A = 10, n = 37$ thỏa $A^3 = 27n + 1$. Khi đó đặt $x = \sqrt[3]{a}, y = \sqrt[3]{b}, z = \sqrt[3]{c}$ ($x + y + z = 1$), hàm $f(t) = \sqrt[3]{t^3 + 37}$ có $f''(t) = \dfrac{74t}{\sqrt[3]{(t^3 + 37)^5}} > 0$, theo BĐT Jensen: $A = f(x) + f(y) + f(z) \ge 3f\left(\dfrac{1}{3}\right) = 10$. Đẳng thức xảy ra $\Leftrightarrow x = y = z = \dfrac{1}{3} \Leftrightarrow a = b = c = \dfrac{1}{27}$. Vậy $n = 37$ và $a = b = c = \dfrac{1}{27}$. $\square$  
*(Đặng Hùng Thắng — Chúc mừng bạn Lê Ngọc Hoa và bạn Tạ Nam Khánh, THPT chuyên Vĩnh Phúc.)*

### Bài T11/485
Cho ba số nguyên dương $a, b, c$. Mỗi lần thực hiện phép biến đổi $(a, b, c) \mapsto \left(\left[\dfrac{a + b}{2}\right], \left[\dfrac{b + c}{2}\right], \left[\dfrac{c + a}{2}\right]\right)$. Chứng minh sau hữu hạn bước ta thu được bộ ba số bằng nhau.

**Lời giải.** Đặt $M = \max\{a, b, c\} \in \mathbb{N}$, giả sử $a \ge b \ge c$ và không cùng bằng nhau.
- Nếu $a > b \ge c$ (ba số phân biệt hoặc $a > b = c$): cả ba số mới đều $\le \dfrac{a + b}{2} < a$, nên $M$ giảm ít nhất $1$ sau $1$ bước.
- Nếu $a = b > c$: sau $1$ bước được $\{a, x, x\}$ với $x = \left[\dfrac{b + c}{2}\right] < a$; sau bước thứ $2$ được $\left\{\left[\dfrac{a + x}{2}\right], x, \left[\dfrac{x + a}{2}\right]\right\}$ mà mỗi số đều $< a$, nên $M$ giảm ít nhất $1$ sau $2$ bước.

Vì $M \in \mathbb{N}$ giảm ngặt sau không quá $2$ bước nếu ba số chưa bằng nhau, nên sau hữu hạn bước cả ba số phải bằng nhau. $\square$  
*(Nguyễn Văn Mậu — Chúc mừng các bạn ở TP. Hồ Chí Minh, Lâm Đồng, Vĩnh Phúc.)*

### Bài T12/485
Cho $(D)$ là đường tròn tiếp xúc với các tia $AB, AC$ của $\triangle ABC$ và tiếp xúc trong với $(O)$ ngoại tiếp $\triangle ABC$ tại $X$. $J, K$ lần lượt là tâm đường tròn nội tiếp $\triangle XAB, \triangle XAC$. $P$ là điểm chính giữa cung $BAC$. Chứng minh $P(AXJK)$ là chùm điều hòa.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-10-04.svg' | relative_url }}" alt="Hình minh họa Bài T12/485">
</figure>

**Lời giải.** Dùng bổ đề: nếu $AI$ cắt $(O)$ tại $M$ thì $MB = MC = MI$. Gọi $E, F$ là tiếp điểm của $(D)$ với $AB, AC$; $M, N$ là giao điểm thứ hai của $XE, XF$ với $(O)$; $Y$ là giao điểm thứ hai của $XA$ với $(D)$; $I = BN \cap CM$. Phép vị tự $V_X^{R/r}$ biến $(D)$ thành $(O)$ và $(X, E, Y, F, D) \mapsto (X, M, A, N, O)$. Vì $XEYF$ điều hòa nên $XMAN$ điều hòa; đồng thời $EF \parallel MN$ và từ bổ đề trên suy ra $\dfrac{MJ}{MX} = \dfrac{MA}{MX} = \dfrac{NA}{NX} = \dfrac{NK}{NX} \Rightarrow MN \parallel JK$. Lại có $OM \perp AB, ON \perp AC$ nên $BN, CM$ là các phân giác góc $B, C$, tức $AI$ là phân giác $\widehat{BAC} \Rightarrow AI \perp EF$. Vì $AI \perp AP$ nên $AP \parallel EF \parallel MN \parallel JK$. Từ tứ giác $XMAN$ điều hòa và $AP \parallel MN$ suy ra $XP$ đi qua trung điểm $MN$, do đó đi qua trung điểm $JK$. Suy ra $P(AXJK) = -1$. $\square$  
*(Nguyễn Minh Hà — Tuyên dương các bạn ở Nghệ An, Quảng Bình, Thừa Thiên Huế, Đà Nẵng, Lâm Đồng, TP. Hồ Chí Minh, Đồng Tháp, Đồng Nai.)*

### Bài L1/485
Đặt điện áp $u = U_0\cos\omega t\text{ (V)}$ vào đoạn mạch tụ điện nối tiếp cuộn dây. Điện áp hai đầu tụ lệch pha $\dfrac{2\pi}{3}$ so với điện áp hai đầu mạch và lệch pha $\dfrac{5\pi}{6}$ so với điện áp hai đầu cuộn dây; $U_d = 120\text{ V}$. Tính $U_C$ và $U$.

**Lời giải.** Dễ thấy $u$ lệch pha $\dfrac{\pi}{6}$ so với dòng điện và $u_d$ nhanh pha hơn $u$ một góc $\dfrac{\pi}{6}$. Từ giản đồ vectơ suy ra $U_C = U$ và theo định lý hàm số sin: $\dfrac{U_d}{\sin\frac{2\pi}{3}} = \dfrac{U}{\sin\frac{\pi}{6}} \Rightarrow U = U_C = 40\sqrt{3}\text{ (V)}$. $\square$  
*(Nguyễn Xuân Quang — Chúc mừng các bạn ở Thừa Thiên Huế, Nam Định, Hải Dương, Hưng Yên.)*

### Bài L2/485
Trên mặt chất lỏng có hai nguồn sóng kết hợp đồng pha bước sóng $\lambda = 1,2\text{ cm}$. Hai điểm $C, D$ thuộc cùng một elip nhận $A, B$ làm tiêu điểm, với $AC - BC = 4,8\text{ cm}$ và $AD - BD = 0,4\text{ cm}$. Tại thời điểm $t$, li độ của $C$ là $1,5\text{ mm}$ thì li độ của $D$ là bao nhiêu?

**Lời giải.** Phương trình sóng tổng hợp là $u = 2a\cos\left(\dfrac{\pi\Delta d}{\lambda}\right)\cos\left(\omega t - \dfrac{\pi(d_2 + d_1)}{\lambda}\right)$. Trên elip $d_2 + d_1 = \text{const}$ nên:
$$\frac{u_C}{u_D} = \frac{\cos\left(\dfrac{\pi \cdot 4,8}{1,2}\right)}{\cos\left(\dfrac{\pi \cdot 0,4}{1,2}\right)} = \frac{\cos 4\pi}{\cos\dfrac{\pi}{3}} = 2 \Rightarrow u_D = \frac{u_C}{2} = 0,75\text{ mm}. \quad \square$$
*(Đinh Thị Thái Quỳnh — Chúc mừng các bạn ở Thừa Thiên Huế, Nam Định, Hưng Yên, Hải Dương.)*
