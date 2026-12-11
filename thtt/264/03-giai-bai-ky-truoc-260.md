---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 260 và T1/PTTH, T2/THPT)"
slug: "03-giai-bai-ky-truoc-260"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 264
month: "06"
year: 1999
magazine_pages: "4–13"
pages: "4–13"
lang: vi
permalink: /thtt/264/03-giai-bai-ky-truoc-260/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/260

*Tìm các bộ số nguyên dương $(x, y, z)$ thỏa mãn $x + 2y + 2z = xyz$ $(1)$.*

### Lời giải

Trước hết ta thấy vai trò của $y, z$ như nhau nên có thể giả sử $y \le z$ để rút gọn lập luận, đến cuối cùng sẽ bổ sung nghiệm.

**Cách 1.**

a) Với $x = 1$, phương trình $(1)$ trở thành:
$$1 + 2y + 2z = yz \iff (y - 2)(z - 2) = 5 \implies \text{có nghiệm } (x, y, z) \text{ bằng } (1, 3, 7).$$

b) Với $x \ge 2$, biến đổi:
$$(1) \iff 2(y + z) = x(yz - 1) \ge 2(yz - 1) \implies yz - y - z - 1 \le 0 \iff (y - 1)(z - 1) \le 2 \implies y \le 2.$$

- Khi $y = 1$, từ $(1)$ có $x + 2 + 2z = xz \iff (x - 2)(z - 1) = 4 \implies$ có nghiệm $(x, y, z)$ là $(3, 1, 5),\, (4, 1, 3),\, (6, 1, 2)$.
- Khi $y = 2$, từ $(1)$ có $x + 4 + 2z = 2xz \iff (2z - 1)(x - 1) = 5 \implies$ có nghiệm $(x, y, z)$ là $(2, 2, 3)$.

Vậy $(1)$ có $10$ nghiệm là $(1, 3, 7)$, $(1, 7, 3)$, $(3, 1, 5)$, $(3, 5, 1)$, $(4, 1, 3)$, $(4, 3, 1)$, $(6, 1, 2)$, $(6, 2, 1)$, $(2, 2, 3)$, $(2, 3, 2)$.

**Cách 2.**
$$(1) \iff 1 = \frac{1}{yz} + \frac{2}{xz} + \frac{2}{xy}. \tag{2}$$

a) Nếu $z \ge y \ge 3$ thì từ $(2)$ có:
$$1 \le \frac{1}{9} + \frac{2}{3x} + \frac{2}{3x} \implies \frac{8}{9} \le \frac{4}{3x} \implies x \le \frac{3}{2} \implies x = 1.$$
Với $x = 1$ xét như ở cách 1 có nghiệm $(x, y, z)$ là $(1, 3, 7)$.

b) Xét $z \ge y = 1$ thì từ $(2)$ có:
$$1 = \frac{1}{z} + \frac{2}{xz} + \frac{2}{x}. \tag{3}$$
Do $(3)$ phải có $x \ge 3,\, z \ge 2$, từ đó:
$$1 \le \frac{1}{z} + \frac{2}{3z} + \frac{2}{3} \implies \frac{1}{3} \le \frac{5}{3z} \implies z \le 5 \implies \text{có các nghiệm } (x, y, z) \text{ là } (6, 1, 2),\, (4, 1, 3),\, (3, 1, 5).$$

c) Xét $z \ge y = 2$ thì từ $(2)$ có:
$$1 = \frac{1}{2z} + \frac{2}{xz} + \frac{2}{2x}. \tag{4}$$
Do $(4)$ phải có $x \ge 2,\, z \ge 2$, từ đó:
$$1 \le \frac{1}{2z} + \frac{2}{2z} + \frac{2}{4} \implies \frac{1}{2} \le \frac{3}{2z} \implies z \le 3 \implies \text{có nghiệm } (x, y, z) \text{ là } (2, 2, 3).$$

*Kết luận:* $(1)$ có $10$ nghiệm nêu ở cuối cách 1.

**Nhận xét.**
1. Trong số $199$ bài giải gửi về có $101$ bài không tìm đủ $10$ nghiệm, do xét chưa hết các trường hợp. Mặt khác có một số bạn chưa dựa vào đặc điểm phương trình để hạn chế các phép thử nên giải khá dài (có bạn thử đến 4 trang). Có bạn xét tính chẵn lẻ của $x$ hoặc xét tích $yz$ để giải bài này.
2. Nhiều học sinh ở các tỉnh thành (Sơn La, Thái Nguyên, Phú Thọ, Vĩnh Phúc, Bắc Giang, Hà Nội, Hải Dương, Hải Phòng, Nam Định, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Đắc Lắc, Quảng Ngãi, Bình Định, Khánh Hòa, Đồng Nai, An Giang) có lời giải tốt, tiêu biểu như Chu Tiến Dũng (Sơn La), Lê Anh Xuân (Thái Nguyên), Nguyễn Hồng Điệp (Vĩnh Phúc), Lê Minh Châu (Hà Nội), Lê Quang Huy (Hải Phòng), Nguyễn Việt Hà (Thanh Hóa), Võ Huy Phương (An Giang), v.v.

*VIỆT HẢI*

---

## Bài T2/260

*Giải hệ phương trình:*
$$\begin{cases} \sqrt[4]{x} + \sqrt[4]{32 - x} - y^2 = -3 \\ \sqrt{x} + \sqrt{32 - x} + 6y = 24 \end{cases}$$

### Lời giải *(của hầu hết các bạn)*

Cộng từng vế của hai phương trình ta có:
$$(\sqrt{x} + \sqrt{32 - x}) + (\sqrt[4]{x} + \sqrt[4]{32 - x}) = y^2 - 6y + 21. \tag{*}$$

Ta có:
$$y^2 - 6y + 21 = (y - 3)^2 + 12 \ge 12 \quad \text{với mọi } y, \tag{1}$$
và đẳng thức xảy ra khi và chỉ khi $y = 3$.

Mặt khác, áp dụng bất đẳng thức Bunhiacôpski ta có với $0 \le x \le 32$ thì:
$$(\sqrt{x} + \sqrt{32 - x})^2 \le (1^2 + 1^2)(x + 32 - x) = 64 \implies \sqrt{x} + \sqrt{32 - x} \le 8, \quad \forall x \in [0;\, 32], \tag{2}$$
và đẳng thức xảy ra khi và chỉ khi $\sqrt{x} = \sqrt{32 - x} \iff x = 16$.

Lại áp dụng bất đẳng thức Bunhiacôpski và kết hợp với $(2)$ ta có:
$$(\sqrt[4]{x} + \sqrt[4]{32 - x})^2 \le (1^2 + 1^2)(\sqrt{x} + \sqrt{32 - x}) \le 2 \cdot 8 = 16 \implies \sqrt[4]{x} + \sqrt[4]{32 - x} \le 4, \quad \forall x \in [0;\, 32], \tag{3}$$
và đẳng thức xảy ra khi và chỉ khi $\sqrt[4]{x} = \sqrt[4]{32 - x} \iff x = 16$.

Từ $(2)$ và $(3)$ suy ra:
$$(\sqrt{x} + \sqrt{32 - x}) + (\sqrt[4]{x} + \sqrt[4]{32 - x}) \le 12. \tag{4}$$

Từ $(1)$ và $(4)$ dẫn đến phương trình $(*)$ thỏa mãn khi và chỉ khi $(1)$ và $(4)$ đồng thời trở thành đẳng thức $\iff x = 16$ và $y = 3$.

