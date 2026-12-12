---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 467)"
slug: 08-giai-bai-ky-truoc-467
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 471
month: "09"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/471/08-giai-bai-ky-truoc-467/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/header-gbkt.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/467
Cho dãy số tăng $1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 31, 33, 35, 37, 39, 51, 53, \dots,$ sao cho mỗi số hạng của dãy là số được tạo bởi các chữ số lẻ. Tìm số hạng thứ $2016$ của dãy số trên.

**Lời giải.** Các số $a$ gồm $1$ chữ số lẻ là $1, 3, 5, 7, 9$ nên có $5$ cách chọn. Các số $\overline{ba}$ gồm $2$ chữ số lẻ với mỗi chữ số $a, b$ có $5$ cách chọn chữ số lẻ nên có $5 \cdot 5 = 25$ số. Các số $\overline{cba}$ gồm $3$ chữ số lẻ với mỗi chữ số $a, b, c$ có $5$ cách chọn chữ số lẻ nên có $5 \cdot 5 \cdot 5 = 125$ số. Các số $\overline{dcba}$ gồm $4$ chữ số lẻ với mỗi chữ số $a, b, c, d$ có $5$ cách chọn chữ số lẻ nên có $5 \cdot 5 \cdot 5 \cdot 5 = 625$ số. Như thế có $5 + 25 + 125 + 625 = 780$ số gồm từ $1$ đến $4$ chữ số lẻ, còn cần tính $2016 - 780 = 1236$ số nữa mà các số này gồm các chữ số lẻ. Số thứ $780$ là $9999$, số thứ $780 + 625 = 1405$ là $19999$, số thứ $1405 + 625 = 2030$ là $39999$. Ta cần tính lùi lại $2030 - 2016 = 14$ số gồm $5$ chữ số, mà $14 < 25$ nên chỉ xét với các số $\overline{399ba}$. Với $\overline{ba}$ từ $99$ đến $91$ có $5$ số, từ $79$ đến $71$ có $5$ số, từ $59$ đến $51$ có $5$ số, do đó từ $39999$ đến $39951$ có $15$ số, vậy nếu lùi $14$ số thì số thứ $2016$ là số $39951$. $\square$

*Nhận xét.* Có thể giải theo cách xét các số tăng dần: số thứ $1406$ là $31111$, số thứ $1406 + 4 \cdot 125 = 1906$ là $39111$, số thứ $1906 + 4 \cdot 25 = 2006$ là $39911, \dots,$ nhưng cách giải dài hơn một chút. Bạn *Lê Đại Việt* (TP. Hồ Chí Minh) đưa ra $2$ cách giải, cách giải thứ hai dựa vào biểu diễn số trong hệ cơ số $5$. *(Ngoài ra còn nhiều bạn ở Phú Thọ, Nghệ An, Quảng Ngãi có lời giải đúng).*

*VIỆT HẢI*

---

## Bài T2/467
Cho $\triangle ABC$ nhọn có trung tuyến $AM$. Kẻ $BH \perp AC$. Qua $A$ kẻ đường thẳng vuông góc với $AM$ cắt $BH$ ở $E$. Trên tia đối của tia $AE$ lấy điểm $F$ sao cho $AE = AF$. Chứng minh $CF \perp AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-t2-467.svg' | relative_url }}" alt="Hình vẽ Bài T2/467">
  <figcaption>Hình vẽ Bài T2/467</figcaption>
</figure>

**Lời giải.** Trên tia đối của tia $AB$ lấy điểm $N$ sao cho $AN = AB$. Dễ thấy $\triangle AFN = \triangle AEB$ (c.g.c), suy ra $\widehat{AFN} = \widehat{AEB}$, hai góc này ở vị trí so le trong nên $FN \parallel BE$. Theo giả thiết, $CA \perp BE$ suy ra $CA \perp FN$ $(1)$.

Vì $AN = AB$, $MB = MC$ nên theo một kết quả quen thuộc ta có $AM \parallel NC$. Vì $FE \perp AM$ nên $FE \perp NC$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $A$ là trực tâm của tam giác $NFC$, do đó $NA \perp FC$ hay $CF \perp AB$ (đpcm). $\square$

*Nhận xét.* Bài toán không khó song có rất ít bạn tham gia gửi bài. Ngoài cách giải trên đây các bạn có thể chứng minh bài toán dựa vào Bổ đề: *"Một tứ giác có hai đường chéo vuông góc khi và chỉ khi tổng các bình phương của hai cặp cạnh đối diện bằng nhau"*. *(Các bạn có lời giải tốt đến từ Hà Nội).*

*NGUYỄN XUÂN BÌNH*

---

## Bài T3/467
Cho $a, b, c$ là các số hữu tỷ khác $0$, đôi một phân biệt và thỏa mãn

$$\frac{a^2}{(b - c)^2} + \frac{b^2}{(c - a)^2} + \frac{c^2}{(a - b)^2} \le 2.$$

Chứng minh rằng $\sqrt{\dfrac{(b - c)^2}{a^2} + \dfrac{(c - a)^2}{b^2} + \dfrac{(a - b)^2}{c^2}}$ là một số hữu tỷ.

**Lời giải.** Ta có hằng đẳng thức

