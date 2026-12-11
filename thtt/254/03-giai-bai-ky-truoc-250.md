---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/250 – T10/250 và L1/250 – L2/250)"
slug: "03-giai-bai-ky-truoc-250"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 254
month: "08"
year: 1998
magazine_pages: "3–10"
pages: "3–10"
lang: vi
permalink: /thtt/254/03-giai-bai-ky-truoc-250/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/250

**Đề bài.** Tìm tất cả các cặp số nguyên $(x, y)$ với $x > 1,\; y > 1$ sao cho $3x + 1$ chia hết cho $y$ đồng thời $3y + 1$ chia hết cho $x$.

**Lời giải** *(của bạn Đỗ Hải Minh, 7T3 Giảng Võ, Hà Nội)*

Dễ thấy $x \ne y$ vì $x > 1,\; y > 1$. Không giảm tổng quát giả sử $x > y$. Đặt $3y + 1 = px$. Vì $x > y \implies 3x > 3y + 1 = px \implies p < 3 \implies p \in \{1, 2\}$.

- Nếu $p = 1 \implies x = 3y + 1 \implies 3x + 1 = 9y + 4 \,\vdots\, y \implies 4 \,\vdots\, y \implies y \in \{2, 4\}$.
  - Nếu $y = 2 \implies x = 7$.
  - Nếu $y = 4 \implies x = 13$.
- Nếu $p = 2 \implies 2x = 3y + 1 \implies 2(3x + 1) = 6x + 2 = 3(3y + 1) + 2 = 9y + 5$.
  Vì $3x + 1 \,\vdots\, y \implies 9y + 5 \,\vdots\, y \implies y = 5 \implies x = 8$.

Vậy ta có các nghiệm là $(7, 2),\; (2, 7),\; (8, 5),\; (5, 8),\; (4, 13),\; (13, 4)$.

**Nhận xét.** Bài này được đông đảo các bạn tham gia giải và các bạn đều làm đúng. Do sơ suất đề bài thiếu chữ "nguyên". Đa số các bạn hiểu rằng khái niệm chia hết chỉ có nghĩa với tập số nguyên nên đã tự động sửa đúng. Nhưng cũng có lác đác vài bạn cho thêm các nghiệm hữu tỉ với cách hiểu là $3x + 1 \,\vdots\, y \iff 3x + 1 = ky$ với $k \in \mathbb{N}$.

*Nhiều bạn có lời giải tốt đến từ Bạc Liêu, Phú Thọ, Buôn Ma Thuột, Quảng Ngãi, Nam Định, Nghệ An, Thanh Hóa, TP. Hồ Chí Minh, Vĩnh Phúc, Hải Phòng, Thái Nguyên, Hà Nội, Ninh Bình, Hải Dương, Khánh Hòa...*

*(Đặng Hùng Thắng)*

## Bài T2/250

**Đề bài.** Chứng minh rằng tồn tại đa thức với các hệ số nguyên sao cho giá trị của đa thức này và giá trị của phân thức:
$$P = \frac{5t^2}{t^6 + t^5 - t^3 - 5t^2 - 4t + 1}$$
tại các nghiệm của phương trình $t^8 - 4t^4 + 1 = 0$ là bằng nhau.

**Lời giải** *(của Lê Nguyên Minh, 8A, Nhữ Bá Sĩ, Hoằng Hóa, Thanh Hóa)*

Ta có:
$$t^8 - 4t^4 + 1 = (t^6 + t^5 - t^3 - 5t^2 - 4t + 1)(t^2 - t + 1) + 5t.$$
Mà $t^2 - t + 1 > 0\;\forall t$. Vậy có:
$$P = \frac{5t^2(t^2 - t + 1)}{(t^6 + t^5 - t^3 - 5t^2 - 4t + 1)(t^2 - t + 1)} = \frac{5t^2(t^2 - t + 1)}{t^8 - 4t^4 + 1 - 5t}.$$
Như thế tại các nghiệm của phương trình $t^8 - 4t^4 + 1 = 0$ thì:
$$P = \frac{5t^2(t^2 - t + 1)}{-5t} = -t^3 + t^2 - t \quad \text{(đpcm)}.$$

*Nhiều bạn có lời giải tốt đến từ Thái Nguyên, Bắc Giang, Hải Phòng, Hải Dương, Ninh Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh, Bạc Liêu...*

*(Tố Nguyên)*

## Bài T3/250

**Đề bài.** Xét tất cả các tam thức bậc hai $f(x) = ax^2 + bx + c$ sao cho $a < b$ và $f(x) \ge 0$ với mọi $x$. Hỏi rằng biểu thức $\dfrac{a + b + c}{b - a}$ có thể nhận giá trị bé nhất bằng bao nhiêu?

**Lời giải.**

*Cách 1* *(của Nguyễn Anh Cường, $8_1$, trường Nguyễn An Ninh, Vũng Tàu và nhiều bạn)*

