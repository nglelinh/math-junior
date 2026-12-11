---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 387), Thể lệ gửi bài & Đọc lại cho đúng"
slug: "11-giai-bai-ky-truoc-387"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 391
month: "01"
year: 2010
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/391/11-giai-bai-ky-truoc-387/
---

### Bài T1/387

*Chứng minh rằng tồn tại số tự nhiên gồm $2009$ chữ số, được viết bởi các chữ số $0, 2, 7, 9$ và có tổng các chữ số bằng $7209$ sao cho số đó chia hết cho $2007$.*

**Lời giải.** Kí hiệu $s_i, t_i$ ($i = 1, 2, 3, 4$) theo thứ tự là số các chữ số và tổng các chữ số của một số.

*Chú ý.* Nếu viết các bội số của $2007$ một cách liên tiếp thì số tạo thành chia hết cho $2007$.

Bài toán có nhiều đáp số, dưới đây trình bày một số cách tìm bội của $2007$ dựa vào chú ý trên.

**Cách 1.** Số $22077 = 2007 \times 11$ là số có $s_1 = 5$ chữ số và có tổng các chữ số là $t_1 = 18$. Ta thấy $7209 = 18 \times 399 + 27$ và $2009 = 5 \times 399 + 14$ nên số sau chia hết cho $2007$:

$$\overline{\underbrace{22077\dots 22077}_{399\text{ bộ số } 22077}\,\underbrace{22079007000000}_{14\text{ chữ số}}}.$$

Ta có thể nhận được các nghiệm khác nếu thay đổi một số chữ số của số trên bằng cách sau:
- Chuyển số $22079007$ xen vào giữa các bộ số $22077$;
- Chuyển $n$ ($1 \le n \le 6$) chữ số $0$ ở đầu phải xen vào giữa các bộ số $22077$;
- Thay số $22079007000$ bởi số $20090072007$, hoặc bởi số $20072009007$.

**Cách 2.** Số $222777 = 2007 \times 111$ có $s_2 = 6$ chữ số, $t_2 = 27$ và $7209 = 27 \times 266 + 27$, còn $2009 = 6 \times 266 + 413$, với số này ta thấy số sau chia hết cho $2007$:

$$\overline{\underbrace{222777\dots 222777}_{266\text{ bộ số } 222777}\, 22079007\,\underbrace{0\dots\dots 0}_{405\text{ chữ số } 0}}.$$

**Cách 3.** Làm tương tự trên với số $2209707 = 2007 \times 1101$ trong đó $s_3 = 7$ chữ số và $t_3 = 27$.

**Cách 4.** Làm tương tự trên với số $2229777 = 2007 \times 1111$, trong đó $s_4 = 7$ chữ số và $t_4 = 36$. $\blacksquare$

**Nhận xét.** 1) Một số bạn tìm ra quy luật là $\overline{222\underbrace{9\dots 9}_{n\text{ chữ số } 9}777} = 2007 \times \overline{\underbrace{1\dots 1}_{n+3\text{ chữ số } 1}}$, từ đó suy ra số sau chia hết cho $2007$:

$$\overline{222\underbrace{9\dots 9}_{789\text{ chữ số } 9}777\underbrace{0\dots 0}_{1205\text{ chữ số } 0}}.$$

2) Nhiều học sinh ở Vĩnh Phúc, Nghệ An, Hà Tĩnh có lời giải đúng.

*VIỆT HẢI*

---

### Bài T2/387

*Cho $n$ số nguyên lẻ $a_1, a_2, \dots, a_n$ ($n > 2007$) thỏa mãn điều kiện*

$$a_1^2 + a_2^2 + \dots + a_{2005}^2 = a_{2006}^2 + a_{2007}^2 + \dots + a_n^2 \qquad (1)$$

*Tìm giá trị nhỏ nhất của $n$ và chỉ ra một bộ số $(a_1, a_2, \dots, a_n)$ thỏa mãn với $n$ tìm được.*

**Lời giải.** *Nhận xét.* Số chính phương lẻ khi chia cho $8$ có số dư là $1$. Thật vậy, với $k \in \mathbb{N}$ thì $(2k + 1)^2 = 4k^2 + 4k + 1 = 4k(k + 1) + 1$ chia $8$ dư $1$. Từ đó $a_1^2, a_2^2, \dots, a_n^2$ chia $8$ dư $1$. Vậy $a_1^2 + a_2^2 + \dots + a_{2005}^2$ chia $8$ dư $5$.

Do $(1)$ nên $a_{2006}^2 + a_{2007}^2 + \dots + a_n^2$ chia cho $8$ dư $5$. Suy ra $n - 2005$ chia cho $8$ dư $5$.

Mà $n > 2005$ nên $n - 2005 > 0$. Vậy để $n$ nhỏ nhất thì $n - 2005 = 5$ hay $n = 2010$.

Với $n = 2010$, ta có thể lấy:

$$a_1 = a_2 = \dots = a_{2006} = 1,\; a_{2007} = 3,\; a_{2008} = 5,\; a_{2009} = 11,\; a_{2010} = 43. \quad \blacksquare$$

