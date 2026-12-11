---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 311)"
slug: "10-giai-bai-ky-truoc-311"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 315
month: "09"
year: 2003
magazine_pages: "tr. 12–20"
pages: "tr. 12–20"
lang: vi
permalink: /thtt/315/10-giai-bai-ky-truoc-311/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu mục Giải bài kì trước">
</figure>

## Bài T1/311 *(Lớp 6)*

**Đề bài.** So sánh hai phân số sau:
$$A = \frac{2003^{2003} + 1}{2003^{2004} + 1}, \qquad B = \frac{2003^{2002} + 1}{2003^{2003} + 1}.$$
Bạn tìm được bao nhiêu cách giải?

**Lời giải.** Quy đồng mẫu số của $A$ và $B$ thì tử số của $B - A$ là
$$\begin{aligned}
C &= (2003^{2004} + 1)(2003^{2002} + 1) - (2003^{2003} + 1)^2 \\
&= 2003^{4006} + 2003^{2004} + 2003^{2002} + 1 - 2003^{4006} - 2 \cdot 2003^{2003} - 1 \\
&= 2003^{2003}(2003 - 1) - 2003^{2002}(2003 - 1) \\
&= 2003^{2002} \cdot 2002^2.
\end{aligned}$$
Vì $C > 0$ và mẫu số chung dương nên $B > A$.

**Nhận xét.** Ngoài cách nêu trên còn có nhiều cách giải khác. Dưới đây trình bày vắn tắt một số cách giải ngắn gọn khác (với $A, B$ đều là số dương):

- *Cách 2.* Ta có $A < B \Leftrightarrow \dfrac{1}{A} > \dfrac{1}{B}$. Quy đồng mẫu số rồi xét hiệu hai tử số là $C$ như trên. Nói cách khác, đó là việc quy đồng tử số của $A$ và $B$ rồi so sánh hiệu hai mẫu số là $C$ như trên.
- *Cách 3.*
  $$\frac{1}{A} = \frac{2003(2003^{2003} + 1) - 2002}{2003^{2003} + 1} = 2003 - \frac{2002}{2003^{2003} + 1},$$
  $$\frac{1}{B} = \frac{2003(2003^{2002} + 1) - 2002}{2003^{2002} + 1} = 2003 - \frac{2002}{2003^{2002} + 1}.$$
  So sánh hai mẫu số suy ra $A < B$.
- *Cách 4.*
  $$2003A = 1 + \frac{2002}{2003^{2004} + 1}, \qquad 2003B = 1 + \frac{2002}{2003^{2003} + 1}.$$
  Từ $2003A < 2003B$ suy ra $A < B$.
- *Cách 6.* Trước hết chứng minh rằng nếu $\dfrac{a}{b} < \dfrac{c}{d}$ với $b, d$ dương thì $\dfrac{a}{b} < \dfrac{a+c}{b+d}$. Từ đó:
  $$A = \frac{2003^{2003} + 1}{2003^{2004} + 1} < \frac{2003^{2003} + 1 + 2002}{2003^{2004} + 1 + 2002} = B.$$
  Với bài này có thể thay số $2003$ bằng một số $n > 1$.

*Nhiều bạn đọc ở Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Tây, Hải Dương, Hải Phòng, Thái Bình, Nam Định, Nghệ An, Thừa Thiên – Huế, Bình Định, Khánh Hòa, Đắc Lắc đã trình bày nhiều cách giải hay.* — **VIỆT HẢI**

## Bài T2/311 *(Lớp 7)*

**Đề bài.** Cho tam giác $ABC$. Dựng đoạn thẳng $BD$ sao cho $\widehat{ABD} = 60^\circ$, $BD = BA$ và tia $BA$ nằm giữa hai tia $BC, BD$. Dựng đoạn thẳng $BE$ sao cho $\widehat{CBE} = 60^\circ$, $BE = BC$ và tia $BC$ nằm giữa hai tia $BA, BE$. Gọi $M$ là trung điểm của $DE$, $P$ là giao điểm hai đường trung trực của các đoạn thẳng $BA$ và $BD$. Tính các góc của tam giác $CMP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t2-311-tam-giac-cmp.svg' | relative_url }}" alt="Hình vẽ Bài T2/311">
  <figcaption>Minh họa Bài T2/311: Tam giác $ABC$ với hai tam giác đều $ABD, BCE$ dựng phía ngoài.</figcaption>
</figure>

**Lời giải.** *(của Nguyễn Thu Trang, 7E, THCS Quảng Tâm, Quảng Xương, Thanh Hóa)*

Từ giả thiết suy ra ngay $ABD$ và $BCE$ là các tam giác đều nằm phía ngoài $\triangle ABC$. Trên tia đối của tia $MP$ lấy điểm $N$ sao cho $MN = MP$. Ta có $\triangle PMD = \triangle NME \text{ (c.g.c)} \Rightarrow PD = NE$ và $PD \parallel NE$, mà $PD \perp AB \Rightarrow EN \perp AB$. Hạ $EH \perp BC$ ta có $\widehat{NEH} = \widehat{ABC} \Rightarrow \widehat{PBC} = \widehat{NEC}$. Từ đó $\triangle PBC = \triangle NEC \text{ (c.g.c)} \Rightarrow CP = CN$. Mặt khác $\widehat{PCB} = \widehat{NCE} \Rightarrow \widehat{PCN} = \widehat{BCE} = 60^\circ \Rightarrow \triangle CPN$ là tam giác đều. Vì $M$ là trung điểm của $PN$ nên $\widehat{PMC} = 90^\circ$; $\widehat{MPC} = 60^\circ$; $\widehat{PCM} = 30^\circ$.

**Nhận xét.** Bài này không khó, các bạn tham gia giải đều có lời giải đúng. *(Biểu dương các bạn ở Vĩnh Phúc, Nam Định, Thanh Hóa, Nghệ An, Hải Dương có lời giải tốt.)* — **NGUYỄN XUÂN BÌNH**

## Bài T3/311

