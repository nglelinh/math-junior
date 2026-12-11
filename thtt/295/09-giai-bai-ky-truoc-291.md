---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 291)"
slug: "09-giai-bai-ky-truoc-291"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 295
month: "01"
year: 2002
magazine_pages: "14–20, tiếp tr. 9"
pages: "14–20, 9"
lang: vi
permalink: /thtt/295/09-giai-bai-ky-truoc-291/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/291

*Tìm tất cả các giá trị hữu tỉ của $x$ sao cho biểu thức $\dfrac{x^2 + 2x + 3}{x^2 - x + 1}$ nhận giá trị là số nguyên.*

**Lời giải.** Ta thấy $x^2 + 2x + 3 = (x + 1)^2 + 2 > 0$, $x^2 - x + 1 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$ với mọi $x$ nên $\dfrac{x^2 + 2x + 3}{x^2 - x + 1} > 0$ ($\forall x$).

Đặt $\dfrac{x^2 + 2x + 3}{x^2 - x + 1} = k$ với $k$ là số nguyên dương. Từ đó:
$$(k - 1)x^2 - (k + 2)x + k - 3 = 0. \qquad (1)$$
- Với $k = 1$ có $x_1 = -\dfrac{2}{3}$ thỏa mãn.
- Với $k > 1$, để (1) có nghiệm hữu tỉ thì phải có:
$$\Delta = (k + 2)^2 - 4(k - 1)(k - 3) \ge 0 \implies -3k^2 + 20k - 8 \ge 0 \implies (3k - 10)^2 \le 76 \implies 3k - 10 < 9 \implies k < 7.$$

Giải phương trình (1) với nghiệm hữu tỉ lần lượt với các giá trị $k$ bằng $2, 3, 4, 5, 6$ ta thấy chỉ có $k = 3$ và $k = 6$ thỏa mãn:
- Với $k = 3$ thì (1) có $2$ nghiệm là $x_2 = 0$ và $x_3 = \dfrac{5}{2}$.
- Với $k = 6$ thì (1) có $2$ nghiệm là $x_4 = \dfrac{3}{5}$ và $x_5 = 1$.

Vậy để $\dfrac{x^2 + 2x + 3}{x^2 - x + 1}$ nhận giá trị là số nguyên thì $x$ nhận $5$ giá trị là $-\dfrac{2}{3},\; 0,\; \dfrac{3}{5},\; 1,\; \dfrac{5}{2}$.

*Nhận xét.* Rất nhiều bạn có lời giải tốt. — **Tố Nguyên**

---

## Bài T2/291

*Cho ba số $a, b, c$ đôi một khác nhau và thỏa mãn*
$$\frac{a}{b - c} + \frac{b}{c - a} + \frac{c}{a - b} = 0.$$
*Chứng minh rằng trong ba số đó phải có một số dương và một số âm.*

**Lời giải.** Đặt $A = b - c$, $B = c - a$, $C = a - b$, ta có:
$$A + B + C = 0 \qquad (1)$$
$$aA + bB + cC = 0. \qquad (2)$$
Đem chia đẳng thức đầu bài $\dfrac{a}{A} + \dfrac{b}{B} + \dfrac{c}{C} = 0$ lần lượt cho $A, B$ và $C$, ta nhận được:
$$\frac{a}{A^2} + \frac{b}{AB} + \frac{c}{AC} = 0, \qquad (3)$$
$$\frac{a}{AB} + \frac{b}{B^2} + \frac{c}{BC} = 0, \qquad (4)$$
$$\frac{a}{AC} + \frac{b}{BC} + \frac{c}{C^2} = 0. \qquad (5)$$
Sử dụng (1) có:
$$\frac{a}{AB} + \frac{a}{AC} = \frac{a(C + B)}{ABC} = \frac{-aA}{ABC}. \qquad (6)$$
Tương tự:
$$\frac{b}{AB} + \frac{b}{BC} = \frac{-bB}{ABC}, \qquad (7)$$
$$\frac{c}{AC} + \frac{c}{BC} = \frac{-cC}{ABC}. \qquad (8)$$
Cộng theo từng vế các đẳng thức (3), (4), (5) và sử dụng (6), (7), (8), (2) ta nhận được:
$$\frac{a}{A^2} + \frac{b}{B^2} + \frac{c}{C^2} = 0.$$
Từ đẳng thức cuối, hiển nhiên trong ba số $a, b, c$ phải có một số âm và một số dương.

