---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 392)"
slug: "12-giai-bai-ky-truoc-392"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 396
month: "06"
year: 2010
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/396/12-giai-bai-ky-truoc-392/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/392

*Có tồn tại hay không các số nguyên $x, y$ sao cho $x^3 - y^3 = 10 \times 10 \times 2010$?*

**Lời giải.** Ta thấy $2010$ chia hết cho $3$ nên $x^3 - y^3 = 10 \times 10 \times 2010$ phải chia hết cho $3$.

Đặt $x = 3k + r$ với $k \in \mathbb{Z}$; $r$ bằng $0, 1, 2$ thì $x^3 = (3k + r)^3 = 9m + r^3$ với $m \in \mathbb{Z}$.

Đặt $y = 3h + s$ với $h \in \mathbb{Z}$; $s$ bằng $0, 1, 2$ thì $y^3 = (3h + s)^3 = 9n + s^3$ với $n \in \mathbb{Z}$.

Từ đó, nếu $x^3 - y^3 = 9(m - n) + r^3 - s^3$ chia hết cho $3$ thì $r^3 - s^3$ phải chia hết cho $3$, điều này xảy ra chỉ khi $r = s$; lúc đó $x^3 - y^3 = 9(m - n)$ chia hết cho $9$ trong khi $10 \times 10 \times 2010$ không chia hết cho $9$. Vậy không tồn tại các số nguyên $x, y$ thỏa mãn đề bài. $\blacksquare$

*Nhận xét.* 1) Một số bạn dựa vào hằng đẳng thức $x^3 - y^3 = (x - y)^3 + 3xy(x - y)$ để xét việc chia hết cho $3$ và chia hết cho $9$ cũng dẫn đến kết quả.  
2) Các bạn có lời giải tốt đến từ Vĩnh Phúc (*Phan Văn Nhiệm, Cao Vũ Trường Sơn, ...*) và Quảng Ngãi (*Nguyễn Thị Kiều Duyên, Tống Thành Nguyên*).  
*VIỆT HẢI*

### Bài T2/392

*Cho số tự nhiên $n$ lớn hơn $1$. Chứng minh rằng*
$$\frac{1 + n}{1 + n^{n+1}} > \left(\frac{1 + n^n}{1 + n^{n+1}}\right)^n.$$

**Lời giải.**
- *Nhận xét.* Với $n, k \in \mathbb{N}^*$, $n > 1$, ta luôn có
$$\frac{1 + n^k}{1 + n^{k+1}} > \frac{1 + n^{k+1}}{1 + n^{k+2}} \quad (1)$$
Thật vậy:
$$(1) \Leftrightarrow (1 + n^k)(1 + n^{k+2}) > (1 + n^{k+1})(1 + n^{k+1}) \Leftrightarrow n^{k+2} + n^k - 2n^{k+1} > 0 \Leftrightarrow (n - 1)(n^{k+1} - n^k) > 0 \quad (2)$$
Vì $n, k \in \mathbb{N}^*$, $n > 1$ nên BĐT $(2)$ đúng, vậy BĐT $(1)$ đúng.

- Thay $k$ lần lượt bằng $1, 2, \ldots, n - 1$ vào $(1)$, ta được
$$\frac{1 + n}{1 + n^2} > \frac{1 + n^2}{1 + n^3} > \frac{1 + n^3}{1 + n^4} > \cdots > \frac{1 + n^n}{1 + n^{n+1}}.$$
Suy ra
$$\frac{1 + n}{1 + n^2}\cdot\frac{1 + n^2}{1 + n^3}\cdot\frac{1 + n^3}{1 + n^4}\cdots\frac{1 + n^n}{1 + n^{n+1}} > \left(\frac{1 + n^n}{1 + n^{n+1}}\right)^n \quad \text{hay} \quad \frac{1 + n}{1 + n^{n+1}} > \left(\frac{1 + n^n}{1 + n^{n+1}}\right)^n. \quad \blacksquare$$

*Nhận xét.* Các bạn có lời giải tốt đến từ Quảng Ngãi (*Phạm Đình Thuyên, Nguyễn Thị Kiều Duyên*).  
*TRẦN HỮU NAM*

### Bài T3/392

*Cho $a, b, c, x, y, z$ là các số dương thỏa mãn điều kiện*
$$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2010 \\ ax^3 = by^3 = cz^3. \end{cases}$$
*Chứng minh rằng $x + y + z \ge \dfrac{3}{670}$.*

**Lời giải.**
- Trước tiên ta chứng minh kết quả sau: Với $x, y, z$ là các số dương thì ta luôn có
$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{9}{x + y + z} \quad (*)$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z$.

Thật vậy:
$$\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)(x + y + z) = \left(\frac{y}{x} + \frac{x}{y}\right) + \left(\frac{x}{z} + \frac{z}{x}\right) + \left(\frac{y}{z} + \frac{z}{y}\right) + 3.$$
Áp dụng BĐT Cauchy cho hai số dương ta có $\dfrac{x}{y} + \dfrac{y}{x} \ge 2\sqrt{\dfrac{x}{y}\cdot\dfrac{y}{x}} = 2$. Đẳng thức xảy ra khi và chỉ khi $x = y$. Tương tự có $\dfrac{x}{z} + \dfrac{z}{x} \ge 2$; $\dfrac{y}{z} + \dfrac{z}{y} \ge 2$. Do đó $\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)(x + y + z) \ge 9 \Leftrightarrow \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge \dfrac{9}{x + y + z}$ (đpcm).

