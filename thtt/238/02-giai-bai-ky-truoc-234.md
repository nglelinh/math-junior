---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/234 – T10/234 và L1/234 – L2/234)"
slug: "02-giai-bai-ky-truoc-234"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 238
month: "04"
year: 1997
magazine_pages: "2–9"
pages: "2–9"
lang: vi
permalink: /thtt/238/02-giai-bai-ky-truoc-234/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/238/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 238">
</figure>

## Bài T1/234

Tìm tất cả các số tự nhiên có $3$ chữ số $\overline{abc}$ trong hệ đếm thập phân sao cho
$$\begin{cases} \overline{abc} = n^2 - 1 \\ \overline{cba} = (n - 2)^2 \end{cases}$$
với $n$ là số nguyên lớn hơn $2$.

**Lời giải.** *(Dựa trên lời giải của bạn Nguyễn Thị Thanh Nha, 9T Lê Quý Đôn, Khánh Hòa và bạn Trần Quốc Hùng, 9T Phan Bội Châu, Nghệ An)*

Ta có:
$$\overline{abc} = 100a + 10b + c = n^2 - 1 \quad (1)$$
$$\overline{cba} = 100c + 10b + a = n^2 - 4n + 4 \quad (2)$$

Lấy $(1)$ trừ $(2)$ ta được:
$$99(a - c) = 4n - 5$$
suy ra $4n - 5 \,\vdots\, 99$.

Ta có $100 \le n^2 - 1 \le 999 \Rightarrow 101 \le n^2 \le 1000 \Rightarrow 11 \le n \le 31 \Rightarrow 39 \le 4n - 5 \le 119$.

Vì $4n - 5 \,\vdots\, 99$ nên $4n - 5 = 99 \Rightarrow n = 26 \Rightarrow \overline{abc} = 675$.

Thử lại thấy đúng.

**Nhận xét.** Đây là một bài toán dễ nên có rất nhiều bạn giải được bài toán này và gửi lời giải đúng về tòa soạn, tiêu biểu như các bạn: Trần Vĩnh Trung (Trà Vinh), Nguyễn Phi Hùng (Hải Hưng), Đào Thị Bích Giang (Thanh Hóa), Ngô Quốc Anh (Buôn Mê Thuột), Tạ Văn Nghiêm (Thanh Hóa), Phạm Ngọc Hưng (Vĩnh Phú), Trần Đình Khiêm (Thừa Thiên – Huế), Vũ Việt Tài (Nam Định), Lê Trung Hiếu (Quảng Bình), Bùi Phú Hưng (Quảng Ninh)...

*Đặng Hùng Thắng*

## Bài T2/234

Cho $6$ số $a, b, c, x, y, z$ thỏa:
$$\begin{cases} a + b + c = 1 \\ x^2 + y^2 + z^2 = 1 \end{cases} \quad (a > 0,\, b > 0,\, c > 0).$$
Chứng minh rằng $a(x + b) + b(y + c) + c(z + a) < 1$.

**Lời giải — Cách 1.** *(của Nguyễn Thanh Nhã, 9T, Nguyễn Du, Buôn Mê Thuột, Đắk Lắk)*

Vì $a > 0, b > 0, c > 0$ và $a + b + c = 1$ nên suy ra $a^2 + b^2 + c^2 < a + b + c = 1$ $(1)$.

Ta có:
$$A = a(x + b) + b(y + c) + c(z + a) = ax + by + cz + ab + bc + ca$$
$$\le \frac{(a^2 + x^2) + (b^2 + y^2) + (c^2 + z^2)}{2} + ab + bc + ca$$
$$= \frac{(a + b + c)^2 + x^2 + y^2 + z^2}{2} = 1.$$

Dấu "$=$" xảy ra khi và chỉ khi $a = x, b = y, c = z$; khi đó sẽ xảy ra
$$a^2 + b^2 + c^2 = x^2 + y^2 + z^2 = 1 = a + b + c,$$
trái với $(1)$. Vậy không xảy ra dấu "$=$" và ta được điều cần chứng minh.

**Cách 2.** *(của Hà Xuân Giáp, 7TN2, NK Bỉm Sơn, Thanh Hóa)*

Áp dụng bất đẳng thức Bunhiacôpski cho $6$ số $a, b, c, x, y, z$ ta được:
$$ax + by + cz \le \sqrt{a^2 + b^2 + c^2} \cdot \sqrt{x^2 + y^2 + z^2} = \sqrt{a^2 + b^2 + c^2} \quad (\text{vì } x^2 + y^2 + z^2 = 1).$$

Từ đó ta có:
$$a(x + b) + b(y + c) + c(z + a) = ax + by + cz + ab + bc + ac$$
$$\le \sqrt{a^2 + b^2 + c^2} + \frac{1 - (a^2 + b^2 + c^2)}{2} \quad (\text{vì } (a + b + c)^2 = 1)$$
$$= \frac{1}{2} - \frac{1}{2}\left[(a^2 + b^2 + c^2) - 2\sqrt{a^2 + b^2 + c^2} + 1 - 1\right]$$
$$= 1 - \frac{1}{2}\left(\sqrt{a^2 + b^2 + c^2} - 1\right)^2 < 1 \quad (\text{vì } a^2 + b^2 + c^2 < 1)\ \text{(đpcm)}.$$

