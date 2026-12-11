---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 293)"
slug: "12-giai-bai-ky-truoc-293"
section: "Giải bài kì trước"
author: "Ban biên tập"
issue: 297
month: "03"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/297/12-giai-bai-ky-truoc-293/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/293

*Cho các số tự nhiên $n$ và $k$ thỏa mãn các điều kiện: $n = \overline{ab}$ với $a + b = 10$ và số thập phân (hữu hạn hay vô hạn) $\dfrac{k}{n} = \overline{0, a_1 a_2 a_3 \dots}$ có mọi chữ số $a_i$ ($i = 1, 2, 3, \dots$) đều khác $0$. Chứng minh rằng hai chữ số thập phân kề nhau bất kì $a_i, a_{i+1}$ không thể bằng nhau.*

**Lời giải.** Giả sử $\dfrac{k}{n} = \overline{0, a_1 a_2 a_3 \dots}$ với mọi $a_i$ ($i = 1, 2, \dots$) đều khác $0$. Ta sẽ chứng minh bằng phản chứng.

Theo giả thiết $n = \overline{ab} = 10a + b = 10(10 - b) + b = 100 - 9b$ $(1)$.

a) Xét $a_1 = a_2 = c > 0$ thì $\dfrac{100k}{n} = \overline{cc, a_3 \dots}$ nên
$$11c \le \frac{100k}{n} < 11c + 1 \quad \text{hay} \quad \frac{11cn}{100} \le k < \frac{(11c + 1)n}{100}. \qquad (2)$$
Từ $(1)$ có $11cn = 11c(100 - 9b) = 100c(11 - b) + bc$ $(3)$.
$$(11c + 1)n = 100c(11 - b) + bc + 100 - 9b = 100c(11 - b) + 100 - 9(b - c) \le 100c(11 - b) + 100 \quad \text{vì } 9 - c \ge 0. \qquad (4)$$
*(Lưu ý bản in gốc viết $100c(11 - b) + bc + 100 - 9b$ dẫn tới đánh giá tương đương khi $b \ge c$ hoặc trực tiếp từ $100 - 9b + bc = 100 - b(9 - c) \le 100$ do $9 - c \ge 0$.)*

Thay $(3), (4)$ vào $(2)$ được
$$c(11 - b) + \frac{bc}{100} \le k < c(11 - b) + 1.$$
Điều này không xảy ra vì $k$ là số nguyên dương.

b) Giả sử $a_i = a_{i+1} > 0$ với chỉ số $i \ge 1$, khi đó
$$\frac{k \cdot 10^{i-1}}{n} = \overline{a_1 a_2 \dots a_{i-1}, a_i a_{i+1} \dots}$$
Đặt $h = k \cdot 10^{i-1} - n \cdot \overline{a_1 a_2 \dots a_{i-1}}$ thì $\dfrac{h}{n} = \overline{0, a_i a_{i+1} \dots}$ với số tự nhiên $h > 0 \implies h \ge 1$. Áp dụng kết quả câu a ta có điều phải chứng minh.

*Nhận xét (Việt Hải): Một số bạn không nêu rõ $h > 0$. Có $8$ bạn có lời giải đúng đến từ Phú Thọ, Vĩnh Phúc, Hưng Yên, Nam Định, Quảng Trị, Quảng Ngãi, Bình Định.*

## Bài T2/293

*Cho ba số thực $x, y, z$ thỏa mãn các điều kiện: $xyz = 2$ và $xy + yz + zx < \sqrt[3]{2}(x + y + z)$. Chứng minh rằng trong ba số $x, y, z$ có một và chỉ một số lớn hơn $\sqrt[3]{2}$.*

**Lời giải.** *(của Lại Xuân Trường, 9A, THCS Giấy, Phong Châu, Phù Ninh, Phú Thọ)*

Ta có thể phát biểu và chứng minh bài toán tổng quát sau: Cho ba số thực $x, y, z$ thỏa mãn các điều kiện:
$$xyz = k^3 \quad (1), \qquad xy + yz + zx < k(x + y + z) \quad (2)$$
với $k > 0$. Chứng minh rằng trong ba số $x, y, z$ có một và chỉ một số lớn hơn $k$.