- Áp dụng BĐT $(*)$ và giả thiết $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2010$ ta có $2010 \ge \dfrac{9}{x + y + z} \Rightarrow x + y + z \ge \dfrac{9}{2010} = \dfrac{3}{670}$.

Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} x = y = z \\ \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2010 \\ ax^3 = by^3 = cz^3 \end{cases} \Leftrightarrow \begin{cases} x = y = z = \dfrac{1}{670} \\ a = b = c. \end{cases} \quad \blacksquare$$

*Nhận xét.* 1) Mấu chốt của bài toán này là chứng minh được BĐT $(*)$. Đa số các bạn chứng minh BĐT $(*)$ bằng cách sử dụng BĐT Cauchy cho ba số dương (điều này vượt quá kiến thức cấp THCS). Một số bạn đưa ra nhận xét là giả thiết thứ hai $ax^3 = by^3 = cz^3$ cho là thừa, đồng thời chỉ ra đẳng thức xảy ra khi $x = y = z = \dfrac{1}{670}$ là chưa đúng; với giả thiết đã cho thì đẳng thức xảy ra khi $a = b = c$ và $x = y = z = \dfrac{1}{670}$. Các bạn đã nêu bài toán tổng quát: Cho $a_1, \ldots, a_k, x_1, \ldots, x_k > 0$ thỏa mãn $\sum_{i=1}^k \frac{1}{x_i} = n$ và $a_1x_1^m = \cdots = a_kx_k^m$ ($n, m \in \mathbb{N}^*$), chứng minh $x_1 + \cdots + x_k \ge \dfrac{k^2}{n}$.  
2) Các bạn có lời giải tốt đến từ Phú Thọ, Hải Phòng, Nghệ An, Quảng Ngãi.  
*PHẠM THỊ BẠCH NGỌC*

### Bài T4/392

*Cho tam giác $ABC$ có độ dài ba cạnh thỏa mãn hệ thức $BC^2 + AB\cdot AC - AB^2 = 0$. Tính tổng $\widehat{A} + \dfrac{2}{3}\widehat{B}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/12-t4-392.svg' | relative_url }}" alt="Hình vẽ Bài T4/392">
  <figcaption>Hình vẽ Bài T4/392</figcaption>
</figure>

Từ điều kiện bài toán $a^2 + bc - c^2 = 0$ suy ra $a^2 = c(c - b) > 0 \Rightarrow \dfrac{a}{c} = \dfrac{c - b}{a}$, đồng thời có $c > b$.

Trên cạnh đáy $AB$ lấy điểm $D$ sao cho $AD = b$, khi đó $BD = c - b$. Ta có $\triangle ABC \sim \triangle CBD$ (c.g.c), suy ra $\widehat{ACB} = \widehat{CDB} \quad (1)$.

Mặt khác, $\widehat{CDB} = \widehat{A} + \widehat{ACD} \quad (2)$, và $\widehat{ACD} = \dfrac{180^\circ - \widehat{A}}{2} \quad (3)$.

Từ $(1), (2), (3)$ suy ra
$$\widehat{ACB} = \widehat{A} + \frac{180^\circ - \widehat{A}}{2} = \frac{\widehat{A} + 180^\circ}{2} \Rightarrow 2\widehat{C} = \widehat{A} + 180^\circ \Rightarrow 2\left(180^\circ - (\widehat{A} + \widehat{B})\right) = \widehat{A} + 180^\circ$$
$$\Rightarrow 3\widehat{A} + 2\widehat{B} = 180^\circ \Rightarrow \widehat{A} + \frac{2}{3}\widehat{B} = \frac{180^\circ}{3} = 60^\circ.$$
Vậy $\widehat{A} + \dfrac{2}{3}\widehat{B} = 60^\circ$. $\blacksquare$

*Nhận xét.* 1) Tất cả các bạn tham gia gửi bài đều tìm ra kết quả đúng. Một số bạn quên không nêu điều kiện $c > b$ khi lấy điểm $D$ trên $AB$ sao cho $AD = AC = b$.  
2) Nhiều bạn ở Vĩnh Phúc, Bắc Ninh, Hà Nội, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định, TP. Hồ Chí Minh có lời giải tốt.  
*NGUYỄN XUÂN BÌNH*

### Bài T5/392

*Trên đường tròn tâm $O$ bán kính $R$ vẽ hai đường kính $AE$ và $BF$ vuông góc với nhau. Trên cung nhỏ $EF$ lấy điểm $C$. Dây cung $AC$ cắt đường kính $BF$ tại điểm $P$, còn dây cung $BC$ cắt đường kính $AE$ tại điểm $Q$. Tính diện tích tứ giác $APQB$ theo $R$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/12-t5-392.svg' | relative_url }}" alt="Hình vẽ Bài T5/392">
  <figcaption>Hình vẽ Bài T5/392</figcaption>
</figure>

Vì tứ giác $APQB$ có $AQ \perp BP$ nên $S_{APQB} = \dfrac{1}{2}AQ\cdot BP$.

Xét hai tam giác $ABQ$ và $BPA$. Ta có $\widehat{BAQ} = \widehat{ABP} = 45^\circ$, $\widehat{AQB} = \widehat{BAP}$ *(cùng phụ hoặc bằng nửa tổng cung $\overset{\frown}{AB}+\overset{\frown}{CE}$? Chính xác: $\widehat{AQB} = \frac{1}{2}(\text{sđ}\overset{\frown}{AB} + \text{sđ}\overset{\frown}{EC}) = \frac{1}{2}(\text{sđ}\overset{\frown}{BF} - \text{sđ}\overset{\frown}{CF} \dots)$, dễ thấy $\widehat{BAP} = \widehat{BAC} = \frac{1}{2}\text{sđ}\overset{\frown}{BC} = \frac{1}{2}(90^\circ + \text{sđ}\overset{\frown}{EC}) = \widehat{AQB}$)*.

