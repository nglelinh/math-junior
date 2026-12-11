---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/112 – Bài 10/112)"
slug: "02-giai-bai-ky-truoc-112"
section: "Giải bài kỳ trước"
issue: 115
month: "9"
year: 1980
magazine_pages: "5–8"
lang: vi
permalink: /thtt/115/02-giai-bai-ky-truoc-112/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/115/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/112

*Tìm giá trị của $1930$ số thực $x_1, x_2, \dots, x_{1930}$ thỏa mãn:*

$$\sum_{i=1}^{1930} x_i = 1980,$$

*$1 \le x_i \le 3$ (với mọi $i = 1, 2, \dots, 1930$), sao cho $\sum_{i=1}^{1930} x_i^3$ đạt giá trị lớn nhất. Tìm giá trị lớn nhất của $\sum_{i=1}^{1930} x_i^3$.*

**Lời giải.** Với mọi $i = 1, 2, \dots, 1930$, từ giả thiết $1 \le x_i \le 3$ suy ra

$$(x_i - 1)(x_i - 3)(x_i + 4) \le 0 \tag{*}$$

$$\iff x_i^3 - 13x_i + 12 \le 0$$

$$\iff x_i^3 \le 13x_i - 12.$$

Lấy tổng tất cả các bất đẳng thức này, ta được

$$\begin{aligned}
\sum_{i=1}^{1930} x_i^3 &\le 13 \sum_{i=1}^{1930} x_i - 12 \cdot 1930 \\
&= 13 \cdot 1980 - 12 \cdot 1930 \\
&= 2580.
\end{aligned}$$

Vậy giá trị lớn nhất của $\sum_{i=1}^{1930} x_i^3 = 2580$, đạt được khi và chỉ khi các bất đẳng thức $(*)$ trở thành đẳng thức, tức là các giá trị của $x_i$ bằng $1$ và $3$.

Gọi số $x_i$ có giá trị bằng $1$ là $p$, ta có

$$p + 3(1930 - p) = 1980 \iff p = 1905.$$

Vậy $1905$ số $1$ và $25$ số $3$ là $1930$ số thực thỏa mãn các điều kiện của bài toán.

## Bài 2/112

*Cho $\alpha$ là số vô tỷ. Chứng minh rằng tồn tại vô hạn số nguyên tố $p$ sao cho $[p\alpha]$ không chia hết cho $p$.*

**Lời giải.** Ta có $\alpha = [\alpha] + \{\alpha\}$,

$$n\alpha = n[\alpha] + n\{\alpha\} \tag{1}$$

với $n$ là một số tự nhiên.

Vì $\alpha$ vô tỷ nên $\{\alpha\} > 0$, vậy với $n$ đủ lớn thì $n\{\alpha\} > 1$, hay

$$[n\{\alpha\}] \ge 1. \tag{2}$$

Từ $(1)$ ta có

$$[n\alpha] = [n[\alpha] + n\{\alpha\}] = n[\alpha] + [n\{\alpha\}] > n[\alpha] \quad (\text{do } (2)).$$

Từ đó

$$[\alpha] < \frac{[n\alpha]}{n}. \tag{3}$$

Do $[n\alpha] < n\alpha$ nên

$$\frac{[n\alpha]}{n} < \alpha < [\alpha] + 1. \tag{4}$$

Từ $(3)$ và $(4)$ ta có

$$[\alpha] < \frac{[n\alpha]}{n} < [\alpha] + 1. \tag{5}$$

Bất đẳng thức $(5)$ đúng với mọi $n$ thỏa mãn $(2)$ nên nó cũng đúng với những số nguyên tố $p$ thỏa mãn $(2)$, tức là

$$[\alpha] < \frac{[p\alpha]}{p} < [\alpha] + 1. \tag{6}$$

Bất đẳng thức $(6)$ chứng tỏ $\frac{[p\alpha]}{p}$ không phải là số nguyên với mọi $p$ thỏa mãn $[p\{\alpha\}] \ge 1$. Từ đó suy ra điều phải chứng minh.

## Bài 3/112

*Tìm nghiệm nguyên dương của phương trình:*

$$x^2(y + 3) = yz^2.$$

**Lời giải.** Từ phương trình đã cho ta rút ra

$$z = x\sqrt{\frac{y + 3}{y}}.$$

Vì $z, x$ nguyên nên $\frac{y+3}{y}$ là số hữu tỷ. Do vậy khi đưa $\frac{y+3}{y}$ về thành phân số tối giản thì phân số tối giản đó có cả tử số và mẫu số là số chính phương. Nhưng vì hiệu của hai số chính phương bất kỳ không nhỏ hơn $3$ nên $\frac{y+3}{y}$ đã phải là phân số tối giản, và như vậy $y + 3$ và $y$ là hai số chính phương.

