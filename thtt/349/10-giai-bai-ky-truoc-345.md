---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 345) & Đọc lại cho đúng"
slug: "10-giai-bai-ky-truoc-345"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 349
month: "07"
year: 2006
magazine_pages: "18–28"
pages: "18–28"
lang: vi
permalink: /thtt/349/10-giai-bai-ky-truoc-345/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/345

*Cho $A = \left(1 - \dfrac{1}{1 + 2}\right)\left(1 - \dfrac{1}{1 + 2 + 3}\right)\cdots\left(1 - \dfrac{1}{1 + 2 + 3 + \dots + n}\right)$ là tích của $n - 1$ thừa số và $B = \dfrac{n + 2}{n}$. Tính $\dfrac{A}{B}$.*

**Lời giải.** Ta có $1 + 2 + \dots + k = \dfrac{k(k + 1)}{2}$, do đó:

$$1 - \frac{1}{1 + 2 + \dots + k} = 1 - \frac{2}{k(k + 1)} = \frac{k^2 + k - 2}{k(k + 1)} = \frac{(k - 1)(k + 2)}{k(k + 1)}.$$

Áp dụng cho $k = 2, 3, \dots, n$:

$$A = \frac{1 \cdot 4}{2 \cdot 3} \cdot \frac{2 \cdot 5}{3 \cdot 4} \cdots \frac{(n - 2)(n + 1)}{(n - 1)n} \cdot \frac{(n - 1)(n + 2)}{n(n + 1)} = \frac{1 \cdot 2 \cdots (n - 1)}{2 \cdot 3 \cdots n} \cdot \frac{4 \cdot 5 \cdots (n + 2)}{3 \cdot 4 \cdots (n + 1)} = \frac{n + 2}{3n}.$$

Suy ra $\dfrac{A}{B} = \dfrac{n + 2}{3n} \cdot \dfrac{n}{n + 2} = \dfrac{1}{3}$. $\square$

*Nhận xét (Việt Hải):* Đa số bạn đọc giải theo cách trên; nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Hà Tây, Nam Định, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Quảng Ngãi, Bà Rịa – Vũng Tàu, Đồng Nai trình bày rất rõ ràng.

### Bài T2/345

*Cho tam giác $ABC$ cân tại $A$. Lấy điểm $O$ trong tam giác sao cho $\widehat{AOB} < \widehat{AOC}$. So sánh độ dài của $OB$ và $OC$.*

**Lời giải.** Kẻ đường cao $AH$. Nếu $O \in AH$ thì $OB = OC$ và $\widehat{AOB} = \widehat{AOC}$, trái giả thiết.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gbkt-t2-345.svg' | relative_url }}" alt="Tam giác cân ABC với đường cao AH và điểm O bên trong">
</figure>

Giả sử tia $AO$ nằm trong góc $\widehat{BAH}$ và $CO$ cắt $AH$ tại $M$. Nối $BM$, ta có $OC = OM + MC = OM + MB > OB$, suy ra $\widehat{OCB} < \widehat{OBC}$. Do đó:

$$\widehat{ACO} = \widehat{ACB} - \widehat{OCB} > \widehat{ABC} - \widehat{OBC} = \widehat{ABO} \qquad (1).$$

Lại có $\widehat{CAO} > \widehat{CAH} = \widehat{BAH} > \widehat{BAO} \quad (2)$. Từ $(1)$ và $(2)$ suy ra:

$$\widehat{AOB} = 180^\circ - (\widehat{ABO} + \widehat{BAO}) > 180^\circ - (\widehat{ACO} + \widehat{CAO}) = \widehat{AOC},$$

trái giả thiết. Vậy tia $AO$ phải nằm trong góc $\widehat{CAH}$, và lập luận tương tự cho $OB > OC$. Tóm lại $\widehat{AOB} < \widehat{AOC} \Leftrightarrow OB > OC$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Nhiều bạn dựng $\triangle ABE = \triangle ACO$ ($E$ khác phía $O$ đối với $AB$), nhưng cần chứng minh thêm tia $EO$ nằm giữa $EA, EB$ nhờ $\widehat{AOE} = \widehat{ACB} < \widehat{AOB}$. Các bạn có lời giải ngắn gọn đến từ Hưng Yên, Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Tây, Hà Nội, Hải Phòng, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh, Đồng Nai.

### Bài T3/345

*Tìm các số $x$ sao cho $A = \dfrac{\sqrt{x}}{x\sqrt{x} - 3\sqrt{x} + 3}$ là số nguyên.*

