---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 326)"
slug: "09-giai-bai-ky-truoc-326"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 330
month: "12"
year: 2004
magazine_pages: "14–21, tiếp tr. 25"
pages: "14–21, 25"
lang: vi
permalink: /thtt/330/09-giai-bai-ky-truoc-326/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/326 (Lớp 6)

*Phân tích số $2003^{2004}$ thành tích của hai số tự nhiên $a, b$. Hỏi $a + b$ có chia hết cho $2004$ không?*

**Lời giải.** Vì số $2003$ là số nguyên tố nên nếu $2003^{2004} = a \cdot b$ với $a, b$ là hai số tự nhiên thì mỗi số $a, b$ phải là một lũy thừa của $2003$. Nghĩa là $a = 2003^n$, $b = 2003^m$ với $n, m$ là các số tự nhiên thỏa mãn $n + m = 2004$. Vì tổng của $n$ và $m$ là một số chẵn nên $n, m$ là hai số tự nhiên cùng chẵn hoặc cùng lẻ.

Ta thấy $2003 \cdot 2003 = 2004 \cdot 2002 + 1$ và tích $(2004a + 1)(2004b + 1)$ lại có dạng $2004c + 1$. Từ đó $2003^{2r} = (2004r + 1)^r = 2004k + 1$ còn $2003^{2r+1} = 2004k + 2003$.

- Nếu $n$ và $m$ đều chẵn thì $a + b$ có dạng $(2004r + 1) + (2004s + 1) = 2004(r + s) + 2$ không chia hết cho $2004$.
- Nếu $n$ và $m$ đều lẻ thì $a + b$ có dạng $(2004r + 2003) + (2004s + 2003) = 2004(r + s + 1) + 2002$ không chia hết cho $2004$.

Vậy trong mọi trường hợp số $a + b$ không chia hết cho $2004$. *(Bình luận: NGUYỄN ANH DŨNG)*

### Bài T2/326 (Lớp 7)

*Các số dương $a, b, c, d$ thỏa mãn các điều kiện $\frac{a^4}{b} + \frac{c^4}{d} = \frac{1}{b + d}$ và $a^2 + c^2 = 1$. Chứng minh rằng*

$$\frac{a^{2004}}{b^{1002}} + \frac{c^{2004}}{d^{1002}} = \frac{2}{(b + d)^{1002}}.$$

**Lời giải** *(theo bạn Trần Thị Thanh Thúy, 6B, THCS Đào Duy Từ, Đăk Lăk và Đống Thị Tú Hồng, 7B1, THCS Hương Sơn, Hà Tây)*. Sử dụng giả thiết $a^2 + c^2 = 1$, ta có:

$$\frac{a^4}{b} + \frac{c^4}{d} = \frac{(a^2 + c^2)^2}{b + d},$$

từ đó $(a^4 d + c^4 b)(b + d) = bd(a^2 + c^2)^2$ hay $a^4 d^2 + c^4 b^2 = 2a^2 c^2 bd \Rightarrow (a^2 d - c^2 b)^2 = 0$, do đó $a^2 d = c^2 b \Rightarrow \frac{a^2}{b} = \frac{c^2}{d} = \frac{a^2 + c^2}{b + d} = \frac{1}{b + d}$.

Suy ra $\frac{a^{2004}}{b^{1002}} = \frac{c^{2004}}{d^{1002}} = \frac{1}{(b + d)^{1002}}$. Vậy $\frac{a^{2004}}{b^{1002}} + \frac{c^{2004}}{d^{1002}} = \frac{2}{(b + d)^{1002}}$. *(Bình luận: HỒ QUANG VINH)*

### Bài T3/326

*Tìm số nguyên tố $p$ nhỏ nhất sao cho viết được $p$ thành $10$ tổng dạng*

$$p = x_1^2 + y_1^2 = x_2^2 + 2y_2^2 = x_3^2 + 3y_3^2 = \dots = x_{10}^2 + 10y_{10}^2,$$