*Nhận xét.* Trên 300 bạn gửi bài giải bài toán này và hầu hết giải đúng. Nhiều bạn phát hiện ra bài toán này được đăng lần đầu tiên trên báo Toán học và Tuổi trẻ 1/1987 (bài T1/153 của tác giả Vũ Đình Hòa) và sau đó được một số sách in lại. — **Vũ Đình Hòa**

---

## Bài T3/291

*Cho ba số thực $x, y, z$ thỏa mãn các điều kiện: $0 < x < y \le z \le 1$ và $3x + 2y + z \le 4$. Tìm giá trị lớn nhất của biểu thức $3x^2 + 2y^2 + z^2$.*

**Lời giải.** Đặt $A = 3x^2 + 2y^2 + z^2$.
$$3x + 2y + z \le 4 \implies 3x^2 + 2xy + xz \le 4x \qquad (1)$$
(vì $x > 0$). Mặt khác do $0 < x < y \le z \le 1$ nên:
$$2y(y - x) \le 2(y - x), \qquad (2)$$
$$z(z - x) \le z - x. \qquad (3)$$
Cộng theo từng vế của (1), (2), (3) ta có:
$$A \le x + 2y + z \implies A^2 \le (x + 2y + z)^2.$$
Áp dụng bất đẳng thức Bunhiacôpxki thì:
$$A^2 \le (x + 2y + z)^2 \le \left(\frac{1}{3} + 2 + 1\right)(3x^2 + 2y^2 + z^2) = \frac{10A}{3} \implies A \le \frac{10}{3}.$$
Với $x = \dfrac{1}{3}, y = z = 1$ thì $A = \dfrac{10}{3}$ nên giá trị lớn nhất của $A$ là $\dfrac{10}{3}$.

*Nhận xét.* 1) Một số bạn nhận xét $x \le \dfrac{2}{3}$ vì nếu $x > \dfrac{2}{3}$ thì $3x + 2y + z > 6x > 4$, mâu thuẫn với giả thiết. Nếu $x < \dfrac{1}{3}$ thì $3x^2 < \dfrac{1}{3}$ nên $A < \dfrac{10}{3}$. Nếu $x \ge \dfrac{1}{3}$ thì $\left(\dfrac{2}{3} - x\right)\left(x - \dfrac{1}{3}\right) \ge 0 \implies 3x^2 \le 3x - \dfrac{2}{3} \implies A \le 3x - \dfrac{2}{3} + 2y + z \le \dfrac{10}{3}$. Từ đó cũng dẫn đến kết quả đúng.
2) Vẫn có những bạn trừ từng vế của hai bất đẳng thức cùng chiều (?).
3) Hai bạn Trần Duy Sơn (9/2, THCS Nguyễn Khuyến, Đà Nẵng) và Đoàn Duy Thuyết (9A2, THCS Lê Quý Đôn, Ý Yên, Nam Định) đã tổng quát hóa bài toán và cho kết quả đúng. Nhiều bạn khác trên cả nước có lời giải tốt. — **LTN**

---

## Bài T4/291

*Cho đường tròn tâm $O$ và hai điểm $A, B$ thuộc đường tròn này. Một đường tròn thay đổi nhưng luôn đi qua $A$ và $B$ có tâm là $Q$. Gọi $P$ là điểm đối xứng của $Q$ qua đường thẳng $AB$. Đường thẳng $AP$ cắt đường tròn tâm $O$ lần nữa tại $E$. Đường thẳng $BE$ (khi $E$ khác $B$) cắt đường tròn tâm $Q$ lần nữa tại $F$. Chứng minh rằng điểm $F$ luôn nằm trên một đường thẳng khi đường tròn tâm $Q$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-09-t4-291.svg' | relative_url }}" alt="Hình minh họa Bài T4/291">
</figure>