**Lời giải.** Điều kiện $x \ge 0$.
- Với $x = 0$: $A = 0 \in \mathbb{Z}$ (thỏa mãn).
- Với $x > 0$: chia tử và mẫu cho $\sqrt{x}$ được $A = \dfrac{1}{x - 3 + \dfrac{3}{\sqrt{x}}}$. Áp dụng BĐT Cauchy cho ba số dương:

$$x + \frac{3}{\sqrt{x}} = x + \frac{3}{2\sqrt{x}} + \frac{3}{2\sqrt{x}} \ge 3\sqrt[3]{x \cdot \frac{3}{2\sqrt{x}} \cdot \frac{3}{2\sqrt{x}}} = 3\sqrt[3]{\frac{9}{4}} > 3{,}9.$$

Suy ra $x + \dfrac{3}{\sqrt{x}} - 3 > 0{,}9$, dẫn tới $0 < A < \dfrac{1}{0{,}9} < 2$. Vì $A \in \mathbb{Z}$ nên $A = 1$, hay $x\sqrt{x} - 4\sqrt{x} + 3 = 0$.

Đặt $t = \sqrt{x} > 0$, phương trình là $t^3 - 4t + 3 = 0 \Leftrightarrow (t - 1)(t^2 + t - 3) = 0$.
- $t = 1 \Rightarrow x = 1$.
- $t^2 + t - 3 = 0$ ($t > 0$) $\Rightarrow t = \dfrac{-1 + \sqrt{13}}{2} \Rightarrow x = t^2 = \dfrac{7 - \sqrt{13}}{2}$.

Vậy các giá trị cần tìm là $x = 0$, $x = 1$, $x = \dfrac{7 - \sqrt{13}}{2}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Nhiều bạn nhầm rằng $A$ nguyên chỉ khi $x - 3 + \dfrac{3}{\sqrt{x}}$ là ước của $1$, hoặc $\sqrt{x}$ nguyên; nghiệm vô tỉ $x = \dfrac{7 - \sqrt{13}}{2}$ bác bỏ suy luận đó. Nhiều bạn ở Lạng Sơn, Phú Thọ, Bắc Giang, Hà Tây, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Bình, Đà Nẵng, Đắk Lắk giải tốt.

### Bài T4/345

*Cho $x, y \in \left[0; \dfrac{\sqrt{2}}{2}\right]$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{x}{1 + y^2} + \dfrac{y}{1 + x^2}$.*

**Lời giải.** Ta viết $P = \dfrac{x + y + x^3 + y^3}{(1 + x^2)(1 + y^2)}$. Do $0 \le x, y \le \dfrac{\sqrt{2}}{2}$ nên:

$$\left(\frac{\sqrt{2}}{2} - x\right)\left(\frac{\sqrt{2}}{2} - y\right) \ge 0 \Rightarrow x + y \le \frac{\sqrt{2}}{2} + \sqrt{2}xy \qquad (1),$$

$$x^3 + y^3 \le \frac{\sqrt{2}}{2}(x^2 + y^2) \qquad (2).$$

Theo BĐT Cauchy:

$$xy \le x^2 y^2 + \frac{1}{4} \Rightarrow \frac{2\sqrt{2}}{3}xy \le \frac{2\sqrt{2}}{3}\left(x^2 y^2 + \frac{1}{4}\right) \qquad (3),$$

$$xy \le \frac{x^2 + y^2}{2} \Rightarrow \frac{\sqrt{2}}{3}xy \le \frac{\sqrt{2}}{6}(x^2 + y^2) \qquad (4).$$

Từ $(1), (2), (3), (4)$ suy ra:

$$x + y + x^3 + y^3 \le \frac{\sqrt{2}}{2} + \frac{2\sqrt{2}}{3}\left(x^2 y^2 + \frac{1}{4}\right) + \frac{\sqrt{2}}{6}(x^2 + y^2) + \frac{\sqrt{2}}{2}(x^2 + y^2) = \frac{2\sqrt{2}}{3}(1 + x^2)(1 + y^2).$$

Do đó $P \le \dfrac{2\sqrt{2}}{3}$. Dấu bằng xảy ra khi $x = y = \dfrac{\sqrt{2}}{2}$. Vậy $\max P = \dfrac{2\sqrt{2}}{3}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương bạn Hoàng Kiên An (Thanh Hóa) đã nêu và chứng minh tổng quát: với $x_1, \dots, x_n \in [0; a]$ ($0 < a \le \dfrac{2}{\sqrt{5}}$), GTLN của $\sum_{\text{cyc}} \dfrac{x_i}{x_{i+1}^2 + 1}$ là $\dfrac{na}{a^2 + 1}$ tại $x_1 = \dots = x_n = a$. Nhiều bạn từ Phú Thọ, Hà Tây, Nam Định, Hải Dương, Thanh Hóa, Quảng Trị, Bà Rịa – Vũng Tàu, Đắk Lắk có lời giải tốt.

