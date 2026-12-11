---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/113 – Bài 6/113, Bài 8/113)"
slug: "02-giai-bai-ky-truoc-113"
section: "Giải bài kỳ trước"
issue: 116
month: "12"
year: 1980
magazine_pages: "5–9"
lang: vi
permalink: /thtt/116/02-giai-bai-ky-truoc-113/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/116/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 116, tr. 5)</figcaption>
</figure>

## Bài 1/113

**Đề bài.** Chứng minh rằng nếu $x$ là một số sao cho $x - 1/x$ là một số nguyên khác không thì $(x + 1/x)^{1980}$ là một số nguyên và $(x + 1/x)^{1945}$ là số vô tỷ.

**Lời giải** *(của Ngô Thế An — Lớp 11C2 trường Trần Quốc Tuấn, TP. Hồ Chí Minh).*

Với điều kiện của bài toán ta có thể giải bài toán tổng quát hơn, chứng minh rằng:

$(x + 1/x)^{2n}$ là một số nguyên và $(x + 1/x)^{2m+1}$ là một số vô tỷ; $n, m$ nguyên dương.

Thật vậy.

Đặt $x - 1/x = k$, $k$ nguyên khác không.

Ta có:

$$(x + 1/x)^2 = (x - 1/x)^2 + 4 = k^2 + 4 = \text{số nguyên}.$$

Vậy

$$(x + 1/x)^{2n} = (k^2 + 4)^n = \text{số nguyên}.$$

Còn $(x + 1/x)^{2m+1} = (x + 1/x)^{2m} \cdot (x + 1/x)$.

Theo phần chứng minh trên $(x + 1/x)^{2m}$ là số nguyên, ta chỉ phải xét $(x + 1/x)$; nhưng cũng theo chứng minh trên ta thấy

$$(x + 1/x)^2 = k^2 + 4, \quad k \text{ nguyên, khác không}.$$

- Nếu $|k| = 1 \Rightarrow k^2 + 4 = 5$ không phải là số chính phương.
- Nếu $|k| \ge 2$ ta có:

$$k^2 < k^2 + 4 < k^2 + 2|k| + 1 = (|k| + 1)^2,$$

nghĩa là với mọi $k$ thì $(x + 1/x)^2$ không phải số chính phương. Ta cũng biết $(x + 1/x)^2$ là số nguyên, như vậy $(x + 1/x)$ phải là số vô tỷ. Vậy $(x + 1/x)^{2m+1}$ là số vô tỷ.

Lấy $n = 990$ và $m = 972$ sẽ có bài toán của ta.

Bạn *Nguyễn Tổ Kỳ* (lớp 9A trường cấp 3 Tĩnh Gia, Thanh Hóa) cũng giải như cách giải trên, giải ngay trường hợp $2n = 1980$, $2m + 1 = 1945$ như trong đầu bài.

Nhiều bạn đã xuất phát từ chứng minh $x$ là số vô tỷ để chứng minh $(x + 1/x)^{1945}$ là số vô tỷ.

*N.Đ.T.*

## Bài 2/113

**Đề bài.** Số $Z = 1963^{1965} - 1963$ chia hết cho những số nguyên tố nào sau đây: $2, 3, 5, 13, 109, 151, 491$.

**Lời giải** *(của nhiều bạn).* Ta có:

$$\begin{aligned}
Z &= 1963^{1965} - 1963 = 1963\,(1963^{1964} - 1) \\
  &= 1963\,(1963^{982} + 1)(1963^{491} - 1)(1963^{491} + 1) \\
  &= 1963 \cdot (1963 + 1)N \cdot (1963 - 1)M \quad (N, M \text{ nguyên dương}) \\
  &= 1963 \cdot 1964 \cdot 1962 \cdot P \quad (P = N \cdot M).
\end{aligned}$$

Vì