Thử vào hệ đã cho ta thấy $x = 16;\, y = 3$ thỏa mãn.

Vậy hệ có nghiệm duy nhất $x = 16;\, y = 3$.

**Nhận xét.** Rất nhiều bạn tham gia giải và giải theo cách trên. Bạn Trần Nam Thái, lớp $9\text{A}_1$, THCS Độc Lập, TP Thái Nguyên nhận xét: bài toán trên thực sự là giải phương trình $(*)$ nên hình thức hệ có thể thay đổi nhiều cách để "trông khó hơn".

*LÊ THỐNG NHẤT*

---

## Bài T3/260

*Giả sử $a, b, c$ là các số thực không âm thỏa mãn $a + b + c = 4$. Chứng minh rằng:*
$$4 \le \sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a} \le 2\sqrt{6}.$$

### Lời giải *(của Nguyễn Huỳnh Quang, 8C, chuyên Nguyễn Du, Buôn Ma Thuột, Đắc Lắc)*

Đặt $\sqrt{a + b} = x;\; \sqrt{b + c} = y;\; \sqrt{c + a} = z$ ($x \ge 0,\, y \ge 0,\, z \ge 0$).

Ta có:
$$3(x^2 + y^2 + z^2) = (x + y + z)^2 + (x - y)^2 + (y - z)^2 + (z - x)^2.$$

Vì $(x - y)^2 + (y - z)^2 + (z - x)^2 \ge 0$ nên:
$$3(x^2 + y^2 + z^2) \ge (x + y + z)^2.$$

Từ đó có:
$$x + y + z = \sqrt{(x + y + z)^2} \le \sqrt{3(x^2 + y^2 + z^2)},$$
hay:
$$\sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a} \le \sqrt{3 \cdot 8} = 2\sqrt{6}.$$
Đẳng thức xảy ra khi $a = b = c = \dfrac{4}{3}$.

Mặt khác, vì $0 \le a + b \le 4$ hay $0 \le \sqrt{a + b} \le 2$, nên ta có:
$$\sqrt{a + b}(\sqrt{a + b} - 2) \le 0 \iff a + b \le 2\sqrt{a + b}. \tag{1}$$
Một cách tương tự có:
$$b + c \le 2\sqrt{b + c}, \tag{2}$$
$$c + a \le 2\sqrt{c + a}. \tag{3}$$

Cộng theo từng vế của $(1)$, $(2)$ và $(3)$ ta được:
$$4 \le \sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a} \quad (\text{đpcm}).$$
Đẳng thức xảy ra khi một trong ba số $a, b, c$ bằng $4$ và hai số còn lại bằng không.

**Nhận xét.**
1. Tất cả các lời giải gửi đến đều đúng.
2. Đa số các bạn chứng minh bất đẳng thức bên phải nhờ áp dụng bất đẳng thức Bunhiacôpski cho hai bộ ba số $\sqrt{a + b}, \sqrt{b + c}, \sqrt{c + a}$ và $1, 1, 1$.
3. Nhiều bạn ở khắp các tỉnh thành (Thái Nguyên, Bắc Giang, Việt Trì, Vĩnh Phúc, Yên Bái, Hà Nam, Hà Nội, Hải Phòng, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Ninh Thuận, Khánh Hòa, Bà Rịa - Vũng Tàu, Đồng Tháp, Trà Vinh) có lời giải tốt, tiêu biểu như Trần Nam Thái (Thái Nguyên), Đặng Ngọc Dương (Bắc Giang), Kim Đình Thái (Vĩnh Phúc), Nguyễn Quang Hải (Hà Nội), Bùi Ngọc Hân (Thanh Hóa), Trần Minh Tùng (Đồng Tháp), v.v.
4. Một số bạn đã phát biểu các bài toán tổng quát hóa và chứng minh. Thí dụ một dạng tổng quát hóa như sau:

> Cho $n$ số thực không âm $x_1, x_2, \dots, x_n$ thỏa mãn $x_1 + x_2 + \dots + x_n = a$ ($a \ge 0$). Chứng minh rằng:
> $$(n - 1)\sqrt{a} \le \sqrt{a - x_1} + \sqrt{a - x_2} + \dots + \sqrt{a - x_n} \le \sqrt{n(n - 1)a}.$$

*TỐ NGUYÊN*

---

## Bài T4/260

*Giả sử $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:*
$$(\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c})\left(\frac{1}{\sqrt[3]{a}} + \frac{1}{\sqrt[3]{b}} + \frac{1}{\sqrt[3]{c}}\right) - \frac{a + b + c}{\sqrt[3]{abc}} \le 6.$$

### Lời giải

Không làm mất tính tổng quát, giả sử $a \ge b \ge c$. Đặt $x = \sqrt[3]{a};\; y = \sqrt[3]{b};\; z = \sqrt[3]{c}$, ta có $x \ge y \ge z > 0$ $(1)$ và bất đẳng thức cần chứng minh là:
$$\begin{aligned}
&(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - \frac{x^3 + y^3 + z^3}{xyz} \le 6 \\
\iff{}& (x + y + z)(yz + zx + xy) - (x^3 + y^3 + z^3) \le 6xyz \\
\iff{}& x^3 + y^3 + z^3 + 3xyz \ge x^2y + x^2z + y^2x + y^2z + z^2x + z^2y \\
\iff{}& x(x^2 + yz) + y(y^2 + zx) + z(z^2 + xy) - x(y^2 + zx) - y(x^2 + yz) - z(zx + zy) \ge 0 \\
\iff{}& (x^2 + yz)(x - y) + (y^2 + zx)(y - x) + z\bigl[x(y - z) - z(y - z)\bigr] \ge 0 \\
\iff{}& (x - y)(x^2 + yz - y^2 - xz) + z(x - z)(y - z) \ge 0 \\
\iff{}& (x - y)^2(x + y - z) + z(x - z)(y - z) \ge 0.
\end{aligned}$$

Từ $(1)$ ta có các nhân tử trong các hạng tử ở vế trái đều không âm, suy ra bất đẳng thức đúng. Đẳng thức xảy ra khi và chỉ khi cả hai hạng tử ở vế trái đều triệt tiêu, nghĩa là khi và chỉ khi $x = y = z$ hay $a = b = c$, đó là khi tam giác $ABC$ đều.

**Chú ý:** Từ chứng minh trên ta thấy ngay không nhất thiết $a, b, c$ phải là các số đo các cạnh của một tam giác mà chỉ cần đó là ba số dương tùy ý.

**Nhận xét.** Có $141$ bài giải trong đó chỉ có một bài giải sai do bắc cầu hai bất đẳng thức ngược chiều (!). Phần lớn các bạn đều nêu chú ý như trên. Một số bạn nêu bài toán tổng quát. Bạn Phạm Gia Vĩnh Anh, 9CT, PTTH NK Trần Phú, Hải Phòng đã dùng bất đẳng thức Trêbusép để chứng minh. Các bạn có lời giải tốt tiêu biểu ở các tỉnh Nghệ An, Vĩnh Phúc, Thanh Hóa, Hải Phòng, Nam Định, Thái Nguyên, Hà Tĩnh, TP Hồ Chí Minh, Quảng Ngãi, Hải Dương, Khánh Hòa như Phan Minh Huệ, Phạm Văn Hùng, Bùi Ngọc Hân, Đỗ Ngọc Kiên, Trần Vĩnh Hưng, Vũ Thành Long, Nguyễn Hoa Cương, v.v.

*ĐẶNG VIỄN*

---

## Bài T5/260

*Cho tam giác $ABC$ vuông ở $A$. Trên tia $AB$ lấy điểm $E$ và trên tia $AC$ lấy điểm $F$ sao cho $BE = CF = BC$. Giả sử $M$ là điểm nằm trên đường tròn đường kính $BC$. Chứng minh rằng $MA + MB + MC \le EF$. Xác định điểm $M$ để đẳng thức xảy ra.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-03-t5-260.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải Bài T5/260">
  <figcaption>Hình vẽ Bài T5/260</figcaption>
</figure>

### Lời giải

1) Nếu $M$ thuộc cung $BC$ (kể cả $M$ trùng với $B$ hoặc $C$) không chứa $A$, theo định lí Ptôlêmê ta có $MA \cdot BC = MB \cdot AC + MC \cdot AB$, nên:
$$MA = MB \cdot \frac{AC}{BC} + MC \cdot \frac{AB}{BC}.$$