Vì $f(x) \ge 0\;\forall x$ nên:
$$\begin{cases} a > 0 \\ \Delta = b^2 - 4ac \le 0. \end{cases}$$
Từ đó $c \ge \dfrac{b^2}{4a}$. Vậy:
$$a + b + c \ge \frac{4a^2 + 4ab + b^2}{4a}.$$
Vì $a < b$ nên $b - a > 0$. Suy ra:
$$M = \frac{a + b + c}{b - a} \ge \frac{4a^2 + 4ab + b^2}{4a(b - a)} = \frac{(4a - b)^2}{4a(b - a)} + 3 \implies M \ge 3.$$
Đẳng thức xảy ra $\iff \begin{cases} c = \dfrac{b^2}{4a} \\ 4a = b \end{cases} \iff b = c = 4a$.

Vậy $M$ bé nhất là $3$ và lớp các tam thức bậc hai $f(x) = a(x + 2)^2,\; a > 0$ thỏa mãn tình huống này.

*Cách 2* *(của Nguyễn Thành Chung, Mai Nguyên Dũng — Thái Nguyên; Phùng Văn Thủy — Bắc Ninh; Nguyễn Sơn Tùng — Thanh Hóa; Trần Quang Vinh — Nam Định...)*

Vì $f(x) \ge 0\;\forall x$ nên $f(-2) \ge 0 \implies 4a - 2b + c \ge 0 \implies a + b + c \ge 3(b - a)$. Mà $b > a$ nên:
$$\frac{a + b + c}{b - a} \ge 3.$$
Xét $f(x) = x^2 + 4x + 4 = (x + 2)^2 \ge 0\;\forall x$. Khi đó $\dfrac{a + b + c}{b - a} = 3$. Vậy $\dfrac{a + b + c}{b - a}$ bé nhất là $3$.

**Nhận xét.**
1. Đa số các bạn giải theo một trong hai cách trên. Ở cách 1, ngoài phương pháp tách số hạng để đánh giá $M$, nhiều bạn còn sử dụng bất đẳng thức Cauchy.
2. Đúng $27$ bạn làm sai... như nhau! Các bạn nhận xét $f(1) \ge 0 \implies \dfrac{a + b + c}{b - a} \ge 0$ và kết luận ngay $\dfrac{a + b + c}{b - a}$ bé nhất là $0$. Các bạn có tìm nổi tam thức bậc hai $f(x) \ge 0\;\forall x,\; b > a$ mà $a + b + c = 0$ được không?
3. *Nhiều bạn có lời giải tốt và rõ ràng đến từ Bắc Ninh, Thanh Hóa, Đắc Lắc, Nghệ An, Hà Nam, Bạc Liêu, Đồng Nai, Hải Phòng, TP. Hồ Chí Minh, Bình Định, Hà Tĩnh, Hà Nội...*

*(Lê Thống Nhất)*

## Bài T4/250

**Đề bài.** Cho hai điểm cố định $B$ và $C$. Một điểm $A$ thay đổi trên một trong hai nửa mặt phẳng bờ $BC$ sao cho $A, B, C$ không thẳng hàng. Dựng hai tam giác vuông cân $ADB$ và $AEC$ với $DA = DB;\; EA = EC$ sao cho điểm $D$ nằm khác phía điểm $C$ đối với đường thẳng $AB$ và điểm $E$ nằm khác phía điểm $B$ đối với đường thẳng $AC$. Gọi $M$ là trung điểm của $DE$. Chứng minh rằng đường thẳng $AM$ luôn đi qua một điểm cố định.

