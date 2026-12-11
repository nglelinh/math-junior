---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 224: T1/224 – T10/224 và L1/224 – L2/224)"
slug: "02-giai-bai-ky-truoc-224"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 228
month: "06"
year: 1996
magazine_pages: "2–7"
pages: "2–7"
lang: vi
permalink: /thtt/228/02-giai-bai-ky-truoc-224/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 228">
</figure>

## Bài T1/224

**Đề bài.** Tìm các chữ số khác không $a, b, c$ thỏa mãn $\overline{abbc} = \overline{ab} \times \overline{ac} \times 7$.

### Lời giải

**Cách 1.** Ta có:
$$\overline{abbc} = \overline{ab} \cdot \overline{ac} \cdot 7 \tag{1}$$
$$\begin{aligned}
(1) &\Leftrightarrow 100\overline{ab} + \overline{bc} = 7(\overline{ab})(\overline{ac}) \\
&\Leftrightarrow \overline{ab}(7\overline{ac} - 100) = \overline{bc} \\
&\Leftrightarrow 7\overline{ac} - 100 = \frac{\overline{bc}}{\overline{ab}}.
\end{aligned}$$

Vì $0 < \dfrac{\overline{bc}}{\overline{ab}} < 10$ nên $0 < 7\overline{ac} - 100 < 10$, suy ra:
$$14 < \frac{100}{7} < \overline{ac} < \frac{110}{7} < 16.$$

Vậy $\overline{ac} = 15$. Thay vào $(1)$ ta được:
$$\overline{1bb5} = \overline{1b} \times 15 \times 7 \Leftrightarrow 1005 + 110b = 1050 + 105b \Leftrightarrow 5b = 45 \Leftrightarrow b = 9.$$

Thử lại: $1995 = 19 \cdot 15 \cdot 7$. Vậy $a = 1$, $b = 9$, $c = 5$.

**Cách 2** *(của Vũ Hương Giang, 6A, Phan Chu Trinh, Hà Nội).*

Từ $(1)$ suy ra $\overline{abbc} \vdots \overline{ab}$, do đó $\overline{abbc} : \overline{ab} = \overline{10k}$ ($0 < k \le 9$).

Suy ra $\overline{10k} = \overline{ac} \cdot 7 \Rightarrow \overline{10k} \vdots 7 \Rightarrow \overline{3k} \vdots 7 \Rightarrow k = 5 \Rightarrow \overline{ac} = 15$.

Thay vào $(1)$ và suy ra $b = 9$ theo cách 1.

**Nhận xét.** Có rất nhiều bạn gửi lời giải đúng khác nhau. Chỉ có bạn *Trần Thị Mỹ An* (9A, Lương Văn Chánh, TX Tuy Hòa, Phú Yên) có nhận xét rằng bài T1/224 chính là bài T1/213 đã ra trên số báo 213 (3-1995) và đã đăng lời giải trên số báo 217 (7-1995) (cách 1).

*Tố Nguyên*

---

## Bài T2/224

**Đề bài.** Cho $a, b, c, d \in \mathbb{Z}$ và $m, n \in \mathbb{N}^*$ mà $m$ và $n$ không phải là số chính phương. Chứng minh rằng điều kiện cần và đủ để $a + b\sqrt{m} = c + d\sqrt{n}$ là $a = c$ và $b\sqrt{m} = d\sqrt{n}$.

### Lời giải

Trước hết ta chứng minh: *Nếu $n \in \mathbb{N}^*$ thì $\sqrt{n}$ chỉ có thể là số nguyên hoặc số vô tỉ* $(1)$.

Thật vậy, giả sử $\sqrt{n} = \dfrac{r}{s}$ với $(r, s) = 1$, $s > 1$. Gọi $p$ là một ước nguyên tố của $s$. Ta có:
$$s^2 n = r^2 \Rightarrow r^2 \vdots p^2 \Rightarrow r \vdots p,$$
trái giả thiết $(r, s) = 1$.

Từ giả thiết $a + b\sqrt{m} = c + d\sqrt{n}$ $(2)$ suy ra:
$$(a - c)^2 = d^2 n + b^2 m - 2bd\sqrt{mn}. \tag{3}$$

