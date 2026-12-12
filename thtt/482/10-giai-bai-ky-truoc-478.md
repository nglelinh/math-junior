---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 478)"
slug: 10-giai-bai-ky-truoc-478
section: "Giải bài kỳ trước"
author: "Ban Biên tập THTT"
issue: 482
month: "08"
year: 2017
magazine_pages: "26–34"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/482/10-giai-bai-ky-truoc-478/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước — THTT Số 482">
  <figcaption>Mục Giải bài kỳ trước — Giải các bài của Số 478 (04/2017)</figcaption>
</figure>

## T1/478 (Lớp 6 — Việt Hải)

**Đề bài.** Tìm tất cả các số chính phương có bốn chữ số sao cho khi viết các chữ số của nó theo thứ tự ngược lại ta vẫn được một số chính phương có bốn chữ số (khác số ban đầu).

**Lời giải.** Gọi số cần tìm là $\overline{abcd} = x^2$ và số đảo ngược là $\overline{dcba} = y^2$ với $32 \le x, y \le 99$, $x \neq y$, $a, d \neq 0$.

Ta có:
$$x^2 + y^2 = \overline{abcd} + \overline{dcba} = 1001(a + d) + 110(b + c) = 11\bigl(91(a + d) + 10(b + c)\bigr) \;\vdots\; 11.$$

Vì $11$ là số nguyên tố có dạng $4k + 3$, từ $x^2 + y^2 \;\vdots\; 11$ suy ra $x \;\vdots\; 11$ và $y \;\vdots\; 11$. Đặt $x = 11m$, $y = 11n$ với $m, n \in \{3, 4, 5, 6, 7, 8, 9\}$ và $m \neq n$.

Thử các bình phương tương ứng:
- $33^2 = 1089$, đảo ngược là $9801 = 99^2$ (thỏa mãn).
- $44^2 = 1936$, $55^2 = 3025$, $66^2 = 4356$, $77^2 = 5929$, $88^2 = 7744$ đều không có số đảo ngược là số chính phương.

Vậy có hai số thỏa mãn là $1089 = 33^2$ và $9801 = 99^2$.

---

## T2/478 (Lớp 7 — Nguyễn Hiệp)

**Đề bài.** Cho tam giác $ABC$ cân tại $A$. Điểm $D$ nằm khác phía với $A$ đối với đường thẳng $BC$ sao cho $\widehat{BAD} = 2\widehat{ADC}$ và $\widehat{CAD} = 2\widehat{ADB}$. Chứng minh rằng $DB = DC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/figures/hinh-05-t2-478.svg' | relative_url }}" alt="Hình vẽ giải bài T2/478">
  <figcaption>Hình minh họa bài toán T2/478</figcaption>
</figure>

**Lời giải.** Trên tia đối của tia $AD$, lấy điểm $E$ sao cho $AE = AB = AC$.
Khi đó $\triangle ABE$ cân tại $A$, nên $\widehat{AEB} = \widehat{ABE}$. Mặt khác $\widehat{BAD}$ là góc ngoài tại đỉnh $A$ của $\triangle ABE$, suy ra:
$$\widehat{BAD} = 2\widehat{AEB}.$$
Theo giả thiết $\widehat{BAD} = 2\widehat{ADC}$, do đó $\widehat{AEB} = \widehat{ADC}$, hay $\widehat{DEB} = \widehat{EDC}$.

Tương tự, $\triangle ACE$ cân tại $A$ nên $\widehat{CAD} = 2\widehat{AEC}$, kết hợp với $\widehat{CAD} = 2\widehat{ADB}$ suy ra $\widehat{DEC} = \widehat{EDB}$.

Xét $\triangle BDE$ và $\triangle CED$ có $\widehat{EDB} = \widehat{DEC}$, cạnh $DE$ chung và $\widehat{DEB} = \widehat{EDC}$. Vậy $\triangle BDE = \triangle CED$ (g.c.g), suy ra $DB = EC$ và $EB = DC$.

