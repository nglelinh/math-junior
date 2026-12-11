---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/248 – T10/248 và L1/248 – L2/248)"
slug: "03-giai-bai-ky-truoc-248"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 252
month: "06"
year: 1998
magazine_pages: "3–10, 18"
pages: "3–10, 18"
lang: vi
permalink: /thtt/252/03-giai-bai-ky-truoc-248/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 252">
</figure>

## Bài T1/248

**Đề bài.** Chứng minh rằng nếu $a \ge 4$, $b \ge 5$, $c \ge 6$ và $a^2 + b^2 + c^2 = 90$ thì $a + b + c \ge 16$.

**Lời giải** *(của rất nhiều bạn)*.
Do $a \ge 4$, $b \ge 5$, $c \ge 6$ nên ta đặt $a = 4 + x$, $b = 5 + y$, $c = 6 + z$ ($x, y, z \ge 0$). Ta có:
$$a^2 + b^2 + c^2 = (4 + x)^2 + (5 + y)^2 + (6 + z)^2 = 90$$
$$\iff x^2 + y^2 + z^2 + 8x + 10y + 12z + 77 = 90$$
$$\iff x^2 + y^2 + z^2 + 8x + 10y + 12z = 13$$
$$\implies x^2 + y^2 + z^2 + 2xy + 2yz + 2zx + 12x + 12y + 12z \ge 13$$
$$\implies (x + y + z)^2 + 12(x + y + z) \ge 13. \quad (1)$$

- Nếu $x + y + z < 1$ thì bất đẳng thức $(1)$ không xảy ra.
- Vậy $x + y + z \ge 1$. Từ đó suy ra:
$$a + b + c = 4 + 5 + 6 + x + y + z \ge 16 \quad (\text{đpcm}).$$

Dấu bằng xảy ra khi $x + y + z = 1$ tức là $x = y = 0$ và $z = 1$, khi đó $a = 4, b = 5, c = 7$.

**Nhận xét.** Có rất nhiều bạn gửi lời giải. Hầu hết các lời giải đều tốt.

*Tổ Nguyên*

## Bài T2/248

**Đề bài.** Giải hệ phương trình:
$$\begin{cases} y^3 - 6x^2 + 12x - 8 = 0 & (1) \\ z^3 - 6y^2 + 12y - 8 = 0 & (2) \\ x^3 - 6z^2 + 12z - 8 = 0 & (3) \end{cases}$$

**Lời giải.** Cộng từng vế của ba phương trình ta có:
$$(x - 2)^3 + (y - 2)^3 + (z - 2)^3 = 0. \quad (*)$$

- Nếu $x > 2$ thì từ $(1)$ ta có $y^3 = 6x(x - 2) + 8 > 8 \implies y > 2$; kết hợp với $(2)$ thì $z^3 = 6y(y - 2) + 8 > 8 \implies z > 2$. Vậy $(x - 2)^3 + (y - 2)^3 + (z - 2)^3 > 0$, không thỏa mãn $(*)$.
- Nếu $x < 2$ thì từ $(3)$ ta có $6z(z - 2) = x^3 - 8 < 0 \implies 0 < z < 2$; kết hợp với $(2)$: $6y(y - 2) = z^3 - 8 < 0 \implies 0 < y < 2$. Vậy $(x - 2)^3 + (y - 2)^3 + (z - 2)^3 < 0$, không thỏa mãn $(*)$.

Do đó $x = 2$, thay vào $(1)$ có $y = 2$, thay $y = 2$ vào $(2)$ có $z = 2$. Vậy hệ có nghiệm duy nhất $x = y = z = 2$.

**Nhận xét.**
1) Có nhiều lời giải khác nhau để dẫn đến $x = y = z = 2$. Chẳng hạn xét $f(t) = \sqrt[3]{6t^2 - 12t + 8}$ có tập giá trị là $\big[\sqrt[3]{2}; +\infty\big)$ và đồng biến với $t \ge \sqrt[3]{2}$ thì hệ có dạng:
$$\begin{cases} y = f(x) \\ z = f(y) \\ x = f(z) \end{cases}$$
Ta có $x, y, z \ge \sqrt[3]{2}$, nên khi $x > y$ thì $f(x) > f(y) \implies y > z \implies f(y) > f(z) \implies z > x$. Vậy $x > y > z > x$ vô lí. Tương tự khi $x < y$ cũng vô lí, suy ra $x = y \implies f(x) = f(y) \implies y = z$.
2) Các bạn Phạm Tuấn Anh (Thanh Hóa), Bùi Quang Minh (Hà Nam), Nguyễn Công Hảo (Hà Tây) đã giải bài toán tổng quát hơn; tuy nhiên còn tổng quát hơn được nữa.
3) Bạn Lê Thanh Tùng (9A, THCS Trưng Nhị, Hà Nội) có nhận xét đúng về xuất xứ của bài toán.
4) Nhiều bạn mắc sai lầm khi lập luận:
   - *Sai lầm 1:* "Do vai trò $x, y, z$ như nhau nên giả sử $x \ge y \ge z$". Thực ra $x, y, z$ hoán vị vòng quanh nên phải xét hai thứ tự $x \ge y \ge z$ và $y \ge x \ge z$.
   - *Sai lầm 2:* "$(z - x)(z^2 + 2x + x^2) = (z - 2)^3 \implies z - x = z - 2 \implies x = 2$".
   - *Sai lầm 3:* "Từ $y^3 - 6x^2 + 12x - 8 = z^3 - 6y^2 + 12y - 8 = x^3 - 6z^2 + 12z - 8 \iff (x-2)^3 = (y-2)^3 = (z-2)^3 \iff x = y = z = 2$".
