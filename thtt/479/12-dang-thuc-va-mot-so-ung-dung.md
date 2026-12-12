---
layout: thtt_article
title: "Đẳng thức và một số ứng dụng"
slug: 12-dang-thuc-va-mot-so-ung-dung
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Anh (THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 479
month: "05"
year: 2017
magazine_pages: "32–37"
pages: [34, 35, 36, 37, 38, 39]
lang: vi
permalink: /thtt/479/12-dang-thuc-va-mot-so-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong Toán học nói chung và Toán sơ cấp nói riêng, không ít lần bạn đọc đã bắt đầu một lời giải của một bài toán bằng một hằng đẳng thức (một công thức) nào đó. Đôi lúc nó khá tự nhiên vì hình dáng của bài toán nhưng cũng không thiếu các bài toán mà lời giải của nó các đẳng thức xuất hiện không hề dự báo trước. Bài viết một phần sẽ điểm qua các bài toán như vậy, một phần sẽ đưa ra một số định hướng sáng tác một bài toán từ một đẳng thức, và quan trọng nhất là khai thác một mảng nhỏ mà bình thường sẽ khó thấy đẳng thức có thể áp dụng được.

## I. Đẳng thức và một số ứng dụng

### A. Đẳng thức trong chứng minh bất đẳng thức

Việc sử dụng đẳng thức để chứng minh bất đẳng thức thường thì không mấy hiệu quả, đơn giản vì lượng thời gian giới hạn rất khó để suy nghĩ ra đẳng thức xuất phát ban đầu, tuy nhiên với một người ra đề thì đây là một hướng khá thú vị. Bằng cách xuất phát từ một đẳng thức ta bỏ đi vài số hạng (hoặc biến đổi nó) để từ đó sinh ra một bất đẳng thức. Độ khó dễ của bất đẳng thức khi ấy được quyết định bởi đẳng thức được chọn ban đầu, đại lượng mà ta bớt đi thậm chí kể cả cách mà ta giấu đi lượng đã bỏ bớt.

**Thí dụ 1 (Bunyakovsky).** *Với bốn số thực tùy ý $a_1, a_2, b_1, b_2$ ta luôn có:*
$$(a_1^2 + a_2^2)(b_1^2 + b_2^2) \ge (a_1 b_1 + a_2 b_2)^2.$$

*Phân tích và lời giải.* BĐT là hệ quả của đẳng thức Lagrange sau:
$$(a_1^2 + a_2^2)(b_1^2 + b_2^2) = (a_1 b_1 + a_2 b_2)^2 + (a_1 b_2 - a_2 b_1)^2.$$
Khi đó chỉ việc bỏ đi $(a_1 b_2 - a_2 b_1)^2$ và ta được một bài toán BĐT.

*Nhận xét.* Đẳng thức Lagrange tổng quát là:
$$(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) = (a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2 + \sum_{1 \le i < j \le n} (a_i b_j - a_j b_i)^2.$$
Tương tự như trên ta bỏ đi $\sum\limits_{1 \le i < j \le n} (a_i b_j - a_j b_i)^2$ và được BĐT Bunyakovsky trong trường hợp tổng quát:
$$(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) \ge (a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2.$$

Thay vì bỏ đi một số hạng, ta sẽ biến đổi hoặc đánh giá số hạng đó (đánh giá càng khéo léo, BĐT thu được sẽ càng khó). Thí dụ sau cho ta thấy điều đó.

**Thí dụ 2 (TH&TT – T7/420).** *Với ba số thực không âm $a, b, c$ có tổng bằng $1$. Chứng minh rằng:*
$$(a^2 + 1)(b^2 + 1)(c^2 + 1) \ge \left(\frac{10}{9}\right)^3.$$

*Phân tích và lời giải.* Sử dụng hằng đẳng thức Lagrange và giả thiết ta được:
$$(a^2 + 1)(b^2 + 1)(c^2 + 1) = \left[(a + b)^2 + (ab - 1)^2\right](c^2 + 1) = (ac + bc + ab - 1)^2 + (a + b + c - abc)^2 = (ab + bc + ca - 1)^2 + (1 - abc)^2.$$

Rõ ràng nếu ta bỏ đi hạng tử $(1 - abc)^2$ sẽ không đủ mạnh để chứng minh bài toán, nghĩa là thay vì bỏ đi một hạng tử, người sáng tác đã đánh giá các hạng tử với nhau để thu được giá trị nhỏ nhất. Ta có:
$$(ab + bc + ca)^2 \ge 3abc(a + b + c) = 3abc \Rightarrow (1 - abc)^2 \ge \left[1 - \frac{(ab + bc + ca)^2}{3}\right]^2.$$
Do vậy ta chỉ cần chứng minh:
$$\left[1 - \frac{(ab + bc + ca)^2}{3}\right]^2 + (ab + bc + ca - 1)^2 \ge \left(\frac{10}{9}\right)^3.$$
Đến đây ta chỉ việc khảo sát hàm số với chú ý rằng $ab + bc + ca \le \dfrac{(a + b + c)^2}{3} = \dfrac{1}{3}$.

Ngoài cách xử lý các hạng tử thay vì bỏ đi từ đẳng thức ta có thể "che giấu" đi bằng cách thay các biến trong đẳng thức bởi một biểu thức khác. Vẫn là đẳng thức Lagrange ta xét thí dụ sau:

**Thí dụ 3.** *Với ba số thực không âm $a, b, c$ có tổng bằng $3$. Chứng minh rằng:*
$$(a^2 - a + 1)(b^2 - b + 1)(c^2 - c + 1) \ge 1.$$

*Phân tích và lời giải.* Nhận xét các tam thức bậc hai luôn dương: $a^2 - a + 1 = \left(a - \dfrac{1}{2}\right)^2 + \left(\dfrac{\sqrt{3}}{2}\right)^2 > 0, \dots$ Do vậy BĐT được viết lại là:
$$\left[\left(a - \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2\right]\left[\left(b - \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2\right]\left[\left(c - \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2\right] \ge 1.$$

Đặt $x = a - \dfrac{1}{2}, y = b - \dfrac{1}{2}, z = c - \dfrac{1}{2}$. Dùng đẳng thức Lagrange:
$$VT = \left[\left(\frac{\sqrt{3}}{2}x + \frac{\sqrt{3}}{2}y\right)^2 + \left(\frac{3}{4} - xy\right)^2\right]\left[z^2 + \left(\frac{\sqrt{3}}{2}\right)^2\right] = \left(\frac{9}{8} - xyz\right)^2 + \left[\frac{3\sqrt{3}}{8} - \frac{\sqrt{3}}{2}(xy + yz + zx)\right]^2.$$

Ta có $(xy + yz + zx)^2 \ge 3xyz(x + y + z) \Rightarrow (xy + yz + zx)^2 \ge \dfrac{9}{2}xyz$. Ta cần chứng minh:
$$\left[\frac{9}{8} - \frac{2}{9}(xy + yz + zx)^2\right]^2 + \left[\frac{3\sqrt{3}}{8} - \frac{\sqrt{3}}{2}(xy + yz + zx)\right]^2 \ge 1.$$
Vì $3(xy + yz + zx) \le (x + y + z)^2 = \dfrac{9}{4}$ nên bằng công cụ hàm số ta dễ dàng chứng minh được BĐT trên.

*Nhận xét.* Một bài toán tương tự mà người viết chưa tìm được lời giải bằng đẳng thức: *Với $n$ số thực không âm $a_1, a_2, \dots, a_n$ có tổng bằng $1$ ta luôn có $(a_1^2 + 1)(a_2^2 + 1)\dots(a_n^2 + 1) \ge \left(\dfrac{n^2 + 1}{n^2}\right)^n$.* Với $n = 3$ ta được đề toán T7/420 TH&TT.

Tiếp theo ta đến với **Công thức khai triển Taylor**: Nếu $f$ có đạo hàm liên tục cấp $n$ trên $[a; b]$ và có đạo hàm cấp $n + 1$ trên $(a; b)$ thì:
$$f(x) = f(x_0) + \frac{f'(x_0)}{1!}(x - x_0) + \frac{f''(x_0)}{2!}(x - x_0)^2 + \dots + \frac{f^{(n)}(x_0)}{n!}(x - x_0)^n + \frac{f^{(n+1)}(c)}{(n + 1)!}(x - x_0)^{n+1}$$
với $c$ nằm giữa $x$ và $x_0$.

*Ý tưởng:* Trong khai triển Taylor của một hàm số kết hợp với điều kiện đạo hàm giữ dấu, ta bỏ đi một phần luôn không âm hoặc luôn không dương và thu được BĐT.

**Thí dụ 4.** *Với $x$ là số thực không âm. Chứng minh các bất đẳng thức sau:*
a) $e^x \ge 1 + x$.
b) $x - \dfrac{x^2}{2} \le \ln(1 + x) \le x - \dfrac{x^2}{2} + \dfrac{x^3}{3}$.
c) $x - \dfrac{x^3}{6} \le \sin x \le x - \dfrac{x^3}{6} + \dfrac{x^5}{120}$.

*Phân tích và lời giải.* Xét câu a), hàm $f(x) = e^x$ có khai triển Taylor $e^x = 1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots + \dfrac{x^n}{n!} + \dots$ Rõ ràng phần dư $\dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots \ge 0$ nên khi bỏ ra thì BĐT hiển nhiên đúng. Hai câu còn lại mời bạn đọc tự thử sức.

Dựa trên công thức khai triển Taylor ta có thể lý giải nguồn gốc của **Phương pháp tiếp tuyến**:
- Nếu $f''(x) \ge 0, \forall x \in [a; b]$ thì $f(x) \ge f(x_0) + f'(x_0)(x - x_0), \forall x_0 \in [a; b]$.
- Nếu $f''(x) \le 0, \forall x \in [a; b]$ thì $f(x) \le f(x_0) + f'(x_0)(x - x_0), \forall x_0 \in [a; b]$.

*Kết thúc phần này mời bạn đọc thử sức với ba bài toán sau:*

- **Bài toán 1 (JBMO TST 2015).** Với ba số thực dương $a, b, c$, chứng minh rằng:
  $$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9 + 3\sqrt[3]{\frac{(a - b)^2(b - c)^2(c - a)^2}{a^2 b^2 c^2}}.$$
- **Bài toán 2 (Olympic 30/4 năm 2001).** Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:
  $$(1 + \sin A)(1 + \sin B)(1 + \sin C) < e^{\frac{3\sqrt{3}}{2}}.$$
- **Bài toán 3 (O291, Olympiad problems – Mathematical reflections).** Với ba số thực dương $a, b, c$ chứng minh rằng:
  $$\frac{a^2}{\sqrt{4a^2 + ab + 4b^2}} + \frac{b^2}{\sqrt{4b^2 + bc + 4c^2}} + \frac{c^2}{\sqrt{4c^2 + ca + 4a^2}} \ge \frac{a + b + c}{3}.$$

### B. Đẳng thức trong tổ hợp

Trong phần này ta chỉ tập trung vào đẳng thức quen thuộc:
$$(a + b)^n = C_n^0 a^n + C_n^1 a^{n-1}b + C_n^2 a^{n-2}b^2 + \dots + C_n^{n-1}ab^{n-1} + C_n^n b^n.$$

**Hướng 1.** Thay $a, b$ bằng các giá trị cụ thể.
- **Thí dụ 5.** ($a = b = 1$) Với $n$ là số nguyên dương. Chứng minh rằng: $C_n^0 + C_n^1 + \dots + C_n^n = 2^n$.
- **Thí dụ 6.** ($a = -b = 1$) Với $n$ là số nguyên dương. Chứng minh rằng: $C_{2n}^0 + C_{2n}^2 + \dots + C_{2n}^{2n} = C_{2n}^1 + C_{2n}^3 + \dots + C_{2n}^{2n-1}$.

**Hướng 2.** Thực hiện những phép biến đổi sơ cấp: Đạo hàm, tích phân, nhân các biểu thức... Thay $a = 1, b = x$ và lấy đạo hàm, tích phân ta được:
- **Thí dụ 7.** Với $n$ là số nguyên dương, chứng minh rằng:
  a) $2^{n-1} \cdot n = C_n^1 + 2C_n^2 + \dots + nC_n^n$.
  b) $1 \cdot 2 \cdot C_{2017}^2 + 2 \cdot 3 \cdot C_{2017}^3 + \dots + 2016 \cdot 2017 \cdot C_{2017}^{2017} = 2017 \cdot 2016 \cdot 2^{2015}$.
  c) $\dfrac{2^{n+1} - 1}{n + 1} = C_n^0 + \dfrac{1}{2}C_n^1 + \dots + \dfrac{1}{n + 1}C_n^n$.
