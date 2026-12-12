---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 454)"
issue: 458
article_number: 8
slug: 08-giai-bai-ky-truoc-454
section: "Giải bài kì trước"
author: "THTT"
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/458/08-giai-bai-ky-truoc-454/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/photos/banner-gbkt.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

## Bài T1/454

**Đề bài.** Với $n \ge 2$, xét các số $a_1, a_2, \dots, a_n$ và các số nguyên tố phân biệt $p_1, p_2, \dots, p_n$ thỏa mãn điều kiện $p_1|a_1 - a_2| = p_2|a_2 - a_3| = \dots = p_n|a_n - a_1|$. Chứng minh rằng $a_1 = a_2 = \dots = a_n$.

**Lời giải.** Đặt $p_1|a_1 - a_2| = p_2|a_2 - a_3| = p_3|a_3 - a_4| = \dots = p_n|a_n - a_1| = k$ với $k$ là số không âm. Từ đó có $n$ đẳng thức:

$$a_1 - a_2 = \frac{kt_1}{p_1}, \quad a_2 - a_3 = \frac{kt_2}{p_2}, \quad \dots, \quad a_{n-1} - a_n = \frac{kt_{n-1}}{p_{n-1}}, \quad a_n - a_1 = \frac{kt_n}{p_n},$$

trong đó mỗi số $t_1, t_2, \dots, t_{n-1}, t_n$ lấy giá trị $1$ hoặc $-1$. Cộng tất cả $n$ đẳng thức trên được

$$k\left(\frac{t_1}{p_1} + \frac{t_2}{p_2} + \dots + \frac{t_n}{p_n}\right) = 0.$$

Đặt $\frac{t_1}{p_1} + \frac{t_2}{p_2} + \dots + \frac{t_n}{p_n} = M$ thì

$$M - \frac{t_1}{p_1} = \frac{t_2}{p_2} + \dots + \frac{t_n}{p_n} = \frac{Q}{p_2 p_3 \dots p_n},$$

trong đó tử số $Q$ là số nguyên. Từ đó $(Mp_1 - t_1)p_2 p_3 \dots p_n = Qp_1$, hay là $p_1(Mp_2 p_3 \dots p_n - Q) = t_1 p_2 p_3 \dots p_n$. Nếu $M$ là số nguyên thì trong đẳng thức trên, vế trái chia hết cho $p_1$ nhưng vế phải không chia hết cho $p_1$ vì $p_1, p_2, \dots, p_n$ là các số nguyên tố phân biệt, do đó $M$ không là số nguyên, suy ra số $M \ne 0$. Từ đó trong đẳng thức $kM = 0$ thì $k = 0$, dẫn đến $p_1|a_1 - a_2| = p_2|a_2 - a_3| = \dots = p_n|a_n - a_1| = 0$, suy ra $a_1 = a_2 = \dots = a_n$. $\square$

*Nhận xét.* Nhiều bạn đã chú ý xét dãy tỉ số bằng nhau $\frac{a_1 - a_2}{x_1} = \frac{a_2 - a_3}{x_2} = \dots = \frac{a_n - a_1}{x_n}$, trong đó $x_i = \frac{t_i}{p_i}$ với $i = 1, 2, \dots, n$, nhưng chưa dẫn đến kết quả. — *VIỆT HẢI*

---

## Bài T2/454

**Đề bài.** Chọn $100$ số tự nhiên khác nhau bất kì, mỗi số không lớn hơn $2015$ và mỗi số đều chia cho $17$ dư $10$. Chứng minh rằng trong $100$ số đó luôn chọn được $3$ số có tổng không lớn hơn $999$.

**Lời giải.** Giả sử $n$ là số tự nhiên chia cho $17$ dư $10$, khi đó $n \ne 0$ và $n$ có dạng $n = 17k + 10$ (với $k \in \mathbb{N}$). Gọi $100$ số được chọn là $17k_1 + 10, 17k_2 + 10, 17k_3 + 10, \dots, 17k_{100} + 10$. Không mất tính tổng quát, ta giả sử $k_1 < k_2 < k_3 < \dots < k_{100}$.

Bây giờ ta sẽ chứng minh $k_{100} \le 117\ (*)$. Thật vậy, vì nếu $k_{100} \ge 118$ thì khi đó $17k_{100} + 10 \ge 17 \cdot 118 + 10 = 2016$, điều này trái với giả thiết.

Tiếp theo ta sẽ chứng minh $k_3 \le 20$. Thật vậy, giả sử $k_3 \ge 21$, khi đó $k_4 \ge k_3 + 1 \ge 21 + 1 = 22$, $k_5 \ge k_4 + 1 \ge 22 + 1 = 23$, $k_6 \ge k_5 + 1 \ge 23 + 1 = 24$, $\dots$, $k_{100} \ge k_{99} + 1 \ge 117 + 1 = 118$, điều này trái với $(*)$.

Vì $k_3 \le 20 \Rightarrow k_2 \le k_3 - 1 \le 20 - 1 = 19$; $k_1 \le k_2 - 1 \le 19 - 1 = 18$. Với các kết quả trên thì tổng ba số nhỏ nhất trong $100$ số được chọn sẽ là