*trong đó $x_i, y_i$ ($i = 1, 2, \dots, 10$) là các số nguyên dương.*

**Lời giải.** Dễ thấy $p > 10$.

- Từ $p = x_{10}^2 + 10y_{10}^2$ thì số dư $r$ của $p$ khi chia cho $10$ chính là số dư của $x_{10}^2$ khi chia cho $10$ với $0 \le x_{10} \le 9$, suy ra $r = 0, 1, 4, 5, 6, 9$, nhưng số nguyên tố $p > 10$ nên chỉ có thể $r = 1, 9$ (1).
- Từ $p = x_3^2 + 3y_3^2$ thì số dư của $p > 10$ khi chia cho $3$ chỉ có thể là $1$ (2).
- Từ $p = x_8^2 + 8y_8^2$ thì số dư $s$ của $p$ khi chia cho $8$ chính là số dư của $x_8^2$ khi chia cho $8$, suy ra $s = 0, 1, 4$, nhưng số nguyên tố $p > 10$ nên chỉ có thể $s = 1$ (3).
- Từ (2), (3) suy ra $p - 1$ chia hết cho $3 \cdot 8 = 24$ hay $p - 1 = 24m$. Lại từ (1) suy ra $24m$ khi chia cho $10$ có tận cùng là $0$ hoặc $8$ nên $m$ khi chia cho $10$ có tận cùng là $0, 2$ hoặc $7$, hay $m = 10a + u$ với $u = 0, 2, 7$ (4).
- Từ $p = x_7^2 + 7y_7^2$ thì số dư $t$ của $p$ khi chia cho $7$ là $t = 1, 2, 4$. Do $p - 1 = 24m$ nên $24m$ chia $7$ dư $0, 1, 3$, suy ra $m = 7b + v$ với $v = 0, 1, 5$ (5).

Ta tìm các số $m < 50$ thỏa mãn đồng thời (4) và (5): $m = 7, 12, 22, 40, 42, 47$. Từ $p = 24m + 1$:
- $m = 7 \Rightarrow p = 169 = 13^2$; $m = 12 \Rightarrow p = 289 = 17^2$; $m = 22 \Rightarrow p = 529 = 23^2$; $m = 40 \Rightarrow p = 961 = 31^2$ (đều là hợp số).
- Với $m = 42$ thì $p = 1009$ là số nguyên tố. Ta tìm được:

$$1009 = 15^2 + 28^2 = 19^2 + 2 \cdot 18^2 = 31^2 + 3 \cdot 4^2 = 15^2 + 4 \cdot 14^2 = 17^2 + 5 \cdot 12^2 = 25^2 + 6 \cdot 8^2 = 1^2 + 7 \cdot 12^2 = 19^2 + 8 \cdot 9^2 = 28^2 + 9 \cdot 5^2 = 3^2 + 10 \cdot 10^2.$$

Vậy $p = 1009$ thỏa mãn yêu cầu đề bài. *(Nhận xét: Rất tiếc là không có bạn nào giải được bài này. — VIỆT HẢI)*

### Bài T4/326

*Giải phương trình:*

$$\sqrt[3]{3x + 1} + \sqrt[3]{5 - x} + \sqrt[3]{2x - 9} - \sqrt[3]{4x - 3} = 0. \qquad (1)$$

**Lời giải** *(của đa số các bạn)*. Đặt $a = \sqrt[3]{3x + 1}$, $b = \sqrt[3]{5 - x}$, $c = \sqrt[3]{2x - 9}$. Suy ra $a^3 + b^3 + c^3 = 4x - 3$. Khi đó từ (1) có

$$(a + b + c)^3 = a^3 + b^3 + c^3 \Leftrightarrow 3(a + b)(b + c)(c + a) = 0 \Leftrightarrow (a + b)(b + c)(c + a) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} a + b = 0 \\ b + c = 0 \\ c + a = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt[3]{3x + 1} = \sqrt[3]{x - 5} \\ \sqrt[3]{5 - x} = \sqrt[3]{9 - 2x} \\ \sqrt[3]{9 - 2x} = \sqrt[3]{3x + 1} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = -3 \\ x = 4 \\ x = 8/5. \end{array}\right.$$

