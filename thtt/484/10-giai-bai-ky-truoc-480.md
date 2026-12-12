---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 480)"
slug: 10-giai-bai-ky-truoc-480
section: "Giải bài kỳ trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 484
month: "10"
year: 2017
magazine_pages: "26–35"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
lang: vi
permalink: /thtt/484/10-giai-bai-ky-truoc-480/
---

### Bài T1/480
Tìm các số nguyên dương $x, y, z$ sao cho $x^y + y^z + z^x = 105$.

**Lời giải.** Nếu $(a; b; c)$ là nghiệm thì các hoán vị vòng quanh $(b; c; a)$ và $(c; b; a)$ *(lưu ý: chỉ hoán vị vòng quanh $(b; c; a)$ và $(c; a; b)$)* cũng là nghiệm. Không mất tổng quát, giả sử $x$ nhỏ nhất ($1 \le x \le y$ và $1 \le x \le z$). Khi đó $3x^x \le 105 \Rightarrow x^x \le 35 \Rightarrow x \in \{1, 2, 3\}$.
- **Với $x = 1$:** $y^z + z = 104$ $(2)$.
  - Nếu $1 \le y \le z$: $y^y + y \le 104 < 4^4 = 256 \Rightarrow y \in \{1, 2, 3\}$. Thử lần lượt chỉ có $y = 1 \Rightarrow z = 103$.
  - Nếu $1 \le z \le y$: $z^z + z \le 104 \Rightarrow z \in \{1, 2, 3\}$. Thử lần lượt chỉ có $z = 1 \Rightarrow y = 103$.
- **Với $x = 2$:** $2^y + y^z + z^2 = 105$ $(3)$.
  - Nếu $2 \le y \le z$: $2^y + y^y + y^2 \le 105 < 4^4 \Rightarrow y \in \{2, 3\}$. Với $y = 2$: $2^z + z^2 = 101$ (vô nghiệm vì $2^6 + 6^2 = 100 < 101 < 2^7$). Với $y = 3$: $3^z + z^2 = 97 \Rightarrow z = 4$.
  - Nếu $2 \le z \le y$: $2^z + z^z + z^2 \le 105 \Rightarrow z \in \{2, 3\}$. Thử $z = 2$ ($2^y + y^2 = 101$) và $z = 3$ ($2^y + y^3 = 96$, $y$ chẵn) đều vô nghiệm.
- **Với $x = 3$:** $3^y + y^z + z^3 = 105$ $(4)$. Vì $3^5 > 105$ nên $y \in \{3, 4\}$.
  - Với $y = 3$: $3^z + z^3 = 78$ ($z$ lẻ, vô nghiệm).
  - Với $y = 4$: $4^z + z^3 = 24$ ($z$ chẵn) $\Rightarrow z = 2$.

Hoán vị vòng quanh cho 6 nghiệm: $(1; 1; 103), (1; 103; 1), (103; 1; 1), (2; 3; 4), (3; 4; 2), (4; 2; 3)$.
*(Nhận xét — Việt Hải: Chú ý bài toán chỉ đối xứng vòng quanh, không đối xứng hoàn toàn nên không được giả sử $x \le y \le z$. Bạn Đặng Khôi Nguyên, 5E TH Khương Mai, Hà Nội còn giải theo hướng giả sử $x$ lớn nhất.)*

---

### Bài T2/480
Cho $\triangle ABC$ vuông cân tại $A$, $BC = a\sqrt{2}$. Trên $BC, AB, AC$ lấy $M, D, E$ tùy ý. Tìm $\min(MD + ME)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-28-giai-t2-480.svg' | relative_url }}" alt="Hình minh họa lời giải T2/480">
  <figcaption>Hình minh họa T2/480</figcaption>
</figure>