Suy ra:
$$\begin{aligned}
MA + MB + MC &= MB\left(\frac{AC}{BC} + 1\right) + MC\left(\frac{AB}{BC} + 1\right) \\
&= MB \cdot \frac{AC + BC}{BC} + MC \cdot \frac{AB + BC}{BC} \\
&= MB \cdot \frac{AC + FC}{BC} + MC \cdot \frac{AB + EB}{BC} \\
&= MB \cdot \frac{AF}{BC} + MC \cdot \frac{AE}{BC} \\
&\le \sqrt{(MB^2 + MC^2)\left(\frac{AF^2}{BC^2} + \frac{AE^2}{BC^2}\right)} \\
&= \sqrt{BC^2\left(\frac{AF^2}{BC^2} + \frac{AE^2}{BC^2}\right)} = \sqrt{AF^2 + AE^2} = \sqrt{EF^2} = EF.
\end{aligned}$$

Đẳng thức xảy ra khi:
$$\frac{MB}{\dfrac{AF}{BC}} = \frac{MC}{\dfrac{AE}{BC}} \iff \frac{MB}{AF} = \frac{MC}{AE}.$$
Khi đó $\triangle MBC \sim \triangle AFE \iff \angle MBC = \angle AFE$.

2) Nếu $M$ thuộc cung $BC$ chứa $A$. Gọi $M'$ là điểm đối xứng của $M$ qua $BC$. Ta có $MA < M'A$, $MB = M'B$, $MC = M'C$. Áp dụng trường hợp 1 ta có:
$$MA + MB + MC < M'A + M'B + M'C \le EF.$$

Vậy ta luôn có $MA + MB + MC \le EF$. Khi $M$ thuộc cung $BC$ không chứa $A$ sao cho $\angle MBC = \angle AFE$ thì $MA + MB + MC$ lớn nhất và bằng $EF$.

**Nhận xét.** Nhiều bạn ở các tỉnh Sơn La, Vĩnh Phúc, Hải Phòng, Hải Dương, Hà Nội, Nam Định, Thanh Hóa, Quảng Ngãi, Khánh Hòa, Bà Rịa - Vũng Tàu có lời giải tốt như Chu Tiến Dũng, Hoàng Xuân Quang, Vũ Ngọc Minh, Nguyễn Đức Cương, Nguyễn Hoàng Thạch, Nguyễn Hải Hùng, Bùi Ngọc Hân, Hồ Từ Thuấn, Nguyễn Tôn Bảo, Trần Giang, v.v.

*VŨ KIM THỦY*

---

## Bài T6/260

*Xét các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(0) = 0$ và $f(x) = f(4 - x) = f(14 - x)$ với mọi $x \in \mathbb{R}$. Hãy tìm số ít nhất các nghiệm của phương trình $f(x) = 0$ trong đoạn $[-1000,\, 1000]$.*

### Lời giải

**Cách 1.** *(Lê Thị Thanh An, $12\text{A}_1$, Hai Bà Trưng, Vĩnh Phúc)*

Theo giả thiết, hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện:
$$f(0) = 0,\quad f(x) = f(4 - x),\quad f(x) = f(10 + x),\quad \forall x \in \mathbb{R}.$$
Từ đó suy ra:
$$f(0) = f(4) = 0,\quad f(x) = f(x + 10k),\quad \forall k \in \mathbb{Z}.$$
Vậy mọi giá trị $x_1 = 10k$ và $x_2 = 10k + 4$ đều là nghiệm của phương trình $f(x) = 0$.

Trong đoạn $[-1000,\, 1000]$, số điểm dạng $x_1$ (không kể bội) bằng $\dfrac{1000 + 1000}{10} + 1 = 201$, số điểm dạng $x_2$ (không kể bội) bằng $\dfrac{994 - (-996)}{10} + 1 = 200$. Tổng số hai loại là $201 + 200 = 401$. Vậy số các nghiệm của phương trình $f(x) = 0$ trong đoạn $[-1000,\, 1000]$ không ít hơn $401$. Điều này đạt được, chẳng hạn khi:
$$\begin{cases} f(x) = 0 & \text{với } x = 10k \text{ hoặc } x = 10k + 4, \\ f(x) = 1 & \text{với mọi } x \text{ còn lại.} \end{cases}$$

**Cách 2.** *(Phạm Ngọc Lợi, 11T, PTTHNK Hải Dương)*

Từ giả thiết, hàm $f$ thỏa mãn các điều kiện $f(0) = 0$, $f(x) = f(4 - x)$, $f(x) = f(10 + x)$, $\forall x \in \mathbb{R}$. Từ đó suy ra:
$$f(0) = f(4) = 0,\quad f(10k) = f(4 + 10k),\quad \forall k \in \mathbb{Z}.$$

Xét các tập:
$$\begin{aligned}
A &= \{k \in \mathbb{Z} \mid 10k \in [-1000,\, 1000]\}, \\
B &= \{k \in \mathbb{Z} \mid 4 + 10k \in [-1000,\, 1000]\}, \\
S &= \{x \in \mathbb{R} \mid f(x) = 0,\, x \in [-1000,\, 1000]\}.
\end{aligned}$$
Ta có $|S| \ge |A \cup B| = |A| + |B| - |A \cap B|$, với $|A| = 201$, $|B| = 200$, và tập nghiệm tương ứng rời nhau. Vậy số các nghiệm của phương trình $f(x) = 0$ trong đoạn $[-1000,\, 1000]$ không ít hơn $401$.

**Nhận xét.** Đa số các bạn đều xác định đúng đáp số, nhưng thiếu minh họa trường hợp xảy ra dấu đẳng thức.

*NGUYỄN VĂN MẬU*

---

## Bài T7/260

*Giả sử các số $x, y$ thỏa mãn $x^y - y^x = x + y$. Chứng minh rằng chúng thỏa mãn ít nhất một trong hai điều kiện:*
$$|x - y| < 1 \quad \text{hoặc} \quad x < \frac{15}{4}.$$

### Lời giải

Chúng ta có ba nhận xét sau:

1) Vì các số $x, y$ chưa được biết cụ thể nên ta phải hiểu $x, y$ là các số thực dương để biểu thức $x^y - y^x$ được xác định.

2) Bốn bạn trong số sáu bạn gửi lời giải tới Tòa soạn đã chỉ ra ví dụ về các số thực dương $x, y$ thỏa mãn $x^y - y^x = x + y$ nhưng lại có cả hai điều kiện $x - y > 1$ và $x \ge \dfrac{15}{4}$:

Xét hàm số liên tục:
$$f(t) = 100^t - t^{100} - 100 - t, \quad 1 \le t < +\infty.$$
Ta có $f(1) = -2 < 0$,
$$f(1{,}01) = 100^{1{,}01} - 1{,}01^{100} - 100 - 1{,}01 > 104 - e - 101{,}01 > 104 - 2{,}8 - 101{,}01 = 0{,}19 > 0$$
(vì $100^{1{,}01} = 104{,}71285\dots$ và $1{,}01^{100} = \left(1 + \dfrac{1}{100}\right)^{100} < e < 2{,}8$).

Do đó theo định lí Bôxanô–Côsi, tồn tại $1 < t_0 < 1{,}01$ mà $f(t_0) = 0$, tức là $x = 100,\, y = t_0$ thỏa mãn phương trình.

3) Bạn **Phạm Hồng Quân**, 11T, PTTH Nguyễn Trãi – Hải Dương đã phát biểu và chứng minh khẳng định sau:

> "Giả sử các số thực dương $x, y$ thỏa mãn $x^y - y^x = x + y$. Chứng minh rằng chúng thỏa mãn ít nhất một trong hai điều kiện: $y - x < 1$ hoặc $x < 3{,}15$."

Thật vậy, ta sẽ chứng minh nếu $y \ge x + 1 \ge 4{,}15$ thì $x^y - y^x > x + y$.

Với $x$ thực cố định, $x \ge 3{,}15$, ta xét hàm số $f(y) = x^y - y^x - x - y$, $y \ge x + 1$.

Ta có:
$$f'(y) = x^y \ln x - x y^{x - 1} - 1 = (\ln x - 1)x^y + (x^y - y^x) + (y - x)y^{x - 1} - 1.$$

Chú ý hàm số $\varphi(t) = \dfrac{\ln t}{t}$ ($t \ge 1$) có đạo hàm $\varphi'(t) = \dfrac{1 - \ln t}{t^2} < 0$ nếu $t > e$. Bởi vậy từ $e < 3{,}15 \le x \le y - 1$ ta có:
$$\frac{\ln x}{x} > \frac{\ln y}{y} \implies x^y > y^x.$$

Từ đó $f'(y) > y^{x - 1} - 1 > 0$ với mọi $y > x + 1$, do đó $f(y)$ là hàm số tăng.

Ta còn phải chứng minh $f(x + 1) = x^{x + 1} - (x + 1)^x - 2x - 1 > 0$ với mọi $x \ge 3{,}15$.

Xét hàm số $g(t) = (t + 2)\ln t - (t + 1)\ln(t + 1)$, $t \ge 3{,}15$. Ta có:
$$g'(t) = \frac{t + 2}{t} - 1 + \ln t - \ln(t + 1) = \frac{2}{t} - \ln\left(1 + \frac{1}{t}\right) > 0,$$
do $\ln\left(1 + \dfrac{1}{t}\right)^t < \ln e = 1 < 2$. Bởi vậy $g(t)$ là hàm số tăng.

Chú ý $(3{,}15)^{5{,}15} = 368{,}38\dots > (4{,}15)^{4{,}15} = 367{,}19\dots$. Hệ quả là với mọi $t \ge 3{,}15 \implies g(t) \ge g(3{,}15) > 0$, do đó $t^{t + 2} > (t + 1)^{t + 1}$ với mọi $t \ge 3{,}15$.

Từ đó với mọi $x \ge 3{,}15$ có:
$$\begin{aligned}
f(x + 1) &= \frac{x^{x + 2}}{x} - (x + 1)^x - 2x - 1 \\
&> \frac{(x + 1)^{x + 1}}{x} - (x + 1)^x - 2x - 1 = \frac{(x + 1)^x}{x} - 2x - 1 \\
&= \frac{(x + 1)^x - 2x^2 - x}{x} > \frac{(x + 1)^3 - 2x^2 - x}{x} > 0 \quad (\text{đpcm}).
\end{aligned}$$

*NGUYỄN MINH ĐỨC*

---

## Bài T8/260

*Cho dãy số $(x_n)$ ($n = 1, 2, \dots$) được xác định bởi $x_1 = x_2 = 1$ và*
$$x_{n + 2} = \frac{2}{5\pi} x_{n + 1}^2 + \frac{2\pi}{5}\sin x_n, \quad n \in \mathbb{N}^*.$$
*Chứng minh rằng dãy số $(x_n)$ hội tụ và tìm giới hạn của nó.*

### Lời giải *(của bạn Đỗ Quang Dương, 12T, Hoàng Văn Thụ, Hòa Bình)*

Trước hết ta chứng minh $x_n \in \left(0,\, \dfrac{\pi}{2}\right)$.

Thật vậy $x_1 = x_2 = 1 \in \left(0,\, \dfrac{\pi}{2}\right)$. Giả sử đã có $x_k \in \left(0,\, \dfrac{\pi}{2}\right)$ với mọi $k \le n$. Khi đó:
$$x_{n + 1} < \frac{2}{5\pi}\left(\frac{\pi}{2}\right)^2 + \frac{2\pi}{5} = \frac{\pi}{2} \quad \text{và} \quad x_{n + 1} > 0.$$
Theo nguyên lí quy nạp ta suy ra $x_n \in \left(0,\, \dfrac{\pi}{2}\right)$ với mọi $n \in \mathbb{N}^*$.

Xét hàm $f(x) = \dfrac{2}{5\pi} x^2 + \dfrac{2\pi}{5}\sin x - x$, $x \in \left(0,\, \dfrac{\pi}{2}\right)$.

Ta có:
$$f'(x) = \frac{4}{5\pi} x + \frac{2\pi}{5}\cos x - 1;\qquad f''(x) = \frac{4}{5\pi} - \frac{2\pi}{5}\sin x.$$
$$f''(x) = 0 \iff \sin x = \frac{2}{\pi^2} \implies x = x_0 = \arcsin\frac{2}{\pi^2}.$$

Suy ra $f''(x) > 0$ với $x \in [0,\, x_0)$ và $f''(x) < 0$ với $x \in \left(x_0,\, \dfrac{\pi}{2}\right)$.

Bảng biến thiên của $f'(x)$ trên $\left[0,\, \dfrac{\pi}{2}\right]$:

| $x$ | $0$ | | $x_0$ | | $\dfrac{\pi}{2}$ |
|---|---|---|---|---|---|
| $f''(x)$ | | $+$ | $0$ | $-$ | |
| $f'(x)$ | $\dfrac{2\pi}{5} - 1$ | $\nearrow$ | $f'(x_0)$ | $\searrow$ | $-\dfrac{3}{5}$ |

Từ đó suy ra tồn tại $x_1 \in \left(x_0,\, \dfrac{\pi}{2}\right)$ để $f'(x_1) = 0$, $f'(x) > 0$ nếu $x \in (0,\, x_1)$ và $f'(x) < 0$ nếu $x \in \left(x_1,\, \dfrac{\pi}{2}\right)$.

Bảng biến thiên của $f(x)$ trên $\left(0,\, \dfrac{\pi}{2}\right)$:

| $x$ | $0$ | | $x_1$ | | $\dfrac{\pi}{2}$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $f(x_1)$ | $\searrow$ | $0$ |

Suy ra $f(x) > 0$ với mọi $x \in \left(0,\, \dfrac{\pi}{2}\right)$ và $f(x) = 0 \iff x = 0$ hoặc $x = \dfrac{\pi}{2}$.