**Nhận xét.**
1. Rất nhiều bạn trên cả nước (Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, Lâm Đồng, Đắk Lắk, TP. Hồ Chí Minh) có lời giải tốt, như Đặng Hồng Đăng, Trần Thị Thu Hà, Lê Cường, Ngô Quốc Hoàn, Nguyễn Tất Thắng, Trịnh Quốc Trung, Nguyễn Đình Dũng, Nguyễn Quang Vũ, Khúc Ngọc Vinh...
2. Các bạn Dương Thành An, Ngô Quốc Anh, Hoàng Hải Thủy, Tăng Thị Hà Yên (lớp 8 Toán, Nguyễn Du, Buôn Mê Thuột, Đắk Lắk) đã phát biểu và chứng minh bài toán cho $2n$ số như sau: Cho $n$ số dương $a_1, a_2, \dots, a_n$ và $n$ số $x_1, x_2, \dots, x_n$ thỏa mãn
$$a_1 + a_2 + \dots + a_n = 1, \qquad x_1^2 + x_2^2 + \dots + x_n^2 = 1.$$
Chứng minh rằng:
$$a_1(x_1 + a_2) + a_2(x_2 + a_3) + \dots + a_n(x_n + a_1) < 1.$$

*Tố Nguyên*

## Bài T3/234

Giải bất phương trình:
$$\frac{x}{x + 1} + \frac{2x}{(x + 1)(2x + 1)} + \dots + \frac{1996x}{(x + 1)(2x + 1)\cdots(1996x + 1)} > 1.$$

**Lời giải.** Ta có:
$$\frac{kx}{(x + 1)(2x + 1)\cdots(kx + 1)} = \frac{(kx + 1) - 1}{(x + 1)(2x + 1)\cdots(kx + 1)}$$
$$= \frac{1}{(x + 1)(2x + 1)\cdots[(k - 1)x + 1]} - \frac{1}{(x + 1)(2x + 1)\cdots(kx + 1)} \quad \text{với } k = \overline{1, 1996}.$$

Áp dụng kết quả trên, ước lược các số hạng thì bất phương trình đã cho tương đương với:
$$1 - \frac{1}{(x + 1)(2x + 1)\cdots(1996x + 1)} > 1 \iff (x + 1)(2x + 1)\cdots(1996x + 1) < 0.$$

Gọi vế trái là $f(x)$ thì $f(x)$ là một đa thức có $1996$ nghiệm là $x = \dfrac{-1}{l}$ với $l = \overline{1, 1996}$.

Xét dấu của $f(x)$ khi cho $x$ lần lượt đi qua các nghiệm này ta có:
$$f(x) < 0 \iff \frac{-1}{2m - 1} < x < \frac{-1}{2m} \quad \text{với } m = \overline{1, 998}.$$

Nghiệm của bất phương trình gồm $998$ khoảng cho bởi kết quả trên.

**Nhận xét.**
1. Tất cả có $166$ bạn gửi lời giải về, nhưng có $27$ bạn giải sai. Nhiều bạn đã tổng quát hóa bài toán và cho lời giải đúng.
2. Có bạn còn viết sai kí hiệu, chẳng hạn viết $x$ thuộc khoảng $\left(-\dfrac{1}{2}; -1\right)$ (?). Cần lưu ý khi viết khoảng $(a; b)$ thì $a < b$.
3. Một số bạn có lời giải tốt hơn: Tăng Thị Hà Yên, Tạ Quốc Hưng, Ngô Quốc Anh (Đắk Lắk), Trần Vĩnh Trung (Trà Vinh), Bùi Bá Hưng (Quảng Ninh), Hà Thị Phương Thảo (Thanh Hóa), Trần Thăng Long, Bùi Lê Na (Hà Nội – Amsterdam), Vũ Việt Tài, Hoàng Tiến (Nam Định)...

*Lê Thống Nhất*

## Bài T4/234

Cho nửa đường tròn đường kính $BC$ trên đó có một điểm $A$ di động. Gọi $D$ là chân đường cao $AD$ của tam giác $ABC$ và $M, N$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABD, ACD$. Chứng minh rằng đường vuông góc với $MN$ kẻ từ $A$ luôn luôn đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/238/figures/fig-02-t4-234.svg' | relative_url }}" alt="Hình vẽ Bài T4/234 — Nửa đường tròn đường kính BC, tâm nội tiếp M, N và điểm cố định I">
  <figcaption>Hình vẽ Bài T4/234</figcaption>
</figure>

**Lời giải.** Kéo dài $MN$ cắt $AB, AC$ lần lượt tại $K$ và $L$.

Từ giả thiết $AN, DN, MD, MB$ là các đường phân giác của $\triangle ACD$ và $\triangle ABD$ ta suy ra:
$$\triangle DNA \sim \triangle DMB \text{ (g.g.g)} \implies \frac{DN}{MD} = \frac{AD}{BD} \quad \left(\text{hay } \frac{ND}{AD} = \frac{MD}{BD}\right).$$

Suy ra $\triangle DMN \sim \triangle DBA$.

Từ đó $\widehat{DMN} = \widehat{DBA}$. Vậy tứ giác $MDBK$ nội tiếp. Suy ra $\widehat{AKL} = \widehat{MDB} = 45^\circ$. Suy ra $\triangle AKL$ vuông cân. Mà $AH$ là đường cao nên $\widehat{KAH} = \widehat{LAH}$ hay $AH$ là phân giác góc $BAC$.

Vậy $AH$ đi qua điểm $I$ chính giữa cung $BC$ (không chứa $A$), tức $AH$ đi qua một điểm cố định.