Xét $A = (x - k)(y - k)(z - k)$:
$$A = xyz - k(xy + yz + zx) + k^2(x + y + z) - k^3 = k\big[k(x + y + z) - (xy + yz + zx)\big] > 0 \quad (\text{do } (1), (2)).$$
Điều này chứng tỏ trong ba số $(x - k), (y - k), (z - k)$ chỉ xảy ra hai trường hợp:
a) Cả ba số đều dương. Từ đó suy ra $xyz > k^3$ (mâu thuẫn với $(1)$).
b) Chỉ có một số dương, tức có một và chỉ một số lớn hơn $k$.

Cho $k = \sqrt[3]{2}$ ta trở về bài toán cần chứng minh.

*Nhận xét (Tố Nguyên): Rất nhiều bạn ở các tỉnh, thành phố có lời giải tốt.*

## Bài T3/293

*Tìm giá trị nhỏ nhất của biểu thức $\dfrac{x^{20}}{y^{11}} + \dfrac{y^{20}}{z^{11}} + \dfrac{z^{20}}{x^{11}}$ trong đó $x, y, z$ là các số dương thỏa mãn $x + y + z = 2001$.*

**Lời giải.** *(của nhiều bạn)*

Sử dụng bất đẳng thức Côsi cho $20$ số, trong đó có $11$ số $y$ và $8$ số $667$, ta có:
$$\frac{x^{20}}{y^{11} \cdot 667^8} + 11y + 8 \cdot 667 \ge 20\sqrt[20]{\frac{x^{20}}{y^{11} \cdot 667^8} \cdot y^{11} \cdot 667^8} = 20x.$$
Tương tự:
$$\frac{y^{20}}{z^{11} \cdot 667^8} + 11z + 8 \cdot 667 \ge 20y, \qquad \frac{z^{20}}{x^{11} \cdot 667^8} + 11x + 8 \cdot 667 \ge 20z.$$
Cộng theo từng vế các bất đẳng thức trên và bằng biến đổi đơn giản, ta thu được bất đẳng thức
$$\frac{x^{20}}{y^{11}} + \frac{y^{20}}{z^{11}} + \frac{z^{20}}{x^{11}} \ge \big(9(x + y + z) - 3 \cdot 8 \cdot 667\big) \cdot 667^8 = 3 \cdot 667^9,$$
với đẳng thức xảy ra chỉ khi $x = y = z = 667$. Vậy giá trị nhỏ nhất cần tìm là $3 \cdot 667^9$.

*Nhận xét (Vũ Đình Hòa): Khoảng $1/3$ số bạn giải sai do suy luận thiếu chặt chẽ từ $xyz$ hoặc từ $\dfrac{x^{20}}{y^{11}} + \dfrac{y^{20}}{z^{11}} + \dfrac{z^{20}}{x^{11}} \ge x^9 + y^9 + z^9$ mà không chứng minh cực tiểu của $x^9 + y^9 + z^9$.*

## Bài T4/293

*Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. Đường thẳng qua $M$ cắt các cạnh $AB, AC$ lần lượt tại $D, E$. Chứng minh rằng $S_{MBD} \cdot S_{MCE} \le \dfrac{1}{64} S_{ABC}^2$. Xác định vị trí của $M$ để đẳng thức xảy ra.*

**Lời giải.** Hai tam giác có chiều cao bằng nhau thì tỉ số diện tích của chúng bằng tỉ số cạnh đáy, nên
$$\frac{S_{BDM}}{S_{ABC}} = \frac{S_{BDM}}{S_{BDE}} \times \frac{S_{BDE}}{S_{BAE}} \times \frac{S_{BAE}}{S_{ABC}} = \frac{DM}{DE} \times \frac{BD}{BA} \times \frac{AE}{AC}$$
và
$$\frac{S_{MEC}}{S_{ABC}} = \frac{S_{MEC}}{S_{DEC}} \times \frac{S_{DEC}}{S_{DAC}} \times \frac{S_{DAC}}{S_{ABC}} = \frac{ME}{DE} \times \frac{EC}{AC} \times \frac{DA}{BA}.$$
Do đó
$$\frac{S_{MBD} \times S_{MCE}}{S_{ABC}^2} = \frac{BD \times AD}{AB^2} \times \frac{DM \times ME}{DE^2} \times \frac{AE \times EC}{AC^2}.$$
Mà $BD \times AD \le \dfrac{1}{4}(BD + AD)^2 = \dfrac{1}{4}AB^2$ (Bất đẳng thức Côsi). Tương tự $DM \times ME \le \dfrac{1}{4}DE^2$, $AE \times EC \le \dfrac{1}{4}AC^2$.