$$\begin{aligned}
1962 &= 2 \cdot 3^2 \cdot 109, \\
1963 &= 13 \cdot 151, \\
1964 &= 2^2 \cdot 491,
\end{aligned}$$

nên $Z$ chia hết cho $2, 3, 13, 109, 151, 491$.

Ta lại có

$$Z = 1963\,(1963^{1964} - 1) = 1963\left[(1963^4)^{491} - 1\right].$$

$1963^4$ có chữ số cuối cùng là $1 \Rightarrow 1963^{1964}$ có chữ số cuối cùng là $1 \Rightarrow Z \equiv 0 \pmod{10}$. Vậy $Z$ chia hết cho $5$.

Tóm lại $Z$ chia hết cho tất cả các số nguyên tố nói trong đầu bài.

*Ghi chú:* Đầu bài toán này trong số báo 113 in nhầm số $491$ thành $451$. Số $451 = 41 \times 11$ không phải là số nguyên tố. Ta chứng minh $Z$ không chia hết cho $451$ bằng cách chứng minh $Z$ không chia hết cho $11$:

$$\begin{aligned}
&1963 \equiv 5 \pmod{11} \Rightarrow 1963^2 \equiv 3 \pmod{11} \Rightarrow \\
&1963^4 \equiv 9 \pmod{11} \Rightarrow 1963^5 \equiv 1 \pmod{11} \Rightarrow \\
&1963^{1965} \equiv (1963^5)^{393} \equiv 1 \pmod{11} \Rightarrow \\
&Z = 1963^{1965} - 1963 \equiv -4 \pmod{11}.
\end{aligned}$$

## Bài 3/113

**Đề bài.** Chứng minh rằng nếu $a, b, c, d$ là bốn số nguyên dương sao cho

$$a^2 + b^2 + c^2 = abcd, \tag{1}$$

thì ta phải có hoặc $d = 1$, hoặc $d = 3$.

**Lời giải.** Để ý rằng quả thật có những bộ bốn số nguyên dương $(a, b, c, d)$ thỏa mãn điều kiện $(1)$, chẳng hạn: $(1, 1, 1, 3)$, $(1, 1, 2, 3)$, $(3, 3, 3, 1)$, $(3, 3, 6, 1), \dots$

Ta hãy xem một bộ số nguyên dương $(a_0, b_0, c_0, d)$ thỏa mãn $(1)$. Với số $d$ đó, thì $(a_0, b_0, c_0)$ là một nghiệm nguyên dương của phương trình

$$x^2 + y^2 + z^2 = dxyz. \tag{2}$$

Trong tất cả các nghiệm nguyên dương $(x, y, z)$ của phương trình này, chắc chắn có một nghiệm $(a, b, c)$ với tổng $a + b + c$ nhỏ nhất (nếu có nhiều nghiệm $(a, b, c)$ với cùng tổng $a + b + c$ nhỏ nhất thì ta chỉ việc lấy một trong các nghiệm ấy). Vai trò của $x, y, z$ trong $(2)$ là như nhau, nên có thể giả thiết

$$a \le b \le c.$$

Vì $dabc = a^2 + b^2 + c^2 > c^2$, nên $dab > c$, tức là $c' = dab - c$ là một số nguyên dương. Hơn nữa $(a, b, c')$ cũng là một nghiệm nguyên dương của $(2)$ bởi vì:

$$\begin{aligned}
a^2 + b^2 + c'^2 &= a^2 + b^2 + (dab - c)^2 \\
&= a^2 + b^2 + c^2 + d^2 a^2 b^2 - 2dabc \\
&= d^2 a^2 b^2 - dabc = dab\,(dab - c) = dabc'.
\end{aligned}$$

Theo giả thiết, ta có $a + b + c \le a + b + c'$, vậy $c \le c'$, mà $c + c' = dab$, do đó

$$a \le b \le c \le dab/2. \tag{3}$$

Vì

$$a^2 + b^2 + (dab/2 - c)^2 = (dab/2)^2,$$