**Lời giải.** Theo Pythagore, $AB = AC = a$. Kẻ $MH \perp AB$, $MK \perp AC$. Khi đó $AHMK$ là hình chữ nhật nên $MK = AH$; $\triangle HMB$ vuông cân tại $H$ nên $MH = BH$. Suy ra:
$$MD + ME \ge MH + MK = BH + AH = AB = a.$$
Đẳng thức xảy ra khi $D \equiv H, E \equiv K$. Vậy $\min(MD + ME) = a$.
*(Nguyễn Thị Quỳnh Anh — Ghi nhận lời giải tốt từ các bạn ở Vĩnh Phúc, Nghệ An, Quảng Ngãi, Bình Phước.)*

---

### Bài T3/480
Giải hệ phương trình:
$$\begin{cases} \sqrt{x} - \dfrac{2}{\sqrt{y}} + \dfrac{3}{\sqrt{z}} = 1 \\ \sqrt{y} - \dfrac{3}{\sqrt{z}} + \dfrac{1}{\sqrt{x}} = 2 \\ \sqrt{z} - \dfrac{1}{\sqrt{x}} + \dfrac{2}{\sqrt{y}} = 3. \end{cases}$$

**Lời giải.** Điều kiện $x, y, z > 0$.
*Cách 1.* Đặt $a = \dfrac{1}{\sqrt{x}}, b = \dfrac{2}{\sqrt{y}}, c = \dfrac{3}{\sqrt{z}}$ ($a, b, c > 0$). Hệ trở thành:
$$\begin{cases} \dfrac{1}{a} - b + c = 1 \\ \dfrac{2}{b} - c + a = 2 \\ \dfrac{3}{c} - a + b = 3 \end{cases} \Leftrightarrow \begin{cases} 1 - ab + ca = a \\ 2 - bc + ab = 2b \\ 3 - ca + bc = 3c. \end{cases}$$
Cộng theo vế hai hệ trên cho $\dfrac{1}{a} + \dfrac{2}{b} + \dfrac{3}{c} = 6$ và $a + 2b + 3c = 6$.
Theo Cauchy:
$$36 = \left(\frac{1}{a} + \frac{2}{b} + \frac{3}{c}\right)(a + 2b + 3c) = 14 + 2\left(\frac{a}{b} + \frac{b}{a}\right) + 6\left(\frac{b}{c} + \frac{c}{b}\right) + 3\left(\frac{c}{a} + \frac{a}{c}\right) \ge 36.$$
Dấu bằng xảy ra khi $a = b = c = 1 \Rightarrow (x; y; z) = (1; 4; 9)$.

*Cách 2.* Cộng hai phương trình đầu: $\left(\sqrt{x} + \dfrac{1}{\sqrt{x}}\right) + \left(\sqrt{y} + \dfrac{4}{\sqrt{y}}\right) - \dfrac{6}{\sqrt{y}} = 3 \Rightarrow 6 - \dfrac{6}{\sqrt{y}} \le 3 \Rightarrow \sqrt{y} \le 2$ $(1)$.
Từ phương trình hai kết hợp $(1)$: $\sqrt{z} \ge 3\sqrt{x}$ $(2)$. Thay $(1), (2)$ vào phương trình ba: $3\sqrt{x} - \dfrac{1}{\sqrt{x}} + 1 \le 3 \Rightarrow \sqrt{x} \le 1$ $(3)$. Từ phương trình đầu kết hợp $(1), (3)$: $\sqrt{z} \le 3$ $(4)$.
Từ $(1), (3), (4)$ có $\sqrt{x} + \sqrt{y} + \sqrt{z} \le 6$, mà tổng ba phương trình cho $\sqrt{x} + \sqrt{y} + \sqrt{z} = 6$. Do đó các dấu bằng đồng thời xảy ra: $(x; y; z) = (1; 4; 9)$.
*(Phạm Thị Bạch Ngọc — Tuyên dương các bạn có lời giải tốt ở Thanh Hóa, Phú Yên, Vĩnh Long, Bình Phước.)*

---