**Nhận xét.** 1) Với $n = 2010$, có nhiều bộ số $(a_1, a_2, \dots, a_n)$ thỏa mãn $(1)$, chẳng hạn: $(\underbrace{1, 1, \dots, 1}_{2005\text{ số } 1}, 5, 7, 9, 25, 35)$; $(\underbrace{1, 1, \dots, 1}_{2005\text{ số } 1}, 17, 5, 31, 21, 17)$; $(\underbrace{1, 1, \dots, 1}_{2005\text{ số } 1}, 15, 19, 19, 23, 23)$; ...
2) Tất cả các bạn tham gia đều giải đúng (nhiều lời giải tốt từ Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh).

*TRẦN HỮU NAM*

---

### Bài T3/387

*Tính*

$$S = \frac{2^3 - 1}{2^3 + 1} \times \frac{3^3 - 1}{3^3 + 1} \times \dots \times \frac{2009^3 - 1}{2009^3 + 1}.$$

**Lời giải.** Nhận xét rằng mỗi thừa số của tích $S$ có dạng:

$$\frac{k^3 - 1}{k^3 + 1} = \frac{(k - 1)(k^2 + k + 1)}{(k + 1)(k^2 - k + 1)} = \frac{(k - 1)\big((k + 1)^2 - (k + 1) + 1\big)}{(k + 1)(k^2 - k + 1)},$$

với $k = 2, 3, \dots, 2009$. Ta có:

$$S = \frac{1 \cdot (3^2 - 3 + 1)}{3 \cdot (2^2 - 2 + 1)} \cdot \frac{2 \cdot (4^2 - 4 + 1)}{4 \cdot (3^2 - 3 + 1)} \cdots \frac{2008 \cdot (2010^2 - 2010 + 1)}{2010 \cdot (2009^2 - 2009 + 1)}$$

$$= \frac{1 \cdot 2 \cdots 2008 \cdot (3^2 - 3 + 1)(4^2 - 4 + 1)\cdots (2010^2 - 2010 + 1)}{3 \cdot 4 \cdots 2010 \cdot (2^2 - 2 + 1)(3^2 - 3 + 1)\cdots (2009^2 - 2009 + 1)}$$

$$= \frac{2 \cdot (2010^2 - 2009)}{2009 \cdot 2010 \cdot 3} = \frac{4038091}{6057155}. \quad \blacksquare$$

**Nhận xét.** 1) Tuyên dương một số bạn đã nêu và cho kết quả bài toán tổng quát hơn:
- a) $P = \dfrac{2^3 - 1}{2^3 + 1} \cdot \dfrac{3^3 - 1}{3^3 + 1} \cdots \dfrac{n^3 - 1}{n^3 + 1} = \dfrac{2(n^2 + n + 1)}{3(n^2 + n)}$ với $n \in \mathbb{N}^*$, $n \ge 2$.
- b) $Q = \dfrac{n^3 - 1}{n^3 + 1} \cdot \dfrac{(n+1)^3 - 1}{(n+1)^3 + 1} \cdots \dfrac{(n+k)^3 - 1}{(n+k)^3 + 1} = \dfrac{(n - 1)n\big((n + k)^2 + (n + k) + 1\big)}{(n + k)(n + k + 1)(n^2 - n + 1)}$ với $n \in \mathbb{N}^*$, $n \ge 2$, $k \in \mathbb{N}^*$.

2) Nhiều học sinh ở Hà Nội, Vĩnh Phúc, Phú Thọ, Hà Nam, Nam Định, Nghệ An, Hà Tĩnh, Quảng Ngãi, An Giang có lời giải tốt, trình bày sáng sủa.

*PHẠM THỊ BẠCH NGỌC*

---

### Bài T4/387

*Cho tam giác $ABC$ vuông tại $A$ có $AC > AB$. Trên cạnh $AC$ lấy điểm $D$ sao cho $AB = AD$. Qua $D$ dựng đường vuông góc với $BC$ tại $E$. Từ $A$ kẻ đường thẳng song song với $BC$ cắt $DE$ tại $H$. Chứng minh rằng $AH < \dfrac{\sqrt{2}}{2}AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/11-hinh-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/387">
  <figcaption>Hình vẽ bài T4/387</figcaption>
</figure>

**Lời giải.** Kẻ $AF \perp BC$, ta có $AF \parallel HE$; $AH \parallel FE \Rightarrow AH = FE$.

Mặt khác, vì $AB = AD$ nên tam giác $ABD$ vuông cân tại $A \Rightarrow \widehat{ADB} = 45^\circ$.

Tứ giác $ABED$ nội tiếp nên $\widehat{AEB} = \widehat{ADB} = 45^\circ$; tam giác $AFE$ vuông cân. Do đó $AF = FE = AH$.

Theo hệ thức lượng trong tam giác vuông $ABC$ và giả thiết $AC > AB$, ta có:

$$\frac{1}{AF^2} = \frac{1}{AB^2} + \frac{1}{AC^2} > \frac{2}{AC^2} \Rightarrow AF^2 < \frac{AC^2}{2} \Rightarrow AF < \frac{\sqrt{2}}{2}AC.$$

Vậy $AH < \dfrac{\sqrt{2}}{2}AC$. (đpcm). $\blacksquare$

