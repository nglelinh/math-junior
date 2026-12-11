---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/246 – T10/246 và L1/246 – L2/246)"
slug: "03-giai-bai-ky-truoc-246"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 250
month: "04"
year: 1998
magazine_pages: "3–10"
pages: "3–10"
lang: vi
permalink: /thtt/250/03-giai-bai-ky-truoc-246/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 250">
</figure>

## Bài T1/246
Cho một tam giác có số đo $3$ cạnh là $x, y, z$ nguyên thỏa mãn:
$$2x^2 + 3y^2 + 2z^2 - 4xy + 2xz - 20 = 0 \qquad (*)$$
Chứng minh đó là tam giác đều.

### Lời giải
*(của bạn Mai Nguyên Dũng, 9A1, THCS Chu Văn An, thành phố Thái Nguyên)*

Từ $(*)$ dễ dàng có $y \;\vdots\; 2$. Đặt $y = 2y_1$ với $y_1 \in \mathbb{N}^*$ thay vào $(*)$ ta có:
$$x^2 + 6y_1^2 + z^2 - 4xy_1 + xz - 10 = 0 \Rightarrow x^2 + xz + z^2 \;\vdots\; 2.$$

Nếu trong $2$ số $x$ và $z$ ít nhất có một số lẻ thì $x^2 + xz + z^2$ là số lẻ nên không thỏa mãn. Do đó $x, z$ là số chẵn. Vì $x, y, z$ là các cạnh của một tam giác nên $x \ge 2;\; y \ge 2;\; z \ge 2$. Do đó:
$$2x^2 + 3y^2 + 2z^2 - 4xy + 2xz = 2(x - y)^2 + y^2 + 2z^2 + 2xz \ge 0 + 4 + 8 + 8 = 20.$$

Vậy $(*)$ thỏa mãn $\Leftrightarrow x = y = z = 2$. Tam giác là tam giác đều.

### Nhận xét
1. Ngoài cách giải trên, nhiều bạn đã viết $(*)$ về dạng $(x - y + z)^2 + (x - y)^2 + (y + z)^2 = 20$. Chỉ có bạn Huỳnh Công Thành (9/1, Nguyễn Du, Q1, TP. Hồ Chí Minh) và Lê Minh Châu (8A1, Nguyễn Trường Tộ, Hà Nội) đã chứng minh $20$ chỉ có $1$ dạng phân tích thành tổng bình phương của $3$ số nguyên là $20 = 0^2 + 2^2 + 4^2$, còn các bạn khác đều coi là "hiển nhiên". Từ đó, vì $x - y + z > 0;\; y + z > 0$ nên $x - y = 0$ và đi đến kết quả.
2. Một số bạn sử dụng tính chất của tam thức bậc hai có nghiệm để đánh giá ẩn cũng dẫn tới kết quả, tuy nhiên lí luận quá dài dòng.
3. Có bạn sai lầm khi xét $z = 4$ dẫn đến $(x - 2y)^2 + (x + 4)^2 = y^2 + 4$ đã lí luận là chỉ có $2$ trường hợp $(x - 2y)^2 = y^2;\; (x + 4)^2 = 4$ hoặc $(x - 2y)^2 = 4;\; (x + 4)^2 = y^2$ (?).
4. Các bạn có lời giải tốt đến từ nhiều tỉnh thành (tiêu biểu: Lê Trung Dũng, Lê Minh Đức ở Hải Dương; Đào Hải Long, Nguyễn Hoài Anh ở Hà Nội; Trần Đức Thịnh ở Nam Định; Trần Đăng Khoa ở Quy Nhơn; Đoàn Hữu Trung ở Trà Vinh...).

*Lê Thống Nhất*

## Bài T2/246
Giải phương trình:
$$x + 3(2 - 3x^2)^2 = 2.$$

### Lời giải

**Cách 1** *(của bạn Vương Tấn Lợi, 8/4, THCS Tam Phước, Long Thành, Đồng Nai)*:

$$x + 3(2 - 3x^2)^2 = 2 \qquad (1)$$

Đặt $y = 2 - 3x^2$, $(1)$ trở thành $x + 3y^2 = 2$. Vậy $(1)$ tương đương với hệ:
$$\begin{cases} x = 2 - 3y^2 & (3) \\ y = 2 - 3x^2 & (4). \end{cases}$$

Trừ từng vế $(3)$ cho $(4)$ ta có:
$$x - y = -3(y^2 - x^2) \Leftrightarrow (x - y)(1 - 3x - 3y) = 0.$$

- Với $x - y = 0$ hay $x = y$ thì từ $(4)$ ta có $3x^2 + x - 2 = 0 \quad (5)$. Giải $(5)$ được $x_1 = -1$ và $x_2 = \dfrac{2}{3}$.
- Với $1 - 3x - 3y = 0$ hay $y = \dfrac{1 - 3x}{3}$ thì từ $(4)$ ta có $9x^2 - 3x - 5 = 0 \quad (6)$. Giải $(6)$ được $x_{3,4} = \dfrac{1 \pm \sqrt{21}}{6}$.

Vậy phương trình có $4$ nghiệm là $x_1 = -1,\; x_2 = \dfrac{2}{3},\; x_3 = \dfrac{1 + \sqrt{21}}{6},\; x_4 = \dfrac{1 - \sqrt{21}}{6}$.

**Cách 2** *(của bạn Đào Duy Bình, 7A, Dương Minh Châu, Tây Ninh)*:

$$x + 3(2 - 3x^2)^2 = 2 \Leftrightarrow 27x^4 - 36x^2 + x + 10 = 0 \Leftrightarrow (x + 1)(27x^3 - 27x^2 - 9x + 10) = 0 \Leftrightarrow (x + 1)(3x - 2)(9x^2 - 3x - 5) = 0.$$