### Bài T5/345

*Chứng minh rằng $\dfrac{3\sqrt{3}}{4} \le \dfrac{bc}{a(1 + bc)} + \dfrac{ca}{b(1 + ca)} + \dfrac{ab}{c(1 + ab)} \le \dfrac{a + b + c}{4}$ với $a, b, c > 0$ thỏa mãn $a + b + c = abc$. Các đẳng thức xảy ra khi nào?*

**Lời giải.** Dùng bổ đề $\dfrac{1}{x + y} \le \dfrac{1}{4}\left(\dfrac{1}{x} + \dfrac{1}{y}\right)$ với $x, y > 0 \quad (1)$. Đặt vế giữa là $A$.

- *Chứng minh vế trái:* Thay $1 = \dfrac{a + b + c}{abc}$ vào mẫu số rồi áp dụng $(1)$ hai lần:

$$A = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} - \left(\frac{1}{(a + b) + (a + c)} + \frac{1}{(a + b) + (b + c)} + \frac{1}{(a + c) + (b + c)}\right)$$

$$\ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c} - \frac{1}{2}\left(\frac{1}{a + b} + \frac{1}{a + c} + \frac{1}{b + c}\right) \ge \frac{3}{4}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \qquad (2).$$

Lại có $\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)^2 \ge 3\left(\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca}\right) = 3 \cdot \dfrac{a + b + c}{abc} = 3 \Rightarrow \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \sqrt{3}$. Kết hợp với $(2)$ suy ra $A \ge \dfrac{3\sqrt{3}}{4}$.

- *Chứng minh vế phải:* Viết lại $A = \dfrac{bc}{(a + b) + (a + c)} + \dfrac{ca}{(a + b) + (b + c)} + \dfrac{ab}{(a + c) + (b + c)}$ và áp dụng $(1)$:

$$A \le \frac{1}{4}\left(\frac{bc}{a + b} + \frac{bc}{a + c} + \frac{ca}{a + b} + \frac{ca}{b + c} + \frac{ab}{a + c} + \frac{ab}{b + c}\right) = \frac{a + b + c}{4}.$$

Cả hai dấu bằng xảy ra khi và chỉ khi $a = b = c = \sqrt{3}$. $\square$

*Nhận xét (Trần Hữu Nam):* Một số bạn giải bằng Chebyshev, Schwarz, Cauchy hay Bunhiacovski; các bạn có lời giải tốt đến từ Phú Thọ, Hải Dương, Thanh Hóa, Nghệ An, Quảng Trị.

### Bài T6/345

*Trên hai cạnh $AB, AC$ của tam giác $ABC$ lần lượt lấy $E, D$ sao cho $\dfrac{AE}{EB} = \dfrac{CD}{DA}$. Gọi $M = BD \cap CE$. Xác định vị trí $E, D$ để $S_{BMC}$ đạt GTLN và tính GTLN đó theo $S_{ABC}$.*

**Lời giải.** Đặt $\dfrac{AE}{EB} = \dfrac{CD}{DA} = \dfrac{1}{m}$ ($m > 0$). Khi đó:

$$\frac{S_{BMC}}{S_{AMC}} = \frac{BE}{EA} = m \quad (1), \qquad \frac{S_{AMC}}{S_{DMC}} = \frac{AC}{CD} = m + 1 \quad (2).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gbkt-t6-345.svg' | relative_url }}" alt="Tam giác ABC với hai điểm E, D và giao điểm M">
</figure>

Vì $S_{BCD} = S_{BMC} + S_{DMC}$ nên từ $(1)$ và $(2)$ có $\dfrac{S_{BCD}}{S_{BMC}} = 1 + \dfrac{1}{m(m + 1)}$. Mặt khác $\dfrac{S_{BCD}}{S_{ABC}} = \dfrac{CD}{AC} = \dfrac{1}{m + 1}$, do đó:

$$\frac{S_{ABC}}{S_{BMC}} = \frac{S_{ABC}}{S_{BCD}} \cdot \frac{S_{BCD}}{S_{BMC}} = m + 1 + \frac{1}{m} \ge 3 \Rightarrow S_{BMC} \le \frac{S_{ABC}}{3}.$$