**Nhận xét.** Có thể giải bài toán bằng các cách khác như sau:
1. Ta có $AH = AF = \dfrac{AB \cdot AC}{BC} = \dfrac{AB \cdot AC}{\sqrt{AB^2 + AC^2}}$ và $AB^2 + AC^2 \ge 2AB \cdot AC$; suy ra $AH \le \dfrac{AB \cdot AC}{\sqrt{2AB \cdot AC}} = \sqrt{\dfrac{AB \cdot AC}{2}} < \dfrac{\sqrt{2}}{2}AC$.
2. Ta có tứ giác $AHEF$ là hình vuông và $AE < AC$ nên $\sqrt{2}\cdot AH = AE < AC \Rightarrow AH < \dfrac{\sqrt{2}}{2}AC$.

*NGUYỄN ANH DŨNG*

---

### Bài T5/387

*Cho đường tròn $(O)$ và dây cung $AB$. Lấy điểm $E$ trên dây cung $AB$ ($E$ khác $A$ và $B$). Qua $E$ vẽ dây cung $CD$ của đường tròn $(O)$. Trên hai tia $DA, DB$ lấy hai điểm $P, Q$ đối xứng nhau qua $E$. Chứng minh rằng đường tròn $(I)$ tiếp xúc với $PQ$ tại $E$ và đi qua $C$ luôn đi qua một điểm cố định khi $E$ di động trên dây cung $AB$.*

**Lời giải** *(Theo Đặng Thắng Lợi, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/11-hinh-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/387">
  <figcaption>Hình vẽ bài T5/387</figcaption>
</figure>

Gọi $M$ là giao điểm của $AB$ và đường tròn $(I)$. Vì $\triangle CME$ nội tiếp $(I)$, $EP$ là tiếp tuyến của $(I)$ nên:

$$\widehat{CMA} = \widehat{PEC} = \widehat{QED} \qquad (1)$$

Mặt khác, $\widehat{BAC} = \widehat{BDC}$ (cùng chắn cung $BC$) $(2)$.

Từ $(1)$ và $(2)$ suy ra $\triangle CMA \sim \triangle QED$ (g.g) $\Rightarrow \dfrac{AM}{CM} = \dfrac{DE}{QE}$ $(3)$.

Tương tự $\widehat{DEP} = \widehat{BMC}$, $\widehat{ADC} = \widehat{ABC}$ nên $\triangle BMC \sim \triangle DEP$ (g.g) $\Rightarrow \dfrac{BM}{CM} = \dfrac{DE}{PE} = \dfrac{DE}{QE}$ $(4)$.

Từ $(3)$ và $(4)$ có $\dfrac{AM}{CM} = \dfrac{BM}{CM} \Rightarrow AM = BM$.

Do đó đường tròn $(I)$ luôn đi qua trung điểm $M$ của $AB$ là điểm cố định (đpcm). $\blacksquare$

**Nhận xét.** 1) Mấu chốt của bài toán là dựa vào một số vị trí đặc biệt của điểm $E$ để dự đoán điểm cố định mà đường tròn $(I)$ đi qua.
2) Ngoài bạn Lợi, bạn Lê Đức Tiến (9A1, THCS Lương Khánh Thiện, Kiến An, Hải Phòng) cũng có lời giải tốt.

*NGUYỄN XUÂN BÌNH*

---

### Bài T6/387

*Trong các ngũ giác lồi có tổng các bình phương của các đường chéo bằng $1$, tìm ngũ giác có tổng các lập phương độ dài của các cạnh nhỏ nhất.*

**Lời giải.** Trước hết, với bốn điểm $A, B, C, D$ bất kì, ta có:

$$AC^2 + BD^2 - AB^2 - CD^2 \le 2BC \cdot AD \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/11-hinh-t6.svg' | relative_url }}" alt="Hình vẽ Bài T6/387 — Ngũ giác lồi ABCDE">
  <figcaption>Hình vẽ bài T6/387</figcaption>
</figure>

Thật vậy:

$$AC^2 - AB^2 + BD^2 - CD^2 = (\overrightarrow{AC} - \overrightarrow{AB})(\overrightarrow{AC} + \overrightarrow{AB}) + (\overrightarrow{BD} - \overrightarrow{CD})(\overrightarrow{BD} + \overrightarrow{CD})$$

$$= \overrightarrow{BC} \cdot 2\overrightarrow{AM} + \overrightarrow{BC} \cdot 2\overrightarrow{MD} \quad (M \text{ là trung điểm của } BC)$$

$$= 2\overrightarrow{BC}(\overrightarrow{AM} + \overrightarrow{MD}) = 2\overrightarrow{BC} \cdot \overrightarrow{AD} \le 2BC \cdot AD.$$

Đẳng thức xảy ra khi $\overrightarrow{BC}$ cùng hướng với $\overrightarrow{AD}$.

Xét ngũ giác lồi $ABCDE$ có tổng bình phương các đường chéo bằng $1$, đặt $x$ là tổng bình phương các cạnh của nó. Áp dụng $(*)$ cho các bộ $4$ đỉnh của ngũ giác $ABCDE$, suy ra:

$$2(AC^2 + BD^2 + CE^2 + DA^2 + EB^2) - 2(AB^2 + BC^2 + CD^2 + DE^2 + EA^2)$$

$$\le 2(BC \cdot AD + CD \cdot BE + DE \cdot CA + EA \cdot DB + AB \cdot EC) \qquad (1)$$