- Với $x + 1 = 0$ thì $x = -1$.
- Với $3x - 2 = 0$ thì $x = \dfrac{2}{3}$.
- Với $9x^2 - 3x - 5 = 0$ thì $x_{3,4} = \dfrac{1 \pm \sqrt{21}}{6}$.

### Nhận xét
1. Có $9$ bạn lớp 7, $125$ bạn lớp 8, $204$ bạn lớp 9 trong tổng số $390$ lời giải có lời giải tốt.
2. Hai bạn lớp 6 là Nguyễn Thị Thanh Thủy (6A4, THCS Phả Lại, Chí Linh, Hải Dương) và Lương Minh Khoa (6A, THCS Lý Tự Trọng, thị xã Bắc Giang, Bắc Giang) có lời giải tốt theo cách 1.

*Tô Nguyên*

## Bài T3/246
Cho số thực $a$ thỏa mãn:
$$a^5 - a^3 + a - 2 = 0 \qquad (1)$$
Chứng minh rằng:
$$\frac{a^{16} + a^{12} + 7a^8 + 12a^4 + 12}{a^{12} + 7a^8 + 7a^4 + 12} < \sqrt[3]{4}.$$

### Lời giải
Từ $(1)$ suy ra $a \ne 0$ và $a^7 - a^5 + a^3 = 2a^2$ hay $a^7 - (a^5 - a^3 + a) + a = 2a^2$, do đó $a^7 + a = 2(a^2 + 1)$. Chia hai vế cho $a$, được:
$$a^6 + 1 = 2\left(a + \frac{1}{a}\right),$$
suy ra $a > 0$ và $a \ne 1$, vậy là:
$$a^6 + 1 > 4 \quad \text{hay} \quad a^6 > 3. \qquad (2)$$

Mặt khác, chia hai vế của $(1)$ cho $a^3$ rồi chuyển vế được:
$$\frac{2}{a^3} + 1 = a^2 + \frac{1}{a^2} > 2 \quad (\text{vì } a \ne 1),$$
suy ra $a^3 < 2$ hay:
$$a^6 < 4. \qquad (3)$$

Từ $(2)$ và $(3)$, ta có $(a^6 - 3)(a^6 - 4) < 0$, tức là $a^{12} - 7a^6 + 12 < 0$. Hơn nữa, ta lại có $a^4 - a^2 + 1 = (a^2 - 0{,}5)^2 + 0{,}75 > 0$ nên:
$$(a^{12} - 7a^6 + 12)(a^4 - a^2 + 1) < 0 \Rightarrow a^{16} - 7a^{10} + 12a^4 - a^{14} + 7a^8 - 12a^2 - 7a^6 + 12 < 0$$
*(chú ý: $(a^{12} - 7a^6 + 12)$ nhân $(a^4 - a^2 + 1)$ mở rộng đúng bằng $a^{16} - a^{14} + a^{12} - 7a^{10} + 7a^8 - 7a^6 + 12a^4 - 12a^2 + 12$; ta chuyển vế $a^{14} + 7a^{10} + 7a^6 + 12a^2 = a^2(a^{12} + 7a^8 + 7a^4 + 12)$)*. Chuyển vế rồi đặt $a^2$ làm nhân tử chung ở vế phải, được:
$$a^{16} + a^{12} + 7a^8 + 12a^4 + 12 < a^2(a^{12} + 7a^8 + 7a^4 + 12).$$

Kết hợp với $(3)$ ($a^2 < \sqrt[3]{4}$), suy ra:
$$\frac{a^{16} + a^{12} + 7a^8 + 12a^4 + 12}{a^{12} + 7a^8 + 7a^4 + 12} < a^2 < \sqrt[3]{4} \quad (\text{đpcm}).$$

### Nhận xét
Có $43$ bài giải, tất cả đều giải đúng và tương tự như lời giải trên. Lời giải tốt gồm các bạn ở Hà Bắc, Thừa Thiên – Huế, Hải Dương, Hải Phòng, Bắc Ninh, Bạc Liêu (như Nguyễn Quý Hiên, Nguyễn Trung Hòa, Vũ Thành Long, Nguyễn Quý Hà, Lê Sơn Tùng, Lương Thế Nhân).

*Đặng Viễn*

## Bài T4/246
Qua đỉnh $B$ và $C$ của tam giác $ABC$ vẽ tiếp tuyến với đường tròn ngoại tiếp của tam giác $ABC$, chúng cắt nhau tại $M$. Gọi $N$ là trung điểm của cạnh $BC$. Chứng minh rằng $\widehat{BAM} = \widehat{CAN}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-t4-246.svg' | relative_url }}" alt="Hình bài T4/246: tam giác ABC nội tiếp (O), tiếp tuyến tại B và C cắt nhau tại M">
  <figcaption>Hình bài T4/246</figcaption>
</figure>

### Lời giải
- **Nếu $\widehat{A} < 90^\circ$:** Gọi giao điểm của $AM$ với đường tròn $(O)$ ngoại tiếp $ABC$ là $K$. Tứ giác $ABKC$ nội tiếp nên theo định lí Ptôlêmê ta có:
$$AB\cdot KC + BK\cdot AC = AK\cdot BC = 2NC\cdot AK \qquad (1)$$
(vì $N$ là trung điểm $BC$).

Mặt khác $\triangle MCK \sim \triangle MAC$ và $\triangle MBK \sim \triangle MAB$. Suy ra:
$$\frac{CK}{CA} = \frac{BK}{AB} = \frac{CM}{AM} = \frac{BM}{AM} \quad (\text{do } MB = MC) \Leftrightarrow AB\cdot CK = AC\cdot BK. \qquad (2)$$