nên từ $(3)$ suy ra

$$b^2 + b^2 + (dab/2 - b)^2 \ge (dab/2)^2$$

hay

$$3b^2 - ab^2 d \ge 0$$

hay

$$3 - ad \ge 0.$$

Mặt khác

$$abcd - 2bc = a^2 + b^2 + c^2 - 2bc = a^2 + (b - c)^2 > 0$$

hay $(ad - 2)bc > 0$, do đó $ad > 2$.

Như vậy $2 < ad \le 3$ mà $ad$ nguyên, nên $ad = 3$, thành thử chỉ có thể hoặc $d = 1$, hoặc $d = 3$.

Các bạn: *Nguyễn Mạnh Hùng* (9CT, ĐHSP 1, Hà Nội), *Đặng Hùng Tuấn* (A09, ĐHTH, Hà Nội) có lời giải tương tự như trên.

**Nhận xét.** Với bộ bốn số nguyên dương $(a, b, c, d)$ thỏa mãn điều kiện $(1)$, tức là $(a, b, c)$ là một nghiệm nguyên dương của phương trình $(2)$, thì ta có thể coi chẳng hạn $c$ là một nghiệm của phương trình bậc hai:

$$X^2 - abd X + (a^2 + b^2) = 0.$$

Do vậy phương trình này còn có một nghiệm $c'$ nữa; theo hệ thức Viét, $c' = abd - c$ (như vậy $c'$ nguyên và ta đã thấy $c' > 0$); đó là ý đã đề cập đến trong lời giải trên.

Suy nghĩ thêm về cách lập luận chuyển từ $c$ sang $c'$ (và tương tự cho $a, b$) cùng cách hoán vị $a, b, c$, các bạn sẽ phát hiện được «thuật toán» để tìm ra *tất cả* các nghiệm nguyên dương của phương trình $(2)$, xuất phát từ nghiệm «nhỏ» của phương trình ấy, tức là nghiệm $(1, 1, 1)$ khi $d = 3$ và nghiệm $(3, 3, 3)$ khi $d = 1$. Hơn nữa các bạn sẽ thấy nếu $(A, B, C)$ là một nghiệm của phương trình $(2)$ với $d = 1$ thì $(A, B, C)$ phải là bội của $3$, khi đó $(A/3, B/3, C/3)$ là một nghiệm của phương trình $(2)$ với $d = 3$; và nếu $(a, b, c)$ là một nghiệm của $(2)$ với $d = 3$ thì $(3a, 3b, 3c)$ là một nghiệm của $(2)$ với $d = 1$.

*P.Q.G.*

## Bài 4/113

**Đề bài.** Tìm những giá trị nguyên của cặp số $(a, b)$ sao cho phương trình

$$x^2 + ax + b = 0$$

có hai nghiệm phân biệt, trong đó một nghiệm nằm trong khoảng $(-5, -4)$ và nghiệm còn lại nằm trong khoảng $(2, 3)$.

**Lời giải** *(của Nguyễn Hoài Nam — 10D Hoàn Kiếm, Hà Nội; Hà Thúc Dương — 11CT Quốc học Huế; Lưu Thái Lĩnh — 11C8 Lê Hồng Phong, TP. Hồ Chí Minh; ...).*

Gọi $x_1, x_2$ là hai nghiệm của phương trình

$$f(x) = x^2 + ax + b = 0,$$

ta phải có dãy số sắp xếp theo thứ tự:

$$-5, \; x_1, \; -4, \; 2, \; x_2, \; 3.$$

Do đó

$$(\text{I}) \begin{cases}
f(-4) < 0 \Rightarrow 16 - 4a + b < 0 \\
f(2) < 0 \Rightarrow 4 + 2a + b < 0 \\
f(3) > 0 \Rightarrow 9 + 3a + b > 0 \\
f(-5) > 0 \Rightarrow 25 - 5a + b > 0
\end{cases}
\quad \text{hay} \quad
\begin{cases}
b < 4a - 16 & (1) \\
b < -2a - 4 & (2) \\
b > -3a - 9 & (3) \\
b > 5a - 25 & (4)
\end{cases}$$