### Bài T4/480
Hai đường tròn $(O_1; R_1)$ và $(O_2; R_2)$ cắt nhau tại $A, B$. Đường thẳng $d$ tiếp xúc $(O_1)$ tại $C$ và $(O_2)$ tại $D$. Gọi $R_3, R_4$ là bán kính đường tròn ngoại tiếp $\triangle ACD, \triangle BCD$. Chứng minh $R_1 R_2 = R_3 R_4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-29-giai-t4-480.svg' | relative_url }}" alt="Hình minh họa lời giải T4/480">
  <figcaption>Hình minh họa T4/480</figcaption>
</figure>

**Lời giải.** Gọi $E$ đối xứng với $B$ qua $CD$. Ta có $\widehat{CBD} = \widehat{CED}$ và theo góc tạo bởi tiếp tuyến – dây cung: $\widehat{ACD} = \widehat{ABC}$, $\widehat{ADC} = \widehat{ABD}$.
Do đó $\widehat{CAD} + \widehat{CED} = \widehat{CAD} + \widehat{CBD} = \widehat{CAD} + \widehat{ACD} + \widehat{ADC} = 180^\circ$, nên tứ giác $ACED$ nội tiếp. Mặt khác $\triangle BCD = \triangle CED$, suy ra $R_3 = R(ACD) = R(CDE) = R(CBD) = R_4$.
Gọi $O_3$ là tâm ngoại tiếp $\triangle ACD$. Vì $O_1O_3, O_2O_3$ lần lượt là trung trực $AC, AD$, ta có $\widehat{CO_1O_3} = \dfrac{1}{2}\widehat{CO_1A} = \widehat{ACD} = \dfrac{1}{2}\widehat{AO_3D} = \widehat{O_2O_3D}$ và tương tự $\widehat{DO_2O_3} = \widehat{O_1O_3C}$.
Suy ra $\triangle O_1O_3C \backsim \triangle O_3O_2D \Rightarrow \dfrac{O_1C}{O_3D} = \dfrac{O_3C}{O_2D} \Leftrightarrow \dfrac{R_1}{R_3} = \dfrac{R_3}{R_2} \Leftrightarrow R_1 R_2 = R_3^2 = R_3 R_4$.
*(Nguyễn Thanh Hồng — Ghi nhận lời giải đúng của các bạn ở Quảng Ngãi, Thanh Hóa, Nghệ An.)*

---

### Bài T5/480
Cho $a, b, c > 0$ và $\alpha, \beta, \lambda \ge 2$. Chứng minh:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2} + \frac{(a - b)^2}{\alpha(b + c)(c + a)} + \frac{(b - c)^2}{\beta(c + a)(a + b)} + \frac{(c - a)^2}{\lambda(a + b)(b + c)}.$$

**Lời giải.** Đặt vế trái là $M$. Từ các đồng nhất thức $\dfrac{a - b}{b + c} - \dfrac{a - b}{c + a} = \dfrac{(a - b)^2}{(b + c)(c + a)}$ và hai hệ thức hoán vị, cộng theo vế ta được:
$$2M - 3 = \sum_{\text{cyc}} \frac{(a - b)^2}{(b + c)(c + a)} \Rightarrow M = \frac{3}{2} + \sum_{\text{cyc}} \frac{(a - b)^2}{2(b + c)(c + a)}.$$
Vì $\alpha, \beta, \lambda \ge 2$, từng phân thức ở vế phải không vượt quá phân thức tương ứng có hệ số $2$ ở mẫu, suy ra đpcm. Đẳng thức xảy ra khi $a = b = c$ hoặc $\alpha = \beta = \lambda = 2$.
*(Như Hoàng — Bài toán làm chặt BĐT Nesbitt; ghi nhận nhiều lời giải tốt từ các bạn ở Bắc Ninh, Phú Thọ, Hà Nội, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, Vĩnh Long.)*

---

### Bài T6/480
Giải phương trình $4x^3 - 24x^2 + 45x - 26 = \sqrt{-x^2 + 4x - 3}$.