Vậy phương trình đã cho có ba nghiệm là $x = -3$, $x = 4$, $x = \frac{8}{5}$. *(Bình luận: TRẦN HỮU NAM)*

### Bài T5/326

*Chứng minh rằng*

$$\frac{1}{a(b + 1)} + \frac{1}{b(c + 1)} + \frac{1}{c(a + 1)} \ge \frac{3}{abc + 1} \qquad (1)$$

*trong đó $a, b, c$ là các số dương.*

**Lời giải.** Nhân hai vế của (1) với $abc + 1$ rồi sau đó cộng thêm $3$ vào hai vế ta được

$$\begin{aligned}
(1) &\Leftrightarrow \left(\frac{abc + 1}{a(b + 1)} + 1\right) + \left(\frac{abc + 1}{b(c + 1)} + 1\right) + \left(\frac{abc + 1}{c(a + 1)} + 1\right) \ge 6 \\
&\Leftrightarrow \left(\frac{a + 1}{a(b + 1)} + \frac{b(c + 1)}{b + 1}\right) + \left(\frac{b + 1}{b(c + 1)} + \frac{c(a + 1)}{c + 1}\right) + \left(\frac{c + 1}{c(a + 1)} + \frac{a(b + 1)}{a + 1}\right) \ge 6 \\
&\Leftrightarrow \left(\frac{a + 1}{a(b + 1)} + \frac{a(b + 1)}{a + 1}\right) + \left(\frac{b + 1}{b(c + 1)} + \frac{b(c + 1)}{b + 1}\right) + \left(\frac{c + 1}{c(a + 1)} + \frac{c(a + 1)}{c + 1}\right) \ge 6. \qquad (2)
\end{aligned}$$

Áp dụng BĐT Cô-si $\frac{x}{y} + \frac{y}{x} \ge 2$ cho mỗi cặp số ở vế trái của (2) ta được $T \ge 2 + 2 + 2 = 6$. Vậy (2) đúng và do đó (1) được chứng minh. *(Bình luận: PHAN DOÃN THOẠI)*

### Bài T6/326

*Chứng minh rằng trong một đa giác luôn tồn tại ít nhất hai cạnh có độ dài $a, b$ thỏa mãn $a \le b \le 2a$.*

**Lời giải.** Gọi độ dài các cạnh của đa giác là $a_1, a_2, \dots, a_{n-1}, a_n$ ($n \ge 3$). Không mất tính tổng quát, ta có thể giả sử $a_1 \ge a_2 \ge \dots \ge a_{n-1} \ge a_n$ (không nhất thiết theo thứ tự đỉnh). Giả sử không tồn tại cặp chỉ số $i, j$ với $1 \le i < j \le n$ thỏa mãn $a_j \le a_i < 2a_j$. Khi đó có $a_i \ge 2a_{i+1}$ với mọi $i = 1, 2, \dots, n - 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/giai-t6-326-da-giac.svg' | relative_url }}" alt="Hình vẽ Bài T6/326">
  <figcaption>Hình vẽ Bài T6/326</figcaption>
</figure>

Cộng theo từng vế các BĐT $a_1 \ge 2a_2, a_2 \ge 2a_3, \dots, a_{n-1} \ge 2a_n$ ta được:

$$a_1 + (a_2 + \dots + a_{n-1}) \ge 2(a_2 + a_3 + \dots + a_{n-1}) + 2a_n \Rightarrow a_1 \ge a_2 + a_3 + \dots + a_{n-1} + 2a_n \Rightarrow a_1 > a_2 + a_3 + \dots + a_n. \qquad (2)$$