Áp dụng bất đẳng thức Bunyakovsky ta được:

$$(BC \cdot AD + CD \cdot BE + DE \cdot CA + EA \cdot DB + AB \cdot EC)^2 \le (BC^2 + CD^2 + DE^2 + EA^2 + AB^2)(AD^2 + BE^2 + CA^2 + DB^2 + EC^2) = x \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $(1 - x)^2 \le x \Leftrightarrow 1 - 3x + x^2 \le 0 \Rightarrow x \ge \dfrac{3 - \sqrt{5}}{2}$.

Đặt $\dfrac{3 - \sqrt{5}}{2} = a$. Áp dụng bất đẳng thức Cauchy, ta có:

$$AB^3 + AB^3 + \left(\sqrt{\frac{a}{5}}\right)^3 \ge 3\sqrt{\frac{a}{5}} \cdot AB^2 \qquad (3)$$

Cộng thêm bốn BĐT tương tự, suy ra:

$$2(AB^3 + BC^3 + CD^3 + DE^3 + EA^3) + 5\left(\sqrt{\frac{a}{5}}\right)^3 \ge 3\sqrt{\frac{a}{5}} \cdot x \ge 3a\sqrt{\frac{a}{5}}.$$

Vậy:

$$AB^3 + BC^3 + CD^3 + DE^3 + EA^3 \ge \frac{1}{2}\left(3a\sqrt{\frac{a}{5}} - 5\left(\sqrt{\frac{a}{5}}\right)^3\right) = a\sqrt{\frac{a}{5}} = \frac{(\sqrt{5} - 1)^3}{8\sqrt{5}}.$$

Đẳng thức xảy ra khi ở $(1)$, $(2)$, $(3)$ và các bất đẳng thức tương tự $(3)$ xảy ra dấu bằng, tức là khi $ABCDE$ là ngũ giác đều có cạnh bằng $\sqrt{\dfrac{a}{5}} = \dfrac{5 - \sqrt{5}}{10}$. Khi đó, có thể tính được tổng bình phương các đường chéo của $ABCDE$ đúng bằng $1$.

Như vậy trong các ngũ giác có tổng bình phương các đường chéo bằng $1$, ngũ giác đều (với cạnh bằng $\dfrac{5 - \sqrt{5}}{10}$) có tổng lập phương các cạnh nhỏ nhất. $\blacksquare$

**Nhận xét.** Ba bạn Nguyễn Văn Quý (Hà Nội), Lê Tạ Đăng Khoa (TP. Hồ Chí Minh) và Thiếu Đăng Ba (Hà Tĩnh) có lời giải tốt.

*PHAN THỊ MINH NGUYỆT*

---

### Bài T7/387

*Giải hệ phương trình*

$$\begin{cases} \sqrt{2x} + 2\sqrt[4]{6 - x} - y^2 = 2\sqrt{2} \\ \sqrt[4]{2x} + 2\sqrt{6 - x} + 2\sqrt{2}\,y = 8 + \sqrt{2}. \end{cases}$$

**Lời giải.** Điều kiện $0 \le x \le 6$. Cộng theo vế hai phương trình của hệ rồi biến đổi ta được:

$$\big(\sqrt{2x} + 2\sqrt{6 - x}\big) + \big(\sqrt[4]{2x} + 2\sqrt[4]{6 - x}\big) = (y - \sqrt{2})^2 + 6 + 3\sqrt{2} \ge 6 + 3\sqrt{2} \qquad (1)$$

Áp dụng BĐT Bunyakovsky cho hai bộ hai số dương ta có:

$$\big(\sqrt{2x} + 2\sqrt{6 - x}\big)^2 \le (1 + 2)\big(2x + (12 - 2x)\big) = 36 \Rightarrow \sqrt{2x} + 2\sqrt{6 - x} \le 6 \qquad (2)$$

Đẳng thức xảy ra khi và chỉ khi $x = 2$. Tương tự ta có:

$$\big(\sqrt[4]{2x} + 2\sqrt[4]{6 - x}\big)^2 \le (1 + 2)\big(\sqrt{2x} + 2\sqrt{6 - x}\big) \le 18 \Rightarrow \sqrt[4]{2x} + 2\sqrt[4]{6 - x} \le 3\sqrt{2} \qquad (3)$$

Đẳng thức xảy ra khi và chỉ khi $x = 2$. Từ $(2)$ và $(3)$ suy ra:

$$\big(\sqrt{2x} + 2\sqrt{6 - x}\big) + \big(\sqrt[4]{2x} + 2\sqrt[4]{6 - x}\big) \le 6 + 3\sqrt{2}.$$

Kết hợp với $(1)$ suy ra các đẳng thức ở $(1)$, $(2)$ và $(3)$ phải xảy ra. Khi đó $x = 2$ và $y = \sqrt{2}$. Thử lại ta được nghiệm của hệ PT đã cho là $(x; y) = (2; \sqrt{2})$. $\blacksquare$

**Nhận xét.** Một số bạn giải bằng cách xét hàm số $f(x) = (\sqrt{2x} + 2\sqrt{6 - x}) + (\sqrt[4]{2x} + 2\sqrt[4]{6 - x})$ trên đoạn $[0; 6]$, tính đạo hàm và xét sự biến thiên cũng ra kết quả đúng. Rất nhiều học sinh trên cả nước có lời giải tốt.