**Lời giải.** Lấy $O'$ đối xứng với $O$ qua $AB$. Do $P$ đối xứng với $Q$ qua $AB$ nên $PQ$ qua trung điểm của $AB$ và suy ra $APBQ$ là hình thoi (khi $E$ khác $B$).

Do đó $QB \parallel AP$. Nên $\widehat{AEB} = \widehat{QBF} = \widehat{QFB}$.

Ta có $\widehat{AEB} = \widehat{O'OB} = \widehat{OO'B} = 180^\circ - \widehat{BO'Q}$.

Từ đó $\widehat{BO'Q} + \widehat{QFB} = 180^\circ$.
- Nếu $O'$ nằm giữa $OQ$ thì tứ giác $BFQO'$ nội tiếp. Suy ra $\widehat{BFO'} = \widehat{O'QB} = \dfrac{1}{2}\widehat{AQB} = \widehat{AFB}$. Chứng tỏ $A, O', F$ thẳng hàng.
- Nếu $O'$ không nằm giữa $OQ$ lập luận tương tự cũng thấy $A, O', F$ thẳng hàng.

Vậy khi đường tròn $Q$ thay đổi thì $F$ luôn nằm trên đường thẳng $AO'$ cố định.

*Nhận xét.* Giải tốt bài này có nhiều bạn từ Vĩnh Phúc, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An... — **Vũ Kim Thủy**

---

## Bài T5/291

*Cho tam giác $ABC$ với $AB \le AC$ và $AD$ là đường phân giác trong. Lấy điểm $M$ trên cạnh $AB$ và điểm $N$ trên cạnh $AC$ sao cho $BM \cdot CN = k$ không đổi ($k < AB^2$). Xác định vị trí của $M, N$ sao cho diện tích của tứ giác $AMDN$ là lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-09-t5-291-h1.svg' | relative_url }}" alt="Hình 1 minh họa Bài T5/291">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $DH, DK$ lần lượt là đường vuông góc kẻ từ $D$ tới $AB, AC$ thì $DH = DK$ không đổi vì $AD$ là đường phân giác (Hình 1). Ta có:
$$2S(AMDN) = 2S(ADM) + 2S(ADN) = DH\cdot AM + DK\cdot AN = DH(AM + AN) = DH\big[AB + AC - (BM + CN)\big]. \qquad (1)$$
Áp dụng bất đẳng thức Côsi:
$$BM + CN \ge 2\sqrt{BM\cdot CN} = 2\sqrt{k},$$
thay vào (1) được $2S(AMDN) \le DH(AB + AC - 2\sqrt{k})$.

Diện tích $AMDN$ lớn nhất khi $BM = CN = \sqrt{k} < AB \le AC$, lúc đó $S(AMDN) = \dfrac{1}{2}DH(AB + AC - 2\sqrt{k})$. Dễ dàng dựng được các đoạn thẳng $BM, CN$ theo hệ thức $BM^2 = CN^2 = k \cdot 1$, trong đó $1$ chỉ $1$ đơn vị dài.

*Nhận xét.* 1) Các bạn gửi bài giải đều đúng nhưng có một số bạn không viết công thức tính diện tích mà chỉ lập luận về sự lớn nhất, nhỏ nhất nên chưa thật chặt chẽ khi chưa chỉ ra sự tồn tại của giá trị lớn nhất, nhỏ nhất đó.

2) Bạn Phạm Kim Hùng (9A2, THCS Lê Quý Đôn, Ý Yên, Nam Định) đã giải thêm bài toán tương tự khi lấy điểm $M$ trên đoạn $BD$ và $N$ trên cạnh $AC$ (hoặc $M$ trên cạnh $AB$ và $N$ trên $CD$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-09-t5-291-h2.svg' | relative_url }}" alt="Hình 2 minh họa mở rộng Bài T5/291">
  <figcaption>Hình 2</figcaption>
</figure>

Lời giải tóm tắt như sau (Hình 2): Kẻ $NP \parallel AD$ thì $S(ADN) = S(ADP)$ nên $S(AMDN) = S(AMP) = \dfrac{h}{2}(BC - BM - CP)$ (2), trong đó $h = AH$ là đường cao. Đặt $AB = c, AC = b, BC = a$, theo tính chất đường phân giác $AD$ có:
$$\frac{CP}{CN} = \frac{CD}{CA} = \frac{BD}{BA} = \frac{CD + BD}{CA + BA} = \frac{a}{b + c}.$$
Gọi $CN = x$, $BM = \dfrac{k}{x}$ ta có $CP + BM = \dfrac{ax}{b + c} + \dfrac{k}{x} \ge 2\sqrt{\dfrac{ak}{b + c}}$. Thay vào (2) được:
$$S(AMDN) \le \frac{h}{2}\left(a - 2\sqrt{\frac{ak}{b + c}}\right).$$
Đẳng thức xảy ra khi $CN = x = \sqrt{\dfrac{(b + c)k}{a}}$ và $BM = \sqrt{\dfrac{ak}{b + c}}$. Các điểm $M, N$ dựng được khi $CN < CA$ và $BM < BD$, nghĩa là $k < \dfrac{ac^2}{b + c}$ và $k < \dfrac{ab^2}{b + c}$. — **Việt Hải**

---

## Bài T6/291

*Tìm tất cả các hàm số $f: \mathbb{Q} \to \mathbb{Q}$ thỏa mãn $f(f(x) + y) = x + f(y)$ với mọi số $x, y$ thuộc tập hợp số hữu tỉ $\mathbb{Q}$.*

**Lời giải.** *(của bạn Nguyễn Mạnh Long, 12N, THPT Thăng Long, Hà Nội)*

$f$ là đơn ánh. Thật vậy nếu $f(a) = f(b) \implies a + f(y) = f(f(a) + y) = f(f(b) + y) = b + f(y)$ với mọi $y \implies a = b$.

Cho $x = 0$ ta được $f(y + f(0)) = f(y) \implies y + f(0) = y$ với mọi $y \implies f(0) = 0$. Trong phương trình hàm ở đề bài cho $y = 0 \implies f(f(x)) = x$.

Thay $f(x)$ bởi $x$ trong phương trình hàm ta được $f(x + y) = f(x) + f(y)$. Từ đó bằng suy luận quen thuộc ta suy ra $f(x) = ax$, $\forall x \in \mathbb{Q}$.

Thay vào phương trình hàm ta rút ra $a^2 = 1 \implies a = \pm 1$. Thử lại ta thấy các hàm $f(x) = x$ và $f(x) = -x$ thỏa mãn và đó là các hàm cần tìm.

*Nhận xét.* 1) Một số bạn không thử lại nên cho kết quả $f(x) = ax$, $\forall a \in \mathbb{Q}$ (!).
2) Có bạn cho rằng kết quả vẫn đúng nếu thay tập $\mathbb{Q}$ bằng $\mathbb{R}$. Song điều này không đúng: một hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện $f(x + y) = f(x) + f(y)$ không nhất thiết có dạng $f(x) = ax$ nếu không giả thiết $f$ liên tục. — **Đặng Hùng Thắng**