Từ $(1)$ và $(2)$ ta có $AC\cdot BK = NC\cdot AK$ hay $\dfrac{AC}{AK} = \dfrac{NC}{BK}$. Mà $\widehat{C}_1 = \widehat{K}_2 \Rightarrow \triangle ACN \sim \triangle AKB$ (c.g.c). Vậy $\widehat{A}_1 = \widehat{A}_2$ hay $\widehat{CAN} = \widehat{BAM}$.

- **Nếu $\widehat{A} = 90^\circ$:** thì điểm $M$ không tồn tại (hai tiếp tuyến tại $B$ và $C$ song song).
- **Nếu $\widehat{A} > 90^\circ$:** *(bản in gốc ghi nhầm $\widehat{A} = 90^\circ$)* thì tương tự vẫn chứng minh được $\widehat{BAM} = \widehat{CAN}$ *(lưu ý: bản gốc ghi $\widehat{BAM} \ne \widehat{CAN}$, tuy nhiên với đường đối trung của tam giác tù tại $A$ thì hai góc này vẫn bằng nhau nếu $M$ nằm cùng phía $A$ đối với $BC$)*.

### Nhận xét
Giải tốt bài này có nhiều bạn từ Quảng Ninh, Thái Nguyên, Phú Thọ, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hải Dương, Hưng Yên, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Quảng Bình, Thừa Thiên – Huế, Quảng Ngãi, Khánh Hòa, Đắc Lắc, Bạc Liêu, Cà Mau (tiêu biểu: Đỗ Quang Khánh, Mai Nguyên Dũng, Phạm Tiến Toàn, Nguyễn Hải Đăng, Trần Đức Thịnh, Phạm Chí Thanh...).

*Vũ Kim Thủy*

## Bài T5/246
Cho tam giác $ABC$. Biết rằng $\widehat{A} = 2\widehat{B} = 4\widehat{C}$. Chứng minh rằng:
$$\frac{1}{AB} = \frac{1}{BC} + \frac{1}{AC}.$$

### Lời giải

**Cách 1** *(của bạn Hà Quang Đạt, 8/5, Trần Hưng Đạo, Quảng Ngãi)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-t5-246-h1.svg' | relative_url }}" alt="Hình 1 bài T5/246: giao điểm D của AB với đường trung trực của BC">
  <figcaption>Hình 1 (Cách 1 — Bài T5/246)</figcaption>
</figure>

Đặt $\widehat{C} = \alpha$. Dễ thấy $7\alpha = 180^\circ$. Gọi $D$ là giao điểm của $AB$ với đường trung trực của $BC$ (h.1). Ta thấy $\triangle BCD$ cân tại $D$, $\triangle CDA$ cân tại $C \Rightarrow DB = DC = AC \Rightarrow \dfrac{AB}{AC} = \dfrac{AB}{DB} \quad (1)$.

Lại có $CA$ là đường phân giác của $\triangle BCD$ nên:
$$\frac{BA}{BC} = \frac{DA}{DC} \Rightarrow \frac{BA}{BC} = \frac{DA}{DB} \qquad (2) \quad (\text{vì } DB = DC).$$

Cộng vế với vế của $(1)$ và $(2)$ ta có:
$$\frac{AB}{AC} + \frac{AB}{BC} = 1 \Rightarrow \frac{1}{AC} + \frac{1}{BC} = \frac{1}{AB} \quad (\text{đpcm}).$$

**Cách 2** *(của bạn Hán Thị Bình, 8A1, THCS Phong Châu, Phú Thọ)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-t5-246-h2.svg' | relative_url }}" alt="Hình 2 bài T5/246: đường tròn ngoại tiếp (O) và điểm D trên cung BC">
  <figcaption>Hình 2 (Cách 2 — Bài T5/246)</figcaption>
</figure>

Gọi $(O)$ là đường tròn ngoại tiếp $\triangle ABC$. Trên cung $BC$ (không chứa $A$) lấy $D$ sao cho $\widehat{AB} = \widehat{DB}$ (h.2). Đặt $\widehat{C} = \alpha$. Ta có:
- $\triangle ACD$ cân tại $A$ (vì $\widehat{ADC} = \widehat{ACD} = 2\alpha$) $\Rightarrow AD = AC \quad (1)$.
- $\triangle CBD$ cân tại $C$ (vì $\widehat{BDC} = \widehat{DBC} = 3\alpha$) $\Rightarrow BC = DC \quad (2)$.

Áp dụng định lí Ptôlêmê cho tứ giác nội tiếp $ABCD$ ta có:
$$BC\cdot AD = AB\cdot CD + AC\cdot BD. \qquad (3)$$

Từ $(1), (2), (3)$ (và $BD = AB$) suy ra $BC\cdot AC = AB\cdot BC + AC\cdot AB \Rightarrow \dfrac{1}{AB} = \dfrac{1}{AC} + \dfrac{1}{BC}$ (đpcm).

**Cách 3** *(của bạn Nguyễn Hoài Anh, 8A, THCS Lê Quý Đôn, Cầu Giấy, Hà Nội)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-t5-246-h3.svg' | relative_url }}" alt="Hình 3 bài T5/246: phân giác AD trong tam giác ABC">
  <figcaption>Hình 3 (Cách 3 — Bài T5/246)</figcaption>
</figure>

Trước hết ta chứng minh một bổ đề: *Cho $\triangle ABC$. Khi đó $\widehat{A} = 2\widehat{B} \Leftrightarrow a^2 = b^2 + bc$.*