Ta phân biệt hai trường hợp:

a) Nếu $bd = 0$, chẳng hạn $b = 0$. Từ $(2)$, nếu $d \ne 0$ thì $\sqrt{n} = \dfrac{a - c}{d} \in \mathbb{Q}$, mâu thuẫn với $(1)$. Vậy $b = d = 0 \Rightarrow a = c$.

b) Nếu $bd \ne 0$. Từ $(3)$ suy ra $\sqrt{mn} \in \mathbb{Q}$.

Từ $(2)$ suy ra $a\sqrt{n} + b\sqrt{mn} = dn + c\sqrt{n} \Rightarrow (a - c)\sqrt{n} = dn - b\sqrt{mn} \in \mathbb{Q}$.

Nếu $a \ne c$ thì $\sqrt{n} \in \mathbb{Q}$, trái giả thiết. Vậy $a = c \Rightarrow b\sqrt{m} = d\sqrt{n}$.

Điều kiện đủ là hiển nhiên.

**Nhận xét.**
1. Điểm mấu chốt của bài toán là khẳng định $(1)$ (xem thêm bài $\sqrt{x} - 3 = \frac{1}{5}$ trên THTT 4/226).
2. Có một số bạn đã sai lầm khi cho rằng hiệu của hai số vô tỉ không thể là số nguyên.
3. Tổng quát hơn, nghiệm của phương trình $x^k + a_{k-1}x^{k-1} + \dots + a_1 x - n = 0$ ($a_i \in \mathbb{Z}$) chỉ có thể là số vô tỉ hoặc số nguyên.
4. Các bạn có lời giải tốt tiêu biểu: *Nguyễn Minh Hằng* (Hải Hưng), *Nguyễn Thế Vinh* (Đồng Nai), *Lê Anh Thơ* (Thanh Hóa), *Phạm Quang Vinh* (Hà Nội), *Nguyễn Trần Mạnh Quân* (Thừa Thiên Huế), cùng nhiều bạn khác.

*Đặng Hùng Thắng*

---

## Bài T3/224

**Đề bài.** Giải phương trình nghiệm nguyên:
$$x^6 + 8x^3 + 11x^2 + 28x + 12 + 3y^2 = 0. \tag{*}$$

### Lời giải

Với $x \ge 0$ thì vế trái của $(*)$ luôn luôn dương nên không có nghiệm.

Vậy $x < 0$. Ta có:
$$(*) \Leftrightarrow (x^3 + 4)^2 + 11(x + 2)^2 - 16(x + 3) + 3y^2 = 0. \tag{**}$$

Như vậy, với $x \le -3$ thì vế trái của $(**)$ luôn luôn dương, nên $x > -3$. Suy ra $x$ là số nguyên thuộc khoảng $(-3; 0)$, nên chỉ có thể nhận hai giá trị là $-1$ và $-2$. Thử trực tiếp ta thu được các nghiệm nguyên $(x; y)$ của phương trình là:
$$(-1; -2), \quad (-1; 2), \quad (-2; 0).$$

**Nhận xét.** Có 132 bài giải, trừ một vài bài nêu sót nghiệm còn tất cả đều giải đúng. Các bạn có lời giải tốt tiêu biểu: *Phạm Thị Vân Giang* (Minh Hải), *Mai Xuân Trường* (Hà Nội), *Trịnh Hoài Ân* (Hà Tây), *Đinh Cao Cường* (Quảng Bình), *Nguyễn Ngọc Minh* (Phú Yên), *Đào Thế Vũ* (Hà Nội), cùng nhiều bạn khác.

*Đặng Viễn*

---

## Bài T4/224

**Đề bài.** Cho tam giác $ABC$ cân tại $A$ ($AB = AC$). Từ $B$ kẻ $BM \perp AC$. Chứng minh rằng:
$$\frac{AM}{MC} = 2\left(\frac{AB}{BC}\right)^2 - 1.$$

### Lời giải

Bài toán chỉ đúng trong trường hợp góc $A$ nhọn. Lấy $E$ đối xứng với $C$ qua $A$. Dễ thấy $\triangle BCE$ vuông tại $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-01-t4-224.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/224">
  <figcaption>Minh họa lời giải Bài T4/224</figcaption>