Đẳng thức xảy ra khi và chỉ khi $m = 1$, tức $E, D$ là trung điểm của $AB, AC$. $\square$

*Nhận xét (Hồ Quang Vinh):* Một số bạn dùng định lí Van Aubel $\dfrac{AM}{MF} = \dfrac{AE}{EB} + \dfrac{AD}{DC}$ cũng thu được kết quả trên. Nhiều bạn trên cả nước có lời giải rất gọn.

### Bài T7/345

*Cho tam giác $ABC$ nội tiếp $(O)$. Tia phân giác góc $\widehat{BAC}$ cắt $(O)$ tại $A$ và $D$. Đường tròn tâm $D$ bán kính $DB$ cắt đường thẳng $AB$ tại $B, Q$ và cắt đường thẳng $AC$ tại $C, P$. Chứng minh $AO \perp PQ$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gbkt-t7-345.svg' | relative_url }}" alt="Đường tròn (O), phân giác AD và đường tròn (D, DB) cắt AB, AC tại Q, P">
</figure>

- *Cách 1:* Gọi $I = AO \cap PQ$ và $E$ là giao điểm thứ hai của $AO$ với $(O)$. Trong đường tròn $(D; DB)$ có $\widehat{QBC} = \widehat{CPQ}$ (tứ giác $BCPQ$ nội tiếp), suy ra $\widehat{ABC} = \widehat{APQ}$. Mà $\widehat{ABC} = \widehat{AEC}$ nên $\widehat{APQ} = \widehat{AEC}$. Vì $\widehat{AEC} + \widehat{EAC} = 90^\circ$ nên $\widehat{AIP} = 90^\circ$, tức $AO \perp PQ$.
- *Cách 2:* Kẻ tiếp tuyến $XY$ của $(O)$ tại $A$. Ta có $\widehat{XAB} = \widehat{ACB} = \widehat{BQP}$ (hoặc bù nhau dẫn tới $\widehat{XAQ} = \widehat{AQP}$), suy ra $PQ \parallel XY$. Do $AO \perp XY$ nên $AO \perp PQ$. Trường hợp $AB = AC$ hiển nhiên đúng. $\square$

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn từ Yên Bái, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Khánh Hòa, Đắk Lắk, Quảng Ngãi, Long An giải tốt bài này.

### Bài T8/345

*Hãy xác định các tập hợp con khác rỗng $A, B, C$ của $\mathbb{N}$ thỏa mãn: (i) đôi một rời nhau; (ii) $A \cup B \cup C = \mathbb{N}$; (iii) với mọi $a \in A, b \in B, c \in C$ thì $a + c \in A, \ b + c \in B$ và $a + b \in C$.*

**Lời giải.**
- *Xét $0$:* Nếu $0 \in A$ thì với $b \in B$ có $0 + b = b \in C$, mâu thuẫn. Tương tự $0 \notin B$, suy ra $0 \in C$.
- *Xét $1$:* Nếu $1 \in C$ thì với $a \in A, b \in B$ ta có $a + k \in A$ và $b + k \in B$ ($\forall k \in \mathbb{N}$). Giả sử $b > a$, chọn $k = b - a$ thì $b = a + k \in A$, mâu thuẫn. Vậy $1 \in A$ hoặc $1 \in B$.

*Trường hợp 1: $1 \in A$.* Xét số $2$:
- Nếu $2 \in C$ thì mọi số lẻ $2k + 1 \in A$. Lấy $b \in B$ bất kì thì $b$ phải chẵn ($b = 2e$), suy ra $b + 1 = 2e + 1 \in C$, mâu thuẫn với $A \cap C = \varnothing$.
- Nếu $2 \in A$ thì với $b \in B$ có $b + 1 \in C$ và $b + 2 \in C$; nhưng $b + 1 \in C$ và $1 \in A$ suy ra $b + 2 \in A$, mâu thuẫn.

Vậy $2 \in B$. Bằng quy nạp chứng minh được $A \subset \{3k + 1 \mid k \in \mathbb{N}\}$, $B \subset \{3k + 2 \mid k \in \mathbb{N}\}$, $C \subset \{3k \mid k \in \mathbb{N}\}$. Vì mọi $n \in \mathbb{N}$ đều có dạng $3k, 3k + 1$ hoặc $3k + 2$ nên các dấu bao hàm là dấu bằng:

$$A = \{3k + 1 \mid k \in \mathbb{N}\}, \quad B = \{3k + 2 \mid k \in \mathbb{N}\}, \quad C = \{3k \mid k \in \mathbb{N}\}.$$