*NGUYỄN THANH HỒNG*

---

### Bài T8/387

*Chứng minh rằng*

$$\frac{\sin A}{\tan\dfrac{B}{2}} + \frac{\sin B}{\tan\dfrac{C}{2}} + \frac{\sin C}{\tan\dfrac{A}{2}} \ge \frac{9}{2},$$

*trong đó $A, B, C$ lần lượt là số đo ba góc trong tam giác. Đẳng thức xảy ra khi nào?*

**Lời giải** *(Theo bạn Nguyễn Tuấn Vũ, 11A1, THPT Hương Sơn, Hà Tĩnh)*.

Gọi $a, b, c$ lần lượt là độ dài ba cạnh đối diện với ba góc $A, B, C$; $p$ là nửa chu vi và $S$ là diện tích tam giác. Ta có $\sin A = \dfrac{2S}{bc}$; $\tan\dfrac{B}{2} = \dfrac{S}{p(p - b)}$. *(Bản in ghi nhầm $\tan\dfrac{B}{2} = \dfrac{S}{p(p - a)}$ nhưng bước sau viết đúng $\dfrac{2p(p - b)}{bc}$.)* Do đó:

$$\frac{\sin A}{\tan\dfrac{B}{2}} = \frac{2p(p - b)}{bc}.$$

Tương tự:

$$\frac{\sin B}{\tan\dfrac{C}{2}} = \frac{2p(p - c)}{ca}; \qquad \frac{\sin C}{\tan\dfrac{A}{2}} = \frac{2p(p - a)}{ab}.$$

Bất đẳng thức cần chứng minh trở thành:

$$\frac{(a + b + c)(a^2 + b^2 + c^2)}{2abc} \ge \frac{9}{2} \Leftrightarrow (a + b + c)(a^2 + b^2 + c^2) \ge 9abc \qquad (1)$$

Ta có $a + b + c \ge 3\sqrt[3]{abc}$ $(2)$ và $a^2 + b^2 + c^2 \ge 3\sqrt[3]{a^2 b^2 c^2}$ $(3)$ (BĐT Trung bình cộng – Trung bình nhân). Nhân $(2)$ và $(3)$ vế với vế ta được $(1)$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

**Nhận xét.** Nhiều bạn tham gia giải và đều giải đúng (tiêu biểu: Vĩnh Phúc, Ninh Bình, Nghệ An, Hà Tĩnh, Quảng Ngãi, Thừa Thiên – Huế).

*ĐẶNG HÙNG THẮNG*

---

### Bài T9/387

*Cho tam giác $ABC$. $P$ là một điểm nằm trong tam giác thỏa mãn $PA = PB + PC$. Gọi $R$ là điểm chính giữa cung $AB$ chứa $P$ của đường tròn ngoại tiếp tam giác $ABP$, $S$ là điểm chính giữa cung $AC$ chứa $P$ của đường tròn ngoại tiếp tam giác $ACP$. Chứng minh rằng hai đường tròn ngoại tiếp tam giác $BPS$ và $CPR$ tiếp xúc nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/11-hinh-t9.svg' | relative_url }}" alt="Hình vẽ Bài T9/387">
  <figcaption>Hình vẽ bài T9/387</figcaption>
</figure>

**Lời giải.** Trên đoạn $AP$ lấy hai điểm $D$ và $E$ sao cho $PD = PB$ và $PE = PC$. Để chứng minh hai đường tròn ngoại tiếp $\triangle BPS$ và $\triangle CPR$ tiếp xúc nhau, ta sẽ chứng tỏ rằng:

$$\widehat{PBS} + \widehat{PCR} = \widehat{RPS} = \widehat{RBA} + \widehat{SCA} = \widehat{PBD} + \widehat{PCE},$$

hay cần chứng minh $\widehat{DBS} = \widehat{ECR}$.

Thật vậy, từ giả thiết $PA = PB + PC$ có $AD = PE$, suy ra:

$$\frac{AD}{CE} = \frac{PE}{CE} = \frac{AS}{AC} \Rightarrow \frac{AD}{AS} = \frac{CE}{CA} \qquad (1)$$

Mặt khác, $\widehat{SAD} = \widehat{SCP} = \widehat{ACE}$ $(2)$.

Từ $(1)$ và $(2)$ ta thấy $\triangle SAD \sim \triangle ACE$. Suy ra $\widehat{SDP} = \widehat{PEC}$, kết hợp với $\widehat{PCE} = \widehat{SCA} = \widehat{SPD}$ dẫn đến $\triangle SDP \sim \triangle PEC$.

Hoàn toàn tương tự có $\triangle REP \sim \triangle PDB$. Do đó $\widehat{SDB} = \widehat{REC}$ và:

$$\frac{SD}{DB} = \frac{SD}{PE} \cdot \frac{PE}{BD} = \frac{DP}{EC} \cdot \frac{RE}{PD} = \frac{RE}{EC}.$$

Từ đó $\triangle SBD \sim \triangle RCE \Rightarrow \widehat{DBS} = \widehat{ECR}$ (đpcm). $\blacksquare$