</figure>

Suy ra:
$$MC = \frac{BC^2}{CE} = \frac{BC^2}{2AC}. \tag{1}$$

Mặt khác:
$$AM = AC - MC = AC - \frac{BC^2}{2AC} = \frac{2AC^2 - BC^2}{2AC}. \tag{2}$$

Từ $(1)$ và $(2)$ ta có:
$$\frac{AM}{MC} = \frac{2AC^2 - BC^2}{BC^2} = 2\left(\frac{AC}{BC}\right)^2 - 1 = 2\left(\frac{AB}{BC}\right)^2 - 1.$$

**Nhận xét.** Rất nhiều bạn trên cả nước có lời giải tốt, tiêu biểu như *Phạm Thị Vân Giang* (Minh Hải), *Đặng Minh Thanh* (Sóc Trăng), *Lục Văn Hào*, *Nguyễn Mạnh Cường* (TP HCM), *Trần Anh Hùng* (Bà Rịa – Vũng Tàu), *Trần Viết Nhật* (Quảng Nam – Đà Nẵng), *Lê Chí Thành* (Thừa Thiên – Huế), *Nguyễn Tiến Trung* (Nghệ An), *Mai Xuân Trường* (Hà Nội), *Bùi Hải Nam* (Hải Phòng), *Lâm Mạnh Tường* (Cao Bằng), v.v.

*Vũ Kim Thủy*

---

## Bài T5/224

**Đề bài.** Cho hai hình chữ nhật có chu vi bằng nhau. Một hình có các cạnh được tô màu đỏ; hình kia có các cạnh được tô màu xanh. Người ta chồng hai hình chữ nhật lên nhau sao cho phần giao của chúng là một hình bát giác. Chứng minh rằng: hình bát giác có tổng độ dài 4 cạnh màu đỏ bằng tổng độ dài 4 cạnh màu xanh.

### Lời giải

Trong hình vẽ dưới đây, hình chữ nhật cạnh đỏ $ABCD$ và hình chữ nhật cạnh xanh $A_1B_1C_1D_1$ cùng có chu vi là $p$, cắt nhau tạo thành hình bát giác $MNEFPQIK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-02-t5-224.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/224">
  <figcaption>Hai hình chữ nhật cùng chu vi cắt nhau tạo thành bát giác MNEFPQIK</figcaption>
</figure>

Đặt $m = MN + EF + PQ + IK$ và $n = NE + FP + QI + KM$. Ta có các tam giác sau đây đôi một đồng dạng vì là tam giác vuông và có một góc nhọn bằng nhau:
$$\triangle AKM, \; \triangle B_1NM, \; \triangle BNE, \; \triangle C_1FE, \; \triangle CFP, \; \triangle D_1QP, \; \triangle DQI, \; \triangle A_1KI.$$

Do đó, đặt $k = \dfrac{KA + AM}{KM}$, ta có:
$$\begin{aligned}
k &= \frac{KA + AM}{KM} = \frac{NB + BE}{NE} = \frac{FC + CP}{FP} = \frac{QD + DI}{QI} \\
&= \frac{KA + AM + NB + BE + FC + CP + QD + DI}{KM + NE + FP + QI} = \frac{p - m}{n}. \tag{1}
\end{aligned}$$

Chứng minh tương tự, ta cũng có:
$$k = \frac{p - n}{m}. \tag{2}$$

Từ $(1)$ và $(2)$, ta có $\dfrac{p - m}{n} = \dfrac{p - n}{m}$, suy ra $\dfrac{p - m - n}{n} = \dfrac{p - n - m}{m}$. Hơn nữa, hiển nhiên $p > m + n$ nên $p - m - n \ne 0$, vậy $m = n$ (đpcm).

**Nhận xét.** Các bạn có lời giải tốt tiêu biểu: *Nguyễn Thị Thanh* (Thái Bình), *Trần Ngọc Anh* (Nam Hà), *Nguyễn Mạnh Hà* (Hà Tây), *Nguyễn Tuấn Anh* (Đắk Lắk), *Nguyễn Đức Thuận* (Thanh Hóa), *Phạm Minh Hùng* (TP Hồ Chí Minh), *Phạm Thu Hương* (Hải Phòng), *Hoàng Văn Tuấn* (Ninh Bình).