**Đề bài.** Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^2 - 4x + 1 = 0$. Chứng minh rằng $x_1^{2n} + x_2^{2n}$ có thể biểu diễn thành tổng các bình phương của $3$ số nguyên liên tiếp với bất kì số nguyên dương $n$.

**Lời giải.** Giả sử $x_1 > x_2$. Ta có $x_1 = 2 + \sqrt{3}$, $x_2 = 2 - \sqrt{3}$ và
$$x_1^{2n} + x_2^{2n} = (x_1^n - x_2^n)^2 + 2(x_1 x_2)^n = (x_1^n - x_2^n)^2 + 2.$$
Chúng ta sẽ chứng minh bằng quy nạp theo $n = 1, 2, 3, \dots$
$$x_1^n - x_2^n = \sqrt{3} \cdot k_n, \quad k_n \in \mathbb{N}^* \qquad (*)$$
Thật vậy $x_1 - x_2 = 2\sqrt{3}$, $k_1 = 2$; $x_1^2 - x_2^2 = 8\sqrt{3}$, $k_2 = 8$, và từ công thức
$$x_1^{n+1} - x_2^{n+1} = (x_1^n - x_2^n)(x_1 + x_2) - (x_1^{n-1} - x_2^{n-1})x_1 x_2 = 4(x_1^n - x_2^n) - (x_1^{n-1} - x_2^{n-1})$$
ta nhận được $k_{n+1} = 4k_n - k_{n-1}$ với mọi $n = 2, 3, \dots$.

Vậy $(*)$ đúng, do đó
$$x_1^{2n} + x_2^{2n} = (x_1^n - x_2^n)^2 + 2 = 3k_n^2 + 2 = (k_n - 1)^2 + k_n^2 + (k_n + 1)^2 \quad \text{(đpcm)}.$$

**Nhận xét.** 1) Khẳng định $(*)$ có thể chứng minh bằng cách dùng khai triển nhị thức Niutơn. 2) Tòa soạn nhận được lời giải của $108$ bạn, hầu hết giải đúng *(biểu dương các bạn lớp 7, 8 ở Bắc Giang, Phú Thọ, Hà Tây, Vĩnh Phúc, Nam Định, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Trị, Tây Ninh, Khánh Hòa)*. — **NGUYỄN MINH ĐỨC**

## Bài T4/311

**Đề bài.** Tìm tất cả bộ ba số $a, b, c$ thỏa mãn đẳng thức
$$(a^2 + 1)(b^2 + 2)(c^2 + 8) = 32abc.$$

**Lời giải.** *(của nhiều bạn)*

Sử dụng bất đẳng thức Côsi cho hai số, ta có:
$$a^2 + 1 \ge 2|a|, \qquad b^2 + 2 \ge 2\sqrt{2}|b|, \qquad c^2 + 8 \ge 2\sqrt{8}|c|.$$
Từ đó, ta thu được $(a^2 + 1)(b^2 + 2)(c^2 + 8) \ge 32|abc| \ge 32abc$, đẳng thức xảy ra chỉ khi $|a| = 1$, $|b| = \sqrt{2}$, $|c| = \sqrt{8}$ và $abc$ là số dương. Ta thu được tất cả $4$ bộ số $(a, b, c)$ thỏa mãn là $(1, \sqrt{2}, \sqrt{8})$, $(-1, -\sqrt{2}, \sqrt{8})$, $(-1, \sqrt{2}, -\sqrt{8})$ và $(1, -\sqrt{2}, -\sqrt{8})$.

**Nhận xét.** Rất nhiều bạn giải bài toán này, đáng tiếc là chỉ có khoảng một nửa số bài gửi có đáp số đầy đủ $4$ nghiệm; nhiều bạn chỉ giải với $a, b, c$ dương *(biểu dương các bạn có lời giải đầy đủ, ngắn gọn ở Khánh Hòa, Quảng Trị, Bình Định, Quảng Ngãi, Đồng Tháp, Phú Yên, Đồng Nai, Quảng Ninh)*. — **VŨ ĐÌNH HÒA**

## Bài T5/311

**Đề bài.** Tìm giá trị nhỏ nhất của biểu thức
$$A = \frac{a^8}{(a^2 + b^2)^2} + \frac{b^8}{(b^2 + c^2)^2} + \frac{c^8}{(c^2 + a^2)^2}$$
trong đó $a, b, c$ là các số thực dương thỏa mãn điều kiện $ab + bc + ca = 1$.

**Lời giải.** *(của nhiều bạn)*

Áp dụng bất đẳng thức Bu-nhi-a-cốp-xki ta có:
$$A = \frac{a^8}{(a^2 + b^2)^2} + \frac{b^8}{(b^2 + c^2)^2} + \frac{c^8}{(c^2 + a^2)^2} \ge \frac{\left(\dfrac{a^4}{a^2 + b^2} + \dfrac{b^4}{b^2 + c^2} + \dfrac{c^4}{c^2 + a^2}\right)^2}{3} = \frac{B^2}{3} \qquad (1)$$
$$\left((a^2 + b^2) + (b^2 + c^2) + (c^2 + a^2)\right)\left(\frac{a^4}{a^2 + b^2} + \frac{b^4}{b^2 + c^2} + \frac{c^4}{c^2 + a^2}\right) \ge (a^2 + b^2 + c^2)^2$$
$$\Rightarrow B \ge \frac{a^2 + b^2 + c^2}{2}. \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra
$$A \ge \frac{(a^2 + b^2 + c^2)^2}{12} \ge \frac{(ab + bc + ca)^2}{12} = \frac{1}{12}.$$
Vậy $\min A = \dfrac{1}{12} \Leftrightarrow a = b = c = \dfrac{1}{\sqrt{3}}$.

