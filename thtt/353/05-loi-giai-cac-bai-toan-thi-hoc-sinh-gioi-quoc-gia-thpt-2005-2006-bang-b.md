---
layout: thtt_article
title: "Lời giải các bài toán thi học sinh giỏi Quốc gia THPT năm học 2005–2006 (Bảng B)"
slug: "05-loi-giai-cac-bai-toan-thi-hoc-sinh-gioi-quoc-gia-thpt-2005-2006-bang-b"
section: "Thi Học sinh giỏi Quốc gia"
author: "Vũ Đình Hòa (GV Trường ĐHSP Hà Nội)"
issue: 353
month: "11"
year: 2006
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/353/05-loi-giai-cac-bai-toan-thi-hoc-sinh-gioi-quoc-gia-thpt-2005-2006-bang-b/
---

## Ngày thứ nhất

### Bài 1

*Giải hệ phương trình sau:*

$$\begin{cases} x^3 + 3x^2 + 2x - 5 = y \\ y^3 + 3y^2 + 2y - 5 = z \\ z^3 + 3z^2 + 2z - 5 = x. \end{cases}$$

**Lời giải.** Giả sử $x = \max\{x, y, z\}$. Xét hai trường hợp:

1. $x \ge y \ge z$. Từ hệ trên ta có:

$$\begin{cases} x^3 + 3x^2 + 2x - 5 \le x \\ z^3 + 3z^2 + 2z - 5 \ge z \end{cases} \implies \begin{cases} (x - 1)((x + 2)^2 + 1) \le 0 \\ (z - 1)((z + 2)^2 + 1) \ge 0 \end{cases} \implies \begin{cases} x \le 1 \\ 1 \le z. \end{cases}$$

2. $x \ge z \ge y$. Từ hệ trên ta có:

$$\begin{cases} x^3 + 3x^2 + 2x - 5 \le x \\ y^3 + 3y^2 + 2y - 5 \ge y \end{cases} \implies \begin{cases} (x - 1)((x + 2)^2 + 1) \le 0 \\ (y - 1)((y + 2)^2 + 1) \ge 0 \end{cases} \implies \begin{cases} x \le 1 \\ 1 \le y. \end{cases}$$

Cả hai trường hợp đều cho $x = y = z = 1$. Thử lại, ta thấy $x = y = z = 1$ là nghiệm của hệ phương trình. Tóm lại hệ đã cho có nghiệm duy nhất $x = y = z = 1$.

### Bài 2

*Cho hình thang cân $ABCD$ có $CD$ là đáy lớn. Xét một điểm $M$ di động trên đường thẳng $CD$ sao cho $M$ không trùng với $C$ và với $D$. Gọi $N$ là giao điểm thứ hai khác $M$ của đường tròn $(BCM)$ và đường tròn $(DAM)$. Chứng minh rằng:*
1. *Điểm $N$ di động trên một đường tròn cố định;*
2. *Đường thẳng $MN$ luôn đi qua một điểm cố định.*
*(($(XYZ)$ kí hiệu đường tròn đi qua ba điểm $X, Y, Z$))*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/hsgqg-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình thang cân ABCD và hai đường tròn (DAM), (BCM)">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.**

1. Nếu $M$ nằm trên cạnh $CD$ thì $N$ nằm cùng phía với $M$ đối với đường thẳng $AB$. Sử dụng các tứ giác nội tiếp $ANMD$ và $BNMC$ (h. 1), ta có $\widehat{ANM} = \pi - \widehat{D}$, $\widehat{BNM} = \pi - \widehat{C}$, cho nên $\widehat{ANB} = \widehat{C} + \widehat{D}$.

Nếu $M$ nằm ngoài cạnh $CD$ thì $N$ nằm khác phía với $M$ đối với đường thẳng $AB$. Tương tự trên, ta có $\widehat{ANB} = \pi - (\widehat{C} + \widehat{D})$. Vậy $N$ nằm trên đường tròn cố định đi qua $A, B$.

2. Gọi $P$ là giao điểm hai cạnh bên của hình thang cân $ABCD$ thì $PA \cdot PD = PB \cdot PC$. Vậy $P$ nằm trên trục đẳng phương của hai đường tròn $(AMD)$ và $(BMC)$, nghĩa là $P$ nằm trên $MN$.

### Bài 3

*Một đơn vị kiểm lâm muốn lập lịch đi tuần tra rừng cho cả năm 2006 với các yêu cầu sau:*
- *i) Số ngày đi tuần tra trong năm nhiều hơn một nửa tổng số ngày của năm;*
- *ii) Không có hai ngày đi tuần tra nào cách nhau đúng một tuần lễ.*