Do đó $\triangle ABQ \sim \triangle BPA$ (g.g), suy ra $\dfrac{AQ}{AB} = \dfrac{AB}{BP} \Rightarrow AQ\cdot BP = AB^2 = 2R^2$. Vậy $S_{APQB} = R^2$. $\blacksquare$

*Nhận xét.* Hầu hết các bạn gửi bài đều cho lời giải đúng. Ngoài cách giải trên, các bạn còn đưa ra những cách giải khác như: sử dụng tính chất tam giác đồng dạng để chứng minh $S_{BPQ} = S_{APF}$; lấy giao điểm $H$ của $FE$ và $AC$ rồi chứng minh $HQ \parallel BF$, từ đó $S_{APQB} = S_{ABH} = \dfrac{1}{2}S_{ABEF}$; đặt $OP = x, OQ = y$... Tuy nhiên, cách giải trên là ngắn gọn nhất. Nhiều bạn ở Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, Quảng Ngãi có lời giải tốt.  
*PHAN THỊ MINH NGUYỆT*

### Bài T6/392

*Giải hệ*
$$\begin{cases} \sqrt{y^2 - 8x + 9} - \sqrt[3]{xy + 12 - 6x} \le 1 & (1) \\ \sqrt{2(x - y)^2 + 10x - 6y + 12} - \sqrt{y} = \sqrt{x + 2} & (2) \end{cases}$$

**Lời giải.** ĐK $y \ge 0$, $x \ge -2$, $y^2 - 8x + 9 \ge 0$. Khi đó $2(x - y)^2 + 10x - 6y + 12 = 2(x - y + 2)^2 + 2(x + y + 2) \ge 0$.

PT(2) tương đương với
$$2(x - y + 2)^2 + 2(x + y + 2) = x + y + 2 + 2\sqrt{y(x + 2)}$$
$$\Leftrightarrow 2(x - y + 2)^2 + \left(\sqrt{y} - \sqrt{x + 2}\right)^2 = 0 \Leftrightarrow x - y + 2 = 0 \text{ và } \sqrt{y} - \sqrt{x + 2} = 0 \Leftrightarrow y = x + 2.$$

Thay vào BPT(1):
$$\sqrt{y^2 - 8y + 25} \le 1 + \sqrt[3]{y^2 - 8y + 24} \quad (3)$$
Đặt $\sqrt[3]{y^2 - 8y + 24} = t$ ($t \ge 2$). Khi đó BPT(3) trở thành
$$\sqrt{t^3 + 1} \le 1 + t \Leftrightarrow t^3 + 1 \le (1 + t)^2 \Leftrightarrow t(t + 1)(t - 2) \le 0 \quad (4)$$
Kết hợp $(4)$ với điều kiện $t \ge 2$ suy ra $t = 2$. Vậy $t^3 = y^2 - 8y + 24 = 8 \Leftrightarrow y = 4$. Do đó $x = 2$. Thử lại, ta thấy hệ đã cho có một nghiệm $(x; y) = (2; 4)$. $\blacksquare$

*Nhận xét.* 1) Có khá nhiều bạn tham gia giải bài toán và hầu hết cho lời giải đúng. Nhiều bạn sử dụng BĐT Bunyakovsky để đánh giá PT thứ hai của hệ đã cho cũng suy ra $y = x + 2$.  
2) Các bạn có lời giải tốt hơn cả đến từ Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh, Thanh Hóa, Thái Bình, Nam Định, Hà Nam, Hà Nội, Hải Dương, Yên Bái.  
*NGUYỄN THANH HỒNG*

### Bài T7/392

*Cho tứ giác $ABCD$ ngoại tiếp đường tròn tâm $I$ và nội tiếp đường tròn tâm $O$. Gọi $E$ là giao điểm của hai đường chéo $AC$ và $BD$. Chứng minh rằng ba điểm $E, I, O$ thẳng hàng.*

**Lời giải.** *(Theo bạn Trần Trọng Huy, 11 Toán, THPT chuyên Lê Hồng Phong, Nam Định).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/12-t7-392.svg' | relative_url }}" alt="Hình vẽ Bài T7/392 — Tứ giác lưỡng tâm ABCD">
  <figcaption>Hình vẽ Bài T7/392</figcaption>
</figure>

- Nếu tứ giác $ABCD$ có một cặp cạnh đối song song với nhau, chẳng hạn $AB \parallel CD$ thì ta thấy ba điểm $E, O, I$ đều thuộc đường trung trực của $AB$ và $CD$.
- Giả sử tứ giác $ABCD$ không có cặp cạnh đối nào song song với nhau. Gọi $K$ là giao điểm của $AD$ và $BC$, $H$ là giao điểm của $AB$ và $CD$, còn $M, N, P, Q$ theo thứ tự là các tiếp điểm của đường tròn $(I)$ với các cạnh $AB, BC, CD, DA$. Trước tiên ta sẽ chứng minh $MP, NQ, AC, BD$ đồng quy tại điểm $E$. Thật vậy, kí hiệu $E' = MP \cap AC$; $E'' = NQ \cap AC$. Kẻ $AG \parallel CD$, $AJ \parallel BC$ ($G \in MP$; $J \in NQ$). Sử dụng định lí Thales, ta có
$$\frac{E'A}{E'C} = \frac{AG}{PC} = \frac{AM}{PC} = \frac{AQ}{NC} = \frac{AJ}{NC} = \frac{E''A}{E''C}$$
suy ra $E' \equiv E''$. Tương tự, sẽ chứng minh được rằng $MP, NQ, AC, BD$ đồng quy (tại $E$).