Bằng quy nạp dễ chứng minh rằng $x_n$ là dãy không giảm và nếu $a = \lim\limits_{n \to \infty} x_n$ thì $1 \le a \le \dfrac{\pi}{2}$ và $a$ thỏa mãn $f(a) = 0$. Từ phân tích ở trên cho ta thấy $a = \dfrac{\pi}{2}$.

**Nhận xét.** Đa số bài giải gửi đến đều lập luận thiếu chặt chẽ trong việc chứng minh phương trình $\dfrac{2}{5\pi}x^2 + \dfrac{2\pi}{5}\sin x = x$ có nghiệm duy nhất $x = \dfrac{\pi}{2}$ trên đoạn $\left[1,\, \dfrac{\pi}{2}\right]$. Các bạn có lời giải chính xác, chặt chẽ: Nguyễn Anh Tuấn (An Giang); Phạm Hoàng Hiệp, Phạm Ngọc Lợi, Bùi Duy Cường (Hải Dương).

*ĐẶNG HÙNG THẮNG*

---

## Bài T9/260

*Cho tam giác $ABC$ có ba góc nhọn. Gọi $H$ là trực tâm của tam giác và $D, E, F$ lần lượt là trung điểm các cạnh $BC, CA, AB$. Chứng minh rằng:*
$$HD + HE + HF \ge \frac{AD^2 + BE^2 + CF^2}{AD + BE + CF}. \tag{*}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-03-t9-260.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải Bài T9/260">
  <figcaption>Hình vẽ Bài T9/260</figcaption>
</figure>

### Lời giải 1 *(của Hoàng Tùng, 11A toán, ĐHKHTN – ĐHQG Hà Nội)*

Gọi $O$ và $R$ là tâm và bán kính đường tròn ngoại tiếp tam giác $ABC$, $\omega$ là trung điểm của $OH$: thế thì $\omega$ là tâm đường tròn Ơle của tam giác $ABC$, bán kính $\omega D = \omega E = \omega F = \dfrac{R}{2}$.

Ta có:
$$HD + OD \ge 2\omega D = R \implies HD \ge R - OD.$$
Tương tự: $HE \ge R - OE$ và $HF \ge R - OF$, do đó ta được:
$$HD + HE + HF \ge 3R - (OD + OE + OF). \tag{1}$$

Mặt khác, vì tam giác $ABC$ nhọn nên $OD + OE + OF = R + r$, và $r \le \dfrac{R}{2}$, do đó:
$$OD + OE + OF \le \frac{3}{2} R. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:
$$HD + HE + HF \ge \frac{3}{2} R. \tag{3}$$

Gọi $G$ là trọng tâm tam giác $ABC$, ta có:
$$R \cdot GA = OA \cdot GA \ge \overrightarrow{OA} \cdot \overrightarrow{GA} = (\overrightarrow{OG} + \overrightarrow{GA}) \cdot \overrightarrow{GA} = GA^2 + \overrightarrow{OG} \cdot \overrightarrow{GA}.$$
Tương tự: $R \cdot GB \ge GB^2 + \overrightarrow{OG} \cdot \overrightarrow{GB}$ và $R \cdot GC \ge GC^2 + \overrightarrow{OG} \cdot \overrightarrow{GC}$. Từ đó suy ra:
$$R(GA + GB + GC) \ge GA^2 + GB^2 + GC^2. \tag{4}$$

Lại vì $\dfrac{GA}{AD} = \dfrac{GB}{BE} = \dfrac{GC}{CF} = \dfrac{2}{3}$, thay vào $(4)$ ta được bất đẳng thức sau:
$$\frac{3}{2} R \ge \frac{AD^2 + BE^2 + CF^2}{AD + BE + CF}. \tag{5}$$

Từ $(3)$ và $(5)$ ta được bất đẳng thức kép sau và do đó thu được $(*)$:
$$HD + HE + HF \ge \frac{3}{2} R \ge \frac{AD^2 + BE^2 + CF^2}{AD + BE + CF}. \tag{**}$$

Dễ thấy rằng đẳng thức đạt được khi và chỉ khi $ABC$ là tam giác đều.

### Lời giải 2 *(Dựa theo Nguyễn Đức Trường, 10A, CT, ĐHSP Vinh, Nghệ An và một số bạn khác)*

Trước hết, cũng thiết lập bất đẳng thức $(1)$ như lời giải trên. Sau đó, sử dụng bất đẳng thức Ecđớt (vì $O$ nằm trong tam giác nhọn $ABC$) ta được $3R = OA + OB + OC \ge 2(OD + OE + OF)$, từ đó cũng được bất đẳng thức $(2)$ như trên ($OD + OE + OF \le \dfrac{3}{2} R$) và do đó thu được bất đẳng thức $(3)$.

Gọi $a, b, c;\; m_a, m_b, m_c$ lần lượt là độ dài các cạnh $BC, CA, AB$ và các đường trung tuyến $AD, BE, CF$ của tam giác $ABC$, ta chứng minh bất đẳng thức sau và 2 bất đẳng thức tương tự:
$$b^2 + c^2 \le 4R m_a. \tag{i}$$

Thật vậy, kéo dài $AD$ gặp $(O)$ ở $A'$, ta được $AD \cdot DA' = DB \cdot DC = \dfrac{a^2}{4}$. Từ đó suy ra (áp dụng công thức đường trung tuyến):
$$2 DA' \cdot m_a = \frac{a^2}{2} = b^2 + c^2 - 2 m_a^2 \implies 2 m_a (AD + DA') = b^2 + c^2.$$
Nhưng $AD + DA' = AA' \le 2R$, nên ta thu được $(\text{i})$.

Cộng vế theo từng vế $(\text{i})$ và hai bất đẳng thức tương tự, ta được:
$$m_a + m_b + m_c \ge \frac{a^2 + b^2 + c^2}{2R}. \tag{ii}$$

Mặt khác, lại có $a^2 + b^2 + c^2 = \dfrac{4}{3}(m_a^2 + m_b^2 + m_c^2)$. Thay vào $(\text{ii})$, ta được bất đẳng thức $(5)$ ở trên.

### Lời giải 3 *(của Nguyễn Quý Hà, 10T, PTTH NK Trần Phú, Hải Phòng)*

Trước hết, cũng chứng minh bất đẳng thức $(\text{i})$ bằng cách áp dụng định lí hàm số côsin vào tam giác $ODA$ và định lí thứ nhất về đường trung tuyến trong tam giác. Ta có:
$$\cos \angle OAD = \frac{OA^2 + AD^2 - OD^2}{2 OA \cdot AD} = \frac{2(AD^2 + BD^2)}{4R \cdot m_a} = \frac{b^2 + c^2}{4R \cdot m_a} \le 1 \implies (\text{i}).$$
Từ đó thu được bất đẳng thức $(\text{ii})$ như lời giải 2.

Sau đó, áp dụng bất đẳng thức $(\text{i})$ vào các tam giác $HBC, HCA$ và $HAB$ với chú ý rằng các đường tròn ngoại tiếp các tam giác này có cùng bán kính $R$ như đường tròn $(O)$ ngoại tiếp tam giác $ABC$, ta được $HB^2 + HC^2 \le 4R \cdot HD$ và hai bất đẳng thức tương tự. Từ đó suy ra:
$$HD + HE + HF \ge \frac{HA^2 + HB^2 + HC^2}{2R}. \tag{iii}$$

Thay $HA^2 = 4R^2 - a^2$, $HB^2 = 4R^2 - b^2$, $HC^2 = 4R^2 - c^2$ vào $(\text{iii})$ và sử dụng bất đẳng thức quen thuộc $a^2 + b^2 + c^2 \le 9R^2$, ta được bất đẳng thức sau:
$$HA^2 + HB^2 + HC^2 \ge 3R^2. \tag{iv}$$