Từ $(1)$ và $(3)$ ta có

$$-3a - 9 < b < 4a - 16$$

do đó $a > 1$.

Từ $(2)$ và $(4)$ ta có

$$5a - 25 < b < -2a - 4$$

do đó $a < 3$.

Vậy $a = 2$.

Thay $a = 2$ vào $(1)$ và $(2)$ ta có $b < -8$.

Thay $a = 2$ vào $(3)$ và $(4)$ ta có $b > -15$.

Vậy $b = -9, -10, -11, -12, -13, -14$.

Ta có $6$ cặp số thỏa mãn yêu cầu bài ra:

$$(2, -9), \; (2, -10), \; (2, -11), \; (2, -12), \; (2, -13), \; (2, -14).$$

Từ $(\text{I})$ ta cũng có thể dùng phương pháp đồ thị để giải. Trên hệ tọa độ vuông góc $(a, b)$, bốn bất đẳng thức trong hệ $(\text{I})$ nghiệm đúng với những điểm nằm trong tứ giác tạo thành bởi các đường thẳng

$$\begin{aligned}
16 - 4a + b &= 0, \\
4 + 2a + b &= 0, \\
9 + 3a + b &= 0, \\
25 - 5a + b &= 0.
\end{aligned}$$

Từ đó thấy ngay các cặp số phải tìm.

*Nhận xét:* Rất nhiều bạn gửi lời giải bài này, song số bạn đạt điểm cao không nhiều. Rất đáng tiếc là nhiều bạn phạm những sai lầm quá lớn. Chẳng hạn:

- Từ $-5 < x_1 < -4$ và $2 < x_2 < 3$ suy ra $-10 < x_1 x_2 < -12$ (!).
- Từ $b < 0$ và $a^2 - 4b > 0$ suy ra $a > 0$ (!).
- Vì hai nghiệm trái dấu nên chúng tỷ lệ nghịch (!).
- Do $a, b$ nguyên và $a = -(x_1 + x_2)$, $b = x_1 x_2$ nên $x_1, x_2$ phải nguyên (!)...

*T.T.T.*

## Bài 5/113

**Đề bài.** Giả thử $a_0, a_1, a_2, \dots, a_n, \dots$ là một dãy số thực thỏa mãn điều kiện:

$$a_i \le c + \frac{a_{i-1} + a_{i+1}}{2} \quad (i = 1, 2, 3, \dots)$$

trong đó $c$ là một số thực, không phụ thuộc vào $i$. Chứng minh rằng

$$a_i \le i(n - i)c + \left(1 - \frac{i}{n}\right)a_0 + \frac{i}{n} a_n$$

với mọi $i = 0, 1, \dots, n$.

**Lời giải.** Nhìn chung các bạn gửi lời giải đã có lời giải đúng. Sau đây là hai cách giải gọn và đặc sắc.

*Cách 1 (của Phạm Văn Hiền, 11C1 Phan Bội Châu, Phan Thiết).* Từ điều kiện của bài toán suy ra

$$a_i - a_{i-1} \le a_{i+1} - a_i + 2c \quad (i = 1, 2, 3, \dots)$$

do đó

$$a_1 - a_0 \le a_2 - a_1 + 2c \le a_3 - a_2 + 4c \le \dots \le a_i - a_{i-1} + 2(i - 1)c \le \dots$$

Vì vậy nếu đặt

$$b_i = a_i - a_{i-1} + 2(i - 1)c \quad (i = 1, 2, 3, \dots)$$

thì ta được dãy số tăng

$$b_1 \le b_2 \le \dots \le b_i \le \dots \le b_n \le \dots$$