**Nhận xét.** Nhiều bạn trên cả nước có lời giải tốt bài này, như Nguyễn Thị Thu Hà, Bùi Bá Hưng (Quảng Ninh), Mai Nguyên Dũng (Thái Nguyên), Phạm Hà Trung (Phú Thọ), Lê Cường, Nguyễn Hoàng Minh (Hà Nội), Nguyễn Văn Trung, Vũ Việt Tài (Nam Định), Trịnh Quốc Chung (Nghệ An), Nguyễn Phan Xuân Nguyên (Đà Nẵng), Lê Nguyễn Thủy Tiên (Vĩnh Long)...

*Vũ Kim Thủy*

## Bài T5/234

Cho tam giác $ABC$ với điểm $M$ ở bên trong. Chứng minh rằng:
$$MA \cdot BC + MB \cdot CA + MC \cdot AB < 2\max\{AB \cdot AC,\, BC \cdot BA,\, CA \cdot CB\}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/238/figures/fig-02-t5-234.svg' | relative_url }}" alt="Hình vẽ Bài T5/234 — Tam giác ABC với điểm M bên trong và điểm B' đối xứng B qua H">
  <figcaption>Hình vẽ Bài T5/234</figcaption>
</figure>

**Lời giải.** Gọi $A_1, B_1, C_1$ là các giao điểm tương ứng của các tia $AM, BM, CM$ với các cạnh $BC, CA, AB$. Vì $M$ ở bên trong $\triangle ABC$ nên tia $AM$ nằm giữa hai tia $AB, AC$, suy ra $A_1$ nằm giữa hai điểm $B, C$. Hạ đường cao $AH$, không làm mất tính tổng quát, giả sử $AB \ge AC$, ta có $BH \ge CH$ nên gọi $B'$ là điểm đối xứng với $B$ qua $H$, ta có đoạn $BB'$ chứa đoạn $BC$. Mà $A_1$ nằm giữa $B, C$ nên $A_1$ nằm giữa $B, B'$, suy ra $A_1H < BH$ hay $AA_1 < AB = \max\{AB, AC\}$. Suy ra:
$$AA_1 \cdot BC < \max\{AB, AC\} \cdot BC = \max\{AB \cdot BC,\, AC \cdot BC\} \le \max\{AB \cdot AC,\, BC \cdot BA,\, CA \cdot CB\}.$$

Đặt $M_0 = \max\{AB \cdot AC,\, BC \cdot BA,\, CA \cdot CB\}$, ta có:
$$MA \cdot BC = \frac{MA}{AA_1} \cdot AA_1 \cdot BC < \frac{MA}{AA_1} M_0.$$
Tương tự:
$$MB \cdot CA < \frac{MB}{BB_1} M_0, \qquad MC \cdot AB < \frac{MC}{CC_1} M_0.$$

Mặt khác, do $M$ ở bên trong $\triangle ABC$ nên tổng diện tích các tam giác $MAB, MBC, MCA$ bằng diện tích $\triangle ABC$, suy ra:
$$\frac{MA_1}{AA_1} + \frac{MB_1}{BB_1} + \frac{MC_1}{CC_1} = 1$$
và
$$\frac{MA}{AA_1} + \frac{MB}{BB_1} + \frac{MC}{CC_1} = 1 - \frac{MA_1}{AA_1} + 1 - \frac{MB_1}{BB_1} + 1 - \frac{MC_1}{CC_1} = 3 - 1 = 2.$$

*(Chú thích biên tập: bản in gốc in nhầm thành $3 - 2 = 1$ ở dòng này; tổng thực bằng $3 - 1 = 2$, khớp với hệ số $2$ ở dòng kết luận.)*

Vậy:
$$MA \cdot BC + MB \cdot CA + MC \cdot AB < 2\max\{AB \cdot AC,\, BC \cdot BA,\, CA \cdot CB\}.$$

**Nhận xét.** Có $50$ bạn giải bài này và đều giải đúng. Lời giải tốt gồm có các bạn: Hoàng Tiến, Vũ Việt Tài, Nguyễn Khánh An (Nam Định), Nguyễn Hoàng Quân, Tăng Mỹ Thảo (Vĩnh Long), Trần Hoàng Thắng (Thanh Hóa), Khúc Ngọc Vinh (TP. Hồ Chí Minh), Phan Thanh Trung, Phan Huy Hoàng, Hà Văn Đạt (Nghệ An), Đỗ Thị Di Thiên (Khánh Hòa), Lâm Viết Hoan (Hòa Bình), Phạm Ngọc Huy (Đồng Nai), Lê Việt Cường, Bùi Duy Hiền (Hà Nội).

*Đặng Viễn*

## Bài T6/234

Xét các số $a, b, x, y$ thỏa mãn điều kiện:
$$0 < b \le a \le 4, \qquad a + b \le 7, \qquad 2 \le x \le 3 \le y.$$
Tìm giá trị nhỏ nhất của:
$$P = \frac{2x + \dfrac{1}{x} + y + \dfrac{2}{y}}{a^2 + b^2}.$$

**Lời giải.** *(của bạn Nguyễn Thanh Sơn, 9B Ứng Hòa, Hà Tây)*

Ta có:
$$a(a - b) \le 4(a - b), \qquad b(a + b) \le 7b$$
$$\Rightarrow a^2 + b^2 \le 4a + 3b = a + 3(a + b) \le 4 + 3 \cdot 7 = 25.$$
Dấu bằng khi $a = 4, b = 3$.