**Lời giải** *(của Nguyễn Ngọc Hoàng — THCS Việt Trì, Phú Thọ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-03-t4-250.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/250">
  <figcaption>Hình vẽ Bài T4/250</figcaption>
</figure>

Lấy $N$ đối xứng với $A$ qua $M$. Dễ thấy tứ giác $AEND$ là hình bình hành (có thể suy biến).

Ta có:
$$\begin{cases} BD = DA = NE \\ DN = AE = EC \end{cases} \quad (1)$$
Lại có:
$$\angle NDB = 90^\circ - \angle NDA = 90^\circ - \angle AEN = \angle CEN \quad (2)$$
Từ $(1), (2)$ suy ra $\triangle BDN = \triangle NEC$, dẫn đến:
$$\begin{cases} BN = NC & (3) \\ \angle DNB = \angle ECN & (4). \end{cases}$$
Mặt khác $\begin{cases} AE \perp CE \\ DN \parallel AE \end{cases} \implies DN \perp CE$. Đặt $H = DN \cap CE$. Ta có:
$$\angle HNC + \angle HCN = 90^\circ \quad (5).$$
Từ $(4), (5)$ suy ra $\angle HNC + \angle DNB = 90^\circ \implies \angle BNC = 90^\circ \quad (6)$.

Từ $(3), (6)$ suy ra $\triangle BNC$ vuông cân tại $N \implies N$ cố định. Vậy $AM$ luôn đi qua điểm cố định $N$.

**Chú ý.** Trên đây ta vẽ hình và chứng minh bài toán trong trường hợp góc $A < 90^\circ$. Khi góc $A > 90^\circ$, góc $A = 90^\circ$ phép chứng minh vẫn còn hiệu lực với một vài thay đổi nhỏ.

**Nhận xét.**
1. Có gần $200$ bạn giải bài này. Đa số các bạn giải đúng. Ngoài cách giải trên nhiều bạn cho lời giải khác thông qua khái niệm tam giác đồng dạng.
2. Bạn Hà Quang Đạt (8J Trần Hưng Đạo, Quảng Ngãi) đã nhận xét: Có thể mở rộng bài toán bằng cách thay hai tam giác vuông cân $ADB$ và $AEC$ bằng hai tam giác đồng dạng $\triangle ADB \sim \triangle CEA$.
3. *Nhiều bạn có lời giải tốt đến từ Đắc Lắc, Hải Dương, Thái Nguyên, Hà Nội...*

*(Nguyễn Minh Hà)*

## Bài T5/250

**Đề bài.** Cho tam giác $ABC$ với $a > b > c$ nội tiếp đường tròn $(O)$. Đặt $x, y, z$ là các khoảng cách từ một điểm $M$ thuộc $(O)$ đến các cạnh tương ứng $BC, CA, BA$. Tìm vị trí của $M$ sao cho biểu thức $S = \dfrac{a}{x} + \dfrac{b}{y} + \dfrac{c}{z}$ đạt giá trị bé nhất có thể được.

**Lời giải** *(của Trần Đức Hiệu, 9I Hàn Thuyên, Nam Định)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-03-t5-250.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/250">
  <figcaption>Hình vẽ Bài T5/250</figcaption>
</figure>

Gọi $M$ là điểm thuộc cung $BC$; $H, I, J$ là chân đường vuông góc từ $M$ xuống $BC, CA, AB$. $K$ là điểm trên cung $\widehat{BAC}$ sao cho $\widehat{AB} = \widehat{CK}$, $MK$ cắt $BC$ tại $L$.

Ta có $\triangle BLM \sim \triangle ACM$ (g.g) nên $\dfrac{b}{y} = \dfrac{BL}{x} \quad (1)$.

$\triangle CLM \sim \triangle ABM$ nên $\dfrac{c}{z} = \dfrac{CL}{x} \quad (2)$.

Từ $(1)$ và $(2)$ ta suy ra:
$$S = \frac{a}{x} + \frac{b}{y} + \frac{c}{z} = \frac{2a}{x}.$$

Do đó $S$ nhỏ nhất khi và chỉ khi $x$ lớn nhất. Vậy $M$ là điểm chính giữa cung $BC$, khi đó $S = S_a = 4\operatorname{cotg}\dfrac{A}{2}$.

Nếu $M$ thuộc cung $AC$ tương tự ta có $M$ là điểm chính giữa cung $AC$ và $S_b = 4\operatorname{cotg}\dfrac{B}{2}$.

Nếu $M$ thuộc cung $AB$ thì $M$ là điểm chính giữa cung $AB$ và $S_c = 4\operatorname{cotg}\dfrac{C}{2}$. So sánh $3$ giá trị $\operatorname{cotg}\dfrac{A}{2},\; \operatorname{cotg}\dfrac{B}{2},\; \operatorname{cotg}\dfrac{C}{2}$ ta có $S_{\min} = \dfrac{2a}{m}$ ($m$ là khoảng cách từ điểm chính giữa $\widehat{BC}$ tới cạnh $BC$) khi $M$ là điểm chính giữa cung $BC$.

*Nhiều bạn giải tốt bài này đến từ Thái Nguyên, Vĩnh Phúc, Hải Dương, Hà Nội, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định, Khánh Hòa, Đắc Lắc, Đồng Nai...*

*(Vũ Kim Thủy)*

## Bài T6/250

**Đề bài.** Cho số nguyên dương $m$. Chứng minh rằng tồn tại các số nguyên $a, b$ thỏa mãn đồng thời các điều kiện: $|a| \le m,\; |b| \le m$ và $0 < a + b\sqrt{2} \le \dfrac{1 + \sqrt{2}}{m + 2}$.

**Lời giải** *(của nhiều bạn)*

Đặt $f(x, y) = x + y\sqrt{2}$. Xét tập hợp:
$$S = \{f(x, y) \mid x, y \in \mathbb{Z} \text{ và } 0 \le x \le m,\; 0 \le y \le m\}.$$

Dễ thấy:
1. Với $x, y, x', y' \in \mathbb{Z}$ thì $f(x, y) = f(x', y') \iff x = x'$ và $y = y'$. Suy ra $|S| = (m + 1)^2 = m^2 + 2m + 1 \quad (1)$.
2. Với $f(x, y) \in S$ thì $0 \le f(x, y) \le (\sqrt{2} + 1)m$. Vì thế khi chia đoạn $[0, (\sqrt{2} + 1)m]$ thành $m^2 + 2m$ đoạn nhỏ bằng nhau thì từ $(1)$, theo nguyên lí Dirichlet, suy ra phải tồn tại $f(a_1, b_1),\; f(a_2, b_2) \in S$ và $f(a_1, b_1) \ne f(a_2, b_2)$ mà $f(a_1, b_1),\; f(a_2, b_2)$ thuộc cùng một đoạn nhỏ. Không mất tổng quát, giả sử $f(a_1, b_1) < f(a_2, b_2)$.

Do độ dài của mỗi đoạn nhỏ bằng:
$$\frac{(\sqrt{2} + 1)m}{m^2 + 2m} = \frac{\sqrt{2} + 1}{m + 2}$$
nên:
$$0 < f(a_2, b_2) - f(a_1, b_1) \le \frac{1 + \sqrt{2}}{m + 2},$$
hay:
$$0 < (a_2 - a_1) + (b_2 - b_1)\sqrt{2} \le \frac{1 + \sqrt{2}}{m + 2}.$$

Vì thế, chọn $a = a_2 - a_1,\; b = b_2 - b_1$, thì $a, b \in \mathbb{Z}$ và $0 < a + b\sqrt{2} \le \dfrac{1 + \sqrt{2}}{m + 2}$. Hơn nữa, do $0 \le a_1, a_2, b_1, b_2 \le m$ nên $|a| \le m,\; |b| \le m$ (đpcm).

**Nhận xét.**
1. Trong phần đề bài in bằng tiếng Anh tại trang 12 của Tạp chí TH&TT số 4 (250)/1998, điều kiện $0 < a + b\sqrt{2} \le \dfrac{1 + \sqrt{2}}{m + 2}$ đã bị in nhầm thành $0 < a + b\sqrt{2} \le \dfrac{1 + \sqrt{2}}{m + \sqrt{2}}$. Vì thế có một số bạn đã giải bài toán với đề bài như đã in bằng tiếng Anh và khẳng định rằng đề bài in bằng tiếng Việt không đúng, chí ít với $m = 1$. Khẳng định của bạn sai, vì với $m = 1$ ta có thể chọn $a = -1,\; b = 1$.
2. Bằng cách dựa vào hai kết quả:
   - *Kết quả 1:* $\forall m \in \mathbb{N}^*$ luôn $\exists n \in \mathbb{N}^*$ sao cho $(\sqrt{2} + 1)^n - 2 < m < (\sqrt{2} + 1)^{n+1} - 2$.
   - *Kết quả 2:* $\forall n \in \mathbb{N}^*$ luôn $\exists a, b \in \mathbb{Z}$ sao cho $(\sqrt{2} + 1)^n = a + b\sqrt{2}$ và $(\sqrt{2} - 1)^n = |a| + |b|\sqrt{2}$ *(chính xác là $(\sqrt{2}-1)^n = (-1)^n(a - b\sqrt{2})$)*.
   Một số bạn đã đề xuất một lời giải khác, với lời giải đã trình bày ở trên, khá ngắn gọn cho bài toán.
3. Một số bạn đã chỉ ra sự tồn tại của $a, b$ bằng cách giải hệ bất phương trình $|a| \le m,\; |b| \le m$ và $0 < a + b\sqrt{2} \le \dfrac{1 + \sqrt{2}}{m + 2}$. Tất cả các bạn này đều cho lời giải sai. Ngoài ra, một số bạn khác cũng cho lời giải sai do hoặc không hiểu đề bài hoặc không chú ý tới điều kiện $a, b \in \mathbb{Z}$ (chẳng hạn, có bạn đã chọn $a = b = \dfrac{1}{m + 2}$ hay có bạn đã chọn $a = 0, 1;\; b = 0, 2, \dots$).
4. *Nhiều bạn có lời giải tốt hơn cả đến từ Hà Nội, Hà Tây, Vĩnh Phúc, Thanh Hóa...*

*(Nguyễn Khắc Minh)*

## Bài T7/250

**Đề bài.** Cho $a, b, c$ là ba số thực dương. Chứng minh bất đẳng thức:
$$\frac{1}{2} + \frac{a^2 + b^2 + c^2}{ab + bc + ca} \ge \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge 2 - \frac{1}{2}\cdot\frac{ab + bc + ca}{a^2 + b^2 + c^2}.$$

**Lời giải.**

*Cách 1* *(của nhiều bạn)*

Vì $a, b, c > 0$ nên:
$$\frac{1}{a} + \frac{1}{b} \ge \frac{4}{a + b};\quad \frac{1}{b} + \frac{1}{c} \ge \frac{4}{b + c};\quad \frac{1}{c} + \frac{1}{a} \ge \frac{4}{c + a}.$$
Cộng theo vế $3$ bất đẳng thức vừa nêu rồi chia cả $2$ vế của bất đẳng thức nhận được cho $2$ ta sẽ có:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge 2\left(\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a}\right)$$
$$\iff ab + bc + ca \ge 2abc\left(\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a}\right)$$
$$\iff ab + bc + ca + 2(a^2 + b^2 + c^2) \ge 2\left(a^2 + b^2 + c^2 + \frac{abc}{a + b} + \frac{abc}{b + c} + \frac{abc}{c + a}\right)$$
$$= 2\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right)(ab + bc + ca)$$
$$\iff \frac{1}{2} + \frac{a^2 + b^2 + c^2}{ab + bc + ca} \ge \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \quad \text{(đpcm)}.$$
Dấu "$=$" xảy ra $\iff a = b = c$.