$$(17k_1 + 10) + (17k_2 + 10) + (17k_3 + 10) = 17(k_1 + k_2 + k_3) + 30 \le 17(18 + 19 + 20) + 30 = 17 \cdot 57 + 30 = 999.$$

Đây là điều phải chứng minh. $\square$

*Nhận xét.* Tất cả các bạn gửi bài đều cho lời giải đúng; các bạn có lời giải tốt đến từ Vĩnh Phúc, Nghệ An, Hải Phòng, Vũng Tàu, Hà Nội, Phú Thọ. — *NGUYỄN XUÂN BÌNH*

---

## Bài T3/454

**Đề bài.** Chứng minh rằng với mọi $n$ nguyên dương thì giá trị của biểu thức

$$\sqrt{\frac{(1^4 + 4)(2^4 + 4)\dots(n^4 + 4)}{2}}$$

luôn là một số vô tỉ.

**Lời giải.** *(Của bạn Nguyễn Đình Tuấn, 7C, THCS Lý Nhật Quang, Đô Lương, Nghệ An)*

Đặt $A = (1^4 + 4)(2^4 + 4)\dots(n^4 + 4)$. Ta sẽ chứng minh $\frac{A}{2}$ không là số chính phương.

Thật vậy, với $n = 1$ thì $\frac{A}{2} = \frac{5}{2}$; với $n > 1$ thì $A$ luôn là số chẵn.

Ta lại có, với số nguyên dương $k$, nếu $k$ lẻ thì $k^4 + 4$ lẻ; nếu $k$ chẵn thì $k = 2l$ và $k^4 + 4 = 16l^4 + 4 = 2^2(4l^4 + 1)$, trong đó $4l^4 + 1$ luôn là số lẻ. Do đó số mũ của $2$ trong phân tích ra thừa số nguyên tố của các thừa số trong $A$ luôn là $0$ hoặc $2$. Vì vậy số mũ của $2$ trong phân tích ra thừa số nguyên tố của $A$ luôn là số chẵn. Suy ra số mũ của $2$ trong phân tích ra thừa số nguyên tố của $\frac{A}{2}$ luôn là số lẻ và không thể là số chính phương, suy ra đpcm. $\square$

*Nhận xét.*
1. Hầu hết các bạn sử dụng biến đổi $a_k = k^4 + 4 = (k^2 + 2)^2 - 4k^2 = (k^2 + 2 - 2k)(k^2 + 2 + 2k) = [(k - 1)^2 + 1][(k + 1)^2 + 1]$ để có:
   - $a_1 = 1^4 + 4 = (0^2 + 1)(2^2 + 1)$,
   - $a_2 = 2^4 + 4 = (1^2 + 1)(3^2 + 1)$,
   - $a_3 = 3^4 + 4 = (2^2 + 1)(4^2 + 1)$,
   - $\dots$
   - $a_{n-1} = (n - 1)^4 + 4 = [(n - 2)^2 + 1](n^2 + 1)$,
   - $a_n = n^4 + 4 = [(n - 1)^2 + 1][(n + 1)^2 + 1]$.

   Từ đó có $a_1 a_2 a_3 \dots a_n = 2 \cdot (2^2 + 1)^2(3^2 + 1)^2 \dots [(n - 1)^2 + 1]^2 (n^2 + 1)[(n + 1)^2 + 1]$. Đến đây, để chứng minh giá trị của biểu thức luôn là số vô tỉ, ta cần chứng minh $P = (n^2 + 1)[(n + 1)^2 + 1]$ không chính phương. Một vài cách chứng minh:
   - *Cách 1:* $(n^2 + n + 1)^2 < P < (n^2 + n + 2)^2$;
   - *Cách 2:* $P = [n(n + 1)]^2 + 2n(n + 1) + 2$ chia $4$ luôn dư $2$;
   - *Cách 3:* $P = (n^2 + n + 1)^2 + 1$ là số chính phương $\Leftrightarrow n^2 + n + 1 = 0$, vô lí.
2. Ngoài bạn Nguyễn Đình Tuấn, nhiều bạn ở Vĩnh Phúc, Nghệ An, Phú Thọ, Hà Nội, Thanh Hóa, Bà Rịa – Vũng Tàu, Kon Tum, Quảng Bình cũng có lời giải tốt. — *NGUYỄN ANH QUÂN*

---

## Bài T4/454