---

## Bài T7/291

*Tìm tất cả các hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(f(n) + m) = n + f(m + 2001)$ với mọi số $m, n$ thuộc tập hợp số nguyên dương $\mathbb{N}^*$.*

**Lời giải.** *(Theo cách giải của Phạm Thành Trung, 11T, THPT Nguyễn Trãi, Hải Dương và nhiều bạn khác)*

Giả sử $f(n_1) = f(n_2)$ với $n_1, n_2 \in \mathbb{N}^*$. Khi đó:
$$f(m + f(n_1)) = f(m + f(n_2)) \iff n_1 + f(m + 2001) = n_2 + f(m + 2001) \text{ với mọi } m \iff n_1 = n_2.$$
Vậy $f$ là đơn ánh.

Sử dụng phương trình hàm ở đề bài ta có:
$$f(f(1) + f(n)) = n + f(f(1) + 2001) = n + 1 + f(2001 + 2001) = f(f(n + 1) + 2001).$$
Do $f$ là đơn ánh nên:
$$f(1) + f(n) = f(n + 1) + 2001.$$
Bằng quy nạp toán học suy ra $f(n) = an + b$. Thay vào điều kiện đề bài ta xác định được $a = 1, b = 2001$.

Vậy $f(n) = n + 2001$, $n \in \mathbb{N}^*$.