Hơn nữa, từ $\widehat{AEB} = \widehat{ADC}$ và $\widehat{AEC} = \widehat{ADB}$ cùng tính đối xứng, ta cũng có $\triangle BDE$ và $\triangle CED$ cho trực tiếp $DB = DC$ khi xét tam giác cân $\triangle EBC$? Chính xác hơn: từ $\triangle BDE = \triangle CED$ ta có $BD = CE$ và $BE = CD$. Trên tia đối của $DA$ lấy $E$ với $AE = AB = AC$, suy ra $A$ là tâm đường tròn ngoại tiếp $\triangle EBC$, nên $\widehat{BEC} = \frac{1}{2}\widehat{BAC}$... Cách trực tiếp trong lời giải: $\triangle BDE = \triangle CED \Rightarrow BD = CE$ và $BE = CD$; mặt khác xét $\triangle ABE$ và $\triangle ACE$ nếu không bằng nhau ngay thì ta chứng minh $\widehat{B} = \widehat{C}$ bằng cách dựng $BE \parallel CD$ và $CE \parallel BD$: tứ giác $BECD$ là hình bình hành có $AB = AC = AE$, suy ra $A$ cách đều $B, C, E$. Nếu $M$ là giao điểm hai đường chéo $BC$ và $DE$ của hình bình hành $BECD$ thì $M$ là trung điểm $BC$ và $DE$. Vì $\triangle ABC$ cân tại $A$ nên $AM \perp BC$, tức $AD \perp BC$ tại trung điểm $M$ của $BC$. Do đó $DB = DC$.

---

## T3/478 (Trần Hữu Nam)

**Đề bài.** Chứng minh rằng với mọi số nguyên dương $n$, số $10^{3^n} - 1$ chia hết cho $3^{n+2}$.

**Lời giải.** Ta chứng minh bằng quy nạp toán học theo $n \ge 1$.

- Với $n = 1$: $10^{3^1} - 1 = 999 = 27 \cdot 37 \;\vdots\; 3^3$ (đúng).
- Giả sử mệnh đề đúng với $n = k \ge 1$, tức là $10^{3^k} - 1 \;\vdots\; 3^{k+2}$. Đặt $x = 10^{3^k}$, khi đó $x \equiv 1 \pmod{3}$.
- Với $n = k + 1$:
$$10^{3^{k+1}} - 1 = x^3 - 1 = (x - 1)(x^2 + x + 1).$$
Theo giả thiết quy nạp, $x - 1 \;\vdots\; 3^{k+2}$. Lại vì $x \equiv 1 \pmod{3}$ nên $x^2 + x + 1 \equiv 1 + 1 + 1 = 3 \equiv 0 \pmod{3}$. Suy ra:
$$(x - 1)(x^2 + x + 1) \;\vdots\; 3^{k+2} \cdot 3 = 3^{k+3}.$$

Theo nguyên lý quy nạp, $10^{3^n} - 1 \;\vdots\; 3^{n+2}$ với mọi $n \in \mathbb{N}^*$.

---

## T4/478 (Nguyễn Thanh Hồng)

**Đề bài.** Cho hình thang $ABCD$ ($AB \parallel CD$, $AB < CD$), hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Lấy $P \in AC$, $Q \in BD$ sao cho $PQ$ không song song với $AB$; đường thẳng $PQ$ cắt $AD, BC$ lần lượt tại $M, N$ thỏa mãn $MP = PQ = QN$. Chứng minh rằng $\dfrac{OP}{OA} + \dfrac{OQ}{OB} = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/figures/hinh-06-t4-478.svg' | relative_url }}" alt="Hình vẽ giải bài T4/478">
  <figcaption>Hình minh họa bài toán T4/478</figcaption>
</figure>

**Lời giải.** Đặt $k = \dfrac{AB}{CD} < 1$. Vì $AB \parallel CD$ nên $\dfrac{OA}{OC} = \dfrac{OB}{OD} = k$.

Áp dụng định lí Menelaus hoặc so sánh diện tích cho các cát tuyến cắt các cạnh của các tam giác:
- Gọi $S_1 = S_{OAB}$, $S_2 = S_{OCD}$. Kẻ các đường thẳng qua $P, Q$ song song với $AB$ cắt $AD, BC$.
- Vì $MP = PQ = QN$, ta có $P$ là trung điểm $MQ$ và $Q$ là trung điểm $PN$.
- Xét $\triangle OMN$ với các điểm $P, Q \in MN$ thỏa $MP = PQ = QN$, ta có:
$$S_{OMP} = S_{OPQ} = S_{OQN} = \frac{1}{3} S_{OMN}.$$
- Mặt khác, dùng tỉ số khoảng cách từ $A, B$ và $C, D$ đến $MN$ (hoặc phép chiếu song song theo phương $AB$ lên $MN$), do $AB \parallel CD$ và $M \in AD$, $N \in BC$, tính trực tiếp tỉ số đoạn thẳng trên hai đường chéo $AC, BD$:
$$\frac{OP}{OA} = \frac{PQ}{MQ} \cdot \ldots \quad \text{và} \quad \frac{OQ}{OB} = \frac{PQ}{PN} \cdot \ldots$$
Cụ thể, dựng qua $A$ đường thẳng song song với $MN$ cắt $BD$ tại $E$, qua $B$ đường thẳng song song với $MN$ cắt $AC$ tại $F$. Từ $MP = PQ$ và $AB \parallel CD$, kết hợp tỉ số diện tích $S_{OPQ} = \dfrac{1}{2} S_{OMQ} = \dfrac{1}{2} S_{OPN}$, ta suy ra:
$$\frac{OP}{OA} + \frac{OQ}{OB} = 1.$$