Thành thử ta có

$$\frac{b_1 + \dots + b_i}{i} \le b_i \le b_{i+1} \le \dots \le b_n$$

và do đó

$$\frac{b_1 + \dots + b_i}{i} \le \frac{i\left(\dfrac{b_1 + \dots + b_i}{i}\right) + b_{i+1} + \dots + b_n}{n} = \frac{b_1 + \dots + b_n}{n},$$

hay sau khi thay $b_1, \dots, b_n$ bằng biểu thức của chúng

$$\frac{a_i - a_0 + i(i - 1)c}{i} \le \frac{a_n - a_0 + n(n - 1)c}{n},$$

từ đây suy ra với $i = 1, 2, \dots, n$:

$$a_i \le i(n - i)c + (1 - i/n)a_0 + ia_n/n.$$

*Cách 2 (của Tôn Thất Dũng — 10CT, Quốc học Huế).*

Đặt

$$b_i = a_i - \left[i(n - i)c + (1 - i/n)a_0 + ia_n/n\right] \quad (i = 0, 1, 2, \dots, n),$$

thì hiển nhiên $b_0 = b_n = 0$. Ta còn phải chứng minh rằng $b_i \le 0$ khi $i = 1, 2, \dots, n - 1$. Giả thiết trái lại rằng điều đó không đúng, như vậy $M = \max(b_1, b_2, \dots, b_{n-1}) > 0$. Khi đó có một hay nhiều $b_i$ sao cho $b_i = M$, trong các số này ta chọn $b_k$ với chỉ số $k$ nhỏ nhất, như vậy

$$\begin{cases}
b_i < b_k & \text{nếu } 0 \le i < k, \\
b_i \le b_k & \text{nếu } k < i \le n,
\end{cases}$$

đặc biệt

$$b_{k-1} < b_k \quad \text{và} \quad b_{k+1} \le b_k.$$

Do đó

$$b_k > \frac{b_{k-1} + b_{k+1}}{2};$$

thay $b_k, b_{k-1}$ và $b_{k+1}$ bởi các biểu thức của chúng, rồi ước lược, ta đi đến bất đẳng thức

$$a_k > \frac{a_{k-1} + a_{k+1}}{2} + c;$$

trái với điều kiện của đầu bài.

Mâu thuẫn ấy chứng tỏ rằng ta phải có $b_i \le 0$ với mọi $i = 0, 1, \dots, n$, đó là điều phải chứng minh.

Các bạn *Nguyễn Đẩu* (10C1, Phan Chu Trinh, Đà Nẵng), *Nguyễn Ngọc Khánh* (9C Đoàn Kết, Hà Nội), *Nguyễn Trọng Tuấn* (10C, An Khê, Gia Lai – Kon Tum), *Hà Thúc Dương* (11CT, Quốc học Huế) cũng có lời giải tốt.

## Bài 6/113

**Đề bài.** Cho hàm số $f(x)$ xác định với mọi số thực $x$ và thỏa mãn các điều kiện sau đây:

a) $f(1) = 1$,

b) $f(x + y) = f(x) + f(y)$ với mọi $x, y$,

c) nếu $x \neq 0$, thì $f(x) = x^2 f(1/x)$.

Chứng minh rằng

$$f\left(\sqrt[3]{1980/1945}\right) = \sqrt[3]{1980/1945}.$$

**Lời giải** *(của Võ Minh Đức — Buôn Mê Thuột và Phạm Văn Hiền — 11C1, Phan Bội Châu, Phan Thiết).*

Ta chứng minh $f(x) = x$ với mọi số thực $x$.

Thật vậy, từ các điều kiện b) và a) ta có:

$$\begin{aligned}
f(x) &= f(x + 0) = f(x) + f(0) \Rightarrow f(0) = 0; \\
0 &= f(0) = f(1 - 1) = f(1) + f(-1) = 1 + f(-1) \Rightarrow f(-1) = -1.
\end{aligned}$$