5) Có $552$ bạn gửi lời giải và hầu hết giải đúng; một số bạn lập luận ngắn gọn, mạch lạc như Vương Đình Hiệp (Hải Dương), Ngô Quốc Anh (Đắc Lắc), Nguyễn Lương Hoàng (Bình Định), Nguyễn Hoa Cương (Khánh Hòa), Trần Tất Đạt (Đà Nẵng), Hoàng Văn Long (Hải Dương), Đặng Phương Thảo (Nam Định), Lương Thế Nhân (Bạc Liêu)...

*Lê Thống Nhất*

## Bài T3/248

**Đề bài.** Trên mặt phẳng cho $6$ điểm mà khoảng cách của chúng khác nhau từng đôi một, và không có $3$ điểm nào thẳng hàng. Nối từng cặp điểm với nhau bằng những đoạn thẳng ta thu được một số tam giác. Chứng minh rằng tồn tại một đoạn thẳng là cạnh nhỏ nhất của một tam giác và đồng thời là cạnh lớn nhất của một tam giác khác.

**Lời giải.** Quy ước gọi mỗi tam giác có $3$ đỉnh là $3$ điểm trong số $6$ điểm đã cho một cách vắn tắt là tam giác.

Với mỗi tam giác, ta tô cạnh lớn nhất của nó bởi màu xanh. Sau khi làm như thế đối với tất cả các tam giác, ta tô màu đỏ tất cả các đoạn thẳng không được tô màu xanh.

Gọi một trong $6$ điểm đã cho là $A$. Theo trên, mỗi đoạn thẳng trong số $5$ đoạn nối $A$ với $5$ điểm còn lại được tô hoặc bởi màu xanh hoặc bởi màu đỏ. Do đó, theo nguyên lí Điriclê, tồn tại $3$ đoạn có cùng màu. Gọi $3$ đoạn đó là $AB, AC, AD$. Xảy ra:

- **TH1:** $AB, AC, AD$ cùng có màu xanh. Khi đó vì cạnh lớn nhất của $\triangle BCD$ có màu xanh nên một trong các tam giác $ABC, ABD, ACD$ là tam giác có cả $3$ cạnh cùng được tô màu xanh.
- **TH2:** $AB, AC, AD$ cùng có màu đỏ. Khi đó, vì các đoạn thẳng nối được có độ dài khác nhau đôi một nên $BC, CD, DB$ tương ứng là cạnh lớn nhất của $\triangle ABC, \triangle ACD, \triangle ADB$. Suy ra $\triangle BCD$ có cả $3$ cạnh cùng được tô màu xanh.

Tóm lại, tồn tại một tam giác mà cả $3$ cạnh của nó cùng được tô màu xanh. Cạnh nhỏ nhất của tam giác này sẽ là cạnh lớn nhất của một tam giác khác (đpcm).

**Nhận xét.**
1) Bài toán trên là bài toán thi Olympic Toán của Ba Lan năm 1976 và từng được GS. Hoàng Chúng giới thiệu trên THTT số 6/1993 (tr. 1–3). Trong tổng số $160$ bạn gửi lời giải tới Tòa soạn có tới $90$ bạn cho lời giải sai hoặc không chính xác.
2) Một số bạn lập luận sai khi cho rằng nếu tô cạnh nhỏ nhất của mỗi tam giác bằng màu xanh thì trong $5$ đoạn nối từ $1$ điểm tới $5$ điểm còn lại chỉ có nhiều nhất một đoạn màu xanh.
3) Nhiều bạn đưa ra các cách tô màu khác:
   - *Cách 1:* Tô màu đỏ cạnh lớn nhất và màu xanh hai cạnh còn lại — khi đó các đoạn thẳng chia thành 3 loại (đỏ, xanh, cả hai màu) nên các lập luận tiếp theo dễ bị sai.
   - *Cách 2:* Tô màu đỏ cạnh lớn nhất và màu xanh hoặc đỏ hai cạnh còn lại — kể cả trường hợp không có đoạn nào tô cả 2 màu, sự tồn tại tam giác 3 cạnh đỏ vẫn chưa đảm bảo cạnh nhỏ nhất của nó là cạnh lớn nhất của tam giác khác.
   - *Cách 3:* Tô màu đỏ cạnh nhỏ nhất, màu xanh cạnh lớn nhất và xanh hoặc đỏ cạnh còn lại — tổng hợp nhược điểm của cả hai cách trên.
4) Nhiều bạn có lời giải tốt đến từ Vĩnh Long (Lê Đức Trí), TP Hồ Chí Minh (Ngô Trung Hiếu), Khánh Hòa (Hà Nguyên Vũ), Thừa Thiên - Huế (Trần Đình Khiêm, Phan Hà Hữu Nguyên, Hoàng Bảo Thiện, Đinh Trung Hiếu), Quảng Ngãi, Quảng Trị, Quảng Bình, Nghệ An, Thanh Hóa, Ninh Bình, Nam Định, Hà Tây, Hà Nội, Bắc Ninh, Hải Dương, Hưng Yên, Vĩnh Phúc, Phú Thọ...
5) Bạn D.T. Hiếu (Thừa Thiên - Huế) nhận xét rằng kết quả bài toán không thay đổi nếu số điểm cho trước là $5$ (nhưng đã chứng minh sai nhận xét của mình). Đề nghị bạn đọc suy nghĩ và cho ý kiến về nhận xét nêu trên.