Vậy $S_{MBD} \times S_{MCE} \le \dfrac{1}{64}S_{ABC}^2$.

Dấu đẳng thức xảy ra khi và chỉ khi ba dấu đẳng thức xảy ra ở ba BĐT Côsi, nghĩa là $BD = AD$, $DM = ME$, $AE = EC$, tức $M$ là trung điểm của trung tuyến xuất phát từ $A$.

*Nhận xét (Vũ Kim Thủy): Nhiều bạn có lời giải gọn gàng từ Vĩnh Phúc, Hải Dương, Phú Thọ, Nam Định, Hải Phòng, Hà Tĩnh.*

## Bài T5/293

*Cho tam giác $ABC$ với $I$ là tâm đường tròn nội tiếp và $G$ là trọng tâm. Biết rằng $AI \perp IG$. Chứng minh: $AB + AC > 2BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-12-t5-293.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/293">
</figure>

**Lời giải.**

*Cách 1.* Nhận xét rằng nếu $\triangle ABC$ cân tại $A$ thì $AI \equiv AG$, vi phạm giả thiết $AI \perp IG$. Giả sử rằng $AB < AC$, $AI$ cắt $BC$ tại $D$, gọi $M$ là trung điểm của $BC$. Dựng $MN \perp AD$ tại $N$. Khi đó $\widehat{ADC} = \widehat{ABC} + \widehat{BAD} > \widehat{ACB} + \widehat{DAC}$. Nhưng vì $\widehat{ADC} + \widehat{ADB} = 180^\circ$ nên $\widehat{ADC} > 90^\circ$.

Từ đó $D$ nằm giữa $I$ và $N$, suy ra $IN > ID$. Mặt khác từ $IG \parallel MN$ ta có $\dfrac{AI}{IN} = \dfrac{AG}{GM} = 2 \implies AI = 2IN > 2ID$.

Áp dụng tính chất đường phân giác trong một tam giác, ta được
$$\frac{AB}{BD} = \frac{AC}{DC} = \frac{AI}{ID} > 2 \implies AB + AC > 2(BD + DC) = 2BC \quad (\text{đpcm}).$$

*Cách 2.* Gọi $P, Q$ lần lượt là các giao điểm của đường thẳng $IG$ với các cạnh $AB$ và $AC$; $x, y$ là khoảng cách từ $G$ đến các cạnh đó. Gọi $h_b, h_c$ là các đường cao của $\triangle ABC$ kẻ từ $B, C$. Khi đó $x = \dfrac{1}{3}h_c$, $y = \dfrac{1}{3}h_b$. Nhận thấy $\triangle APQ$ cân tại $A \implies AP = AQ$, từ đó $(x + y)AP = 2S_{APQ} = 2AP \cdot r$ (trong đó $r$ là bán kính đường tròn nội tiếp $\triangle ABC$). Suy ra $x + y = 2r$ hay $\dfrac{1}{3}(h_b + h_c) = 2r$.

Sử dụng các công thức $h_b = \dfrac{2S_{ABC}}{b} = \dfrac{(a + b + c)r}{b}$; $h_c = \dfrac{(a + b + c)r}{c}$ ta được
$$(a + b + c)\left(\frac{1}{b} + \frac{1}{c}\right) = 6.$$
Áp dụng BĐT $\dfrac{1}{b} + \dfrac{1}{c} > \dfrac{4}{b + c}$ ($b > 0, c > 0, b \ne c$) ta có $b + c > 2a$ hay $AB + AC > 2BC$ (đpcm).

*Nhận xét (Hồ Quang Vinh): Rất nhiều bạn gửi lời giải đúng và gọn gàng.*

## Bài T6/293

*Tìm tất cả các giá trị nguyên của biểu thức $\dfrac{12 - 6x}{16x^4 - 219x + 249}$ trong đó $x$ là biến số thực.*