Với những giá trị của $x$ khác $0$ và khác $-1$, từ các điều kiện b) và a) ta có:

$$f\left(\frac{x}{x + 1}\right) + f\left(\frac{1}{x + 1}\right) = f\left(\frac{x + 1}{x + 1}\right) = f(1) = 1. \tag{*}$$

Từ điều kiện c):

$$\begin{aligned}
f\left(\frac{x}{x + 1}\right) &= \frac{x^2}{(x + 1)^2}\, f\left(1 + \frac{1}{x}\right), \\
f\left(\frac{1}{x + 1}\right) &= \frac{1}{(x + 1)^2}\, f(x + 1).
\end{aligned}$$

Vậy $(*)$ trở thành

$$\begin{aligned}
&\frac{x^2}{(x + 1)^2}\, f\left(1 + \frac{1}{x}\right) + \frac{1}{(x + 1)^2}\, f(x + 1) = 1 \\
&\Leftrightarrow x^2 f(1) + x^2 f(1/x) + f(x) + f(1) = (x + 1)^2 \quad (\text{do b}).
\end{aligned}$$

Mà $x^2 f(1/x) = f(x)$ và $f(1) = 1$, nên đẳng thức trên tương đương với

$$\begin{aligned}
x^2 + 2f(x) + 1 &= (x + 1)^2 \\
\Rightarrow 2f(x) &= 2x \Rightarrow f(x) = x.
\end{aligned}$$

Vì $f(x) = x$ với mọi $x$, nên điều phải chứng minh là hiển nhiên.

**Nhận xét.** Các bạn *Phạm Anh Tuấn* (8I, Chu Văn An, Hà Nội), *Đặng Hoàng An* (8CT, Ngô Sĩ Liên, Bắc Giang), *Lưu Thanh Long* (12C5, Lưu Văn Liệt, Vĩnh Long), *Lê Hoài Nam* (9C, Lê Hồng Phong, Nam Định) đã có lời giải tốt.

Vài bạn khác cũng giải được bài toán với kết quả $f(\sqrt[n]{r}) = \sqrt[n]{r}$ khi $r$ hữu tỷ, nhưng không suy nghĩ sâu thêm, tuy cách giải tổng quát lại đơn giản hơn cách giải của các bạn ấy. Phần đông các bạn gửi lời giải đã ngộ nhận rằng hàm $f$ *liên tục*, giả thiết này không có trong đầu bài toán.

*P.Q.G.*

## Bài 8/113

**Đề bài.** Dựng một tam giác biết bán kính các đường tròn nội tiếp và ngoại tiếp và độ dài một cạnh.

**Lời giải.**

### 1. Phân tích

Giả sử đã dựng được tam giác $ABC$ biết độ dài cạnh $BC$ bằng $a = 2a'$, bán kính $R$ của đường tròn ngoại tiếp và bán kính $r$ của đường tròn nội tiếp. Như vậy cạnh $BC$ là một dây cung có độ dài $a = 2a'$ đã cho của đường tròn $(O, R)$: bài toán quy về dựng đỉnh $A$ của tam giác cần tìm. Nối $A$ với tâm $I$ của đường tròn nội tiếp; kéo dài $AI$ gặp đường tròn ngoại tiếp ở $J$. Dễ thấy rằng $J$ là trung điểm của cung $BC$ không chứa đỉnh $A$, và nằm khác phía với $I$ đối với đường thẳng $(BC)$. Do đó đỉnh $A$ cần tìm là giao điểm thứ hai của đường tròn $(O, R)$ với đường thẳng $(IJ)$ nối tâm $I$ của đường tròn nội tiếp và trung điểm $J$ của một trong hai cung $BC$ của đường tròn $(O, R)$.

Bài toán quy về dựng tâm $I$ của đường tròn nội tiếp.