*Nguyễn Khắc Minh*

## Bài T4/248

**Đề bài.** Các đường cao $AH, BE$ và $CF$ của tam giác nhọn $ABC$ cắt đường tròn ngoại tiếp tam giác đó tại các điểm thứ hai tương ứng $M, N, K$. Tính:
$$\frac{AM}{AH} + \frac{BN}{BE} + \frac{CK}{CF}.$$

**Lời giải.** Giả sử $I$ là trực tâm. Do $AFHC$ *(đúng ra là $AFHE$ nội tiếp và $B, F, E, C$ cùng thuộc đường tròn; hoặc $ABMC$ nội tiếp)* và $ABMC$ là các tứ giác nội tiếp nên $\widehat{BCM} = \widehat{BAM} = \widehat{ICH}$. Suy ra $\triangle ICM$ cân tại $C$, do đó $IH = HM$. Tương tự $EN = EI$, $IF = KF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-t4-248.svg' | relative_url }}" alt="Tam giác nhọn ABC với các đường cao AH, BE, CF cắt đường tròn ngoại tiếp (O) tại M, N, K">
  <figcaption>Hình bài T4/248.</figcaption>
</figure>

Do đó:
$$\begin{aligned}
\frac{AM}{AH} + \frac{BN}{BE} + \frac{CK}{CF} &= 3 + \frac{HM}{AH} + \frac{KF}{CF} + \frac{NE}{BE} \\
&= 3 + \frac{IH}{AH} + \frac{IF}{CF} + \frac{IE}{BE} \\
&= 3 + \frac{S_{BIC}}{S_{ABC}} + \frac{S_{AIB}}{S_{ABC}} + \frac{S_{AIC}}{S_{ABC}} = 3 + \frac{S_{ABC}}{S_{ABC}} = 4.
\end{aligned}$$

**Nhận xét.** Bài này còn có thể giải theo nhiều cách khác. Rất nhiều bạn trên cả nước gửi lời giải tốt (Lào Cai, Yên Bái, Thái Nguyên, Vĩnh Phúc, Bắc Ninh, Hưng Yên, Hải Dương, Bắc Giang, Hòa Bình, Quảng Ninh, Hà Tây, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên - Huế, Quảng Nam, Quảng Ngãi, Bình Định, Phú Yên, Khánh Hòa, Đồng Nai, Đắc Lắc, Bà Rịa - Vũng Tàu, TP Hồ Chí Minh, Tây Ninh, Vĩnh Long, Đồng Tháp, Bạc Liêu, Cà Mau).

*Vũ Kim Thủy*

## Bài T5/248

**Đề bài.** Cho tam giác đều $ABC$, đường tròn nội tiếp của tam giác tiếp xúc với $3$ cạnh $BC, CA, AB$ lần lượt tại $A', B', C'$. Gọi $M$ là một điểm bất kì trên cung nhỏ $B'C'$ và $H, K, L$ lần lượt là hình chiếu của $M$ lên các cạnh $BC, AC, AB$. Chứng minh rằng $\sqrt{MH} = \sqrt{MK} + \sqrt{ML}$.

**Lời giải.** Gọi giao điểm của $MH$ với $C'B'$ là $J$, của $AA'$ với $C'B'$ là $I$. Ta đã biết kết quả sau:
$$ML + MK + MJ = AI = A'I.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-t5-248.svg' | relative_url }}" alt="Tam giác đều ABC với đường tròn nội tiếp tiếp xúc tại A', B', C' và điểm M trên cung nhỏ B'C'">
  <figcaption>Hình bài T5/248.</figcaption>
</figure>

Mặt khác, điều phải chứng minh tương đương với:
$$MH = MK + ML + 2\sqrt{MK \cdot ML}$$
$$\iff MJ + JH = MK + ML + 2\sqrt{MK \cdot ML}.$$
Mà $JH = IA' = ML + MK + MJ$ nên đẳng thức trên tương đương:
$$2MJ = 2\sqrt{MK \cdot ML} \iff MJ = \sqrt{MK \cdot ML}. \quad (1)$$

Ta có:
$$\widehat{MKJ} = \widehat{MB'J} = \widehat{MC'L} = \widehat{MJL}.$$
Tương tự ta có $\widehat{MJK} = \widehat{MLJ}$, nên $\triangle MLJ \sim \triangle MJK$, suy ra $MJ^2 = MK \cdot ML$, hay $(1)$ đúng. Từ đó suy ra điều phải chứng minh.

**Nhận xét.** Rất nhiều bạn học sinh THCS trên cả nước (Lào Cai, Thái Nguyên, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hải Dương, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Quảng Ngãi, Khánh Hòa, Đắc Lắc, TP Hồ Chí Minh, Vĩnh Long, Cà Mau) gửi lời giải tốt.

*Vũ Kim Thủy*