Tiếp theo, xét cực – đối cực đối với đường tròn $(I)$. Ta thấy $QN$ là đường đối cực của điểm $K$, nó đi qua $E$, nên đường đối cực của $E$ đi qua $K$. Tương tự, đường đối cực của $E$ đi qua $H$. Từ đó $HK$ là đường đối cực của $E$ đối với đường tròn $(I)$, dẫn đến $IE \perp HK \quad (1)$.

Mặt khác, $HK$ là đường đối cực của điểm $E$ đối với đường tròn $(O)$ nên $OE \perp HK \quad (2)$.

Từ $(1)$ và $(2)$ suy ra ba điểm $E, I, O$ thẳng hàng (đpcm). $\blacksquare$

*Nhận xét.* 1) Nhiều lời giải gửi về Tòa soạn đều chứng minh kết quả $(2)$ bằng cách sử dụng *định lí Brokard* (Cho tứ giác $ABCD$ nội tiếp $(O)$, $H = AB \cap CD$, $K = AD \cap BC$, $E = AC \cap BD$ thì $O$ là trực tâm $\triangle HKE$).  
2) Để chứng minh $MP, NQ, AC, BD$ đồng quy tại $E$, một số bạn đã sử dụng định lí Brianchon nhưng không chứng minh lại.  
3) Ngoài cách giải trên, ta có thể xét phép nghịch đảo cực $I$, phương tích $k = r^2$ kết hợp với nhận xét về tứ giác nội tiếp có hai đường chéo vuông góc.  
4) Những bạn có lời giải gọn hơn cả đến từ Hà Nội, Hải Phòng, Vĩnh Phúc, Quảng Ninh, Nghệ An, Quảng Nam, Đà Nẵng, Khánh Hòa.  
*HỒ QUANG VINH*

### Bài T8/392

*Cho dãy số $(x_n)$ được xác định như sau: $x_1 = 5$, $x_{n+1} = x_n^2 - 2$ với mọi $n \ge 1$. Tìm:*
1) $\displaystyle\lim_{n\to+\infty}\frac{x_{n+1}}{x_1x_2\ldots x_n}$; &qquad 2) $\displaystyle\lim_{n\to+\infty}\left(\frac{1}{x_1} + \frac{1}{x_1x_2} + \cdots + \frac{1}{x_1x_2\ldots x_n}\right)$.

**Lời giải.**

1) Chọn $a$ là nghiệm lớn của phương trình bậc hai $x^2 - 5x + 1 = 0 \Rightarrow a = \dfrac{5 + \sqrt{21}}{2} > 1$. Ta có $a^2 - 5a + 1 = 0 \Rightarrow x_1 = a + \dfrac{1}{a} = 5$; khi đó $x_2 = x_1^2 - 2 = \left(a + \dfrac{1}{a}\right)^2 - 2 = a^2 + \dfrac{1}{a^2}$.

Giả sử $x_k = a^{2^{k-1}} + \dfrac{1}{a^{2^{k-1}}}$ thế thì $x_{k+1} = x_k^2 - 2 = a^{2^k} + \dfrac{1}{a^{2^k}}$. Theo nguyên lí quy nạp, ta được $x_n = a^{2^{n-1}} + \dfrac{1}{a^{2^{n-1}}}$ với mọi $n$ nguyên dương.

Lưu ý rằng $\left(a^{2^k} - \dfrac{1}{a^{2^k}}\right)\left(a^{2^k} + \dfrac{1}{a^{2^k}}\right) = a^{2^{k+1}} - \dfrac{1}{a^{2^{k+1}}}$, ta có
$$\frac{x_{n+1}}{x_1x_2\ldots x_n} = \frac{\left(a - \dfrac{1}{a}\right)x_{n+1}}{\left(a - \dfrac{1}{a}\right)x_1x_2\ldots x_n} = \frac{\left(a - \dfrac{1}{a}\right)\left(a^{2^n} + \dfrac{1}{a^{2^n}}\right)}{a^{2^n} - \dfrac{1}{a^{2^n}}} = \frac{1 + \dfrac{1}{a^{2^{n+1}}}}{1 - \dfrac{1}{a^{2^{n+1}}}}\cdot\left(a - \frac{1}{a}\right).$$
Do đó $\displaystyle\lim_{n\to+\infty}\frac{x_{n+1}}{x_1x_2\ldots x_n} = a - \frac{1}{a} = \sqrt{21}$.

2) Với $k \in \mathbb{N}^*$, ta có
$$\frac{1}{x_1x_2\ldots x_k} = \frac{x_k^2 - x_{k+1}}{2x_1x_2\ldots x_k} = \frac{1}{2}\left(\frac{x_k}{x_1x_2\ldots x_{k-1}} - \frac{x_{k+1}}{x_1x_2\ldots x_k}\right).$$
Thay $k$ lần lượt bằng $1; 2; \ldots; n$ và rút gọn, ta được
$$\frac{1}{x_1} + \frac{1}{x_1x_2} + \cdots + \frac{1}{x_1x_2\ldots x_n} = \frac{1}{2}\left(x_1 - \frac{x_{n+1}}{x_1x_2\ldots x_n}\right).$$
Do đó $\displaystyle\lim_{n\to+\infty}\left(\frac{1}{x_1} + \frac{1}{x_1x_2} + \cdots + \frac{1}{x_1x_2\ldots x_n}\right) = \frac{5}{2} - \frac{1}{2}\lim_{n\to+\infty}\frac{x_{n+1}}{x_1x_2\ldots x_n} = \frac{5 - \sqrt{21}}{2}$. $\blacksquare$

