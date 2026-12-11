---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi môn Toán, lớp 9, tỉnh Nam Định, năm học 2024–2025"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-nam-dinh-2024-2025"
section: "Đề thi & Lời giải"
author: "Trần Xuân Đáng (5/7/136 Phan Đình Phùng, TP. Nam Định) giới thiệu"
issue: 576
month: 6
year: 2025
magazine_pages: "5–9"
lang: vi
permalink: /thtt/576/02-huong-dan-giai-de-thi-hsg-lop-9-nam-dinh-2024-2025/
---

**Câu 1.**
1) *Cho $a, b, c$ là các số thực thỏa mãn $a + b + c \ne 0$ và $a^3 + b^3 + c^3 = (a + b + c)^3$. Chứng minh rằng*
$$\left(\frac{a}{a+b+c}\right)^5 + \left(\frac{b}{a+b+c}\right)^5 + \left(\frac{c}{a+b+c}\right)^5 = 1.$$
2) *Cho $x > 0,\; y > 0$ và $xy + \sqrt{(x^2+3)(y^2+3)} = 3\sqrt{3}$. Tính giá trị của biểu thức*
$$P = x\sqrt{y^2+3} + y\sqrt{x^2+3}.$$

**Lời giải.**
1) Ta có:
$$\begin{aligned}
(a+b+c)^3 &= (a+b)^3 + c^3 + 3(a+b)c(a+b+c) \\
&= a^3 + b^3 + c^3 + 3ab(a+b) + 3(a+b)c(a+b+c) \\
&= a^3 + b^3 + c^3 + 3(a+b)\left[ab + c(a+b+c)\right] \\
&= a^3 + b^3 + c^3 + 3(a+b)(b+c)(c+a)
\end{aligned}$$
nên $a^3 + b^3 + c^3 = (a + b + c)^3$ tương đương với $3(a+b)(b+c)(c+a) = 0$.

- Xét trường hợp $a + b = 0$. Điều kiện $a + b + c \ne 0$ trở thành $c \ne 0$. Khi đó:
$$\left(\frac{a}{a+b+c}\right)^5 + \left(\frac{b}{a+b+c}\right)^5 + \left(\frac{c}{a+b+c}\right)^5 = \left(\frac{a}{0+c}\right)^5 + \left(\frac{-a}{0+c}\right)^5 + \left(\frac{c}{0+c}\right)^5 = \left(\frac{a}{c}\right)^5 - \left(\frac{a}{c}\right)^5 + 1 = 1.$$
- Các trường hợp $b + c = 0$ và $c + a = 0$ xét tương tự cũng thu được kết quả:
$$\left(\frac{a}{a+b+c}\right)^5 + \left(\frac{b}{a+b+c}\right)^5 + \left(\frac{c}{a+b+c}\right)^5 = 1.$$
Vậy với giả thiết cho ta luôn có đẳng thức $\left(\dfrac{a}{a+b+c}\right)^5 + \left(\dfrac{b}{a+b+c}\right)^5 + \left(\dfrac{c}{a+b+c}\right)^5 = 1$.

2) Từ giả thiết cho ta có:
$$\begin{aligned}
&\left(xy + \sqrt{(x^2+3)(y^2+3)}\right)^2 = (3\sqrt{3})^2 \\
&\iff x^2y^2 + (x^2+3)(y^2+3) + 2xy\sqrt{(x^2+3)(y^2+3)} = 27 \\
&\iff 2x^2y^2 + 3x^2 + 3y^2 + 2xy\sqrt{(x^2+3)(y^2+3)} = 18.
\end{aligned}$$
Lại có:
$$P^2 = x^2(y^2+3) + y^2(x^2+3) + 2xy\sqrt{(x^2+3)(y^2+3)} = 2x^2y^2 + 3x^2 + 3y^2 + 2xy\sqrt{(x^2+3)(y^2+3)}$$
nên có $P^2 = 18$. Vì $x > 0$ và $y > 0$ nên $P = x\sqrt{y^2+3} + y\sqrt{x^2+3} > 0$. Suy ra $P = \sqrt{18} = 3\sqrt{2}$.