*Chứng minh bổ đề:* Kẻ phân giác $AD$ (h.3). Theo tính chất đường phân giác ta có $\dfrac{DC}{DB} = \dfrac{b}{c} \Rightarrow DC = \dfrac{ab}{b + c}$. Vậy:
$$\widehat{A} = 2\widehat{B} \Leftrightarrow \triangle BCA \sim \triangle ACD \Leftrightarrow \frac{BC}{CA} = \frac{AC}{CD} \Leftrightarrow \frac{a}{b} = \frac{b}{\dfrac{ab}{b + c}} \Leftrightarrow a^2 = b(b + c) \Leftrightarrow a^2 = b^2 + bc.$$

Áp dụng bổ đề vào bài toán, vì $\widehat{A} = 2\widehat{B} = 4\widehat{C}$ nên:
$$\begin{cases} a^2 = b^2 + bc & (1) \\ b^2 = c^2 + ca & (2). \end{cases}$$

Thế $(2)$ vào $(1)$ ta có $a^2 = c^2 + ca + bc \Rightarrow \dfrac{1}{c} = \dfrac{c + a + b}{a^2} = \dfrac{1}{a} + \dfrac{c + b}{a^2}$. Từ $(1) \Rightarrow a^2 = b(b + c) \Rightarrow \dfrac{1}{b} = \dfrac{b + c}{a^2}$. Vậy $\dfrac{1}{c} = \dfrac{1}{a} + \dfrac{1}{b}$ (đpcm).