*Nhận xét.* Đa số các bạn gửi bài đến đều cho đáp số đúng. Tuy nhiên nhiều bạn tìm trong lớp các đa thức không phù hợp với yêu cầu bài ra. — **Nguyễn Văn Mậu**

---

## Bài T8/291

*Tìm giá trị lớn nhất của biểu thức $x^2(y - z) + y^2(z - y) + z^2(1 - z)$ trong đó $x, y, z$ là các số thực thỏa mãn điều kiện $0 \le x \le y \le z \le 1$.*

**Lời giải.** *(của bạn Nguyễn Đức Tâm, 9A7, THCS Trần Đăng Ninh, Nam Định và một số bạn khác)*

Ta có:
$$\begin{aligned}
x^2(y - z) + y^2(z - y) + z^2(1 - z) &\le 0 + \frac{1}{2}\big(y \cdot y(2z - 2y)\big) + z^2(1 - z) \\
&\le \frac{1}{2}\left(\frac{y + y + 2z - 2y}{3}\right)^3 + z^2(1 - z) \qquad (\text{theo BĐT Côsi}) \\
&= z^2\left(\frac{4}{27}z + 1 - z\right) = z^2\left(1 - \frac{23}{27}z\right) \\
&= \left(\frac{54}{23}\right)^2\left(\frac{23}{54}z\right)\left(\frac{23}{54}z\right)\left(1 - \frac{23}{27}z\right) \\
&\le \left(\frac{54}{23}\right)^2\left(\frac{1}{3}\right)^3 = \frac{108}{529} \qquad (\text{lại theo BĐT Côsi}).
\end{aligned}$$
Đẳng thức xảy ra khi và chỉ khi $\dfrac{23}{54}z = 1 - \dfrac{23}{27}z$, $y = 2z - 2y$ và $x = 0$, tức là $z = \dfrac{18}{23}$, $y = \dfrac{12}{23}$ và $x = 0$.

*Nhận xét.* Có 222 bạn gửi lời giải tới Tòa soạn, đại đa số các bạn giải đúng. Một số bạn đã cố gắng phát biểu và giải bài toán cho trường hợp $n$ số. — **Nguyễn Minh Đức**

---

## Bài T9/291

*Gọi $p, R$ và $r$ lần lượt là nửa chu vi, bán kính đường tròn ngoại tiếp và nội tiếp của một tam giác $ABC$. Chứng minh rằng $ABC$ là tam giác đều khi và chỉ khi $p^2 = 6R^2 + 3r^2$ $(*)$.*

**Lời giải 1.** Gọi $S$ là diện tích tam giác $ABC$, ta có (sử dụng các công thức tính diện tích):
$$p^2r^2 = S^2 = p(p - a)(p - b)(p - c) = p\big[p^3 - p^2(a + b + c) + p(bc + ca + ab) - abc\big] = p^2\big[(bc + ca + ab) - p^2 - 4Rr\big].$$
Từ đó ta được hệ thức:
$$bc + ca + ab - p^2 = r^2 + 4Rr = r(4R + r)$$
hay là:
$$4p^2 = (a + b + c)^2 = 2(a^2 + b^2 + c^2) + 4r(4R + r). \qquad (1)$$
Mặt khác, lại có:
$$0 \le (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})^2 = 9R^2 - (a^2 + b^2 + c^2) \implies a^2 + b^2 + c^2 \le 9R^2. \qquad (2)$$
Từ (1) và (2) ta được:
$$4p^2 \le 18R^2 + 4r^2 + 16Rr$$
hay là:
$$2p^2 \le 12R^2 + 6r^2 - (3R^2 + 4r^2 - 8Rr) = 12R^2 + 6r^2 - (R - 2r)(3R - 2r). \qquad (3)$$
Lại vì $R \ge 2r$ nên $(R - 2r)(3R - 2r) \ge 0$ (4). Từ (3) và (4) ta được BĐT sau:
$$p^2 \le 6R^2 + 3r^2. \qquad (5)$$
Dấu đẳng thức xảy ra khi và chỉ khi (2) và (4) đều là đẳng thức, nghĩa là $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \vec{0}$ và $R = 2r$. Vậy hệ thức $(*)$ xảy ra khi và chỉ khi $\triangle ABC$ đều.