**Câu 2.**
1) *Có ba xe ô tô xuất phát cùng thời điểm từ vị trí $A$, chạy cùng một tuyến đường đi qua vị trí $B$. Trong mỗi giờ, xe thứ nhất chạy nhanh hơn xe thứ hai $15\text{ km}$ và chạy nhanh hơn xe thứ ba $5\text{ km}$. Một người quan sát đứng tại $B$ thấy rằng: Xe thứ hai tới $B$ chậm hơn so với xe thứ nhất $28$ phút và chậm hơn so với xe thứ ba $20$ phút. Tìm tốc độ của mỗi xe ô tô theo đơn vị $\text{km/h}$ (xem như cả ba xe đều duy trì tốc độ trên suốt hành trình từ $A$ đến $B$).*

2) *Giải hệ phương trình*
$$\begin{cases}
\dfrac{x^2}{y} + \dfrac{y^2}{x} + \dfrac{1}{xy} = 3 \\[6pt]
2x(x + y^2 - 1) = 2y^2 + y - 1.
\end{cases}$$

**Lời giải.**
1) Gọi $x\text{ km/h}$ là tốc độ của xe thứ nhất, khi đó tốc độ của xe thứ hai là $x - 15\text{ km/h}$ và tốc độ của xe thứ ba là $x - 5\text{ km/h}$, trong đó $x > 15$.

Gọi $S\text{ km}$ là quãng đường từ $A$ đến $B$ theo tuyến đường đang xét ($S > 0$). Thời gian đi từ $A$ đến $B$ của xe thứ nhất là $\dfrac{S}{x}$ giờ, của xe thứ hai là $\dfrac{S}{x-15}$ giờ, của xe thứ ba là $\dfrac{S}{x-5}$ giờ.

Xe thứ hai đến $B$ chậm hơn so với xe thứ nhất $28$ phút tức là $\dfrac{7}{15}$ giờ nên:
$$\frac{S}{x-15} - \frac{S}{x} = \frac{7}{15} \quad (1).$$
Xe thứ hai đến $B$ chậm hơn so với xe thứ ba $20$ phút tức là $\dfrac{1}{3}$ giờ nên:
$$\frac{S}{x-15} - \frac{S}{x-5} = \frac{1}{3} \quad (2).$$
Do $S > 0$ nên từ $(1)$ và $(2)$ ta có:
$$\frac{1}{x-15} - \frac{1}{x} = \frac{7}{5}\left(\frac{1}{x-15} - \frac{1}{x-5}\right)$$
hay $\dfrac{15}{(x-15)x} = \dfrac{7}{5} \cdot \dfrac{10}{(x-15)(x-5)}$, hay $15(x-5) = 14x$, giải được $x = 75$ (thỏa mãn $x > 15$).

Vậy tốc độ của xe ô tô thứ nhất là $75\text{ km/h}$, tốc độ của xe thứ hai là $60\text{ km/h}$, tốc độ của xe thứ ba là $70\text{ km/h}$.