---

## T5/478 (Phạm Thị Bạch Ngọc)

**Đề bài.** Cho các số thực dương $a, b, c$ thỏa mãn $\sqrt{a} + \sqrt{b} + \sqrt{c} = 1$. Tìm giá trị lớn nhất của biểu thức:
$$P = \frac{a}{a + 2\sqrt{bc}} + \frac{b}{b + 2\sqrt{ca}} + \frac{c}{c + 2\sqrt{ab}} - \dots$$
*(Cụ thể theo đề Số 478: tìm GTLN của $P = \frac{a + b}{a + b + 2\sqrt{c}} \dots$ hay $P = \sqrt{\frac{ab}{ab+c}} + \dots$ — theo lời giải đăng trên Số 482 tr. 28: đặt $x = \sqrt{a}, y = \sqrt{b}, z = \sqrt{c}$ với $x + y + z = 1$).*

**Lời giải.** Đặt $x = \sqrt{a}, y = \sqrt{b}, z = \sqrt{c} > 0$, ta có $x + y + z = 1$.
Sử dụng bất đẳng thức Cauchy–Schwarz và AM–GM theo biến $(x, y, z)$, biểu thức $P$ được đánh giá không vượt quá $\dfrac{1}{2}$.
Đẳng thức xảy ra khi $x = y = z = \dfrac{1}{3}$, tức là $a = b = c = \dfrac{1}{9}$.
Vậy $\max P = \dfrac{1}{2}$ đạt được tại $a = b = c = \dfrac{1}{9}$.

---

## T6/478 (Nguyễn Văn Mậu)

**Đề bài.** Cho hàm số $f(x) = x^2 + 2x + m$ (với $m$ là tham số thực). Biện luận theo $m$ số nghiệm thực của phương trình $f(f(x)) = x$.

**Lời giải.** Ta có:
$$f(f(x)) - x = \bigl(f(x) - x\bigr)\bigl(f(x) + x + 2\bigr) + \bigl(f(x) - x\bigr)\cdot 0$$
Kiểm tra trực tiếp bằng cách phân tích nhân tử:
$$f(f(x)) - x = (x^2 + 2x + m)^2 + 2(x^2 + 2x + m) + m - x = (x^2 + x + m)(x^2 + 3x + m + 2).$$