**Lời giải.** Điều kiện $1 \le x \le 3$. Biến đổi phương trình thành $4(x - 2)^3 - 3(x - 2) = \sqrt{1 - (x - 2)^2}$.
Đặt $t = x - 2 \in [-1; 1]$, ta có $4t^3 - 3t = \sqrt{1 - t^2}$ $(*)$. Đặt $t = \cos\alpha$ ($\alpha \in [0; \pi]$):
$$\cos 3\alpha = \sin\alpha = \cos\!\left(\frac{\pi}{2} - \alpha\right) \Leftrightarrow \alpha = \frac{\pi}{8} + k\frac{\pi}{2} \;\text{ hoặc }\; \alpha = -\frac{\pi}{4} + k\pi.$$
Với $\alpha \in [0; \pi]$, nhận $\alpha \in \left\{\dfrac{\pi}{8}, \dfrac{5\pi}{8}, \dfrac{3\pi}{4}\right\}$, suy ra 3 nghiệm:
$$x = 2 + \cos\frac{\pi}{8} = 2 + \frac{\sqrt{2 + \sqrt{2}}}{2}, \quad x = 2 + \cos\frac{5\pi}{8} = 2 - \frac{\sqrt{2 - \sqrt{2}}}{2}, \quad x = 2 + \cos\frac{3\pi}{4} = 2 - \frac{\sqrt{2}}{2}.$$
*(Lưu ý: cũng có thể bình phương $(*)$ với điều kiện $4t^3 - 3t \ge 0$ rồi phân tích thành $\left(t^2 - \frac{1}{2}\right)\left(t^2 - \frac{2+\sqrt{2}}{4}\right)\left(t^2 - \frac{2-\sqrt{2}}{4}\right) = 0$. — Vũ Đình Hòa; ghi nhận đông đảo bạn đọc có lời giải đúng trên cả nước.)*

---

### Bài T7/480
Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^2 - 2ax - 1 = 0$ ($a \in \mathbb{Z}$). Chứng minh $\dfrac{1}{8}(x_1^{2n} - x_2^{2n})(x_1^{4n} - x_2^{4n})$ là tích của ba số tự nhiên liên tiếp với mọi $n \in \mathbb{N}$.

**Lời giải.** Theo Viète: $x_1 + x_2 = 2a$, $x_1 x_2 = -1$. Ta có:
$$\frac{1}{8}(x_1^{2n} - x_2^{2n})(x_1^{4n} - x_2^{4n}) = \frac{1}{8}\left[(x_1^{2n} + x_2^{2n})^2 - 4\right](x_1^{2n} + x_2^{2n}) = \frac{S_n - 2}{2}\cdot\frac{S_n}{2}\cdot\frac{S_n + 2}{2},$$
với $S_n = x_1^{2n} + x_2^{2n}$. Bằng quy nạp theo $n$: $S_0 = 2$, $S_1 = 4a^2 + 2$ đều nguyên dương chẵn, và $S_{n+1} = S_1 S_n - S_{n-1}$ nên $S_n$ nguyên dương chẵn với mọi $n \in \mathbb{N}$. Do đó $\dfrac{S_n - 2}{2}, \dfrac{S_n}{2}, \dfrac{S_n + 2}{2}$ là ba số tự nhiên liên tiếp.
*(Trần Hữu Nam — Tuyên dương các bạn có lời giải ngắn gọn từ Vĩnh Phúc, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Thừa Thiên Huế, Quảng Nam, Quảng Ngãi, Bình Phước, Vĩnh Long, Long An, Lâm Đồng.)*

---

### Bài T8/480
Đường tròn tâm $I$ nội tiếp $\triangle ABC$ tiếp xúc $BC, CA, AB$ tại $D, E, F$. Gọi $X = DE \cap AB$, $Y = CF \cap DE$. Chứng minh $IY \perp CX$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-30-giai-t8-480.svg' | relative_url }}" alt="Hình minh họa lời giải T8/480">
  <figcaption>Hình minh họa T8/480</figcaption>