### Nhận xét
1. Bài này có khoảng $200$ bạn tham gia giải, trên đây là ba hướng giải cơ bản.
2. Có một số bạn giải bằng phương pháp lượng giác; lời giải như vậy không được chấp nhận vì đề toán này dành cho học sinh THCS.
3. Có một bạn dùng máy tính bấm gần đúng $\dfrac{1}{\sin 25^\circ 43'} = \dfrac{1}{\sin 105^\circ 51'} + \dfrac{1}{\sin 51^\circ 26'} \Leftrightarrow 2{,}3 = 1{,}025 + 1{,}275\dots$ — một lời giải quá "ngây thơ"!
4. Có một vài bạn đặt vấn đề chiều ngược lại $\dfrac{1}{AB} = \dfrac{1}{AC} + \dfrac{1}{BC} \Rightarrow \widehat{A} = 2\widehat{B} = 4\widehat{C}$: chiều ngược lại không đúng, chẳng hạn $\triangle ABC$ có $AC = BC = 2$ và $AB = 1$.

*Nguyễn Minh Hà*

## Bài T6/246
Cho hai biểu thức:
$$M = \frac{x_1}{x_2 + x_3} + \frac{x_2}{x_3 + x_4} + \frac{x_3}{x_4 + x_5} + \dots + \frac{x_{n-1}}{x_n + x_1} + \frac{x_n}{x_1 + x_2},$$
$$N = \frac{x_1}{x_n + x_2} + \frac{x_2}{x_1 + x_3} + \frac{x_3}{x_2 + x_4} + \dots + \frac{x_{n-1}}{x_{n-2} + x_n} + \frac{x_n}{x_{n-1} + x_1},$$
trong đó $x_1, x_2, \dots, x_n$ là những số thực dương. Chứng minh rằng trong hai biểu thức trên có ít nhất một biểu thức không nhỏ hơn $\dfrac{n}{2}$.

### Lời giải
*(của bạn Nguyễn Huy Khương, 11 Toán, PTTH Nguyễn Trãi, Hải Dương)*

Ta có:
$$\begin{aligned}
M + \frac{n}{2} &= \left(\frac{x_1}{x_2 + x_3} + \frac{1}{2}\right) + \dots + \left(\frac{x_n}{x_1 + x_2} + \frac{1}{2}\right) \\
&= \frac{(x_1 + x_2) + (x_1 + x_3)}{2(x_2 + x_3)} + \frac{(x_2 + x_3) + (x_2 + x_4)}{2(x_3 + x_4)} + \dots + \frac{(x_n + x_1) + (x_n + x_2)}{2(x_1 + x_2)} \\
&\ge \sqrt{\frac{(x_1 + x_2)(x_1 + x_3)}{(x_2 + x_3)^2}} + \sqrt{\frac{(x_2 + x_3)(x_2 + x_4)}{(x_3 + x_4)^2}} + \dots + \sqrt{\frac{(x_n + x_1)(x_n + x_2)}{(x_1 + x_2)^2}} \\
&\ge n\sqrt[2n]{\frac{(x_1 + x_3)(x_2 + x_4)\cdots(x_n + x_2)}{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}} = nA. \qquad (1)
\end{aligned}$$

Tương tự:
$$N + \frac{n}{2} \ge n\sqrt[n]{\frac{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}{(x_1 + x_3)(x_2 + x_4)\cdots(x_n + x_2)}} = \frac{n}{A^2}. \qquad (2)$$

- Nếu $A \ge 1$ thì từ $(1)$ suy ra $M \ge \dfrac{n}{2}$.
- Nếu $A \le 1$ thì từ $(2)$ suy ra $N \ge \dfrac{n}{2}$.

### Nhận xét
1. Bài này được nhiều bạn gửi lời giải đến và có nhiều cách giải tốt (tiêu biểu: Mai Nguyên Dũng, Trương Yến Nhi, Lương Anh Hùng, Đoàn Thái Sơn, Nguyễn Hà Minh, Trần Nguyên Thọ, Đào Thị Mỹ Châu, Vũ Duy Tuân, Huỳnh Công Phước, Lê Minh Đức...).
2. Đầu thế kỉ 20 do gợi ý của bất đẳng thức $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$ đúng với ba số dương $a, b, c$ tùy ý, nhà toán học Nesbitt đã đưa ra giả thuyết: Phải chăng ta có $M \ge \dfrac{n}{2}$? Người ta chứng minh được bất đẳng thức Nesbitt đúng với mọi $n$ lẻ $\le 11$ và mọi $n$ chẵn $\ge 14$ (chính xác hơn là $n \le 12$ và $n$ chẵn $\le 22$), và với $n$ lẻ $\ge 27$ (hoặc $n$ chẵn $\ge 14$) đã có phản ví dụ chứng tỏ bất đẳng thức tổng quát không đúng. Tuy nhiên ta đã chứng minh được $M > \dfrac{cn}{2}$ ở đó $c$ là một hằng số bé hơn $1$ nhưng khá gần $1$ ($c \approx 0{,}989$).

*Đặng Hùng Thắng*

## Bài T7/246
Chứng minh rằng phương trình:
$$x^3 + y^3 = (x + y)^2 + (xy)^2$$
không có nghiệm nguyên dương.

### Lời giải
Với $a, b \in \mathbb{N}^*$ ta kí hiệu $(a, b)$ là USCLN của $a$ và $b$. Giả sử phương trình đã cho có nghiệm nguyên dương $(x, y)$. Khi đó ta có:
$$x^3 + y^3 = (x + y)^2 + (xy)^2. \qquad (1)$$

Đặt $(x, y) = d$, ta có $x = dx_1,\; y = dy_1$ với $x_1, y_1 \in \mathbb{N}^*$ và $(x_1, y_1) = 1$. Khi đó:
$$(1) \Leftrightarrow d(x_1^3 + y_1^3) = (x_1 + y_1)^2 + d^2(x_1 y_1)^2. \qquad (2)$$

Với lưu ý rằng $(x_1^3 + y_1^3) \;\vdots\; (x_1 + y_1)$, từ $(2)$ ta được:
$$d^2(x_1 y_1)^2 \;\vdots\; (x_1 + y_1) \quad \text{(từ bản gốc với } d \text{ gộp vào } x_1, y_1\text{ hoặc xét } (x_1 y_1, x_1 + y_1) = 1\text{)}.$$

*(Lưu ý: ở dòng $(2)$ bản gốc đánh máy thiếu hệ số $d^2$ trước $(x_1 y_1)^2$; thực chất từ $x^3 + y^3 = (x+y)^2 + (xy)^2$ với $x = dx_1, y = dy_1$ ta có $d^3(x_1^3 + y_1^3) = d^2(x_1 + y_1)^2 + d^4(x_1y_1)^2 \Leftrightarrow d(x_1^3 + y_1^3) = (x_1 + y_1)^2 + d^2(x_1y_1)^2$, suy ra $d^2(x_1y_1)^2 \;\vdots\; (x_1 + y_1)$).* Từ $(x_1, y_1) = 1$ suy ra $(x_1 y_1,\; x_1 + y_1) = 1$. Khi $d = 1$ thì $x_1 + y_1 = 1$ (mâu thuẫn với $x_1, y_1 \in \mathbb{N}^*$).

Vậy phương trình đã cho không có nghiệm nguyên dương.

### Nhận xét
1. Trong tổng số $180$ lời giải mà Tòa soạn nhận được, có tới $66$ lời giải sai.
2. Dưới đây là các thiếu sót về kiến thức cơ bản mà nhiều bạn đã mắc phải:
   - Từ $a^2 \;\vdots\; b$ suy ra $a \;\vdots\; b$ (từ $36 \;\vdots\; 4$ suy ra $6 \;\vdots\; 4$?!).
   - Từ $ab \;\vdots\; c$ và $(a, b) = 1$ suy ra $a \;\vdots\; c$ hoặc $b \;\vdots\; c$ (thử $a = 14,\; b = 15$ và $c = 6$?).
   - Từ $ab = cd$ suy ra $a \;\vdots\; c$ hoặc $b \;\vdots\; d$ (thử $a = 6,\; b = 35,\; c = 14$ và $d = 15$!).
   - Từ $a^2 + b^2 = c^2 + d^2$ suy ra $a = c$ và $b = d$ (thử $2^2 + 9^2 = 6^2 + 7^2$?).
   - Từ $a^2 b$ là số chính phương và $b \in \mathbb{Z}$ suy ra $b$ là số chính phương (?!).
   - Nếu đa thức $P(x)$ có nghiệm nguyên dương thì đa thức $P'(x)$ cũng có nghiệm nguyên dương (?!).
   - Từ $a \;\vdots\; b$ suy ra $(a, b) > 1$ (nếu $b = 1$ thì sao?).
   - Từ $ab \;\vdots\; c$ và $c \;\vdots\; a$ suy ra $ab = c$ (từ $3 \times 6 \;\vdots\; 9$ và $9 \;\vdots\; 3$ có $3 \times 6 = 9$?!).
   - Nếu phương trình $ax^2 + bx + c = 0,\; a \ne 0$, có nghiệm nguyên thì $-\dfrac{b}{a} \in \mathbb{Z}$ (cần phân biệt "có nghiệm nguyên" với "tất cả các nghiệm là số nguyên"!).
   - Nếu phương trình $ax^2 + bx + c = 0,\; a \ne 0$, có $\Delta$ (hoặc $\Delta'$) là số chính phương thì phương trình đó có nghiệm nguyên (?!).
3. Các bạn có lời giải tốt hơn cả đến từ Đắc Lắc, Vĩnh Long, Đồng Nai, Quảng Ngãi, Hà Tĩnh, Ninh Bình, Thái Bình, Hải Phòng, Hải Dương, Bắc Giang, Vĩnh Phúc, ĐHSP Vinh, ĐHQGHN (tiêu biểu: Nguyễn Văn Lý, Nguyễn Tuấn Anh, Ninh Hồng Phúc, Phạm Tuấn Anh, Trần Đức Thịnh, Vũ Duy Tuân, Trần Tất Đạt...).

*Nguyễn Khắc Minh*

## Bài T8/246
Tìm tất cả các hàm số $f: (0, +\infty) \to (0, +\infty)$ thỏa mãn:
$$f(x^{1964}) = f^{1996}(x) \quad \forall x > 0. \qquad (1)$$

### Lời giải
*(của đa số các bạn)*

Đặt $f(e^x) = g(x)$ với $g: (-\infty, +\infty) \to (0, +\infty)$. Khi đó $f(x^{1964}) = g(1964\ln x)$ và $f^{1996}(x) = g^{1996}(\ln x)$.

Vậy $(1)$ có dạng $g(1964\ln x) = g^{1996}(\ln x)\;\; \forall x > 0$, hay:
$$g(1964t) = g^{1996}(t) \quad \forall t \in \mathbb{R}. \qquad (2)$$

Đặt $\ln g(t) = h(t);\; h: \mathbb{R} \to \mathbb{R}$. Khi đó $g(1964t) = e^{h(1964t)}$ và $g^{1996}(t) = e^{1996h(t)}$. Vậy $(2)$ có dạng:
$$h(1964t) = 1996h(t) \quad \forall t \in \mathbb{R}. \qquad (3)$$

Với $t > 0$, đặt $h(t) = q(t)\cdot t^{\log_{1964} 1996}$. Khi đó $(3)$ có dạng $q(1964t) = q(t)\;\; \forall t > 0$. Vậy với $x > 1$ ta có:
$$f(x) = e^{(\ln x)^{\log_{1964} 1996}\cdot q(\ln x)},$$
trong đó $q: (0, +\infty) \to (-\infty, +\infty)$ là một hàm tuần hoàn nhân tính tùy ý chu kì $1964$ (tương tự cho $0 < x < 1$ và $f(1) = 1$).

### Nhận xét
Nhiều bạn có lời giải đúng đến từ Hà Nội, Đồng Nai, Hải Phòng, Đắc Lắc, Nghệ An, Hà Tây, Ninh Bình, Hải Dương, Thanh Hóa, TP. Hồ Chí Minh, Nam Định (tiêu biểu: Cung Thái Sơn, Nguyễn Thanh Tùng, Đoàn Thái Sơn, Nguyễn Thái Thọ, Hoàng Xuân Quý, Lê Duy Diễn, Lê Quang Nắm, Nguyễn Trọng Liên...).

*Nguyễn Văn Mậu*

## Bài T9/246
Cho tứ giác $ABCD$ nội tiếp trong một đường tròn. Hai đường chéo $AC$ và $BD$ cắt nhau tại $I$. Chứng minh rằng:
$$\frac{AB}{CD} + \frac{CD}{AB} + \frac{BC}{AD} + \frac{AD}{BC} \le \frac{IA}{IC} + \frac{IC}{IA} + \frac{IB}{ID} + \frac{ID}{IB}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-t9-246.svg' | relative_url }}" alt="Hình bài T9/246: tứ giác nội tiếp ABCD với hai đường chéo cắt nhau tại I">
  <figcaption>Hình bài T9/246</figcaption>
</figure>

### Lời giải
*(Dựa theo Vũ Duy Tuân, 12A, PTTHNK Ngô Sĩ Liên, Bắc Giang)*

Trong các tam giác $ABI,\; DCI$ ta có các cặp góc nội tiếp cùng chắn một cung nên bằng nhau là $\widehat{A} = \widehat{D}$ và $\widehat{B} = \widehat{C}$. Do đó $\triangle ABI \sim \triangle DCI$, suy ra $\dfrac{AB}{CD} = \dfrac{AI}{DI} = \dfrac{IB}{IC}$, tức là:
$$\frac{AB}{CD} = \sqrt{\frac{AI}{DI}\cdot\frac{IB}{IC}} = \sqrt{\frac{IA}{IC}\cdot\frac{IB}{ID}} \le \frac{1}{2}\left(\frac{IA}{IC} + \frac{IB}{ID}\right). \qquad (1)$$

Một cách tương tự, ta cũng có:
$$\frac{CD}{AB} \le \frac{1}{2}\left(\frac{IC}{IA} + \frac{ID}{IB}\right), \qquad (2)$$
$$\frac{BC}{AD} \le \frac{1}{2}\left(\frac{IB}{ID} + \frac{IC}{IA}\right), \qquad (3)$$
$$\frac{AD}{BC} \le \frac{1}{2}\left(\frac{IA}{IC} + \frac{ID}{IB}\right). \qquad (4)$$

Cộng $(1), (2), (3), (4)$ vế với vế, suy ra đpcm. Dấu "$=$" xảy ra khi và chỉ khi $IA = IB = IC = ID$, hay $ABCD$ là hình chữ nhật.

### Nhận xét
Có $287$ bài giải trong đó chỉ có một bài giải sai. Ngoài cách giải trên, một số bạn dùng các công thức tính diện tích để có $BI : ID = S(BAC) : S(DAC) = BA\cdot BC : DA\cdot DC$ rồi áp dụng định lí Côsi. Lời giải tốt gồm các bạn từ Bắc Giang, Đà Nẵng, Hà Nội, Nghệ An, Thanh Hóa, Vũng Tàu, Bắc Ninh (tiêu biểu: Vũ Duy Tuân, Nguyễn Tấn Phong, Đinh Hữu Toàn, Chu Việt Tuấn, Lê Duy Diễn, Lương Anh Hùng, Lê Sơn Tùng).

*Đặng Viễn*

## Bài T10/246
Cho hình chữ nhật $ABCD$ nội tiếp đường tròn tâm $O$, có độ dài các cạnh là $AB = a;\; BC = b$. Điểm $M$ chuyển động trên đường tròn. Tìm giá trị lớn nhất và nhỏ nhất của $S = MA + MB + MC + MD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-t10-246.svg' | relative_url }}" alt="Hình bài T10/246: hình chữ nhật ABCD nội tiếp đường tròn (O) và điểm M chuyển động">
  <figcaption>Hình bài T10/246</figcaption>
</figure>

### Lời giải
*(của bạn Trương Quang Trị, 12A1, THCB Sơn Tịnh I, Quảng Ngãi, có sửa đổi)*

Đặt $AC = BD = 2R$. Giả sử $M \in \widehat{AB}$ (h.1). Đặt $\varphi = \operatorname{sđ}\widehat{AB}$; $\alpha = \operatorname{sđ}\widehat{AM}$; $\beta = \operatorname{sđ}\widehat{BM}$. Ta có $\alpha + \beta = \varphi$ *(chú ý các góc nội tiếp tương ứng là $\dfrac{\alpha}{2}, \dfrac{\beta}{2}$, với $\alpha, \beta$ ở dưới kí hiệu nửa số đo cung)*. Ta có:
$$\begin{aligned}
MA + MB + MC + MD &= (MA + MC) + (MB + MD) \\
&= 2R(\sin\alpha + \cos\alpha) + 2R(\sin\beta + \cos\beta) \\
&= 2\sqrt{2}R\left(\cos\left(\alpha - \frac{\pi}{4}\right) + \cos\left(\beta - \frac{\pi}{4}\right)\right) \\
&= 4\sqrt{2}R\cos\left(\frac{\alpha + \beta}{2} - \frac{\pi}{4}\right)\cos\frac{\alpha - \beta}{2} \\
&= 4\sqrt{2}R\cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right)\cos\frac{\alpha - \beta}{2}.
\end{aligned}$$

Vậy:
- $(MA + MB + MC + MD)_{\min} \Leftrightarrow \cos\dfrac{\alpha - \beta}{2}$ min $\Leftrightarrow |\alpha - \beta|$ max $\Leftrightarrow \left[\begin{aligned} M &\equiv A \\ M &\equiv B. \end{aligned}\right.$
- $(MA + MB + MC + MD)_{\max} \Leftrightarrow \cos\dfrac{\alpha - \beta}{2}$ max $\Leftrightarrow |\alpha - \beta|$ min $\Leftrightarrow \alpha = \beta \Leftrightarrow M$ trùng trung điểm $M_1$ của cung $\widehat{AB}$.

Xét tiếp các trường hợp $M \in \widehat{DC};\; M \in \widehat{AD};\; M \in \widehat{BC}$, ta rút ra kết luận:
- $(MA + MB + MC + MD)$ **nhỏ nhất** $\Leftrightarrow M \in \{A, B, C, D\}$ và giá trị nhỏ nhất đó bằng:
$$a + b + \sqrt{a^2 + b^2}.$$

Gọi $M_2, M_3, M_4$ là trung điểm của các cung $\widehat{CD},\; \widehat{AD},\; \widehat{BC}$. Ta thấy:
$$\begin{aligned}
M_1A + M_1B + M_1C + M_1D &= M_2A + M_2B + M_2C + M_2D \\
&= 4\sqrt{2}R\cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) = 4R\sqrt{2\cos^2\left(\frac{\varphi}{2} - \frac{\pi}{4}\right)} \\
&= 4R\sqrt{1 + \cos\left(\varphi - \frac{\pi}{2}\right)} = 4R\sqrt{1 + \sin\varphi} \\
&= 4R\sqrt{1 + \frac{a}{2R}} = 2\sqrt{4R^2 + a\cdot 2R} = 2\sqrt{a^2 + b^2 + a\sqrt{a^2 + b^2}}.
\end{aligned}$$

Tương tự như vậy ta có:
$$M_3A + M_3B + M_3C + M_3D = M_4A + M_4B + M_4C + M_4D = 2\sqrt{a^2 + b^2 + b\sqrt{a^2 + b^2}}.$$

- **Nếu $a > b$:** giá trị lớn nhất đạt tại $M \equiv M_1$ hoặc $M \equiv M_2$ và bằng $2\sqrt{a^2 + b^2 + a\sqrt{a^2 + b^2}}$.
- **Nếu $b > a$:** giá trị lớn nhất đạt tại $M \equiv M_3$ hoặc $M \equiv M_4$ và bằng $2\sqrt{a^2 + b^2 + b\sqrt{a^2 + b^2}}$.
- **Nếu $a = b$:** giá trị lớn nhất đạt tại $M \in \{M_1, M_2, M_3, M_4\}$ và bằng $2\sqrt{a^2 + b^2 + a\sqrt{a^2 + b^2}} = 2a\sqrt{2 + \sqrt{2}}$.

### Nhận xét
1. Đề toán này nên hỏi rõ hơn là: *Tính giá trị nhỏ nhất và lớn nhất của tổng $MA + MB + MC + MD$ theo $a, b$.*
2. Không ít bạn giải sai trường hợp lớn nhất khi cho rằng đạt cực đại tại mọi $M \in \{M_1, M_2, M_3, M_4\}$ mà không so sánh $a$ và $b$.
3. Có $180$ bạn tham gia giải bài này; lời giải tốt tiêu biểu có Đào Thị Mỹ Châu (Quảng Trị), Lê Đình Bình (Đắc Lắc), Vũ Tuấn Anh (Thái Nguyên), Trần Bá Đón (Huế), Nguyễn Thái Thọ (Nghệ An)...

*Nguyễn Minh Hà*

## Bài L1/246
Cho đoạn mạch vẽ sơ đồ như hình vẽ cho biết $L_1 = \dfrac{2}{\pi}\text{ (H)},\; C_1 = \dfrac{10^{-4}}{\pi}\text{ (F)}$. Hiệu điện thế xoay chiều giữa hai đầu $A$ và $B$ là $u = 120\sqrt{2}\sin 100\pi t\text{ (V)}$. Còn cường độ dòng điện chạy trong mạch $i = 1{,}2\sqrt{2}\sin 100\pi t\text{ (A)}$. $X$ là đoạn mạch gồm hai trong ba phần tử $R, L$ hoặc $C$ mắc nối tiếp hoặc song song. Hãy xác định cấu tạo của đoạn mạch $X$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-l1-246.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều bài L1/246">
  <figcaption>Hình bài L1/246</figcaption>
</figure>

### Hướng dẫn giải
Dùng phương pháp giản đồ véctơ. Trước hết nhận xét rằng theo đề bài thì $u$ và $i$ cùng pha.

- **Xét trường hợp $X$ gồm $2$ phần tử mắc nối tiếp:** Công suất của mạch $P = UI\cos\varphi = UI = I^2 R \Rightarrow R = \dfrac{U}{I} = 100\,\Omega$ *(bản in gốc gõ nhầm $100\pi$)*. Vậy đoạn mạch có $R$. Từ điều kiện $\tan\varphi = 0$, suy ra trường hợp $R$ nối tiếp $L$ bị loại (vì $Z_{L_1} = 200\,\Omega > Z_{C_1} = 100\,\Omega$, nên $Z_1 = Z_{C_1} - Z_{L_1} < 0$) và chỉ còn $R$ nối tiếp $C$. Khi đó $Z_C = Z_{L_1} - Z_{C_1} = 100\,\Omega$, suy ra:
$$C = C_1 = \frac{10^{-4}}{\pi}\text{ F}.$$

- **Xét trường hợp $X$ gồm $2$ phần tử mắc song song:** Vì $P = UI \ne 0$ nên trong mạch phải có $R$. Như vậy có thể $R \parallel L$ hoặc $R \parallel C$. Với $R \parallel L$ thì $u$ không thể cùng pha với $i$. Vì vậy chỉ có thể xét $R \parallel C$. Vẽ giản đồ véctơ suy ra:
$$Z_C = R = 200\,\Omega \quad \text{và} \quad C = \frac{10^{-4}}{2\pi}\text{ F}.$$

### Nhận xét
Các em có lời giải đầy đủ (phân tích, lập luận rõ ràng) đến từ Hưng Yên, Hà Tây, Hà Nội, Hải Phòng, Quảng Trị, Nghệ An, Yên Bái, Quảng Bình, Bắc Ninh, Phú Yên, Thanh Hóa, Thái Bình (tiêu biểu: Nguyễn Thảo Huyền, Nguyễn Trung Hậu, Nguyễn Quang Tùng, Võ Như Phương, Nguyễn Trọng Trần Hòa, Lê Đức Thuận...).

*Mai Anh*

## Bài L2/246
Một xe chở nước, chứa đầy nước, có thể lăn không ma sát trên một mặt phẳng nằm ngang như hình vẽ. Nước có khối lượng riêng là $D$. Nếu một tia nước nằm ngang, có tiết diện là $a$ chảy qua lỗ $A$ với vận tốc $v = \sqrt{2gh}$ thì ngoại lực $F$ tác dụng vào thành $B$ của xe phải bằng bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/figures/fig-03-l2-246.svg' | relative_url }}" alt="Hình bài L2/246: xe chở nước có lỗ A ở độ sâu h, tia nước phun với vận tốc v và ngoại lực F tác dụng vào thành B">
  <figcaption>Hình bài L2/246</figcaption>
</figure>

### Hướng dẫn giải
Coi xe chở nước là một hệ. Gọi $\vec{p}$ là động lượng của hệ, $\vec{F}$ là ngoại lực tác dụng vào hệ theo phương ngang. Ta có $\vec{F} = \dfrac{\Delta\vec{p}}{\Delta t}$; chiếu lên trục $Ox$ nằm ngang:
$$F = \frac{\Delta p_x}{\Delta t}, \qquad (1)$$
trong đó $\Delta p_x$ là độ biến thiên động lượng của hệ gây ra bởi lượng nước chảy ra khỏi lỗ $A$ trong thời gian $\Delta t$:
$$\Delta p_x = m v_x = DVv. \qquad (2)$$

Thay $V = av\Delta t$ vào $(2)$ ta được $\Delta p_x = aDv^2\Delta t$. Từ $(1)$ suy ra:
$$F = aDv^2 = aD\cdot 2gh = 2aDgh.$$

*Chú ý:* Có thể giải bài toán bằng cách áp dụng định luật Bécnuli.

### Nhận xét
Các em có lời giải đúng và lập luận chặt chẽ đến từ Tuyên Quang, Nghệ An, Thái Bình, Đà Nẵng, Quảng Bình, Ninh Bình, Quảng Trị, Phú Thọ, Vĩnh Phúc, Thanh Hóa, Hưng Yên, Nam Định, TP. Hồ Chí Minh, Yên Bái, Huế, Đắc Lắc, Long An (tiêu biểu: Hoàng Văn Hậu, Vũ Thành Mạnh, Trần Anh Tuấn, Võ Như Phương, Phạm Quốc Anh, Nguyễn Trung Dũng, Nguyễn Anh Tuấn...).

*Mai Anh*

## Thông báo của Tòa soạn

- Các bạn tham gia cuộc thi giải Toán – Lý lưu ý: Không viết chung các lời giải khác nhau của các bài khác nhau vào cùng $1$ tờ giấy. Nhiều lời giải có thể cho chung vào trong $1$ phong bì để gửi về Tòa soạn (25 Hàn Thuyên, Hà Nội). Ở từng lời giải cần ghi rõ họ tên, lớp, trường, huyện, tỉnh, thành phố!
- Đặt mua tạp chí tại các Bưu Điện hoặc các Công ty Sách và Thiết bị trường học.