2) Xét hệ:
$$\begin{cases}
\dfrac{x^2}{y} + \dfrac{y^2}{x} + \dfrac{1}{xy} = 3 & (1) \\[6pt]
2x(x + y^2 - 1) = 2y^2 + y - 1 & (2).
\end{cases}$$
ĐKXĐ: $x \ne 0$ và $y \ne 0$. Phương trình $(1)$ được viết lại thành:
$$\begin{aligned}
x^3 + y^3 + 1 = 3xy &\iff (x+y)^3 + 1 - 3xy(x+y) - 3xy = 0 \\
&\iff (x+y+1)\left[(x+y)^2 - (x+y) + 1\right] - 3xy(x+y+1) = 0 \\
&\iff (x+y+1)(x^2 + y^2 - xy - x - y + 1) = 0.
\end{aligned}$$
- **TH1:** $x + y + 1 = 0$, khi đó $x = -y - 1$. Thay vào $(2)$ ta được:
$$2(-y-1)(-y-1+y^2-1) = 2y^2 + y - 1 \iff 2y^3 + 2y^2 - 5y - 5 = 0 \iff (y+1)(2y^2 - 5) = 0.$$
Tìm được $y = -1,\; y = \pm\dfrac{\sqrt{10}}{2}$.
  - Với $y = -1$ thì $x = -y - 1 = 0$, không thỏa mãn ĐKXĐ.
  - Với $y = \dfrac{\sqrt{10}}{2}$ thì $x = -y - 1 = -\dfrac{\sqrt{10}}{2} - 1$, thỏa mãn ĐKXĐ.
  - Với $y = -\dfrac{\sqrt{10}}{2}$ thì $x = -y - 1 = \dfrac{\sqrt{10}}{2} - 1$, thỏa mãn ĐKXĐ.
- **TH2:** $x^2 + y^2 - xy - x - y + 1 = 0$. Khi đó:
$$2x^2 + 2y^2 - 2xy - 2x - 2y + 2 = 0 \iff (x-y)^2 + (x-1)^2 + (y-1)^2 = 0 \implies x = y = 1.$$
Cặp số $(x; y) = (1; 1)$ thỏa mãn $(2)$ và ĐKXĐ của hệ đã cho.

Vậy hệ phương trình cho có đúng ba bộ nghiệm $(x; y)$ là:
$$(1; 1), \quad \left(-\frac{\sqrt{10}}{2}-1;\; \frac{\sqrt{10}}{2}\right), \quad \left(\frac{\sqrt{10}}{2}-1;\; -\frac{\sqrt{10}}{2}\right).$$

**Câu 3.**
1) *Chứng minh rằng với $n$ là số nguyên thì $(n^4 - 1^3)(n^4 - 2^3)(n^4 - 3^3)\cdots(n^4 - 2027^3)$ chia hết cho $2027$.*
2) *Tìm tất cả các cặp số tự nhiên $(x; y)$ thỏa mãn $x^2 - xy^2 - 2y + 2 = 0$.*

**Lời giải.**
1) Giả sử ngược lại, có số nguyên $n$ mà các số $n^4 - 1^3,\; n^4 - 2^3,\; \dots,\; n^4 - 2027^3$ đều không chia hết cho $2027$. Khi đó các số dư thu được khi chia mỗi số trong $n^4 - 1^3,\; n^4 - 2^3,\; \dots,\; n^4 - 2027^3$ cho $2027$ đều thuộc tập hợp $\{1; 2; \dots; 2026\}$. Có $2027$ số dư thuộc vào tập hợp có $2026$ phần tử nên phải có hai số dư nào đó trùng nhau, nghĩa là tồn tại hai số nguyên dương $a, b$ mà $1 \le a < b \le 2027$ và $n^4 - a^3 \equiv n^4 - b^3 \pmod{2027}$.

Ta có $n^4 - a^3 \equiv n^4 - b^3 \pmod{2027}$ tương đương với $a^3 \equiv b^3 \pmod{2027}$. Suy ra:
$$(a^3)^{675} \equiv (b^3)^{675} \pmod{2027} \quad \text{hay} \quad a^{2025} \equiv b^{2025} \pmod{2027}.$$
- **TH1:** Nếu $b = 2027$ thì dẫn đến $a^3 \equiv b^3 \equiv 0 \pmod{2027}$, kết hợp $2027$ là số nguyên tố suy ra $a \equiv 0 \pmod{2027}$. Điều này không xảy ra với $1 \le a < b = 2027$.
- **TH2:** $1 \le a < b < 2027$. Từ $2027$ là số nguyên tố suy ra $(a, 2027) = (b, 2027) = 1$, theo định lí Fermat có: $a^{2026} \equiv 1 \equiv b^{2026} \pmod{2027}$. Từ đó suy ra $b^{2026} \equiv a^{2026} \equiv ab^{2025} \pmod{2027}$, dẫn đến $b^{2025}(b - a) \vdots 2027$. Điều này không xảy ra với $0 < b - a,\; b < 2027$.