*Nhận xét.* 1) Có thể giải phần 1) theo các bước: chứng minh dãy $(x_n)$ tăng và $\lim x_n = +\infty$; $\left(\dfrac{x_{n+1}}{x_1x_2\ldots x_n}\right)^2 = 21 + \dfrac{4}{(x_1x_2\ldots x_n)^2} \Rightarrow \lim\left(\dfrac{x_{n+1}}{x_1x_2\ldots x_n}\right)^2 = 21$.  
2) Các bạn có lời giải tốt đến từ Hải Dương, Bắc Ninh, Vĩnh Phúc, Thanh Hóa, Quảng Ngãi, Phú Yên, Bình Định, Bến Tre.  
*NGUYỄN ANH DŨNG*

### Bài T9/392

*Chứng minh rằng phương trình $P(x) = 2^x$, trong đó $P(x)$ là đa thức bậc $n$ có không quá $n + 1$ nghiệm.*

**Lời giải.** Ta chứng minh khẳng định trên bằng quy nạp theo $n = 0, 1, 2, \ldots$
- Với $n = 0$, tức là $P(x)$ đồng nhất bằng $a$, PT $2^x = a$ có duy nhất một nghiệm nếu $a > 0$ ($x = \log_2 a$), không có nghiệm nếu $a \le 0$.
- Giả sử khẳng định đã đúng với $n = k$, $k \in \mathbb{N}$. Ta chứng minh khẳng định cũng đúng với $n = k + 1$. Thật vậy, nếu $P(x)$ là đa thức bậc $(k + 1)$, đặt $f(x) = P(x) - 2^x$, theo Định lí Rolle giữa hai nghiệm bất kì của PT $f(x) = 0$ có ít nhất một nghiệm của PT $f'(x) = 0$. Chú ý $f'(x) = P'(x) - 2^x\cdot\ln 2 = 0 \Leftrightarrow Q(x) = 2^x$, trong đó $Q(x) = \dfrac{P'(x)}{\ln 2}$ là đa thức bậc $k$. Theo giả thiết quy nạp PT $Q(x) = 2^x$ có không quá $(k + 1)$ nghiệm. Do đó ta suy ra PT $f(x) = 0$ có không quá $(k + 2)$ nghiệm. Khẳng định của bài toán đã được chứng minh. $\blacksquare$

*Nhận xét.* Bài toán trên là bài toán dạng cơ bản và quen thuộc. Các bạn có lời giải tốt đến từ Thái Nguyên, Hà Nam, Hà Nội, Nghệ An, Đà Nẵng, Phú Yên, Bình Định, Cần Thơ, Cà Mau, Bến Tre.  
*NGUYỄN MINH ĐỨC*

### Bài T10/392

*Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(2010x - f(y)) = f(2009x) - f(y) + x, \quad \forall x, y \in \mathbb{R} \quad (1)$$

**Lời giải.** *(Theo đa số các bạn).*

Thay $(x; y) = (0; 0)$ vào $(1)$, ta được $f(-f(0)) = 0$. Tiếp tục thay $(x; y) = (t; -f(0))$ vào $(1)$ và sử dụng đẳng thức $f(-f(0)) = 0$, ta được
$$f(2010t) = f(2009t) + t,\; \forall t \in \mathbb{R} \quad (1')$$
hay $g(2010t) = g(2009t),\; \forall t \in \mathbb{R} \quad (2)$, với $g(t) = f(t) - t$.

Viết lại $(2)$ dưới dạng $g(x) = g\left(\dfrac{2009}{2010}x\right),\; \forall x \in \mathbb{R}$. Suy ra, với mọi $n \in \mathbb{N}^*$, ta có
$$g(x) = g\left(\left(\frac{2009}{2010}\right)^n x\right),\; \forall x \in \mathbb{R} \quad (3)$$

Theo giả thiết, hàm số $f(x)$ liên tục trên $\mathbb{R}$ nên $g(x)$ cũng là hàm số liên tục trên $\mathbb{R}$. Từ $(3)$ ta thu được
$$g(x) = g\left(\lim_{n\to+\infty}\left(\frac{2009}{2010}\right)^n x\right) = f(0),\; \forall x \in \mathbb{R},$$
hay $g(x) = c,\; \forall x \in \mathbb{R}$, tức là $f(x) = x + c$, với hằng số $c$ tùy ý. Thử lại, ta thấy hàm số $f(x) = x + c$ thỏa mãn điều kiện bài toán. $\blacksquare$

*Nhận xét.* 1) Bạn *Lưu Hữu Phúc* (10 Toán, THPT chuyên Nguyễn Trãi, Hải Dương) nhận xét rằng có thể phát biểu bài toán tổng quát: Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(ax - bf(y)) = bf(cx) - bf(y) + dx,\; \forall x, y \in \mathbb{R}$ với $a - d = bc$.  
2) Một số bạn (*Lê Trung Trực*, Đăk Lăk; *Phan Minh Trí*, Phú Yên) chỉ ra cách giải không cần giả thiết liên tục: từ $(1)$ và $(1')$ suy ra $f(x) - f(y) = f(x - f(y))$, đặt $x - f(y) = u$ được $f(x) - x = f(u) - u \Rightarrow f(x) = x + c$.  
3) Nhiều bạn ở Hà Nội, Thừa Thiên – Huế, Đà Nẵng, Khánh Hòa, Phú Yên, Kiên Giang, Tiền Giang, Cần Thơ, Bình Định có lời giải đúng.  
*NGUYỄN VĂN MẬU*