Áp dụng bất đẳng thức Bunhiacôpxki cho $2$ bộ $3$ số $\left(\dfrac{\sqrt{a}}{\sqrt{b + c}},\; \dfrac{\sqrt{b}}{\sqrt{c + a}},\; \dfrac{\sqrt{c}}{\sqrt{a + b}}\right)$ và $\left(\sqrt{a(b + c)},\; \sqrt{b(c + a)},\; \sqrt{c(a + b)}\right)$ ta được:
$$(a + b + c)^2 \le \left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right)\big[a(b + c) + b(c + a) + c(a + b)\big]$$
$$\iff \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{(a + b + c)^2}{2(ab + bc + ca)} = 1 + \frac{a^2 + b^2 + c^2}{2(ab + bc + ca)}$$
$$= 1 + \frac{1}{2}\left(\frac{a^2 + b^2 + c^2}{ab + bc + ca} + \frac{ab + bc + ca}{a^2 + b^2 + c^2}\right) - \frac{1}{2}\cdot\frac{ab + bc + ca}{a^2 + b^2 + c^2} \quad (1).$$
Mà $\dfrac{1}{2}\left(\dfrac{a^2 + b^2 + c^2}{ab + bc + ca} + \dfrac{ab + bc + ca}{a^2 + b^2 + c^2}\right) \ge 1$, nên từ $(1)$ ta được:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge 2 - \frac{1}{2}\cdot\frac{ab + bc + ca}{a^2 + b^2 + c^2} \quad \text{(đpcm)}.$$
Dấu "$=$" xảy ra $\iff a = b = c$.