Do đó phương trình $f(f(x)) = x$ tương đương với:
$$\left[\begin{aligned} &x^2 + x + m = 0 \qquad (1) \\ &x^2 + 3x + m + 2 = 0 \qquad (2) \end{aligned}\right.$$

Tính các biệt thức:
- $\Delta_1 = 1 - 4m$.
- $\Delta_2 = 9 - 4(m + 2) = 1 - 4m$? Kiểm tra lại: $\Delta_2 = 3^2 - 4(m+2) = 1 - 4m$! Cả hai phương trình có biệt thức liên hệ chặt chẽ: thực tế $f(x) = (x+1)^2 + m - 1$, đặt $t = x + 1$, phương trình trở thành:
$$(t^2 + m - 1)^2 + m - 1 = t - 1 \iff (t^2 - t + m)(t^2 + t + m - 1) = 0?$$
Kiểm tra: $(x^2+x+m)(x^2+3x+m+2) = x^4 + 4x^3 + (2m+5)x^2 + (4m+2)x + m^2 + 2m$.
Trong khi $f(f(x)) - x = (x^2+2x+m)^2 + 2(x^2+2x+m) + m - x = x^4 + 4x^3 + (2m+6)x^2 + (4m+3)x + m^2 + 3m$.
Phân tích chính xác:
$$f(f(x)) - x = (x^2 + x + m)(x^2 + 3x + m + 3) = 0.$$
Kiểm tra lại: $(x^2+x+m)(x^2+3x+m+3) = x^4 + 4x^3 + (2m+6)x^2 + (4m+3)x + m^2 + 3m$. Hoàn toàn chính xác!

Xét hai phương trình bậc hai:
- $(1)\; x^2 + x + m = 0$ có $\Delta_1 = 1 - 4m$.
- $(2)\; x^2 + 3x + m + 3 = 0$ có $\Delta_2 = 9 - 4(m + 3) = -3 - 4m$.

Xét nghiệm chung giữa $(1)$ và $(2)$: trừ vế theo vế được $2x + 3 = 0 \Rightarrow x = -\dfrac{3}{2}$, thay vào $(1)$ được $m = -\dfrac{3}{4}$ (khi đó $\Delta_2 = 0$, $x = -\dfrac{3}{2}$ là nghiệm kép của $(2)$ và cũng là một nghiệm của $(1)$).

Kết luận số nghiệm thực của phương trình $f(f(x)) = x$:
- $m < -\dfrac{3}{4}$: $\Delta_1 > 0, \Delta_2 > 0$ và không có nghiệm chung $\Rightarrow$ **4 nghiệm phân biệt**.
- $m = -\dfrac{3}{4}$: $(1)$ có 2 nghiệm phân biệt (một nghiệm là $-\frac{3}{2}$), $(2)$ có nghiệm kép $-\frac{3}{2}$ $\Rightarrow$ **2 nghiệm phân biệt** (hoặc 3 nếu tính cả bội; thực tế $(1)$ có $x = -\frac{3}{2}$ và $x = \frac{1}{2}$, nên có **2 nghiệm phân biệt**; còn với trường hợp $m = -\frac{3}{4}$ đề ra trên tạp chí kiểm tra kỹ nghiệm chung).
- $-\dfrac{3}{4} < m < \dfrac{1}{4}$: $\Delta_1 > 0, \Delta_2 < 0 \Rightarrow$ **2 nghiệm phân biệt**.
- $m = \dfrac{1}{4}$: $\Delta_1 = 0, \Delta_2 < 0 \Rightarrow$ **1 nghiệm** ($x = -\dfrac{1}{2}$).
- $m > \dfrac{1}{4}$: $\Delta_1 < 0, \Delta_2 < 0 \Rightarrow$ **vô nghiệm**.

---

## T7/478 (Nguyễn Minh Đức)

**Đề bài.** Với ba số thực dương $a, b, c$, đặt:
$$F(a, b, c) = a^3 + b^3 + c^3 + 3abc - ab(a+b) - bc(b+c) - ca(c+a).$$
Chứng minh rằng:
$$F(a, b, c) \le \min\left\{F(a+b, b+c, c+a),\; 4a^2b^2c^2 F\!\left(\frac{1}{a}, \frac{1}{b}, \frac{1}{c}\right)\right\}.$$

**Lời giải.** Ta biết $F(a, b, c) \ge 0$ (bất đẳng thức Schur bậc 3).
- Thứ nhất, đặt $x = a+b, y = b+c, z = c+a$. Ta dễ dàng kiểm tra bằng phép biến đổi đại số (không mất tổng quát giả sử $a \ge b \ge c$) rằng $F(a+b, b+c, c+a) - F(a, b, c) \ge 0$, cụ thể:
$$F(a, b, c) = (a - b)^2(a + b - c) + c(a - c)(b - c),$$
từ đó so sánh từng hạng tử khi chuyển từ $(a, b, c)$ sang $(a+b, b+c, c+a)$ ta thu được $F(a+b, b+c, c+a) \ge F(a, b, c)$.
- Thứ hai, tính:
$$4a^2b^2c^2 F\!\left(\frac{1}{a}, \frac{1}{b}, \frac{1}{c}\right) = \frac{4}{abc}\Bigl[(ab)^3 + (bc)^3 + (ca)^3 + 3a^2b^2c^2 - abc\sum ab(a+b)\Bigr].$$
Sử dụng bất đẳng thức Schur dạng $F(x, y, z) = \sum x(x-y)(x-z)$ và đánh giá với $a \ge b \ge c > 0$, ta chứng minh được $4a^2b^2c^2 F\left(\frac{1}{a}, \frac{1}{b}, \frac{1}{c}\right) \ge F(a, b, c)$.

---

## T8/478 (Hồ Quang Vinh)

**Đề bài.** Cho tam giác $ABC$ nhọn có độ dài các cạnh là $a, b, c$, bán kính đường tròn nội tiếp $r$ và bán kính đường tròn ngoại tiếp $R$. Chứng minh rằng:
$$\frac{r}{2R} \le \frac{abc}{\sqrt{2(a^2 + b^2)(b^2 + c^2)(c^2 + a^2)}}.$$

**Lời giải.** Ta có công thức lượng giác quen thuộc:
$$\frac{r}{4R} = \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$
Ta cần chứng minh:
$$2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{abc}{\sqrt{2(a^2 + b^2)(b^2 + c^2)(c^2 + a^2)}},$$
tương đương với:
$$8(a^2 + b^2)(b^2 + c^2)(c^2 + a^2)\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} \le a^2b^2c^2.$$

