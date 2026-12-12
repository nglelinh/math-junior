---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 337)"
slug: "11-giai-bai-ky-truoc-337"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 341
month: "11"
year: 2005
magazine_pages: "18–26, tiếp 7"
pages: "18–26, 7"
lang: vi
permalink: /thtt/341/11-giai-bai-ky-truoc-337/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/337 (Lớp 6)

*Tìm bốn chữ số đầu tiên bên trái của số $S$ gồm $1000$ số hạng:*
$$S = 1 + 2^2 + 3^3 + \dots + n^n + \dots + 1000^{1000}.$$

**Lời giải.** Ta có $1000^{999} > 1000^{999} - 1$ (1). Từ
$$1000^{999} - 1 = (1000 - 1)(1000^{998} + 1000^{997} + \dots + 1000 + 1) = 999(1000^{998} + 1000^{997} + \dots + 1000 + 1),$$
suy ra
$$1000^{999} - 1 > 999^{999} + 998^{998} + \dots + 2^2 + 1. \tag{2}$$
Từ (1), (2), ta được $1000^{999} > 999^{999} + 998^{998} + \dots + 2^2 + 1$. Do đó
$$1000^{1000} + 1000^{999} > 1000^{1000} + 999^{999} + 998^{998} + \dots + 2^2 + 1 = S. \tag{3}$$
Mặt khác ta có $S > 1000^{1000}$ (4). Từ (3) và (4) suy ra
$$1000^{1000} < S < 1000^{1000} + 1000^{999}, \quad \text{hay} \quad 1000 \cdot 1000^{999} < S < 1001 \cdot 1000^{999}.$$
Lưu ý rằng khi viết trong hệ thập phân, $1000 \cdot 1000^{999}$ bắt đầu bằng $1000$ và tiếp theo là $2997$ chữ số $0$; còn $1001 \cdot 1000^{999}$ bắt đầu bằng $1001$ và tiếp theo là $2997$ chữ số $0$. Từ đó suy ra bốn chữ số đầu tiên bên trái của số $S$ lần lượt là $1, 0, 0, 0$.

*Nhận xét (Nguyễn Anh Dũng):* Gần một nửa số bài gửi về mắc lỗi khi chỉ chứng minh $1000^{1000} < S < 1000^{1000} + 1000^{999} + \dots + 1000$ rồi vội kết luận, quên rằng có nhiều số bắt đầu bằng $1001$ vẫn thỏa mãn bất đẳng thức này. Các bạn có lời giải tốt: Lê Quang Huy (Hà Nội), La Hồng Quân (Thanh Hóa), Trần Thị Ánh Nguyên (Khánh Hòa), Nguyễn Thị Thu Thảo (Nam Định).

---

## Bài T2/337 (Lớp 7)

*Cho tam giác $ABC$ có $AB > AC$. Trên các cạnh $AB$ và $AC$ theo thứ tự lấy các điểm $M$ và $N$ sao cho $AM = AN$. Gọi $K$ là giao điểm của $BN$ và $CM$. Hãy so sánh độ dài của $KB$ và $KC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/t2-337-tam-giac.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T2/337">
  <figcaption>Hình minh họa Bài T2/337</figcaption>
</figure>

**Lời giải.** Trên đoạn $AB$ lấy điểm $I$ sao cho $AI = AC$. Khi đó $\triangle AMC = \triangle ANI$ (c.g.c) $\Rightarrow NI = MC$ (1).

Vì $\triangle AIC$ cân tại $A$, suy ra $\widehat{AIC} < 90^\circ$, do đó $\widehat{AIN} < 90^\circ$ (tia $IN$ nằm giữa hai tia $IA$ và $IC$). Vì $\widehat{AIN} + \widehat{BIN} = 180^\circ$ nên $\widehat{BIN} > 90^\circ$. Trong tam giác $BIN$, góc $\widehat{BIN}$ là góc tù nên nó là góc lớn nhất, suy ra $BN > IN$ (2). Từ (1) và (2) ta có $BN > CM$ (3).

Cũng do $\triangle AMC = \triangle ANI$ nên $\widehat{AMC} = \widehat{ANI}$, mà $\widehat{AMN} = \widehat{ANM}$ (do $\triangle AMN$ cân), suy ra $\widehat{KMN} = \widehat{INM}$. Ta lại có $\widehat{INM} < \widehat{KNM}$ (do $I$ nằm giữa $M$ và $B$), do đó $\widehat{KMN} < \widehat{KNM}$. Suy ra trong $\triangle KMN$ có $KM > KN$ (4).

Từ (3) và (4) ta có $BN + KM > CM + KN \Rightarrow BN - KN > CM - KM$ hay $BK > CK$.

*Nhận xét (Nguyễn Xuân Bình):* Không ít bạn mắc sai lầm khi trừ từng vế hai bất đẳng thức cùng chiều. Nhiều bạn ở Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Khánh Hòa, Bình Định, Gia Lai có lời giải ngắn gọn và chính xác.

---

## Bài T3/337