**Lời giải 2.** Ta có:
$$36R^2 + 3r^2 = (16R^2 + r^2) + (20R^2 + 2r^2) \quad \text{hoặc} \quad 18R^2 + 9r^2 \ge 16R^2 + r^2 + 8Rr = (4R + r)^2 \qquad (6)$$
(vì $3(6R^2 + 3r^2) - (4R + r)^2 = 2R^2 - 8Rr + 8r^2 = 2(R - 2r)^2 \ge 0$). Mặt khác, lại có:
$$4R + r = r_a + r_b + r_c = p\left(\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2}\right), \qquad (7)$$
$$\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} \ge \sqrt{3}. \qquad (8)$$
Từ (6), (7) và (8) ta cũng được BĐT (5) như đã chỉ ra trong lời giải 1. Dấu đẳng thức xảy ra khi và chỉ khi $R = 2r$ và $\operatorname{tg}\dfrac{A}{2} = \operatorname{tg}\dfrac{B}{2} = \operatorname{tg}\dfrac{C}{2}$, tức $\triangle ABC$ đều.

**Lời giải 3.** Sử dụng các hệ thức lượng giác quen thuộc trong tam giác:
$$\sin A + \sin B + \sin C = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}, \quad \cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1, \quad r = 4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$
Biến đổi hai vế của $(*)$ dưới dạng lượng giác, ta được:
$$\begin{aligned}
(*) &\iff R^2(\sin A + \sin B + \sin C)^2 = 6R^2 + 48R^2\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} \\
&\iff 16\cos^2\frac{A}{2}\cos^2\frac{B}{2}\cos^2\frac{C}{2} = 6 + 48\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} \\
&\iff (1 + \cos A)(1 + \cos B)(1 + \cos C) = 3 + 3(1 - \cos A)(1 - \cos B)(1 - \cos C) \\
&\iff 4\cos A\cos B\cos C - 2(\cos A\cos B + \cos B\cos C + \cos C\cos A) + 4(\cos A + \cos B + \cos C) - 5 = 0 \\
&\iff 4(\cos A + \cos B + \cos C) - (\cos^2 A + \cos^2 B + \cos^2 C) - (\cos A + \cos B + \cos C)^2 - 3 = 0 \\
&\iff \left(\cos A + \cos B + \cos C - \frac{3}{2}\right)^2 + \left(\cos A - \frac{1}{2}\right)^2 + \left(\cos B - \frac{1}{2}\right)^2 + \left(\cos C - \frac{1}{2}\right)^2 = 0. \qquad (9)
\end{aligned}$$
Dấu đẳng thức ở (9), cũng tức là ở $(*)$, xảy ra khi và chỉ khi $\cos A = \cos B = \cos C = \dfrac{1}{2} \iff A = B = C = 60^\circ \iff \triangle ABC$ đều.

*Nhận xét.* Tòa soạn nhận được gần 400 bài giải của bài toán, hầu hết giải đúng nhưng đa số thiên về phương pháp lượng giác. — **Nguyễn Đăng Phất**

---

## Bài T10/291

*Tứ diện $ABCD$ nội tiếp mặt cầu tâm $O$ bán kính $R$ sao cho điểm $O$ nằm trong tứ diện. Các đường thẳng $OA, OB, OC, OD$ cắt các mặt $BCD, CDA, DAB, ABC$ tương ứng ở $A', B', C', D'$. Chứng minh rằng:*
$$AA' + BB' + CC' + DD' \ge \frac{16}{3}R.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-09-t10-291.svg' | relative_url }}" alt="Hình minh họa Bài T10/291">
</figure>

**Lời giải.** *(Theo bạn Nguyễn Anh Nguyên, 11T, THPT Nguyễn Trãi, Hải Dương)*