## Bài T6/248

**Đề bài.** Với mọi $n \in \mathbb{N}$, kí hiệu $T(n)$ là tổng các chữ số của $n$ viết trong hệ thập phân.
a) Chứng minh rằng $\alpha T(\beta) + \beta T(\alpha) - 2T(\alpha\beta) \vdots 9$.
b) Tính $Q = \displaystyle\sum_{k=1}^{1998} T(k)$.

**Lời giải** *(của bạn Nguyễn Xuân Thành, 10A THCB Đào Duy Từ, TP Thanh Hóa)*.

a) Dễ thấy với mọi $\alpha \in \mathbb{N}$ thì $T(\alpha) \equiv \alpha \pmod{9}$. Vậy:
$$\alpha T(\beta) \equiv \alpha\beta \pmod{9}, \quad \beta T(\alpha) \equiv \alpha\beta \pmod{9}, \quad T(\alpha\beta) \equiv \alpha\beta \pmod{9}.$$
Suy ra:
$$\alpha T(\beta) + \beta T(\alpha) - 2T(\alpha\beta) \equiv \alpha\beta + \alpha\beta - 2\alpha\beta \equiv 0 \pmod{9}.$$

b) Ta viết:
$$Q = \sum_{k=1}^{1998} T(k) = \sum_{k=1}^{999} \big[T(k) + T(1999 - k)\big].$$
Dễ thấy với $1 \le k \le 999$ thì phép cộng $k + (1999 - k) = 1999$ không có nhớ ở bất kì hàng nào, nên:
$$T(k) + T(1999 - k) = T(1999) = 1 + 9 + 9 + 9 = 28.$$
Do đó $Q = 28 \times 999 = 27972$.

**Nhận xét.** Bài này được rất đông các bạn tham gia giải. Câu b) có thể giải theo nhiều cách, trong đó cách ghép cặp như trên là ngắn gọn nhất; tuy vậy cũng không ít bạn tính sai câu b). Các bạn có lời giải tốt tiêu biểu: Đặng Hoàng Minh Hiếu (Thái Bình), Nguyễn Thanh Tùng, Nguyễn Đức Mạnh (Hà Nội), Trần Đại Nghĩa, Lê Đình Tiến (Hải Dương), Nguyễn Đức Trường (Nghệ An), Lưu Văn Mạnh (Thanh Hóa), Trần Đình Khiêm, Đinh Trung Hiếu (Thừa Thiên - Huế), Võ Duy (Khánh Hòa), Nguyễn Trung Hiếu (Vĩnh Phúc), Nguyễn Chí Trung Kiên (Vĩnh Long), Lê Đại Dương (Đà Nẵng), Trịnh Việt Anh (Hải Phòng), Lê Anh Dũng (Đắc Lắc), Lê Thọ Kha (Quảng Trị), Lê Văn Cường (Ninh Bình)...

*Đặng Hùng Thắng*

## Bài T7/248

**Đề bài.** Chứng minh đẳng thức:
$$\left(1 - C_n^2 + C_n^4 - \dots\right)^2 + \left(C_n^1 - C_n^3 + C_n^5 - \dots\right)^2 = 2^n.$$

**Lời giải** *(của đa số các bạn)*.
Xét số phức $z = 1 + i$. Ta có khai triển:
$$(1 + i)^n = \left(1 - C_n^2 + C_n^4 - \dots\right) + i\left(C_n^1 - C_n^3 + C_n^5 - \dots\right).$$
Lấy môđun hai vế:
$$|z^n| = |(1 + i)^n| = \left(\sqrt{2}\right)^n \quad (1)$$
và:
$$|(1 + i)^n| = \sqrt{\left(1 - C_n^2 + C_n^4 - \dots\right)^2 + \left(C_n^1 - C_n^3 + C_n^5 - \dots\right)^2}. \quad (2)$$
Từ $(1)$ và $(2)$ suy ra ngay điều phải chứng minh.

**Nhận xét.** Nhiều bạn giải trực tiếp bằng phương pháp quy nạp toán học. Đông đảo học sinh các tỉnh, thành phố (Hà Nội, TP Hồ Chí Minh, Đà Nẵng, Trà Vinh, Tây Ninh, Quảng Ninh, Phú Thọ, Bình Định, Thái Nguyên, Đồng Nai, Ninh Bình, Hà Tây, Yên Bái, Vĩnh Long, Bạc Liêu, Quảng Trị, Nam Định, Thái Bình, Hải Dương, Quảng Bình, Quảng Ngãi, Hải Phòng, Bắc Giang, Đắc Lắc, Nghệ An, Khánh Hòa, Vĩnh Phúc, Hòa Bình, Thanh Hóa...) đã gửi lời giải đúng.

*Nguyễn Văn Mậu*

## Bài T8/248

**Đề bài.** Tìm tất cả các số nguyên dương $x, y, z$ thỏa mãn phương trình:
$$\sqrt{x + 2\sqrt{3}} = \sqrt{y} + \sqrt{z}.$$

**Lời giải.** Giả sử $(x, y, z)$ là nghiệm nguyên dương của phương trình đã cho. Khi đó:
$$\sqrt{x + 2\sqrt{3}} = \sqrt{y} + \sqrt{z} \implies x + 2\sqrt{3} = y + z + 2\sqrt{yz}$$
$$\implies [x - (y + z)]^2 + 4\sqrt{3}[x - (y + z)] + 12 = 4yz. \quad (1)$$