Bất đẳng thức (2) không xảy ra vì độ dài $a_1$ của đoạn $AB$ không thể lớn hơn độ dài đường gấp khúc $ACB$. Mâu thuẫn này chứng tỏ tồn tại hai cạnh có độ dài $a_i, a_{i+1}$ sao cho $a_i < 2a_{i+1}$. Mặt khác $a_i \ge a_{i+1}$, nên tồn tại hai cạnh thỏa mãn $a_{i+1} \le a_i < 2a_{i+1}$. *(Bình luận: NGUYỄN XUÂN BÌNH)*

### Bài T7/326

*Từ một điểm $P$ nằm ngoài một đường tròn tâm $O$ kẻ hai tiếp tuyến $PA, PB$. Gọi $M$ và $N$ lần lượt là trung điểm của $AP$ và $OP$. Đường thẳng $BM$ cắt đường tròn lần nữa tại $K$. Chứng minh rằng $KN \perp AK$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/giai-t7-326-tiep-tuyen.svg' | relative_url }}" alt="Hình vẽ Bài T7/326">
  <figcaption>Hình vẽ Bài T7/326</figcaption>
</figure>

1. Khi $N$ nằm ngoài đường tròn: Ta có $\widehat{AOP} = \widehat{MNP} = \widehat{ANM}$. Mà $\widehat{AOB} = \text{sđ}\overparen{AKB}$ nên $\widehat{ANM} = \frac{1}{2}\text{sđ}\overparen{AKB}$ (1). Mặt khác $\widehat{MKA} = 180^\circ - \widehat{AKB} = \frac{1}{2}(360^\circ - \text{sđ}\overparen{AmB}) = \frac{1}{2}\text{sđ}\overparen{AKB}$ (2). Nên $\widehat{MKA} = \widehat{MNA}$ (từ (1) và (2)). Vậy tứ giác $AKNM$ nội tiếp, từ đó $\widehat{NKA}$ vuông hay $KN \perp AK$.
2. Khi $N$ nằm trong đường tròn: Chứng minh tứ giác $AKNM$ nội tiếp tương tự trên.
3. Khi $N$ nằm trên đường tròn: Lúc đó $\triangle ABP$ đều, $B, N, M$ thẳng hàng, khi đó không tồn tại đường thẳng $NK$. *(Bình luận: VŨ KIM THỦY)*

### Bài T8/326

*Giải phương trình hai ẩn nguyên dương:* $x^{y^x} = y^{x^y}$ (1).

**Lời giải.** Giả sử $x, y$ là hai số nguyên dương thỏa mãn (1), ta sẽ chứng minh $x = y$. Giả sử phương trình (1) có nghiệm $x \ne y \in \mathbb{N}^*$. Nhận xét: nếu $y = 1$ thì $x = 1$, và ngược lại. Do đó $x \ge 2, y \ge 2$ và $y^x \ne x^y$.

Không mất tính tổng quát giả sử $y^x > x^y$ (2). Chia cả hai vế của (1) cho $x^{x^y}$, ta có

$$x^{y^x - x^y} = \left(\frac{y}{x}\right)^{x^y}.$$

Vì $x^{y^x - x^y} \in \mathbb{Z}$ do $y^x > x^y$, nên $\frac{y}{x} \in \mathbb{Z}$. Đặt $y = m \cdot x$, $m \in \mathbb{N}^*, m \ge 2$. Thay vào (2) ta nhận được $(mx)^x > x^{mx}$, suy ra $mx > x^m$.

Mặt khác, bằng quy nạp theo $m = 2, 3, 4, \dots$ ta chứng minh được $x^m \ge mx$ (với $x \ge 2$): với $m = 2$ thì $x^2 \ge 2x$; nếu đúng với $m = k \ge 2$ thì $x^{k+1} = x \cdot x^k \ge x(kx) \ge 2kx > (k+1)x$. Điều này mâu thuẫn với $mx > x^m$. Vậy $x = y$ là số nguyên dương tùy ý. *(Bình luận: NGUYỄN MINH ĐỨC)*

