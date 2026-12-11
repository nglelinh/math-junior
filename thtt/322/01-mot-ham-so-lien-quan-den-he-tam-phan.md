---
layout: thtt_article
title: "Một hàm số liên quan đến hệ tam phân"
slug: "01-mot-ham-so-lien-quan-den-he-tam-phan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Trọng Tuấn (GV THPT chuyên Hùng Vương, Pleiku, Gia Lai)"
issue: 322
month: "04"
year: 2004
magazine_pages: "Bìa 2, 8–9"
pages: "Bìa 2, 8–9"
lang: vi
permalink: /thtt/322/01-mot-ham-so-lien-quan-den-he-tam-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/banner-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/portrait-nguyen-trong-tuan.webp' | relative_url }}" alt="Chân dung nhà giáo Nguyễn Trọng Tuấn">
  <figcaption>Nhà giáo Nguyễn Trọng Tuấn — GV THPT chuyên Hùng Vương, Pleiku, Gia Lai</figcaption>
</figure>

*Nhà giáo **Nguyễn Trọng Tuấn** sinh ngày 10-3-1964 tại Hoài Thanh, Hoài Nhơn, Bình Định. Tốt nghiệp Đại học Sư phạm Quy Nhơn năm 1986. Giảng dạy tại trường THPT Pleiku (1986–1991), THPT Bán công Phan Bội Châu, Pleiku (1991–1992), THPT Hùng Vương, Pleiku, Gia Lai (từ 1993 đến nay). Đã góp phần bồi dưỡng được nhiều học sinh đoạt giải toán quốc gia. Đến với THTT từ thời học cấp II (1977). Đoạt giải nhì trong cuộc thi giải toán năm 1980. Ông coi THTT là tạp chí chuyên ngành về toán sơ cấp rất bổ ích và thiết thực cho học sinh và giáo viên; THTT đã để lại những dấu ấn khó quên trong thời học sinh và là niềm an ủi, động viên lớn lao trên bước đường nghề nghiệp hiện nay. Ông mong THTT đến với nhiều bạn đọc hơn nữa, nhất là với học sinh Tây Nguyên.*

Bài viết này xuất phát từ một đề toán thi Olympic Toán châu Mỹ La tinh năm 1991 sau đây:

**Bài toán:** *Cho $f$ là một hàm số không giảm trên đoạn $[0; 1]$ thỏa mãn đồng thời các điều kiện sau đây:*
1. $f(0) = 0$;
2. $f(1 - x) = 1 - f(x)$ *với mọi $x$ thuộc $[0; 1]$;*
3. $f\left(\dfrac{x}{3}\right) = \dfrac{f(x)}{2}$ *với mọi $x$ thuộc $[0; 1]$.*

*Hãy tính $f\left(\dfrac{18}{1991}\right)$.*

Khi tìm tòi lời giải bài này (tôi không có đáp án), tôi đã xét một số tính chất của hàm số $f(x)$ trên, từ đó rút ra cách tính giá trị của hàm số $f(x)$ tại một giá trị bất kì của $x$ trong $[0; 1]$. Từ giả thiết (GT) của đề bài, ta cần biểu diễn số thuộc $[0; 1]$ trong hệ tam phân và biết một số tính chất của sự biểu diễn này.

### I. Biểu diễn số trong hệ tam phân

Tương tự như hệ thập phân, trong hệ tam phân dùng 3 chữ số là $0, 1, 2$, các chữ số ở hai hàng liên tiếp gấp nhau 3 lần.

**Mệnh đề 1.** Mỗi số thực $x$ với $0 \le x < 1$ đều biểu diễn được trong hệ tam phân, nghĩa là $x$ có dạng
$$x = \sum_{i=1}^{\infty} \frac{a_i}{3^i} = \frac{a_1}{3} + \frac{a_2}{3^2} + \frac{a_3}{3^3} + \dots$$
trong đó $a_i \in \{0, 1, 2\}$ với $i = 1, 2, 3, \dots$

Sự biểu diễn này là duy nhất không kể trường hợp $a_i = 2$ với mọi $i \ge n$ kể từ một chỉ số $n$ ($n \ge 1$) nào đó trở đi.

Ở bài này ta viết số $0 \le x < 1$ trong hệ tam phân dưới dạng $x = \overline{0,a_1a_2a_3\dots}$, còn $1 = \overline{1,00\dots}$ với $a_i = 0$ ($i = 1, 2, \dots$).

Bạn đọc có thể xem chứng minh chi tiết mệnh đề (MĐ) trên trong cuốn sách *Số học thuật toán* của tác giả Hà Huy Khoái, NXB Khoa học, 1997.