**Lời giải.** *(của bạn Trần Mạnh Hà, 12A1, THPT chuyên Vĩnh Phúc)*

Ta có $16x^4 - 219x + 249 = (4x^2 - 7)^2 + 56x^2 - 219x + 200$, mà $56x^2 - 219x + 200 > 0$ (do $\Delta < 0$), do đó $16x^4 - 219x + 249 > 0$ ($\forall x$).

Đặt $f(x) = \dfrac{12 - 6x}{16x^4 - 219x + 249}$. Ta chứng minh:
a) $f(x) \le 2 \iff 16x^4 - 216x + 243 \ge 0 \iff (4x^2 - 9)^2 + 18(2x - 3)^2 \ge 0$. Dấu bằng khi $x = \dfrac{3}{2}$.
b) $f(x) > -1 \iff 16x^4 - 225x + 261 > 0 \iff (4x^2 - 9)^2 + 72x^2 - 225x + 180 > 0$, đúng vì tam thức $72x^2 - 225x + 180$ có $\Delta = -1215 < 0$.

Vậy $-1 < f(x) \le 2$. Với $x = 2$ thì $f(x) = 0$. Hàm $f(x)$ liên tục nên đi qua tất cả các giá trị trong $[0, 2]$. Vậy $\exists x$ để $f(x) = 1$. Như vậy, tất cả các giá trị nguyên của $f(x)$ là $0, 1, 2$.

*Nhận xét (Đặng Hùng Thắng): Nhiều bạn ở Phú Yên, Hà Nội, Phú Thọ, Quảng Trị, Hòa Bình, Đồng Nai, Tp. Hồ Chí Minh, Bình Định, Quảng Ngãi có lời giải tốt.*

## Bài T7/293