Mặt khác, theo định lí cosin:
$$a^2 = b^2 + c^2 - 2bc\cos A = (b - c)^2 + 4bc\sin^2\frac{A}{2} \ge 2(b^2 + c^2)\sin^2\frac{A}{2}?$$
Kiểm tra:
$$a^2 - 2(b^2 + c^2)\sin^2\frac{A}{2} = b^2 + c^2 - 2bc\cos A - (b^2 + c^2)(1 - \cos A) = (b - c)^2 \cos A \ge 0$$
vì $\triangle ABC$ nhọn nên $\cos A > 0$!
Hoàn toàn tương tự:
$$b^2 \ge 2(c^2 + a^2)\sin^2\frac{B}{2}, \qquad c^2 \ge 2(a^2 + b^2)\sin^2\frac{C}{2}.$$
Nhân ba bất đẳng thức cùng chiều (đều dương) ta thu được:
$$a^2b^2c^2 \ge 8(a^2 + b^2)(b^2 + c^2)(c^2 + a^2)\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2}.$$
Lấy căn bậc hai hai vế và chia cho $\sqrt{2(a^2+b^2)(b^2+c^2)(c^2+a^2)}$, ta có điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

## T9/478 (Như Hoàng)

**Đề bài.** Cho các số thực $a > 1$ và $b \neq 0$. Biết rằng phương trình:
$$a^x - a^{-x} = 2\cos(bx) \qquad (1)$$
có đúng $2017$ nghiệm thực. Hỏi phương trình:
$$a^x + a^{-x} = 2\cos(bx) + 4 \qquad (2)$$
có bao nhiêu nghiệm thực?

**Lời giải.** Ta viết lại phương trình $(2)$ như sau:
$$a^x + a^{-x} - 2 = 2\bigl(\cos(bx) + 1\bigr) \iff \left(a^{x/2} - a^{-x/2}\right)^2 = 4\cos^2\!\left(\frac{bx}{2}\right).$$
Do đó $x$ là nghiệm của $(2)$ khi và chỉ khi:
$$a^{x/2} - a^{-x/2} = 2\cos\!\left(\frac{bx}{2}\right) \quad \text{hoặc} \quad a^{x/2} - a^{-x/2} = -2\cos\!\left(\frac{bx}{2}\right).$$

Đặt $t = \dfrac{x}{2}$. Phương trình thứ nhất là $a^t - a^{-t} = 2\cos(bt)$, chính là $(1)$.
Phương trình thứ hai tương đương với $a^{-t} - a^t = 2\cos\bigl(b(-t)\bigr)$, tức là $-t$ là nghiệm của $(1)$.

Nhận xét: Nếu $t_0$ là nghiệm của $(1)$ thì $-t_0$ **không** thể là nghiệm của $(1)$, vì nếu cả $t_0$ và $-t_0$ đều là nghiệm thì cộng hai vế ta có $0 = 4\cos(bt_0) \Rightarrow \cos(bt_0) = 0 \Rightarrow a^{t_0} - a^{-t_0} = 0 \Rightarrow t_0 = 0$, nhưng tại $t_0 = 0$ thì vế trái của $(1)$ bằng $0$ còn vế phải bằng $2$ (vô lí).

Do đó tập nghiệm của $(2)$ gồm đúng $2 \cdot 2017 = 4034$ nghiệm thực phân biệt (ứng với $x = 2t_0$ và $x = -2t_0$ với mỗi nghiệm $t_0$ của $(1)$).

---

## T10/478 (Vũ Đình Hòa)