**Chú ý rằng:**
1. $0 = \overline{0,0}$;
2. Nếu $x = \overline{0,a_1\dots a_n a_{n+1}\dots}$ ($x < 1$) trong đó $a_i = 2$ với mọi $i \ge n + 1$, còn $a_n \in \{0, 1\}$ ($n \ge 1$) thì viết $x$ trong dạng $x = \overline{0,a_1\dots a_{n-1}a}$ với $a = a_n + 1$ để cách viết là duy nhất.
3. $\overline{0,a_1a_2\dots a_n} = 3 \cdot \overline{(0,0a_1a_2\dots a_n)}$.
   Tổng quát:
   $$\overline{0,a_{n+1}\dots a_{n+m}} = 3^n \cdot \overline{0,0\dots 0a_{n+1}\dots a_{n+m}} \quad \text{với } a_i = 0\ (i = 1, 2, \dots, n).$$

Để tìm sự biểu diễn này đối với $0 < x < 1$, ta làm như sau:

Đặt $3x = a_1 + x_1$ với $0 \le x_1 < 1$ thì $a_1 = [3x]$ là phần nguyên của $3x$ và $0 \le a_1 < 3$ nên $a_1 \in \{0, 1, 2\}$. Lại đặt $3x_1 = a_2 + x_2$ với $0 \le x_2 < 1$ ta được $a_2 = [3x_1]$. Cứ tiếp tục như thế ta được $x = \overline{0,a_1a_2\dots}$

**Mệnh đề 2.** Giả sử các số $x, x_0$ thuộc $[0; 1]$ viết trong hệ tam phân là:
$$x = \overline{0,a_1a_2\dots a_n} \quad \text{và} \quad x_0 = \overline{0,b_1b_2\dots b_n}$$
trong đó $a_i, b_i \in \{0, 1, 2\}$ với $i = 1, 2, \dots, n-1$ và $a_n, b_n \in \{1, 2\}$. Thế thì $x + x_0 = 1$ khi và chỉ khi $a_i + b_i = 2$ ($i = 1, 2, \dots, n-1$), $a_n + b_n = 3$.

Chứng minh điều kiện đủ không khó khăn, còn điều kiện cần có thể suy ra từ tính chất duy nhất của cách biểu diễn số trong hệ tam phân.

### II. Một số tính chất của hàm $f(x)$

**Tính chất 1.**
- a) $f(1) = 1$.
- b) $f(\overline{0,1}) = f(\overline{0,2}) = \dfrac{1}{2}$.
- c) $f(\overline{0,0\dots 0a_n\dots a_{n+t}}) = \dfrac{f(\overline{0,a_n\dots a_{n+t}})}{2^{n-1}}$ với $a_i = 0$ ($i = 1, 2, \dots, n-1$).
- d) $f(\overline{0,0\dots 0a_n}) = \dfrac{1}{2^n}$ với $a_i = 0$ ($i = 1, 2, \dots, n-1$) và $a_n \in \{1, 2\}$.

*Chứng minh.*
- a) $f(1) = f(1 - 0) = 1 - f(0) = 1$.
- b) Theo GT (3) và (2) có $f\left(\dfrac{1}{3}\right) = \dfrac{f(1)}{2} = \dfrac{1}{2}$ và $f\left(\dfrac{2}{3}\right) = f\left(1 - \dfrac{1}{3}\right) = 1 - f\left(\dfrac{1}{3}\right) = \dfrac{1}{2}$.
- c) Đặt $\alpha = \overline{0,a_n\dots a_{n+t}}$. Theo GT (3) với $a_i = 0$ ($i = 1, \dots, n-1$) có
  $$f(\overline{0,0\dots 0a_n\dots a_{n+t}}) = f\left(\frac{\alpha}{3^{n-1}}\right) = \frac{1}{2}f\left(\frac{\alpha}{3^{n-2}}\right) = \dots = \frac{1}{2^{n-1}}f(\alpha).$$
- d) Suy ra từ tính chất (TC) 1b, 1c.

**Tính chất 2.** Với $a_i \in \{0, 2\}$ ($i = 1, \dots, n-1$) và $a_n \in \{1, 2\}$ thì
$$f(\overline{0,a_1a_2\dots a_n}) = f(\overline{0,a_1}) + \frac{1}{2}f(\overline{0,a_2}) + \dots + \frac{1}{2^{n-2}}f(\overline{0,a_{n-1}}) + \frac{1}{2^n}.$$
Viết cách khác:
$$f\left(\frac{a_1}{3} + \frac{a_2}{3^2} + \dots + \frac{a_n}{3^n}\right) = f\left(\frac{a_1}{3}\right) + \frac{1}{2}f\left(\frac{a_2}{3}\right) + \dots + \frac{1}{2^{n-2}}f\left(\frac{a_{n-1}}{3}\right) + \frac{1}{2^n}.$$