Từ $(\text{iii})$ và $(\text{iv})$ ta được bất đẳng thức $(3)$ như lời giải 1 ở trên. Mặt khác, ta viết lại $\dfrac{3}{2} R$ dưới dạng:
$$\frac{3}{2} R = \frac{\dfrac{4}{3}(a^2 + b^2 + c^2)}{\dfrac{a^2 + b^2 + c^2}{2R}} = \frac{m_a^2 + m_b^2 + m_c^2}{\dfrac{a^2 + b^2 + c^2}{2R}}. \tag{v}$$
Từ $(\text{v})$ và $(\text{ii})$ ta thu được $(5)$ như lời giải 1, và do đó được $(**)$ và $(*)$.

**Nhận xét.**
1. Ba lời giải nêu trên đều sử dụng những bất đẳng thức hình học và chỉ ra thêm 2 bất đẳng thức hình học thú vị nữa là $(3)$ và $(5)$ để thu được bất đẳng thức kép $(**)$. Đa số các bạn cho lời giải trên cơ sở sử dụng bất đẳng thức Trêbusép: giả sử $a \ge b \ge c$, chứng minh $m_a \le m_b \le m_c$, $HD \ge HE \ge HF$ và $HD \cdot AD \ge \overrightarrow{HD} \cdot \overrightarrow{AD} = \dfrac{1}{4} a^2$ cùng hai bất đẳng thức tương tự; suy ra $HD \cdot m_a + HE \cdot m_b + HF \cdot m_c \ge \dfrac{1}{4}(a^2 + b^2 + c^2) = \dfrac{1}{3}(m_a^2 + m_b^2 + m_c^2)$, rồi áp dụng Trêbusép: $\dfrac{1}{3}(HD + HE + HF)(m_a + m_b + m_c) \ge HD \cdot m_a + HE \cdot m_b + HF \cdot m_c$ để được $(*)$.
2. Bạn Nguyễn Như Thắng ($10\text{A}_1$, PTCT ĐHSP – ĐHQG Hà Nội) nhận xét rằng giả thiết tam giác $ABC$ phải nhọn là thừa. Chẳng hạn, lời giải 3 không đòi hỏi điều kiện gì về tam giác $ABC$.
3. Nhiều bạn không chỉ ra thật cụ thể dấu đẳng thức ở $(*)$ đạt được khi nào (và chỉ khi nào?).
4. Ngoài các bạn đã nêu trên, các bạn Phạm Đức Hiệp, Hàn Thế Anh (Hà Nội), Nguyễn Trung Lập (Vĩnh Phúc), Nguyễn Cao Sơn (Thái Nguyên), Lê Anh Đức (Hải Dương), Trần Việt Anh (Quảng Trị), Dương Trọng Nghĩa (Đồng Nai), Lương Thế Nhân (TP Hồ Chí Minh) có lời giải tốt.

*NGUYỄN ĐĂNG PHÁT*

---

## Bài T10/260

*Cho hình lập phương $ABCD.A'B'C'D'$ và mặt cầu $(C)$ nội tiếp hình lập phương đó. Mặt phẳng $(P)$ quay quanh $A$, tiếp xúc với mặt cầu $(C)$ và cắt hai cạnh $A'B'$ và $A'D'$ lần lượt tại $M$ và $N$. Tìm tập hợp tâm mặt cầu ngoại tiếp tứ diện $AA'MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-03-t10-260.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải Bài T10/260">
  <figcaption>Hình vẽ Bài T10/260</figcaption>
</figure>

### Lời giải

Lập hệ trục tọa độ $Oxyz$ sao cho $O \equiv A'$, $B'(1, 0, 0)$, $D'(0, 1, 0)$, $A(0, 0, 1)$. Với hai điểm $M, N$ bất kì nằm trong các cạnh $A'B'$, $A'D'$ ta có $M(m, 0, 0)$, $N(0, n, 0)$ với $0 < m, n < 1$.

Mặt phẳng $(AMN)$ có phương trình:
$$\frac{x}{m} + \frac{y}{n} + z = 1.$$
Mặt cầu $(C)$ có phương trình:
$$\left(x - \frac{1}{2}\right)^2 + \left(y - \frac{1}{2}\right)^2 + \left(z - \frac{1}{2}\right)^2 = \frac{1}{4}.$$

Gọi $I$ là tâm mặt cầu ngoại tiếp tứ diện $AA'MN$, ta có $I\left(\dfrac{m}{2},\, \dfrac{n}{2},\, \dfrac{1}{2}\right)$.

Mặt phẳng $(AMN)$ tiếp xúc với mặt cầu $(C)$ $\iff$ khoảng cách từ điểm $\left(\dfrac{1}{2},\, \dfrac{1}{2},\, \dfrac{1}{2}\right)$ đến mặt phẳng $(AMN)$ bằng $\dfrac{1}{2}$:
$$\begin{aligned}
\frac{\left|\dfrac{1}{2m} + \dfrac{1}{2n} + \dfrac{1}{2} - 1\right|}{\sqrt{\dfrac{1}{m^2} + \dfrac{1}{n^2} + 1}} = \frac{1}{2}
&\iff \left(\frac{1}{m} + \frac{1}{n} - 1\right)^2 = \frac{1}{m^2} + \frac{1}{n^2} + 1 \\
&\iff \frac{1}{m} + \frac{1}{n} = \frac{1}{mn} \iff m + n = 1 \\
&\iff \begin{cases} x_I + y_I = \dfrac{1}{2} \\ z_I = \dfrac{1}{2} \\ 0 < x_I,\, y_I < \dfrac{1}{2} \end{cases} \tag{*}
\end{aligned}$$

$(*)$ chứng tỏ rằng quỹ tích của $I$ là đoạn thẳng $I_1 I_2$ trong đó $I_1\left(\dfrac{1}{2},\, 0,\, \dfrac{1}{2}\right)$, $I_2\left(0,\, \dfrac{1}{2},\, \dfrac{1}{2}\right)$, không kể hai điểm $I_1, I_2$.

**Nhận xét.**
1. Bài toán này không khó, nhưng khó trình bày, có lẽ vì vậy nên chỉ có $22$ bạn tham gia giải.
2. Các bạn có lời giải tương đối tốt: Tô Thu Hiền (Lâm Đồng), Nguyễn Trung Lập (Vĩnh Phúc), Phạm Ngọc Lợi (Hải Dương), Trần Tuấn Anh (Khánh Hòa).

*NGUYỄN MINH HÀ*

---

## Bài L1/260

*Một bình hình lập phương, mỗi cạnh $a = 1\text{ m}$, chứa không khí với áp suất bằng áp suất khí quyển $p_0 = 10^5\text{ N/m}^2$ và được ngăn đôi bằng một pittông mỏng $P$. Qua một vòi nước $V$ ở nửa bên trái người ta giữ pittông và cho nước vào ngăn trái một cách từ từ cho đến mức $h = \dfrac{a}{2}$. Hỏi khi pittông không bị giữ thì nó dịch chuyển một đoạn bằng bao nhiêu? Bỏ qua ma sát giữa pittông và thành bình, bỏ qua áp suất của hơi nước. Bình chứa ở trong điều kiện đẳng nhiệt. Biết $g = 10\text{ m/s}^2$ và khối lượng riêng của nước $D = 10^3\text{ kg/m}^3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-03-l1-260.svg' | relative_url }}" alt="Hình vẽ minh họa Bài L1/260">
  <figcaption>Hình vẽ Bài L1/260</figcaption>