Lại có:
$$2x + \frac{1}{x} = \frac{1}{x} + \frac{x}{4} + \frac{7x}{4} \ge 2\sqrt{\frac{1}{x} \cdot \frac{x}{4}} + \frac{7 \cdot 2}{4} = 1 + \frac{7}{2} = \frac{9}{2}.$$
Dấu bằng khi $x = 2$.

Và:
$$\frac{2}{y} + y = \frac{2}{9}y + \frac{2}{y} + \frac{7}{9}y \ge 2\sqrt{\frac{2}{9}y \cdot \frac{2}{y}} + \frac{7 \cdot 3}{9} = \frac{4}{3} + \frac{7}{3} = \frac{11}{3}.$$
Dấu bằng khi $y = 3$.

Vậy:
$$P \ge \frac{\dfrac{9}{2} + \dfrac{11}{3}}{25} = \frac{49}{150}.$$
Dấu bằng đạt được khi $x = 2, y = 3, a = 4, b = 3$. Vậy $\min P = \dfrac{49}{150}$.

**Nhận xét.** Các bạn giải tốt bài này gồm: Lê Xuân Lâm (Thanh Hóa), Nguyễn Đăng Triển (Đồng Tháp), Nguyễn Mai Tứ Trung (Quy Nhơn), Ngô Tuấn Anh, Bùi Mạnh Hùng (Hà Nội), Nguyễn Tùng Lâm, Nguyễn Thế Duy (Đà Nẵng), Trương Vĩnh Lân (Quảng Bình), Đỗ Quang Dương (Hòa Bình), Nguyễn Kim Thắng (Hải Phòng), Trần Đại Nghĩa (Hải Dương), Vũ Mạnh Hùng (Phú Thọ), Võ Sỹ Nam (Hà Tĩnh)...

*Đặng Hùng Thắng*

## Bài T7/234

Cho các số thực $a, b, c$ và số nguyên $n > 0$ thỏa mãn hệ thức:
$$c = \frac{-6(a + b)}{5(n + 2)} \quad (1)$$
Chứng minh rằng phương trình:
$$a\sin^n x + b\cos^n x + c\sin x + c = 0 \quad (2)$$
có nghiệm trong khoảng $\left(0, \dfrac{\pi}{2}\right)$.

**Lời giải.** *(của đa số các bạn)*

Từ giả thiết $(1)$, suy ra:
$$\frac{2a + 2b}{n + 2} + \frac{5c}{3} = 0 \quad (3)$$

Xét hàm số:
$$f(x) = \frac{2a}{n + 2}\sin^{n+2} x - \frac{2b}{n + 2}\cos^{n+2} x + \frac{2c}{3}\sin^3 x - c\cos^2 x.$$