</figure>

**Lời giải.** Gọi $Z$ là giao điểm thứ hai của $CF$ với $(I)$. Vì $\triangle CEF \backsim \triangle CZE$ và $\triangle CDF \backsim \triangle CZD$ kết hợp $CD = CE$, ta có $\dfrac{EF}{EZ} = \dfrac{DF}{DZ}$, nên $DFEZ$ là tứ giác điều hòa. Do đó tiếp tuyến tại $F, Z$ của $(I)$ và đường thẳng $DE$ đồng quy tại $X$, tức $XZ$ tiếp xúc $(I)$ nên $FZ$ là đường đối cực của $X$ đối với $(I)$.
Vì $Y \in FZ$ nên đường đối cực của $Y$ đi qua $X$; mặt khác $Y \in DE$ (đường đối cực của $C$) nên đường đối cực của $Y$ đi qua $C$. Vậy $CX$ là đường đối cực của $Y$ đối với $(I)$, suy ra $IY \perp CX$.
*(Hồ Quang Vinh — Ghi nhận rất nhiều lời giải tốt dùng cực – đối cực, tứ giác điều hòa và định lí Brocard từ bạn đọc khắp cả nước.)*

---

### Bài T9/480
Cho $a, b, c > 0$ thỏa $24ab + 44bc + 33ca \le 1$. Tìm giá trị nhỏ nhất của $P = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$.

**Lời giải.** Đặt $x = 9a, y = 10b, z = 11c$. Giả thiết thành $4xy + 6yz + 5zx \le 15$ và $P = \dfrac{9}{x} + \dfrac{10}{y} + \dfrac{11}{z}$.
Theo Cauchy cho 15 số: $15 \ge 4xy + 6yz + 5zx \ge 15\sqrt[15]{x^9 y^{10} z^{11}} \Rightarrow x^9 y^{10} z^{11} \le 1$.
Áp dụng Cauchy cho 30 số:
$$P = \underbrace{\frac{1}{x} + \dots + \frac{1}{x}}_{9} + \underbrace{\frac{1}{y} + \dots + \frac{1}{y}}_{10} + \underbrace{\frac{1}{z} + \dots + \frac{1}{z}}_{11} \ge 30\sqrt[30]{\frac{1}{x^9 y^{10} z^{11}}} \ge 30.$$
Đẳng thức xảy ra khi $x = y = z = 1$, tức $a = \dfrac{1}{9}, b = \dfrac{1}{10}, c = \dfrac{1}{11}$. Vậy $\min P = 30$.
*(Nguyễn Văn Mậu — Ghi nhận đông đảo bạn đọc giải đúng bằng AM-GM, Cauchy-Schwarz hoặc Hölder.)*

---

### Bài T10/480
Tìm tất cả các bộ gồm 19 số nguyên dương phân biệt có tổng bằng $2017$ và tổng các chữ số của mỗi số đều bằng nhau.

**Lời giải** *(của bạn Nguyễn Minh Hiếu, 11 Toán 1, THPT chuyên ĐHSP Hà Nội).*
Gọi 19 số là $a_1 > a_2 > \dots > a_{19}$ với $S(a_i) = t \in \mathbb{N}^*$.
Nếu $a_{19} > 99$ thì $\sum a_i \ge 100 + \dots + 118 > 2017$, vô lý; nên $a_{19} \le 99 \Rightarrow t \le 18$.
Vì $a_i \equiv S(a_i) \pmod 9$ nên $2017 - 19t \;\vdots\; 9 \Rightarrow t \in \{1, 10\}$. Dễ thấy $t > 1$ nên $t = 10$.
Liệt kê 22 số nguyên dương đầu tiên có tổng chữ số bằng 10:
$$19, 28, 37, 46, 55, 64, 73, 82, 91, 109, 118, 127, 136, 145, 154, 163, 172, 181, 190, 208, 217, 226.$$
Vì $\sum_{i=2}^{19} a_i \ge 19 + 28 + \dots + 181 = 1800$, suy ra $a_1 \le 217$, tức $a_1 \in \{190, 208, 217\}$:
- Nếu $a_1 = 217$: buộc 18 số còn lại là 18 số nhỏ nhất $19, \dots, 181$ (tổng $1800 + 217 = 2017$, thỏa mãn).
- Nếu $a_1 = 208$: $a_1 + a_3 + \dots + a_{19} \ge 208 + 19 + \dots + 172 = 1827 \Rightarrow a_2 \le 190$, nên $a_2 \in \{181, 190\}$. Kiểm tra cho duy nhất $a_2 = 190$ và 17 số nhỏ nhất $19, \dots, 172$ (tổng $2017$).
- Nếu $a_1 = 190$: tổng lớn nhất chỉ bằng $1990 < 2017$ (loại).