$$\frac{ab}{(c - a)(b - c)} + \frac{bc}{(c - a)(a - b)} + \frac{ca}{(a - b)(b - c)} = -1,$$

và

$$\left(\frac{a}{b - c} + \frac{b}{c - a} + \frac{c}{a - b}\right)^2 = \frac{a^2}{(b - c)^2} + \frac{b^2}{(c - a)^2} + \frac{c^2}{(a - b)^2} + 2\left(\frac{ab}{(c - a)(b - c)} + \frac{bc}{(c - a)(a - b)} + \frac{ca}{(a - b)(b - c)}\right) \quad (1).$$

Nếu $\dfrac{a^2}{(b - c)^2} + \dfrac{b^2}{(c - a)^2} + \dfrac{c^2}{(a - b)^2} \le 2$ thì từ $(1)$ ta có $\left(\dfrac{a}{b - c} + \dfrac{b}{c - a} + \dfrac{c}{a - b}\right)^2 \le 0$ và do đó phải có $\dfrac{a}{b - c} + \dfrac{b}{c - a} + \dfrac{c}{a - b} = 0$. Khi đó có:

$$\sqrt{\frac{(b - c)^2}{a^2} + \frac{(c - a)^2}{b^2} + \frac{(a - b)^2}{c^2}} = \sqrt{\left(\frac{b - c}{a} + \frac{c - a}{b} + \frac{a - b}{c}\right)^2 - \frac{2(a - b)(b - c)(c - a)}{abc}\left(\frac{a}{b - c} + \frac{b}{c - a} + \frac{c}{a - b}\right)}$$

$$= \left|\frac{b - c}{a} + \frac{c - a}{b} + \frac{a - b}{c}\right|$$

là số hữu tỷ, do $a, b, c$ là các số hữu tỷ. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải cơ bản đúng *(đến từ Hà Nội, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh).*

*VŨ ĐÌNH HÒA*

---

## Bài T4/467
Cho ngũ giác $ABCDE$ có $\widehat{ACB} = \widehat{ADE} = 90^\circ$ và $\widehat{CAB} = \widehat{DAE}$. Gọi $O$ là giao điểm của $BD$ và $CE$. Chứng minh $AO \perp DC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-t4-467.svg' | relative_url }}" alt="Hình vẽ Bài T4/467">
  <figcaption>Hình vẽ Bài T4/467</figcaption>
</figure>

**Lời giải.** Gọi $M, N$ lần lượt là hình chiếu của $A$ trên $BD$ và $CE$. $H$ là giao điểm của $AO$ và $CD$.

Ta có $\widehat{ACB} = \widehat{AMB} = \widehat{ADE} = \widehat{ANE} = 90^\circ$, suy ra các tứ giác $AMCB, ANDE$ là các tứ giác nội tiếp. Suy ra $\widehat{BAC} = \widehat{BMC}$ và $\widehat{DAE} = \widehat{DNE}$.

Kết hợp với giả thiết $\widehat{BAC} = \widehat{DAE}$, suy ra $\widehat{DMC} = \widehat{DNC}$. Do đó tứ giác $CDNM$ nội tiếp, ta có $\widehat{DCN} = \widehat{DMN}$ $(1)$.

Lại có tứ giác $AMON$ nội tiếp, suy ra $\widehat{DMN} = \widehat{OAN}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{HCN} = \widehat{HAN}$, nên tứ giác $ANHC$ nội tiếp, do đó $\widehat{AHC} = \widehat{ANC} = 90^\circ$. Vậy $AO \perp CD$. $\square$

*Nhận xét.* Một số bạn lấy giao điểm $K$ của đường cao $AH$ của tam giác $ABC$ và đường thẳng qua $D$, vuông góc với $CE$, sau đó chứng minh $O$ là trực tâm tam giác $CDK$. Từ đó suy ra điều phải chứng minh. *(Các bạn có lời giải tốt đến từ Phú Thọ, Nghệ An, Hải Dương, Quảng Ngãi, Thanh Hóa).*

*NGUYỄN THANH HỒNG*

---

## Bài T5/467
Giải phương trình:

$$x^4 - 2x^3 + \sqrt{2x^3 + x^2 + 2} - 2 = 0 \qquad (1).$$

**Lời giải.**

*Cách 1.* ĐK: $2x^3 + x^2 + 2 \ge 0$ $(*)$. Phương trình $(1)$ tương đương với

$$x^4 + x^2 + \frac{1}{4} - \left(2x^3 + x^2 + 2 - \sqrt{2x^3 + x^2 + 2} + \frac{1}{4}\right) = 0$$

$$\Leftrightarrow \left(x^2 + \frac{1}{2}\right)^2 - \left(\sqrt{2x^3 + x^2 + 2} - \frac{1}{2}\right)^2 = 0$$

$$\Leftrightarrow \left(\sqrt{2x^3 + x^2 + 2} + x^2\right)\left(x^2 + 1 - \sqrt{2x^3 + x^2 + 2}\right) = 0 \quad (2).$$

Nhận thấy $\sqrt{2x^3 + x^2 + 2} \ge 0$, $x^2 \ge 0$ và không đồng thời xảy ra dấu bằng nên $\sqrt{2x^3 + x^2 + 2} + x^2 > 0$.