*Xét một tam giác có số đo độ dài ba cạnh là ba số tự nhiên liên tiếp lớn hơn $3$ và số đo diện tích của tam giác cũng là số tự nhiên. Chứng minh rằng tồn tại một đường cao của tam giác đã cho chia tam giác đó thành hai tam giác nhỏ mà số đo độ dài các cạnh của cả hai tam giác nhỏ cũng là số tự nhiên.*

**Lời giải** *(theo bạn Nguyễn Quốc Đại, 9A7, THCS Trần Đăng Ninh, Nam Định).*

Xét $\triangle ABC$ với $BC = a, AB = a - 1, AC = a + 1$. Góc $ABC$ là góc lớn nhất vì đối diện với cạnh $AC$ dài nhất. Ta có:
$$a^2 + (a - 1)^2 > (a + 1)^2 \iff 2a^2 - 2a + 1 > a^2 + 2a + 1 \iff a^2 > 4a \iff a > 4. \tag{1}$$
BĐT này đúng theo giả thiết ($a - 1 > 3 \Rightarrow a > 4$). Do $AB^2 + BC^2 > AC^2$ nên góc $ABC$ nhọn, từ đó $\triangle ABC$ có ba góc nhọn và chân $H$ của đường cao $AH$ nằm trong đoạn $BC$. Từ $AC^2 - HC^2 = AB^2 - HB^2$ suy ra
$$HC^2 - HB^2 = AC^2 - AB^2 = (a + 1)^2 - (a - 1)^2 = 4a,$$
nên $HC - HB = 4$ (vì $HB + HC = a$). Do đó $HC = \dfrac{a + 4}{2}$, $HB = \dfrac{a - 4}{2}$. Ta tính được
$$HA = \sqrt{AC^2 - HC^2} = \frac{1}{2}\sqrt{3(a^2 - 4)}, \qquad S_{ABC} = \frac{1}{2}HA \cdot BC = \frac{a\sqrt{3(a^2 - 4)}}{4}. \tag{3}$$
Nếu $a$ là số lẻ thì tử số của (3) không chia hết cho $4$ nên $S_{ABC}$ không nguyên. Do đó $a$ phải là số chẵn, $a = 2b$, lúc đó $S_{ABC} = b\sqrt{3(b^2 - 1)}$ phải là số nguyên, suy ra $b^2 - 1 = 3c^2$ (với $b, c$ là số nguyên dương) (4).

Chú ý rằng phương trình (4) có nghiệm nguyên dương, chẳng hạn $b = 7, c = 4, a = 14$, lúc đó $S = 3abc$ *(chính xác $S = 3bc = 84$)*, $HA = 3c, HC = b + 2, HB = b - 2$ đều là số nguyên. Như vậy đường cao $AH$ của $\triangle ABC$ chia tam giác $ABC$ thành hai tam giác nhỏ $ABH$ và $ACH$ có số đo các cạnh đều là số nguyên dương.

*Nhận xét (Việt Hải):* Một số bạn dùng công thức Héron nhưng quên chứng minh $H$ nằm trong đoạn $BC$ hoặc quên chỉ ra phương trình (4) có nghiệm nguyên dương. Nhiều bạn ở Phú Thọ, Hà Tây, Thanh Hóa, Quảng Trị, Khánh Hòa giải tốt.

---

## Bài T4/337

*Giải phương trình*
$$x^3 - 3x^2 + 2\sqrt{(x + 2)^3} - 6x = 0. \tag{1}$$

**Lời giải.** Điều kiện: $x \ge -2$ ($*$). Viết lại (1) dưới dạng:
$$x^3 - 3x(x + 2) + 2\sqrt{(x + 2)^3} = 0. \tag{2}$$
Đặt $y = \sqrt{x + 2} \ge 0$. Khi đó (2) trở thành:
$$x^3 - 3xy^2 + 2y^3 = 0 \iff (x - y)^2(x + 2y) = 0.$$
Do đó $x = y$ hoặc $x = -2y$.
- Với $x = y$ ta có:
$$x = \sqrt{x + 2} \iff \begin{cases} x \ge 0 \\ x^2 = x + 2 \end{cases} \iff \begin{cases} x \ge 0 \\ (x + 1)(x - 2) = 0 \end{cases} \iff x = 2 \quad (\text{thỏa mãn}).$$
- Với $x = -2y$ ta có:
$$x = -2\sqrt{x + 2} \iff \begin{cases} x \le 0 \\ x^2 = 4(x + 2) \end{cases} \iff \begin{cases} x \le 0 \\ x^2 - 4x - 8 = 0 \end{cases} \iff x = 2 - 2\sqrt{3} \quad (\text{thỏa mãn } (*)).$$

Vậy phương trình đã cho có hai nghiệm: $x = 2$ và $x = 2 - 2\sqrt{3}$.

*Nhận xét (Trần Hữu Nam):* Lưu ý biến đổi tương đương $\sqrt{f(x)} = g(x) \iff g(x) \ge 0$ và $f(x) = g^2(x)$. Nhiều bạn ở Vĩnh Phúc, Hải Dương, Nam Định, Thanh Hóa, Quảng Trị, Quảng Nam, Bà Rịa – Vũng Tàu, Khánh Hòa giải tốt.