**Nhận xét.** 1) Một số bạn đã có nhận xét đúng: a) Điều kiện $a, b, c$ dương trong đề bài là không cần thiết; b) Có thể thay giả thiết $ab + bc + ca = 1$ bằng giả thiết "mạnh hơn": $ab + bc + ca \ge 1$; c) Có thể tổng quát cho $n$ số thực: tìm giá trị nhỏ nhất của $\dfrac{a_1^8}{(a_1^2 + a_2^2)^2} + \dfrac{a_2^8}{(a_2^2 + a_3^2)^2} + \dots + \dfrac{a_n^8}{(a_n^2 + a_1^2)^2}$ với $a_1 a_2 + a_2 a_3 + \dots + a_n a_1 = k$ và không có hai số nào cùng bằng $0$. 2) Hơn $200$ bạn tham gia giải bài này và hầu hết giải đúng *(biểu dương các bạn ở Vĩnh Phúc, Phú Thọ, Lạng Sơn, Hà Nội, Hải Phòng, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Gia Lai, Tây Ninh, Quảng Nam)*. — **TRẦN HỮU NAM**

## Bài T6/311

**Đề bài.** Cho tam giác $ABC$ vuông tại $A$. Dựng hình chữ nhật $EFGD$ sao cho $E, F$ là các điểm trên cạnh $BC$, còn $G, D$ lần lượt là các điểm trên cạnh $AC, AB$. Gọi $R_1, R_2$ và $R_3$ là bán kính đường tròn nội tiếp các tam giác $BDE, CGF$ và $ADG$ theo thứ tự. Chứng minh rằng diện tích $EFGD$ lớn nhất khi và chỉ khi $R_1^2 + R_2^2 = R_3^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t6-311-hinh-chu-nhat-efgd.svg' | relative_url }}" alt="Hình vẽ Bài T6/311">
  <figcaption>Minh họa Bài T6/311: Hình chữ nhật $EFGD$ nội tiếp tam giác vuông $ABC$.</figcaption>
</figure>

**Lời giải.** Kẻ $AH \perp BC$. Ta có $\triangle ADG \backsim \triangle EBD \backsim \triangle FGC$. Kí hiệu $S$ là diện tích, ta có:
$$\frac{S_{BDE}}{S_{ADG}} = \frac{R_1^2}{R_3^2}; \qquad \frac{S_{CGF}}{S_{ADG}} = \frac{R_2^2}{R_3^2}. \qquad (1)$$
Mặt khác $\triangle BDE \backsim \triangle BAH$, $\triangle CGF \backsim \triangle CAH$ nên
$$\frac{S_{ADG}}{S_{ABC}} = \frac{AD^2}{AB^2} \quad \text{và} \quad \frac{BD^2}{BA^2} = \frac{S_{BDE}}{S_{BAH}} = \frac{CG^2}{CA^2} = \frac{S_{CGF}}{S_{CAH}} = \frac{S_{BDE} + S_{CGF}}{S_{ABC}}. \qquad (2)$$
Ta lại có
$$\frac{S_{EFGD}}{S_{ABC}} = \frac{2DE \times DG}{AH \times BC} = 2\frac{DE}{AH} \times \frac{DG}{BC} = 2\frac{BD}{AB} \times \frac{AD}{AB}. \qquad (3)$$
Mà
$$\frac{BD}{AB} \times \frac{AD}{AB} \le \frac{1}{4}\left(\frac{BD}{AB} + \frac{AD}{AB}\right)^2 = \frac{1}{4} \qquad (4)$$
(theo BĐT trung bình cộng – trung bình nhân).

Từ $(3)$ và $(4)$ có $S_{EFGD} \le \dfrac{1}{2} S_{ABC}$.

Vậy $S_{EFGD}$ lớn nhất $\Leftrightarrow AD = BD \Leftrightarrow S_{ADG} = S_{BDE} + S_{CGF}$ (theo $(2)$) $\Leftrightarrow \dfrac{R_1^2}{R_3^2} + \dfrac{R_2^2}{R_3^2} = 1$ (do $(1)$) $\Leftrightarrow R_3^2 = R_1^2 + R_2^2$.

**Nhận xét.** 1) Trong bài toán trên ta có thể thay các $R_i$ bằng bán kính đường tròn ngoại tiếp, độ dài đường trung tuyến... miễn là tỉ số giữa chúng bằng tỉ số đồng dạng. 2) *(Biểu dương các bạn giải tốt ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Phòng, Hà Nội, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định, Khánh Hòa, TP. HCM.)* — **BÍNH NAM HÀ**

## Bài T7/311

**Đề bài.** Dây cung $DE$ của đường tròn ngoại tiếp tam giác $ABC$ cắt đường tròn nội tiếp tam giác này tại các điểm $M$ và $N$. Chứng minh rằng $DE \ge 2MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t7-311-day-cung-de-mn.svg' | relative_url }}" alt="Hình vẽ Bài T7/311">
  <figcaption>Minh họa Bài T7/311: Dây cung $DE$ và dây cung cực trị $PQ \perp OI$.</figcaption>
</figure>

**Lời giải.** Dựng đường tròn $\mathscr{C}$ tâm trùng tâm $I$ đường tròn nội tiếp $\triangle ABC$, tiếp xúc với $DE$ tại $L$. Gọi $H$ là giao của đường thẳng $OI$ với đường tròn $\mathscr{C}$ với $OH = OI + IH$. Ta sẽ chứng minh $DE \ge PQ$ (với $PQ \perp OI$ tại $H$). Kẻ $OK \perp DE$.

Ta có $OH = OI + IH = OI + IL \ge OL \ge OK$. Do đó $DE \ge PQ$.

Để chứng minh $DE \ge 2MN$ ta chỉ cần chứng minh $PQ \ge 2XY$ ($X, Y$ là giao của $PQ$ với đường tròn nội tiếp $\triangle ABC$). Đặt $IH = d_1$, $IO = d$. Ta phải chứng minh
$$XY^2 = 4(r^2 - d_1^2) \le \frac{1}{4}PQ^2 = R^2 - (d + d_1)^2$$
hay
$$4(r^2 - d_1^2) \le R^2 - (d_1 + d)^2 \qquad (1)$$
($R, r$ là bán kính đường tròn ngoại tiếp và nội tiếp của $\triangle ABC$).