*Xét dãy số $(u_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $u_1 = a > 0$, $u_{n+1} = u_n + [\sqrt{u_n}] - \left[\dfrac{u_n}{3}\right]$ với mọi $n = 1, 2, 3, \dots$ (kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$). Chứng minh rằng dãy số này có giới hạn và tìm giới hạn đó.*

**Lời giải.** *(của đa số các bạn)*

Từ cách xác định dãy $(u_n)$ ta có nhận xét sau: Nếu $\exists m \in \mathbb{N}^*$ để $u_m = u_{m+1}$ thì $\lim\limits_{n \to \infty} u_n = u_m$.
- Khi $a \in (0; 1) \cup [3; 4) \cup [6; 12)$ thì $u_1 = u_2$ nên $\lim\limits_{n \to \infty} u_n = a$.
- Khi $a \in [1; 2) \cup [4; 5)$ thì $u_3 = u_4 = a + 2$ nên $\lim\limits_{n \to \infty} u_n = a + 2$.
- Khi $a \in [2; 3) \cup [5; 6)$ thì $u_2 = u_3 = a + 1$ nên $\lim\limits_{n \to \infty} u_n = a + 1$.
- Khi $a \in [12; 13)$ thì $u_2 = u_1 - 1$ nên $\lim\limits_{n \to \infty} u_n = a - 1 = 11 + \{a\}$.
- Tương tự, khi $a \in [13; 14)$ thì $u_2 = u_1 - 1 \in [12; 13)$ và $u_3 = u_2 - 1$ nên $\lim\limits_{n \to \infty} u_n = u_3 = a - 2 = 11 + \{a\}$.

Ta chứng minh bằng quy nạp theo $m$: Nếu tồn tại $u_i \in [12 + m; 12 + m + 1)$ thì tồn tại $u_j \in [11, 12)$ với $j$ đủ lớn. Thật vậy, nếu $u_t \in [12 + k + 1, 12 + k + 2)$ thì $u_{t+1} = u_t + [\sqrt{u_t}] - \left[\dfrac{u_t}{3}\right] < u_t$. Suy ra $\lim\limits_{n \to \infty} u_n = 11 + \{a\}$.

**Kết luận:**
- Nếu $a \in (0; 1) \cup [3; 4) \cup [6; 12)$ thì $\lim\limits_{n \to \infty} u_n = a$.
- Nếu $a \in [1; 2) \cup [4; 5)$ thì $\lim\limits_{n \to \infty} u_n = a + 2$.
- Nếu $a \in [2; 3) \cup [5; 6)$ thì $\lim\limits_{n \to \infty} u_n = a + 1$.
- Nếu $a \ge 12$ thì $\lim\limits_{n \to \infty} u_n = 11 + \{a\}$.

*Nhận xét (Nguyễn Văn Mậu): Đông đảo học sinh trên toàn quốc có lời giải tốt.*

## Bài T8/293

*Chứng minh rằng $\displaystyle\sum_{k=1}^n \frac{(-1)^k}{1 + k^2} C_{2n}^{n+k} < 0$, trong đó $C_n^m$ là tổ hợp chập $m$ của $n$.*

**Lời giải.** *(của các bạn Vũ Khắc Kỷ, Nguyễn Đức Tâm, 9A7, THCS Trần Đăng Ninh, Nam Định; Trần Mạnh Tuấn, 9C, THCS Triệu Thị Trinh, Triệu Sơn, Thanh Hóa; và nhiều bạn THPT)*

Kí hiệu $a_k = \dfrac{C_{2n}^{n+k}}{1 + k^2}$, $k = 1, 2, \dots, n$. Chúng ta sẽ chứng minh $a_1 > a_2 > \dots > a_n$.

Với $k = 1, 2, \dots, n - 1$ ta có
$$\frac{C_{2n}^{n+k}}{C_{2n}^{n+k+1}} = \frac{(n + k + 1)!(n - k - 1)!}{(n + k)!(n - k)!} = \frac{n + k + 1}{n - k} > 1.$$
Như vậy $C_{2n}^{n+1} > C_{2n}^{n+2} > \dots > C_{2n}^{2n}$. Và rõ ràng $\dfrac{1}{1 + 1^2} > \dfrac{1}{1 + 2^2} > \dots > \dfrac{1}{1 + n^2}$. Do đó $a_1 > a_2 > \dots > a_n$.

Hệ quả:
$$\sum_{k=1}^n \frac{(-1)^k}{1 + k^2} C_{2n}^{n+k} = \begin{cases} (-a_1 + a_2) + (-a_3 + a_4) + \dots + (-a_{n-1} + a_n) & \text{nếu } n \text{ chẵn} \\ (-a_1 + a_2) + (-a_3 + a_4) + \dots + (-a_{n-2} + a_{n-1}) - a_n & \text{nếu } n \text{ lẻ} \end{cases} < 0 \quad (\text{đpcm}).$$

*Nhận xét (Nguyễn Minh Đức): Tòa soạn nhận được lời giải của $71$ bạn, trong đó có $3$ bạn THCS, có $70$ bạn đã giải bài toán theo cách trên.*

## Bài T9/293

*Cho tam giác $ABC$ với $BE, CF$ là các đường phân giác trong. Các tia $EF, FE$ cắt đường tròn ngoại tiếp tam giác theo thứ tự tại $M, N$. Chứng minh rằng*
$$\frac{1}{BM} + \frac{1}{CN} = \frac{1}{AM} + \frac{1}{AN} + \frac{1}{BN} + \frac{1}{CM}. \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-12-t9-293.svg' | relative_url }}" alt="Hình vẽ giải Bài T9/293">
</figure>

**Lời giải.** *(Nguyễn Nam Chấn, 10A1, T8 chuyên Vĩnh Phúc; Đinh Duy Hiển, 12T, THPT chuyên Hoàng Văn Thụ, Hòa Bình)*

Kí hiệu: $BC = a$, $CA = b$, $AB = c$.
- Áp dụng định lí Ptôlêmê vào hai tứ giác nội tiếp $AMBC$ và $ANCB$ ta có:
$$a \cdot AM + b \cdot BM = c \cdot CM \qquad (1)$$
$$a \cdot AN + c \cdot CN = b \cdot BN. \qquad (2)$$
Từ $(1)$ và $(2)$ ta được $a(AM + AN) = b(BN - BM) + c(CM - CN)$, hay là
$$AM + AN = \frac{b}{a}(BN - BM) + \frac{c}{a}(CM - CN). \qquad (3)$$
- Mặt khác, lại có $\triangle AMF \sim \triangle NBF\text{ (g.g)} \implies \dfrac{AM}{BN} = \dfrac{MF}{BF}$ $(4)$.
Cũng vậy $\triangle ANF \sim \triangle MBF \implies \dfrac{AN}{BM} = \dfrac{AF}{MF}$ $(5)$.
Từ $(4), (5)$ và tính chất đường phân giác có:
$$\frac{AM \cdot AN}{BM \cdot BN} = \frac{AF}{BF} = \frac{b}{a}. \qquad (6)$$
Chứng minh tương tự, ta được:
$$\frac{AM \cdot AN}{CM \cdot CN} = \frac{AE}{CE} = \frac{c}{a}. \qquad (7)$$
Từ $(3), (6)$ và $(7)$ ta thu được hệ thức $(*)$ cần tìm.

*Chú ý.* Chỉ từ $(2), (6)$ và $(7)$ ta có hệ thức:
$$\frac{1}{AM} + \frac{1}{CM} = \frac{1}{BM}. \qquad (8)$$
Hoàn toàn tương tự, từ $(1), (6)$ và $(7)$ ta được:
$$\frac{1}{AN} + \frac{1}{BN} = \frac{1}{CN}. \qquad (9)$$
Và từ $(8)$ và $(9)$ ta cũng được $(*)$.

*Nhận xét (Nguyễn Đăng Phất): Nếu chỉ xét một tia $[EF)$ hoặc $[FE)$ thì ta được hệ thức $(8)$ và $(9)$ rất đẹp. Bạn Trần Bắc (10A1, THPT chuyên Vĩnh Phúc) còn nhận xét thêm: nếu $\triangle ABC$ không cân ở $B$ và thay phân giác trong $BE$ bằng phân giác ngoài, thì trong $(*)$ số hạng $\dfrac{1}{CM}$ được thay bằng $-\dfrac{1}{CM}$.*

## Bài T10/293

*Cho tứ diện $ABCD$ với tam diện vuông đỉnh $A$. Xác định vị trí điểm $M$ để biểu thức sau là nhỏ nhất: $\sqrt{3}MA + MB + MC + MD$.*

**Lời giải.**

*Cách 1.* *(của bạn Hoàng Ngọc Minh, 11A1, THPT Hùng Vương, Phú Thọ)*
Vì các véctơ $\dfrac{\overrightarrow{AB}}{AB}, \dfrac{\overrightarrow{AC}}{AC}, \dfrac{\overrightarrow{AD}}{AD}$ có độ dài bằng $1$ và đôi một vuông góc với nhau nên:
$$\left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC} + \frac{\overrightarrow{AD}}{AD}\right)^2 = 1 + 1 + 1 = 3 \implies \left|\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC} + \frac{\overrightarrow{AD}}{AD}\right| = \sqrt{3}.$$
Từ đó, với mọi điểm $M$ ta có:
$$\begin{aligned}
\sqrt{3}MA + MB + MC + MD &= \left|\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC} + \frac{\overrightarrow{AD}}{AD}\right|\left|\overrightarrow{AM}\right| + \frac{MB \cdot AB}{AB} + \frac{MC \cdot AC}{AC} + \frac{MD \cdot AD}{AD} \\
&\ge \left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC} + \frac{\overrightarrow{AD}}{AD}\right)\overrightarrow{AM} + \frac{\overrightarrow{MB}\cdot\overrightarrow{AB}}{AB} + \frac{\overrightarrow{MC}\cdot\overrightarrow{AC}}{AC} + \frac{\overrightarrow{MD}\cdot\overrightarrow{AD}}{AD} \\
&= \frac{(\overrightarrow{AM} + \overrightarrow{MB})\overrightarrow{AB}}{AB} + \frac{(\overrightarrow{AM} + \overrightarrow{MC})\overrightarrow{AC}}{AC} + \frac{(\overrightarrow{AM} + \overrightarrow{MD})\overrightarrow{AD}}{AD} \\
&= \frac{\overrightarrow{AB}^2}{AB} + \frac{\overrightarrow{AC}^2}{AC} + \frac{\overrightarrow{AD}^2}{AD} = AB + AC + AD.
\end{aligned}$$
Đẳng thức xảy ra khi và chỉ khi $M$ trùng $A$. Vậy $(\sqrt{3}MA + MB + MC + MD)$ nhỏ nhất khi $M$ trùng $A$ và giá trị nhỏ nhất đó bằng $AB + AC + AD$.