---

## Bài T5/337

*Tìm giá trị lớn nhất của biểu thức $T = 2ac + bd + cd$, trong đó các số thực $a, b, c, d$ thỏa mãn các điều kiện: $4a^2 + b^2 = 2$ và $c + d = 4$.*

**Lời giải** *(của bạn Nguyễn Thị Hằng, 8C, THCS Lê Hữu Lập, Hậu Lộc, Thanh Hóa).*

Với mọi $a, b, c, d \in \mathbb{R}$ ta luôn có:
$$\begin{cases} \left(2a - \dfrac{c}{2}\right)^2 \ge 0 \\ \left(b - \dfrac{d}{2}\right)^2 \ge 0 \\ (c - d)^2 \ge 0 \end{cases} \iff \begin{cases} 2ac \le 4a^2 + \dfrac{c^2}{4} & (1) \\ bd \le b^2 + \dfrac{d^2}{4} & (2) \\ cd \le \dfrac{(c + d)^2}{8} + \dfrac{cd}{2} & (3) \end{cases}$$
Cộng theo từng vế của (1), (2) và (3) ta được:
$$T = 2ac + bd + cd \le 4a^2 + b^2 + \frac{c^2}{4} + \frac{d^2}{4} + \frac{cd}{2} + \frac{(c + d)^2}{8} = (4a^2 + b^2) + \frac{3(c + d)^2}{8} = 2 + \frac{3 \cdot 4^2}{8} = 8.$$
$T = 8$ khi và chỉ khi dấu bằng xảy ra đồng thời ở (1), (2), (3), tức là khi $a = \dfrac{1}{2}, b = 1, c = d = 2$. Vậy giá trị lớn nhất của $T$ là $8$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Một số bạn áp dụng BĐT Cauchy quên điều kiện không âm trong khi đề bài chỉ cho số thực. Rất nhiều bạn trên toàn quốc giải tốt bài này.

---

## Bài T6/337

*Cho tam giác $ABC$. Các tia phân giác trong $BM$ và $CN$ ($M$ thuộc $AC$, $N$ thuộc $AB$) cắt nhau tại $D$. Chứng minh rằng tam giác $ABC$ vuông tại $A$ khi và chỉ khi $2BD \cdot CD = BM \cdot CN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/t6-337-phan-giac.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T6/337">
  <figcaption>Hình minh họa Bài T6/337</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, CA = b, AB = c$. Theo tính chất đường phân giác ta có $\dfrac{MA}{MC} = \dfrac{AB}{CB}$, suy ra $\dfrac{MA}{MC + MA} = \dfrac{c}{a + c}$ hay $MA = \dfrac{bc}{a + c}$.

Mặt khác từ $AD$ là phân giác của góc $BAM$ ta có $\dfrac{DB}{DM} = \dfrac{BA}{MA}$. Cùng với trên, suy ra:
$$\frac{BD}{BD + DM} = \frac{BA}{BA + MA} \quad \text{hay} \quad \frac{BD}{BM} = \frac{c}{c + \dfrac{bc}{a + c}} = \frac{a + c}{a + b + c}. \tag{1}$$
Tương tự:
$$\frac{CD}{CN} = \frac{b + a}{a + b + c}. \tag{2}$$
Từ (1) và (2) ta có các biến đổi tương đương:
$$2BD \cdot CD = BM \cdot CN \iff 1 = \frac{2BD \cdot CD}{BM \cdot CN} = \frac{2(c + a)(b + a)}{(a + b + c)^2}$$
$$\iff 2(c + a)(b + a) = (a + b + c)^2 \iff b^2 + c^2 = a^2 \iff \triangle ABC \text{ vuông tại } A.$$
Vậy $\triangle ABC$ vuông tại $A$ khi và chỉ khi $2BD \cdot CD = BM \cdot CN$.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn học sinh THCS khắp các tỉnh thành có lời giải chính xác.

---

## Bài T7/337

*Cho góc $\widehat{xPy} = 30^\circ$. Trên tia $Px$ lấy điểm $A$ và trên tia $Py$ lấy điểm $B$ sao cho $AB = d$ không đổi. Tìm giá trị lớn nhất của chu vi $\triangle PAB$, của diện tích $\triangle PAB$ khi $A, B$ di động trên các cạnh của góc $xPy$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).* Không mất tính tổng quát giả sử $\widehat{PAB} \ge \widehat{PBA}$, do đó $\widehat{PBA} < 90^\circ$. Dựng $AH \perp PB$ thì $H$ nằm trong đoạn $BP$.