- *Nếu $R \ge 6r$* ta có
  $$(1) \Leftrightarrow 4(r - d_1)(r + d_1) \le (R - d - d_1)(R + d + d_1). \qquad (2)$$
  $H$ nằm trong đường tròn nội tiếp $\triangle ABC$ nên $r \ge d_1$.
  - Nếu $d \ge d_1$ thì $R + d + d_1 \ge 6r + d + d_1 \ge 6r + 2d_1 \ge 4r + 4d_1$, mà $R > d + r$ nên $R - d - d_1 > r - d_1$ suy ra $(2)$ đúng, dẫn đến $(1)$ đúng.
  - Nếu $d_1 \ge d$ thì $R - d - d_1 \ge 6r - d - d_1 > 6r - d - d_1 - (2r - d + 3d_1) = 4r - 4d_1$, mà $R + d + d_1 > r + d_1$ suy ra $(2)$ đúng, dẫn đến $(1)$ đúng.
- *Nếu $2r \le R \le 6r$*, ta có
  $$(1) \Leftrightarrow 4r^2 - 4d_1^2 \le R^2 - d_1^2 - d^2 - 2dd_1. \qquad (3)$$
  Áp dụng hệ thức Ơle $d^2 = R^2 - 4Rr$ (chú ý trong nguyên bản dùng $d^2 = R^2 - 2Rr$) — theo nguyên bản bài giải:
  $$4r^2 - 4d_1^2 \le 2Rr - d_1^2 - 2dd_1 \Leftrightarrow 3d_1^2 - 2dd_1 + 2Rr - 4r^2 \ge 0$$
  $$\Leftrightarrow 3\left(d_1 - \frac{d}{3}\right)^2 + \frac{1}{3}(6Rr - 12r^2 - d^2) \ge 0$$
  $$\Leftrightarrow 3\left(d_1 - \frac{d}{3}\right)^2 + \frac{1}{3}(6Rr - 12r^2 - R^2 + 2Rr) \ge 0$$
  $$\Leftrightarrow 3\left(d_1 - \frac{d}{3}\right)^2 - \frac{1}{3}(R - 2r)(R - 6r) \ge 0.$$
  Điều này đúng vì $2r \le R \le 6r$. Vậy $(3)$ đúng, dẫn đến $(1)$ đúng.

Tóm lại $DE \ge 2MN$. Đẳng thức xảy ra khi $\triangle ABC$ đều và $DE$ là đường kính đường tròn ngoại tiếp.

**Nhận xét.** 1) Đa số các bạn dùng hệ thức Ơle để làm bài này, tuy nhiên đa số chứng minh đều phụ thuộc vào hình vẽ, thiếu chặt chẽ. 2) Hai bạn *Lê Việt Hưng* (7A3, THCS Quang Trung, Thanh Hóa) và *Nguyễn Thành Phúc* (9A, THCS Tây Đô, Vĩnh Lộc, Thanh Hóa) có lời giải tốt. — **VŨ KIM THỦY**

## Bài T8/311

**Đề bài.** Mỗi quân cờ đôminô gồm hai hình vuông có $1$ cạnh chung, trong hình vuông thứ nhất và thứ hai ghi $x$ và $y$ dấu chấm, được kí hiệu là $(x, y)$ hoặc $(y, x)$. Với mỗi cặp số $(x, y)$ (cũng viết là $(y, x)$) chỉ có $1$ quân cờ. Chia tập hợp các quân cờ mà $1 \le x \le 5$ và $1 \le y \le 5$ ra thành $3$ nhóm, mỗi nhóm xếp thành chuỗi khép kín dạng hình dưới, trong đó các số $a, b, c, d, e$ không nhất thiết khác nhau. Hỏi có tất cả bao nhiêu cách chia nhóm như thế?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t8-311-domino.svg' | relative_url }}" alt="Sơ đồ các chuỗi đôminô khép kín trong Bài T8/311">
  <figcaption>Cấu trúc chuỗi đôminô khép kín và dạng các Nhóm 1, Nhóm 2, Nhóm 3.</figcaption>
</figure>

**Lời giải.** Ta gọi quân cờ (quân đô-mi-nô) dạng $(x, x)$, $x \in \{1, 2, 3, 4, 5\}$ là quân đúp. Dễ thấy mỗi nhóm không thể có ba quân đúp. Do đó có một nhóm, gọi là nhóm $3$, chứa đúng một quân đúp $(e, e)$ và hai nhóm kia mỗi nhóm có chứa hai quân đúp.

- Nhóm $1$ chứa hai quân đúp $(a, a), (b, b)$
- Nhóm $2$ chứa hai quân đúp $(c, c), (d, d)$
với $a, b, c, d, e$ phân biệt $\in \{1, 2, 3, 4, 5\}$.

Số cách chia tập $\{1, 2, 3, 4, 5\}$ thành $3$ nhóm mà một nhóm có $1$ phần tử, hai nhóm kia mỗi nhóm có $2$ phần tử là $\dfrac{5!}{2!2!1!} \cdot \dfrac{1}{2!} = 15$.

Do chuỗi khép kín nên có thể chuyển chỗ quân cờ theo chiều kim đồng hồ để Nhóm $1$ có dạng $(1)$ với $x \ne a, b$ và Nhóm $2$ có dạng $(2)$ với $y \ne c, d$ (như hình vẽ).

Ta thấy số $e$ phải thuộc vào một trong hai nhóm trên. Chẳng hạn nếu $y = e$ thì dễ thấy $x \in \{c, d\}$ và khi đó nhóm $3$ hoàn toàn được xác định với $t \ne x$, $t \in \{c, d\}$ (tức là nếu $x = c$ thì $t = d$, nếu $x = d$ thì $t = c$).

Như vậy có $4$ cách chọn dạng $(1)$, $(2)$: cụ thể $y = e, x \in \{c, d\}$ và $x = e, y \in \{a, b\}$.

Do đó có cả thảy $15 \cdot 4 = 60$ cách chia nhóm.

**Nhận xét.** Phần lớn các lời giải gửi đến cho đáp số không đúng; dạng toán tổ hợp vẫn còn là điều thách thức đối với nhiều bạn *(biểu dương 9 bạn ở Hải Dương, Ninh Bình, TP. HCM, ĐHSP Hà Nội, Đà Nẵng, Đồng Nai, Cần Thơ, Phú Thọ, Nghệ An đã làm đúng)*. — **ĐẶNG HÙNG THẮNG**