*Cách 2.* *(của bạn Phan Thành Nam, 11T2, THPT Lương Văn Chánh, Phú Yên)*
Lấy $M$ bất kì. Gọi $B_1, C_1, D_1$ lần lượt là hình chiếu vuông góc của $M$ trên các đường thẳng $AB, AC, AD$. Ta có:
$$\sqrt{3}MA = \sqrt{3(AB_1^2 + AC_1^2 + AD_1^2)} \ge AB_1 + AC_1 + AD_1;$$
$$MB \ge B_1B; \quad MC \ge C_1C; \quad MD \ge D_1D.$$
Vậy $\sqrt{3}MA + MB + MC + MD \ge (AB_1 + B_1B) + (AC_1 + C_1C) + (AD_1 + D_1D) \ge AB + AC + AD$. Đẳng thức xảy ra khi và chỉ khi $M$ trùng $A$.

*Cách 3.* *(của bạn Lê Diệp Kiều Trang, 12T, THPT Lương Thế Vinh, Đồng Nai)*
Lập hệ tọa độ vuông góc $Axyz$ sao cho $A(0;0;0)$, $B(b;0;0)$, $C(0;c;0)$, $D(0;0;d)$ với $b = AB, c = AC, d = AD$. Với $M(x, y, z)$ bất kì ta có:
$$\sqrt{3}MA = \sqrt{3(x^2 + y^2 + z^2)} \ge |x + y + z| \quad (\text{BĐT Bunhiacôpxki}),$$
$$MB = \sqrt{(x - b)^2 + y^2 + z^2} \ge |b - x|, \quad MC \ge |c - y|, \quad MD \ge |d - z|.$$
Suy ra $\sqrt{3}MA + MB + MC + MD \ge |x + y + z| + |b - x| + |c - y| + |d - z| \ge |b + c + d| = b + c + d$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 0$ ($M \equiv A$).