Vậy trong cả hai trường hợp đều có điều vô lí, do đó điều giả sử là sai, yêu cầu của bài toán được giải quyết.

2) Phương trình cho tương đương với:
$$4x^2 - 4xy^2 - 8y + 8 = 0 \iff (2x - y^2)^2 = y^4 + 8y - 8 \quad (3).$$
- Nếu $y = 0$ thì vế phải của $(3)$ nhận giá trị âm nên $(3)$ không xảy ra.
- Nếu $y = 1$ thì $(3)$ trở thành $(2x - 1)^2 = 1$, tìm được $x = 0$ hoặc $x = 1$.
- Với mọi $y > 1$, ta có:
  - $y^4 + 8y - 8 = y^4 + 8(y - 1) > y^4$;
  - $(y^2 + 1)^2 - (y^4 + 8y - 8) = 2y^2 - 8y + 9 = 2(y - 2)^2 + 1 > 0$
  nên thu được $(y^2)^2 < y^4 + 8y - 8 < (y^2 + 1)^2$, chứng tỏ $y^4 + 8y - 8$ không là số chính phương, do đó $(3)$ không xảy ra.

Vậy có đúng hai cặp số tự nhiên thỏa mãn là $(x; y) = (0; 1),\; (x; y) = (1; 1)$.

**Câu 4.**
1) *Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$, $AB = AC$ và $\widehat{BAC} > 90^\circ$. Gọi $H$ là trung điểm của cạnh $BC$ và $E$ là điểm chính giữa của cung lớn $BC$ trên đường tròn $(O)$. Xét điểm $M$ thay đổi trên cạnh $BC$ sao cho $BM > MC$, $D$ là giao điểm khác $A$ của đường thẳng $AM$ và đường tròn $(O)$, $N$ là giao điểm của đường thẳng $ED$ và đường thẳng $BC$.*
   - *a) Chứng minh rằng $MA \cdot MD = MB \cdot MC$ và $BN \cdot CM = BM \cdot CN$.*
   - *b) Gọi $J$ là giao điểm giữa đường thẳng $BE$ và đường tròn ngoại tiếp tam giác $MBD$ ($J \ne B$). Chứng minh rằng đường thẳng $MJ$ vuông góc với đường thẳng $BC$.*
   - *c) Cho biết $AB = \dfrac{R}{2}$. Khi biểu thức $f = 2AM + AD$ đạt giá trị nhỏ nhất, tính tỉ số $\dfrac{OM}{f}$.*

2) *Bạn Joe và gia đình đang nghỉ dưỡng ở một khu sinh thái rộng lớn. Tại đây có một vòng quay mà trên đó có các cabin để du khách có thể ngắm nhìn phong cảnh toàn khu vực từ trong cabin của vòng quay (tham khảo hình vẽ bên dưới). Vòng quay ngoài cùng có dạng đường tròn với chu vi bằng $350$ mét, tâm của vòng quay nằm ở độ cao $60$ mét so với mặt đất. Mỗi cabin đều có đỉnh được gắn cố định vào vòng quay ngoài cùng và có một cơ cấu hạn chế rung lắc. Joe lựa chọn trải nghiệm vòng quay này, khi Joe vào một cabin ở vị trí thấp nhất $A$ của vòng quay thì nó bắt đầu hành trình quay đều và duy trì ở tốc độ an toàn. Bộ phận điều khiển cho biết với tốc độ đang quay, vòng quay sẽ đi hết một vòng trong thời gian $45$ phút. Tính bán kính của vòng quay ngoài cùng và tính độ cao của đỉnh cabin $C$ mà Joe ngồi so với mặt đất tại thời điểm $20$ phút kể từ lúc Joe lên cabin theo đơn vị mét (kết quả tính làm tròn đến hàng phần chục).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/photo-02-vong-quay.webp' | relative_url }}" alt="Minh họa vòng quay và sơ đồ cabin C">
</figure>