*Đặng Viễn*

---

## Bài T6/224

**Đề bài.** Cho dãy $x_n$ thỏa mãn:
$$x_3 = \cos\frac{\pi}{9}, \qquad x_{n+1} = 3x_n - 1.$$
Tìm $\lim\limits_{n \to \infty} x_n$.

### Lời giải

Ta có:
$$x_{n+1} - \frac{1}{2} = 3\left(x_n - \frac{1}{2}\right).$$

Từ đó:
$$x_n = 3^{n-3}\left(x_3 - \frac{1}{2}\right) + \frac{1}{2}.$$

Dễ thấy vì $\cos\dfrac{\pi}{3} = \dfrac{1}{2} = 4\cos^3\dfrac{\pi}{9} - 3\cos\dfrac{\pi}{9}$ nên:
$$x_3 - \frac{1}{2} = \cos\frac{\pi}{9} - \left(4\cos^3\frac{\pi}{9} - 3\cos\frac{\pi}{9}\right) = 4\cos\frac{\pi}{9}\left(1 - \cos^2\frac{\pi}{9}\right) > 0.$$

Thành thử $\lim\limits_{n \to \infty} x_n = +\infty$.

**Nhận xét.**
1. Các bạn có lời giải tốt tiêu biểu: *Nguyễn Xuân Sơn* (Nghệ An), *Lê Tuấn Anh* (Hà Nội), *Nguyễn Quang Hải* (Vĩnh Phú), *Nguyễn Thanh Chinh* (Hải Hưng), *Nguyễn Quang Nguyên* (Hà Tây), *Nguyễn Nhật Nam* (Bà Rịa – Vũng Tàu), *Lê Văn Cường* (Thanh Hóa), *Nguyễn Việt Dũng* (Nghệ An), *Trần Phương*, *Nguyễn Thanh Tùng* (Hà Nội).
2. Một số bạn còn lưu ý rằng $\lim\limits_{n \to -\infty} x_n = \dfrac{1}{2}$.

*Đặng Hùng Thắng*

---

## Bài T7/224

**Đề bài.** Tìm tất cả các đa thức $P(x)$ với các hệ số thực và thỏa mãn:
$$P(0) = 0, \qquad P(x^3 + 1) = P^3(x) + 1 \quad \forall x \in \mathbb{R}.$$

### Lời giải *(của nhiều bạn)*

Từ các giả thiết của bài toán suy ra $P(1) = P(0^3 + 1) = P^3(0) + 1 = 1$. Từ đây, bằng phương pháp quy nạp theo $n$, dễ dàng chứng minh được:
$$P(x_n) = x_n \quad \forall n \in \mathbb{N}, \tag{1}$$
ở đây $x_n$ là các số hạng của dãy được xác định bởi $x_0 = 0$, $x_{n+1} = x_n^3 + 1$ ($\forall n \in \mathbb{N}$).

Vì $x_{n+1} > x_n$ ($\forall n \in \mathbb{N}$, dễ thấy) nên từ $(1)$ suy ra đa thức $Q(x) = P(x) - x$ có vô số nghiệm thực. Do vậy phải có $Q(x) \equiv 0\ \forall x \in \mathbb{R}$, hay $P(x) = x\ \forall x \in \mathbb{R}$.

Ngược lại, dễ thấy đa thức $P(x) = x$ thỏa mãn tất cả các điều kiện của bài ra.

Vậy có duy nhất đa thức cần tìm, đó là $P(x) = x$.