*Nhận xét (Nguyễn Minh Hà): Bài toán này có $81$ bạn tham gia giải (chỉ có $1$ bạn giải sai) với ba hướng giải cơ bản nêu trên.*

## Bài L1/293

*Một vật $AB$ khối lượng $M$, đồng chất, tiết diện đều, có dạng một cung tròn chiều dài $L$, bán kính cung tròn là $R$, vật được treo vào điểm $O$ cố định nhờ $2$ sợi dây nhẹ $OA$ và $OB$ cùng chiều dài bằng $R$ (hình vẽ). Kích thích cho vật dao động nhỏ trong mặt phẳng thẳng đứng. Chứng minh vật dao động điều hòa. Tính chu kì dao động. Bỏ qua ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-12-l1-293.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/293">
</figure>

**Lời giải.** Đặt $\widehat{AOB} = 2\alpha = \dfrac{L}{R}$. Xét vật lệch khỏi vị trí cân bằng một góc $\varphi$ rất nhỏ. Kí hiệu $A'$ là điểm đối xứng với $A$ qua phương thẳng đứng $OM$, ta có $\widehat{A'OB} = 2\varphi$. Áp dụng phương trình chuyển động quay của vật quanh trục $O$ nằm ngang, ta có $I = MR^2$. Mômen trọng lực hai phần $MA$ và $MA'$ triệt tiêu nhau, nên chỉ còn mômen trọng lực của cung $A'B$ tác dụng lên vật:
$$\mathscr{M}_{A'B} = m_{A'B} g R \sin(\alpha - \varphi + \varphi) = \left(\frac{MR}{L} \cdot 2\varphi\right) g R \sin\alpha = \frac{2MgR^2 \sin\alpha}{L}\varphi.$$
Ta có phương trình (do mômen này có tác dụng kéo vật trở về vị trí cân bằng):
$$I\varphi'' = -\mathscr{M}_{A'B} \implies \varphi'' + \frac{2g\sin\alpha}{L}\varphi = 0,$$
chứng tỏ vật $AB$ dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{2g\sin\alpha}{L}}$, với chu kì
$$T = 2\pi\sqrt{\frac{L}{2g\sin\alpha}} = \pi\sqrt{\frac{2L}{g\sin\left(\dfrac{L}{2R}\right)}}.$$