Từ $(1)$ suy ra $x = y + z$ *(bản in gốc in nhầm $x = y = z$)* $(2)$, vì nếu ngược lại, $x \ne y + z$, thì $\sqrt{3}$ là số hữu tỉ (vô lí!) do:
$$(1) \iff \sqrt{3} = \frac{4yz - 12 - [x - (y + z)]^2}{4[x - (y + z)]}.$$

Với $x = y + z$, từ $(1)$ ta được $yz = 3$ *(bản in gốc in thiếu chữ $z$ thành $y = 3$)* $\implies (y = 1, z = 3)$ hoặc $(y = 3, z = 1)$. Vì thế từ $(2)$ ta được $x = 4$.

Bằng phép thử trực tiếp, dễ thấy $(x = 4, y = 3, z = 1)$ và $(x = 4, y = 1, z = 3)$ thỏa mãn phương trình đã cho.

**Nhận xét.**
1) Có $500$ bạn gửi lời giải tới Tòa soạn, trong đó $191$ bạn bậc THCS và $309$ bạn bậc THPT.
2) Có một bạn giải sai do nhầm $\sqrt{3}$ là số nguyên; một số bạn giải quá vắn tắt vì bỏ qua bước chứng minh $yz = 3$ (hoặc $x = y + z$).

*Nguyễn Khắc Minh*

## Bài T9/248

**Đề bài.** Giả sử $M$ là điểm nằm trong tam giác $ABC$ sao cho $\widehat{AMC} = 90^\circ$, $\widehat{AMB} = 150^\circ$ và $\widehat{BMC} = 120^\circ$. Gọi $P, Q, R$ là tâm của các đường tròn ngoại tiếp các tam giác $AMC, AMB$ và $BMC$. Hãy so sánh diện tích của hai tam giác $PQR$ và $ABC$.

**Lời giải** *(của Lê Minh Đức, 12A1 PTTH chuyên Yên Bái)*.

Dễ thấy $A, M$ đối xứng với nhau qua $PQ$; $B, M$ đối xứng với nhau qua $QR$; $C, M$ đối xứng với nhau qua $RP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-t9-248.svg' | relative_url }}" alt="Tam giác ABC với điểm M bên trong và ba tâm đường tròn ngoại tiếp P, Q, R">
  <figcaption>Hình bài T9/248.</figcaption>
</figure>

Vậy:
$$\begin{cases} S(MPQ) = S(APQ) \\ S(MQR) = S(BQR) \\ S(MRP) = S(CRP) \\ S(PQR) = S(PQR) \end{cases} \implies 2S(PQR) = S(AQBRC) \implies S(PQR) = \frac{1}{2}S(AQBRC).$$
*(Lưu ý: ở đây $P$ là trung điểm $AC$ vì $\widehat{AMC} = 90^\circ$, nên $S(APQ) + S(CRP) + S(BQR) + S(PQR) = S(AQBRC)$.)*

Cũng vì sự đối xứng nói trên ta có:
$$\widehat{AQB} = 2\widehat{PQR} = 2(180^\circ - \widehat{AMB}) = 2(180^\circ - 150^\circ) = 60^\circ,$$
$$\widehat{BRC} = 2\widehat{QRP} = 2(180^\circ - \widehat{BMC}) = 2(180^\circ - 120^\circ) = 120^\circ.$$

Vậy:
$$\begin{aligned}
S(PQR) &= \frac{1}{2}S(AQBRC) = \frac{1}{2}\big[S(ABC) + S(AQB) + S(BRC)\big] \\
&= \frac{1}{2}\left[S(ABC) + \frac{\sqrt{3}\,AB^2}{4} + \frac{CB^2}{4\sqrt{3}}\right] \\
&\ge \frac{1}{2}S(ABC) + \frac{1}{4}AB \cdot CB \\
&> \frac{1}{2}S(ABC) + \frac{1}{2} \cdot \frac{1}{2}AB \cdot CB \sin\widehat{ABC} \quad (\text{vì } \widehat{ABC} < 90^\circ) \\
&= \frac{1}{2}S(ABC) + \frac{1}{2}S(ABC) = S(ABC).
\end{aligned}$$

Tóm lại $S(PQR) > S(ABC)$.

**Nhận xét.**
1) Có khoảng $250$ bạn giải bài này, đa số đều giải đúng.
2) Bạn Nguyễn Duy Tâm (11A, PTTH chuyên Vĩnh Phúc) đã đề xuất bài toán tổng quát: *Cho $\triangle ABC$, $M$ nằm trong tam giác; $P, Q, R$ thứ tự là tâm đường tròn ngoại tiếp $\triangle AMC, \triangle AMB, \triangle BMC$. Khi đó $S(PQR) \ge S(ABC)$*, đồng thời phát biểu bất đẳng thức trên dưới dạng lượng giác.
3) Bạn Đỗ Tuyết Nhung (Hà Nội - Amsterdam) đã giải bài toán này bằng công cụ tích ngoài của hai vectơ.
4) Các bạn có lời giải tốt tiêu biểu: Lê Đại Dương (Đà Nẵng), Đỗ Hoàng Hiệp (Vĩnh Phúc), Nguyễn Đức Giang, Vũ Thái Hòa (Hà Nội), Lê Thành Công (Thái Bình), Trần Quang Vinh (Nam Định), Trần Bá Đôn (Thừa Thiên - Huế), Bùi Minh Khoa (Trà Vinh).