Suy ra $(2) \Leftrightarrow x^2 + 1 - \sqrt{2x^3 + x^2 + 2} = 0 \Leftrightarrow x^2 + 1 = \sqrt{2x^3 + x^2 + 2}$

$$\Leftrightarrow x^4 + 2x^2 + 1 = 2x^3 + x^2 + 2 \Leftrightarrow (x^2 - x - 1)(x^2 - x + 1) = 0 \Leftrightarrow x^2 - x - 1 = 0$$

(do $x^2 - x + 1 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$) $\Leftrightarrow x = \dfrac{1 \pm \sqrt{5}}{2}$ (thỏa mãn $(*)$).

Vậy phương trình $(1)$ có hai nghiệm là $x = \dfrac{1 \pm \sqrt{5}}{2}$.

*Cách 2.* Ta có $(1) \Leftrightarrow x^4 + x^2 = 2x^3 + x^2 + 2 - \sqrt{2x^3 + x^2 + 2}$. Đặt $a = x^2$, $b = \sqrt{2x^3 + x^2 + 2}$ ($a \ge 0, b \ge 0$), ta có $a^2 + a = b^2 - b \Leftrightarrow (a + b)(a - b + 1) = 0$.

- TH1: $a + b = 0$ mà $a \ge 0, b \ge 0$ nên $a = b = 0$ (điều này vô lí, vì không có $x$ nào thỏa mãn).
- TH2: $a - b + 1 = 0 \Leftrightarrow x^2 + 1 - \sqrt{2x^3 + x^2 + 2} = 0$ $(3)$, đến đây giải tiếp như cách 1. $\square$

*Nhận xét.* Mấu chốt để giải phương trình này là biến đổi dẫn đến giải phương trình $(3)$. Hầu hết các bạn tham gia đều giải theo một trong hai cách trên. *(Tuyên dương các bạn có lời giải tốt từ Hà Nội, Bắc Ninh, Phú Thọ, Vĩnh Phúc, Hải Dương, Nghệ An, Thanh Hóa, Quảng Ngãi, Đồng Tháp, Kon Tum, Bình Định, Phú Yên).*

*PHẠM THỊ BẠCH NGỌC*

---

## Bài T6/467
Cho ba số thực $x, y, z$ thỏa mãn các điều kiện: $x + y + z = 3$ và $xy + yz + zx = -9$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $xyz$.

**Lời giải.**

*Cách 1.* Ta có $\begin{cases} x + y + z = 3 \\ xy + yz + zx = -9 \end{cases} \Leftrightarrow \begin{cases} y + z = 3 - x \\ yz = -9 - x(3 - x) = x^2 - 3x - 9. \end{cases}$

Do đó $y$ và $z$ là nghiệm phương trình:

$$t^2 - (3 - x)t + x^2 - 3x - 9 = 0 \quad (1).$$

$(1)$ có $2$ nghiệm $\Delta \ge 0 \Leftrightarrow (3 - x)^2 - 4(x^2 - 3x - 9) \ge 0 \Leftrightarrow -x^2 + 2x + 15 \ge 0 \Leftrightarrow -3 \le x \le 5$ $(2)$.

Ta có $xyz = x(x^2 - 3x - 9) = x^3 - 3x^2 - 9x$. Xét hàm $f(x) = x^3 - 3x^2 - 9x$ trên đoạn $[-3; 5]$, có:

$$f'(x) = 3x^2 - 6x - 9, \quad f'(x) = 0 \Leftrightarrow \left[\begin{array}{l} x = -1 \\ x = 3. \end{array}\right.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-t6-467-bbt.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) = x³ − 3x² − 9x trên [−3; 5]">
  <figcaption>Bảng biến thiên của $f(x)$ trên $[-3; 5]$</figcaption>
</figure>

Từ BBT ta nhận được:

- $\max_{[-3; 5]} f(x) = 5$ đạt được khi $x = -1$ hoặc $x = 5$:
  - Với $x = -1$, từ $(1) \Rightarrow \left[\begin{array}{l} t_1 = -1 \\ t_2 = 5 \end{array}\right. \Rightarrow \left[\begin{array}{l} (y; z) = (-1; 5) \\ (y; z) = (5; -1). \end{array}\right.$
  - Với $x = 5$, từ $(1) \Rightarrow t_1 = t_2 = -1 \Rightarrow (y; z) = (-1; -1)$.
- $\min_{[-3; 5]} f(x) = -27$ đạt được khi $x = -3$ hoặc $x = 3$:
  - Với $x = -3$, từ $(1) \Rightarrow t_1 = t_2 = 3 \Rightarrow (y; z) = (3; 3)$.
  - Với $x = 3$, từ $(1) \Rightarrow \left[\begin{array}{l} t_1 = -3 \\ t_2 = 3 \end{array}\right. \Rightarrow \left[\begin{array}{l} (y; z) = (-3; 3) \\ (y; z) = (3; -3). \end{array}\right.$

*Kết luận:* $\max(xyz) = 5$ khi $(x; y; z) = (-1; -1; 5)$ và các hoán vị; $\min(xyz) = -27$ khi $(x; y; z) = (-3; 3; 3)$ và các hoán vị.

*Cách 2.* Đặt $f = xyz$, khi đó $\begin{cases} x + y + z = 3 \\ xy + yz + zx = -9 \\ xyz = f. \end{cases}$ Do vậy $x, y, z$ là $3$ nghiệm của PT: $t^3 - 3t^2 - 9t - f = 0$ $(3)$. Đặt $t = u + 1$ thì $(3)$ được đưa về dạng $u^3 - 12u - f - 11 = 0$ $(4)$.

Do $x, y, z$ là các số thực nên $(4)$ phải có $3$ nghiệm thực, điều này tương đương với

$$\frac{(-f - 11)^2}{4} + \frac{(-12)^3}{27} \le 0 \quad (5) \Leftrightarrow -27 \le f \le 5.$$

- $f = 5 \Leftrightarrow x, y, z$ là các nghiệm của PT $t^3 - 3t^2 - 9t - 5 = 0 \Leftrightarrow (x; y; z) = (-1; -1; 5)$ và các hoán vị.
- $f = -27 \Leftrightarrow x, y, z$ là các nghiệm của PT $t^3 - 3t^2 - 9t + 27 = 0 \Leftrightarrow (x; y; z) = (-3; 3; 3)$ và các hoán vị. $\square$

*Nhận xét.* 1) Không dùng định lý Viète đảo, có thể có $(2)$ bằng cách sử dụng BĐT $(y + z)^2 \ge 4yz$.
2) Để có BĐT $(5)$ ở Cách 2, ta đã sử dụng cách giải PT bậc ba bằng công thức Cardano: xét $x^3 + ax^2 + bx + c = 0$, đặt $x = y - \dfrac{a}{3}$ đưa về $y^3 + py + q = 0$ $(*)$, đặt $\Delta = \dfrac{q^2}{4} + \dfrac{p^3}{27}$. Nếu $\Delta > 0$ thì $(*)$ có một nghiệm thực và hai nghiệm phức liên hợp; nếu $\Delta = 0$ thì $(*)$ có ba nghiệm thực (một nghiệm đơn và một nghiệm kép); nếu $\Delta < 0$ thì $(*)$ có ba nghiệm thực phân biệt.
3) Rất đông các bạn tham gia giải bài này, đa số giải theo cách 1, có ba bạn giải theo cách 2. *(Nhiều bạn trên cả nước có lời giải ngắn gọn).*

*TRẦN HỮU NAM*

---

## Bài T7/467
Cho ba số thực $x, y, z$ thỏa mãn điều kiện $x^2 + y^2 + z^2 = 1$. Tìm giá trị lớn nhất của biểu thức $P = (x^2 - yz)(y^2 - zx)(z^2 - xy)$.

**Lời giải.** Theo nguyên lý Dirichlet trong ba số $x^2 - yz$, $y^2 - zx$, $z^2 - xy$ luôn tồn tại hai số có tích không âm, không mất tính tổng quát giả sử là $(y^2 - zx)(z^2 - xy) \ge 0$. Xét hai trường hợp:

- **TH1:** $x^2 - yz \le 0$. Khi đó $P \le 0$.
- **TH2:** $x^2 - yz > 0$.
  - Với $y^2 - zx \ge 0, z^2 - xy \ge 0$, theo BĐT Cauchy ta có:

$$P \le \frac{(x^2 - yz + y^2 - zx + z^2 - xy)^3}{27}.$$

Mặt khác $x^2 + y^2 + z^2 - xy - yz - zx = \dfrac{3(x^2 + y^2 + z^2)}{2} - \dfrac{(x + y + z)^2}{2} \le \dfrac{3(x^2 + y^2 + z^2)}{2} = \dfrac{3}{2}$.

Do đó $P \le \dfrac{1}{8}$. Với $(x, y, z) = \left(-\dfrac{1}{\sqrt{2}}, 0, \dfrac{1}{\sqrt{2}}\right)$ thì dấu đẳng thức xảy ra.

  - Với $y^2 - zx \le 0, z^2 - xy \le 0$, theo BĐT Cauchy ta có:

$$P = (x^2 - yz)(zx - y^2)(xy - z^2) \le \frac{(x^2 + xz + xy - y^2 - z^2 - yz)^3}{27}.$$

Mặt khác $x^2 + xz + xy - y^2 - z^2 - yz = \dfrac{3x^2 - y^2 - z^2}{2} - \dfrac{(y + z - x)^2}{2} \le \dfrac{3x^2}{2} \le \dfrac{3(x^2 + y^2 + z^2)}{2} = \dfrac{3}{2}$.

Do đó $P \le \dfrac{1}{8}$. Dễ thấy trường hợp này đẳng thức không xảy ra.

*Kết luận:* Vậy $\max P = \dfrac{1}{8}$. $\square$

*Nhận xét.* 1) Khi $(x, y, z) = \left(\dfrac{1}{\sqrt{2}}, 0, -\dfrac{1}{\sqrt{2}}\right)$ thì $P = \dfrac{1}{8}$, do đó nếu chứng minh được $P = (x^2 - yz)(y^2 - zx)(z^2 - xy) \le \dfrac{1}{8}(x^2 + y^2 + z^2)^3$ $(*)$ thì $\dfrac{1}{8}$ là giá trị lớn nhất cần tìm. Một số bạn đưa về khảo sát hàm số cũng cho kết quả đúng.
2) Nhiều bạn mắc lỗi khi lập luận *"trong ba số $x^2 - yz, y^2 - zx, z^2 - xy$ có ít nhất hai số cùng dấu"* (số $0$ là không có dấu). *(Nhiều bạn ở Hà Nội, Hưng Yên, Thanh Hóa, Nghệ An, Quảng Nam, Long An, Phú Yên có lời giải ngắn gọn).*