Trong tam giác vuông $AHP$ có $\widehat{APH} = 30^\circ$ nên $AH = \dfrac{PA}{2}$ và $PH = \dfrac{PA\sqrt{3}}{2}$ (1). Mặt khác, áp dụng định lí Pythagore cho tam giác vuông $AHB$ ta có $AB^2 = AH^2 + HB^2$, từ đó
$$d^2 = AH^2 + (PB - PH)^2. \tag{2}$$
Từ (1) và (2) có
$$d^2 = PA^2 + PB^2 - \sqrt{3}\,PA \cdot PB = (PA + PB)^2 - (2 + \sqrt{3})\,PA \cdot PB. \tag{3}$$

- **Tìm giá trị lớn nhất của chu vi $\triangle PAB$:** Từ (3), áp dụng BĐT $(X + Y)^2 \ge 4XY$, ta được
$$d^2 \ge (PA + PB)^2 - \frac{(2 + \sqrt{3})(PA + PB)^2}{4}, \quad \text{suy ra} \quad PA + PB \le \frac{2d}{\sqrt{2 - \sqrt{3}}} = (\sqrt{6} + \sqrt{2})d.$$
Gọi $p$ là chu vi tam giác $PAB$ thì $p \le (\sqrt{6} + \sqrt{2} + 1)d$. Đẳng thức xảy ra khi và chỉ khi $PA = PB = \left(\dfrac{\sqrt{6} + \sqrt{2}}{2}\right)d$.

- **Tìm giá trị lớn nhất của diện tích $\triangle PAB$:** Ta có $S_{PAB} = \dfrac{1}{2}AH \cdot PB = \dfrac{1}{4}PA \cdot PB$ (4). Vì $PA^2 + PB^2 \ge 2PA \cdot PB$ nên từ (3) có $d^2 \ge (2 - \sqrt{3})\,PA \cdot PB$ (5). Từ (4), (5) suy ra
$$S_{PAB} \le \frac{d^2}{4(2 - \sqrt{3})} = \frac{(2 + \sqrt{3})d^2}{4}.$$
Đẳng thức xảy ra khi và chỉ khi $PA = PB = \left(\dfrac{\sqrt{6} + \sqrt{2}}{2}\right)d$.

*Nhận xét (Hồ Quang Vinh):* Bài toán hoàn toàn tổng quát được cho góc $\widehat{xPy} = \alpha$ ($0 < \alpha < 180^\circ$) bằng định lí côsin và công thức diện tích $S = \frac{1}{2}PA\cdot PB \sin\alpha$.

---

## Bài T8/337

*Xét hàm số $f : \mathbb{Z} \to \mathbb{Z}$ thỏa mãn $f(0) = 1$ và $f(f(x)) = x + 4f(x)$ với mọi $x \in \mathbb{Z}$. Hãy tìm tất cả các số tự nhiên $n$ ($n \ge 1$) sao cho $f_n(0)$ chia hết cho $20^{11^{2005}}$, trong đó $f_1(x) = f(x)$ và $f_n(x) = f(f_{n-1}(x))$ với mọi $n \ge 2$.*

**Lời giải.** Đặt $u_n = f_n(0)$ với mọi $n = 0, 1, 2, \dots$ thì $u_0 = 0, u_1 = 1, u_2 = 4$ và với mọi $n \ge 0$ thì
$$u_{n+2} = 4u_{n+1} + u_n. \tag{1}$$
PT đặc trưng $x^2 = 4x + 1$ có nghiệm $x_1 = 2 + \sqrt{5}, x_2 = 2 - \sqrt{5}$ suy ra với mọi $n \ge 0$ thì
$$u_n = \frac{x_1^n - x_2^n}{2\sqrt{5}}. \tag{2}$$
Đặt $a = x_1^n = (2 + \sqrt{5})^n, b = x_2^n = (2 - \sqrt{5})^n$ thì $ab = (-1)^n$ (3) và $a - b = 2\sqrt{5}\,u_n$ (4).

Ta tìm điều kiện để $u_n$ chia hết cho $5^k$ và $u_n$ chia hết cho $2^k$.

a) Từ (1) suy ra $u_{n+5} = 305u_{n+1} + 288u_n$, do đó $u_{n+5} \;\vdots\; 5 \iff u_n \;\vdots\; 5$. Vì $u_1 = 1, u_2 = 4, u_3 = 17, u_4 = 72$ không chia hết cho $5$, còn $u_0 = 0, u_5 = 305$ nên $u_n \;\vdots\; 5 \iff n \;\vdots\; 5$ (5).

Sử dụng (2), (3) và (4) ta có:
$$u_{5n} = \frac{a^5 - b^5}{2\sqrt{5}} = u_n(a^4 + a^3 b + a^2 b^2 + ab^3 + b^4) = u_n\left((a - b)^4 + 5ab(a - b)^2 + 5a^2 b^2\right)$$
$$= u_n\left(400u_n^4 + 100(-1)^n u_n^2 + 5\right) = 5u_n\left(80u_n^4 + 20(-1)^n u_n^2 + 1\right) = 5u_n A_n \quad \text{với } (A_n, 5) = 1. \tag{6}$$
Giả sử $n = 5^k \cdot m$ với $(m, 5) = 1$, theo (5) và (6) ta có $u_n = 5^k B_n$ với $(B_n, 5) = 1$. Vậy $u_n \;\vdots\; 5^k \iff n \;\vdots\; 5^k$ với $k \ge 1$.