*Chứng minh.* Bằng quy nạp theo $n$.

Với $n = 1$ theo TC 1b có $f(\overline{0,1}) = f(\overline{0,2}) = \dfrac{1}{2}$: đúng.

Giả sử TC 2 đúng với $n$. Xét $x = \overline{0,a_1a_2\dots a_n a_{n+1}}$, $y = \overline{0,a_2\dots a_n a_{n+1}}$, $x_0 = \overline{0,b_1b_2\dots b_n b_{n+1}}$, $y_0 = \overline{0,b_2\dots b_n b_{n+1}}$ thì $x + x_0 = 1$ và $y + y_0 = 1$.

- Nếu $a_1 = 0$ thì $x = \overline{0,0a_2\dots a_n a_{n+1}}$ và $y = 3x < 1$ nên theo GT (3) và GT quy nạp có:
  $$f(\overline{0,0a_2\dots a_n a_{n+1}}) = f(x) = f\left(\frac{y}{3}\right) = \frac{1}{2}f(y) = \frac{1}{2}f(\overline{0,a_2\dots a_n a_{n+1}})$$
  $$= \frac{1}{2}\left(f(\overline{0,a_2}) + \frac{1}{2}f(\overline{0,a_3}) + \dots + \frac{1}{2^{n-2}}f(\overline{0,a_n}) + \frac{1}{2^n}\right)$$
  $$= f(\overline{0,0}) + \frac{1}{2}f(\overline{0,a_2}) + \frac{1}{2^2}f(\overline{0,a_3}) + \dots + \frac{1}{2^{n-1}}f(\overline{0,a_n}) + \frac{1}{2^{n+1}},$$
  đúng với $n + 1$.

- Nếu $a_1 = 2$ thì $x = \overline{0,2a_2\dots a_n a_{n+1}}$ và $x_0 = \overline{0,0b_2\dots b_n b_{n+1}}$. Có $y_0 = 3x_0 < 1$ nên theo GT (3), (2) và GT quy nạp có:
  $$f(\overline{0,2a_2\dots a_n a_{n+1}}) = f(x) = f(1 - x_0) = 1 - f(x_0)$$
  $$= 1 - \frac{1}{2}f(3x_0) = 1 - \frac{1}{2}f(y_0) = 1 - \frac{1}{2}(1 - f(y)) = \frac{1}{2} + \frac{1}{2}f(y)$$
  $$= \frac{1}{2} + \frac{1}{2}f(\overline{0,a_2\dots a_n a_{n+1}}) = f(\overline{0,2}) + \frac{1}{2}\left(f(\overline{0,a_2}) + \frac{1}{2}f(\overline{0,a_3}) + \dots + \frac{1}{2^{n-2}}f(\overline{0,a_n}) + \frac{1}{2^n}\right)$$
  $$= f(\overline{0,2}) + \frac{1}{2}f(\overline{0,a_2}) + \frac{1}{2^2}f(\overline{0,a_3}) + \dots + \frac{1}{2^{n-1}}f(\overline{0,a_n}) + \frac{1}{2^{n+1}},$$
  đúng với $n + 1$.

Vậy TC 2 đúng với mọi $n$.

**Tính chất 3.** Giả sử $x = \overline{0,a_1a_2\dots a_{n-1}1}$, $y = \overline{0,a_1a_2\dots a_{n-1}2}$ và $z = \overline{0,a_1a_2\dots a_{n-1}1a_{n+1}a_{n+2}\dots}$ trong đó $a_i \in \{0, 2\}$ với $i = 1, 2, \dots, n-1$. Khi đó $f(x) = f(y) = f(z)$.

*Chứng minh.* Do TC 1d có $f\left(\dfrac{1}{3^n}\right) = f\left(\dfrac{2}{3^n}\right)$. Áp dụng TC 2 có:
$$f(x) = f(\overline{0,a_1}) + \frac{1}{2}f(\overline{0,a_2}) + \dots + \frac{1}{2^{n-2}}f(\overline{0,a_{n-1}}) + f\left(\frac{1}{3^n}\right) = f(y).$$
Đặt $t = \overline{0,a_{n+1}a_{n+2}\dots}$ thì $z = x + \dfrac{t}{3^n}$. Vì $0 \le t \le 1$ nên $x \le z \le x + \dfrac{1}{3^n} = y$.