**Đề bài.** Cho tam giác $ABC$ và $D$ là một điểm bất kì trên cạnh $BC$ ($D$ khác $B$, $D$ khác $C$). Các đường trung trực của các đoạn thẳng $BD$, $CD$ theo thứ tự cắt $AB$, $AC$ tại $M$ và $N$. Gọi $H$ là hình chiếu vuông góc của $D$ trên đường thẳng $MN$; $E$, $F$ theo thứ tự là trung điểm của $BD$ và $CD$. Chứng minh rằng $\widehat{EHF} = \widehat{BAC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-08-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/454">
</figure>

**Lời giải.** Xét trường hợp $M$ và $N$ thuộc các cạnh $AB$, $AC$. Còn trường hợp $M$, $N$ nằm trên các đường thẳng $AB$, $AC$ ta chứng minh tương tự.

Gọi $D_1$ là điểm đối xứng của $D$ qua $H$. Vì $B, D, D_1$ nằm trên đường tròn tâm $M$, bán kính $MB$, nên

$$\widehat{BMD} = 2\widehat{BD_1D} \quad (1).$$

Lại thấy $D, C, D_1$ nằm trên đường tròn tâm $N$, bán kính $NC$ nên

$$\widehat{DNC} = 2\widehat{DD_1C} \quad (2).$$

Từ $(1)$ và $(2)$ ta suy ra

$$\widehat{BD_1C} = \widehat{BD_1D} + \widehat{DD_1C} = \frac{\widehat{BMD} + \widehat{DNC}}{2} = \frac{360^\circ - 2(180^\circ - \widehat{BAC})}{2} = \widehat{BAC} \quad (3).$$

Do $E$, $F$ theo thứ tự là trung điểm của $DB$ và $DC$ nên $EH$, $FH$ lần lượt là các đường trung bình của tam giác $BDD_1$ và $DCD_1$. Từ đó $EH \parallel BD_1$ và $FH \parallel CD_1$. Lúc đó $\widehat{EHF} = \widehat{BD_1C}\ (4)$. Từ $(3)$ và $(4)$ suy ra $\widehat{EHF} = \widehat{BAC}$ (đpcm). $\square$

*Nhận xét.* Tất cả các lời giải gửi về Tòa soạn đều đúng theo hướng biến đổi góc. Nhiều bạn từ Hà Nội, Vĩnh Phúc, Phú Thọ, Hải Dương, Thanh Hóa, Nghệ An, Quảng Ngãi, Bà Rịa – Vũng Tàu, Tây Ninh có lời giải ngắn gọn, lưu ý đầy đủ vị trí của $M$, $N$ trên các đường thẳng $AB$, $AC$. — *HỒ QUANG VINH*

---

## Bài T5/454

**Đề bài.** Cho phương trình $ax^2 + bx + c = 0$ (các hệ số $a, b, c$ nguyên, $a > 0$). Biết rằng phương trình có hai nghiệm dương phân biệt bé hơn $1$. Tìm giá trị nhỏ nhất của hệ số $a$.

**Lời giải.** Gọi hai nghiệm của phương trình $ax^2 + bx + c = 0$ là $x_1, x_2$ với $0 < x_1 < x_2 < 1$. Khi đó $f(x) = ax^2 + bx + c = a(x - x_1)(x - x_2)$. Do $a > 0$ và $0 < x_1 < x_2 < 1$ nên

$$f(0) = a(0 - x_1)(0 - x_2) = ax_1 x_2 > 0, \qquad f(1) = a(1 - x_1)(1 - x_2) > 0.$$

Mặt khác, $a, b, c$ là các số nguyên nên $f(0) = c$, $f(1) = a + b + c$ là các số nguyên. Do đó $f(0) \ge 1$, $f(1) \ge 1$, suy ra $f(0)\cdot f(1) \ge 1\ (1)$.

Áp dụng bất đẳng thức Cauchy cho hai số dương, ta có $x_1(1 - x_1) \le \left(\frac{x_1 + 1 - x_1}{2}\right)^2 = \frac{1}{4}$, đẳng thức xảy ra khi $x_1 = 1 - x_1 \Leftrightarrow x_1 = \frac{1}{2}$. Tương tự $x_2(1 - x_2) \le \frac{1}{4}$, đẳng thức xảy ra khi $x_2 = \frac{1}{2}$; suy ra

$$f(0)\cdot f(1) = a^2 x_1(1 - x_1) x_2(1 - x_2) \le \frac{a^2}{16} \quad (2).$$

Đẳng thức ở $(2)$ xảy ra khi $x_1 = x_2 = \frac{1}{2}$ (mâu thuẫn với điều kiện $x_1 \ne x_2$). Từ $(1)$ và $(2)$ suy ra $\frac{a^2}{16} > 1 \Rightarrow a > 4$ (do $a > 0$). Mà $a$ là số nguyên nên $a \ge 5$.

Với $a = 5$ thì $1 \le f(0)\cdot f(1) < \frac{25}{16} < 2$, mà $f(0), f(1) \in \mathbb{Z}$ nên

$$\begin{cases} f(0) = 1 \\ f(1) = 1 \end{cases} \Leftrightarrow \begin{cases} c = 1 \\ a + b + c = 1 \end{cases} \Leftrightarrow \begin{cases} c = 1 \\ b = -5 \end{cases} \quad (\text{do } a = 5).$$

Khi đó phương trình có dạng $5x^2 - 5x + 1 = 0$, phương trình này có hai nghiệm $x_{1,2} = \frac{5 \pm \sqrt{5}}{10}$ đều dương và nhỏ hơn $1$ (thỏa mãn điều kiện). Vậy $a = 5$ là giá trị nhỏ nhất cần tìm. $\square$

*Nhận xét.* Bài này không có nhiều bạn tham gia; một số bạn dùng công thức nghiệm bậc hai để loại trừ $a = 1, 2, 3, 4$ nên lời giải dài dòng. Tuyên dương các bạn có lời giải tốt ở Hải Dương, Vĩnh Phúc, Hà Nội. — *PHẠM THỊ BẠCH NGỌC*

---

## Bài T6/454

**Đề bài.** Giải hệ phương trình:

$$\begin{cases} \sqrt{x - \sqrt{y}} = \sqrt{z} - 1 \\ \sqrt{y - \sqrt{z}} = \sqrt{x} - 1 \\ \sqrt{z - \sqrt{x}} = \sqrt{y} - 1 \end{cases} \quad (\text{I}).$$

**Lời giải.** *(Của đa số các bạn)*

Điều kiện: $x \ge 1, y \ge 1, z \ge 1, x^2 \ge y, y^2 \ge z, z^2 \ge x$.

Bình phương hai vế các phương trình của hệ $(\text{I})$, ta có:

$$\begin{cases} x - \sqrt{y} = z - 2\sqrt{z} + 1 \\ y - \sqrt{z} = x - 2\sqrt{x} + 1 \\ z - \sqrt{x} = y - 2\sqrt{y} + 1 \end{cases} \quad (\text{II}).$$

Cộng từng vế các phương trình của hệ $(\text{II})$ và rút gọn ta được: $\sqrt{x} + \sqrt{y} + \sqrt{z} = 3\ (1)$.

Từ điều kiện ta có: $\sqrt{x} \ge 1, \sqrt{y} \ge 1, \sqrt{z} \ge 1$. Suy ra $\sqrt{x} + \sqrt{y} + \sqrt{z} \ge 3\ (2)$.

Để đẳng thức $(1)$ xảy ra thì dấu đẳng thức trong bất đẳng thức $(2)$ xảy ra $\Leftrightarrow x = 1, y = 1, z = 1$. Các giá trị này thỏa mãn hệ $(\text{I})$. Vậy hệ $(\text{I})$ có nghiệm duy nhất $(x; y; z) = (1; 1; 1)$. $\square$

*Nhận xét.* Có thể dùng phương pháp đánh giá để dẫn tới $x = y = z$. Bài toán này khá dễ nên rất nhiều bạn trên cả nước tham gia và đều cho lời giải đúng. — *TRẦN HỮU NAM*

---

## Bài T7/454

**Đề bài.** Cho $P$ là một điểm nằm trong mặt phẳng chứa tam giác $ABC$. Gọi $A_1 = BC \cap AP$, $B_1 = AC \cap BP$, $C_1 = AB \cap CP$; $A_2 = BC \cap B_1C_1$, $B_2 = AC \cap A_1C_1$, $C_2 = AB \cap A_1B_1$; $A_3 = B_1C_1 \cap AP$, $B_3 = BP \cap A_1C_1$, $C_3 = A_1B_1 \cap CP$. Chứng minh rằng $B_3C_3$ đi qua $A_2$; $A_3C_3$ đi qua $B_2$ và $A_3B_3$ đi qua $C_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-08-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/454">
</figure>

**Lời giải.** *(Theo đa số các bạn)*

Áp dụng tính chất hàng điểm điều hòa và chùm điều hòa ta có $(A_2 A_1 B C) = (A_2 A_3 C_1 B_1) = -1$ nên

$$A_1(A_2 A_1 B C) = P(A_2 A_3 C_1 B_1) = -1 \quad \text{hay} \quad A_1(A_2 P B_3 C_3) = P(A_2 A_1 B_3 C_3) = -1.$$

Suy ra $A_1(P A_2 B_3 C_3) = P(A_1 A_2 B_3 C_3)$. Do đó ba điểm $A_2, B_3, C_3$ thẳng hàng.

Tương tự ta có $B_2, C_3, A_3$ thẳng hàng và $C_2, A_3, B_3$ thẳng hàng. $\square$

*Nhận xét.* Bài toán không khó nên có nhiều bạn tham gia giải và đa số cho lời giải đúng. Sử dụng định lí Menelaus và định lí Ceva cũng là định hướng khá tự nhiên; cũng có thể sử dụng định lí Desargues. Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Hà Nội, Nam Định, Hà Tĩnh, Nghệ An, Phú Yên có lời giải ngắn gọn. — *NGUYỄN THANH HỒNG*

---

## Bài T8/454

**Đề bài.** Cho các số thực dương $a, b, c$. Chứng minh rằng

$$\left(\frac{a}{a+b}\right)^2 + \left(\frac{b}{b+c}\right)^2 + \left(\frac{c}{c+a}\right)^2 + 3 \ge \frac{5}{2}\left(\frac{a}{a+b} + \frac{b}{b+c} + \frac{c}{c+a}\right).$$

**Lời giải.** Đặt $x = \frac{a-b}{a+b}$, $y = \frac{b-c}{b+c}$, $z = \frac{c-a}{c+a}$. Vì $a, b, c$ là các số dương nên $-1 < x, y, z < 1$. Khi đó $\frac{a}{b} = \frac{1+x}{1-x}$, $\frac{b}{c} = \frac{1+y}{1-y}$, $\frac{c}{a} = \frac{1+z}{1-z}$, suy ra

$$\frac{1+x}{1-x}\cdot\frac{1+y}{1-y}\cdot\frac{1+z}{1-z} = 1 \Leftrightarrow (1+x)(1+y)(1+z) = (1-x)(1-y)(1-z) \Leftrightarrow x + y + z = -xyz \quad (1).$$

Ta có $\frac{a}{a+b} = \frac{\frac{a}{b}}{\frac{a}{b} + 1} = \frac{\frac{1+x}{1-x}}{\frac{1+x}{1-x} + 1} = \frac{1+x}{2}$. Tương tự: $\frac{b}{b+c} = \frac{1+y}{2}$; $\frac{c}{c+a} = \frac{1+z}{2}$.

Bất đẳng thức phải chứng minh tương đương với (lưu ý $(1)$):

$$\frac{1}{4}\bigl((1+x)^2 + (1+y)^2 + (1+z)^2\bigr) + 3 \ge \frac{5}{4}(3 + x + y + z)$$
$$\Leftrightarrow x^2 + y^2 + z^2 - 3(x + y + z) \ge 0 \Leftrightarrow x^2 + y^2 + z^2 + 3xyz \ge 0 \quad (2).$$

Áp dụng bất đẳng thức Cauchy và lưu ý rằng $|xyz| < 1$, ta có

$$x^2 + y^2 + z^2 \ge 3\sqrt[3]{(xyz)^2} \ge 3|xyz| \ge -3xyz.$$

Suy ra bất đẳng thức $(2)$. Vậy bất đẳng thức trong đầu bài được chứng minh.

Dấu đẳng thức đạt được khi và chỉ khi:

$$\begin{cases} -1 < x, y, z < 1 \\ x^2 = y^2 = z^2 \\ \sqrt[3]{(xyz)^2} = |xyz| = -xyz \end{cases} \Leftrightarrow x = y = z = 0 \Leftrightarrow a = b = c. \quad \square$$

*Nhận xét.* Một số bạn đã giả thiết $a \le b \le c$. Điều đó là không đúng vì trong bài toán vai trò của $a, b, c$ không như nhau. Tuy nhiên, nếu thực hiện hoán vị vòng quanh theo thứ tự $a \to b \to c \to a$ thì bài toán không thay đổi, do đó có thể giả thiết $a = \min\{a, b, c\}$. Một số bạn đặt $\frac{a}{a+b} = \frac{1+x}{2}$, $\frac{b}{b+c} = \frac{1+y}{2}$, $\frac{c}{c+a} = \frac{1+z}{2}$, kết quả và lời giải cũng như trên. Các bạn có bài giải tốt đến từ Long An và Phú Thọ. — *NGUYỄN ANH DŨNG*

---

## Bài T9/454

**Đề bài.** Trong mặt phẳng tọa độ cho đường thẳng $d$ có phương trình $y = \frac{3}{2}x + \frac{1}{3}$. Gọi $a_1$ và $a_2$ là hai đường thẳng (phân biệt) song song và cách đều đường thẳng $d$ một khoảng bằng $\frac{1}{12}$. Hỏi miền mặt phẳng chứa đường thẳng $d$ với biên là $a_1$ và $a_2$ có chứa điểm nguyên nào không? (Điểm nguyên là điểm có hoành độ và tung độ đều là số nguyên).

**Lời giải.** *(Theo bạn Lê Duy Dũng, 10 Toán, THPT chuyên Nguyễn Trãi, Hải Dương)*

Giả sử trong miền đã cho có điểm nguyên $M(m, n)$ ($m, n \in \mathbb{Z}$). Theo giả thiết

$$d(M, d) \le \frac{1}{12} \Leftrightarrow \frac{\left|\frac{3}{2}m - n + \frac{1}{3}\right|}{\frac{\sqrt{13}}{2}} \le \frac{1}{12} \Leftrightarrow \left|3m - 2n + \frac{2}{3}\right| \le \frac{\sqrt{13}}{12} \Leftrightarrow \left(3m - 2n + \frac{2}{3}\right)^2 \le \frac{13}{144} \quad (1).$$

Ta có $3m - 2n \in \mathbb{Z}$.
- i) Nếu $3m - 2n \ge 0$: từ $(1)$ suy ra $\frac{4}{9} \le \frac{13}{144}$, vô lí.
- ii) Nếu $3m - 2n < 0 \Rightarrow 3m - 2n \le -1 \Rightarrow 3m - 2n + \frac{2}{3} \le -\frac{1}{3} \Rightarrow \left(3m - 2n + \frac{2}{3}\right)^2 \ge \frac{1}{9} \Rightarrow \frac{13}{144} > \frac{1}{9}$, vô lí.