*TH&amp;TT*

---

## Bài T8/467
Gọi $p, R$ lần lượt là nửa chu vi và bán kính đường tròn ngoại tiếp tam giác $ABC$. Chứng minh rằng

$$\left(\frac{p}{3R}\right)^2 + \left(\frac{3R}{p}\right)^2 \ge \frac{25}{12}.$$

Đẳng thức xảy ra khi nào?

**Lời giải.** Sử dụng định lý sin cho tam giác $ABC$ và bất đẳng thức quen thuộc $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$, ta có:

$$p = R(\sin A + \sin B + \sin C) \le \frac{3R\sqrt{3}}{2} \Rightarrow \frac{3R}{p} \ge \frac{2}{\sqrt{3}} \quad (*).$$

Áp dụng bất đẳng thức Cauchy cho hai số dương và kết hợp với kết quả $(*)$ ta thu được

$$\left(\frac{p}{3R}\right)^2 + \left(\frac{3R}{p}\right)^2 = \left(\frac{p}{3R}\right)^2 + \frac{9}{16}\left(\frac{3R}{p}\right)^2 + \frac{7}{16}\left(\frac{3R}{p}\right)^2 \ge 2\sqrt{\left(\frac{p}{3R}\right)^2 \cdot \frac{9}{16}\left(\frac{3R}{p}\right)^2} + \frac{7}{16}\cdot \frac{4}{3} = \frac{25}{12} \text{ (đpcm)}.$$

Đẳng thức xảy ra khi $\triangle ABC$ đều. $\square$

*Nhận xét.* Rất nhiều bạn tham gia giải bài toán này, tất cả đều giải đúng. *(Nhiều bạn trên cả nước có lời giải gọn).*

*HỒ QUANG VINH*

---

## Bài T9/467
Tìm tất cả các số thực $k > -2$ sao cho

$$\frac{x}{x + y + kz} + \frac{y}{y + z + kx} + \frac{z}{z + x + ky} \ge \frac{3}{k + 2}$$

với mọi $x, y, z$ không âm và các biểu thức đều có nghĩa.

**Lời giải.** Cho $x = 0, y = 1, z = 2$ bất đẳng thức (BĐT) của bài toán trở thành

$$\frac{1}{3} + \frac{2}{2 + k} \ge \frac{3}{k + 2}.$$

Do đó nếu số $k$ thỏa mãn bài toán thì $k \ge 1$.

Ta sẽ chứng minh với mọi $x, y, z$ là các số thực không âm, không đồng thời bằng $0$ và $k$ là số thực, $k \ge 1$ thì

$$A = \frac{x}{x + y + kz} + \frac{y}{y + z + kx} + \frac{z}{z + x + ky} \ge \frac{3}{k + 2}.$$

Thật vậy áp dụng BĐT Schwarz, ta có:

$$A = \frac{x^2}{x^2 + xy + kzx} + \frac{y^2}{y^2 + yz + kxy} + \frac{z^2}{z^2 + xz + kyz} \ge \frac{(x + y + z)^2}{F},$$

trong đó

$$F = (x^2 + xy + kzx) + (y^2 + yz + kxy) + (z^2 + zx + kyz) = (x^2 + y^2 + z^2) + (k + 1)(xy + yz + zx)$$

$$= (x + y + z)^2 + (k - 1)(xy + yz + zx) \le (x + y + z)^2 + \frac{k - 1}{3}(x + y + z)^2 = \frac{k + 2}{3}(x + y + z)^2$$

(do $(x + y + z)^2 - 3(xy + yz + zx) = x^2 + y^2 + z^2 - xy - yz - zx = \dfrac{1}{2}\big((x - y)^2 + (y - z)^2 + (z - x)^2\big) \ge 0$).

Suy ra $A \ge \dfrac{(x + y + z)^2}{\dfrac{k + 2}{3}(x + y + z)^2} = \dfrac{3}{k + 2}$. Đẳng thức xảy ra khi và chỉ khi $x = y = z$ là số thực dương.

Vậy các số thực $k \ge 1$ là tất cả các số $k$ thỏa mãn bài toán. $\square$

*Nhận xét.* Đây là bài toán BĐT cơ bản, không quá khó. *(Nhiều bạn học sinh lớp 9, lớp 10 trên cả nước có lời giải tốt).*

*NGUYỄN MINH ĐỨC*

---

## Bài T10/467
Tìm tất cả các số tự nhiên $x$ và $y$ thỏa mãn $(\sqrt{x} - 1)(\sqrt{y} - 1) = 2017$ $(1)$.