*Trường hợp 2: $1 \in B$.* Hoán đổi vai trò $A$ và $B$ ta được $A = \{3k + 2 \mid k \in \mathbb{N}\}$, $B = \{3k + 1 \mid k \in \mathbb{N}\}$, $C = \{3k \mid k \in \mathbb{N}\}$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Đông đảo bạn đọc giải đúng; nhiều lời giải tốt từ Phú Thọ, Hà Nội, Bắc Ninh, Thanh Hóa, Nghệ An, Quảng Bình, Lâm Đồng, Đắk Lắk, Phú Yên.

### Bài T9/345

*Cho các số thực $x_1, x_2, \dots, x_{2007} \in [-1; 1]$ có tổng các lập phương bằng $0$. Chứng minh rằng $|x_1 + x_2 + \dots + x_{2007}| \le \dfrac{2007}{3}$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Ta có các hằng đẳng thức:

$$4x^3 - 3x + 1 = (x + 1)(2x - 1)^2, \qquad 4x^3 - 3x - 1 = (x - 1)(2x + 1)^2 \qquad (1).$$

Suy ra với mọi $x \in [-1; 1]$ thì $-1 \le 4x^3 - 3x \le 1 \quad (2)$. Áp dụng cho $x_i$ ($i = 1, \dots, 2007$) rồi cộng theo vế (với $\sum x_i^3 = 0$):

$$-2007 \le -3(x_1 + x_2 + \dots + x_{2007}) \le 2007 \Rightarrow |x_1 + x_2 + \dots + x_{2007}| \le \frac{2007}{3} = 669.$$

- Tổng bằng $-669$ khi và chỉ khi mọi $x_i \in \left\{-\dfrac{1}{2}; 1\right\}$ và $\sum x_i^3 = 0$, tức có $223$ số bằng $1$ và $1784$ số bằng $-\dfrac{1}{2}$.
- Tổng bằng $669$ khi và chỉ khi có $223$ số bằng $-1$ và $1784$ số bằng $\dfrac{1}{2}$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Bất đẳng thức $(2)$ bắt nguồn từ $\cos 3\alpha = 4\cos^3 \alpha - 3\cos\alpha$. Nhiều bạn học sinh THCS cũng giải tốt bài này.

### Bài T10/345

*Tìm tất cả các hàm số $f : \mathbb{Z} \to \mathbb{Z}$ thỏa mãn: (i) $f(f(m) - n) = f(m^2) + f(n) - 2nf(m)$ với mọi $m, n \in \mathbb{Z}$; (ii) $f(1) > 0$.*

**Lời giải.** Thay $m = 1$ vào (i):

$$f(f(1) - n) = f(1) + f(n) - 2nf(1) \qquad (1).$$

Thay $n$ bởi $f(1) - n$ trong $(1)$:

$$f(n) = f(1) + f(f(1) - n) - 2(f(1) - n)f(1) \qquad (2).$$

Cộng $(1)$ và $(2)$ theo vế thu được $2f(1) - 2[f(1)]^2 = 0 \Rightarrow f(1) = 1$ (vì $f(1) > 0$). Khi đó $(2)$ trở thành:

$$f(1 - n) = f(n) - 2n + 1 \qquad (3).$$

Với $n = 1$ trong $(3)$ có $f(0) = 0$. Thay $m = 0$ vào (i) thu được $f(-n) = f(n), \ \forall n \in \mathbb{Z} \quad (4)$.

Nhờ $(4)$, đẳng thức $(3)$ viết lại thành $f(n) - f(n - 1) = 2n - 1, \ \forall n \in \mathbb{N}^*$. Cộng dồn từ $1$ đến $n$ ta có $f(n) = n^2$ ($\forall n \in \mathbb{N}$), và nhờ $(4)$ suy ra $f(n) = n^2, \ \forall n \in \mathbb{Z}$. Thử lại thỏa mãn. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Đa số bạn đọc giải tương tự cách trên.

### Bài T11/345

*Tam giác $ABC$ có các đường trung tuyến $AA_1, BB_1, CC_1$. Chứng minh rằng nếu bán kính đường tròn nội tiếp các tam giác $BCB_1, CAC_1, ABA_1$ bằng nhau thì tam giác $ABC$ đều.*