**Nhận xét.** 1) Hai bạn Nguyễn Đăng Hiếu (THPT chuyên ĐHSP Hà Nội) và Kim Đình Sơn (THPT chuyên Vĩnh Phúc) đã sử dụng tính chất của phép nghịch đảo cực $P$, phương tích $k = PB \cdot PC$ ($I_{(P, k = PB \cdot PC)}$) để chứng tỏ ảnh của hai đường tròn ngoại tiếp $\triangle BPS$ và $\triangle CPR$ song song với nhau, từ đó cũng đi đến điều cần chứng minh.
2) Ngoài hai bạn Hiếu và Sơn, nhiều bạn ở Hà Nội, Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Nam, TP. Hồ Chí Minh có lời giải đúng và gọn.

*HỒ QUANG VINH*

---

### Bài T10/387

*Có tồn tại hay không hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn đồng thời hai điều kiện:*

*i) $f$ liên tục trên $\mathbb{R}$;*

*ii) $f(x + 2008)\big(f(x) + \sqrt{2009}\big) = -2010,\; \forall x \in \mathbb{R}$?*

**Lời giải** *(Theo đa số các bạn)*. Giả sử tồn tại hàm số $f$ liên tục trên $\mathbb{R}$ và thỏa mãn điều kiện:

$$f(x + 2008)\big(f(x) + \sqrt{2009}\big) = -2010, \quad \forall x \in \mathbb{R} \qquad (1)$$

Khi đó $f(x) \ne 0$ và $f(x) \ne -\sqrt{2009}$ trên $\mathbb{R}$. Vì $f$ liên tục trên $\mathbb{R}$ nên chỉ có thể xảy ra một trong ba trường hợp đối với miền giá trị của $f$ (kí hiệu là $\operatorname{Im} f$) như sau: $\operatorname{Im} f \subset (-\infty; -\sqrt{2009})$; $\operatorname{Im} f \subset (-\sqrt{2009}; 0)$; $\operatorname{Im} f \subset (0; +\infty)$.

- Nếu $\operatorname{Im} f \subset (-\infty; -\sqrt{2009})$ thì $f(x + 2008)\big(f(x) + \sqrt{2009}\big) > 0 > -2010$, $\forall x \in \mathbb{R}$.
- Nếu $\operatorname{Im} f \subset (-\sqrt{2009}; 0)$ thì $-\sqrt{2009} < f(x + 2008) < 0$ nên $\sqrt{2009} > |f(x + 2008)|$ và $|f(x)| < \sqrt{2009}$ với mọi $x \in \mathbb{R}$, kéo theo:

$$\big|f(x + 2008)\big(f(x) + \sqrt{2009}\big)\big| < 2009 < 2010, \quad \forall x \in \mathbb{R} \qquad (2)$$

Từ $(2)$ suy ra $f(x + 2008)\big(f(x) + \sqrt{2009}\big) > -2010$, $\forall x \in \mathbb{R}$.
- Nếu $\operatorname{Im} f \subset (0; +\infty)$ thì $f(x + 2008)\big(f(x) + \sqrt{2009}\big) > 0 > -2010$, $\forall x \in \mathbb{R}$.

**Kết luận.** Không tồn tại hàm số thỏa mãn điều kiện bài ra. $\blacksquare$

**Nhận xét.** Đây là đề toán quen biết về phương trình hàm trong lớp hàm liên tục nên có nhiều bạn giải được và đa số đều giải đúng.

*NGUYỄN VĂN MẬU*

---

### Bài T11/387

*Cho dãy số $(u_n)$ ($n = 1, 2, \dots$) được xác định như sau:*

$$u_1 = 2,1; \qquad u_{n+1} = \frac{-2u_n^2 + 5u_n}{-u_n^2 + 2u_n + 1},\; n = 1, 2, \dots$$

*Tìm $\lim(u_1 + u_2 + \dots + u_n)$.*

**Lời giải.** Trước hết ta có các nhận xét sau:
- $-u^2 + 2u + 1 = 2 - (1 - u)^2 > 0 \Leftrightarrow 1 - \sqrt{2} < u < 1 + \sqrt{2}$ $(1)$.
- $\dfrac{-2u^2 + 5u}{-u^2 + 2u + 1} - 1 = \dfrac{-2u^2 + 5u + u^2 - 2u - 1}{-u^2 + 2u + 1} = \dfrac{-u^2 + 3u - 1}{-u^2 + 2u + 1} = \dfrac{u(3 - u) - 1}{-u^2 + 2u + 1} > 0$ nếu $1 < u < 2$ (vì khi đó $3 - u > 1$) $(2)$.
- $u_{n+1} - 2 = \dfrac{-2u_n^2 + 5u_n}{-u_n^2 + 2u_n + 1} - 2 = \dfrac{u_n - 2}{-u_n^2 + 2u_n + 1} \Rightarrow \dfrac{1}{2 - u_{n+1}} = \dfrac{-u_n^2 + 2u_n + 1}{2 - u_n} = u_n + \dfrac{1}{2 - u_n}$ $(3)$.

Dùng kết quả $(3)$, bằng tính toán trực tiếp ta có $2 < u_n < 3$, $\forall n = 1, 2, 3, 4, 5$ và $1 < u_6 < 2$.