**Nhận xét.** Có nhiều bạn gửi lời giải, tuy nhiên nhiều bạn quên bước thử lại. Các bạn có lời giải đúng tiêu biểu: *Nguyễn Hoàng Giang* (Bắc Thái), *Lê Huy Tiến*, *Đinh Trung Hằng* (Hà Nội), *Đỗ Hồng Sơn*, *Trịnh Hữu Trang* (Thanh Hóa), *Phạm Tuấn Anh*, *Nguyễn Xuân Sơn* (Nghệ An), *Phạm Hồng Thái* (Quảng Bình), *Đinh Trung Hoàng* (Huế), *Trần Minh Đông*, *Phạm Ngọc Tân* (Phú Yên), *Nguyễn Lê Lực* (TP HCM), *Nguyễn Nhật Nam* (Bà Rịa – Vũng Tàu), *Phạm Hoài Lăng* (Đồng Nai), *Phan Thanh Hải* (Lâm Đồng).

*Nguyễn Khắc Minh*

---

## Bài T8/224

**Đề bài.** Tam giác $ABC$ có $AB = c$, $BC = a$, $CA = b$. Chứng minh rằng:
$$a^2(1 - \sqrt{3}\cot A) + b^2(1 - \sqrt{3}\cot B) + c^2(1 - \sqrt{3}\cot C) \ge 0. \tag{1}$$

### Lời giải *(đa số các bạn)*

Sử dụng Định lí hàm số sin trong tam giác, ta có:
$$\begin{aligned}
(1) &\Leftrightarrow 4R^2\left[\sin^2 A + \sin^2 B + \sin^2 C - \sqrt{3}(\sin A\cos A + \sin B\cos B + \sin C\cos C)\right] \ge 0 \\
&\Leftrightarrow \sin^2 A + \sin^2 B + \sin^2 C \ge \frac{\sqrt{3}}{2}(\sin 2A + \sin 2B + \sin 2C) \\
&\Leftrightarrow \sin^2 A + \sin^2 B + \sin^2 C \ge 2\sqrt{3}\sin A\sin B\sin C. \tag{2}
\end{aligned}$$

Sử dụng bất đẳng thức $\sin A\sin B\sin C \le \dfrac{3\sqrt{3}}{8}$, theo bất đẳng thức Côsi ta có:
$$\sin^2 A + \sin^2 B + \sin^2 C \ge 3\sqrt[3]{(\sin A\sin B\sin C)^2} = \frac{3\sin A\sin B\sin C}{\sqrt[3]{\sin A\sin B\sin C}} \ge \frac{3\sin A\sin B\sin C}{\sqrt[3]{\dfrac{3\sqrt{3}}{8}}} = 2\sqrt{3}\sin A\sin B\sin C \quad (\text{đpcm}).$$

Dấu đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

**Nhận xét.** Còn rất nhiều cách giải khác theo kiểu các phép biến đổi trên. Rất nhiều bạn học sinh ở 18 tỉnh, thành phố trên cả nước có lời giải tốt.

*Nguyễn Văn Mậu*

---

## Bài T9/224

**Đề bài.** Gọi $a, b, c$ là độ dài các cạnh $BC, CA, AB$ của một tam giác $ABC$; $R$ và $r$ là bán kính các đường tròn ngoại tiếp và nội tiếp của tam giác. Chứng minh bất đẳng thức:
$$\frac{r}{R} + \frac{(a - b)^2 + (b - c)^2 + (c - a)^2}{16R^2} \le \frac{1}{2}. \tag{*}$$

### Lời giải 1 *(của Nguyễn Quang Hải, 12 CT, Trường PTTH chuyên Hùng Vương, Vĩnh Phú)*

Gọi $H, O$ và $I$ lần lượt là trực tâm, tâm các đường tròn ngoại tiếp và nội tiếp tam giác, ta có các hệ thức véctơ sau đây:
$$\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}, \qquad a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}.$$

Từ đó suy ra:
$$2p\overrightarrow{OI} = a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC} \Rightarrow 2p\overrightarrow{IH} = (2p - a)\overrightarrow{OA} + (2p - b)\overrightarrow{OB} + (2p - c)\overrightarrow{OC}. \tag{1}$$

Bình phương hai vế của $(1)$, sau khi thay $2\overrightarrow{OB}\cdot\overrightarrow{OC} = 2R^2 - a^2$, $2\overrightarrow{OC}\cdot\overrightarrow{OA} = 2R^2 - b^2$, $2\overrightarrow{OA}\cdot\overrightarrow{OB} = 2R^2 - c^2$ và sử dụng hằng đẳng thức $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca)$ rồi rút gọn, ta được:
$$IH^2 = 4R^2 - 8Rr - (a^2 + b^2 + c^2 - ab - bc - ca) = 4R^2 - 8Rr - \frac{1}{2}\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] \ge 0.$$