### Bài T11/392

*Cho dãy số $(a_n)$ với $a_1 = a_2 = 1$ và $a_{n+2} = a_{n+1} + a_n$, $n \ge 1$. Tìm tất cả các số nguyên dương $a$ và $b$ với $a < b$ thỏa mãn điều kiện $a_n - 2na^n$ chia hết cho $b$ với mọi $n \ge 1$.*

**Lời giải.** *(Theo bạn Nguyễn Mạnh Quân, 11A, THPT chuyên Vĩnh Phúc).*

Ta có $a_3 = 2$. Do $a_n \equiv 2na^n \pmod b$ nên
$$\begin{cases} a_1 \equiv 2a \pmod b \\ a_3 \equiv 6a^3 \pmod b \end{cases} \Rightarrow \begin{cases} 2a \equiv 1 \pmod b \\ 6a^3 \equiv 2 \pmod b \end{cases} \Rightarrow \begin{cases} 2a \equiv 1 \pmod b \\ 3(2a)^3 \equiv 8 \pmod b \end{cases} \Rightarrow \begin{cases} 2a \equiv 1 \pmod b \\ 5 \equiv 0 \pmod b \end{cases} \Rightarrow \begin{cases} 2a \equiv 1 \pmod 5 \\ b = 5 \end{cases} \Rightarrow \begin{cases} a = 3 \\ b = 5. \end{cases}$$

Tiếp theo ta chứng minh cặp $(a; b) = (3; 5)$ thỏa mãn điều kiện đầu bài. Đặt $b_n = a_n - 2n3^n$. Do $a_{n+2} = a_{n+1} + a_n$ nên
$$b_{n+2} = b_{n+1} + b_n - 10\cdot 3^n(n + 3),\; \forall n \ge 1 \Rightarrow b_{n+2} \equiv b_{n+1} + b_n \pmod 5,\; \forall n \ge 1$$
mà $b_1 = -5 \equiv 0 \pmod 5$, $b_2 = -35 \equiv 0 \pmod 5$ nên từ hệ thức trên suy ra $b_n \equiv 0 \pmod 5,\; \forall n \ge 1$, tức là $a_n - 2n3^n \,\vdots\, 5,\; \forall n \ge 1$. $\blacksquare$

*Nhận xét.* Bài này có khá đông bạn tham gia giải và đều giải đúng. Lời giải nói trên của bạn *Quân* là ngắn gọn và đẹp nhất do đã biết vận dụng triệt để công cụ đồng dư. Các bạn có lời giải tốt đến từ Hà Nam, Thái Bình, Hưng Yên, Thanh Hóa, Nghệ An, Thái Nguyên, Phú Yên, Khánh Hòa, Quảng Ngãi.  
*ĐẶNG HÙNG THẮNG*

### Bài T12/392

*Gọi $I$ và $R$ lần lượt là tâm đường tròn nội tiếp và bán kính đường tròn ngoại tiếp tam giác $ABC$. $IA, IB, IC$ cắt lại đường tròn ngoại tiếp tam giác tại $A_1, B_1, C_1$ tương ứng. Chứng minh bất đẳng thức*
$$2R + \frac{IA + IB + IC}{3} \le IA_1 + IB_1 + IC_1 \le \frac{5}{2}R + \frac{IA + IB + IC}{6}.$$

**Lời giải.** *(Theo bạn Nguyễn Văn Hoàng, 10T7, THPT Đô Lương I, Nghệ An; Nguyễn Văn Quý, 11A1, THPT chuyên, ĐHKHTN, ĐHQG Hà Nội).*

Để cho đơn giản, ta dùng các kí hiệu tổng đối xứng $\sum\sin\dfrac{A}{2}$, $\sum\sin\dfrac{B}{2}\sin\dfrac{C}{2}$, $\sum\cos A$, $\sum\sin^2\dfrac{A}{2}$ và tích $\prod\sin\dfrac{A}{2}$. Theo định lí sin, ta thấy
$$\begin{cases} IA = 4R\sin\dfrac{B}{2}\sin\dfrac{C}{2};\; IB = 4R\sin\dfrac{C}{2}\sin\dfrac{A}{2};\; IC = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2} \\[6pt] IA_1 = 2R\sin\dfrac{A}{2};\; IB_1 = 2R\sin\dfrac{B}{2};\; IC_1 = 2R\sin\dfrac{C}{2}. \end{cases} \quad (1)$$