### Bài T9/326

*Cho hai số thực không âm thỏa mãn điều kiện $x^2 + y^2 = 1$. Chứng minh rằng*

$$xy + \max\{x, y\} \le \frac{3\sqrt{3}}{4}.$$

**Lời giải.** Gọi vế trái BĐT cần chứng minh là $f(x, y)$. Không mất tính tổng quát có thể giả sử $x \ge y$, thế thì $f^2(x, y) = x^2(y + 1)^2$. Sử dụng giả thiết và BĐT giữa trung bình cộng và trung bình nhân ta có

$$f^2(x, y) = (1 - y^2)(1 + y)^2 = \frac{1}{3}(3 - 3y)(1 + y)^3 \le \frac{1}{3}\left(\frac{3 - 3y + 1 + y + 1 + y + 1 + y}{4}\right)^4 = \frac{27}{16}.$$

Từ đó suy ra điều phải chứng minh. Dấu đẳng thức đạt được khi và chỉ khi $3 - 3y = 1 + y$ và $x^2 + y^2 = 1$, hay $(x, y) = \left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)$ hoặc $\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right)$. *(Bình luận: NGUYỄN VĂN MẬU)*

### Bài T10/326

*Tìm tất cả các hàm $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn điều kiện $x f(x f(y)) = f(f(y))$ với mọi $x, y \in \mathbb{R}^+$.*

**Lời giải** *(của bạn Nguyễn Đình Duy, lớp 12, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam)*. Cho $y = 1$ thì $f(x f(1)) = \frac{f(f(1))}{x}$. Cho $x = \frac{1}{f(1)}$ thì $f(1) = f(1) f(f(1))$, vậy $f(f(1)) = 1$. Do đó $f(x f(1)) = \frac{1}{x} = \frac{f(1)}{x f(1)}$.

Đặt $y = x f(1)$ suy ra $f(y) = \frac{f(1)}{y}$. Vì $x f(1)$ nhận mọi giá trị trên $\mathbb{R}^+$ nên $f(y) = \frac{f(1)}{y}$ với mọi $y \in \mathbb{R}^+$. Thử lại thấy hàm $f(x) = \frac{a}{x}$ thỏa mãn điều kiện đầu bài với $a \in \mathbb{R}^+$ là hằng số. *(Bình luận: ĐẶNG HÙNG THẮNG)*

### Bài T11/326

*Cho tam giác $ABC$ ngoại tiếp đường tròn tâm $I$. Gọi $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp tam giác. Chứng minh rằng*

$$\frac{1}{IA \cdot IB} + \frac{1}{IB \cdot IC} + \frac{1}{IC \cdot IA} \le \frac{5R + 2r}{8 R r^2}.$$

**Lời giải.** Kí hiệu $\sum \cos A = \cos A + \cos B + \cos C$, $\sum \sin \frac{A}{2} = \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}$, $\sum \sin\frac{B}{2}\sin\frac{C}{2} = \sin\frac{B}{2}\sin\frac{C}{2} + \sin\frac{C}{2}\sin\frac{A}{2} + \sin\frac{A}{2}\sin\frac{B}{2}$. Nhắc lại hai kết quả quen thuộc: $\sum \cos A = 1 + \frac{r}{R}$ (1); $\sum \sin\frac{A}{2} \le \frac{3}{2}$ (2).

Trở lại bài toán, ta có:

$$\begin{aligned}
\sum \frac{1}{IB \cdot IC} \le \frac{5R + 2r}{8 R r^2} &\Leftrightarrow \sum \frac{r}{IB} \cdot \frac{r}{IC} \le \frac{5}{8} + \frac{1}{4}\frac{r}{R} \\
&\Leftrightarrow \sum \sin\frac{B}{2}\sin\frac{C}{2} \le \frac{5}{8} + \frac{1}{4}\left(\sum \cos A - 1\right) \\
&\Leftrightarrow 2\sum \sin\frac{B}{2}\sin\frac{C}{2} \le \frac{5}{4} + \frac{1}{2}\left(2 - 2\sum \sin^2 \frac{A}{2}\right) \\
&\Leftrightarrow \left(\sum \sin\frac{A}{2}\right)^2 \le \frac{9}{4} \Leftrightarrow \sum \sin\frac{A}{2} \le \frac{3}{2}.
\end{aligned}$$