Với $x \le z \le y$ thì $f(x) \le f(z) \le f(y)$ vì $f(x)$ là hàm không giảm, nhưng $f(x) = f(y)$ nên $f(z) = f(x) = f(y)$.

### III. Thuật toán tìm giá trị hàm số $f(x)$

Sử dụng các tính chất trên ta có thuật toán tìm giá trị của hàm số $f(x)$ với bất kì $x$ thuộc $[0; 1]$ như dưới đây.

1. Biểu diễn số $x$ ($0 < x < 1$) trong hệ tam phân:
   $$x = \frac{a_1}{3} + \frac{a_2}{3^2} + \dots + \frac{a_n}{3^n} + \dots = \overline{0,a_1a_2\dots a_n\dots}$$
2. Nếu tồn tại chỉ số $n$ nhỏ nhất mà $a_n = 1$, nghĩa là $a_i \in \{0, 2\}$ ($i = 1, 2, \dots, n-1$). Đặt $y = \overline{0,a_1a_2\dots a_{n-1}1}$. Lúc đó:
   $$f(x) = f(y) = f(\overline{0,a_1}) + \frac{1}{2}f(\overline{0,a_2}) + \dots + \frac{1}{2^{n-2}}f(\overline{0,a_{n-1}}) + \frac{1}{2^n}$$
   với $f(\overline{0,0}) = 0$, $f(\overline{0,1}) = f(\overline{0,2}) = \dfrac{1}{2}$.
3. Nếu $a_i \ne 1$ với mọi $i = 1, 2, \dots$ và dãy $(a_i)$ là hữu hạn, nghĩa là $a_n = 2$ còn $a_j = 0$ với mọi $j = n+1, n+2, \dots$ Lúc đó:
   $$f(x) = f(\overline{0,a_1}) + \frac{1}{2}f(\overline{0,a_2}) + \dots + \frac{1}{2^{n-2}}f(\overline{0,a_{n-1}}) + \frac{1}{2^n}.$$
4. Nếu $a_i \ne 1$ với mọi $i = 1, 2, \dots$ và dãy $(a_i)$ là vô hạn, nghĩa là $a_i \in \{0, 2\}$ với mọi $i = 1, 2, \dots$ Trong trường hợp này nếu dãy $(a_i)$ là vô hạn tuần hoàn thì giá trị $f(x)$ là tổng vô hạn của một cấp số nhân lùi vô hạn. Còn nếu dãy $(a_i)$ vô hạn không tuần hoàn thì giá trị $f(x)$ là một tổng vô hạn của các số dạng
   $$f(x) = f(\overline{0,a_1}) + \frac{1}{2}f(\overline{0,a_2}) + \frac{1}{2^2}f(\overline{0,a_3}) + \dots$$
   được suy ra từ TC 2 và 3.

Ta xét một số ví dụ:

**Ví dụ 1.** Tính $f\left(\dfrac{18}{1991}\right)$.

Trong hệ tam phân có $\dfrac{18}{1991} = \overline{0,000020120\dots}$

Lúc đó:
$$f\left(\frac{18}{1991}\right) = f(\overline{0,0000201}) = \frac{1}{2^5} + \frac{1}{2^7} = \frac{5}{128}.$$

**Ví dụ 2.** Tính $f\left(\dfrac{2002}{2003}\right)$.

Trong hệ tam phân có $\dfrac{2002}{2003} = \overline{0,2222221220\dots}$

Lúc đó:
$$f\left(\frac{2002}{2003}\right) = f(\overline{0,2222221}) = \frac{1}{2} + \frac{1}{2^2} + \frac{1}{2^3} + \frac{1}{2^4} + \frac{1}{2^5} + \frac{1}{2^6} + \frac{1}{2^7} = \frac{127}{128}.$$

**Ví dụ 3.** Tính $f\left(\dfrac{\sqrt{2}}{2}\right)$.

Trong hệ tam phân có $\dfrac{\sqrt{2}}{2} = \overline{0,201002\dots}$

Lúc đó:
$$f\left(\frac{\sqrt{2}}{2}\right) = f(\overline{0,201}) = \frac{1}{2} + \frac{1}{2^3} = \frac{5}{8}.$$

**Ví dụ 4.** Tính $f\left(\dfrac{1}{4}\right)$.

Trong hệ tam phân có $\dfrac{1}{4} = \overline{0,020202\dots}$

Lúc đó:
$$f\left(\frac{1}{4}\right) = \frac{1}{2^2} + \frac{1}{2^4} + \frac{1}{2^6} + \dots = \frac{1}{2^2} \cdot \frac{1}{1 - \dfrac{1}{2^2}} = \frac{1}{3}.$$