*Cách 2* *(của Đinh Thanh Thường, 9A THCS Nguyễn Trãi, Tân Kì, Nghệ An)*

Ta có:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} = \frac{3}{2} + \frac{1}{2}\left(\frac{a + b}{b + c} + \frac{b + c}{a + b} - 2\right) + \frac{1}{2}\left(\frac{a + b}{c + a} + \frac{c + a}{a + b} - 2\right) + \frac{1}{2}\left(\frac{c + b}{a + c} + \frac{a + c}{c + b} - 2\right)$$
$$= \frac{3}{2} + \frac{1}{2}\left[\frac{(a - c)^2}{(b + c)(a + b)} + \frac{(b - c)^2}{(c + a)(a + b)} + \frac{(b - a)^2}{(a + c)(c + b)}\right] = \frac{3}{2} + \frac{1}{2}T \quad (2).$$

Dễ thấy $2(a^2 + b^2 + c^2) > ab + bc + ca + c^2 = (a + c)(b + c) > ab + bc + ca$. Suy ra:
$$\frac{(a - b)^2}{ab + bc + ca} \ge \frac{(a - b)^2}{(a + c)(b + c)} \ge \frac{(a - b)^2}{2(a^2 + b^2 + c^2)} \quad (3).$$
Một cách tương tự, ta cũng có:
$$\frac{(b - c)^2}{ab + bc + ca} \ge \frac{(b - c)^2}{(a + b)(b + c)} \ge \frac{(b - c)^2}{2(a^2 + b^2 + c^2)} \quad (4),$$
$$\frac{(c - a)^2}{ab + bc + ca} \ge \frac{(c - a)^2}{(a + b)(c + b)} \ge \frac{(c - a)^2}{2(a^2 + b^2 + c^2)} \quad (5).$$
*(Lưu ý ở (4), (5) mẫu số tương ứng là $(a+b)(c+a)$ và $(b+c)(a+b)$ theo biểu thức $T$.)*

Cộng theo vế các bất đẳng thức kép $(3), (4), (5)$ ta được:
$$2\frac{a^2 + b^2 + c^2}{ab + bc + ca} - 2 \ge T \ge 1 - \frac{ab + bc + ca}{a^2 + b^2 + c^2}$$
$$\iff \frac{1}{2} + \frac{a^2 + b^2 + c^2}{ab + bc + ca} \ge \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge 2 - \frac{1}{2}\cdot\frac{ab + bc + ca}{a^2 + b^2 + c^2} \quad (\text{do } (2)).$$
Dấu "$=$" ở mỗi bất đẳng thức xảy ra $\iff (a - b)^2 = (b - c)^2 = (c - a)^2 = 0 \iff a = b = c$.

**Nhận xét.**
1. Trong số $210$ lời giải gửi đến của các bạn, có $9$ bạn cho lời giải sai và $14$ bạn chứng minh sai bất đẳng thức:
   $$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge 2 - \frac{1}{2}\cdot\frac{ab + bc + ca}{a^2 + b^2 + c^2}.$$
   Phần lớn trong số $23$ bạn vừa nêu đã mắc phải ít nhất một trong các sai lầm sau:
   - *Sai lầm 1:* Nếu $A \ge B$ thì $A \ge C \iff C \ge B$.
   - *Sai lầm 2:* Nếu $A \ge C$ và $B \ge C$ suy ra $A \ge B$.
   - *Sai lầm 3:* Từ $A \ge B > 0$ và $C \ge D$ suy ra $A - C \ge B - D$.
   - *Sai lầm 4:* Từ $A \ge B > 0$ và $C \ge D > 0$ suy ra $\dfrac{A}{C} \ge \dfrac{B}{D}$.
   - *Sai lầm 5:* Từ $A \ge B$ suy ra $A \cdot C \ge B \cdot C\;\forall C$.