1) Ta có $1 < \sum\sin\dfrac{A}{2} \le \dfrac{3}{2}$ $(2)$ (bạn đọc tự kiểm tra). Suy ra $\left(\sum\sin\dfrac{A}{2} - 1\right)\left(\sum\sin\dfrac{A}{2} - \dfrac{3}{2}\right) \le 0$. Do đó
$$\left(\sum\sin\frac{A}{2}\right)^2 - \frac{5}{2}\sum\sin\frac{A}{2} + \frac{3}{2} \le 0.$$
Từ đó, chú ý rằng $\sum\cos A \le \sum\sin\dfrac{A}{2}$ (bạn đọc tự kiểm tra), suy ra
$$\left(\sum\sin\frac{A}{2}\right)^2 - 3\sum\sin\frac{A}{2} + \frac{1}{2}\sum\cos A + \frac{3}{2} \le 0 \Rightarrow \left(\sum\sin\frac{A}{2}\right)^2 - 3\sum\sin\frac{A}{2} + \frac{1}{2}\sum\left(-2\sin^2\frac{A}{2} + 1\right) + \frac{3}{2} \le 0$$
$$\Rightarrow 3 + 2\sum\sin\frac{B}{2}\sin\frac{C}{2} \le 3\sum\sin\frac{A}{2} \quad (3)$$
Từ $(1)$ và $(3)$, sau một vài biến đổi được $2R + \dfrac{IA + IB + IC}{3} \le IA_1 + IB_1 + IC_1$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

2) Trong ba số $A, B, C$ hoặc có hai số cùng không nhỏ hơn $\dfrac{\pi}{3}$, hoặc có hai số cùng không lớn hơn $\dfrac{\pi}{3}$. Do đó trong ba số $\sin\dfrac{A}{2}, \sin\dfrac{B}{2}, \sin\dfrac{C}{2}$ hoặc có hai số cùng không nhỏ hơn $\dfrac{1}{2}$, hoặc có hai số cùng không lớn hơn $\dfrac{1}{2}$. Không mất tính tổng quát, giả sử hai số đó là $\sin\dfrac{B}{2}, \sin\dfrac{C}{2}$. Ta có
$$\sin\frac{A}{2}\left(2\sin\frac{B}{2} - 1\right)\left(2\sin\frac{C}{2} - 1\right) \ge 0 \Rightarrow 4\prod\sin\frac{A}{2} + \sin\frac{A}{2} \ge 2\left(\sin\frac{A}{2}\sin\frac{B}{2} + \sin\frac{A}{2}\sin\frac{C}{2}\right) \quad (4)$$
Mặt khác, ta có $1 - \sin\dfrac{A}{2} - 2\sin\dfrac{B}{2}\sin\dfrac{C}{2} = 1 - \cos\dfrac{B - C}{2} \ge 0 \quad (5)$. Từ $(4)$ và $(5)$ suy ra $1 + 4\prod\sin\dfrac{A}{2} \ge 2\sum\sin\dfrac{B}{2}\sin\dfrac{C}{2}$.

Từ đó, chú ý rằng $\sum\sin^2\dfrac{A}{2} + 2\prod\sin\dfrac{A}{2} = 1 \quad (6)$, suy ra $2 + 2\prod\sin\dfrac{A}{2} \ge \left(\sum\sin\dfrac{A}{2}\right)^2 \quad (7)$.

Từ $(6)$, $(7)$ và $(1)$, chú ý rằng $\prod\sin\dfrac{A}{2} \le \dfrac{1}{8}$, suy ra
$$\begin{aligned}
\frac{15}{4} + \sum\sin\frac{B}{2}\sin\frac{C}{2} - 3\sum\sin\frac{A}{2} &= \frac{15}{4} + \frac{1}{2}\left(\sum\sin\frac{A}{2}\right)^2 - \frac{1}{2}\left(1 - 2\prod\sin\frac{A}{2}\right) - 3\sum\sin\frac{A}{2} \\
&= \frac{13}{4} + \left(\sum\sin\frac{A}{2} - \sqrt{2 + 2\prod\sin\frac{A}{2}}\right)\left(\frac{1}{2}\sum\sin\frac{A}{2} + \frac{1}{2}\sqrt{2 + 2\prod\sin\frac{A}{2}} - 3\right) \\
&\quad + \prod\sin\frac{A}{2} + \sqrt{2 + 2\prod\sin\frac{A}{2}}\left(\frac{1}{2}\sqrt{2 + 2\prod\sin\frac{A}{2}} - 3\right) \\
&\ge \frac{17}{4} + 2\prod\sin\frac{A}{2} - 3\sqrt{2 + 2\prod\sin\frac{A}{2}} = \left(\frac{3}{2} - \sqrt{2 + 2\prod\sin\frac{A}{2}}\right)^2 \ge 0.
\end{aligned}$$
Suy ra $\dfrac{15}{4} + \sum\sin\dfrac{B}{2}\sin\dfrac{C}{2} \ge 3\sum\sin\dfrac{A}{2} \quad (8)$.

Từ $(1)$ và $(8)$, sau một vài biến đổi được $IA_1 + IB_1 + IC_1 \le \dfrac{5}{2}R + \dfrac{IA + IB + IC}{6}$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. Tóm lại bài toán đã được chứng minh. $\blacksquare$

*Nhận xét.* Đây là bài toán khó. Cùng với bạn *Hoàng* và bạn *Quý*, các bạn *Nguyễn Hữu Minh Tuấn*, *Trần Khánh Hưng* (Đà Nẵng), *Lê Duy Hoàng* (Hà Nội) có lời giải tương đối tốt.  
*NGUYỄN MINH HÀ*

### Bài L1/392

*Một người quan sát một tàu hỏa bắt đầu chuyển động. Người này nhìn thấy toa tàu thứ nhất đi ngang qua sau thời gian $t$. Hỏi toa tàu thứ $n$ sẽ đi ngang qua sau thời gian bao lâu, nếu gia tốc $a$ của tàu thay đổi theo thời gian theo quy luật $a = kt$?*