b) Từ (1) với mọi $n \ge 1$ có $u_{n+2} \equiv u_n \pmod{4}$ mà $u_1 = 1, u_2 = 4$ nên $u_n$ lẻ khi $n$ lẻ và $u_n \;\vdots\; 4$ khi $n$ chẵn (7).

Từ (2), (3) và (4) có
$$u_{2n}^2 = \left(\frac{a^2 - b^2}{2\sqrt{5}}\right)^2 = u_n^2(a + b)^2 = u_n^2\left((a - b)^2 + 4ab\right) = 2^2 u_n^2\left(5u_n^2 + (-1)^n\right). \tag{8}$$
Với mỗi $x \in \mathbb{N}^*$, gọi $s(x)$ là số mũ của $2$ trong phân tích $x$ ra thừa số nguyên tố. Từ (7), (8) ta có:
- Khi $n$ chẵn thì $u_n$ chẵn nên $5u_n^2 + (-1)^n$ lẻ, suy ra $s(u_{2n}) = s(u_n) + 1$.
- Khi $n$ lẻ thì $u_n$ lẻ và $u_n^2 \equiv 1 \pmod{8}$ nên $5u_n^2 + (-1)^n \equiv 4 \pmod{8}$, suy ra $s(u_{2n}) = 2$.

Từ đó, giả sử $n = 2^c \cdot d$ ($c \ge 1$, $d$ lẻ) thì $s(u_n) = c - 1 + s(u_{2d}) = c - 1 + 2 = c + 1$. Do đó $u_n \;\vdots\; 2^c \iff n \;\vdots\; 2^{c-1}$ với $c \ge 2$.

Từ kết quả của a) và b) suy ra:
$$u_n = f_n(0) \;\vdots\; 20^{11^{2005}} \iff n \;\vdots\; 10 \cdot 20^{11^{2005} - 1}$$
*(ghi chú: bản in trên tạp chí in nhầm năm $2001$ ở dòng kết luận, chính xác theo đề bài là $2005$).*

*Nhận xét (Hoàng Trọng Hảo):* Nhiều bạn nhận xét bài toán có kết quả tương tự bài toán của Balatsơ (THTT số 258, 12/1998).

---

## Bài T9/337

*Tìm giá trị lớn nhất của biểu thức $P = (x - y)(y - z)(z - x)(x + y + z)$ trong đó $x, y, z$ là các số thực thuộc đoạn $[0, 1]$.*

**Lời giải.** Không giảm tổng quát, giả sử $x = \max\{x, y, z\}$. Xảy ra hai khả năng: $x \ge y \ge z$ hoặc $x \ge z \ge y$.
- Khi $x \ge y \ge z$ thì $P \le 0$.
- Khi $x \ge z \ge y$ thì hiển nhiên $x - z \ge 0$, $z - y \ge 0$, $0 \le x - z \le 1$, $0 \le x - y \le 1$. Suy ra
$$P = (x - y)(z - y)(x - z)(x + y + z) \le (z - y)(x - z)(x + y + z),$$
hay
$$4P \le \big[2(z - y)\big]\big[(\sqrt{3} + 1)(x - z)\big]\big[(\sqrt{3} - 1)(x + y + z)\big] = Q.$$
Theo BĐT giữa trung bình cộng và trung bình nhân:
$$Q \le \frac{1}{27}\big[2(z - y) + (\sqrt{3} + 1)(x - z) + (\sqrt{3} - 1)(x + y + z)\big]^3 = \frac{1}{27}\big[2\sqrt{3}x - (3 - \sqrt{3})y\big]^3.$$
Để ý rằng $0 \le 2\sqrt{3}x - (3 - \sqrt{3})y \le 2\sqrt{3}$. Suy ra $P \le \dfrac{2\sqrt{3}}{9}$.

Do vậy giá trị lớn nhất của $P$ bằng $\dfrac{2\sqrt{3}}{9}$, đạt được khi $(x, y, z) = \left(1, 0, \dfrac{1}{\sqrt{3}}\right)$ (và các hoán vị vòng quanh).

*Nhận xét (Nguyễn Văn Mậu):* Bài toán thuộc loại trung bình; đông đảo học sinh THPT các tỉnh giải đúng.

---

## Bài T10/337

*Cho số tự nhiên $n \ge 2$ và các số thực dương $a, b$ với $a < b$. Tìm giá trị lớn nhất của biểu thức $Q = \displaystyle\sum_{1 \le i < j \le n} (x_i - x_j)^2$ trong đó $x_1, x_2, \dots, x_n$ là $n$ số thực thuộc đoạn $[a, b]$.*

**Lời giải.** Trước hết ta chứng minh **Bổ đề:** *Giả sử $p, q, r, a, b$ là các số thực với $p \ge 0, a < b$ và $f(x) = px^2 + qx + r$. Khi đó $f(x) \le \max\{f(a), f(b)\}$ với mọi $x \in [a, b]$.*