*Nguyễn Minh Hà*

## Bài T10/248

**Đề bài.** Cho tam giác $ABC$ ($BC = a$, $CA = b$, $AB = c$). Gọi $A_1, B_1, C_1$ lần lượt là giao điểm của các đường phân giác trong của các góc $A, B, C$ với các cạnh đối diện. Qua $A, B, C$ kẻ các đường thẳng song song với $B_1C_1, C_1A_1, A_1B_1$, chúng cắt nhau tạo thành tam giác $A_2B_2C_2$. Chứng minh:
$$S_{A_2B_2C_2} = \frac{(a + b)(b + c)(c + a)}{8R},$$
với $R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$.

**Lời giải.**

**Bổ đề 1.** *Cho các tam giác $ABC, A_1B_1C_1, A_2B_2C_2$ thỏa mãn điều kiện: $A_1, B_1, C_1$ theo thứ tự thuộc các đoạn $BC, CA, AB$; $A, B, C$ theo thứ tự thuộc các đoạn $B_2C_2, C_2A_2, A_2B_2$; $B_1C_1 \parallel B_2C_2$, $C_1A_1 \parallel C_2A_2$, $A_1B_1 \parallel A_2B_2$. Khi đó:*
$$S^2(ABC) = S(A_1B_1C_1) \cdot S(A_2B_2C_2).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-t10-248-h1.svg' | relative_url }}" alt="Hình minh họa Bổ đề 1 bài T10/248">
  <figcaption>Hình 1 (Bổ đề 1).</figcaption>
</figure>

*Chứng minh.* Nối $A_2C_1, A_2B_1$. Ta thấy:
$$\begin{cases} S(A_2C_1A_1) = S(BC_1A_1) & (A_2B \parallel A_1C_1) \\ S(A_2B_1A_1) = S(CB_1A_1) & (A_2C \parallel A_1B_1) \end{cases}$$
Suy ra:
$$S(ABC) = S(AC_1A_1B_1) + S(BC_1A_1) + S(CB_1A_1) = S(AC_1A_1B_1) + S(A_2C_1A_1) + S(A_2B_1A_1) = S(AC_1A_2B_1). \quad (1)$$

Gọi $h, h_1, h_2$ là các khoảng cách từ $A$ tới $B_1C_1$, $A_2$ tới $B_1C_1$, $A_2$ tới $B_2C_2$. Dễ thấy $h + h_1 = h_2$. Vậy:
$$\begin{aligned}
S(AC_1A_2B_1) &= S(AC_1B_1) + S(A_2C_1B_1) = \frac{1}{2}h \cdot B_1C_1 + \frac{1}{2}h_1 \cdot B_1C_1 = \frac{1}{2}(h + h_1)B_1C_1 \\
&= \frac{1}{2}h_2 \cdot B_2C_2 \cdot \frac{B_1C_1}{B_2C_2} = S(A_2B_2C_2)\sqrt{\frac{S(A_1B_1C_1)}{S(A_2B_2C_2)}} \quad (\text{vì } \triangle A_1B_1C_1 \sim \triangle A_2B_2C_2) \\
&= \sqrt{S(A_1B_1C_1) \cdot S(A_2B_2C_2)}. \quad (2)
\end{aligned}$$
Từ $(1)$ và $(2)$ suy ra $S^2(ABC) = S(A_1B_1C_1) \cdot S(A_2B_2C_2)$.

**Bổ đề 2.** *Cho $\triangle ABC$, $M$ là điểm bất kì trong tam giác. $AM, BM, CM$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Khi đó:*
$$S(A_1B_1C_1) = \frac{2xyz}{(y + z)(z + x)(x + y)} \cdot S(ABC),$$
*ở đây $x = S(MBC)$, $y = S(MCA)$, $z = S(MAB)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-t10-248-h2.svg' | relative_url }}" alt="Hình minh họa Bổ đề 2 bài T10/248">
  <figcaption>Hình 2 (Bổ đề 2).</figcaption>
</figure>

*Chứng minh.* Ta có:
$$S(MB_1C_1) = \frac{MB_1}{MB} \cdot \frac{MC_1}{MC} \cdot S(MBC) = \frac{MB_1}{MB} \cdot \frac{MC_1}{MC} \cdot \frac{MA_1}{AA_1} \cdot S(ABC).$$
Dễ thấy:
$$\frac{MB_1}{MB} = \frac{y}{x + z}, \quad \frac{MC_1}{MC} = \frac{z}{x + y}, \quad \frac{MA_1}{AA_1} = \frac{x}{x + y + z} = \frac{x}{S(ABC)}.$$
Suy ra:
$$S(MB_1C_1) = \frac{xyz}{(x + z)(x + y)}.$$
Tương tự:
$$S(MC_1A_1) = \frac{xyz}{(y + z)(y + x)}, \quad S(MA_1B_1) = \frac{xyz}{(z + x)(z + y)}.$$
Vậy:
$$\begin{aligned}
S(A_1B_1C_1) &= S(MB_1C_1) + S(MC_1A_1) + S(MA_1B_1) \\
&= xyz\left[\frac{1}{(x + z)(x + y)} + \frac{1}{(y + z)(y + x)} + \frac{1}{(z + x)(z + y)}\right] \\
&= \frac{2xyz(x + y + z)}{(x + y)(y + z)(z + x)} = \frac{2xyz}{(x + y)(y + z)(z + x)} \cdot S(ABC).
\end{aligned}$$