**Lời giải.** Chọn gốc tọa độ tại vị trí người đứng; gốc thời gian là lúc tàu bắt đầu chuyển động; chiều dương là chiều chuyển động của tàu. Ta có $a = \dfrac{\mathrm{d}v}{\mathrm{d}t} = kt$, suy ra $\mathrm{d}v = kt\,\mathrm{d}t \quad (1)$.

Tích phân $(1)$ hai vế ta được $v = \dfrac{kt^2}{2} + C$ trong đó $C$ là hằng số tích phân. Khi $t = 0$ thì $v = 0$ nên $C = 0$. Vậy $v = \dfrac{kt^2}{2} \quad (2)$.

Mặt khác, thì $v = \dfrac{\mathrm{d}s}{\mathrm{d}t} \quad (3)$. Từ $(2)$ và $(3)$ suy ra $\dfrac{\mathrm{d}s}{\mathrm{d}t} = \dfrac{kt^2}{2}$ hay $\mathrm{d}s = \dfrac{kt^2}{2}\,\mathrm{d}t \quad (4)$.

Tích phân $(4)$ hai vế ta được $s = \dfrac{kt^3}{6} + D$. Khi $t = 0$ thì $s = 0$ nên $D = 0$. Do đó $s = \dfrac{kt^3}{6} \quad (5)$.

Gọi $l$ là chiều dài của mỗi toa tàu. Theo giả thiết thì toa tàu thứ nhất đi ngang qua người quan sát sau khoảng thời gian $t = t_1$. Như vậy, khi $s = l$ thì $t = t_1$, nên từ $(5)$ ta có $l = \dfrac{kt_1^3}{6} \Rightarrow k = \dfrac{6l}{t_1^3} \quad (6)$. Từ $(5)$ và $(6)$ suy ra $s = \dfrac{l}{t_1^3}t^3 \quad (7)$.

Mỗi toa tàu có chiều dài $l$ nên $n$ toa tàu thì có chiều dài là $nl$. Gọi $t_n$ là khoảng thời gian để $n$ toa tàu đi ngang qua người quan sát. Theo $(7)$ ta có $nl = \dfrac{l}{t_1^3}t_n^3 \Rightarrow t_n = t_1\sqrt[3]{n} \quad (8)$. Tương tự, $t_{n-1} = t_1\sqrt[3]{n - 1} \quad (9)$.

Vậy khoảng thời gian để toa tàu thứ $n$ đi ngang qua người quan sát là
$$\Delta t = t_n - t_{n-1} = t_1\left(\sqrt[3]{n} - \sqrt[3]{n - 1}\right). \quad \blacksquare$$

*Nhận xét.* Các bạn có lời giải tốt đến từ Thái Nguyên, Bắc Ninh, Hà Nam, Nam Định, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, Cần Thơ, Bến Tre.  
*NGUYỄN VĂN THUẬN*

### Bài L2/392

*Một electron có động năng $2{,}5\text{ keV}$, chuyển động ngang vào một miền có điện trường hướng xuống dưới và cường độ $10\text{ kV/m}$.*
1) *Xác định chiều và độ lớn (nhỏ nhất) của từ trường làm cho electron tiếp tục chuyển động ngang. Bỏ qua lực hấp dẫn vì nó quá nhỏ.*
2) *Có khi nào một proton đi vào một tổ hợp trường như vậy mà không bị lệch? Nếu có thì trong điều kiện nào?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/figures/12-l2-392.svg' | relative_url }}" alt="Hình vẽ Bài L2/392 — Electron chuyển động ngang trong điện từ trường">
  <figcaption>Hình vẽ Bài L2/392</figcaption>
</figure>

a) Gọi $v_0$ là vận tốc của electron. Để electron chuyển động ngang thì hợp lực tác dụng lên nó phải bằng không, tức là lực Lorentz hướng phương thẳng đứng xuống. Theo quy tắc bàn tay trái thì cảm ứng từ có hướng vào trong như hình vẽ.

Ta có $F_{\text{đ}} = F_L \Leftrightarrow eE = ev_0B \Rightarrow B = \dfrac{E}{v_0}$. Mà $K = \dfrac{mv_0^2}{2} \Rightarrow v_0 = \sqrt{\dfrac{2K}{m}}$ nên
$$B = \frac{E\sqrt{m}}{\sqrt{2K}} \quad (1)$$
Thay số vào ta tính được $B \approx 3{,}37\cdot 10^{-4}\text{ T}$. *Chú ý:* Ở đây chỉ có một giá trị của $B$ thỏa mãn yêu cầu của bài toán.

b) Do proton có điện tích bằng và trái dấu với điện tích của electron nên cả lực từ và lực điện đều đổi chiều, do đó chuyển động của proton sẽ không bị lệch thì
$$B = \frac{E\sqrt{m_p}}{\sqrt{2K_p}} \quad (2)$$
Từ $(1)$ và $(2)$ ta rút ra $\dfrac{m}{K} = \dfrac{m_p}{K_p}$, hay
$$K_p = \frac{m_p}{m}K = \frac{1{,}67\cdot 10^{-27}}{9{,}1\cdot 10^{-31}}\cdot 2{,}5 = 4{,}58\cdot 10^3\text{ (keV)} = 4{,}58\text{ (MeV)}. \quad \blacksquare$$

*Nhận xét.* Các bạn có lời giải tốt đến từ Nam Định (*Lê Quang Trung*), Quảng Ngãi (*Nguyễn Tấn Đông*), Cần Thơ (*Nguyễn Phước Long Đường*).  
*NGUYỄN XUÂN QUANG*