2. Một số bạn đã đề xuất và chứng minh một số bài toán khái quát của bài đã ra. Tất cả các bài toán đó có thể phát biểu dưới dạng:

   **Bài toán khái quát.** Cho $n \in \mathbb{N}^*,\; n \ge 3$ và cho $n$ số thực dương $a_1, a_2, \dots, a_n$ (với $S = \sum_{i=1}^n a_i$). Chứng minh rằng:
   1) $\dfrac{n - 2}{n - 1} + \dfrac{\sum_{i=1}^n a_i^2}{\sum_{1 \le i < j \le n} a_i a_j} \ge \displaystyle\sum_{i=1}^n \frac{a_i}{S - a_i} \ge \frac{2}{n - 1} + 1 - \frac{2}{(n - 1)^2}\cdot\frac{\sum_{1 \le i < j \le n} a_i a_j}{\sum_{i=1}^n a_i^2}$.
   2) $\dfrac{n - 2}{n - 1} + \dfrac{2\sum_{i=1}^n a_i^2}{\sum_{i=1}^n a_i(S - a_i)} \ge \displaystyle\sum_{i=1}^n \frac{a_i}{S - a_i} \ge 2 - \frac{1}{4}\cdot\frac{\sum_{i=1}^n a_i(S - a_i)}{\sum_{i=1}^n a_i^2}$ *(với $n=3$ cho bất đẳng thức gốc)*.

*(Nguyễn Khắc Minh)*

## Bài T8/250

**Đề bài.** Tìm tất cả các đa thức với hệ số thực $f(x)$ mà $\cos f(x),\; x \in \mathbb{R}$ là hàm số tuần hoàn.

**Lời giải.**