Dùng kết quả $(2)$ và $(3)$, chứng minh bằng quy nạp theo $n = 6, 7, 8, \dots$ ta nhận được $1 < u_n < 2$ với mọi $n \ge 6$.

Hệ quả là $u_1 + u_2 + \dots + u_n > n$, $\forall n \in \mathbb{N}^*$. Suy ra $\displaystyle\lim_{n \to +\infty}(u_1 + u_2 + \dots + u_n) = +\infty$. $\blacksquare$

**Nhận xét.** 1) Kết hợp $(2)$, $(3)$ với $(1)$ ta suy ra $2,1 = u_1 < u_2 < u_3 < u_4 < 1 + \sqrt{2} < u_5$ vì $\dfrac{-2u^2 + 5u}{-u^2 + 2u + 1} - u = \dfrac{u(u - 2)^2}{-u^2 + 2u + 1} > 0$ nếu $0 < u < 1 + \sqrt{2}$, $u \ne 2$. Dùng kết quả $(3)$ suy ra $1 < u_6 < u_7 < u_8 < \dots \to 2$.
2) Các bạn ở Vĩnh Phúc, Nghệ An, Quảng Nam, Phú Yên, Bến Tre có lời giải tốt.

*NGUYỄN MINH ĐỨC*

---

### Bài T12/387

*Trong mặt phẳng cho hai tam giác $ABC, A'B'C'$ với $r, r'$ thứ tự là bán kính các đường tròn nội tiếp chúng, còn $R'$ là bán kính đường tròn ngoại tiếp tam giác $A'B'C'$. Chứng minh rằng với mọi điểm $P$ trong mặt phẳng đó ta có bất đẳng thức:*

$$\left(\sin\frac{B'}{2} + \sin\frac{C'}{2}\right)PA + \left(\sin\frac{C'}{2} + \sin\frac{A'}{2}\right)PB + \left(\sin\frac{A'}{2} + \sin\frac{B'}{2}\right)PC > \frac{6rr'}{R'}.$$

**Lời giải.** Trước hết xin phát biểu không chứng minh ba bổ đề đơn giản:

- **Bổ đề 1.** Nếu $r$ là bán kính đường tròn nội tiếp của tam giác $ABC$ thì $\min\{BC, CA, AB\} > 2r$.
- **Bổ đề 2.** Nếu $R, r$ thứ tự là bán kính đường tròn ngoại tiếp và bán kính đường tròn nội tiếp của tam giác $ABC$ thì $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$.
- **Bổ đề 3.** Với mọi tam giác $ABC$, ta có $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

Trở lại việc giải bài toán T12/387. Theo BĐT tam giác, từ các bổ đề 1, 2 và 3, ta có:

$$\left(\sin\frac{B'}{2} + \sin\frac{C'}{2}\right)PA + \left(\sin\frac{C'}{2} + \sin\frac{A'}{2}\right)PB + \left(\sin\frac{A'}{2} + \sin\frac{B'}{2}\right)PC$$