BĐT cuối đúng theo (2). *(Bình luận: NGUYỄN MINH HÀ)*

### Bài T12/326

*Cho hình tứ diện đều $ABCD$ cạnh $a$. Gọi $H$ và $K$ lần lượt là trung điểm của $AB$ và $CD$. Một mặt phẳng bất kì đi qua $HK$ cắt các cạnh $BC$ và $AD$ của tứ diện tại $E$ và $F$ theo thứ tự. Chứng minh rằng $EF \perp HK$. Tìm giá trị nhỏ nhất của diện tích tứ giác $HEKF$.*

**Lời giải.** Tứ giác $HEKF$ là thiết diện của hình tứ diện đều $ABCD$ xác định bởi mặt phẳng $\sigma$ đi qua $HK$ cắt $BC, DA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/giai-t12-326-tu-dien.svg' | relative_url }}" alt="Hình vẽ Bài T12/326">
  <figcaption>Hình vẽ Bài T12/326</figcaption>
</figure>

Nếu $\sigma$ song song với $CA$ và $DB$ thì $E, F$ lần lượt là trung điểm $E_0$ của $BC$ và $F_0$ của $DA$, thiết diện là hình vuông $HE_0 K F_0$ cạnh $\frac{a}{2}$.

Xét trường hợp tổng quát khi $\sigma$ không song song với $CA, DB$, hai đường thẳng $HE$ và $KF$ cắt nhau tại $S$ thuộc $CA$. Áp dụng định lí Mê-nê-la-uýt vào hai tam giác $BAC$ và $DAC$ (với hai cát tuyến $SEH$ và $SKF$), ta thu được:

$$\frac{\overline{HA}}{\overline{HB}} \cdot \frac{\overline{EB}}{\overline{EC}} \cdot \frac{\overline{KC}}{\overline{KD}} \cdot \frac{\overline{FD}}{\overline{FA}} = +1. \qquad (1)$$

Vì $\frac{\overline{HA}}{\overline{HB}} = \frac{\overline{KC}}{\overline{KD}} = -1$ nên từ (1) suy ra $\frac{\overline{EB}}{\overline{EC}} = \frac{\overline{FA}}{\overline{FD}}$ (2). Theo định lí Talét đảo trong không gian, $AB, CD, EF$ cùng song song với mặt phẳng $\gamma$ song song với cặp cạnh đối $AB, CD$. Lại vì $HK$ là đường vuông góc chung của $AB$ và $CD$ nên $HK \perp \gamma$, do đó $HK \perp EF$.

Diện tích tứ giác $HEKF$ là $S = \frac{1}{2} HK \cdot EF$. Do $HK$ không đổi, $S$ đạt min $\Leftrightarrow EF$ đạt min $\Leftrightarrow EF$ là đường vuông góc chung của $BC$ và $DA$ $\Leftrightarrow E = E_0, F = F_0$. Khi đó $S_{\min} = S_{HE_0 K F_0} = \frac{a^2}{4}$. *(Bình luận: NGUYỄN ĐĂNG PHÁT)*

### Bài L1/326

*Một ô tô chuyển động theo đường thẳng nằm ngang trong mưa, các hạt mưa rơi theo phương thẳng đứng với vận tốc không đổi. Biết rằng vận tốc của ô tô là $v_1 = 36\text{km/h}$, mưa rơi trên kính phía trước với số hạt là $N_1 = 200$ (hạt/s), khi tốc độ ô tô $v_2 = 72\text{km/h}$ thì số hạt lúc này là $N_2 = 300$ (hạt/s). Hỏi nếu ô tô dừng lại thì có bao nhiêu hạt mưa rơi vào kính trong $1$ giây.*