Thật vậy, giả sử $f(a) \le f(b)$ (trường hợp $f(a) > f(b)$ tương tự). Ta có $f(b) - f(a) = (b - a)(p(b + a) + q) \ge 0$, suy ra $p(b + a) + q \ge 0$. Với mọi $x \in [a, b]$,
$$f(b) - f(x) = (b - x)(p(b + x) + q) \ge 0$$
vì $p(b + x) + q \ge p(b + a) + q \ge 0$ do $p \ge 0, x \ge a$.

**Áp dụng vào bài toán:** Với mỗi $k = 1, \dots, n$, $Q(x_1, \dots, x_n)$ là tam thức bậc hai của $x_k$ với hệ số của $x_k^2$ bằng $n - 1 > 0$. Áp dụng Bổ đề lần lượt cho $k = 1, 2, \dots, n$ ta có:
$$Q(x_1, \dots, x_n) \le \max_{t_1, \dots, t_n \in \{a, b\}} Q(t_1, \dots, t_n).$$
Giả sử có $m$ số $t_i$ bằng $a$ và $n - m$ số bằng $b$. Khi đó
$$Q(t_1, \dots, t_n) = m(n - m)(b - a)^2 = \frac{n^2 - (n - 2m)^2}{4}(b - a)^2 \le \begin{cases} \dfrac{n^2}{4}(b - a)^2 & \text{nếu } n \text{ chẵn}, \\[6pt] \dfrac{n^2 - 1}{4}(b - a)^2 & \text{nếu } n \text{ lẻ}. \end{cases}$$
Đẳng thức xảy ra khi và chỉ khi trong các số $x_1, \dots, x_n$ có $\left[\dfrac{n}{2}\right]$ số bằng $a$, $\left[\dfrac{n}{2}\right]$ số bằng $b$ và số còn lại (khi $n$ lẻ) bằng $a$ hoặc $b$.

*Nhận xét (Nguyễn Minh Đức):* Bổ đề trên chính là tính chất hàm lồi của tam thức bậc hai có $p > 0$.

---

## Bài T11/337