Hai số chính phương $y + 3$ và $y$ hơn nhau $3$ đơn vị nên chỉ có thể $y = 1$.

Ta suy ra nghiệm nguyên dương của phương trình là

$$\begin{cases} x = m \\ y = 1 \\ z = 2m \end{cases}$$

với $m$ là số nguyên dương tùy ý.

Nhiều bạn sau khi đưa phương trình về dạng $z = x\sqrt{\frac{y+3}{y}}$ đã kết luận ngay $\sqrt{\frac{y+3}{y}}$ là số nguyên. Kết luận như vậy thiếu chính xác.

*L. H.*

## Bài 4/112

*Cho các số nguyên dương $m, n$ thỏa mãn*

$$\sqrt{7} - \frac{m}{n} > 0.$$

*Chứng minh rằng*

$$\sqrt{7} - \frac{m}{n} > \frac{1}{mn}.$$

**Lời giải** *(của Nguyễn Ngọc Khánh – 9C Đoàn Kết, Hà Nội và một số bạn khác).*

Theo điều kiện của đầu bài ta thấy ngay

$$7n^2 - m^2 \ge 1.$$

Nhưng ta có thể viết $m = 7k + r$, trong đó $r = 0, \pm 1, \pm 2, \pm 3$; từ đó $m^2 = 7h + s$, trong đó $s = 0, 1, 4, 2$. Như vậy $m^2 + 1$ và $m^2 + 2$ không thể chia hết cho $7$, ta loại được hai trường hợp

$$7n^2 - m^2 = 1 \quad \text{và} \quad 7n^2 - m^2 = 2.$$

Ta có:

$$7n^2 \ge m^2 + 3 > m^2 + 2 + \frac{1}{m^2} = \left(m + \frac{1}{m}\right)^2,$$

tức là ta đã chứng minh được

$$\sqrt{7}\,n > m + \frac{1}{m}$$

hay

$$\sqrt{7} - \frac{m}{n} > \frac{1}{mn}.$$

*N. Đ. T.*

## Bài 5/112

*Chứng minh rằng trong một tứ giác $ABCD$ các hệ thức sau đây là tương đương*

$$\cos A + \cos B + \cos C + \cos D = 0 \tag{1}$$

$$\cot A + \cot B + \cot C + \cot D = 0. \tag{2}$$

**Lời giải** *(của Nguyễn Văn Nghĩa – 9E Nguyễn Huệ, Hà Sơn Bình).*

a. Chứng minh $(1) \Rightarrow (2)$.

Ta có

$$\begin{aligned}
P &= \cos A + \cos B + \cos C + \cos D \\
&= 2\cos\frac{A+B}{2}\cos\frac{A-B}{2} + 2\cos\frac{C+D}{2}\cos\frac{C-D}{2} \\
&= 2\cos\frac{A+B}{2}\left(\cos\frac{A-B}{2} - \cos\frac{C-D}{2}\right) \tag{3}
\end{aligned}$$

(vì $(A + B) + (C + D) = 2\pi$).

$$\begin{aligned}
M &= \cot A + \cot B + \cot C + \cot D \\
&= \frac{\sin(A+B)}{\sin A\sin B} + \frac{\sin(C+D)}{\sin C\sin D} \\
&= \sin(A+B)\left(\frac{1}{\sin A\sin B} - \frac{1}{\sin C\sin D}\right). \tag{4}
\end{aligned}$$

Từ $P = 0$ suy ra hoặc $\cos\frac{A+B}{2} = 0$ hoặc $\cos\frac{A-B}{2} = \cos\frac{C-D}{2}$.

1) Nếu $\cos\frac{A+B}{2} = 0$ thì $\sin(A + B) = 0 \Rightarrow M = 0$.

2) Nếu $\cos\frac{A-B}{2} = \cos\frac{C-D}{2}$ thì hoặc $A - B = C - D$ hoặc $A - B = D - C$, tức là hoặc $A + D = B + C = \pi$, hoặc $A + C = B + D = \pi$. Lúc đó tính $M$ theo $A + D, B + C$ hoặc theo $A + C, B + D$ tương tự như theo $A + B$ trong $(4)$ ta có $M = 0$.

b. Chứng minh $(2) \Rightarrow (1)$.

Từ $(4)$ ta có $M = 0 \iff \sin(A + B) = 0$ hoặc $\frac{1}{\sin A\sin B} = \frac{1}{\sin C\sin D}$.