$$= (PB + PC)\sin\frac{A'}{2} + (PC + PA)\sin\frac{B'}{2} + (PA + PB)\sin\frac{C'}{2}$$

$$> \sin\frac{A'}{2}\sin\frac{B'}{2}\sin\frac{C'}{2} \left(\frac{BC}{\sin\dfrac{B'}{2}\sin\dfrac{C'}{2}} + \frac{CA}{\sin\dfrac{C'}{2}\sin\dfrac{A'}{2}} + \frac{AB}{\sin\dfrac{A'}{2}\sin\dfrac{B'}{2}}\right)$$

$$> \frac{1}{4}\frac{r'}{R'} \cdot 2r \left(\frac{1}{\sin\dfrac{B'}{2}\sin\dfrac{C'}{2}} + \frac{1}{\sin\dfrac{C'}{2}\sin\dfrac{A'}{2}} + \frac{1}{\sin\dfrac{A'}{2}\sin\dfrac{B'}{2}}\right)$$

$$\ge \frac{rr'}{2R'} \cdot 3\sqrt[3]{\frac{1}{\left(\sin\dfrac{A'}{2}\sin\dfrac{B'}{2}\sin\dfrac{C'}{2}\right)^2}} \ge \frac{rr'}{2R'} \cdot 3\sqrt[3]{64} = \frac{6rr'}{R'}. \quad \blacksquare$$

**Nhận xét.** Có ít bạn tham gia giải bài toán này. Các bạn ở Vĩnh Phúc, Nghệ An, Bến Tre, Quảng Ngãi có lời giải đúng.

*NGUYỄN MINH HÀ*

---

### Bài L1/387

*Đặt một điện áp xoay chiều có giá trị hiệu dụng $U = 60\text{ V}$ vào hai đầu một đoạn mạch $RLC$ mắc nối tiếp thì cường độ dòng điện qua đoạn mạch là $i_1 = I_0\cos\left(100\pi t + \dfrac{\pi}{4}\right)\text{ (A)}$. Nếu nối tắt hai bản cực của tụ điện $C$ bằng một dây dẫn điện thì cường độ dòng điện qua đoạn mạch là $i_2 = I_0\cos\left(100\pi t - \dfrac{\pi}{12}\right)\text{ (A)}$. Tìm biểu thức của điện áp ở hai đầu đoạn mạch.*

**Lời giải.** Theo bài ra thì $I_{01} = I_{02}$ nên tổng trở $Z_1 = Z_2$. Do đó $R^2 + (Z_L - Z_C)^2 = R^2 + Z_L^2$, suy ra $Z_L - Z_C = \pm Z_L$ $(1)$.

Phương trình $(1)$ cho 2 nghiệm $Z_C = 0$ (loại) và $Z_C = 2Z_L$. Điện áp hai đầu đoạn mạch có dạng:

$$u = 60\sqrt{2}\cos(100\pi t + \varphi_0) \qquad (2)$$

$i_1$ trễ pha hơn $u$ là $\varphi_1$, với $\tan\varphi_1 = \dfrac{Z_L - Z_C}{R} = \dfrac{Z_L - 2Z_L}{R} = -\dfrac{Z_L}{R}$ $(3)$.

$i_2$ trễ pha hơn $u$ là $\varphi_2$, với $\tan\varphi_2 = \dfrac{Z_L}{R}$ $(4)$.

Từ $(3)$ và $(4)$ suy ra $\tan\varphi_1 = -\tan\varphi_2$, vậy $\varphi_1 = -\varphi_2$ $(5)$. Do đó:

$$i_1 = I_0\cos(100\pi t + \varphi_0 - \varphi_1) = I_0\cos\left(100\pi t + \frac{\pi}{4}\right) \qquad (6)$$

$$i_2 = I_0\cos\left(100\pi t - \frac{\pi}{12}\right) \qquad (7)$$

Từ $(6)$ và $(7)$, chú ý đến $(5)$ ta có $\varphi_0 - \varphi_1 = \dfrac{\pi}{4}$ $(8)$ và $\varphi_0 - \varphi_2 = \varphi_0 + \varphi_1 = -\dfrac{\pi}{12}$ $(9)$.

Từ $(8)$ và $(9)$ suy ra $\varphi_0 = \dfrac{\pi}{12}$ $(10)$. Thế $(10)$ vào $(2)$ ta được:

$$u = 60\sqrt{2}\cos\left(100\pi t + \frac{\pi}{12}\right)\text{ (V)}. \quad \blacksquare$$

*NGUYỄN VĂN THUẬN*

---

### Bài L2/387

*Từ một khí cầu cách mặt đất một khoảng $15\text{ m}$ đang hạ thấp với vận tốc $v_1 = 2\text{ m/s}$ người ta phóng ra một vật theo phương thẳng đứng, hướng lên trên với vận tốc $v_2 = 18\text{ m/s}$ đối với mặt đất. Tìm khoảng cách lớn nhất giữa khí cầu và vật trong quá trình rơi. Cho $g = 10\text{ m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/11-hinh-l2.svg' | relative_url }}" alt="Hình vẽ Bài L2/387 — Hệ trục tọa độ Ox">
  <figcaption>Hình vẽ bài L2/387</figcaption>
</figure>

**Lời giải.** Chọn trục $Ox$ hướng thẳng đứng lên trên, gốc $O$ là vị trí ném vật. Phương trình chuyển động của khí cầu và vật lần lượt là:

$$x_1 = v_1 t = -2t; \qquad x_2 = v_2 t - \frac{g}{2}t^2 = 18t - 5t^2.$$

Khoảng cách giữa vật và khí cầu ở thời điểm $t$ là:

$$l = x_2 - x_1 = 20t - 5t^2.$$

Dễ thấy $l$ đạt cực đại khi $t = 2\text{ s}$ (trước khi khí cầu chạm đất), và giá trị cực đại bằng $20\text{ m}$. $\blacksquare$

*NGUYỄN XUÂN QUANG*

---

### Đọc lại cho đúng

Trong THTT số 390 (tháng 12/2009) trang 17, đề **T11/390** có sự nhầm lẫn, nay xin đọc lại như sau:

$$\frac{k_1}{f'(a)} + \frac{k_2}{f'(b)} = k_1 + k_2.$$

Thành thật xin lỗi tác giả và bạn đọc. — *THTT*

### Thể lệ gửi bài cho Tạp chí Toán học & Tuổi trẻ

- Bài cần đánh máy hoặc viết tay sạch sẽ, không dập xóa, trên một mặt giấy, hình vẽ rõ ràng (nếu chế bản nên gửi kèm file phông chữ Unicode). Mỗi bài dài không quá 2000 chữ hoặc 4 trang A4; bài dịch cần gửi kèm bản gốc; mỗi đề ra phải kèm lời giải.
- Ghi đầy đủ họ tên thật, số điện thoại, địa chỉ. Ảnh tập thể gửi đăng là ảnh màu, cỡ nhỏ nhất $9 \times 12$, ghi rõ nội dung và tên người chụp.
- Bài giải dự thi viết mỗi bài trên một tờ giấy riêng, ghi rõ số thứ tự bài, họ tên, ngày sinh, trường lớp, địa chỉ; gửi về *Tạp chí Toán học và Tuổi trẻ, 187B Giảng Võ, Hà Nội*. Thời hạn nhận bài giải Đề ra kì này là 2 tháng tính từ cuối tháng ra số tạp chí đó (các chuyên mục khác là 1 tháng). Bài đã gửi TH&TT không gửi cho các tạp chí khác.