Từ đó suy ra:
$$8R^2 \ge 16Rr + (a - b)^2 + (b - c)^2 + (c - a)^2$$
và thu được bất đẳng thức $(*)$ cần tìm. Dấu đẳng thức đạt được khi và chỉ khi $I \equiv H \Leftrightarrow a = b = c$, nghĩa là tam giác $ABC$ đều.

### Lời giải 2

Chiếu $O$ và $I$ lên một trong các đường thẳng $BC, CA$ hoặc $AB$; chẳng hạn chiếu lên $CA$ được $O'$ và $I'$. Ta có $CO' = \dfrac{b}{2}$, $CI' = p - c = \dfrac{a + b - c}{2}$.

Thế thì $O'I' \le OI$, rồi sử dụng công thức Ơle $OI^2 = R^2 - 2Rr$ ta được:
$$\frac{(c - a)^2}{4} \le R^2 - 2Rr.$$

Không mất tổng quát, giả sử $a \le b \le c$, thế thì:
$$(c - a)^2 = [(c - b) + (b - a)]^2 = (c - b)^2 + (b - a)^2 + 2(c - b)(b - a) \ge (c - b)^2 + (b - a)^2.$$

Từ đó ta được $(*)$ cần tìm.

**Nhận xét.** Một số bạn sử dụng định lí hàm sin và hệ thức $\dfrac{r}{R} = 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = \cos A + \cos B + \cos C - 1$ để chứng minh. Các bạn có lời giải tốt tiêu biểu: *Lê Triệu Phong* (Quảng Nam – Đà Nẵng), *Trần Hữu Lực* (Quảng Bình), *Lê Tuấn Anh*, *Nguyễn Vũ Hưng*, *Phan Linh*, *Trần Phương* (Hà Nội), *Trần Mạnh Tùng* (Vĩnh Phú), *Trịnh Hữu Trung* (Thanh Hóa), *Phạm Tuấn Anh*, *Nguyễn Xuân Sơn* (Nghệ An), v.v.

*Nguyễn Đăng Phất*

---

## Bài T10/224

**Đề bài.** Tứ diện đều $ABCD$ có tâm là $S$ và độ dài các cạnh bằng $2$. Một đường thẳng $\Delta$ quay quanh $S$. Gọi $A', B', C'$ và $D'$ lần lượt là hình chiếu của các đỉnh $A, B, C$ và $D$ trên $\Delta$. Tìm tất cả các vị trí của $\Delta$ sao cho tổng $SA'^4 + SB'^4 + SC'^4 + SD'^4$ đạt giá trị lớn nhất.

### Lời giải *(của Lê Văn Cường, 11T, PTTH Lam Sơn, Thanh Hóa và Nguyễn Quang Nguyên, 11CT Nguyễn Huệ, Hà Tây)*

Dựng hình lập phương $AB_1CD_1C_1DA_1B$ ngoại tiếp tứ diện đều $ABCD$, hình lập phương này có độ dài cạnh bằng $\sqrt{2}$. Chọn $D_1$ làm gốc $O$ của hệ trục tọa độ Đềcác vuông góc $Oxyz$ sao cho $A \in Ox$, $B \in Oy$ và $C \in Oz$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-03-t10-224.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/224">
  <figcaption>Tứ diện đều ABCD nội tiếp hình lập phương trong hệ tọa độ Oxyz</figcaption>
</figure>

Thế thì trong hệ tọa độ này, ta có:
$$A(\sqrt{2}, 0, 0), \quad B(0, \sqrt{2}, 0), \quad C(0, 0, \sqrt{2}), \quad D(\sqrt{2}, \sqrt{2}, \sqrt{2}), \quad S\left(\frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2}\right).$$