**Lời giải.** *(Theo bạn Dương Gia Huy, 10 Toán, THPT chuyên Hùng Vương, Phú Thọ)*

$$(\sqrt{x} - 1)(\sqrt{y} - 1) = 2017 \Leftrightarrow \sqrt{xy} - \sqrt{x} - \sqrt{y} = 2016 \quad (2)$$

$$\Leftrightarrow \sqrt{xy} - 2016 = \sqrt{x} + \sqrt{y} \Rightarrow xy + 2016^2 - 4032\sqrt{xy} = x + y$$

$$\Leftrightarrow \sqrt{xy} = \frac{xy + 2016^2 - x - y}{4032} \in \mathbb{Q} \Rightarrow \sqrt{xy} = k \in \mathbb{N}^*$$

*(ghi chú: trong bản in có lỗi đánh máy $4034$ thay vì $4032 = 2 \cdot 2016$, lập luận tính hữu tỷ không đổi)*.

Thay vào $(2)$ ta được $k - \sqrt{x} - \sqrt{y} = 2016 \Leftrightarrow k - 2016 - \sqrt{x} = \sqrt{y}$

$$\Rightarrow (k - 2016)^2 + x - 2(k - 2016)\sqrt{x} = y \Leftrightarrow \sqrt{x} = \frac{(k - 2016)^2 + x - y}{2(k - 2016)} \in \mathbb{Q} \Rightarrow \sqrt{x} = a \in \mathbb{N}^*.$$

Tương tự $\sqrt{y} = b \in \mathbb{N}^*$. Thay vào $(1)$ ta được $(a - 1)(b - 1) = 2017$. Vì $2017$ là số nguyên tố nên ta có

$$\begin{cases} a - 1 = 1 \\ b - 1 = 2017 \end{cases} \text{ hoặc } \begin{cases} a - 1 = 2017 \\ b - 1 = 1 \end{cases} \Leftrightarrow \begin{cases} x = a^2 = 4 \\ y = b^2 = 2018^2 \end{cases} \text{ hoặc } \begin{cases} x = 2018^2 \\ y = 4. \end{cases}$$

Các cặp số $x, y$ tìm được thỏa mãn bài toán. $\square$

*Nhận xét.* Đây là bài toán tương đối dễ với việc sử dụng kết quả quen biết là: Nếu $x \in \mathbb{N}, \sqrt{x} \in \mathbb{Q}$ thì $\sqrt{x} \in \mathbb{N}$. *(Các bạn có lời giải tốt đến từ Quảng Nam, Thái Bình, Nghệ An, Nam Định, Thanh Hóa, Hà Nội, Tây Ninh).*

*ĐẶNG HÙNG THẮNG*

---

## Bài T11/467
Cho dãy số $(x_n)$ xác định bởi: $x_1 = 1$; $x_{n+1} = \dfrac{n + 1}{n + 2}x_n + n^2$ $(1)$, với $n = 1, 2, \dots$. Tìm giới hạn $\displaystyle\lim_{n \to +\infty}\left(\frac{\sqrt[3]{x_n}}{n + 1}\right)$.

**Lời giải.** *(Theo đa số các bạn)* Viết lại $(1)$ dưới dạng $x_1 = 1$, $x_{k+1} = \dfrac{k + 1}{k + 2}x_k + k^2$ với $k = 1, 2, \dots$ hay

$$(k + 2)x_{k+1} - (k + 1)x_k = k^3 + 2k^2 \quad \text{với } k = 1, 2, \dots$$

Lấy tổng theo $k$ từ $1$ đến $n$, ta thu được

$$\sum_{k=1}^{n}\left[(k + 2)x_{k+1} - (k + 1)x_k\right] = \sum_{k=1}^{n}(k^3 + 2k^2) \quad (2).$$

Để ý rằng $\displaystyle\sum_{k=1}^{n}(k + 2)x_{k+1} = \sum_{j=2}^{n+1}(j + 1)x_j = \sum_{k=2}^{n+1}(k + 1)x_k$ và $\displaystyle\sum_{k=1}^{n}(k^3 + 2k^2) = \left(\frac{n(n + 1)}{2}\right)^2 + 2\frac{n(n + 1)(2n + 1)}{6}$, nên từ $(2)$, suy ra

$$(n + 2)x_{n+1} - 2x_1 = \left(\frac{n(n + 1)}{2}\right)^2 + 2\frac{n(n + 1)(2n + 1)}{6}$$

hay $x_{n+1} = \dfrac{3n^4 + 14n^3 + 15n^2 + 4n + 24}{12(n + 2)}$.

Từ đây suy ra $\displaystyle\lim_{n \to +\infty}\frac{x_{n+1}}{(n + 2)^3} = \frac{1}{4}$, hay $\displaystyle\lim_{n \to +\infty}\frac{x_n}{(n + 1)^3} = \frac{1}{4}$.

Suy ra $\displaystyle\lim_{n \to +\infty}\left(\frac{\sqrt[3]{x_n}}{n + 1}\right) = \frac{1}{\sqrt[3]{4}}$. $\square$