Đặt $V, V_A, V_B, V_C, V_D$ là thể tích của tứ diện $ABCD, OBCD, OCDA, ODAB, OABC$. Ta thấy:
$$\begin{aligned}
V_A + V_B + V_C + V_D = V &\implies \frac{V_A}{V} + \frac{V_B}{V} + \frac{V_C}{V} + \frac{V_D}{V} = 1 \\
&\implies \frac{OA'}{AA'} + \frac{OB'}{BB'} + \frac{OC'}{CC'} + \frac{OD'}{DD'} = 1 \\
&\implies \frac{AA' - OA}{AA'} + \frac{BB' - OB}{BB'} + \frac{CC' - OC}{CC'} + \frac{DD' - OD}{DD'} = 1 \\
&\implies 1 - \frac{R}{AA'} + 1 - \frac{R}{BB'} + 1 - \frac{R}{CC'} + 1 - \frac{R}{DD'} = 1 \\
&\implies \frac{1}{AA'} + \frac{1}{BB'} + \frac{1}{CC'} + \frac{1}{DD'} = \frac{3}{R}. \qquad (1)
\end{aligned}$$
Theo BĐT Côsi ta có:
$$\begin{cases}
AA' + BB' + CC' + DD' \ge 4\sqrt[4]{AA'\cdot BB'\cdot CC'\cdot DD'} \\
\dfrac{1}{AA'} + \dfrac{1}{BB'} + \dfrac{1}{CC'} + \dfrac{1}{DD'} \ge 4\sqrt[4]{\dfrac{1}{AA'\cdot BB'\cdot CC'\cdot DD'}}
\end{cases}$$
$$\implies (AA' + BB' + CC' + DD')\left(\frac{1}{AA'} + \frac{1}{BB'} + \frac{1}{CC'} + \frac{1}{DD'}\right) \ge 16. \qquad (2)$$
Từ (1), (2) suy ra:
$$AA' + BB' + CC' + DD' \ge \frac{16}{3}R. \qquad (3)$$
Đẳng thức xảy ra $\iff AA' = BB' = CC' = DD' \iff OA' = OB' = OC' = OD' \iff V_A = V_B = V_C = V_D \iff O$ là trọng tâm của tứ diện $ABCD \iff$ Tứ diện $ABCD$ gần đều.

*Nhận xét.* Nhiều bạn chứng minh được BĐT (3) nhưng không tìm điều kiện xảy ra đẳng thức hoặc cho rằng đẳng thức xảy ra khi và chỉ khi tứ diện đều (!). — **Nguyễn Minh Hà**

---

## Bài L1/291

*Một bán cầu khối lượng $M$ đặt trên mặt phẳng nằm ngang. Một vật nhỏ $m = \dfrac{M}{10}$ bắt đầu trượt không ma sát, không vận tốc đầu từ đỉnh $A$ của bán cầu (Hình vẽ). Khi vật trượt đến vị trí $B$ với $\widehat{AOB} = \alpha = 10^\circ$ thì bán cầu bắt đầu trượt trên mặt phẳng nằm ngang. Tìm hệ số ma sát giữa bán cầu và mặt phẳng nằm ngang.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-09-l1-291-h1.svg' | relative_url }}" alt="Hình 1 Bài L1/291: Vật trượt trên bán cầu">
</figure>

**Lời giải.** Các lực tác dụng lên vật $m$: trọng lực $m\vec{g}$, phản lực $\vec{N}$ do bán cầu tác dụng lên vật $m$. Xét vật $m$ tại vị trí $C$ bất kì trên cung $AB$ (khi bán cầu chưa trượt), với $\widehat{AOC} = \theta$. Chiếu phương trình của định luật II Niutơn lên phương $OC$, ta có:
$$\frac{mv^2}{R} = mg\cos\theta - N. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-09-l1-291-h2.svg' | relative_url }}" alt="Hình 2 Bài L1/291: Phân tích lực tại vị trí C">
</figure>