Suy ra:
$$\begin{cases}
\overrightarrow{SA}\left(\dfrac{\sqrt{2}}{2}, -\dfrac{\sqrt{2}}{2}, -\dfrac{\sqrt{2}}{2}\right), & \overrightarrow{SB}\left(-\dfrac{\sqrt{2}}{2}, \dfrac{\sqrt{2}}{2}, -\dfrac{\sqrt{2}}{2}\right), \\
\overrightarrow{SC}\left(-\dfrac{\sqrt{2}}{2}, -\dfrac{\sqrt{2}}{2}, \dfrac{\sqrt{2}}{2}\right), & \overrightarrow{SD}\left(\dfrac{\sqrt{2}}{2}, \dfrac{\sqrt{2}}{2}, \dfrac{\sqrt{2}}{2}\right).
\end{cases}$$

Gọi $\vec{e}(x, y, z)$ là véctơ đơn vị của đường thẳng $\Delta$ ($x^2 + y^2 + z^2 = 1$). Thế thì:
$$SA' = |\vec{e} \cdot \overrightarrow{SA}|, \quad SB' = |\vec{e} \cdot \overrightarrow{SB}|, \quad SC' = |\vec{e} \cdot \overrightarrow{SC}|, \quad SD' = |\vec{e} \cdot \overrightarrow{SD}|.$$

Từ đó ta được:
$$\begin{aligned}
s &= SA'^4 + SB'^4 + SC'^4 + SD'^4 \\
&= \frac{1}{4}\left[(-x + y + z)^4 + (x - y + z)^4 + (x + y - z)^4 + (x + y + z)^4\right] \\
&= 1 + 4(x^2 y^2 + y^2 z^2 + z^2 x^2) \le 1 + \frac{4}{3}(x^2 + y^2 + z^2)^2 = \frac{7}{3}.
\end{aligned}$$

Vậy $s_{\max} = \dfrac{7}{3} \Leftrightarrow x^2 = y^2 = z^2 = \dfrac{1}{3} \Leftrightarrow |x| = |y| = |z| = \dfrac{1}{\sqrt{3}}$.

Suy ra có 4 vị trí của $\Delta$ thỏa mãn điều kiện tổng $s$ đạt giá trị lớn nhất, tương ứng có véctơ đơn vị chỉ phương là:
$$\left(\frac{1}{\sqrt{3}}, -\frac{1}{\sqrt{3}}, -\frac{1}{\sqrt{3}}\right), \quad \left(-\frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}, -\frac{1}{\sqrt{3}}\right), \quad \left(-\frac{1}{\sqrt{3}}, -\frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}\right), \quad \left(\frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}\right).$$

Đó là 4 đường thẳng $SA, SB, SC$ và $SD$ đi qua các đỉnh của tứ diện đều.

**Nhận xét.** Ngoài hai bạn trên, còn có hai bạn cũng cho lời giải đúng: *Dương Văn Yên* (11T Phan Bội Châu) và *Hoàng Trung Tuyến* (11A PTTH Hà Trung, Thanh Hóa). Ngoài phương pháp tọa độ, các bạn có thể giải bài toán trên bằng phương pháp véctơ.

*Nguyễn Đăng Phất*

---

## Bài L1/224

**Đề bài.** Thanh $AB$ trượt lên hai cạnh của góc vuông (hình vẽ). Thanh có chiều dài $l$. Đầu $B$ chuyển động với vận tốc không đổi $v_0$. Hãy xác định phương, chiều và độ lớn của véctơ vận tốc và véctơ gia tốc của trung điểm $C$ tại thời điểm thanh làm với cạnh thẳng đứng một góc $\alpha$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-04-l1-224.svg' | relative_url }}" alt="Hình vẽ hướng dẫn giải Bài L1/224">
  <figcaption>Thanh AB trượt trên hai cạnh góc vuông xDy</figcaption>
</figure>

### Hướng dẫn giải

1. Điểm $C$ chuyển động trên đường tròn tâm $D$ bán kính bằng $l/2$. Do đó véctơ $\vec{v}_c$ vuông góc với bán kính $DC$. Chiếu $\vec{v}_c$ lên trục $Ox$ ta được:
$$v_{cx} = v_H = \frac{v_B}{2} = \frac{v_0}{2}.$$
Suy ra:
$$v_c = \frac{v_0}{2\cos\alpha}.$$