- **Thí dụ 8.** Cho $n$ là số nguyên dương.
  a) *(B – 2003)* Tính tổng $S = C_n^0 + \dfrac{2^2 - 1}{2}C_n^1 + \dfrac{2^3 - 1}{2}C_n^2 + \dots + \dfrac{2^{n+1} - 1}{2}C_n^n$.
  b) *(A – 2007)* Chứng minh rằng $\dfrac{1}{2}C_{2n}^1 + \dfrac{1}{4}C_{2n}^3 + \dots + \dfrac{1}{2n}C_{2n}^{2n-1} = \dfrac{2^{2n} - 1}{2n + 1}$.
- **Thí dụ 9.** (Từ $(x + 1)^n(x + 1)^n = (x + 1)^{2n}$) Với $n$ là số nguyên dương. Chứng minh rằng: $(C_n^0)^2 + (C_n^1)^2 + \dots + (C_n^n)^2 = C_{2n}^n$.
- **Thí dụ 10.** (Từ $(1 - x^2)^{2n} = (1 - x)^{2n}(1 + x)^{2n}$ và $[2x + (1 + x)]^m(1 + x)^n = (3x + 1)^m(1 + x)^n$)
  a) Với $n$ là số nguyên dương, chứng minh rằng $(C_{2n}^0)^2 - (C_{2n}^1)^2 + (C_{2n}^2)^2 - \dots + (-1)^k(C_{2n}^k)^2 + \dots + (C_{2n}^{2n})^2 = (-1)^n C_{2n}^n$.
  b) Với hai số $m, n$, $m \le n$, chứng minh rằng $\displaystyle\sum_{k=0}^m 3^k C_m^k C_n^{n-k} = \sum_{k=0}^m 2^k C_m^k C_{m+n-k}^m$.