</figure>

### Hướng dẫn giải

Sau khi buông, pittông dịch chuyển một đoạn $x$, sau đó hợp lực tác dụng lên nó bằng không và chiều cao của cột nước là $h'$:
$$F_2 = F_1 + F_3. \tag{1}$$

Ta có:
$$h'\left(\frac{a}{2} + x\right) = h \cdot \frac{a}{2} = \frac{a^2}{4} \implies h' = \frac{a^2}{2a + 4x}.$$

Suy ra:
$$F_3 = a h' \left(D g \frac{h'}{2}\right) = \frac{D g a h'^2}{2} = \frac{D g a^5}{8(a + 2x)^2}.$$

Vì nhiệt độ khí không thay đổi nên:
$$p_0 \cdot \frac{a^3}{2} = p_1\left(\frac{a}{2} + x\right)(a - h')a \implies p_1 = \frac{a^3}{(a + 2x)(a - h')a} \cdot p_0 \implies F_1 = p_1(a - h')a = \frac{a^3}{a + 2x} \cdot p_0.$$

Tương tự:
$$p_2\left(\frac{a}{2} - x\right)a^2 = p_0 \cdot \frac{a^3}{2} \implies p_2 = \frac{a}{a - 2x} \cdot p_0 \implies F_2 = \frac{a^3}{a - 2x} \cdot p_0.$$

Thay các biểu thức của $F_1, F_2, F_3$ vào $(1)$, thay số và giải ra ta được $x = 0{,}3087\text{ cm} \approx 3{,}1\text{ mm}$ *(nguyên văn trên báo in là $x = 0{,}3087\text{ cm} \approx 0{,}31\text{ mm}$)*.

**Nhận xét.** Các bạn có lời giải đúng và gọn: Đỗ Nguyễn Nam Quân, Thái Nguyên (Đà Nẵng); Lê Minh Tuấn (Hà Nội).

*MAI ANH*

---

## Bài L2/260

*Em bé ngồi dưới sàn nhà ném một viên bi lên bàn có chiều cao $h = 1\text{ m}$ với vận tốc $v_0 = 2\sqrt{10}\text{ m/s}$. Để viên bi có thể rơi xuống mặt bàn ở xa nhất so với mép bàn $A$ thì em phải ngồi tại vị trí $B$ cách chân bàn $H$ bao xa? Lấy $g = 10\text{ m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/figures/fig-03-l2-260.svg' | relative_url }}" alt="Hình vẽ minh họa Bài L2/260">
  <figcaption>Hình vẽ Bài L2/260</figcaption>
</figure>

### Hướng dẫn giải

Để bi có thể rơi đến điểm $C$ ở xa mép bàn $A$ nhất thì quỹ đạo của bi phải đi sát mép $A$ (xem hình). Kí hiệu $\vec{v}$ là vectơ vận tốc của bi khi đi qua $A$, ta có:
$$v = \sqrt{v_0^2 - 2gh} = 2\sqrt{5}\text{ m/s},$$
và góc $\alpha$ mà $\vec{v}$ hợp với mặt bàn cho tầm xa $AC$ tính theo công thức:
$$AC = \frac{v^2 \sin 2\alpha}{g}.$$

Muốn cho $AC$ lớn nhất thì $\sin 2\alpha = 1 \implies \alpha = \dfrac{\pi}{4}$.

Ta có thành phần theo trục $Ox$ của $\vec{v}$ và $\vec{v}_0$ bằng nhau:
$$v_0 \cos\alpha_0 = v \cos\alpha \implies \alpha_0 = \frac{\pi}{3}.$$

Phương trình quỹ đạo của bi:
$$y = -\frac{1}{2}\frac{gx^2}{(v_0 \cos\alpha_0)^2} + x \cdot \operatorname{tg}\alpha_0 = -\frac{x^2}{2} + \sqrt{3}\,x.$$

Vì quỹ đạo đi qua $A$ nên tại $A$ ta có $y = h = 1\text{ m}$, và từ đó:
$$x_A = BH = \sqrt{3} - 1 \approx 0{,}732\text{ m} \quad (\text{và } x_C = \sqrt{3} + 1 \approx 2{,}732\text{ m}).$$

**Nhận xét.** Rất nhiều bạn ở các tỉnh thành (ĐHKHTN–ĐHQG Hà Nội, Thanh Hóa, Thái Nguyên, Đắc Lắc, Yên Bái, Tuyên Quang, TP Hồ Chí Minh, Khánh Hòa, Bắc Ninh, Hưng Yên, Hải Phòng, Bình Định, Đồng Nai, Quảng Trị, Tây Ninh, Trà Vinh, Ninh Thuận, Quảng Bình, Hòa Bình, Đà Nẵng, Hà Tây, Phú Thọ, Hà Tĩnh, Nghệ An, Quảng Ngãi, Vĩnh Phúc) có lời giải đúng và gọn.

*MAI ANH*

---

## Các bài toán kỉ niệm 35 năm Tạp chí Toán học và Tuổi trẻ

### Bài T1/PTTH

*Ta nói số nguyên $t$ là số tam giác nếu $t = \dfrac{n(n + 1)}{2}$ với số nguyên dương $n$. Tìm tất cả cặp số nguyên $(a, b)$ có tính chất: với mọi số nguyên $t$, $t$ là số tam giác khi và chỉ khi $at + b$ là số tam giác $(*)$.*
*(Nguyễn Minh Đức — Hà Nội)*

#### Lời giải

Đầu tiên ta có nhận xét: số nguyên $t$ là số tam giác khi và chỉ khi $8t + 1$ là số chính phương lẻ $\ge 9$.

Giả sử cặp số nguyên $(a, b)$ thỏa mãn $(*)$. Ta sẽ chứng minh $a = 1,\, b = 0$ (như vậy cặp số nguyên duy nhất thỏa mãn $(*)$ là cặp số $(1, 0)$).

Ta có $8(at + b) + 1 = a(8t + 1) + c$, trong đó kí hiệu $c = 8b + 1 - a$. Do đó tính chất $(*)$ tương đương với tính chất: với mọi $u \in \mathbb{Z}$, $u \equiv 1 \pmod 8$, $u$ là số chính phương lẻ $\ge 9$ khi và chỉ khi $au + c$ là số chính phương lẻ $\ge 9$ $(**)$.

Ta thấy ngay $a > 0$, vì nếu $a < 0$ thì tồn tại số chính phương lẻ $u \ge 9$ mà $au + c < 0$, và nếu $a = 0$, lấy $u = 9$ suy ra $c$ là số chính phương lẻ $c \ge 9$, khi đó $au + c = c$ là số chính phương lẻ với mọi $u \implies$ tính chất $(**)$ sai.

Xét $v \in \mathbb{N}^*$, $v$ lẻ $\ge 3$. Tồn tại $t_v,\, t_{v + 2} \in \mathbb{N}^*$ lẻ $\ge 3$ thỏa mãn:
$$\begin{cases} a v^2 + c = t_v^2 \\ a(v + 2)^2 + c = t_{v + 2}^2 \end{cases} \tag{1}$$

Từ $a > 0$ ta có $\lim\limits_{v \to +\infty} t_v = \lim\limits_{v \to +\infty} t_{v + 2} = +\infty$. Do đó $\lim\limits_{v \to +\infty} (t_v + \sqrt{a}\, v) = +\infty$.

Nhưng:
$$c = (t_v + \sqrt{a}\, v)(t_v - \sqrt{a}\, v). \tag{2}$$
Suy ra $\lim\limits_{v \to +\infty} (t_v - \sqrt{a}\, v) = 0$. Bởi vậy:
$$\lim_{v \to +\infty} (t_{v + 2} - t_v) = 2\sqrt{a}. \tag{3}$$

Chú ý $t_{v + 2} - t_v$ ($v = 3, 5, 7, \dots$) là dãy các số nguyên nên từ $(3)$ suy ra trừ một số hữu hạn số $v$ thì $t_{v + 2} - t_v = 2\sqrt{a}$. Hệ quả: $\sqrt{a} \in \mathbb{N}^*$.

Kết hợp với $(2)$ và nhận xét rằng nếu $t_v - \sqrt{a}\, v \ne 0$ thì $|t_v - \sqrt{a}\, v| \ge 1$, ta nhận được $c = 0$. Tức là $b = \dfrac{a - 1}{8}$.

Vì $b \in \mathbb{Z} \implies a$ là số chính phương lẻ. Nhưng nếu $a \ge 3^2$ thì $(**)$ sai với $u = 1$. Vậy $a = 1,\, b = 0$ (đpcm).

**Nhận xét.**
1. Trong gần $200$ bạn gửi lời giải tới Tòa soạn rất nhiều bạn mắc sai lầm: $at + b$ là số tam giác suy ra $t$ là số tam giác, chưa kiểm tra $t \in \mathbb{Z}$?! (dẫn đến sai lầm sau: tồn tại các số tam giác $p, q$ mà $aq + b = 1$, $ap + b = 3$, do $1$ và $3$ là các số tam giác; suy ra $a(p - q) = 2$ và do $p - q \ge 2$ nên ta có $a = 1$!).
2. Bạn Lý Minh Tuấn (12T, PTNK ĐHQG TP Hồ Chí Minh) có nhận xét rất đúng là: nếu bài toán chỉ yêu cầu "với mọi số tam giác $t$, $at + b$ cũng là số tam giác" thì theo chứng minh trên các cặp số $(a, b)$ cần tìm là hoặc $a = 0$, $b$ là số tam giác tùy ý, hoặc $a$ là số chính phương lẻ tùy ý, $b = \dfrac{a - 1}{8}$.
3. Các bạn có lời giải tốt, hoàn chỉnh hơn cả: Đỗ Quang Dương (Hòa Bình), Nguyễn Duy Tân (Vĩnh Phúc), Đào Văn Huy, Phạm Hoàng Hiệp (Hải Dương), Phạm Ngọc Hưng (Nam Định), Lê Thành Công (Thái Bình), Phạm Ngọc Huy, Nguyễn Cẩm Thạch, Trần Quang Vinh (TP Hồ Chí Minh).

*NGUYỄN MINH ĐỨC*

---

### Bài T2/THPT

*Cho $\triangle ABC$ có:*
$$m_a + m_b + m_c = \frac{\sqrt{3}}{2}(a + b + c).$$
*Chứng minh rằng xảy ra ít nhất một trong ba đẳng thức sau:*
$$m_a = \frac{\sqrt{3}}{2}a,\qquad m_b = \frac{\sqrt{3}}{2}b,\qquad m_c = \frac{\sqrt{3}}{2}c.$$
*(Nguyễn Minh Hà — Hà Nội)*

#### Lời giải *(của nhiều bạn)*

Theo giả thiết:
$$m_a + m_b + m_c = \frac{\sqrt{3}}{2}a + \frac{\sqrt{3}}{2}b + \frac{\sqrt{3}}{2}c. \tag{1}$$

Mặt khác, ta đã biết $m_a^2 + m_b^2 + m_c^2 = \dfrac{3}{4}(a^2 + b^2 + c^2)$, suy ra:
$$m_a^2 + m_b^2 + m_c^2 = \left(\frac{\sqrt{3}}{2}a\right)^2 + \left(\frac{\sqrt{3}}{2}b\right)^2 + \left(\frac{\sqrt{3}}{2}c\right)^2. \tag{2}$$

Từ $(1)$ và $(2)$ dễ dàng suy ra:
$$m_b m_c + m_c m_a + m_a m_b = \frac{\sqrt{3}}{2}b \cdot \frac{\sqrt{3}}{2}c + \frac{\sqrt{3}}{2}c \cdot \frac{\sqrt{3}}{2}a + \frac{\sqrt{3}}{2}a \cdot \frac{\sqrt{3}}{2}b. \tag{3}$$

Bình phương hai vế của $(3)$ và áp dụng công thức tính độ dài trung tuyến ta có:
$$m_a m_b m_c = \frac{\sqrt{3}}{2}a \cdot \frac{\sqrt{3}}{2}b \cdot \frac{\sqrt{3}}{2}c. \tag{4}$$

Từ $(1)$, $(3)$, $(4)$ theo định lí Viet suy ra ba số $m_a, m_b, m_c$ và ba số $\dfrac{\sqrt{3}}{2}a, \dfrac{\sqrt{3}}{2}b, \dfrac{\sqrt{3}}{2}c$ cùng là ba nghiệm của một phương trình bậc ba.

Giả sử $a \le b \le c$, ta có $\dfrac{\sqrt{3}}{2}a \le \dfrac{\sqrt{3}}{2}b \le \dfrac{\sqrt{3}}{2}c$. Theo một kết quả quen thuộc của hình học phẳng ta có $m_c \le m_b \le m_a$.

Từ các nhận xét trên ta có $m_c = \dfrac{\sqrt{3}}{2}a$, $m_b = \dfrac{\sqrt{3}}{2}b$, $m_a = \dfrac{\sqrt{3}}{2}c$. Vậy $m_b = \dfrac{\sqrt{3}}{2}b$ (đpcm).

**Nhận xét.**
1. Có $165$ bạn tham gia giải bài này, $19$ bạn giải sai. Các bạn có lời giải tốt tiêu biểu: Nguyễn Hoàng Minh (Tuyên Quang), Mai Như Ngọc (Thanh Hóa), Chu Việt Tuấn (Nghệ An), Phan Lạc Linh (Hà Tây), Vũ Văn Phong (Vĩnh Phúc), Phạm Quang Bình, Hàn Thế Anh (Hà Nội), Nguyễn Anh Quân, Ngô Quang Thông (Hải Phòng), Trần Thượng Vân Du (TP Hồ Chí Minh), Lê Văn Hóa (Huế).
2. Để đi đến đẳng thức $m_a m_b m_c = \dfrac{\sqrt{3}}{2}a \cdot \dfrac{\sqrt{3}}{2}b \cdot \dfrac{\sqrt{3}}{2}c$, nhiều bạn đã dùng các nhận xét sau: $m_a, m_b, m_c$ là độ dài ba cạnh của một tam giác và tam giác đó có diện tích bằng $\dfrac{3}{4}$ diện tích tam giác $ABC$, cùng các công thức tính diện tích tam giác.
3. Một vài bạn đã đi từ đẳng thức $m_a + m_b + m_c = \dfrac{\sqrt{3}}{2}(a + b + c)$ đến đẳng thức:
$$\left(m_a - \frac{\sqrt{3}}{2}a\right)\left(m_b - \frac{\sqrt{3}}{2}b\right)\left(m_c - \frac{\sqrt{3}}{2}c\right) = 0$$
bằng những biến đổi đại số trực tiếp và như vậy đã giải được bài toán mà không cần dùng đến định lí Viet.

*NGUYỄN MINH HÀ*