## Bài T9/311

**Đề bài.** Chứng minh rằng với mọi $x$ thuộc $\left[0; \dfrac{\pi}{2}\right]$ ta luôn có
$$\sin x \le \frac{4}{\pi} x - \frac{4}{\pi^2} x^2. \qquad (1)$$

**Lời giải.** Xét hàm số:
$$f(x) = \sin x - \frac{4}{\pi} x + \frac{4}{\pi^2} x^2; \qquad x \in \left[0; \frac{\pi}{2}\right]. \qquad (2)$$
Ta có $f'(x) = \cos x - \dfrac{4}{\pi} + \dfrac{8}{\pi^2} x$ và $f''(x) = -\sin x + \dfrac{8}{\pi^2}$.

Suy ra $f''(x) = 0 \Leftrightarrow x = \arcsin\dfrac{8}{\pi^2} = b \in \left(0; \dfrac{\pi}{2}\right)$.

Vậy $f'(x)$ là hàm số liên tục và đồng biến trên $[0; b]$, nghịch biến trên $\left[b; \dfrac{\pi}{2}\right]$.

Đồng thời, ta lại có $f'(0) < 0$ và $f'\left(\dfrac{\pi}{2}\right) = 0$ nên $f'(0) f'(b) < 0$, do đó tồn tại duy nhất số thực $c \in (0; b)$ để $f'(c) = 0$.

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t9-311-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) trong Bài T9/311">
  <figcaption>Bảng biến thiên của $f(x)$ trên $\left[0; \dfrac{\pi}{2}\right]$.</figcaption>
</figure>

Suy ra $f(x) \le 0, \ \forall x \in \left[0; \dfrac{\pi}{2}\right]$. Dấu đẳng thức xảy ra khi và chỉ khi $x = 0$ hoặc $x = \dfrac{\pi}{2}$. Từ đó ta có điều phải chứng minh.

**Nhận xét.** Cách giải trên là cách giải phổ biến của rất nhiều bạn *(biểu dương đông đảo các bạn có lời giải tốt trên cả nước)*. — **NGUYỄN VĂN MẬU**

## Bài T10/311

**Đề bài.** Chứng minh rằng với mỗi tam giác $ABC$ luôn có:
$$\sqrt{3} \le \frac{\cos(A/2)}{1 + \sin(A/2)} + \frac{\cos(B/2)}{1 + \sin(B/2)} + \frac{\cos(C/2)}{1 + \sin(C/2)} < 2.$$

**Lời giải.** Đặt
$$\begin{aligned}
T &= \frac{\cos(A/2)}{1 + \sin(A/2)} + \frac{\cos(B/2)}{1 + \sin(B/2)} + \frac{\cos(C/2)}{1 + \sin(C/2)} \\
&= \tan\left(\frac{\pi - A}{4}\right) + \tan\left(\frac{\pi - B}{4}\right) + \tan\left(\frac{\pi - C}{4}\right) \\
&= \tan\left(\frac{B + C}{4}\right) + \tan\left(\frac{A + C}{4}\right) + \tan\left(\frac{A + B}{4}\right) = \tan\frac{\alpha}{2} + \tan\frac{\beta}{2} + \tan\frac{\gamma}{2}.
\end{aligned}$$
Ở đây $\alpha = \dfrac{B + C}{2}$; $\beta = \dfrac{A + C}{2}$; $\gamma = \dfrac{A + B}{2}$. Chú ý $\alpha, \beta, \gamma \in \left(0, \dfrac{\pi}{2}\right)$ và $\alpha + \beta + \gamma = \pi$, hay $\alpha, \beta, \gamma$ là ba góc nhọn của một tam giác nào đó. BĐT cần CM là $\sqrt{3} \le T < 2$.

*i) Chứng minh $T \ge \sqrt{3}$.* Ta có
$$T^2 = \left(\tan\frac{\alpha}{2} + \tan\frac{\beta}{2} + \tan\frac{\gamma}{2}\right)^2 \ge 3\left(\tan\frac{\alpha}{2}\tan\frac{\beta}{2} + \tan\frac{\beta}{2}\tan\frac{\gamma}{2} + \tan\frac{\gamma}{2}\tan\frac{\alpha}{2}\right) = 3 \Rightarrow T \ge \sqrt{3}.$$
Dấu đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều.

*ii) Chứng minh $T < 2$.* Vì $\alpha, \beta, \gamma \in \left(0, \dfrac{\pi}{2}\right)$ nên $0 < \tan\dfrac{\alpha}{2}, \tan\dfrac{\beta}{2}, \tan\dfrac{\gamma}{2} < 1$. Do đó:
$$\left(1 - \tan\frac{\alpha}{2}\right)\left(1 - \tan\frac{\beta}{2}\right)\left(1 - \tan\frac{\gamma}{2}\right) > 0$$
$$\Leftrightarrow \tan\frac{\alpha}{2} + \tan\frac{\beta}{2} + \tan\frac{\gamma}{2} < 1 + \left(\tan\frac{\alpha}{2}\tan\frac{\beta}{2} + \tan\frac{\beta}{2}\tan\frac{\gamma}{2} + \tan\frac{\gamma}{2}\tan\frac{\alpha}{2}\right) - \tan\frac{\alpha}{2}\tan\frac{\beta}{2}\tan\frac{\gamma}{2}$$
$$\Leftrightarrow T < 2 - \tan\frac{\alpha}{2}\tan\frac{\beta}{2}\tan\frac{\gamma}{2} \Rightarrow T < 2.$$
Tóm lại $\sqrt{3} \le T < 2$ (đpcm).