Vậy trong miền đã cho không tồn tại điểm nguyên nào. $\square$

*Nhận xét.* Các bạn tham gia giải bài toán này đều làm đúng (trừ một bạn), nhiều bạn có lời giải tốt đến từ Quảng Bình, Bình Phước, Phú Thọ, Hà Nội, Bình Thuận, Thái Bình. — *ĐẶNG HÙNG THẮNG*

---

## Bài T10/454

**Đề bài.** Cho phương trình $2014^x + nx = 2013$. Chứng tỏ rằng với mọi số $n$ nguyên dương phương trình trên có đúng một nghiệm $x_n$, tìm $\lim x_n$.

**Lời giải.** Đặt $f_n(x) = 2014^x + nx$ với $x \in \mathbb{R}$. Ta có $2014^x$ ($x \in \mathbb{R}$) và $nx$ ($x \in \mathbb{R}$) là các hàm liên tục, đồng biến. Suy ra $f_n(x)$ là hàm số liên tục, đồng biến. Chú ý $f_n(0) = 1$, $f_n\!\left(\frac{2013}{n}\right) > n\cdot\frac{2013}{n} = 2013$.

Do đó theo định lí Bolzano – Cauchy phương trình $f_n(x) = 2013$ có duy nhất một nghiệm thực $x_n$ và $0 < x_n < \frac{2013}{n}$. Mặt khác $\lim_{n \to +\infty}\frac{2013}{n} = 0$. Bởi vậy theo định lí kẹp $\lim_{n \to +\infty} x_n = 0$. $\square$