2. Vì $v_{cx} = \dfrac{v_0}{2} = \text{const}$ nên ta có $a_{cx} = 0$ và $a_{cy} = a_c$; do đó $\vec{a}_c$ hướng thẳng đứng xuống dưới. Thành phần $a_n$ của véctơ $\vec{a}_c$ theo phương $CD$ là gia tốc hướng tâm nên ta có:
$$a_c = \frac{a_n}{\cos\alpha} = \frac{v_c^2}{\dfrac{l}{2} \cdot \cos\alpha} = \frac{v_0^2}{2l\cos^3\alpha}.$$

**Nhận xét.** Các em có lời giải đúng: *Nguyễn Quang Trường* (Nghệ An), *Đoàn Hữu Thành* (Quảng Ngãi), *Nguyễn Văn Tiến* (Hà Nội), *Nguyễn Đức Minh Hoàng* (Quốc học Huế), *Nguyễn Quốc Nguyên* (Nghệ An), *Lê Thanh Hải* (Nam Hà).

*Mai Anh*

---

## Bài L2/224

**Đề bài.** Một khung dây siêu dẫn hình vuông cạnh $a$, khối lượng $m$, đặt nằm ngang trong từ trường không đều theo quy luật: $B_x = -\alpha x$; $B_y = 0$; $B_z = B_0 + \alpha z$. Khung có độ tự cảm $L$, không biến dạng. Ban đầu tâm của khung trùng với gốc tọa độ, các cạnh của khung song song với các trục $Ox, Oy$. Khung được thả tự do và trong khung không có dòng điện. Xét chuyển động của khung sau khi thả.

### Hướng dẫn giải

Vì dây siêu dẫn $R = 0$ nên $I \ne 0$ nhưng $E = RI = 0 \Rightarrow |E| = \dfrac{\Delta \Phi}{\Delta t} = 0 \Rightarrow \Phi = \text{const}$.

Khung dây rơi tịnh tiến nên $\Phi_x = 0$ và $\Phi = \Phi_z + \Phi_L = a^2(B_0 + \alpha z) + Li$.

Ban đầu $t = 0$, $z = 0$, $i = 0 \Rightarrow \Phi = a^2 B_0$, do đó:
$$a^2 B_0 = a^2(B_0 + \alpha z) + Li \Rightarrow i = -\frac{a^2 \alpha z}{L}.$$

Lực điện từ tác dụng lên các cạnh của dây: lực do $B_z$ gây ra thì triệt tiêu; lực do $B_x$ gây ra ở hai cạnh hai bên trục $z$ cùng phương, cùng hướng theo $Oz$ và có độ lớn:
$$F = 2a\left(\alpha \cdot \frac{a}{2}\right)i = a^2 \alpha i = -\frac{a^4 \alpha^2 z}{L}.$$

Phương trình chuyển động của khung dọc theo $Oz$:
$$mz'' = -mg + F \Rightarrow z'' + g + \frac{a^4 \alpha^2 z}{mL} = 0.$$

Đặt $X = z + \dfrac{mgL}{a^4 \alpha^2}$, ta được:
$$X'' + \frac{a^4 \alpha^2}{mL} X = 0 \Rightarrow X = A\sin(\omega t + \varphi).$$

Tại vị trí cân bằng $z'' = 0 \Rightarrow z = -\dfrac{mgL}{a^4 \alpha^2}$. Biên độ dao động là $A = \dfrac{mgL}{a^4 \alpha^2}$, $\varphi = \dfrac{\pi}{2}$, suy ra:
$$z = A\cos\omega t - \frac{mgL}{a^4 \alpha^2} \quad \text{với } \omega = \frac{a^2 \alpha}{\sqrt{mL}}.$$

Vậy khung dao động điều hòa theo phương trình:
$$z = \frac{mgL}{a^4 \alpha^2}\left[\cos\left(\frac{\alpha a^2}{\sqrt{mL}}t\right) - 1\right].$$

**Nhận xét.** Không có em nào có lời giải đúng.

*Mai Anh*