**Nhận xét.** 1) Để chứng minh $T < 2$ còn có thể: (*) xét hàm số $f(x) = \dfrac{\cos x}{1 + \sin x} + \dfrac{2x}{\pi}$ trên $\left(0, \dfrac{\pi}{2}\right)$ và chứng minh $f(x) < 1$; hoặc (**) áp dụng BĐT Pêtrovica cho hàm lồi $g(x) = \dfrac{\cos x}{1 + \sin x}$ trên $\left[0, \dfrac{\pi}{2}\right]$. 2) *(Biểu dương các bạn có lời giải tốt trên cả nước.)* — **HỒ QUANG VINH**

## Bài T11/311

**Đề bài.** Tứ giác lồi $ABCD$ có hai đường chéo $AC$ và $BD$ vuông góc với nhau. Hai đường thẳng $BC$ và $AD$ cắt nhau tại $I$. Hai đường thẳng $AB$ và $CD$ cắt nhau tại $J$. Chứng minh rằng $AB \cdot CD = AD \cdot BC$ khi và chỉ khi $IJ$ cùng với một đường chéo của $ABCD$ là hai cạnh đối của một tứ giác nội tiếp.

**Lời giải.** Với bốn điểm $A, B, C, D$ đôi một khác nhau, ta có: $AC \perp BD \Leftrightarrow AB^2 + CD^2 = AD^2 + BC^2$ (chứng minh dành cho bạn đọc).

*Thuận:* $AB \cdot CD = AD \cdot BC$ và $AC \perp BD$
$$\Rightarrow AB^2 + CD^2 + 2AB \cdot CD = AD^2 + BC^2 + 2AD \cdot BC \Rightarrow (AB + CD)^2 = (AD + BC)^2 \Rightarrow AB + CD = AD + BC.$$
Kết hợp với $AB \cdot CD = AD \cdot BC$ nên
$$\begin{cases} AB = AD \\ CB = CD \end{cases} \quad \text{hoặc} \quad \begin{cases} DA = DC \\ BA = BC \end{cases}$$
$\Rightarrow AC$ là trung trực của $BD$ (h. 1, h. 2) hoặc $BD$ là trung trực của $AC$ (h. 3, h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t11-311-bon-hinh.svg' | relative_url }}" alt="Bốn trường hợp hình vẽ Bài T11/311">
  <figcaption>Bốn trường hợp đối xứng của tứ giác $ABCD$ có $AC \perp BD$ và $AB \cdot CD = AD \cdot BC$.</figcaption>
</figure>

$\Rightarrow \widehat{ABC} = \widehat{ADC}$ hoặc $\widehat{BAD} = \widehat{BCD} \Rightarrow \widehat{BID} = \widehat{BJD} \Rightarrow IJ$ và một đường chéo của tứ giác $ABCD$ là hai cạnh đối của một tứ giác nội tiếp.

Chú ý rằng hệ thức $\widehat{BID} = \widehat{BJD} = \alpha$ xảy ra khi $I, J$ cùng thuộc một cung tròn chứa góc $\alpha$ (lúc đó tứ giác $BDJI$ nội tiếp (h. 1) hoặc tứ giác $BDIJ$ nội tiếp (h. 2)) hoặc $I, J$ thuộc hai cung tròn chứa góc $\alpha$ mà đối xứng nhau qua $BD$ (lúc đó tứ giác $ACIJ$ nội tiếp (h. 3) hoặc tứ giác $ACJI$ nội tiếp (h. 4)).

*Đảo:* Giả sử $AC \perp BD$ và $BDIJ$ là tứ giác nội tiếp (h. 2) thì $\widehat{BID} = \widehat{BJD} \Rightarrow \widehat{ABC} = \widehat{ADC} \ (1)$. Trên $BD$ lấy điểm $B'$ đối xứng với $B$ qua trục $AC$ thì $\widehat{AB'C} = \widehat{ABC} \ (2)$. Từ $(1)$ và $(2)$ suy ra $B'$ trùng với $D$. Vậy $BC = CD$ và $AB = AD$ nên $AB \cdot CD = AD \cdot BC$. Chứng minh tương tự khi $BDJI, ACIJ, ACJI$ là tứ giác nội tiếp.

**Nhận xét.** 1) Đề toán trước đây đúng với điều kiện cần (khi $BDIJ$ nội tiếp) nhưng không phải là điều kiện đủ; đề bài chưa chuẩn xác nên đã được sửa lại. Tòa soạn xin lỗi tác giả và bạn đọc về điều này. 2) Ngoài cách giải trên, ta còn có thể giải nó nhờ khái niệm tích vô hướng của hai véctơ. 3) *(Biểu dương các bạn có lời giải đúng và nhận xét sửa đề ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Dương, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị, Đà Nẵng, Quảng Nam, Bình Định, TP. HCM, Cần Thơ.)* — **NGUYỄN MINH HÀ**

## Bài T12/311

**Đề bài.** Tứ diện $ABCD$ có các đường cao đồng quy tại điểm $H$ nằm bên trong tứ diện. Gọi $M, N, P$ lần lượt là trung điểm của $BC, CD, DB$. Gọi $R$ và $R_1$ lần lượt là bán kính mặt cầu ngoại tiếp tứ diện $ABCD$ và $HMNP$. Chứng minh rằng: $R = 2R_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t12-311-tu-dien-truc-tam.svg' | relative_url }}" alt="Hình vẽ tứ diện trực tâm ABCD trong Bài T12/311">
  <figcaption>Tứ diện trực tâm $ABCD$ với trực tâm $H$, trọng tâm $G$, tâm mặt cầu ngoại tiếp $O$.</figcaption>
</figure>

**Lời giải.** *(Vũ Hữu Phương, 12CT, THPT chuyên Hoàng Văn Thụ, Hòa Bình)*

Gọi $G, O$ theo thứ tự là trọng tâm và tâm mặt cầu $\mathscr{C}(ABCD)$ ngoại tiếp tứ diện $ABCD$.