*Nhận xét.* Đây là bài toán giải tích cơ bản, không khó; hoan nghênh nhiều bạn học sinh lớp 10 trên cả nước đã tham gia giải đúng. — *NGUYỄN MINH ĐỨC*

---

## Bài T11/454

**Đề bài.** Tìm tất cả các hàm số liên tục $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn

$$(x + y)f(x + y) = xf(x) + yf(y) + 2xy \quad (1) \quad \forall x, y \in \mathbb{R}.$$

**Lời giải.** *(Theo đa số các bạn)*

Thay $y = x$ vào $(1)$ ta được $2xf(2x) = 2xf(x) + 2x^2,\ \forall x \in \mathbb{R} \Leftrightarrow f(2x) - 2x = f(x) - x,\ \forall x \in \mathbb{R}$ hay $g(2x) = g(x),\ \forall x \in \mathbb{R}\ (2)$, trong đó $g(x) = f(x) - x$.

Từ $(2)$, bằng quy nạp toán học ta dễ dàng suy ra

$$g(2x) = g(x) = g\!\left(\frac{x}{2}\right) = \dots = g\!\left(\frac{x}{2^n}\right), \quad \forall x \in \mathbb{R}, n \in \mathbb{N} \quad (3).$$

Sử dụng tính liên tục của hàm $g(x)$ (do $f(x)$ liên tục trên $\mathbb{R}$), ta thu được