*Chú ý rằng có thể giải bằng cách khác: xem vật như một con lắc vật lí, tìm vị trí khối tâm $G$ của con lắc và áp dụng lập luận như với con lắc vật lí.*

*Nhận xét (Mai Anh): Một số em tìm được đáp số nhưng lập luận thiếu chặt chẽ.*

## Bài L2/293

*Bốn điện trở có giá trị $1, 2, 3, 4\text{ (}\Omega\text{)}$ được mắc vào sơ đồ mạch điện (chưa rõ vị trí) như hình dưới. Biết $U = 10\text{ (V)}$. Ampe kế $A_2$ chỉ $2\text{ (A)}$. Xác định số chỉ Ampe kế $A_1$ biết số này là số nguyên. Bỏ qua điện trở các Ampe kế.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-12-l2-293.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/293">
</figure>

**Lời giải.** Kí hiệu các điện trở như trên hình vẽ. Giả sử dòng điện chạy qua $A_2$ có chiều từ $C \to D$. Chọn $V_B = 0 \implies V_A = 10\text{ V}$. Tại $C$ ta có $I_1 = I_2 + I_{A2}$, suy ra
$$\frac{10 - V_C}{R_1} = \frac{V_C}{R_2} + 2. \qquad (1)$$
Tương tự, tại $D$: $I_4 = I_3 + I_{A2}$, suy ra
$$\frac{V_C}{R_4} = \frac{10 - V_C}{R_3} + 2. \qquad (2)$$
Từ $(1)$ và $(2)$ rút ra:
$$R_1 R_2 R_3 + R_1 R_2 R_4 + R_1 R_3 R_4 + R_2 R_3 R_4 + 5(R_1 R_4 - R_2 R_3) = 0. \qquad (3)$$
Dễ dàng nhận thấy $X = R_1 R_2 R_3 + R_1 R_2 R_4 + R_1 R_3 R_4 + R_2 R_3 R_4 = 50$ không phụ thuộc vào cách chọn các giá trị điện trở. Do vậy từ $(3)$ suy ra:
$$50 + 5(R_1 R_4 - R_2 R_3) = 0 \implies R_2 R_3 = 10 + R_1 R_4 > 10 \implies R_2 R_3 = 12 \text{ và } R_1 R_4 = 2\,\Omega^2.$$
Bởi vì
$$R_{AB} = \frac{R_1 R_3}{R_1 + R_3} + \frac{R_2 R_4}{R_2 + R_4} = \frac{50}{(R_1 + R_3)(R_2 + R_4)}$$
nên để số chỉ ampe kế $A_1$ là số nguyên với $I_{A1} = \dfrac{U}{R_{AB}} = \dfrac{(R_1 + R_3)(R_2 + R_4)}{5}$ thì tích $(R_1 + R_3)(R_2 + R_4)$ phải chia hết cho $5$, nghĩa là phải có: hoặc $R_1 + R_3 = 5\,\Omega$, hoặc $R_2 + R_4 = 5\,\Omega$.

Suy ra $2$ cách mắc các điện trở: $R_1 = 1\,\Omega; R_4 = 2\,\Omega; R_2 = 3\,\Omega; R_3 = 4\,\Omega$ và $R_1 = 2\,\Omega; R_4 = 1\,\Omega; R_2 = 4\,\Omega; R_3 = 3\,\Omega$.

Dễ dàng thấy rằng nếu đồng thời đổi chỗ $R_1$ với $R_2$, $R_3$ với $R_4$ thì số chỉ ampe kế $A_2$ vẫn là $2\text{ (A)}$ nhưng dòng điện qua $A_2$ có chiều từ $D$ đến $C$. Như vậy có $4$ cách mắc các điện trở. Với $4$ cách mắc đó, ta đều có $R_{AB} = 2\,\Omega$ và số chỉ ampe kế $A_1$ đều là $I_{A1} = \dfrac{U}{R_{AB}} = 5\text{ (A)}$.

*Nhận xét (Mai Anh): Nhiều em ở Đà Nẵng, Đồng Tháp, Nam Định, Hải Phòng, Bắc Ninh, Hải Dương, Vĩnh Phúc, Nghệ An có lời giải đúng.*