*Nhận xét.* Đây là dạng toán cơ bản về dãy số nên có nhiều bạn gửi bài về tòa soạn. Đa số các bạn đều tìm biểu thức tường minh của dãy $x_n$ rồi sau đó tìm giới hạn. *(Rất nhiều bạn trên cả nước có lời giải đúng).*

*NGUYỄN VĂN MẬU*

---

## Bài T12/467
Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ với các đường cao $AD, BE, CF$. Đường thẳng $AO$ cắt $BC$ tại $A'$. Gọi $M$ là trung điểm của $BC$ và $S$ là giao điểm của hai tiếp tuyến tại $B$ và $C$ của đường tròn $(O)$. Đường thẳng $EF$ cắt $SD, SA'$ tương ứng tại $I, J$. Chứng minh rằng đường tròn ngoại tiếp $\triangle IJM$ tiếp xúc với $BC$ tại $M$.

**Lời giải.** *(Theo bạn Phùng Văn Nam, 10T1, THPT chuyên Vĩnh Phúc, TP Vĩnh Yên, Vĩnh Phúc)*

Ta cần có một bổ đề.

**Bổ đề.** Cho tam giác $ABC$. Điểm $P$ thuộc phân giác của góc $\widehat{BAC}$. $E, F$ theo thứ tự là hình chiếu của $P$ trên $AB, AC$. $Q$ là giao điểm của đường thẳng qua $P$ vuông góc với $BC$ và $EF$. Khi đó $AQ$ đi qua trung điểm của $BC$.

*Chứng minh.* Gọi $M$ là giao điểm của $AQ$ và $BC$; $R, S$ theo thứ tự là giao điểm của $AB, AC$ và đường thẳng qua $Q$ vuông góc với $PQ$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-t12-467-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề bài T12/467">
  <figcaption>Hình 1</figcaption>
</figure>

Dễ thấy $(EP, ER) \equiv \dfrac{\pi}{2} \equiv (QP, QR) \pmod\pi$; $(FP, FS) \equiv \dfrac{\pi}{2} \equiv (QP, QS) \pmod\pi$; $(EA, EP) \equiv \dfrac{\pi}{2} \equiv (FA, FP) \pmod\pi$.

Do đó các bộ bốn điểm $(P, Q, R, E)$, $(P, Q, S, F)$ và $(P, A, E, F)$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $AP$ là phân giác của góc $\widehat{BAC}$, suy ra

$$(RS, RP) \equiv (RQ, RP) \equiv (EQ, EP) \equiv (EF, EP) \equiv (AF, AP) \pmod\pi \equiv (AP, AE) \equiv (FP, FE) \equiv (FP, FQ) \equiv (SP, SQ) \equiv (SP, SR) \pmod\pi.$$

Kết hợp với $PQ \perp RS$, suy ra $QR = QS$. Kết hợp với $BC \perp PQ \perp RS$, theo định lí Thales, suy ra $MB = MC$.

*Trở lại giải bài toán T12/467.* Bỏ qua trường hợp đơn giản: $AB = AC$. Gọi $K, L, T$ theo thứ tự là giao điểm của $SB, SC, BC$ với $EF$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-t12-467-h2.svg' | relative_url }}" alt="Hình 2 — Bài T12/467">
  <figcaption>Hình 2</figcaption>
</figure>

Dễ thấy $SO$ là phân giác của góc $\widehat{KSL}$, $B, C$ theo thứ tự là hình chiếu của $O$ trên $SK, SL$ và $OA' \perp KL$. Do đó, theo bổ đề trên, $JK = JL$.

Dễ thấy $(TJKI) = S(TJKI) = S(TDBC) = (TDBC) = -1$. Vậy, theo hệ thức Maclaurin

$$\overline{TI}\cdot \overline{TJ} = \overline{TK}\cdot \overline{TL} \quad (1).$$

Vì $\widehat{BFC} = 90^\circ$ và $MB = MC$ nên $MB = MF$. Vì $BK$ tiếp xúc với $(O)$ và bốn điểm $B, C, E, F$ cùng thuộc một đường tròn nên

$$(BK, BF) \equiv (BK, BA) \equiv (CB, CA) \equiv (CB, CE) \equiv (FB, FE) \equiv (FB, FK) \pmod\pi.$$

Do đó $KB = KF$. Vậy $MK \perp BF$. Kết hợp với $CF \perp BF$, suy ra $MK \parallel CF$. Tương tự $ML \parallel BE$.

Vậy $(MB, MK) \equiv (CB, CF) \pmod\pi$ (vì $MB \equiv CB; MK \parallel CF$) $\equiv (EB, EF) \pmod\pi$ (vì $B, C, E, F$ cùng thuộc một đường tròn) $\equiv (LM, LK) \pmod\pi$ (vì $EB \parallel LM; EF \equiv LK$).

Điều đó có nghĩa là $BC$ tiếp xúc với đường tròn ngoại tiếp tam giác $MKL$. Do đó $\overline{TK}\cdot \overline{TL} = TM^2$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\overline{TI}\cdot \overline{TJ} = \overline{TM}^2$. Nói cách khác đường tròn ngoại tiếp tam giác $IJM$ tiếp xúc với $BC$ tại $M$. $\square$