**Lời giải.**
1) a) Ta có $\widehat{ABC} = \widehat{ADC}$ (hai góc nội tiếp cùng chắn cung $AC$) hay $\widehat{ABM} = \widehat{CDM}$. Tương tự cũng có $\widehat{BAM} = \widehat{DCM}$. Suy ra hai tam giác $ABM$ và $CDM$ đồng dạng (g.g). Suy ra $\dfrac{AM}{CM} = \dfrac{BM}{DM} \iff MA \cdot MD = MB \cdot MC$.

Ta có $\widehat{BDA} = \widehat{BCA}$ và $\widehat{CDA} = \widehat{CBA}$. Lại có $\triangle ABC$ cân tại $A$ nên $\widehat{BCA} = \widehat{CBA}$, từ đó suy ra $\widehat{BDA} = \widehat{CDA}$, dẫn đến $DA$ là phân giác của góc $\widehat{CDB}$.

Ta có $AB = AC,\; OB = OC$, $H$ là trung điểm của $BC$, $E$ là điểm chính giữa của cung lớn $BC$ nên suy ra $A, H, O, E$ thẳng hàng (cùng nằm trên đường trung trực của $BC$) và khi đó có $AE$ là đường kính của đường tròn $(O)$. Suy ra $\widehat{ADE} = 90^\circ$ hay $DA \perp EN$, dẫn đến $DN$ là phân giác ngoài tại đỉnh $D$ của $\triangle DBC$.

Theo tính chất đường phân giác có:
$$\frac{BM}{CM} = \frac{BD}{CD}; \qquad \frac{BN}{CN} = \frac{BD}{CD}.$$
Suy ra $\dfrac{BM}{CM} = \dfrac{BN}{CN}$ hay $BM \cdot CN = BN \cdot CM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-02-cau4-1.svg' | relative_url }}" alt="Hình vẽ Câu 4.1 đề thi HSG Toán lớp 9 tỉnh Nam Định 2024–2025">
</figure>

b) Ta có $\widehat{CBE} = \widehat{CAE}$ (hai góc nội tiếp cùng chắn cung $EC$ của $(O)$) hay $\widehat{MBJ} = \widehat{CAH}$. Tương tự: $\widehat{MJB} = \widehat{MDB} = \widehat{ADB} = \widehat{ACB} = \widehat{ACH}$.

Từ đó suy ra:
$$\widehat{MBJ} + \widehat{MJB} = \widehat{CAH} + \widehat{ACH} = 180^\circ - \widehat{AHC} = 90^\circ.$$
Vậy $\widehat{BMJ} = 180^\circ - (\widehat{MBJ} + \widehat{MJB}) = 90^\circ$, do đó $JM \perp BM$ hay $MJ \perp BC$.

*Cách khác:* Chỉ ra $\widehat{BEH} = \widehat{BJM}$, suy ra $JM \parallel EH$, suy ra $JM \perp BC$.

c) $\triangle AHM$ và $\triangle ADE$ có chung nhau góc ở đỉnh $A$ và có $\widehat{AHM} = 90^\circ = \widehat{ADE}$ nên chúng đồng dạng, suy ra $\dfrac{AH}{AD} = \dfrac{AM}{AE}$ hay $AM \cdot AD = AH \cdot AE$.