1. *Chứng minh rằng có thể lập được lịch đi tuần tra rừng thỏa mãn các yêu cầu nêu trên, biết rằng năm 2006 có 365 ngày;*
2. *Hỏi có thể lập được tất cả bao nhiêu lịch đi tuần tra rừng như vậy?*

**Lời giải.** Đánh số ngày của năm 2006 bởi $1, 2, \dots, 365$. Xét lịch tuần tra sau: *tuần tra vào những ngày $m$ mà $m \equiv 0, 1, 2, 3, 4, 5, 6 \pmod{14}$.* Tổng số những ngày này là $183$. Con số này vượt quá nửa tổng số ngày của năm, nên phương án tuần tra đó đáp ứng các yêu cầu của bài toán.

Kí hiệu $A_i := \{m \le 365 : m \equiv i \pmod 7\}$. Ta có $|A_1| = 53$, $|A_i| = 52$ cho mọi $i \ne 1$. Như vậy số ngày tuần tra trong $A_1$ không quá $27$, số ngày tuần tra trong $A_i$ còn lại không quá $26$, và tổng số ngày tuần tra không vượt quá $6 \times 26 + 27 = 183$. Vậy mỗi lịch tuần tra thỏa mãn yêu cầu đầu bài phải có $183$ ngày.

Bây giờ ta xác định số các tập hợp $183$ ngày thỏa mãn yêu cầu đầu bài. Số cách chọn các ngày trong $A_1$ được xác định duy nhất (chỉ gồm các ngày dạng $14k + 1$). Và với mỗi $i \ne 1$ có đúng $27$ cách chọn $26$ ngày trong $A_i$ không thuộc vào hai tuần liên tiếp nhau, đặc trưng bởi dãy $\underbrace{(0, 0, \dots, 0, 1, \dots, 1)}_{26}$ (trong đó tại vị trí $0$ là các ngày dạng $14k + i$ và tại vị trí $1$ là các ngày dạng $14k + 7 + i$). Như vậy, có thể lập được tất cả $27^6$ lịch tuần tra khác nhau thỏa mãn yêu cầu đầu bài.

## Ngày thứ hai

### Bài 4

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn tâm $O$ và có $BC > AB > AC$. Đường thẳng $OA$ cắt đường thẳng $BC$ tại điểm $A_1$; đường thẳng $OB$ cắt đường thẳng $CA$ tại $B_2$. Gọi $B_1, C_1, C_2$ và $A_2$ tương ứng là tâm các đường tròn $(AA_1B), (AA_1C), (BB_2C)$ và $(BB_2A)$. Chứng minh rằng:*
1. *Tam giác $A_1B_1C_1$ đồng dạng với tam giác $A_2B_2C_2$.*
2. *Tam giác $A_1B_1C_1$ bằng tam giác $A_2B_2C_2$ khi và chỉ khi góc $C$ của tam giác $ABC$ bằng $60^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/hsgqg-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác nhọn ABC nội tiếp (O) và hai tam giác A1B1C1, A2B2C2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**

1. Theo định lí sin trong tam giác $AA_1B$ ta có:

$$\frac{AB}{A_1B_1} = 2\sin\widehat{AA_1B} = 2\cos(C - B)$$

(vì $\widehat{AA_1B} = 180^\circ - (\widehat{B} + \widehat{A_1AB}) = 180^\circ - \left(\widehat{B} + \dfrac{180^\circ - 2\widehat{C}}{2}\right) = 90^\circ + (\widehat{C} - \widehat{B})$; do $\widehat{AA_1B} = \widehat{OAC} + \widehat{C} = (90^\circ - \widehat{B}) + \widehat{C} = 90^\circ + \widehat{C} - \widehat{B}$, h. 2).

Và tương tự có $\dfrac{AC}{A_1C_1} = 2\cos(C - B)$, nên

$$\frac{A_1B_1}{A_1C_1} = \frac{AB}{AC}. \qquad (1)$$

Mặt khác:

$$\widehat{B_1A_1C_1} = \widehat{B_1A_1A} + \widehat{C_1A_1A} = (90^\circ - \widehat{B}) + (90^\circ - \widehat{C}) = \widehat{A}. \qquad (2)$$