$$g(x) = \lim_{n \to +\infty} g\!\left(\frac{x}{2^n}\right) = g(0), \quad \forall x \in \mathbb{R}.$$

Vậy $g(x) = c$ hay $f(x) = x + c$. Thử lại ta thấy hàm số $f(x) = x + c$ thỏa mãn điều kiện bài ra ứng với mọi hằng số $c$. $\square$

*Nhận xét.* Đây là dạng toán về phương trình hàm dạng Cauchy trong lớp hàm liên tục thuộc dạng quen thuộc nên có rất nhiều bạn giải đúng; một số bạn đặt ẩn số phụ để đưa về giải phương trình hàm Cauchy tương ứng. — *NGUYỄN VĂN MẬU*

---

## Bài T12/454

**Đề bài.** Cho tam giác $ABC$. Điểm $M$ di động trên đoạn $BC$. $(I_1)$, $(I_2)$ theo thứ tự là đường tròn nội tiếp tam giác $ABM$, $ACM$. Tiếp tuyến chung $XY$ khác $BC$ của $(I_1)$, $(I_2)$ cắt $AM$ tại $N$ ($X \in (I_1)$; $Y \in (I_2)$). $Z$, $T$ theo thứ tự là tiếp điểm của $AM$ và $(I_1)$, $(I_2)$. $K$ là giao điểm của $XT$ và $YZ$. Chứng minh rằng $NK$ luôn đi qua một điểm cố định.

**Lời giải.** Trước hết ta cần một bổ đề.

**Bổ đề.** Nếu $MP$, $NQ$ theo thứ tự là tiếp tuyến chung ngoài và tiếp tuyến chung trong của các đường tròn $(O_1)$, $(O_2)$ ($M, N \in (O_1)$; $P, Q \in (O_2)$) thì $MN \perp PQ$ và $MN$, $PQ$, $O_1O_2$ đồng quy (*Hình 1*).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-08-t12-h1.svg' | relative_url }}" alt="Hình 1 Bài T12/454">
  <figcaption>Hình 1</figcaption>
</figure>