**Lời giải** *(của bạn Nguyễn Phúc Thọ, 12T, THPT Lê Quý Đôn, Bình Định)*. Khi ô tô đứng yên có $N_0$ hạt mưa rơi trên kính trong $1$ giây. Khi ô tô chuyển động với vận tốc $v$, lượng hạt mưa đập thêm tỉ lệ thuận với $v$, nên $N = N_0 + kv$.

- $v_1 = 36\text{km/h} = 10\text{m/s} \Rightarrow 200 = N_0 + 10k$ (1).
- $v_2 = 72\text{km/h} = 20\text{m/s} \Rightarrow 300 = N_0 + 20k$ (2).

Từ (1) và (2) tìm được $N_0 = 100$ hạt/s. *(Bình luận: MAI ANH)*

### Bài L2/326

*Trên quãng đường $AB$ dài $81\text{km}$, có một chiếc xe đi từ $A$ đến $B$. Cứ sau $15$ phút chuyển động thẳng đều xe lại dừng và nghỉ $5$ phút. Trong khoảng thời gian $15$ phút đầu xe có vận tốc $v_1 = 10\text{km/h}$ và trong các khoảng thời gian kế tiếp xe có vận tốc lần lượt $2v_1, 3v_1, 4v_1, \dots$ Xuất phát cùng lúc là một xe khác chuyển động thẳng đều từ $B$ về $A$ với vận tốc $v_2 = 30\text{km/h}$.*
*a) Tìm thời điểm và vị trí gặp nhau của hai xe.*
*b) Tìm vị trí hai xe gặp nhau nếu xe đi từ $B$ xuất phát muộn hơn xe đi từ $A$ là $12$ phút.*

**Lời giải.**

a) Giả sử hai xe gặp nhau khi xe đi từ $A$ đang chạy với vận tốc $(k + 1)v_1$ và đi được $\Delta t$ giờ ($0 \le \Delta t \le \frac{1}{4}$ h). Khi đó:

$$S_A = \frac{5}{4} k(k + 1) + (k + 1)10\Delta t\,(\text{km}), \qquad S_B = v_2\left[k\left(\frac{1}{12} + \frac{1}{4}\right) + \Delta t\right] = 10k + 30\Delta t\,(\text{km}).$$

Từ $S_A + S_B = 81$ rút ra $3{,}8 \le k \le 4{,}7 \Rightarrow k = 4 \Rightarrow \Delta t = 0{,}2\,(\text{h})$. Thời điểm gặp nhau là $t = 4\left(\frac{1}{4} + \frac{1}{12}\right) + 0{,}2 = \frac{23}{15}\,(\text{h}) = 1\text{h}32\text{ph}$. Vị trí gặp nhau cách $B$ là $46\text{km}$, cách $A$ là $35\text{km}$.

b) Coi hai xe xuất phát cùng lúc cách nhau $S = 81 + \frac{12}{60} \cdot 30 = 87\,(\text{km})$. Giả sử gặp nhau khi xe $A$ đang nghỉ lần thứ $k$ được $\Delta t$ giờ ($0 \le \Delta t \le \frac{1}{12}$ h):

$$S_A = \frac{5}{4}k(k + 1), \qquad S_B = 10k - 2{,}5 + 30\Delta t.$$

Từ $S_A + S_B = 87$ rút ra $4{,}98 \le k \le 5{,}08 \Rightarrow k = 5 \Rightarrow \Delta t = \frac{1}{15}\,(\text{h})$. Thời điểm gặp nhau kể từ lúc xe $A$ xuất phát là $t = \frac{33}{20}\,(\text{h}) = 1\text{h}39\text{ph}$, vị trí gặp nhau cách $A$ là $S_A = 37{,}5\text{km}$. *(Bình luận: MAI ANH)*