*Một đường thẳng đi qua tâm đường tròn nội tiếp tam giác $ABC$, cắt các cạnh $AB$ và $AC$ theo thứ tự tại $M$ và $N$. Chứng minh rằng:*
$$\frac{BM \cdot CN}{AM \cdot AN} \le \frac{BC^2}{4AB \cdot AC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/t11-337-noi-tiep.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T11/337">
  <figcaption>Hình minh họa Bài T11/337</figcaption>
</figure>

**Lời giải.** Gọi $I$ là tâm, $r$ là bán kính đường tròn nội tiếp $\triangle ABC$. Ta thấy $MN$ đi qua $I$ tương đương với:
$$S_{IAM} + S_{IAN} = \frac{S_{AMN}}{S_{ABC}} \cdot S_{ABC} \iff \frac{1}{2}r \cdot AM + \frac{1}{2}r \cdot AN = \frac{AM \cdot AN}{AB \cdot AC} \cdot \frac{1}{2}r(AB + AC + BC)$$
$$\iff \frac{AB \cdot AC}{AN} + \frac{AB \cdot AC}{AM} = AB + AC + BC \iff \frac{AB \cdot CN}{AN} + \frac{AC \cdot BM}{AM} = BC$$
$$\iff \frac{AB \cdot CN}{BC \cdot AN} + \frac{AC \cdot BM}{BC \cdot AM} = 1. \tag{*}$$
Theo BĐT Cauchy:
$$1 \ge 2\sqrt{\frac{AB \cdot AC \cdot BM \cdot CN}{BC^2 \cdot AM \cdot AN}} \implies \frac{BM \cdot CN}{AM \cdot AN} \le \frac{BC^2}{4AB \cdot AC} \quad (\text{đpcm}).$$
Đẳng thức xảy ra khi và chỉ khi $\dfrac{AB \cdot CN}{BC \cdot AN} = \dfrac{AC \cdot BM}{BC \cdot AM} = \dfrac{1}{2}$, tức là $\dfrac{AM}{BM} = \dfrac{2AC}{BC}$ và $\dfrac{AN}{CN} = \dfrac{2AB}{BC}$.

*Nhận xét (Nguyễn Minh Hà):* Nhiều bạn chỉ chứng minh chiều thuận $MN \ni I \Rightarrow (*)$ mà quên chỉ rõ tính tương đương hai chiều để khẳng định điều kiện đẳng thức xảy ra.

---

## Bài T12/337

*Cho hình tứ diện $ABCD$. Gọi $A_1, B_1, C_1, D_1$ lần lượt là trọng tâm các mặt đối diện với các đỉnh $A, B, C, D$. Các đường thẳng $AA_1, BB_1, CC_1, DD_1$ cắt mặt cầu ngoại tiếp tứ diện $ABCD$ lần nữa theo thứ tự tại $A_2, B_2, C_2, D_2$. Chứng minh rằng:*
$$\frac{AA_1}{AA_2} + \frac{BB_1}{BB_2} + \frac{CC_1}{CC_2} + \frac{DD_1}{DD_2} \le \frac{8}{3}. \tag{*}$$

**Lời giải** *(dựa theo Nguyễn Văn Hậu, 12A1, THPT Yên Dũng 2, Bắc Giang).*

Đổi kí hiệu các điểm $A, B, C, D$; $A_1, B_1, C_1, D_1$ và $A_2, B_2, C_2, D_2$ thành $A_1, A_2, A_3, A_4$; $M_1, M_2, M_3, M_4$ và $A'_1, A'_2, A'_3, A'_4$. BĐT ($*$) viết lại là:
$$q = \sum_{i=1}^4 \frac{A_i M_i}{A_i A'_i} \le \frac{8}{3}. \tag{**}$$
Gọi $G$ là trọng tâm tứ diện $A_1 A_2 A_3 A_4$, $O$ và $R$ lần lượt là tâm và bán kính mặt cầu ngoại tiếp tứ diện. Ta có:
$$\sum_{i=1}^4 \overrightarrow{GA_i} = \vec{0}, \qquad \mathcal{P}_{G/(O, R)} = -\overrightarrow{GA_i}\cdot \overrightarrow{GA'_i} = GA_i \cdot GA'_i = R^2 - OG^2 = p, \tag{1}$$
và
$$\sum_{i=1}^4 GA_i^2 = 4(R^2 - OG^2) = 4p. \tag{2}$$
Từ (1) có $A_i A'_i = GA_i + GA'_i = \dfrac{p + GA_i^2}{GA_i}$ (3). Vì $A_i M_i = \dfrac{4}{3}GA_i$ nên từ (3) có
$$\frac{A_i M_i}{A_i A'_i} = \frac{4}{3}\frac{GA_i^2}{p + GA_i^2}. \tag{4}$$
Áp dụng BĐT $\dfrac{4}{x + y} \le \dfrac{1}{x} + \dfrac{1}{y}$ ($x, y > 0$) ta được $\dfrac{4}{p + GA_i^2} \le \dfrac{1}{p} + \dfrac{1}{GA_i^2}$ (5). Từ (4) và (5) suy ra
$$\frac{A_i M_i}{A_i A'_i} \le \frac{1}{3} + \frac{GA_i^2}{3p} \implies q \le \frac{4}{3} + \frac{1}{3p}\left(\sum_{i=1}^4 GA_i^2\right) = \frac{4}{3} + \frac{4}{3} = \frac{8}{3}.$$
Đẳng thức xảy ra khi và chỉ khi $GA_i^2 = R^2 - OG^2, \forall i \iff G \equiv O$, tức là tứ diện $A_1 A_2 A_3 A_4$ gần đều (các cạnh đối diện bằng nhau).

*Nhận xét (Nguyễn Đăng Phất):* Bạn Hậu còn chỉ ra bất đẳng thức $\displaystyle\sum_{i=1}^4 \left(\frac{A_i M_i}{A_i A'_i}\right)^2 \le \frac{16}{9}$ và phiên bản cho tam giác $\displaystyle\sum_{i=1}^3 \frac{A_i M_i}{A_i A'_i} \le \frac{9}{4}$.

---

## Bài L1/337

*Cho mạch điện xoay chiều có sơ đồ như ở hình vẽ. Cho biết $C = 1\,\mu\text{F}$; $R = 0{,}1\,\Omega$; $L$ là cuộn cảm thuần có $L = 1\text{ mH}$. Đặt vào hai đầu đoạn mạch một hiệu điện thế xoay chiều có giá trị hiệu dụng $U = 220\text{ V}$ và có tần số góc $\omega$.*
1) *Hỏi $\omega$ phải có trị số $\omega_{\min}$ bằng bao nhiêu để cường độ hiệu dụng của dòng điện mạch chính đạt trị số cực tiểu?*
2) *Tìm cường độ hiệu dụng của các dòng điện mạch chính và mạch rẽ khi $\omega = \omega_{\min}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/l1-337-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều Bài L1/337">
  <figcaption>Sơ đồ mạch điện Bài L1/337</figcaption>
</figure>

**Lời giải.**
1) Vẽ giản đồ vectơ như hình dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/l1-337-gian-do-vecto.svg' | relative_url }}" alt="Giản đồ vectơ dòng điện và điện áp Bài L1/337">
  <figcaption>Giản đồ vectơ Bài L1/337</figcaption>
</figure>

Ta có: $\sin\varphi_2 = \dfrac{U_L}{U_{AB}} = \dfrac{Z_L}{\sqrt{R^2 + Z_L^2}}$; $\cos\varphi_2 = \dfrac{U_R}{U_{AB}} = \dfrac{R}{\sqrt{R^2 + Z_L^2}}$.

Ta thấy $I$ cực tiểu khi $\varphi = 0$; khi đó $I_1 = I_2 \sin\varphi_2$, suy ra:
$$\omega_{\min} = \sqrt{\frac{1}{LC} - \frac{R^2}{L^2}} \approx 3{,}16 \cdot 10^4\text{ (rad/s)}.$$

2) Khi $I$ cực tiểu:
$$I = I_2 \cos\varphi_2 = \frac{UR}{R^2 + L^2 \omega_{\min}^2} = \frac{URC}{L} \approx 0{,}022\text{ (A)};$$
$$I_2 = \frac{I}{\cos\varphi_2} = U\sqrt{\frac{C}{L}} = 6{,}96\text{ (A)}; \qquad I_1 = I_2 \sin\varphi_2 = \frac{UC}{L}\sqrt{\frac{L}{C} - R^2} \approx 6{,}96\text{ (A)}.$$
Lưu ý rằng vì $R^2 \ll \dfrac{L}{C}$ nên kết quả hầu như không phụ thuộc $R$. *(Mai Anh)*

---

## Bài L2/337

*Một vật nhỏ có khối lượng $m = 3\text{ g}$ và tích điện $q = +2\cdot 10^{-4}\text{ C}$, ban đầu đặt ở đỉnh của mặt bán trụ có bán kính $R = 75\text{ cm}$ (hình vẽ). Trong không gian có một từ trường đều, vectơ cảm ứng từ song song với trục của mặt trụ. Nếu ban đầu vật trượt về bên phải thì khi bắt đầu rời khỏi mặt trụ, vật có vận tốc $v_1$, còn nếu ban đầu vật trượt về bên trái thì khi bắt đầu rời khỏi mặt trụ vật có vận tốc là $v_2$. Xác định độ lớn và hướng của vectơ cảm ứng từ, biết rằng $|v_1 - v_2| = 2{,}3\text{ cm/s}$. Bỏ qua các loại lực ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/l2-337-mat-tru.svg' | relative_url }}" alt="Hình minh họa vật trượt trên mặt bán trụ trong từ trường đều Bài L2/337">
  <figcaption>Hình minh họa Bài L2/337</figcaption>
</figure>

**Lời giải.** Theo giả thiết, vectơ cảm ứng từ $\vec{B}$ có phương song song với trục của mặt trụ, nghĩa là vuông góc với mặt phẳng hình vẽ. Giả sử $\vec{B}$ có chiều hướng từ trong ra ngoài mặt phẳng hình vẽ. Vật chịu tác dụng của trọng lực $\vec{P} = m\vec{g}$, phản lực $\vec{N}$ của mặt trụ và lực Loren $\vec{F}$ có độ lớn $F = qvB\sin\gamma = qvB$ (do $\vec{v} \perp \vec{B}$), hướng xuyên tâm.

Phương trình định luật II Newton: $\vec{P} + \vec{N} + \vec{F} = m\vec{a}$ (1). Phản lực $\vec{N}$ và lực Loren vuông góc với quỹ đạo nên không sinh công, do vậy cơ năng của vật bảo toàn. Chọn mốc thế năng ở điểm cao nhất $A$:
$$0 = -mgh + \frac{mv^2}{2}. \tag{2}$$

- Nếu vật chuyển động về bên phải, chiếu (1) lên phương xuyên tâm hướng vào tâm tại điểm rời mặt trụ ($N = 0, v = v_1$):
$$mg\cos\alpha + qv_1 B = \frac{mv_1^2}{R}, \qquad 0 = -mgh_1 + \frac{mv_1^2}{2}, \qquad h_1 = R(1 - \cos\alpha). \tag{3–5}$$
- Tương tự, nếu vật chuyển động về bên trái:
$$mg\cos\beta - qv_2 B = \frac{mv_2^2}{R}, \qquad 0 = -mgh_2 + \frac{mv_2^2}{2}, \qquad h_2 = R(1 - \cos\beta). \tag{6–8}$$

Khử $\cos\alpha, \cos\beta$ ta được:
$$mg + qv_1 B = \frac{3mv_1^2}{2R}, \qquad mg - qv_2 B = \frac{3mv_2^2}{2R}. \tag{9–10}$$
Trừ từng vế (9) và (10) ta rút ra:
$$\frac{3m(v_1^2 - v_2^2)}{2R} = qB(v_1 + v_2) \implies B = \frac{3m(v_1 - v_2)}{2qR}. \tag{11}$$
- Nếu $v_1 > v_2$ thì $B = 0{,}69\text{ (T)}$; vectơ $\vec{B}$ có chiều từ trong ra ngoài mặt phẳng hình vẽ.
- Nếu $v_1 < v_2$ thì từ trường vẫn có độ lớn $0{,}69\text{ (T)}$ nhưng có chiều ngược lại (từ bên ngoài vào trong).

*Nhận xét (Anh Hoàng, tr. 7):* Đa số các bạn giải theo cách trên. Các bạn có lời giải tốt đến từ Bắc Ninh, Thanh Hóa, Tiền Giang, Hà Tĩnh, Khánh Hòa, Nghệ An, Vĩnh Phúc, Hải Dương và Hà Nội.