$\triangle ABE$ vuông tại $B$ và $BH$ là đường cao nên $AH \cdot AE = AB^2 = \dfrac{R^2}{4}$, suy ra:
$$AH = \frac{R^2}{4 \cdot 2R} = \frac{R}{8} \quad \text{và} \quad AM \cdot AD = \frac{R^2}{4}.$$
Theo bất đẳng thức Cauchy có:
$$f = 2AM + AD \ge 2\sqrt{2AM \cdot AD} = 2\sqrt{2 \cdot \frac{R^2}{4}} = R\sqrt{2} \quad (*).$$
Dấu bằng ở $(*)$ xảy ra khi và chỉ khi $2AM = AD = \dfrac{R\sqrt{2}}{2}$ hay $AM = \dfrac{R\sqrt{2}}{4}$.

Ta thấy $\dfrac{R}{8} = AH < \dfrac{R\sqrt{2}}{4} = AM < AC = \dfrac{R}{2}$ nên tồn tại điểm $M$ thuộc đoạn $HC$ để các yêu cầu của đề bài được thỏa mãn và dấu bằng của $(*)$ xảy ra (hoặc tính $HC, HM$ khi $AM = \dfrac{R\sqrt{2}}{4}$, thấy $HM < HC$ nên tồn tại $M$).

Khi $f$ đạt giá trị nhỏ nhất bằng $R\sqrt{2}$ thì $AD = 2AM$, suy ra $M$ là trung điểm của $AD$, dẫn đến $OM$ là đường trung tuyến của tam giác cân $OAD$ ($OA = OD$). Suy ra $OM \perp AD$ hay $OM \perp AM$. Suy ra:
$$OM = \sqrt{OA^2 - AM^2} = \sqrt{R^2 - \frac{R^2}{8}} = R\sqrt{\frac{7}{8}}.$$
Vậy $\dfrac{OM}{f} = \dfrac{R\sqrt{\dfrac{7}{8}}}{R\sqrt{2}} = \dfrac{\sqrt{7}}{4}$.

2) Bán kính của vòng quay ngoài cùng là:
$$R = \frac{C}{2\pi} = \frac{350}{2\pi} \approx 55{,}7\text{ (m)}.$$
Ban đầu đỉnh cabin tại $A$, sau $20$ phút đỉnh cabin đến vị trí $C$, tâm vòng quay là $O$, $B$ là hình chiếu vuông góc của $C$ trên đường thẳng $OM$ và $H$ là hình chiếu vuông góc của $C$ trên mặt đất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-02-cau4-2.svg' | relative_url }}" alt="Sơ đồ tính độ cao đỉnh cabin C sau 20 phút">
</figure>

Đu quay thực hiện một vòng mất $45$ phút, do đó trong thời gian $20$ phút thì cabin sẽ quét một góc là $\dfrac{360^\circ}{45} \cdot 20 = 160^\circ$. Do $90^\circ < 160^\circ < 180^\circ$ nên $\widehat{BOC} = 180^\circ - \widehat{AOC} = 20^\circ$.

$\triangle OCB$ vuông tại $B$ có:
$$OB = OC \cdot \cos\widehat{COB} = R \cdot \cos 20^\circ = \frac{350}{2\pi} \cdot \cos 20^\circ.$$
Độ cao của đỉnh cabin tại $C$ là:
$$CH = OM + OB = 60 + \frac{350}{2\pi}\cos 20^\circ \approx 112{,}3\text{ (m)}.$$

**Câu 5.**
1) *Xét $100$ số thực tùy ý có tổng bằng $0$ và có tổng các bình phương của chúng bằng $1$. Gọi $T$ là tích của số lớn nhất và số bé nhất trong $100$ số đó. Tìm giá trị lớn nhất của $T$.*