*(Chú thích biên tập: bản in gốc in nhầm $-\frac{-b}{n+2}$ ở số hạng thứ hai; đạo hàm $f'(x)$ cho thấy hệ số đúng là $-\frac{2b}{n+2}$.)*

Nhận xét rằng $f(x)$ là hàm số xác định, liên tục và có đạo hàm trên $(-\infty, +\infty)$:
$$f'(x) = 2a\sin^{n+1} x \cos x + 2b\cos^{n+1} x \sin x + 2c\sin^2 x \cos x + 2c\cos x \sin x$$
$$= \sin 2x \left(a\sin^n x + b\cos^n x + c\sin x + c\right) \quad (4)$$

Theo Định lí Lagrange, tồn tại $x_0 \in \left(0, \dfrac{\pi}{2}\right)$ sao cho:
$$f\left(\frac{\pi}{2}\right) - f(0) = \left(\frac{\pi}{2} - 0\right) f'(x_0).$$
Suy ra:
$$\frac{\pi}{2} f'(x_0) = \frac{2a}{n + 2} + \frac{2c}{3} + \frac{2b}{n + 2} + c = \frac{2a + 2b}{n + 2} + \frac{5c}{3} = 0 \quad (\text{theo } (3)).$$

Mặt khác $\sin 2x_0 \ne 0$ (do $0 < x_0 < \dfrac{\pi}{2}$) nên từ $(4)$ ta nhận được:
$$f'(x_0) = 0 \iff a\sin^n x_0 + b\cos^n x_0 + c\sin x_0 + c = 0 \quad \text{(đpcm)}.$$

**Nhận xét.** Hầu hết các bạn gửi lời giải đều có cách giải tương tự như trên; một số ít còn sử dụng các tính chất cực trị của hàm số lượng giác. Các bạn có lời giải tốt tiêu biểu ở các địa phương: Bùi Viết Phùng, Phan Anh Huy (Đà Nẵng), Trương Ngọc Tuyên, Lê Xuân Lâm (Thanh Hóa), Nguyễn Đăng Triển (Đồng Tháp), Đặng Đức Hạnh, Nguyễn Duy Trung (Nghệ An), Ngô Tuấn Anh, Nguyễn Doãn Tân (Hà Nội), Trương Vĩnh Lân (Quảng Bình), Phạm Tiến Đạt (Thừa Thiên – Huế), Nguyễn Lệ Lực (TP. Hồ Chí Minh)...

*Nguyễn Văn Mậu*

## Bài T8/234

Xác định $m$ để giá trị nhỏ nhất của hàm số:
$$f(x, y, z) = (x - y + mz + 1)^2 + [x + (m + 1)y - 2z + 2]^2 + [2x + 2y + (m - 4)z + 1]^2$$
là lớn nhất.

**Lời giải.** *(của nhiều bạn)*

Dễ thấy $f(x, y, z) \ge 0$ $\forall x, y, z \in \mathbb{R}$ và dấu "$=$" đạt được khi và chỉ khi $(x, y, z)$ là nghiệm của hệ phương trình:
$$\begin{cases} x - y + mz + 1 = 0 \\ x + (m + 1)y - 2z + 2 = 0 \\ 2x + 2y + (m - 4)z + 1 = 0 \end{cases} \quad (I)$$

Xét hệ $(I)$, ta có:
$$(I) \iff \begin{cases} x - y + mz + 1 = 0 \\ x + (m + 1)y - 2z + 2 = 0 & (1) \\ 2x + 2y + (m - 4)z + 1 = 0 & (2) \end{cases}$$

Suy ra hệ $(I)$ có nghiệm $\iff m(m + 2) \ne 0 \iff m \notin \{0, -2\}$.

Như vậy, nếu $m \notin \{0, -2\}$ thì $\min f(x, y, z) = 0$ $(1)$.

- **Xét $m = -2$.** Khi đó:
$$f(x, y, z) = (x - y - 2z + 1)^2 + (x - y - 2z + 2)^2 + (2x + 2y - 6z + 1)^2$$
$$= \frac{1}{2}\left[1^2 + (-1)^2 + 0^2\right]\left[(x - y - 2z + 1)^2 + (x - y - 2z + 2)^2 + (2x + 2y - 6z + 1)^2\right]$$
$$\ge \frac{1}{2} \cdot (-1)^2 = \frac{1}{2}.$$
Hơn nữa, có $f\left(-1, \dfrac{1}{2}, 0\right) = \dfrac{1}{2}$. Suy ra, nếu $m = -2$ thì $\min f(x, y, z) = \dfrac{1}{2}$ $(2)$.

- **Xét $m = 0$.** Khi đó:
$$f(x, y, z) = (x - y + 1)^2 + (x + y - 2z + 2)^2 + (2x + 2y - 4z + 1)^2$$
$$= \frac{4}{5}\left[0^2 + 1^2 + \left(-\frac{1}{2}\right)^2\right]\left[(x - y + 1)^2 + (x + y - 2z + 2)^2 + (2x + 2y - 4z + 1)^2\right]$$
$$\ge \frac{4}{5} \cdot \left(\frac{3}{2}\right)^2 = \frac{9}{5}.$$
Hơn nữa, có $f\left(\dfrac{1}{10}, \dfrac{11}{10}, 1\right) = \dfrac{9}{5}$. Suy ra, nếu $m = 0$ thì $\min f(x, y, z) = \dfrac{9}{5}$ $(3)$.

Từ $(1), (2), (3)$ suy ra: giá trị nhỏ nhất của $f(x, y, z)$ là lớn nhất khi và chỉ khi $m = 0$.

**Nhận xét.** Có nhiều bạn tham gia giải bài; trong số các lời giải gửi về chỉ có $3$ lời giải sai. Các bạn có lời giải tốt tiêu biểu: Trương Xuân Nghêu (Đắk Lắk), Trần Huỳnh Thế Khanh (Trà Vinh), Nguyễn Phước Hiệp (Quảng Nam), Nguyễn Ngọc Hải, Phan Anh Huy (Đà Nẵng), Trần Như Quang (Huế), Nguyễn Văn Lương, Đặng Đức Hạnh (Nghệ An), Lê Xuân Lâm, Phan Xuân Thành (Thanh Hóa), Nguyễn Lệ Lực, Lê Quang Nắm (ĐHQG TP. Hồ Chí Minh), Nguyễn Mạnh Hà, Bùi Mạnh Hùng, Phạm Hải Trung (ĐHQG Hà Nội)...

*Nguyễn Khắc Minh*

## Bài T9/234

Chứng minh rằng nếu độ dài các cạnh $a, b, c$ và các bán kính $r, R$ của các đường tròn nội, ngoại tiếp một tam giác thỏa mãn hệ thức sau đây:
$$\frac{a^3}{br + cR} + \frac{b^3}{cr + aR} + \frac{c^3}{ar + bR} = \frac{2(a + b + c)^2}{9R} \quad (*)$$
thì tam giác đó là đều.

**Lời giải.** *(Dựa theo Bùi Minh Thiện, 12B, PTTH chuyên Trà Vinh)*

Đặt $x = br + cR$, $y = cr + aR$ và $z = ar + bR$, thế thì vế trái của $(*)$ được viết lại dưới dạng:
$$T = \frac{a^3}{x} + \frac{b^3}{y} + \frac{c^3}{z} \quad (1)$$

Ta được:
$$ax + by + cz = (bc + ca + ab)(R + r) \quad (2)$$
và:
$$(ax + by + cz)T = a^4 + b^4 + c^4 + ab\left(a^2\frac{y}{x} + b^2\frac{x}{y}\right) + bc\left(b^2\frac{z}{y} + c^2\frac{y}{z}\right) + ca\left(c^2\frac{x}{z} + a^2\frac{z}{x}\right) \quad (3)$$

Áp dụng bất đẳng thức Côsi $\dfrac{\alpha^2 + \beta^2}{2} \ge \alpha\beta$ ($\alpha > 0, \beta > 0$) vào các vế phải của $(2)$ và $(3)$, ta được:
$$T \ge \frac{(a^2 + b^2 + c^2)^2}{(bc + ca + ab)(R + r)} \ge \frac{a^2 + b^2 + c^2}{R + r} \ge \frac{(a + b + c)^2}{3(R + r)} \quad (4)$$

Mặt khác, ta lại có $R \ge 2r$ hay $r \le \dfrac{R}{2}$ $(5)$. Do đó, từ $(4)$ và $(5)$, ta được:
$$T \ge \frac{2(a + b + c)^2}{9R} \quad (6)$$

Dấu đẳng thức ở $(6)$ đạt được, và do đó hệ thức $(*)$ được thỏa mãn khi và chỉ khi các đẳng thức ở các hệ thức $(4), (5)$ và $(6)$ đồng thời xảy ra, nghĩa là:
$$(*) \iff \begin{cases} a^2\dfrac{y}{x} = b^2\dfrac{x}{y} \\ b^2\dfrac{z}{y} = c^2\dfrac{y}{z} \\ c^2\dfrac{x}{z} = a^2\dfrac{z}{x} \\ ab + bc + ca = a^2 + b^2 + c^2 \\ R = 2r \end{cases} \iff \begin{cases} ab + bc + ca = a^2 + b^2 + c^2 \iff a = b = c \\ \dfrac{x}{a} = \dfrac{y}{b} = \dfrac{z}{c} & (7) \\ R = 2r & (8) \end{cases}$$
$\iff a = b = c$ và do đó, tam giác là đều.

Thật vậy, từ $(7)$ ta được:
$$\frac{br + cR}{a} = \frac{cr + aR}{b} = \frac{ar + bR}{c} = R + r$$
hay là:
$$\begin{cases} a(R + r) - (br + cR) = (a - b)r + (a - c)R = 0 \\ cr + aR - b(R + r) = (c - b)r + (a - b)R = 0 \\ ar + bR - c(R + r) = (a - c)r + (b - c)R = 0 \end{cases} \quad (7')$$

Do $a, b$ và $c$ có vai trò bình đẳng, nên để được định ý, giả sử $a \ge b \ge c$. Cộng vế đối vế các đẳng thức $(7')$, ta được:
$$2(a - b)r + 2(a - c)R = 0 \quad (7'')$$
Nhưng $a - b \ge 0$ và $a - c \ge 0$ nên $(7'')$ xảy ra khi và chỉ khi $a - b = 0 = a - c$, nghĩa là $a = b = c$.

Còn hệ thức $(5)$ được suy ra từ hệ thức Ơle: $OI^2 = R^2 - 2Rr$. Do đó $(8) \iff R(R - 2r) = 0 \iff OI = 0 \iff O \equiv I \iff$ Tam giác là đều.

**Nhận xét.**
1. Rất đông các bạn tham gia giải bài toán trên, tòa soạn nhận được tất cả trên $300$ bài.
2. Trong lúc đại đa số các bạn phải sử dụng bất đẳng thức Bunhiacôpski hoặc Svácxơ để thu được $(4)$:
$$T = \frac{a^4}{ax} + \frac{b^4}{by} + \frac{c^4}{cz} \ge \frac{(a^2 + b^2 + c^2)^2}{ax + by + cz} = \frac{(a^2 + b^2 + c^2)^2}{(bc + ca + ab)(R + r)},$$
thì lời giải trên của bạn Thiện chỉ sử dụng bất đẳng thức Côsi cho hai số dương cũng đủ thu được $(7)$ một cách gọn gàng.
3. Hầu hết các bạn quên rằng dấu đẳng thức ở $(4)$ đạt được khi và chỉ khi có các đẳng thức $(7)$. Chỉ có duy nhất bạn Ông Quốc Vỹ (lớp $10A_1$, trường Lê Quý Đôn, Đà Nẵng) đã đưa ra chứng minh chặt chẽ $(7) \iff a = b = c$ như trên. Nhiều bạn khác như Trần Tân Nam, Phạm Hoàng Vĩnh, Nguyễn Bảo Điền, Nguyễn Ngọc Toán, Phạm Văn Hải, Lê Quang Tôn... cũng đã chỉ ra được các điều kiện $(7)$ và $(8)$.
4. Ngoài ra, bạn Bùi Mạnh Hùng (10A, ĐHKHTN – ĐHQG Hà Nội) đã đề xuất và giải bài toán tổng quát hơn: Chứng minh bất đẳng thức
$$\frac{a^k}{b^n r + c^n R} + \frac{b^k}{c^n r + a^n R} + \frac{c^k}{a^n r + b^n R} \ge \frac{2(a + b + c)^{k - n}}{3^{k - n} R} \quad (\text{với } k, n \in \mathbb{N}^*;\, k \ge n).$$
Tuy nhiên, chứng minh của bạn Hùng chưa chặt chẽ phần cuối.

*Nguyễn Đăng Phát*

## Bài T10/234

Cho một góc tam diện với các góc phẳng ở đỉnh (mặt) không phải là góc vuông. Qua đỉnh ta dựng ba đường thẳng, mỗi đường vuông góc với một cạnh và nằm trong mặt phẳng chứa mặt đối diện với cạnh đó. Chứng minh rằng các đường thẳng dựng được cùng nằm trong một mặt phẳng.

**Lời giải 1.** *(Dựa theo Nguyễn Trung Kiên, $11A_2$, PTTH Lệ Thủy, Quảng Bình)*

Giả sử góc tam diện $O(abc)$ có các mặt $\widehat{bOc} = \alpha$, $\widehat{cOa} = \beta$ và $\widehat{aOb} = \gamma$ không phải là góc vuông. Gọi $\vec{a}, \vec{b}$ và $\vec{c}$ là các véctơ đơn vị trên các cạnh $Oa, Ob$ và $Oc$ và đặt:
$$\lambda = \vec{b}\cdot\vec{c} = \cos\alpha, \qquad \mu = \vec{c}\cdot\vec{a} = \cos\beta, \qquad \nu = \vec{a}\cdot\vec{b} = \cos\gamma.$$
(Theo giả thiết thì $\lambda, \mu$ và $\nu$ đều $\ne 0$.)

Trên các mặt phẳng $(bOc), (cOa)$ và $(aOb)$ từ đỉnh $O$ ta dựng các véctơ:
$$\vec{a'} = \mu\vec{b} - \nu\vec{c}, \qquad \vec{b'} = \nu\vec{c} - \lambda\vec{a}, \qquad \vec{c'} = \lambda\vec{a} - \mu\vec{b}$$
lần lượt nằm trên các đường thẳng mà ta kí hiệu là $Oa', Ob'$ và $Oc'$. Thế thì ta được:
$$\vec{a'} + \vec{b'} + \vec{c'} = \vec{0} \quad \text{(i)}$$
$$\vec{a}\cdot\vec{a'} = \vec{b}\cdot\vec{b'} = \vec{c}\cdot\vec{c'} = 0 \quad \text{(ii)}$$

Hệ thức (i) chứng tỏ các đường thẳng $Oa', Ob'$ và $Oc'$ đồng phẳng; còn các hệ thức (ii) chứng tỏ $Oa', Ob'$ và $Oc'$ theo thứ tự vuông góc với các cạnh $Oa, Ob$ và $Oc$ của góc tam diện. Như vậy, các đường thẳng $Oa', Ob'$ và $Oc'$ (có các véctơ chỉ phương $\vec{a'}, \vec{b'}$ và $\vec{c'}$) dựng được thỏa mãn bài toán là ba đường thẳng đồng phẳng.

**Lời giải 2.** *(Nguyễn Minh Phương, 11A, PTTH chuyên Hùng Vương, Phú Thọ và một số bạn khác)*

Gọi $Oa', Ob'$ và $Oc'$ là ba đường thẳng lần lượt nằm trên các mặt phẳng $bOc, cOa$ và $aOb$ sao cho vuông góc với $Oa, Ob$ và $Oc$. Trên các đường thẳng $Oa', Ob', Oc'$ lần lượt lấy các véctơ chỉ phương:
$$\vec{a'} = \vec{b} + z\vec{c}, \qquad \vec{b'} = \vec{c} + x\vec{a}, \qquad \vec{c'} = \vec{a} + y\vec{b}.$$
Từ các điều kiện $\vec{a}\cdot\vec{a'} = \vec{b}\cdot\vec{b'} = \vec{c}\cdot\vec{c'} = 0$, ta được:
$$\cos\gamma + z\cos\beta = \cos\alpha + x\cos\gamma = \cos\beta + y\cos\alpha = 0.$$
Từ đó ta thu được hệ thức:
$$\vec{a'}\cos\beta + \vec{b'}\cos\gamma + \vec{c'}\cos\alpha = \vec{0}.$$
Nó chứng tỏ các đường thẳng $Oa', Ob'$ và $Oc'$ đồng phẳng.

**Lời giải 3.** *(Nguyễn Phước Hiệp, $12A_2$, THCB Điện Bàn, Quảng Nam và một số bạn khác)*

Ta cần chứng minh $Oa', Ob'$ và $Oc'$ (dựng được thỏa mãn điều kiện của bài toán) đồng phẳng. Nếu chúng cùng nằm trong một mặt phẳng $(\sigma)$ nào đó, ta hãy cắt góc tam diện $O(abc)$ bằng một mặt phẳng $(\pi) \parallel (\sigma)$; giả sử $(\pi)$ cắt $Oa, Ob$ và $Oc$ lần lượt ở $A, B$ và $C$ và ta được:
$$BC \parallel Oa', \qquad CA \parallel Ob', \qquad AB \parallel Oc'.$$

Từ đó suy ra:
$$\begin{cases} Oa' \perp Oa \\ Ob' \perp Ob \\ Oc' \perp Oc \\ Oa', Ob', Oc' \text{ đồng phẳng} \end{cases} \iff \begin{cases} BC \perp OA \\ CA \perp OB \\ AB \perp OC \\ \pi(ABC) \parallel \sigma \end{cases} \iff OABC \text{ là một tứ diện trực tâm.}$$

Bài toán quy về dựng một tứ diện trực tâm $OABC$ có các đỉnh $A \in Oa, B \in Ob$ và $C \in Oc$. Chẳng hạn, lấy một điểm $A$ trên $Oa$ ($A \ne O$). Có thể dễ dàng chứng minh rằng tìm được duy nhất một điểm $B$ trên $Ob$ và một điểm $C$ trên $Oc$ sao cho $AB \perp OC$ và $AC \perp OB$ (hãy chứng minh điều đó). Thế thì $OABC$ là một tứ diện trực tâm (các đường cao đồng quy) và do đó $BC \perp OA$ (đpcm).

**Nhận xét.**
1. Có nhiều bạn tham gia giải bài toán trên và đa số sử dụng phương pháp véctơ, chứng tỏ các bạn đã sử dụng tương đối thành thạo phương pháp véctơ vào việc chứng minh quan hệ đồng phẳng của các đường thẳng.
2. Số bạn giải bài toán trên bằng phương pháp tổng hợp không nhiều, tuy nhiên chưa chỉ ra được thực chất của bài toán này là một bài toán dựng hình.

*Nguyễn Đăng Phát*

## Bài L1/234

Một thanh đồng chất chiều dài $2l$ đặt nghiêng so với phương nằm ngang một góc $\varphi$ rơi không quay từ độ cao nào đó so với mặt bàn nằm ngang và va chạm với mặt bàn. Va chạm được coi là đàn hồi. Tìm vận tốc của khối tâm và vận tốc góc quay ngay sau khi va chạm với bàn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/238/figures/fig-02-l1-234.svg' | relative_url }}" alt="Hình vẽ Bài L1/234 — Thanh đồng chất AB rơi xuống mặt bàn tại A'B'">
  <figcaption>Hình vẽ Bài L1/234</figcaption>
</figure>

**Hướng dẫn giải.** Vận tốc khối tâm của thanh khi bắt đầu va chạm với mặt bàn là $v_0 = \sqrt{2gh}$. Gọi $v$ là vận tốc khối tâm và $\omega$ là vận tốc góc quay ngay sau khi va chạm. Vì va chạm là đàn hồi, áp dụng định luật bảo toàn năng lượng và bảo toàn mômen xung lượng đối với điểm $A'$ (điểm chạm của thanh với mặt bàn) ta có:
$$v_0^2 = v^2 + \frac{I}{m}\omega^2, \quad \text{trong đó } I = \frac{ml^2}{3} \text{ (áp dụng định lí Staine)}$$
và:
$$mlv_0\cos\varphi = mlv\cos\varphi + \frac{ml^2}{3}\omega.$$

Từ đó suy ra:
$$v = v_0 \frac{3\cos^2\varphi - 1}{3\cos^2\varphi + 1} \qquad \text{và} \qquad \omega = \frac{2v_0}{l} \cdot \frac{3\cos\varphi}{3\cos^2\varphi + 1}.$$

**Nhận xét.** Bạn có lời giải đúng: Nguyễn Văn Thuần, 12B PTTH Năng khiếu Ngô Sĩ Liên, Bắc Giang.

*Mai Anh*

## Bài L2/234

Cho mạch điện như hình vẽ:
$$E_0 = 5\,\text{V}; \quad r \in [0{,}5\,\Omega \to 2\,\Omega]; \quad E_1 = 8\,\text{V}; \quad r_1 = 2\,\Omega; \quad R_1 = R_2 = R_3 = 4\,\Omega; \quad R_t \in [0{,}5\,\Omega \to 1\,\Omega].$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/238/figures/fig-02-l2-234.svg' | relative_url }}" alt="Hình vẽ Bài L2/234 — Sơ đồ mạch điện với các nguồn E0, E1, điện trở R1, R2, R3, Rt và các khóa K1, K2, K3">
  <figcaption>Hình vẽ Bài L2/234</figcaption>
</figure>

1. Khóa $K_1$ mở, $K_2, K_3$ đóng. Hãy chọn $r$ và điều chỉnh $R_t$ để công suất trên $R_t$ min.
2. $K_1, K_2$ mở. Tìm cường độ dòng điện qua $R_1, R_2$ với các giá trị $r, R_t$ ở câu 1.

**Hướng dẫn giải.**

a) Vẽ lại mạch điện, khi đó mạch điện có sơ đồ sau: $E_0 \parallel E_1 \parallel R_3 \parallel R_t$. Ta có:
$$U_{AB} = \frac{\dfrac{E_0}{r} + \dfrac{E_1}{r_1}}{\dfrac{1}{r} + \dfrac{1}{r_1} + \dfrac{1}{R_3} + \dfrac{1}{R_t}} \quad (1)$$
và công suất tiêu thụ trên $R_t$ là:
$$P_t = \frac{U_{AB}^2}{R_t} \quad (2)$$

Từ $(1)$ và $(2)$ rút ra: với cùng một giá trị của $R_t$, $P_t$ nhỏ nhất khi $U_{AB}$ nhỏ nhất, mà $U_{AB}$ nhỏ nhất khi $r = 2\,\Omega$ (lấy đạo hàm $U_{AB}$ theo $r$ và xét dấu). Với $r = 2\,\Omega$:
$$P_t = \frac{676 R_t}{(5R_t + 4)^2}.$$
Khảo sát sự biến thiên của $P_t$ cho thấy $P_t$ đạt cực tiểu khi $R_t = 0{,}5\,\Omega$.

b) Vẽ lại mạch điện, khi đó mạch có sơ đồ:
$$\left[(E_1 \parallel R_t)\ \text{nt}\ (R_1 \parallel R_2)\right] \parallel R_3 \parallel E_0.$$
Áp dụng định luật Ôm cho đoạn mạch sẽ rút ra:
$$I_{R_1} = I_{R_2} = \frac{13}{56} \approx 0{,}23\,\text{A}.$$

**Nhận xét.** Các em có lời giải đúng: Nguyễn Trung Dũng (9 Lí, Trần Đăng Ninh, Nam Định), Nguyễn Văn Thuần (12B, Năng khiếu Ngô Sĩ Liên, Bắc Giang), Trần Huỳnh Thế Khanh ($12A_1$, PTTH Phạm Thái Bường, Trà Vinh).

*Mai Anh*