a) Giả sử $O_1, G', A_1$ lần lượt là hình chiếu (vuông góc) của $O, G, H$ trên $\operatorname{mp}(BCD)$; thế thì $A_1, G_1$ và $O_1$ tương ứng là trực tâm, trọng tâm và tâm đường tròn ngoại tiếp tam giác $BCD$ và chúng thẳng hàng (trên đường thẳng Ơ-le của $\triangle BCD$). Từ tính chất của trọng tâm của tứ diện ($\overrightarrow{AG} = \dfrac{3}{4}\overrightarrow{AG_1}$), trực tâm tam giác ($\overrightarrow{O_1 A_1} = 3\overrightarrow{O_1 G_1}$) và định lí Ta-let ta được:
$$\frac{\overline{GH}}{\overline{OH}} = \frac{\overline{G'A_1}}{\overline{O_1 A_1}} = \frac{2\overline{G'A_1}}{3\overline{G_1 A_1}} = \frac{2}{3}\frac{\overline{GA}}{\overline{G_1 A}} = \frac{1}{2} \Rightarrow \overrightarrow{GH} = \frac{1}{2}\overrightarrow{OH} \Rightarrow H = \text{Đ}_G(O)$$
với $\overrightarrow{OH} = 2\overrightarrow{OG} \ (1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/t12-311-thiet-dien-ta-let.svg' | relative_url }}" alt="Thiết diện áp dụng định lí Ta-let trong Bài T12/311">
  <figcaption>Thiết diện qua $A, O_1, A_1$ chứng minh $\overrightarrow{OH} = 2\overrightarrow{OG}$.</figcaption>
</figure>

b) Từ $(1)$ suy ra: Nếu gọi $M', N'$ và $P'$ lần lượt là trung điểm của $AD, AB$ và $AC$ thì tứ diện $OM'N'P'$ là ảnh của tứ diện $HMNP$ qua phép đối xứng tâm $\text{Đ}_G$:
$$\text{Đ}_G: [HMNP] \to [OM'N'P'] \Rightarrow \text{Đ}_G: \mathscr{C}_1(HMNP) \to \mathscr{C}'_1(OM'N'P') \qquad (2)$$
trong đó $\mathscr{C}_1, \mathscr{C}'_1(\dots)$ kí hiệu mặt cầu ngoại tiếp.

Gọi $O'$ là trung điểm của đoạn $OA$, thế thì $AO' = O'O = \dfrac{1}{2}OA = \dfrac{R}{2}$. Phép vị tự $V_A^{1/2}$ biến tứ diện $ADBC$ thành tứ diện $AM'N'P'$ và biến $O$ thành $O'$, và do đó biến mặt cầu $\mathscr{C}(ABCD)$ thành mặt cầu $\mathscr{C}'(AM'N'P')$ tâm $O'$ bán kính $R' = R/2$. Ta được $OO' = O'M' = O'N' = O'P' = R/2$ và do đó tứ diện $OM'N'P'$ cũng nội tiếp mặt cầu $\mathscr{C}'(AM'N'P')$. Vậy là:
$$V_A^{1/2}(\mathscr{C}(ADBC)) = \mathscr{C}'(AM'N'P') = \mathscr{C}'_1(OM'N'P'),$$
mà $\mathscr{C}'_1(OM'N'P')$ và $\mathscr{C}_1(HMNP)$ có cùng bán kính $R_1$ theo $(2)$ nên ta có $R = 2R_1$.

**Nhận xét.** 1) Bài này có hai nhóm lời giải: a) Dùng tính chất tứ diện trực tâm $H = \text{Đ}_G(O)$ (như lời giải trên, hoặc phương pháp véctơ, hình hộp ngoại tiếp, định lí Mênêlauyt — bạn Dương Đỗ Nhuận, 10A2 ĐHKHTN–ĐHQG Hà Nội); b) Dùng phép đồng dạng nghịch $f$ là tích của phép vị tự $V_A^2$ và phép đối xứng mặt $\text{Đ}_{(BCD)}$ qua $\operatorname{mp}(BCD)$ biến mặt cầu $(HMNP)$ thành mặt cầu $(O)$. 2) *(Biểu dương các bạn có lời giải tốt và khá gọn ở Hà Nội, Phú Thọ, Hải Dương, Hải Phòng, Quảng Bình, Quảng Trị, Thừa Thiên – Huế, Đà Nẵng, Đồng Nai, Cần Thơ, Vĩnh Long.)* — **NGUYỄN ĐĂNG PHÁT**

## Bài L1/311

**Đề bài.** Ba hình trụ giống hệt nhau được bố trí như hình vẽ. Khối lượng mỗi hình trụ là $M = 10\text{ kg}$. Bỏ qua ma sát ở mọi mặt tiếp xúc. Hai hình trụ $1$ và $2$ đặt trên sàn nằm ngang. Ban đầu giữ cho các hình trụ đứng yên và tiếp xúc nhau. Người ta buông tay và đồng thời tác dụng một lực $\vec{F}$ theo phương ngang vào hình trụ $1$. Hãy xác định độ lớn của $F$ để các hình trụ luôn tiếp xúc nhau. Lấy $g = 10\text{ m/s}^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/l1-311-ba-hinh-tru.svg' | relative_url }}" alt="Hình vẽ phân tích lực Bài L1/311">
  <figcaption>Phân tích các lực tác dụng lên ba hình trụ (trừ trọng lực).</figcaption>
</figure>

**Lời giải.** Các lực tác dụng lên các hình trụ (trừ trọng lực) được biểu diễn trên hình.

- Khi lực $\vec{F}$ có độ lớn nhỏ hơn một giá trị giới hạn $F_{\min}$ thì giữa hình trụ $1$ và $2$ sẽ mất tiếp xúc, hay $N_c = 0$. Áp dụng định luật II Niutơn cho hình trụ $2$, xét theo phương ngang ta có:
  $$Ma_{\min} = N_b \sin 30^\circ = \frac{N_b}{2}. \qquad (1)$$
  Áp dụng định luật II Niutơn cho hình trụ $1$ (và $3$), xét theo phương ngang và phương thẳng đứng, ta lần lượt có:
  $$Ma_{\min} = F - N_a \sin 30^\circ \quad (2); \qquad Mg = N_b \cos 30^\circ + N_a \cos 30^\circ \quad (3).$$
  Ngoài ra, ta còn có (xét cả hệ): $3Ma_{\min} = F \ (4)$.
  Từ $(1), (2), (3)$ và $(4)$ tìm được:
  $$F = 3Ma_{\min} = F_{\min} = \frac{Mg}{\sqrt{3}} = \frac{100\sqrt{3}}{3}\text{ (N)}.$$