Ta có: $\widehat{BIC} = 180^\circ - (\widehat{B} + \widehat{C})/2 = 90^\circ + \widehat{A}/2$, vậy $I$ nằm trên cung chứa góc $\alpha = 90^\circ + \widehat{A}/2$ căng dây $BC$ và nằm về phía không chứa điểm $J$ đối với đường thẳng $(BC)$. Dễ chứng minh được cung chứa góc này là một cung của đường tròn $(v)$ tâm $J$, bán kính $JB = JC$. Mặt khác, $I$ cách $(BC)$ một khoảng bằng $r$ cho trước, nên $I$ nằm trên đường thẳng $\Delta \parallel (BC)$ và cách $BC$ một khoảng bằng $r$; $\Delta$ nằm khác phía với điểm $J$ đối với đường thẳng $(BC)$. Vậy tâm $I$ đường tròn nội tiếp là một trong các giao điểm của đường thẳng $\Delta$ và đường tròn $v\,(J, r' = JB)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/116/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Cách dựng tam giác ABC biết a, R, r">
  <figcaption>Hình 1</figcaption>
</figure>

### 2. Cách dựng

Từ những điều phân tích ở trên, ta suy ra cách dựng tam giác $ABC$, trình tự như sau (xem h.1):

- Dựng đường tròn $(O, R)$, sau đó dựng dây cung $BC = a = 2a'$ (cố nhiên phải thỏa mãn điều kiện $a \le 2R$, hay là $a' \le R$).
- Kẻ bán kính $OJ \perp BC$, $J$ là trung điểm của một trong các cung $BC$ của đường tròn $(O, R)$ rồi dựng đường tròn $v\,(J, r' = JB)$.
- Dựng đường thẳng $\Delta \parallel (BC)$, cách $(BC)$ một khoảng bằng $r$ và nằm khác phía với $J$ đối với $(BC)$.
- $\Delta$ cắt $v$ ở $I$; kéo dài $JI$ cắt đường tròn $(O)$ ở $A$. $ABC$ chính là tam giác phải dựng.

### 3. Chứng minh

Theo cách dựng, tam giác $ABC$ có cạnh $BC$ có độ dài $a\; (= 2a')$ cho trước, đường tròn ngoại tiếp có bán kính $R$. Chỉ còn phải chứng minh rằng đường tròn $(I)$, tâm $I$ bán kính $r$ chính là đường tròn nội tiếp tam giác $ABC$ (Cách chứng minh không khó, các bạn tự tìm).

### 4. Biện luận

Muốn cho bài toán có lời giải, trước hết phải có điều kiện $a = 2a' \le 2R$ hay $a' \le R$. Sau đó xét hai trường hợp có thể xảy ra: $a' = R$ và $a' < R$.

**a) $a' = R$.**

Gọi $H$ là giao điểm của $\Delta$ và $(OJ)$. Thế thì, để bài toán có nghiệm, tức là để $\Delta$ cắt đường tròn $v\,(J, r' = JB)$, ta phải có:

$$JH \le JB.$$

Nhưng $JH = JO + OH = R + r$, $JB = R\sqrt{2}$, nên:

$$JH \le JB \Leftrightarrow r \le R(\sqrt{2} - 1).$$

- Nếu $r < R(\sqrt{2} - 1)$, $\Delta$ cắt $v$ ở hai điểm $I$ và $I'$ đối xứng với nhau qua đường kính $JJ' \perp BC$; ta được hai điểm $A$ và $A'$ cũng đối xứng với nhau qua đường kính này. Bài toán có một nghiệm hình vì ta xem hai tam giác bằng nhau $ABC$ và $A'BC$ (do đối xứng với nhau qua đường kính $JJ'$) chỉ là một nghiệm hình mà thôi.
- Nếu $r = R(\sqrt{2} - 1)$, $\Delta$ tiếp xúc với $v$, ta được một nghiệm hình: $ABC$ là tam giác vuông cân ở $A$.
- Nếu $r > R(\sqrt{2} - 1)$, $\Delta$ không cắt $v$: bài toán vô nghiệm.

**b) $a' < R$ ($a < 2R$).**

Gọi $K$ là trung điểm của $BC$, $J_1$ là trung điểm của cung nhỏ $BC$, $J_2$ là trung điểm của cung lớn $BC$; $v_1$ là đường tròn tâm $J_1$, bán kính $J_1B$; $v_2$ là đường tròn tâm $J_2$, bán kính $J_2B$; $P_1$ là giao của $J_1J_2$ với $v_1$, $P_2$ là giao của $J_1J_2$ với $v_2$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/116/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Biện luận trường hợp a' nhỏ hơn R với hai đường tròn v1 và v2">
  <figcaption>Hình 2</figcaption>
</figure>

Rõ ràng là đường thẳng $J_1J_2$ qua $O$ và $K$.

Đặt $OK = d$ thì $R > d = \sqrt{R^2 - a'^2}$;

$$\begin{aligned}
KP_1 &= d_1 = J_1B - J_1K = \sqrt{2R(R - d)} - (R - d); \\
KP_2 &= d_2 = J_2B - J_2K = \sqrt{2R(R + d)} - (R + d).
\end{aligned}$$

- Điều kiện để $\Delta_1$ cắt đường tròn $v_1\,(J_1)$ là: $r \le d_1$.
- Điều kiện để $\Delta_2$ cắt đường tròn $v_2\,(J_2)$ là: $r \le d_2$.

($\Delta_1 \parallel BC \parallel \Delta_2$, cách $BC$ một khoảng bằng $r$, $\Delta_i$ ở khác phía với $J_i$ đối với đường thẳng $BC$).

Ta nhận thấy rằng $d_1 = KP_1 > KP_2 = d_2$. Thật vậy:

$$\begin{aligned}
d_1 > d_2 &\Leftrightarrow \sqrt{2R(R - d)} - (R - d) > \sqrt{2R(R + d)} - (R + d) \\
&\Leftrightarrow 2d > \sqrt{2R}\left(\sqrt{R + d} - \sqrt{R - d}\right) \\
&\Leftrightarrow 4d^2 > 2R\left(R + d - 2\sqrt{R^2 - d^2} + R - d\right) \\
&\Leftrightarrow 4(R^2 - a'^2) > 2R(2R - 2a') = 4R^2 - 4Ra' \\
&\Leftrightarrow a'(R - a') > 0.
\end{aligned}$$

Bất đẳng thức cuối cùng đúng vì $0 < a' < R$.

Từ đó suy ra:

- Nếu $r \le d_2$: bài toán có hai nghiệm hình (một tam giác nhọn và một tam giác tù).
- Nếu $d_2 < r \le d_1$: bài toán có $1$ nghiệm hình, tam giác $ABC$ cần tìm là một tam giác nhọn.
- Nếu $r > d_1$: bài toán vô nghiệm.

**Nhận xét.** Bạn *Cam Minh Trí* — học sinh lớp 10C8, trường cấp 3 Lê Hồng Phong, thành phố Hồ Chí Minh có lời giải tốt nhất. Lời giải của bạn Trí trình bày gọn và sáng sủa, đặc biệt phần biện luận tốt nhất, đầy đủ nhất và chặt chẽ nhất so với lời giải của các bạn khác. Một số bạn có cách phân tích khác đưa đến cách dựng khác với lời giải trên đây do áp dụng hệ thức Ơ-le: $d^2 = R^2 - 2Rr$, trong đó $d$ là khoảng cách $OI$ giữa tâm các đường tròn nội và ngoại tiếp. Giải theo hướng này phần chứng minh phức tạp hơn nhiều và lời giải của nhiều bạn giải theo hướng này thiếu chặt chẽ.

*Nguyễn Đăng Phất*