Phép chứng minh bổ đề trên rất quen thuộc, không trình bày ở đây.

Gọi $(I)$ là đường tròn nội tiếp $\triangle ABC$; $P, R$ theo thứ tự là tiếp điểm của $(I_1)$ và $BM, BA$; $Q, S$ theo thứ tự là tiếp điểm của $(I_2)$ và $CM, CA$; $D, E$ theo thứ tự là tiếp điểm của $(I)$ và $CB, CA$; $F, L$ theo thứ tự là giao điểm của $XZ, NK$ và $YT$ (*Hình 2*). Dễ thấy $(YTFL) = -1$.

Theo bổ đề trên, $\widehat{YFX} = 90^\circ = \widehat{TFZ}$. Kết hợp với $\widehat{FYX} = \widehat{TYN} = \widehat{NTY} = \widehat{FTZ}$, suy ra các tam giác $YFX$, $TFZ$ đồng dạng. Vậy

$$\frac{FX}{FZ} = \frac{FY}{FT} = \frac{LY}{LT} \quad (1).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-08-t12-h2.svg' | relative_url }}" alt="Hình 2 Bài T12/454">
  <figcaption>Hình 2</figcaption>
</figure>

Dễ thấy các tam giác $I_1XZ$, $NYT$ đồng dạng cùng hướng $(2)$. Từ $(1)$ và $(2)$ suy ra tam giác $I_1XF$, $NYL$ đồng dạng cùng hướng. Theo bổ đề trên, $F$ thuộc $I_1I_2$. Vậy, chú ý rằng $NI \perp I_1X$ (tức $NY \perp I_1X$), ta có

$$(NL, I_1I_2) \equiv (NL, I_1F) \equiv (NY, I_1X) \equiv \frac{\pi}{2} \pmod{\pi}.$$

Do đó $NL \perp I_1I_2$. Kết hợp với $YQ \perp I_1I_2$, suy ra $NL \parallel YQ\ (3)$. Mặt khác

$$2AN = AZ - NZ + AT - NT = AR - NX + AS - NY = AB - RB + AC - SC - XY = AB + AC - PB - QC - PQ = AB + AC - BC = 2AE.$$

Do đó

$$NY = NT = AT - AN = AS - AE = ES = CE - CS = CD - CQ = DQ.$$

Vậy $ND \parallel YQ\ (4)$. Từ $(3)$ và $(4)$ suy ra $ND \equiv NL$. Điều đó có nghĩa là đường thẳng $NK$ đi qua một điểm cố định (điểm $D$). $\square$

*Nhận xét.*
1. Khá nhiều bạn tham gia giải bài toán này và giải đúng. Ngoài cách giải trên một vài bạn còn giải bằng cách sử dụng cực và đối cực.
2. Các bạn có lời giải đúng đến từ Yên Bái, Phú Thọ, Vĩnh Phúc, Hưng Yên, Thanh Hóa, Hà Tĩnh, Quảng Bình, Bình Định, Bình Phước, Long An, Hà Nội. — *NGUYỄN MINH HÀ*

---

## Bài L1/454

**Đề bài.** Đặt điện áp xoay chiều $u = U_0 \cos\omega t$ ($U_0$ và $\omega$ không đổi) vào hai đầu đoạn mạch nối tiếp gồm điện trở $R$, tụ điện có điện dung $C$, cuộn cảm thuần có độ tự cảm $L$ thay đổi được. Khi $L = L_1$ và $L = L_2$ điện áp hiệu dụng ở hai đầu cuộn cảm có cùng giá trị; độ lệch pha của điện áp ở hai đầu đoạn mạch so với cường độ dòng điện lần lượt là $\varphi_1$ và $\varphi_2$. Khi $L = L_0$ điện áp giữa hai đầu cuộn cảm đạt cực đại; độ lệch pha của điện áp hai đầu đoạn mạch so với cường độ dòng điện là $\varphi$. Tìm $\varphi$ theo $\varphi_1$ và $\varphi_2$. Áp dụng bằng số: $\varphi_1 = 0{,}52\ \text{rad}$, $\varphi_2 = 1{,}05\ \text{rad}$.

**Lời giải.** Theo bài ra ta có:

$$\tan\varphi_1 = \frac{Z_{L_1} - Z_C}{R} \quad (1), \qquad \tan\varphi_2 = \frac{Z_{L_2} - Z_C}{R} \quad (2),$$

$$\tan\varphi = \frac{Z_{L_0} - Z_C}{R} = \frac{\frac{R^2 + Z_C^2}{Z_C} - Z_C}{R} = \frac{R}{Z_C} \quad (3), \qquad \frac{1}{Z_{L_1}} + \frac{1}{Z_{L_2}} = \frac{2Z_C}{R^2 + Z_C^2} \quad (4).$$

Từ các phương trình trên ta thu được phương trình ẩn $\tan\varphi$:

$$\tan\varphi\Bigl[\tan^2\varphi(\tan\varphi_1 + \tan\varphi_2) + 2\tan\varphi(1 - \tan\varphi_1\tan\varphi_2) - (\tan\varphi_1 + \tan\varphi_2)\Bigr] = 0 \quad (5).$$