Vậy có đúng hai bộ thỏa mãn: $\{19, 28, \dots, 181, 217\}$ và $\{19, 28, \dots, 172, 190, 208\}$.
*(Đặng Hùng Thắng — Tuyên dương các bạn có lời giải tốt ở Bình Phước, Quảng Nam, Nam Định, Thanh Hóa.)*

---

### Bài T11/480
Cho dãy $(a_n)$ xác định bởi $a_0 = 610, a_1 = 89$ và $a_{n+2} = 7a_{n+1} - a_n$ ($n \ge 0$). Tìm tất cả $n$ để $2a_{n+1}a_n - 3$ là lũy thừa bậc 4 của một số nguyên.

**Lời giải.** Tính các số hạng đầu: $a_2 = 13, a_3 = 2, a_4 = 1, a_5 = 5$, và quy nạp thấy $a_n \in \mathbb{N}^*$ với mọi $n$.
Từ $a_{n+2} + a_n = 7a_{n+1}$ suy ra $a_{n+2}a_n - a_{n+1}^2 = a_{n+1}a_{n-1} - a_n^2 = \dots = a_2 a_0 - a_1^2 = 9$.
Biến đổi $a_{n+1}^2 = (7a_n - a_{n-1})a_{n+1} = 7a_n a_{n+1} - (a_n^2 + 9)$, thu được:
$$a_n a_{n+1} - 1 = \left(\frac{a_{n+1} + a_n}{3}\right)^2 \qquad (\forall n \ge 1).$$
- Với $n = 0$: $2a_1 a_0 - 3 = 108577$, không là lũy thừa bậc 4 ($18^4 < 108577 < 19^4$).
- Với $n \ge 1$: đặt $x = \dfrac{a_{n+1} + a_n}{3} \in \mathbb{N}^*$, phương trình $2a_n a_{n+1} - 3 = y^4$ trở thành $2x^2 - 1 = y^4$.
  Bằng phương pháp lùi vô hạn Fermat (chứng minh không tồn tại nghiệm nguyên dương cho hệ $p^2 + q^2 = x^2, p^2 - q^2 = y^2$ khi $x > 1, y > 1$), ta suy ra nghiệm nguyên dương duy nhất là $x = y = 1$. Khi đó $a_{n+1} + a_n = 3$, chỉ xảy ra tại $n = 3$ ($a_3 = 2, a_4 = 1$).

Vậy $n = 3$ là giá trị duy nhất thỏa mãn.
*(Nguyễn Minh Đức — Chúc mừng bạn Phạm Lý Nhật Duy, 10/1 THPT chuyên Lê Thánh Tông, TP. Hội An, Quảng Nam có lời giải đúng duy nhất gửi về Tòa soạn.)*

---