1) Nếu $\sin(A + B) = 0$ thì $\cos\frac{A+B}{2} = 0 \Rightarrow P = 0$.

2) Nếu $\frac{1}{\sin A\sin B} = \frac{1}{\sin C\sin D}$ thì $\sin A\sin B = \sin C\sin D$

$$\begin{aligned}
&\iff \frac{\cos(A-B) - \cos(A+B)}{2} = \frac{\cos(C-D) - \cos(C+D)}{2} \\
&\iff \cos(A - B) = \cos(C - D) \\
&\iff A - B = C - D \quad \text{hoặc} \quad A - B = D - C \\
&\iff A + D = B + C = \pi \quad \text{hoặc} \quad A + C = B + D = \pi.
\end{aligned}$$

Lúc đó tính $P$ theo $A + D, B + C$ hoặc theo $A + C, B + D$ tương tự như theo $A + B$ trong $(3)$ ta có $P = 0$.

*N. Đ. T.*

## Bài 6/112

*Gọi $R$ và $r$ là bán kính các đường tròn ngoại tiếp và nội tiếp tam giác $ABC$; $d_a, d_b, d_c$ là những khoảng cách từ trực tâm $H$ của tam giác đến các cạnh $BC, CA, AB$.*

*Chứng minh rằng nếu các góc $A, B, C$ đều nhọn thì*

$$R + r \ge d_a + d_b + d_c \ge 7r - 2R.$$

**Lời giải** *(của Nguyễn Ngọc Khánh – 9C Đoàn Kết, Hà Nội).*

Gọi $k_a, k_b, k_c$ là các khoảng cách từ tâm $O$ đường tròn ngoại tiếp tam giác đến các cạnh $a = BC, b = CA, c = AB$ tương ứng, ta chứng minh

$$k_a + k_b + k_c = R + r. \tag{*}$$

Thật vậy, gọi $P$ là chu vi của tam giác thì

$$a k_a + b k_b + c k_c = P r. \tag{1}$$

Mặt khác:

$$P = a + b + c = (b\cos C + c\cos A) + (a\cos C + c\cos A) + (a\cos B + b\cos A)$$

*(ghi chú: chính xác là $a = b\cos C + c\cos B$, $b = c\cos A + a\cos C$, $c = a\cos B + b\cos A$)* hay

$$P = (b + c)\cos A + (c + a)\cos B + (a + b)\cos C.$$

Nhân cả hai vế với $R$ và chú ý $k_a = R\cos A, k_b = R\cos B, k_c = R\cos C$, ta được

$$(b + c)k_a + (c + a)k_b + (a + b)k_c = P R. \tag{2}$$

Cộng $(1)$ và $(2)$ ta được đẳng thức $(*)$.

Gọi $h_a, h_b, h_c$ là các đường cao hạ tương ứng xuống các cạnh $a, b, c$ của tam giác thì từ đường thẳng Ơ-le ta có

$$\begin{aligned}
h_a - d_a &= 2k_a, \\
h_b - d_b &= 2k_b, \\
h_c - d_c &= 2k_c.
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/115/figures/fig-02-b6.svg' | relative_url }}" alt="Hình minh họa Bài 6/112: Tam giác nhọn ABC nội tiếp đường tròn (O) với trực tâm H và các khoảng cách ka, r, da">
</figure>

Kết hợp với $(*)$, bất đẳng thức cần chứng minh tương đương với

$$3(R + r) \ge h_a + h_b + h_c \ge 9r.$$

Từ $r = \frac{2S}{P}$ ($S$ là diện tích tam giác) ta có

$$\frac{1}{r} = \frac{P}{2S} = \frac{a}{2S} + \frac{b}{2S} + \frac{c}{2S} = \frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}.$$

Từ đó:

$$(h_a + h_b + h_c)\frac{1}{r} = (h_a + h_b + h_c)\left(\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}\right) \ge 3\sqrt[3]{h_a h_b h_c}\cdot 3\sqrt[3]{\frac{1}{h_a}\cdot\frac{1}{h_b}\cdot\frac{1}{h_c}} = 9$$

hay

$$h_a + h_b + h_c \ge 9r.$$

Cũng theo đường thẳng Ơ-le *(nguyên bản của bài giải trên báo)*: $OI = IH \Rightarrow 2r = k_a + d_a \Rightarrow d_a = 2r - k_a \Rightarrow h_a = 2r + k_a$, tương tự $h_b = 2r + k_b$, $h_c = 2r + k_c$.

Từ đó

$$h_a + h_b + h_c = 6r + k_a + k_b + k_c = 7r + R = 3(r + R) + 2(2r - R) \le 3(r + R)$$