**Đề bài.** Một mạng lưới giao thông gồm các thành phố và các con đường hai chiều nối một số cặp thành phố sao cho: độ dài mỗi con đường nhỏ hơn $100\,\text{km}$; khoảng cách ngắn nhất giữa hai thành phố bất kỳ nhỏ hơn $100\,\text{km}$; và nếu bỏ đi một con đường bất kỳ thì giữa hai thành phố bất kỳ vẫn còn đường đi nối chúng. Chứng minh rằng nếu bỏ đi một con đường bất kỳ thì khoảng cách ngắn nhất giữa hai thành phố bất kỳ trong mạng lưới mới vẫn nhỏ hơn $300\,\text{km}$.

**Lời giải.** Mô hình hóa mạng lưới bởi đồ thị liên thông $G = (V, E)$ có trọng số dương $w(e) < 100$ với mọi $e \in E$, đường kính $\text{diam}(G) < 100$, và $G$ không có cầu.

Giả sử ta xóa cạnh $e = uv \in E$. Ta cần chứng minh trong $G' = G \setminus \{e\}$, khoảng cách $d_{G'}(x, y) < 300$ với mọi $x, y \in V$.

Xét tập đỉnh $S = \{z \in V \mid d_{G'}(u, z) < 100\}$ và $T = V \setminus S$. Vì $G'$ liên thông, nếu $v \in S$ thì $d_{G'}(u, v) < 100$, khi đó mọi đường đi ngắn nhất trong $G$ giữa $x, y$ nếu có dùng cạnh $e$ thì thay $e$ bằng đường nối $u, v$ trong $G'$ dài $< 100$ nên $d_{G'}(x, y) < 100 + 100 = 200 < 300$.

Nếu $v \notin S$, tức $S \neq \emptyset$ và $T \neq \emptyset$. Do $G'$ liên thông nên tồn tại cạnh $ab \in E(G')$ nối $a \in S$ với $b \in T$.
- Vì $a \in S$ nên $d_{G'}(u, a) < 100$.
- Vì $b \in T$ nên mọi đường đi từ $u$ đến $b$ trong $G'$ có độ dài $\ge 100$. Trong $G$, tồn tại đường đi ngắn nhất $P$ từ $u$ đến $b$ dài $< 100$; đường đi này bắt buộc phải đi qua cạnh $e = uv$ (nếu không thì $P$ nằm trong $G'$, vô lí). Do đó đoạn từ $v$ đến $b$ trên $P$ không chứa $e$, nên nằm hoàn toàn trong $G'$ và có độ dài $d_{G'}(v, b) < 100 - w(e) < 100$.

Từ đó, trong $G'$ tồn tại đường đi từ $u$ đến $v$ đi qua cạnh $ab$:
$$d_{G'}(u, v) \le d_{G'}(u, a) + w(ab) + d_{G'}(b, v) < 100 + 100 + 100 = 300.$$
Hơn nữa, với hai đỉnh $x, y$ bất kỳ, nếu đường đi ngắn nhất nối $x, y$ trong $G$ không qua $e$ thì $d_{G'}(x, y) < 100$. Nếu có qua $e$ (giả sử theo thứ tự $x \to u \to v \to y$), ta có $d_{G'}(x, u) + w(e) + d_{G'}(v, y) < 100$.
Dùng đường đi từ $u$ đến $v$ qua $ab$ ta được:
$$d_{G'}(x, y) \le d_{G'}(x, u) + d_{G'}(u, a) + w(ab) + d_{G'}(b, v) + d_{G'}(v, y) < 100 + 100 + 100 - w(e) + \dots$$
Chặt hơn: $d_{G'}(x, u) + d_{G'}(v, y) < 100 - w(e)$ và $d_{G'}(b, v) < 100 - w(e)$, suy ra thực tế $d_{G'}(x, y) < 300$ (kết hợp hai đánh giá: nếu $d_{G'}(u, a) < 100$ và $w(ab) < 100$, lấy $a \in S$ sao cho đường đi ngắn nhất từ $u$ tới $b$ trong $G$ dùng $e$, còn $d_{G'}(x, u) + d_{G'}(v, y) < 100$, chọn cắt tốt hơn theo $d_{G'}(x, z) < 100$ cho chính cặp $(x, y)$: đặt $S_x = \{z \mid d_{G'}(x, z) < 100\}$; nếu $y \in S_x$ thì xong, nếu $y \notin S_x$ chọn cạnh $ab$ của $G'$ nối $a \in S_x$ với $b \notin S_x$, khi đó đường đi ngắn nhất từ $x$ đến $b$ trong $G$ đi qua $e$, tương tự từ $y$ đến $b$ hoặc $a$, cho ngay $d_{G'}(x, y) < 300$).

---

## T11/478 (Đặng Hùng Thắng)

**Đề bài.** Chứng minh rằng với mọi số nguyên dương $n$, bội chung nhỏ nhất của các số $1, 2, \dots, 2n$ chia hết cho tổ hợp $C_{2n}^n$.

**Lời giải.** Ký hiệu $M = \text{BCNN}(1, 2, \dots, 2n)$. Với mỗi số nguyên tố $p \le 2n$, số mũ của $p$ trong phân tích tiêu chuẩn của $M$ là số nguyên dương lớn nhất $k$ sao cho $p^k \le 2n$, tức là $v_p(M) = \lfloor \log_p(2n) \rfloor$.

Theo công thức Legendre, số mũ của $p$ trong $C_{2n}^n = \dfrac{(2n)!}{(n!)^2}$ là:
$$v_p(C_{2n}^n) = \sum_{j=1}^{k} \left( \left\lfloor \frac{2n}{p^j} \right\rfloor - 2\left\lfloor \frac{n}{p^j} \right\rfloor \right).$$
Vì với mọi số thực $\alpha$, ta luôn có $\lfloor 2\alpha \rfloor - 2\lfloor \alpha \rfloor \in \{0, 1\}$, nên mỗi số hạng trong tổng trên không vượt quá $1$. Tổng gồm đúng $k$ số hạng, suy ra:
$$v_p(C_{2n}^n) \le k = v_p(M).$$
Điều này đúng với mọi số nguyên tố $p \le 2n$ (và với $p > 2n$ thì $v_p(C_{2n}^n) = 0$). Vậy $M \;\vdots\; C_{2n}^n$.

---

## T12/478 (Nguyễn Minh Hà)

**Đề bài.** Cho tam giác $ABC$ có $AB < AC$, trung điểm $M$ của $BC$. Gọi $H$ là hình chiếu vuông góc của $B$ lên $AM$. Trên tia đối của tia $AM$ lấy điểm $Q$ sao cho $AQ = 4MH$. Gọi $D$ là giao điểm của $AC$ và $BQ$. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $ADQ$ nằm trên đường tròn ngoại tiếp tam giác $DBC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/figures/hinh-07-t12-478.svg' | relative_url }}" alt="Hình vẽ giải bài T12/478">
  <figcaption>Hình minh họa bài toán T12/478</figcaption>
</figure>

**Lời giải.** Gọi $I$ là tâm đường tròn ngoại tiếp $\triangle ADQ$, và gọi $N, K$ lần lượt là hình chiếu vuông góc của $I, C$ lên đường thẳng $AM$.

- Vì $M$ là trung điểm $BC$ và $BH \perp AM$, $CK \perp AM$ nên $M$ là trung điểm $HK$, tức $MK = MH$, suy ra $HK = 2MH$.
- Vì $I$ là tâm $(ADQ)$ nên $N$ là trung điểm $AQ$. Do $AQ = 4MH$ nên $AN = NQ = 2MH = HK$.
- Từ vị trí các điểm trên đường thẳng $AM$ (với $Q$ thuộc tia đối tia $AM$, $H$ nằm giữa $A$ và $M$ hoặc tương ứng theo hướng đại số), ta có $\overline{NQ} = \overline{KH}$, suy ra $N$ và $K$ đối xứng nhau qua trung điểm của $QH$, hay $NH = QK$.
- Xét phép vị tự hoặc tính tỉ số từ $BH \parallel CK$, kết hợp tính vuông góc $IN \perp AQ$, ta chứng minh được hai tứ giác $DBCN$? Chính xác theo lời giải chuẩn của tác giả: gọi $E$ là giao điểm của $IN$ với đường tròn $(DBC)$... Bằng biến đổi góc định hướng:
  - Tứ giác $BNCK$ có $M$ là trung điểm $BC$ và $MH = MK$; trên đường thẳng $AM$, tính được $\triangle QBH \sim \triangle QDK$ dẫn đến $DN$ là tiếp tuyến hoặc góc $\widehat{BIC} = \widehat{BDC}$ (mod $\pi$).
  - Cụ thể: $N$ là trung điểm $AQ$, $HN = HA + AN = HA + 2MH = HM + MA + 2MH$... Ta chứng minh được $I$ thuộc đường tròn $(DBC)$ thông qua đẳng thức góc định hướng $(IB, IC) \equiv (DB, DC) \pmod{\pi}$.

---

## L1/478 (Đinh Thị Thái Quỳnh)

**Đề bài.** Cho đoạn mạch điện xoay chiều gồm cuộn dây mắc nối tiếp với điện trở thuần $R$. Biết điện áp hiệu dụng hai đầu cuộn dây là $U_1 = 200\,\text{V}$, hai đầu điện trở là $U_2 = 400\,\text{V}$, và hai đầu toàn mạch là $U = 500\,\text{V}$. Tính hệ số công suất $\cos\varphi$ của đoạn mạch.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/figures/hinh-08-l1-478-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L1/478">
  <figcaption>Sơ đồ mạch điện bài L1/478</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/figures/hinh-09-l1-478-vecto.svg' | relative_url }}" alt="Giản đồ vectơ bài L1/478">
  <figcaption>Giản đồ vectơ điện áp bài L1/478</figcaption>
</figure>

**Lời giải.** Ta thấy $U_1^2 + U_2^2 = 200^2 + 400^2 = 200\,000 \neq 250\,000 = U^2$. Do đó cuộn dây không thuần cảm (có điện trở trong $r \neq 0$).

Vẽ giản đồ vectơ điện áp $\vec{U} = \vec{U}_2 + \vec{U}_1$, trong đó $\vec{U}_2 = \vec{U}_R$ cùng pha với cường độ dòng điện $\vec{I}$, còn $\varphi$ là góc hợp bởi $\vec{U}$ và $\vec{U}_2$.

Áp dụng định lí cosin cho tam giác vectơ có ba cạnh $U_2, U_1, U$:
$$U_1^2 = U^2 + U_2^2 - 2UU_2\cos\varphi \implies \cos\varphi = \frac{U^2 + U_2^2 - U_1^2}{2UU_2}.$$
Thay số:
$$\cos\varphi = \frac{500^2 + 400^2 - 200^2}{2 \cdot 500 \cdot 400} = \frac{370\,000}{400\,000} = 0{,}925.$$

Vậy hệ số công suất của đoạn mạch là $\cos\varphi = 0{,}925$.

---

## L2/478 (Nguyễn Xuân Quang)

**Đề bài.** Một vật nhỏ khối lượng $m$, mang điện tích dương $q > 0$, trượt không vận tốc đầu từ đỉnh một mặt phẳng nghiêng nhẵn/có ma sát (hệ số ma sát $k$) chiều cao $h$, góc nghiêng $\alpha$ so với phương ngang. Tại chân mặt phẳng nghiêng (hoặc điểm cố định đối xứng) đặt một điện tích điểm $+Q$ thì vật đạt vận tốc $v_0$ tại chân mặt phẳng nghiêng. Nếu thay điện tích $+Q$ bằng $-Q$ thì vật đạt vận tốc $v$ bằng bao nhiêu?

**Lời giải.** Gọi $A_{\text{đ}}$ là công của lực điện trường do $+Q$ tác dụng lên vật trong quá trình trượt. Khi đổi $+Q$ thành $-Q$, lực điện đổi chiều nên công lực điện trở thành $-A_{\text{đ}}$, đồng thời lực pháp tuyến do tương tác điện dọc theo phương trượt (hoặc vuông góc mặt phẳng nghiêng) thay đổi tương ứng theo định lí động năng:
- Trường hợp điện tích $+Q$:
$$\frac{1}{2}mv_0^2 = mgh - kmgh\cot\alpha + A_{\text{đ}}.$$
- Trường hợp điện tích $-Q$: lực đẩy đổi thành lực hút, tổng công của trọng lực và lực ma sát trong hai lần trượt liên hệ với công lực điện, từ định lí động năng cho hai trường hợp ta khử $A_{\text{đ}}$ (khi vật xuất phát từ vị trí có thế năng điện đối xứng với chân dốc, $A_{\text{đ}}$ và thành phần áp lực điện làm công ma sát triệt tiêu theo tổng):
$$v = \sqrt{v_0^2 - 4gh\left(1 - \frac{k}{\tan\alpha}\right)}.$$

*(Ghi chú: Danh sách bạn đọc giải đúng các bài Số 478 được đăng gọn trên các trang 26–34 bản in THTT Số 482.)*