### Bài T12/480
Cho $\triangle ABC$ không cân, không vuông tại $A$, hai đường cao $BE, CF$. Hai đường tròn $(O_1), (O_2)$ cùng qua $A$ và tiếp xúc $BC$ tại $B, C$; gọi $D$ là giao điểm thứ hai của $(O_1)$ và $(O_2)$. Gọi $M, N$ là giao điểm thứ hai của $BA, BD$ với $(O_2)$; $P, Q$ là giao điểm thứ hai của $CA, CD$ với $(O_1)$; $R = AD \cap EF$; $S = MP \cap NQ$. Chứng minh $RS \perp BC$.

**Bổ đề.** Với $X = BD \cap AC$, $Y = CD \cap AB$, chứng minh: (1) $R \in XY$; (2) $XY \parallel BC$ và $RX = RY$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-31-giai-t12-480-h1.svg' | relative_url }}" alt="Hình 1 lời giải T12/480: Bổ đề">
  <figcaption>Hình 1 (T12/480)</figcaption>
</figure>

*Chứng minh bổ đề (h.1).*
1) Gọi $H$ là trực tâm $\triangle ABC$; $I = AD \cap BC$, $W = EF \cap BC$. Bằng cộng góc định hướng suy ra $B, C, D, H$ đồng viên và $(DH, DA) \equiv \frac{\pi}{2} \pmod\pi$, nên $A, H, D, E, F$ đồng viên. Xét trục đẳng phương của ba đường tròn $(BCEF), (BCDH), (AHDEF)$ suy ra $BC, EF, DH$ đồng quy tại $W$ (tức $D, H, W$ thẳng hàng). Do đó $(ADRI) = W(ADRI) = W(AHEB) = -1$, suy ra $B(YXRC) = B(ADRI) = C(YXRB)$, nên $R, X, Y$ thẳng hàng.
2) Do $IB = \sqrt{IA \cdot ID} = IC$, áp dụng định lí Ceva cho $\triangle ABC$ với $AD, BX, CY$ đồng quy suy ra $YX \parallel BC$; kết hợp Thales có $\dfrac{\overline{RX}}{\overline{RY}} = -\dfrac{\overline{IC}}{\overline{IB}} = -1$, nên $R$ là trung điểm $XY$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-32-giai-t12-480-h2.svg' | relative_url }}" alt="Hình 2 lời giải T12/480: Chứng minh RS vuông góc BC">
  <figcaption>Hình 2 (T12/480)</figcaption>
</figure>

**Trở lại Bài T12/480 (h.2).** Bằng cộng góc định hướng: $\triangle BPQ$ cân tại $B$ và $PQ \parallel BC$; tương tự $\triangle CNM$ cân tại $C$ và $NM \parallel BC$; đồng thời $BP \parallel CN$ và $BQ \parallel CM$.
Do đó hai tam giác $CMN$ và $BPQ$ là ảnh của nhau qua một phép vị tự hoặc tịnh tiến, suy ra $\dfrac{\overline{XP}}{\overline{XC}} = \dfrac{\overline{BP}}{\overline{NC}} = \dfrac{\overline{SP}}{\overline{SM}} \Rightarrow SX \parallel CM$. Tương tự $SY \parallel CN$.
Vì $XY \parallel BC \parallel MN$, $\triangle SXY \backsim \triangle CMN$ nên $\triangle SXY$ cân tại $S$. Mà $R$ là trung điểm $XY$ và $XY \parallel BC$, suy ra $SR \perp BC$.
*(Nguyễn Minh Hà — Lời giải dựa theo ý tưởng bạn Võ Minh Quân, THPT chuyên Thăng Long, Đà Lạt; tuyên dương các bạn có lời giải đúng ở Vĩnh Phúc, Nam Định, Thanh Hóa, Thừa Thiên Huế, Quảng Nam, Quảng Ngãi.)*

---

### Bài L1/480
Mắc vào hai điểm bất kỳ $M, N$ của một vòng dây dẫn đồng chất, tiết diện đều tâm $O$ bán kính $a$ hai dây dẫn thẳng rất dài hướng theo phương bán kính nối vào nguồn điện ở xa. Tính cảm ứng từ tại tâm $O$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-33-giai-l1-480-a.svg' | relative_url }}" alt="Hình minh họa đề bài L1/480">
  <figcaption>Hình 1 (L1/480)</figcaption>