vì theo hệ thức Ơ-le:

$$d^2 = R^2 - 2Rr \ge 0 \Rightarrow R \ge 2r.$$

Bất đẳng thức được chứng minh hoàn toàn.

## Bài 7/112

*Biết rằng $f(n) = 1 + \frac{1}{2} + \dots + \frac{1}{n}$ là hàm số của biến số tự nhiên $n$. Chứng minh rằng $\frac{1}{m} \le 2f(m) - f(m^2) \le 1$.*

**Lời giải** *(của Nguyễn Thanh Nhã – 11C8 Lê Hồng Phong, thành phố Hồ Chí Minh).*

Từ biểu thức của $f(m)$ ta thấy

$$2f(m) - f(m^2) = \sum_{k=0}^{m-1} \frac{1}{k+1} - \sum_{k=1}^{m-1}\left(\sum_{i=1}^{m} \frac{1}{km + i}\right).$$

a) Muốn chứng minh

$$2f(m) - f(m^2) \le 1 \tag{1}$$

ta chứng minh bất đẳng thức tương đương

$$\sum_{k=1}^{m-1} \frac{1}{k+1} - \sum_{k=1}^{m-1}\left(\sum_{i=1}^{m} \frac{1}{km + i}\right) \le 0. \tag{2}$$

Ta để ý rằng:

$$\sum_{i=1}^{m} \frac{1}{km + i} \ge \frac{m}{km + m} = \frac{1}{k+1} \tag{3}$$

dấu $=$ xảy ra khi và chỉ khi $m = 1$.

Dùng $(3)$ ta lần lượt cho $k = 1, 2, \dots, m - 1$ rồi cộng vế với vế ta được

$$\sum_{k=1}^{m-1}\left(\sum_{i=1}^{m} \frac{1}{km + i}\right) \ge \sum_{k=1}^{m-1} \frac{1}{k+1}$$

dấu $=$ xảy ra khi và chỉ khi $m = 1$, tức là ta chứng minh được $(2)$ từ đó có $(1)$.

b) Muốn chứng minh

$$2f(m) - f(m^2) > \frac{1}{m}, \tag{4}$$

ta chứng minh bất đẳng thức tương đương

$$\sum_{k=1}^{m-1} \frac{1}{k} - \sum_{k=1}^{m-1}\left(\sum_{i=1}^{m} \frac{1}{km + i}\right) > 0. \tag{5}$$

Ta thấy rằng

$$\sum_{i=1}^{m} \frac{1}{km + i} < \frac{m}{km} = \frac{1}{k}. \tag{6}$$

Dùng $(6)$ lần lượt cho $k = 1, 2, \dots, m - 1$ rồi cộng vế với vế ta được

$$\sum_{k=1}^{m-1}\left(\sum_{i=1}^{m} \frac{1}{km + i}\right) < \sum_{k=1}^{m-1} \frac{1}{k},$$

tức là chứng minh được $(5)$, từ đó có $(4)$. Khi $m = 1$ trong $(4)$ có thể xảy ra dấu $=$ do kết quả của $(1)$.

Tóm lại ta có:

$$\frac{1}{m} \le 2f(m) - f(m^2) \le 1.$$

*N. Đ. T.*

## Bài 8/112

*Giải và biện luận phương trình theo tham số $a$:*

$$2a^2 - 2a(\cos x + \sin x) + \frac{3}{2} = \cos x - \sin x.$$

**Lời giải** *(của Nguyễn Hoài Nam – 10D Hoàn Kiếm, Hà Nội; Vũ Trọng Bình – Thuận Thành, Hà Bắc; Lê Xuân Nghĩa – cấp 3 Minh Khai).*

Để xác định xem phương trình có nghiệm với những giá trị nào của $a$, ta coi $a$ là ẩn số và giải phương trình bậc $2$:

$$2a^2 - 2(\cos x + \sin x)a + (1{,}5 - \cos x + \sin x) = 0.$$

$$\begin{aligned}
\Delta' &= (\cos x + \sin x)^2 - 2(1{,}5 - \cos x + \sin x) \\
&= 1 + 2\sin x\cos x - 3 + 2\cos x - 2\sin x \\
&= 2(\sin x\cos x + \cos x - \sin x - 1) \\
&= 2(\cos x - 1)(\sin x + 1).
\end{aligned}$$

Vì $|\cos x| \le 1$, $|\sin x| \le 1$ nên $\Delta' \le 0$.

Nhưng để phương trình có nghiệm thì $\Delta' \ge 0$.

Vậy $\Delta' = 0 \Rightarrow \cos x = 1$ hoặc $\sin x = -1$.