**Áp dụng vào bài toán.**
Nhờ Bổ đề 1, ta có:
$$S(A_2B_2C_2) = \frac{S^2(ABC)}{S(A_1B_1C_1)}. \quad (1)$$
Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Ta có:
$$\frac{S(IBC)}{a} = \frac{S(ICA)}{b} = \frac{S(IAB)}{c}.$$
Theo Bổ đề 2, ta có:
$$S(A_1B_1C_1) = \frac{2abc}{(a + b)(b + c)(c + a)} S(ABC). \quad (2)$$
Từ $(1)$ và $(2)$ suy ra:
$$S(A_2B_2C_2) = \frac{(a + b)(b + c)(c + a) S(ABC)}{2abc}.$$
Vì $S(ABC) = \dfrac{abc}{4R}$ nên:
$$S(A_2B_2C_2) = \frac{(a + b)(b + c)(c + a)}{8R}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-t10-248-h3.svg' | relative_url }}" alt="Hình 3 áp dụng cho tâm nội tiếp I bài T10/248">
  <figcaption>Hình 3 (Áp dụng với tâm nội tiếp $I$).</figcaption>
</figure>

**Nhận xét.**
1) Có khoảng $250$ bạn giải bài này, đa số giải đúng.
2) Hai bổ đề 1, 2 là những kết quả cơ bản của hình học phẳng và bài toán này là hệ quả trực tiếp của chúng.
3) Một bạn lớp 11A, PTTH chuyên Thái Bình có ý định mở rộng bổ đề cho đa giác — không đúng đâu!
4) Bổ đề 2 có kết quả tương tự cho tứ diện. Bạn đọc hãy tự phát biểu và chứng minh.
5) Các bạn có lời giải tốt tiêu biểu: Hoàng Tùng, Lê Hải Bình (Hà Nội), Phan Thị Thu Hằng (Đồng Nai), Vũ Mạnh Cường (Vĩnh Phúc), Triệu Tuấn Đạt, Vũ Ngọc Minh (Hải Phòng), Đào Thị Chi (Bắc Giang), Trương Yến Nhi (Bạc Liêu), Trần Thế Vinh (Hải Dương).

*Nguyễn Minh Hà*

## Bài L1/248

**Đề bài.** Một quả cầu có thể tích $V = 50\text{ cm}^3$, có khối lượng $m = 10\text{ g}$, được gắn vào một sợi dây mảnh. Đầu còn lại của sợi dây được gắn với đáy bể đựng chất lỏng. Khối lượng riêng của chất lỏng $D = 1500\text{ kg/m}^3$. Đẩy cho dây neo quả cầu lệch khỏi phương thẳng đứng $5^\circ$ rồi thả tay cho quả cầu dao động. Chiều dài của dây neo $l = 1\text{ m}$. Trong khi dao động quả cầu luôn luôn ở trong lòng chất lỏng. Ma sát giữa quả cầu và chất lỏng được bỏ qua. Chứng minh quả cầu dao động điều hòa, lập phương trình dao động.

**Lời giải.** Chọn trục tọa độ $Ox$, gốc $O$ trùng với vị trí cân bằng của quả cầu, chiều dương hướng sang trái. Quả cầu chịu tác dụng của $3$ lực: trọng lực $\vec{P}$ ($P = mg$), lực đẩy Acsimét $\vec{F}_A$ ($F_A = DVg$) và lực căng $\vec{T}$ của dây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-l1-248.svg' | relative_url }}" alt="Con lắc ngược trong chất lỏng và sơ đồ phân tích lực tại M">
  <figcaption>Sơ đồ con lắc và phân tích lực bài L1/248.</figcaption>
</figure>

Ở thời điểm $t$, góc lệch là $\alpha$, quả cầu ở vị trí $M$ có tọa độ $x$, với $\sin\alpha \approx \dfrac{x}{l}$. Hợp lực tác dụng lên quả cầu theo phương tiếp tuyến (lực hồi phục) là:
$$F_{hl} = -(F_A - P)\sin\alpha \approx -(F_A - P)\frac{x}{l}.$$
Áp dụng định luật II Niutơn $F_{hl} = ma = mx''$, suy ra phương trình:
$$x'' + \frac{F_A - P}{ml} x = 0.$$
Phương trình này có nghiệm $x = A\sin(\omega t + \varphi)$, với:
$$\omega = \sqrt{\frac{F_A - P}{ml}} = \sqrt{\left(\frac{DV - m}{m}\right)\frac{g}{l}} = \sqrt{65} \approx 8{,}1\text{ rad/s}.$$
*(Với $g \approx 10\text{ m/s}^2$, $DV = 1500 \times 50 \times 10^{-6} = 0{,}075\text{ kg}$, $m = 0{,}01\text{ kg}$, nên $\dfrac{DV - m}{m} \cdot \dfrac{g}{l} = 6{,}5 \times 10 = 65$.)* Chứng tỏ quả cầu dao động điều hòa.