</figure>

**Lời giải.** Theo nguyên lý chồng chất từ trường, $\vec{B}_0 = \vec{B}_1 + \vec{B}_2 + \vec{B}_{dMP} + \vec{B}_{dNQ}$. Vì $O$ nằm trên phương hai dây thẳng nên $\vec{B}_{dMP} = \vec{B}_{dNQ} = \vec{0}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-34-giai-l1-480-b.svg' | relative_url }}" alt="Hình phân tích dòng điện L1/480">
  <figcaption>Hình 2 (L1/480)</figcaption>
</figure>

Gọi $l_1, l_2$ và $I_1, I_2$ là độ dài và cường độ dòng điện qua hai cung dây $(1), (2)$. Hai vectơ $\vec{B}_1, \vec{B}_2$ vuông góc mặt phẳng vòng dây và ngược chiều nhau, có độ lớn $B_1 = \dfrac{10^{-7} I_1 l_1}{a^2}$ và $B_2 = \dfrac{10^{-7} I_2 l_2}{a^2}$.
Vì hai nhánh mắc song song nên $I_1 R_1 = I_2 R_2$, mà dây đồng chất tiết diện đều nên $R_1 \sim l_1, R_2 \sim l_2 \Rightarrow I_1 l_1 = I_2 l_2$. Do đó $B_0 = |B_1 - B_2| = 0$.
*(Đinh Thị Thái Quỳnh — Chúc mừng hai bạn Lý Nhật Linh (Lào Cai) và Ngô Nguyễn Quỳnh Mơ (Thừa Thiên Huế) có lời giải đúng.)*

---

### Bài L2/480
Mạch điện gồm tải $Z_2$ nối tiếp điện trở $R$ vào nguồn xoay chiều hiệu dụng $U_1$. Ban đầu điện áp và hệ số công suất trên tải là $U_2, \cos\varphi_2 = 0{,}6$; điện áp trên $R$ là $\Delta U = \dfrac{U_2}{4}$; hệ số công suất toàn mạch $\cos\varphi_1 = 0{,}8$. Điều chỉnh $Z_2$ và điện áp nguồn sao cho công suất tỏa nhiệt trên $R$ giảm 100 lần, còn công suất $P_2$ và $\cos\varphi_2$ trên tải không đổi. Hỏi điện áp nguồn phải tăng bao nhiêu lần?

**Lời giải.** Ban đầu $\vec{U}_1 = \Delta\vec{U} + \vec{U}_2 \Rightarrow U_1\cos\varphi_1 = \Delta U + U_2\cos\varphi_2 = \left(\dfrac{1}{4} + 0{,}6\right)U_2 \Rightarrow U_1 = \dfrac{17}{16}U_2$ $(1)$.
Khi công suất trên $R$ giảm 100 lần: $I' = \dfrac{I}{10} \Rightarrow \Delta U' = \dfrac{\Delta U}{10} = \dfrac{U_2}{40}$. Vì $P_2 = U_2 I \cos\varphi_2 = U'_2 I' \cos\varphi_2$ không đổi nên $U'_2 = 10 U_2$.
Từ $\vec{U}'_1 = \vec{U}'_2 + \Delta\vec{U}'$, áp dụng định lí hàm số côsin:
$$U'_1 = \sqrt{U'^2_2 + \Delta U'^2 + 2U'_2 \Delta U' \cos\varphi_2} = U_2\sqrt{10^2 + \frac{1}{40^2} + 2 \cdot 0{,}6 \cdot 10 \cdot \frac{1}{40}} \approx 10{,}015\,U_2.$$
Suy ra $\dfrac{U'_1}{U_1} \approx 9{,}43$ lần.
*(Nguyễn Xuân Quang — Rất tiếc không có bạn nào gửi lời giải đúng cho bài Vật lý này.)*