Mặt khác áp dụng định luật bảo toàn cơ năng ta có:
$$\frac{mv^2}{2} = mgR(1 - \cos\theta). \qquad (2)$$
Từ (1) và (2) rút ra:
$$N = mg(3\cos\theta - 2). \qquad (3)$$
Các lực tác dụng lên vật $M$: trọng lực $M\vec{g}$; lực $\vec{N'}$ do vật $m$ tác dụng ($N' = N$); phản lực vuông góc $\vec{Q}$ và lực ma sát $\vec{F}_{ms}$ do mặt nằm ngang tác dụng; khi vật $M$ đứng yên $\vec{F}_{ms}$ là lực ma sát nghỉ. Chiếu phương trình của định luật II Niutơn lên trục thẳng đứng và trục nằm ngang ta được:
$$Q = Mg + N'\cos\theta = Mg + N\cos\theta, \qquad (4)$$
$$F_{ms} = N'\sin\theta = N\sin\theta. \qquad (5)$$
Khi vật $m$ đến $B$, bán cầu bắt đầu trượt, nghĩa là $\theta = \alpha$ thì $F_{ms} = kQ$ (6), với $k$ là hệ số ma sát. Từ (3), (4), (5) và (6) tìm được:
$$k = \frac{m(3\cos\alpha - 2)\sin\alpha}{M + m(3\cos\alpha - 2)\cos\alpha}.$$
Vì $\alpha$ là góc nhỏ nên có thể coi $\cos\alpha \approx 1$, $\sin\alpha \approx \alpha$ (rad). Thay số ta được $k \approx 0{,}016$. — **Mai Anh**

---

## Bài L2/291

*Cho mạch điện như hình dưới. Nguồn điện là $1$ ắc quy (Sđđ $E = 2{,}2\text{ V}$; điện trở trong $r$). Ba điện kế có điện trở $g_1, g_2, g_3$ đều khác $0$. Mắc thêm $1$ điện trở $R = 1\text{ (}\Omega\text{)}$ lần lượt vào:*
- *$2$ điểm $AB$, thấy $G_1$ chỉ $0{,}05\text{ (A)}$*
- *$2$ điểm $BD$, thấy $G_2, G_3$ chỉ $0{,}05\text{ (A)}$*
- *$2$ điểm $CD$, thấy $G_3$ chỉ $0{,}05\text{ (A)}$*
- *$2$ điểm $AC$, thấy $G_1, G_2$ chỉ $0{,}05\text{ (A)}$*
- *$2$ điểm $BC$, thấy $G_2$ chỉ $0{,}05\text{ (A)}$.*

*Hãy tính các điện trở $r, g_1, g_2, g_3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-09-l2-291.svg' | relative_url }}" alt="Mạch điện Bài L2/291">
</figure>

**Lời giải.** Cường độ dòng điện mạch chính: $I = \dfrac{E}{r + R_N}$. Khi mắc $R = 1\text{ (}\Omega\text{)}$ vào $2$ điểm $AB$, ta có:
$$R_N = \frac{g_1 R}{g_1 + R} + g_2 + g_3 = \frac{g_1 + (g_2 + g_3)(g_1 + 1)}{g_1 + 1} \implies I = \frac{E(g_1 + 1)}{g_1 + (g_2 + g_3 + r)(g_1 + 1)}. \qquad (1)$$
Kí hiệu $I_0$ là số chỉ của $G_1$, ta có $I_0 = I \cdot \dfrac{1}{g_1 + 1} \implies I = I_0(g_1 + 1)$ (2). Từ (1) và (2) suy ra:
$$g_1 + (g_1 + 1)(g_2 + g_3 + r) = \frac{E}{I_0} = \frac{2{,}2}{0{,}05} = 44. \qquad (3)$$
Tương tự, khi mắc $R$ lần lượt vào $2$ điểm $BD$, rồi $CD$, rồi $BC$ ta có:
$$g_2 + g_3 + (g_2 + g_3 + 1)(g_1 + r) = 44, \qquad (4)$$
$$g_3 + (g_1 + g_2 + r)(g_3 + 1) = 44, \qquad (5)$$
$$g_2 + (g_2 + 1)(g_1 + g_3 + r) = 44. \qquad (6)$$
Từ (3) và (5) suy ra:
$$g_2(g_1 - g_3) + r(g_1 - g_3) = 0 \implies g_1 = g_3. \qquad (7)$$
Từ (3) và (6) suy ra: $g_1 = g_2$ (8). Từ (3), (4), (7) và (8) tìm được: $r = 0$; $g_1 = g_2 = g_3 = 4\text{ (}\Omega\text{)}$.

*Nhận xét.* Ta thấy dữ kiện mắc $R$ vào $AC$ (hoặc $BD$) là thừa! — **Mai Anh**