Chọn gốc thời gian khi quả cầu đi qua vị trí cân bằng (theo chiều dương) tìm được $\varphi = 0$, biên độ $A = l \cdot \alpha_0 = \dfrac{5\pi}{180} = \dfrac{\pi}{36}\text{ m} \approx 0{,}087\text{ m}$.

Phương trình dao động: $x = 0{,}087\sin(8{,}1 t)$ (m) hoặc $\alpha = 0{,}087\sin(8{,}1 t)$ (rad). Chú ý rằng phải có điều kiện $F_A > P$ hay $m < DV$.

**Nhận xét.** Các bạn có lời giải đúng và gọn: Thi Trần Anh Tuấn (Trà Vinh), Nguyễn Việt Tiến, Trần Bảo, Lê Tiến Dũng (Quảng Trị), Nguyễn Văn Nguyên Vũ (Phú Yên), Lê Quang Nẫm (TP Hồ Chí Minh), Nguyễn Văn Hòa (Bình Thuận), Triệu Văn Dũng (Phú Thọ), Phạm Văn Yên (Vĩnh Phúc), Mai Anh Tuấn (TP Đà Nẵng).

*Mai Anh*

## Bài L2/248

**Đề bài.** Cho mạch điện xoay chiều như hình vẽ với $L = \dfrac{1}{\pi}\text{ H}$; $U_{AB} = 100\text{ V}$. Chứng tỏ rằng ta có thể tìm được một giá trị của $C$ để dòng điện hiệu dụng $I_R$ qua $R$ không phụ thuộc $R$. Tính $I_R$ khi đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-03-l2-248.svg' | relative_url }}" alt="Mạch điện xoay chiều gồm cuộn dây thuần cảm L nối tiếp với cụm R song song C">
  <figcaption>Sơ đồ mạch điện bài L2/248.</figcaption>
</figure>

**Lời giải.** Dùng phương pháp giản đồ véctơ: vẽ véctơ $\vec{U}_{OB}$ (dùng làm trục pha), từ đó dựng $\vec{I}_R$ (cùng phương $\vec{U}_{OB}$) và $\vec{I}_C \perp \vec{U}_{OB}$, vẽ $\vec{I} = \vec{I}_R + \vec{I}_C$. Sau đó vẽ $\vec{U}_{AO} \perp \vec{I}$ và $\vec{U}_{AB} = \vec{U}_{AO} + \vec{U}_{OB}$. Từ giản đồ suy ra:
$$U_{AB}^2 = U_{OB}^2 + U_{AO}^2 - 2U_{OB}U_{AO}\sin\varphi \quad \text{với } \sin\varphi = \frac{I_C}{I} = \frac{R}{\sqrt{R^2 + Z_C^2}}.$$
Do đó tìm được:
$$I = \sqrt{\frac{R^2 + Z_C^2}{R^2(Z_L - Z_C)^2 + Z_L^2 Z_C^2}} \cdot U_{AB}$$
và:
$$U_{OB} = \frac{RZ_C}{\sqrt{R^2 + Z_C^2}} \cdot I.$$
Suy ra:
$$I_R = \frac{U_{OB}}{R} = \frac{Z_C U_{AB}}{\sqrt{R^2(Z_L - Z_C)^2 + Z_L^2 Z_C^2}}.$$

Nếu $Z_L = Z_C$ thì $I_R = \dfrac{U_{AB}}{Z_L}$ không phụ thuộc $R$. Như vậy, với một tần số dòng điện $f$ bất kì, ta có thể tìm được một giá trị của $C = \dfrac{1}{L\omega^2} = \dfrac{1}{4\pi f^2}\text{ (F)}$ để $I_R$ không phụ thuộc $R$; khi đó ta có $I_R = \dfrac{50}{f}\text{ (A)}$. Chẳng hạn với $f = 50\text{ Hz}$ thì $C = \dfrac{10^{-4}}{\pi}\text{ (F)}$ và $I_R = 1\text{ A}$.

**Nhận xét.** Các bạn có lời giải đúng: Nguyễn Trung Kiên, Trần Xuân Tông (Quảng Bình), Nguyễn Mạnh Hùng (Yên Bái), Lê Tiến Dũng, Võ Như Phương, Nguyễn Việt Tiến (Quảng Trị), Nguyễn Quang Hưng (Hòa Bình), Huỳnh Hoàng Vương, Lê Đình Bình (Đắc Lắc), Nguyễn Văn Nguyên Vũ (Phú Yên), Vũ Đăng Huyền (Hải Dương), Lương Minh Đức, Trần Ngọc Hiển, Lê Duy Bình (Nghệ An), Trịnh Thị Nhiên (Thanh Hóa), Ninh Hồng Phúc (Vĩnh Long), Trương Quảng Trị (Quảng Ngãi), Lê Quang Nẫm (TP Hồ Chí Minh), Mai Anh Tuấn (TP Đà Nẵng).

*Mai Anh*

---

> **ĐÍNH CHÍNH (tr. 18):** Xin sửa lại biểu thức của **Bài T8/251** thành:
> $$1996 f(x) - \frac{1997}{1998} f\!\left(\frac{x}{1999}\right) = 1996 x^{2000}.$$
> Xin lỗi bạn đọc và tác giả.