- Khi độ lớn của $\vec{F}$ lớn hơn giá trị giới hạn $F_{\max}$ thì giữa hai hình trụ $2$ và $3$ sẽ mất tiếp xúc, hay $N_b = 0$. Áp dụng định luật II Niutơn cho hình trụ $3$, xét theo phương ngang và phương thẳng đứng ta lần lượt có:
  $$Ma_{\max} = N_a \sin 30^\circ \quad (5), \qquad Mg = N_a \cos 30^\circ \quad (6).$$
  Từ đó tìm được $a_{\max} = \dfrac{g}{\sqrt{3}} \Rightarrow F_{\max} = 3Ma_{\max} = 100\sqrt{3}\text{ (N)}$.

Vậy độ lớn của $\vec{F}$ phải thỏa mãn điều kiện:
$$\frac{100\sqrt{3}}{3} < F < 100\sqrt{3}\text{ (N)} \quad \text{hay} \quad 57{,}7\text{ N} < F < 173{,}3\text{ N}.$$

*(Biểu dương các bạn có lời giải và đáp số đúng ở Bình Định, Đắc Lắc, Hà Tây, Thanh Hóa, Nghệ An, Vĩnh Phúc.)* — **MAI ANH**

## Bài L2/311

**Đề bài.** Một mạch điện $AD$ gồm một cuộn cảm $L$ có điện trở thuần $r$ và một tụ điện $C$ (hình vẽ). Đặt vào $A$ và $D$ một hiệu điện thế xoay chiều ổn định: $u = U\sqrt{2}\sin 100\pi t$, thì thấy $u_{AB} = u_{BD} = U$ và số chỉ của ampe kế là $I$.

a) Hãy xác định $L$ và $r$, cho biết $C = (100/\pi)\,\mu\text{F}$.
b) Cho đoạn mạch $ABD$ vào một hộp kín với các đầu $A, B, D$ chìa ra ngoài nhưng quên không đánh dấu đầu nào là $A$, là $B$, là $D$ nên phải đánh dấu lại một cách bất kì là $1, 2$ và $3$. Đấu nguồn xoay chiều nói trên với hai đầu $2$ và $3$ qua một tụ điện $C_1 \ (C_1 > C)$, thì thấy ampe kế $a$ chỉ giá trị $I_1 \ (I_1 > I)$. Cặp đầu $(2, 3)$ ứng với cặp đầu nào trong số các cặp $(A, B), (A, D), (B, D)$?
c) Đấu nguồn xoay chiều nói trên với hai đầu $1, 2$ qua một tụ điện $C_1$ nói trên thì ampe kế $a$ chỉ giá trị $I_2$, sau đó đấu nguồn xoay chiều với hai đầu $1, 3$ qua tụ điện $C_1$ thì ampe kế $a$ chỉ giá trị $I_3$ và thấy $I_3 > I_2$. Hỏi mỗi đầu $1, 2, 3$ ứng với đầu nào trong số các đầu $A, B, D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/l2-311-mach-dien-ad.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều và hộp kín Bài L2/311">
  <figcaption>Mạch điện xoay chiều $AD$ và hộp kín với ba đầu nối $1, 2, 3$.</figcaption>
</figure>

**Lời giải.**

a) Theo đề bài, ta có:
$$Z_{AB} = Z_{BD} \Rightarrow r^2 + (Z_L - Z_C)^2 = r^2 + Z_L^2 = Z_C^2$$
với $Z_C = 100\,\Omega$. Từ đó, tìm được: $L = \dfrac{1}{2\pi}\text{ (H)}$ và $r = 50\sqrt{3}\text{ (}\Omega\text{)}$.

b) Kí hiệu $Z_{23}, Z_{12}, Z_{13}$ là tổng trở của đoạn mạch tạo ra khi lần lượt đấu nguồn xoay chiều với hai đầu $(2, 3)$, $(1, 2)$ và $(1, 3)$ qua $C_1$. Ta có:
$$I_1 > I \Rightarrow Z_{23} < Z_{AD} = 100\text{ (}\Omega\text{)}. \qquad (1)$$
- Nếu $(2, 3)$ ứng với $(A, D)$ thì $Z_{23} = \sqrt{r^2 + (Z_L - Z_C - Z_{C_1})^2} = \sqrt{10^4 + 100Z_{C_1} + Z_{C_1}^2} > 100\,\Omega$, không thỏa mãn $(1)$: loại.
- Nếu $(2, 3)$ ứng với $(B, D)$ thì $Z_{23} = Z_C + Z_{C_1} > 100\,\Omega$: loại.

Vậy $(2, 3)$ ứng với $(A, B)$, và do đó $(1)$ ứng với $D$.

c) Theo đề bài $I_3 > I_2 \Rightarrow Z_{13} < Z_{12} \ (2)$.

Nếu $(1, 2)$ ứng với $(D, A)$ và $(1, 3)$ ứng với $(D, B)$ thì $Z_{13} = Z_C + Z_{C_1} = 100 + Z_{C_1}$; $Z_{12} = \sqrt{r^2 + (Z_L - Z_C - Z_{C_1})^2} = \sqrt{(100 + Z_{C_1})^2 - 100Z_{C_1}} < Z_{13}$: không thỏa mãn $(2)$, loại.

Vậy phải có $(1, 2)$ ứng với $(D, B)$ và $(1, 3)$ ứng với $(D, A)$. Nghĩa là đầu $(2)$ ứng với $B$, và đầu $(3)$ ứng với $A$.

*(Biểu dương các bạn có lời giải gọn và đúng ở Bắc Giang, Hải Dương, Nghệ An, Quảng Ngãi, Ninh Bình, Thái Nguyên, Vĩnh Phúc, Quảng Nam, Cần Thơ, Phú Thọ, Bình Định, Bắc Ninh.)* — **MAI ANH**