Giải phương trình $(5)$ và lấy nghiệm $\tan\varphi > 0$ ta có:
- Nếu $\tan(\varphi_1 + \varphi_2) > 0$ thì $\tan\varphi = \tan\frac{\varphi_1 + \varphi_2}{2} \Rightarrow \varphi = \frac{\varphi_1 + \varphi_2}{2}$.
- Nếu $\tan(\varphi_1 + \varphi_2) < 0$ thì $\tan\varphi = -\tan\frac{\varphi_1 + \varphi_2}{2} \Rightarrow \varphi = -\frac{\varphi_1 + \varphi_2}{2}$.

Thay số ta được: $\varphi = 0{,}785\ \text{rad}$. $\square$

*Nhận xét.* Các bạn có lời giải đúng: Hồ Thanh Tùng (Nghệ An), Phạm Ngọc Nam, Nguyễn Nam Khánh (Nam Định). — *NGUYỄN XUÂN QUANG*

---

## Bài L2/454

**Đề bài.** Ba con lắc lò xo $1, 2, 3$ dao động điều hòa quanh vị trí cân bằng trên ba trục nằm ngang song song với nhau nằm trong cùng một mặt phẳng và con lắc lò xo thứ $2$ cách đều hai lò xo còn lại, vị trí cân bằng của vật có cùng tọa độ, trục tọa độ cùng chiều dương. Biết $k_1 = 2k_2 = 0{,}5k_3 = 100\ \text{N/m}$, khối lượng các vật nặng mắc vào lò xo có khối lượng lần lượt $m_1 = 2m_2 = 0{,}5m_3 = 100\ \text{g}$. Ở thời điểm ban đầu truyền cho vật $m_1$ vận tốc $v = 30\pi\ \text{cm/s}$ theo chiều dương, còn đưa vật $m_2$ lệch khỏi vị trí cân bằng một đoạn nhỏ có tọa độ $1{,}5\ \text{cm}$ rồi thả nhẹ và kích thích con lắc thứ $3$ dao động. Trong quá trình dao động cả ba vật nặng nằm trên một đường thẳng. Tính vận tốc ban đầu của vật nặng $m_3$.

**Lời giải.** Tần số góc:

$$\omega_1 = \sqrt{\frac{k_1}{m_1}} = \sqrt{\frac{100}{0{,}1}} = 10\pi\ \text{rad/s}; \qquad \omega_2 = \sqrt{\frac{k_2}{m_2}} = \sqrt{\frac{50}{0{,}05}} = 10\pi\ \text{rad/s}; \qquad \omega_3 = \sqrt{\frac{k_3}{m_3}} = \sqrt{\frac{200 \cdot 0{,}5}{0{,}1}} = 10\pi\ \text{rad/s}.$$

- Xét con lắc lò xo thứ $(1)$: $x_1 = A_1\cos(\omega_1 t + \varphi_1)$. Lúc $t = 0$:

$$\begin{cases} x_1 = A_1\cos\varphi_1 = 0 \\ v_1 = -\omega_1 A_1\sin\varphi_1 = 30\pi \end{cases} \Rightarrow \begin{cases} A_1 = 3\ \text{cm} \\ \varphi_1 = -\dfrac{\pi}{2} \end{cases} \Rightarrow x_1 = 3\cos\!\left(10\pi t - \frac{\pi}{2}\right)\ (\text{cm}).$$

- Xét con lắc lò xo thứ $(2)$: $x_2 = A_2\cos(\omega_2 t + \varphi_2)$. Lúc $t = 0$:

$$\begin{cases} x_2 = A_2\cos\varphi_2 = 1{,}5 \\ v_2 = -\omega_2 A_2\sin\varphi_2 = 0 \end{cases} \Rightarrow \begin{cases} A_2 = 1{,}5\ \text{cm} \\ \varphi_2 = 0 \end{cases} \Rightarrow x_2 = 1{,}5\cos(10\pi t)\ (\text{cm}).$$

- Trong quá trình dao động cả ba vật nặng nằm trên một đường thẳng: $x_2 = \frac{x_1 + x_3}{2} \Rightarrow x_3 = 2x_2 - x_1$. Suy ra

$$x_3 = 3\sqrt{2}\cos\!\left(10\pi t + \frac{\pi}{4}\right)\ (\text{cm}) \Rightarrow v_3 = -30\sqrt{2}\pi\sin\!\left(10\pi t + \frac{\pi}{4}\right)\ (\text{cm/s}).$$

Lúc $t = 0$: $v_{03} = -30\pi\ \text{cm/s}$. $\square$

*Nhận xét.* Chỉ có bốn bạn đã hoàn thành trọn vẹn đề bài này: Nguyễn Nam Khánh, Phạm Ngọc Nam (Nam Định); Ngô Văn Khoa (Thái Bình); Trần Bảo Trung (Hà Tĩnh). — *ĐINH THÁI QUỲNH*