- **Thí dụ 11.** (Từ $\displaystyle\int_0^1 \left[x^3((x + 1)^n)'\right]\,dx$) Với $n$ là số nguyên dương, chứng minh rằng:
  $$\frac{C_n^1}{4} + \frac{2 \cdot C_n^2}{5} + \dots + \frac{n C_n^n}{n + 3} = \frac{2^n(n^3 + 5n - 6) + 6}{(n + 3)(n + 2)(n + 1)}.$$

*Bài tập tự luyện:*
- **Bài toán 4 (A – 2008).** Cho khai triển $(1 + 2x)^n = a_0 + a_1 x + \dots + a_n x^n$, trong đó $n$ là số nguyên dương và các hệ số $a_0, a_1, \dots, a_n$ thỏa mãn $a_0 + \dfrac{a_1}{2^1} + \dfrac{a_2}{2^2} + \dots + \dfrac{a_n}{2^n} = 4096$. Tìm số lớn nhất trong các số $a_0, a_1, \dots, a_n$.
- **Bài toán 5.** Cho khai triển $(1 - 2017x)^{2018} = a_0 + a_1 x + \dots + a_{2018}x^{2018}$. Tính tổng $S = |a_0| + 2|a_1| + 3|a_2| + \dots + 2018|a_{2017}| + 2019|a_{2018}|$.
- **Bài toán 6.** Chứng minh rằng $\displaystyle\sum_{k=0}^{252} \left(4^{252-k} \cdot C_{1008}^{504+2k} \cdot C_{504+2k}^k\right) = C_{2016}^{504}$.

### C. Đẳng thức trong giải phương trình hàm

**Thí dụ 12 (HSG lớp 10, Vĩnh Phúc, hệ THPT chuyên, năm 2010 – 2011).** *Giả sử $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn $f(1) > 0$ và $f(m^2 + 2n^2) = (f(m))^2 + 2(f(n))^2$ với mọi $m, n \in \mathbb{N}$. Tính giá trị $f(2); f(2011)$.*

*Phân tích và lời giải.* Ta thử tính vài giá trị đầu và nhận thấy $f(n) = n$ với $n = 0, 1, 2, 3, 4$. Ta chứng minh $f(n) = n$ với mọi $n$ theo hai cách:

*Cách 1.* Ta có đẳng thức $k^2 + 2(k - 3)^2 = (k - 4)^2 + 2(k - 1)^2$. Giả sử $f(n) = n, \forall n \le n_0$ ($n_0 \ge 4$). Ta có:

$$(f(n_0 + 1))^2 + 2(n_0 - 2)^2 = (f(n_0 + 1))^2 + 2(f(n_0 - 2))^2 = f\left((n_0 + 1)^2 + 2(n_0 - 2)^2\right)$$

$$= f\left((n_0 - 3)^2 + 2n_0^2\right) = (f(n_0 - 3))^2 + 2(f(n_0))^2 = (n_0 - 3)^2 + 2n_0^2 \Rightarrow (f(n_0 + 1))^2 = (n_0 + 1)^2 \Rightarrow f(n_0 + 1) = n_0 + 1.$$

Vậy bằng phương pháp quy nạp ta được $f(n) = n, \forall n$.

*Cách 2.* Sử dụng quy nạp kết hợp với hai đẳng thức:
$$\begin{cases} (2k + 1)^2 + 2(k - 1)^2 = (2k - 1)^2 + 2(k + 1)^2 \\ (2k + 2)^2 + 2(k - 2)^2 = (2k - 2)^2 + 2(k + 2)^2. \end{cases}$$
- Nếu $n_0$ chẵn thì $n_0 + 1 = 2k + 1$ ($k \ge 2$): $f[(2k + 1)^2 + 2(k - 1)^2] = f[(2k - 1)^2 + 2(k + 1)^2] \Rightarrow f(2k + 1) = 2k + 1$.
- Nếu $n_0$ lẻ thì $n_0 + 1 = 2k + 2$ ($k \ge 2$): $f[(2k + 2)^2 + 2(k - 2)^2] = f[(2k - 2)^2 + 2(k + 2)^2] \Rightarrow f(2k + 2) = 2k + 2$.

Vậy trong mọi trường hợp ta đều có $f(n) = n$ với mọi $n$.

**Thí dụ 13.** *Giả sử $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn $f(1) > 0$ và $f(m^2 + 5n^2) = [f(m)]^2 + 5[f(n)]^2$ với mọi $m, n \in \mathbb{N}$. Tính giá trị $f(2017)$.*

*Phân tích và lời giải.* Tính các giá trị đầu:
- $f(0) = 6[f(0)]^2 \Rightarrow f(0) = 0$; $f(1) = [f(1)]^2 + 5[f(0)]^2 \Rightarrow f(1) = 1$; $f(5) = f(0^2 + 5 \cdot 1^2) = 5$; $f(6) = f(1^2 + 5 \cdot 1^2) = 6$.
- $[f(2)]^4 + 5 = [f(4)]^2 + 5[f(1)]^2 = f(4^2 + 5 \cdot 1^2) = f(21) = f(1^2 + 5 \cdot 2^2) = 1 + 5[f(2)]^2 \Rightarrow [f(2)]^4 + 4 = 5[f(2)]^2 \Rightarrow f(2) \in \{1, 2\}$. Nếu $f(2) = 1$ thì $[f(3)]^2 = f(9) = f(2^2 + 5 \cdot 1^2) = 6$ (vô lý), nên $f(2) = 2$.
- Suy ra $f(4) = 4, f(3) = 3, f(7) = 7, f(8) = 8, f(9) = 9$. Tóm lại $f(n) = n$ với $n = 0, 1, \dots, 9$.

*Cách 1.* Xét đẳng thức $x^2 + 5(x - 6)^2 = (x - 10)^2 + 5(x - 4)^2$. Quy nạp được $f(n) = n, \forall n$.

*Cách 2.* Quy nạp với 5 đẳng thức $(5k + r)^2 + 5(k - r)^2 = (5k - r)^2 + 5(k + r)^2$ ($r = 1, 2, 3, 4, 5$).

*Nhận xét.* Đẳng thức tổng quát: $x^2 + k(x - k - 1)^2 = (x - 2k)^2 + k(x + 1 - k)^2$.

*Cách 3.* Dùng đẳng thức $x^2 + 5(x - 3)^2 = (x - 5)^2 + 5(x - 2)^2$, chỉ cần tính 5 giá trị ban đầu!

**Thí dụ 14.** *Giả sử $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn $f(1) > 0, f(3) = 3, f(5) = 5, f(7) = 7$ và*
$$f(a^8 + 36b^8 + 126c^8 + 84d^8 + 9e^8) = [f(a)]^8 + 36[f(b)]^8 + 126[f(c)]^8 + 84[f(d)]^8 + 9[f(e)]^8$$
*với mọi $a, b, c, d, e \in \mathbb{N}$. Tính $f(2017)$.*

*Phân tích và lời giải.* Sử dụng đẳng thức:
$$x^8 + 36(x + 2)^8 + 126(x + 4)^8 + 84(x + 6)^8 + 9(x + 8)^8 = 9(x + 1)^8 + 84(x + 3)^8 + 126(x + 5)^8 + 36(x + 7)^8 + (x + 9)^8$$
kết hợp quy nạp. Tính 9 giá trị đầu: $f(0) = 0, f(1) = 1$, $[f(2)]^8 = f(256) = 256[f(1)]^8 \Rightarrow f(2) = 2$, $f(4^8) = 256[f(2)]^8 \Rightarrow f(4) = 4$, $f(6^8) = 256[f(3)]^8 \Rightarrow f(6) = 6$, $f(8^8) = 256[f(4)]^8 \Rightarrow f(8) = 8$, $f(9 \cdot 1^8) = 9[f(1)]^8 \Rightarrow f(9) = 9$. Suy ra $f(n) = n, \forall n$ nên $f(2017) = 2017$.

*Bài tập tự luyện:*
- **Bài toán 7.** Tìm tất cả các hàm $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn $f(1) > 0$ và $f(m^2 + 3n^2) = [f(m)]^2 + 3[f(n)]^2$ với mọi $m, n \in \mathbb{N}$.
- **Bài toán 8.** Giả sử $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn $f(1) > 0$ và $f(m^2 + 4n^2) = [f(m)]^2 + 4[f(n)]^2$ với mọi $m, n \in \mathbb{N}$. Tính giá trị $f(2017)$.
- **Bài toán 9 (Vietnam TST – 2005).** Tìm tất cả các hàm $f : \mathbb{Z} \to \mathbb{Z}$ sao cho $f(x^3 + y^3 + z^3) = [f(x)]^3 + [f(y)]^3 + [f(z)]^3$ với mọi số nguyên $x, y, z$.

## II. Kết luận

Rõ ràng các bài toán được sáng tác trên quan điểm đẳng thức thường là rất khó và không nhiều cách giải, nhưng lại là mảnh đất hứa hẹn để người học Toán có thể thỏa sức sáng tạo. Bài viết chưa đề cập đến cách để nhận dạng bài toán nên hay không nên đi theo hướng đẳng thức (điều này là rất quan trọng nhất là trong thi cử), cách phát hiện ra đẳng thức đã bị giấu đi, ... Hy vọng sẽ nhận được nhiều trao đổi hơn từ bạn đọc.