Từ (1) và (2) suy ra $\triangle A_1B_1C_1 \backsim \triangle ABC$ theo tỉ số $\dfrac{1}{2\cos(C - B)}$ (tỉ số đồng dạng của $\triangle ABC$ với $\triangle A_1B_1C_1$ là $2\cos(C - B)$). Tương tự thì $\triangle A_2B_2C_2 \backsim \triangle ABC$ theo tỉ số $2\cos(A - C)$. Do đó $\triangle A_1B_1C_1 \backsim \triangle A_2B_2C_2$.

2. Cần và đủ để hai tam giác đồng dạng nói trên bằng nhau là tỉ số đồng dạng của nó với tam giác $ABC$ như nhau. Lưu ý $\widehat{A} > \widehat{C} > \widehat{B}$ nên:

$$\cos(\widehat{C} - \widehat{B}) = \cos(\widehat{A} - \widehat{C}) \iff \widehat{A} - \widehat{C} = \widehat{C} - \widehat{B} \iff \widehat{C} = 60^\circ.$$

### Bài 5

*Hãy tìm tất cả các hàm số $f(x)$ xác định, liên tục trên tập số thực $\mathbb{R}$, lấy giá trị trong $\mathbb{R}$ và thỏa mãn điều kiện*

$$f(x - y)f(y - z)f(z - x) + 8 = 0$$

*với mọi $x, y, z$ thuộc $\mathbb{R}$.*

**Lời giải.** Cho $x = \dfrac{t}{2},\; y = -\dfrac{t}{2}$ và $z = 0$, thu được $f(t) \cdot \left[f\left(-\dfrac{t}{2}\right)\right]^2 + 8 = 0$, do đó $f(t) < 0$ với mọi $t$. Vậy có thể đặt $f(x) = -2^{g(x)}$.

Thế vào phương trình hàm đã cho, nhận được:

$$g(x - y) + g(y - z) + g(z - x) = 3.$$

Đặt $u = x - y,\; v = y - z$ thì $z - x = -(u + v)$. Đặt $h(x) = g(x) - 1$, phương trình hàm trên trở thành:

$$h(u) + h(v) = -h(-u - v). \qquad (*)$$

Dễ thấy $h(0) = 0$ (với $u = v = 0$) và $h(x) = -h(-x)$ (với $u = x$ và $v = -x$). Phương trình $(*)$ được viết lại thành $h(u) + h(v) = h(u + v)$.

Phương trình hàm này chính là phương trình hàm Cauchy (cùng tính liên tục). Nghiệm của nó là $h(t) = at$, với $a$ là hằng số thực tùy ý nào đó. Thế ngược trở lại, ta thu được nghiệm của phương trình hàm ban đầu là $f(x) = -2^{ax + 1},\; a \in \mathbb{R}$. Thử lại, thấy hàm số này nghiệm đúng phương trình đã cho.

### Bài 6

*Hãy tìm số thực $k$ lớn nhất sao cho với mọi số thực dương $a, b, c$ thỏa mãn điều kiện $abc = 1$, ta luôn có bất đẳng thức:*

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 3k \ge (k + 1)(a + b + c).$$

**Lời giải.** Giả sử $k$ là số thực thỏa mãn điều kiện đầu bài cho mọi số thực dương $a, b$ và $c$ với $abc = 1$. Khi đó với $a = \dfrac{1}{x^2},\; b = c = x$ thì:

$$x^4 + \frac{2}{x^2} + 3k \ge (k + 1)\left(\frac{1}{x^2} + 2x\right) \implies \frac{x^2 + x + 1}{2x + 1} \ge k.$$

Nhận thấy khi $x \to 0$ thì $k \le 1$. Ta chứng minh số $k = 1$ thỏa mãn đầu bài. Thực vậy, với $a, b, c$ dương và $abc = 1$ ta sẽ chứng minh:

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 3 \ge 2(a + b + c). \qquad (1)$$

Do $abc = 1$, cho nên phải có hai số trong chúng, chẳng hạn $a$ và $b$, cùng lớn hơn hoặc cùng nhỏ hơn $1$. Khi đó BĐT (1) biến đổi tương đương được về bất đẳng thức:

$$\left(\frac{1}{a} - \frac{1}{b}\right)^2 + 2(a - 1)(b - 1) + (ab - 1)^2 \ge 0 \qquad (2)$$

bằng cách sử dụng các đẳng thức $\dfrac{2}{ab} = 2c$ (từ $abc = 1$) và $a^2 b^2 = \dfrac{1}{c^2}$. Bất đẳng thức (2) hiển nhiên đúng. Vậy giá trị lớn nhất của $k$ là $k = 1$.