**Lời giải 1.** Đặt $BC = a, CA = b, AB = c$; $AA_1 = m_a, BB_1 = m_b, CC_1 = m_c$; $(I, r)$ và $(I_1, r_1)$ là đường tròn nội tiếp $\triangle ABC$ và $\triangle BCB_1$; $2p$ và $2p_1$ là chu vi hai tam giác ấy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gbkt-t11-345.svg' | relative_url }}" alt="Tam giác ABC, các đường trung tuyến và đường tròn nội tiếp (I,r), (I1,r1)">
</figure>

Gọi $A', A'_1$ là tiếp điểm trên $BC$ của $(I, r)$ và $(I_1, r_1)$. Vì $I, I_1$ cùng thuộc phân giác $\widehat{C}$ nên:

$$\frac{CA'_1}{CA'} = \frac{I_1 A'_1}{IA'} \Leftrightarrow \frac{a + \dfrac{b}{2} - m_b}{2(p - c)} = \frac{r_1}{r} = \lambda.$$

Hoán vị vòng quanh cho:

$$\frac{a + \frac{b}{2} - m_b}{p - c} = \frac{b + \frac{c}{2} - m_c}{p - a} = \frac{c + \frac{a}{2} - m_a}{p - b} = \lambda \qquad (i).$$

Mặt khác, ba tam giác $BCB_1, CAC_1, ABA_1$ có diện tích bằng nhau (bằng $\dfrac{1}{2}S_{ABC}$) và bán kính nội tiếp bằng nhau nên có chu vi bằng nhau:

$$a + \frac{b}{2} + m_b = b + \frac{c}{2} + m_c = c + \frac{a}{2} + m_a = v \ (= 2p_1) \qquad (ii).$$

Từ (i) và (ii) suy ra hệ:

$$\begin{cases} v + (p - c)\lambda = 2a + b & (1) \\ v + (p - a)\lambda = 2b + c & (2) \\ v + (p - b)\lambda = 2c + a & (3). \end{cases}$$

Trừ từng cặp $(2)-(3)$ và $(3)-(1)$ thu được $\dfrac{c + a - 2b}{a - b} = \dfrac{a + b - 2c}{b - c} = \lambda$ (nếu $a, b, c$ không bằng nhau), dẫn đến $\dfrac{1}{2}[(a - b)^2 + (b - c)^2 + (c - a)^2] = 0$, suy ra $a = b = c$. $\square$

**Lời giải 2** *(dựa theo Võ Thành Lợi, 11T, THPT chuyên Thoại Ngọc Hầu, An Giang).* Trước hết chứng minh bổ đề: $a \ge b \ge c \Leftrightarrow m_a \le m_b \le m_c$ (vì $4(m_a^2 - m_b^2) = 3(b^2 - a^2)$).

Từ (ii) viết lại thành hệ:

$$\begin{cases} 2(m_b - m_c) = b + c - 2a & (1') \\ 2(m_c - m_a) = c + a - 2b & (2') \\ 2(m_a - m_b) = a + b - 2c & (3'). \end{cases}$$

Nếu $m_b \ge m_c$ thì $c \ge b$; theo $(1')$ có $2c \ge b + c \ge 2a \Rightarrow c \ge a \Rightarrow m_c \le m_a$. Từ $(2')$ suy ra $2a \le c + a \le 2b \Rightarrow a \le b \Rightarrow m_a \ge m_b$. Tiếp tục từ $(3')$ suy ra $2b \ge a + b \ge 2c \Rightarrow b \ge c \Rightarrow m_b \le m_c$. Vậy buộc phải có $b = c$ và $m_b = m_c$, thay vào $(1')$ được $a = b = c$. $\square$

*Nhận xét (Nguyễn Đăng Phất):* Lời giải 1 dùng kiến thức hình học lớp 9 cho chứng minh trực tiếp; lời giải 2 dùng công thức đường trung tuyến và phản chứng chặt chẽ.

### Bài T12/345

*Cho mặt cầu $(O; R)$. Hình chóp $S.ABC$ chuyển động sao cho các cạnh $SA, SB, SC$ luôn tiếp xúc với mặt cầu lần lượt tại $A, B, C$; hơn nữa $\widehat{ASB} = 90^\circ, \ \widehat{BSC} = 60^\circ, \ \widehat{CSA} = 120^\circ$. Tìm tập hợp đỉnh $S$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gbkt-t12-345.svg' | relative_url }}" alt="Hình chóp S.ABC và tâm mặt cầu O với đường thẳng SO đi qua trung điểm I của AC">
</figure>

- *Phần thuận:* Do $SA = SB = SC$ nên $\triangle ASB$ vuông cân tại $S$, $\triangle SBC$ đều, $\triangle CSA$ cân tại $S$ góc đỉnh $120^\circ$. Suy ra $AB = \sqrt{2}SA$, $BC = SA$, $AC = \sqrt{3}SA$, nên $AB^2 + BC^2 = AC^2 \Rightarrow \triangle ABC$ vuông tại $B$.
  Gọi $I$ là trung điểm $AC$, thì $I$ là tâm ngoại tiếp $\triangle ABC$. Do $SA = SB = SC$ và $OA = OB = OC = R$ nên $SI \perp (ABC)$ và $OI \perp (ABC)$, suy ra $S, I, O$ thẳng hàng.
  Trong $\triangle CSA$ có $\widehat{ASO} = \widehat{ASI} = 60^\circ$, mà $\widehat{SAO} = 90^\circ$ nên $SO = \dfrac{AO}{\sin 60^\circ} = \dfrac{2R}{\sqrt{3}}$. Vậy $S$ thuộc mặt cầu $\left(O; \dfrac{2R}{\sqrt{3}}\right)$.

- *Phần đảo:* Lấy $S$ bất kì thuộc mặt cầu $\left(O; \dfrac{2R}{\sqrt{3}}\right)$. Kẻ tiếp tuyến $SA$ tới $(O; R)$, dựng mặt phẳng $(P)$ qua $A$ vuông góc $SO$ tại $I$, cắt $(O; R)$ theo đường tròn $(\omega)$ tâm $I$. Gọi $C$ là điểm đối xứng của $A$ qua $I$ và lấy $B \in (\omega)$ sao cho $BC = \dfrac{AC}{\sqrt{3}}$. Khi đó:
  1. $SI \perp (P)$ và $IA = IB = IC \Rightarrow SA = SB = SC$, nên $SB, SC$ cũng tiếp xúc với $(O; R)$.
  2. Trong $\triangle SAO$ vuông tại $A$ có $\sin\widehat{ASO} = \dfrac{AO}{SO} = \dfrac{\sqrt{3}}{2} \Rightarrow \widehat{ASO} = 60^\circ \Rightarrow \widehat{ASC} = 120^\circ$.
  3. Trong $\triangle SAI$ có $SA = \dfrac{IA}{\sin 60^\circ} = \dfrac{AC}{\sqrt{3}} = BC$, nên $\triangle BSC$ đều ($\widehat{BSC} = 60^\circ$).
  4. $\triangle ABC$ vuông tại $B$ nên $AB^2 = AC^2 - BC^2 = \dfrac{2}{3}AC^2 = 2SB^2 = SB^2 + SC^2 \Rightarrow \widehat{ASB} = 90^\circ$.

*Kết luận:* Tập hợp điểm $S$ là mặt cầu $\left(O; \dfrac{2R}{\sqrt{3}}\right)$. $\square$

*Nhận xét (Nguyễn Minh Hà):* Nhiều bạn giải đúng phần thuận nhưng thiếu hoặc chưa chặt ở phần đảo; lưu ý khi vẽ hình biểu diễn nên thể hiện tỉ lệ $\dfrac{IS}{IO} = \dfrac{1}{3}$.

### Bài L1/345

*Ba vật nhỏ khối lượng $m_1 = m_2 = m = \dfrac{m_3}{2} = 0{,}1\text{ kg}$ treo vào ba lò xo nhẹ độ cứng $k_1 = k_2 = k = 40\text{ N/m}$ và $k_3$. Ở vị trí cân bằng, ba vật nằm ngang trên đường thẳng với $O_1O_2 = O_2O_3 = 2\text{ cm}$. Tại $t = 0$, truyền cho $m_1$ vận tốc $v_1 = 60\text{ cm/s}$ hướng lên trên, đồng thời kéo $m_2$ xuống dưới $2\text{ cm}$ rồi thả nhẹ. Sau $\dfrac{1}{4}$ chu kì thì kích thích $m_3$.*
*a) Phải kích thích $m_3$ thế nào để ba vật luôn thẳng hàng? Tính $k_3$.*
*b) Tính khoảng cách cực đại giữa $m_1$ và $m_3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/gbkt-l1-345.svg' | relative_url }}" alt="Hệ ba con lắc lò xo treo thẳng đứng Bài L1/345">
</figure>

**Lời giải.**
a) Chọn trục $Ox$ thẳng đứng hướng xuống, gốc $O$ tại vị trí cân bằng. Tần số góc $\omega_1 = \omega_2 = \sqrt{\dfrac{k}{m}} = 20\text{ rad/s}$. Từ điều kiện ban đầu ($t = 0$: $x_1 = 0, v_1 = -60\text{ cm/s}$; $x_2 = 2\text{ cm}, v_2 = 0$) thu được:

$$x_1 = 3\sin(20t + \pi)\text{ (cm)}, \qquad x_2 = 2\sin\!\left(20t + \frac{\pi}{2}\right)\text{ (cm)}.$$

Để ba vật luôn thẳng hàng (với $O_1O_2 = O_2O_3$) thì $x_2 = \dfrac{x_1 + x_3}{2} \Rightarrow x_3 = 2x_2 - x_1$. Dùng giản đồ vectơ tìm được:

$$x_3 = 5\sin(20t + \varphi)\text{ (cm)}, \qquad \text{với } \tan\varphi = \frac{4}{3}.$$

Suy ra $\omega_3 = 20\text{ rad/s} = \sqrt{\dfrac{k_3}{m_3}} \Rightarrow k_3 = 2k = 80\text{ N/m}$. Tại $t = \dfrac{T}{4} = \dfrac{\pi}{40}\text{ s}$:

$$x_3 = 5\sin\!\left(\frac{\pi}{2} + \varphi\right) = 5\cos\varphi = 3\text{ cm}, \qquad v_3 = 5\omega\cos\!\left(\frac{\pi}{2} + \varphi\right) = -80\text{ cm/s}.$$

Vậy tại $t = \dfrac{T}{4}$, cần đưa $m_3$ xuống dưới vị trí cân bằng $3\text{ cm}$ rồi truyền cho nó vận tốc $80\text{ cm/s}$ hướng thẳng đứng lên trên.

b) Khoảng cách giữa $m_1$ và $m_3$ tại thời điểm $t \ge \dfrac{T}{4}$:

$$d = \sqrt{(x_3 - x_1)^2 + 4^2} = \sqrt{52\sin^2(\omega t + \psi) + 16}\text{ (cm)} \Rightarrow d_{\max} = \sqrt{52 + 16} \approx 8{,}2\text{ cm}.$$

*(Mai Anh)*

### Bài L2/345

*Quả cầu dẫn điện lớn bán kính $R = 0{,}2\text{ m}$ tích điện đến điện thế $V = 1000\text{ V}$. Quả cầu nhỏ bán kính $r = 0{,}1\text{ cm}$ chưa tích điện, có tay cầm cách điện. Cho hai quả cầu tiếp xúc rồi đưa quả cầu nhỏ ra xa phóng điện. Cần làm bao nhiêu lần để điện thế quả cầu lớn còn lại $V' = 905\text{ V}$?*

**Lời giải.** Ban đầu $Q = \dfrac{VR}{k}$. Sau lần tiếp xúc thứ nhất, hai quả cầu có cùng điện thế $V_1$ với $Q_1 = \dfrac{V_1 R}{k}$, $Q_2 = \dfrac{V_1 r}{k}$. Bảo toàn điện tích cho $V_1 = \dfrac{R}{R + r}V$.

Sau $n$ lần tiếp xúc:

$$V_n = \left(\frac{R}{R + r}\right)^n V \Rightarrow n = \log_{\frac{R}{R + r}}\!\left(\frac{V_n}{V}\right).$$

Thay $V_n = 905\text{ V}$, $V = 1000\text{ V}$, $R = 0{,}2\text{ m}$, $r = 0{,}001\text{ m}$ tính được $n \approx 20$ lần. *(Nguyễn Văn Thuận)*

### Đọc lại cho đúng

- **THTT số 347, tr. 6, dòng $2\uparrow$:** Sửa *"Nguyễn Trọng Hiếu (THPT Thoại Ngọc Hầu, An Giang)"* thành *"Nguyễn Trọng Hiếu (THPT Chu Văn An, Phú Tân, An Giang)"*.
- **Lời giải bài T4/343 (số 347, tr. 19, dòng $7\downarrow$):** Sửa $\Leftrightarrow 91 - 3\sqrt[3]{(x + 86)(x - 5)} = 1$ thành $\Rightarrow 91 - 3\sqrt[3]{(x + 86)(x - 3)} = 1$; cuối dòng $12\downarrow$ bổ sung *"Thử lại ta thấy $x = 130$ và $x = -211$ đều thỏa mãn phương trình đã cho."*
- **Đề bài T12/348 (số 348, 6/2006):** Sửa $\dfrac{4 + \sqrt{6}}{r}$ thành $\dfrac{4 + 2\sqrt{6}}{r}$.