2) *Cho bảng vuông kích thước $2025 \times 2025$ gồm $2025$ dòng, $2025$ cột, bảng được phân đều thành $2025^2$ ô vuông con. Xét việc điền tất cả các số nguyên dương $1, 2, 3, \dots, 2025^2$ lên bảng theo ba điều kiện:*
   - *Mỗi ô vuông con điền đúng một số, hai ô vuông con khác nhau điền hai số khác nhau.*
   - *Hai số bất kì có hiệu bằng $1$ thì được điền vào hai ô vuông con có chung cạnh.*
   - *Hai số bất kì có hiệu chia hết cho $2025$ thì được điền ở hai ô vuông con không cùng hàng và cũng không cùng cột.*

   *Chứng minh rằng không thể điền được số lên bảng thỏa mãn tất cả các điều kiện trên.*

**Lời giải.**
1) Xét $100$ số thực là $x_1, x_2, \dots, x_{100}$, trong dãy này có $a$ là giá trị lớn nhất và $b$ là giá trị nhỏ nhất và có:
$$x_1 + x_2 + \dots + x_{100} = 0, \qquad x_1^2 + x_2^2 + \dots + x_{100}^2 = 1,$$
$b \le x_i \le a$ với mọi $i = 1, 2, \dots, 100$. Với mỗi $i$ có:
$$(x_i - a)(x_i - b) \le 0 \quad \text{hay} \quad x_i^2 + ab \le (a + b)x_i.$$
Cộng theo vế $100$ BĐT trên ứng với các giá trị của $i$ ta thu được:
$$x_1^2 + x_2^2 + \dots + x_{100}^2 + 100ab \le (a + b)(x_1 + x_2 + \dots + x_{100})$$
hay $1 + 100ab \le 0$, do đó có $T = ab \le -\dfrac{1}{100}$.

Dấu bằng của BĐT trên xảy ra, chẳng hạn khi ta chọn $50$ số có giá trị bằng $-\dfrac{1}{10}$ và $50$ số có giá trị bằng $\dfrac{1}{10}$. Vậy $\max T = -\dfrac{1}{100}$.

2) Giả sử điền được số vào bảng thỏa mãn cả ba điều kiện đã nêu. Đặt $n = 2025$. Quy ước đánh số thứ tự các hàng là $1, 2, \dots, n$ từ trên xuống dưới, đánh số thứ tự các cột là $1, 2, \dots, n$ từ trái qua phải. Với mỗi ô vuông con nằm ở hàng $i$ và cột $j$, ta đặt tương ứng nó với trọng số $a_{ij} = i + j$.

Xét tập hợp $A$ gồm $n$ ô con điền các số $1,\; 1+n,\; 1+2n,\; \dots,\; 1+(n-1)n$. Hiệu của hai số bất kì trong dãy này đều chia hết cho $n$ nên $A$ gồm $n$ ô đôi một khác hàng và khác cột. Vậy tổng của tất cả các trọng số xét trên tập $A$ là $T_A = 2(1 + 2 + \dots + n)$.

Xét tập hợp $B$ gồm $n$ ô con điền các số $2,\; 2+n,\; 2+2n,\; \dots,\; 2+(n-1)n$. Ta cũng có tổng của tất cả các trọng số xét trên tập $B$ là $T_B = 2(1 + 2 + \dots + n)$. Suy ra $T_B - T_A = 0$.

Mặt khác ta có sự tương ứng mỗi ô con trong $A$ với một ô con trong $B$ chung cạnh (vì có $n$ cặp số liên tiếp là $(1; 2),\; (1+n; 2+n),\; \dots,\; (1+(n-1)n; 2+(n-1)n)$), khi đó với một ô có trọng số là $a_{ij}$ ở trong $A$ thì ô tương ứng của nó trong $B$ có trọng số là $a_{ij} \pm 1$. Vậy hiệu $T_B - T_A$ biểu diễn được thành tổng của $n$ số mà mỗi số có giá trị là $1$ hoặc $-1$. Điều này có nghĩa là giá trị $0$ được viết thành tổng của $n$ ($n = 2025$ lẻ) số lẻ, điều này không thể xảy ra. Vậy điều giả sử là sai, không thể điền số được theo các yêu cầu đã cho.