*Nhận xét.* Ngoài bạn *Nam*, chỉ có sáu bạn tham gia giải bài toán này *(đến từ Phú Thọ, Thái Bình, Thanh Hóa, Nghệ An, Hà Nội)*. Tất cả các bạn đều không khắc phục được tình trạng phép chứng minh phụ thuộc hình vẽ.

*NGUYỄN MINH HÀ*

---

## Bài L1/467
Cho mạch điện như hình vẽ, dài vô hạn về hai phía. Mỗi đoạn nối là một điện trở đơn vị $r$. Tính điện trở tương đương $R_{AB}$ của toàn mạch?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-l1-467-de.svg' | relative_url }}" alt="Mạch điện vô hạn hai phía Bài L1/467">
  <figcaption>Mạch điện Bài L1/467</figcaption>
</figure>

**Lời giải.** Có thể mô tả đoạn mạch đã cho tương đương với đoạn mạch dưới đây:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-l1-467-td1.svg' | relative_url }}" alt="Mạch điện tương đương bước 1 Bài L1/467">
  <figcaption>Sơ đồ tương đương 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/gbkt-l1-467-td2.svg' | relative_url }}" alt="Mạch điện tương đương bước 2 (gập đôi) Bài L1/467">
  <figcaption>Sơ đồ tương đương 2</figcaption>
</figure>

Từ hình vẽ, dễ thấy:

$$R_{n+1} = 2\frac{r}{2} + \left(\frac{3}{r} + \frac{1}{R_n}\right)^{-1} = \frac{4rR_n + r^2}{3R_n + r} \quad (*).$$

Khi $n \to \infty \Rightarrow R_n = R_{n+1} = R_{ab} = X$.

Từ $(*)$ suy ra: $3X^2 - 3rX - r^2 = 0 \Rightarrow R_{ab} = X = \left(\dfrac{3 + \sqrt{21}}{6}\right)r$.

Suy ra: $R_{AB} = \left(\dfrac{3}{2r} + \dfrac{1}{R_{ab}}\right)^{-1} = \dfrac{2\sqrt{21}}{21}r$. $\square$

*Nhận xét.* Chúc mừng bạn duy nhất có lời giải đúng: *Nguyễn Công Khải*, 9A2, THCS Tây Vinh, H. Tây Sơn, Bình Định.

*ĐINH THỊ THÁI QUỲNH*

---

## Bài L2/467
Một tế bào quang điện chân không có anôt và catôt là các tấm kim loại phẳng song song với nhau, công thoát êlectron của vật liệu làm catôt là $A = 2{,}4 \cdot 10^{-19}\text{ J}$. Một chùm sáng đơn sắc có bước sóng $\lambda$ được hội tụ trên bề mặt của catôt. Đặt vào tế bào quang điện một hiệu điện thế không đổi $U = 3\text{ V}$. Khi mắc anôt với cực dương của nguồn điện, còn catôt nối với cực âm thì đường kính của vết do các êlectron tạo ra trên bề mặt anôt là $d_1$. Nhưng nếu mắc ngược lại, anôt với cực âm còn catôt nối với cực dương của nguồn điện thì đường kính của vết là $d_2 = \dfrac{d_1}{3}$. Tính bước sóng $\lambda$. Biết khoảng cách giữa anôt và catôt là $d = 1\text{ cm}$, tính $d_2$.

**Lời giải.** Động năng cực đại của quang electron khi rời khỏi catot được xác định theo hệ thức Anh-xtanh:

$$W_d = \frac{mv_0^2}{2} = \frac{hc}{\lambda} - A.$$

Các electron bay ra gần như song song với catot sẽ đến anot ở vị trí xa nhất, ta có:

$$d_1 = 2v_0 t = 2v_0\sqrt{\frac{2d}{a}} = 2v_0\sqrt{\frac{2md^2}{eU}} \quad \text{hay} \quad d_1 = 4d\sqrt{\frac{W_d}{eU}} \quad (1).$$

Khi anot nối với cực âm của nguồn, chọn trục $Oy$ vuông góc với các tấm kim loại. Ta có:

$$W_{dy} = \frac{mv_{0y}^2}{2} = eU \Rightarrow W_{dx} = \frac{mv_{0x}^2}{2} = W_d - eU.$$

Do đó:

$$d_2 = 2v_{0x} t = 2v_{0x}\left(\frac{v_{0y}}{a}\right) = 2v_{0x}v_{0y}\frac{md}{eU} = 4d\sqrt{\frac{W_d - eU}{eU}}.$$

Theo đề bài: $d_2 = \dfrac{1}{3}d_1$ *(trong lời giải in nhầm $4/3$, kết quả $W_d = \dfrac{9eU}{8}$ ứng đúng với $d_2 = \dfrac{d_1}{3}$)* suy ra:

$$W_d = \frac{9eU}{8} = \frac{hc}{\lambda} - A \Rightarrow \lambda = \frac{8hc}{9eU + 8A}.$$

Thay số ta được $\lambda = 254\text{ nm}$ *(bản in ghi nhầm $2{,}54\text{ nm}$)*; $d_2 = 1{,}41\text{ cm}$. $\square$

*Nhận xét.* Rất tiếc không có bạn nào tham gia giải bài lý này.

*NGUYỄN XUÂN QUANG*