*Cách 1.* Giả sử $f(x)$ là đa thức sao cho $\cos f(x)$ là hàm tuần hoàn. Kí hiệu $T$ là chu kì của $\cos f(x)$. Ta có:
$$\cos f(x) = \cos f(x + T).$$
Do đó, với mỗi $x \in \mathbb{R}$ ta có:
$$\left[\begin{aligned} \frac{f(x) + f(x + T)}{\pi} &\in \mathbb{Z} \\ \frac{f(x) - f(x + T)}{\pi} &\in \mathbb{Z}. \end{aligned}\right.$$
Xét các đa thức:
$$\varphi_1(x) = \frac{f(x) + f(x + T)}{\pi},\qquad \varphi_2(x) = \frac{f(x) - f(x + T)}{\pi}.$$
Chọn $x_0 \in \mathbb{R}$. Có hai khả năng:
1. $\varphi_1(x_0) \notin \mathbb{Z}$. Khi đó tồn tại lân cận $(x_0 - \varepsilon, x_0 + \varepsilon)$ sao cho $\varphi_1(x) \notin \mathbb{Z}$ với mọi $x \in (x_0 - \varepsilon, x_0 + \varepsilon)$. Do đó ta phải có $\varphi_2(x) \in \mathbb{Z}$ với mọi $x \in (x_0 - \varepsilon, x_0 + \varepsilon)$. Từ đó suy ra $\varphi_2(x) \equiv C$. Vậy $f(x)$ là đa thức bậc nhất hoặc bậc không.
2. $\varphi_2(x_0) \notin \mathbb{Z}$. Cũng lập luận như trên ta đi đến $\varphi_1(x) \equiv C$. Vậy $f(x) \equiv C$.

Dễ nhận thấy rằng nếu $f(x) = ax + b$ hoặc $f(x) = C$ thì $\cos f(x)$ là hàm tuần hoàn.

*Cách 2.* Rõ ràng nếu $\deg f \le 1$ thì $\cos f(x)$ là hàm tuần hoàn. Xét trường hợp $\deg f \ge 2$. Nếu $\cos f(x)$ là hàm tuần hoàn thì $g(x) = (\cos f(x))' = -f'(x)\sin f(x)$ cũng là hàm liên tục và tuần hoàn trên $\mathbb{R}$.

Do $\lim_{x \to \infty} |f(x)| = +\infty$ và $f(x)$ là đa thức nên $\exists$ dãy tăng $\{x_n\},\; x_n \to \infty$ sao cho:
$$|f(x_n)| = \frac{\pi}{2} + 2k_n\pi;\quad k_n \in \mathbb{Z}.$$
Khi đó $\lim_{n \to \infty} |g(x_n)| = \lim_{n \to \infty} |f'(x_n)| = +\infty$, trái với giả thiết $g(x)$ là hàm liên tục và tuần hoàn trên $\mathbb{R}$.

*Các bạn có lời giải tốt: Vũ Văn Tâm (Hải Dương), Đỗ Quang Dương (Hòa Bình), Đinh Khánh Hà, Nguyễn Minh Công, Nguyễn Đức Mạnh (Hà Nội).*

*(Nguyễn Văn Mậu)*

## Bài T9/250

**Đề bài.** Giả sử tam giác $ABC$ thỏa mãn điều kiện: $\operatorname{cotg} A,\; \operatorname{cotg} B,\; \operatorname{cotg} C$ lập thành một cấp số cộng. Chứng minh rằng $\angle GAC = \angle GBA$, trong đó $G$ là trọng tâm tam giác $ABC$.

**Lời giải** *(của Vũ Thái Hòa, 10A, ĐHSP Hà Nội)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-03-t9-250.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T9/250">
  <figcaption>Hình vẽ Bài T9/250</figcaption>
</figure>

Theo giả thiết:
$$\operatorname{cotg} A + \operatorname{cotg} C = 2\operatorname{cotg} B$$
$$\implies \frac{b^2 + c^2 - a^2}{4S(ABC)} + \frac{a^2 + b^2 - c^2}{4S(ABC)} = 2\cdot\frac{c^2 + a^2 - b^2}{4S(ABC)}$$
$$\implies 2b^2 = 2(c^2 + a^2 - b^2) \implies 3b^2 = 2(c^2 + a^2) - b^2 \implies 3b^2 = 4m_b^2$$
$$\implies \left(\frac{b}{2}\right)^2 = \frac{m_b}{3}\cdot m_b \quad (1).$$

Đặt $N = BG \cap AC$. Từ $(1)$ ta có:
$$NA^2 = NG \cdot NB \implies \frac{NA}{NG} = \frac{NB}{NA} \implies \triangle NAG \sim \triangle NBA \implies \angle GAC = \angle GBA.$$

**Nhận xét.**
1. Có trên $200$ bạn giải bài này, tất cả đều giải đúng. Tuy nhiên, một số bạn giải quá dài.
2. Ngoài cách giải trên một số bạn cho những lời giải thuần túy lượng giác, thông qua các biến đổi sau:
   - $\operatorname{cotg} A + \operatorname{cotg} C = 2\operatorname{cotg} B \iff a^2 + c^2 = 2b^2$.
   - $\angle GBA = \angle GAC \iff \operatorname{cotg} GBA = \operatorname{cotg} GAC$.
   - $\angle GBA = \angle GAC \iff \cos GBA = \cos GAC$ (hoặc $\sin\angle GBA = \sin\angle GAC$).
3. Bạn Kim Đình Thái (8B PTCS Yên Lạc, Vĩnh Phúc) đã cho một lời giải chỉ dùng các kiến thức hình học của học sinh PTCS. Tuy nhiên, chứng minh của bạn chỉ đúng trong trường hợp tam giác $ABC$ nhọn.
4. Bạn Cao Thế Thụ (11A PTTH chuyên Vĩnh Phúc) đã đưa ra nhận xét: $\operatorname{cotg} A + \operatorname{cotg} C = 2\operatorname{cotg} B \iff \angle GAC = \angle GBA$. Nhận xét của bạn đúng. Xin nêu tiếp một loạt các điều kiện tương đương để bạn tham khảo:
   $$\operatorname{cotg} A + \operatorname{cotg} C = 2\operatorname{cotg} B \iff \angle GAC = \angle GBA \iff a^2 + c^2 = 2b^2$$
   $$\iff \begin{cases} m_a = \dfrac{\sqrt{3}}{2}c \\ m_b = \dfrac{\sqrt{3}}{2}b \\ m_c = \dfrac{\sqrt{3}}{2}a \end{cases} \iff \begin{cases} m_a + m_b + m_c = \dfrac{\sqrt{3}}{2}(a + b + c) \\ \min\{a, b, c\} \le b \le \max\{a, b, c\}. \end{cases}$$
5. *Nhiều bạn có lời giải tốt đến từ Đắc Lắc, Hà Nội, Quảng Ninh, Thái Bình, Đà Nẵng, Hải Dương...*

*(Nguyễn Minh Hà)*

## Bài T10/250

**Đề bài.** Hai tứ diện $ABCD$ và $A'B'C'D'$ sắp đặt ở trong không gian sao cho:
$$AB'^2 + BC'^2 + CD'^2 + DA'^2 = A'B^2 + B'C^2 + C'D^2 + D'A^2.$$
Chứng minh rằng nếu các mặt phẳng $\alpha, \beta, \gamma, \delta$ lần lượt đi qua $A, B, C, D$ và vuông góc với các đường thẳng $A'B', B'C', C'D', D'A'$ mà đồng quy thì các mặt phẳng $\alpha', \beta', \gamma', \delta'$ lần lượt đi qua $A', B', C', D'$ và vuông góc với các đường thẳng $AB, BC, CD, DA$ cũng đồng quy.

**Lời giải** *(vắn tắt)*

Ta đã biết một quỹ tích cơ bản: Mặt phẳng $\pi$ vuông góc với đoạn thẳng $PQ$ ở điểm $H$ là quỹ tích những điểm $M$ sao cho $MP^2 - MQ^2 = HP^2 - HQ^2 = k$ ($\text{const}$).

Nếu $\alpha, \beta, \gamma, \delta$ đồng quy tại $O$ thì:
$$\begin{aligned}
AA'^2 - AB'^2 &= OA'^2 - OB'^2 \\
BB'^2 - BC'^2 &= OB'^2 - OC'^2 \\
CC'^2 - CD'^2 &= OC'^2 - OD'^2 \\
DD'^2 - DA'^2 &= OD'^2 - OA'^2.
\end{aligned}$$
Suy ra:
$$AB'^2 + BC'^2 + CD'^2 + DA'^2 = AA'^2 + BB'^2 + CC'^2 + DD'^2 \quad (*).$$
Ta chứng minh được rằng đảo lại nếu có $(*)$ thì $\alpha, \beta, \gamma, \delta$ đồng quy.

Từ $(*)$ và giả thiết $AB'^2 + BC'^2 + CD'^2 + DA'^2 = A'B^2 + B'C^2 + C'D^2 + D'A^2$ ta được:
$$A'B^2 + B'C^2 + C'D^2 + D'A^2 = A'A^2 + B'B^2 + C'C^2 + D'D^2 \quad (**).$$
Theo chứng minh trên thì $(**)$ chứng tỏ rằng $\alpha', \beta', \gamma', \delta'$ cũng đồng quy.

*Nhiều bạn giải tốt bài này đến từ Yên Bái, Hòa Bình, Vĩnh Phúc, Hà Tây, Hải Dương, Hà Nội, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Trị, Thừa Thiên - Huế, Khánh Hòa, Đắc Lắc, Lâm Đồng, Vĩnh Long...*

*(VKT)*

## Bài L1/250

**Đề bài.** Hai trọng vật nối với nhau bằng một dây cáp không dãn, dài $l$. Tại thời điểm ban đầu trọng vật $m_0$ được ném từ mặt phẳng $AB$ với vận tốc đầu $\vec{v}_0$ hướng thẳng đứng lên trên (hình vẽ). Hỏi độ cao cực đại $h$ mà $m_0$ có thể đạt tới? Giả sử rằng cáp có khối lượng không đáng kể và không bị đứt.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-03-l1-250.svg' | relative_url }}" alt="Hình vẽ Bài L1/250">
  <figcaption>Hình vẽ Bài L1/250</figcaption>
</figure>

**Hướng dẫn giải.**

- **Trường hợp 1.** Nếu $v_0^2 \le 2gl$ thì dây cáp không bị căng và độ cao đạt được là:
  $$H = \frac{v_0^2}{2g} \le l.$$
- **Trường hợp 2.** Nếu $v_0^2 > 2gl$ thì ngay trước lúc dây cáp bị căng, khối lượng $m_0$ đã có một vận tốc $v_1 = \sqrt{v_0^2 - 2gl}$. Dây cáp căng đột ngột nên lực căng $T \gg (m_1 + m_0)g$, khối lượng $m_1$ có vận tốc $v$, khối lượng $m_0$ bất thình lình cũng có vận tốc $v$.

Áp dụng định luật bảo toàn động lượng:
$$m_0 v_1 = (m_0 + m_1)v \implies v = \frac{m_0 v_1}{m_0 + m_1}.$$
Hệ vật sau đó lên được độ cao $\Delta h = \dfrac{v^2}{2g}$. Cuối cùng:
$$h_{\max} = l + \Delta h = l + \frac{v^2}{2g} = l + \left(\frac{m_0}{m_0 + m_1}\right)^2\left(\frac{v_0^2 - 2gl}{2g}\right).$$

*Nhiều em có lời giải đầy đủ và đúng đến từ Nghệ An, Vĩnh Long, Hà Tây, Thanh Hóa, Hải Phòng, Hà Nội, Đồng Nai, Nam Định, Vĩnh Phúc...*

*(Mai Anh)*

## Bài L2/250

**Đề bài.** Thanh dẫn (có chiều dài $l$ và khối lượng $m$) được treo bằng hai thanh cứng (có chiều dài $h$ và khối lượng không đáng kể) có thể quay tự do xung quanh một trục nằm ngang (hình vẽ). Khung nói trên nằm trong từ trường đều có véctơ cảm ứng từ hướng thẳng đứng lên trên. Người ta cho một dòng điện $I_0$ chạy qua khung dây trong một thời gian rất ngắn $t$. Hãy xác định độ lệch cực đại của khung khỏi mặt phẳng thẳng đứng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/figures/fig-03-l2-250.svg' | relative_url }}" alt="Hình vẽ Bài L2/250">
  <figcaption>Hình vẽ Bài L2/250</figcaption>
</figure>

**Hướng dẫn giải.**

Lực tác dụng lên khung trong thời gian $t$: $F = I_0 B l$. Sau thời gian đó khung có động lượng $p = \Delta p = mv = Ft = I_0 B l t$ và do đó nó có động năng:
$$W_{\text{đ}} = \frac{mv^2}{2} = \frac{I_0^2 B^2 l^2 t^2}{2m}.$$
Góc lệch cực đại $\alpha_{\max}$ của khung tính từ định luật bảo toàn cơ năng:
$$W_{\text{đ}} = W_t = mgh(1 - \cos\alpha_{\max}).$$
Suy ra:
$$\sin\left(\frac{\alpha_{\max}}{2}\right) = \frac{I_0 B l t}{2m\sqrt{gh}}.$$

*Nhiều em có lời giải đúng đến từ Hà Tĩnh, Quảng Bình, Quảng Ngãi, Quảng Trị, Hà Nội, Đắc Lắc, Ninh Bình, Long An, Vĩnh Phúc, Phú Thọ, Nam Định, Đà Nẵng, Hải Phòng, TP. Hồ Chí Minh, Nghệ An, Hải Dương...*

*(Mai Anh)*