1) $\cos x = 1 \Rightarrow \sin x = 0$, thay vào phương trình ta có $a = \frac{1}{2}$ và phương trình có nghiệm $x = 2k\pi$.

2) $\sin x = -1 \Rightarrow \cos x = 0$, thay vào phương trình ta có $a = -\frac{1}{2}$ và phương trình có nghiệm $x = -\frac{\pi}{2} + 2k\pi$.

**Kết luận:**
- Với $a = \frac{1}{2}$, phương trình có nghiệm $x = 2k\pi$.
- Với $a = -\frac{1}{2}$, phương trình có nghiệm $x = -\frac{\pi}{2} + 2k\pi$.
- Với $a \ne \pm\frac{1}{2}$, phương trình vô nghiệm.

*L. H.*

## Bài 9/112

*Chứng minh rằng với mọi số tự nhiên $m$ và $n$ mà $1 \le m \le n$ ta đều có*

$$\sum_{k=m}^{n} \sqrt{(k+1)^k} < (n + 1)!.$$

**Lời giải** *(của nhiều bạn).* Trước hết ta chứng minh: Với mọi số tự nhiên $k, n$, $1 \le k \le n$, ta có:

$$k(n - k + 1) \ge n. \tag{1}$$

Thật vậy, ta có $(k - 1)(n - k) \ge 0 \Rightarrow kn - k^2 + k - n \ge 0 \Rightarrow (1)$.

Dấu đẳng thức chỉ có khi $k = 1$ hoặc $n = k$.

Thay $k = 1, 2, \dots, n$ vào $(1)$ ta có bất đẳng thức

$$(n!)^2 \ge n^n \quad \text{hay} \quad n! \ge \sqrt{n^n}. \tag{2}$$

Từ đầu bài ta suy ra chỉ cần chứng minh

$$\sum_{k=1}^{n} \sqrt{(k+1)^k} < (n + 1)!.$$

Ta chứng minh bằng quy nạp.

- Với $n = 1$ ta có bất đẳng thức đúng $\sqrt{2} < 2$.
- Giả sử bất đẳng thức đúng với $n = p$, ta chứng minh nó cũng sẽ đúng với $n = p + 1$.

Ta có:

$$\begin{aligned}
\sum_{k=1}^{p+1} \sqrt{(k+1)^k} &= \sum_{k=1}^{p} \sqrt{(k+1)^k} + \sqrt{(p+2)^{p+1}} \\
&< (p+1)! + \frac{\sqrt{(p+2)^{p+2}}}{\sqrt{p+2}} \\
&< (p+1)! + \frac{(p+2)!}{\sqrt{p+2}} \quad (\text{do } (2)) \\
&= (p+1)!\left(1 + \sqrt{p+2}\right) \\
&< (p+1)!(p+2) = (p+2)! \quad (\text{đ.p.c.m.})
\end{aligned}$$

*L. H.*

## Bài 10/112

*Cho $f(x)$ là một đa thức bậc lớn hơn $1$ có các hệ số đều nguyên, thỏa mãn điều kiện*

$$\begin{aligned}
f(a + b) &= ab, \\
f(ab) &= a + b,
\end{aligned}$$

*với $a, b$ là hai số nguyên cho trước.*

*Chứng minh rằng $f(a)$ chia hết cho $b$ và $f(b)$ chia hết cho $a$.*

**Lời giải** *(của Nguyễn Hoài Nam – 10D Hoàn Kiếm, Hà Nội và một số bạn).*

Giả sử

$$f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0.$$

Khi đó

$$\begin{aligned}
f(a+b) - f(a) &= a_n\bigl[(a+b)^n - a^n\bigr] + a_{n-1}\bigl[(a+b)^{n-1} - a^{n-1}\bigr] + \dots + a_1\bigl[(a+b) - a\bigr] \\
&= a_n b\bigl[(a+b)^{n-1} + a(a+b)^{n-2} + \dots + a^{n-2}(a+b) + a^{n-1}\bigr] \\
&\quad + a_{n-1} b\bigl[(a+b)^{n-2} + a(a+b)^{n-3} + \dots + a^{n-3}(a+b) + a^{n-2}\bigr] + \dots + a_1 b.
\end{aligned}$$

Như vậy $f(a + b) - f(a)$ chia hết cho $b$. Mà $f(a + b) = ab$ chia hết cho $b$ nên $f(a)$ chia hết cho $b$.

Hoàn toàn tương tự, ta chứng minh được $f(b)$ chia hết cho $a$.

Ta có nhận xét là không cần phải điều kiện $f(ab) = a + b$.
