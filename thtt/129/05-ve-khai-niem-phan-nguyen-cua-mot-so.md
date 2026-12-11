---
layout: thtt_article
title: "Về khái niệm «Phần nguyên của một số»"
slug: "05-ve-khai-niem-phan-nguyen-cua-mot-so"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đức Thuần"
issue: 129
month: "1–2"
year: 1983
magazine_pages: "14–16"
lang: vi
permalink: /thtt/129/05-ve-khai-niem-phan-nguyen-cua-mot-so/
---

Để phục vụ cho việc giải các bài toán có liên hệ tới khái niệm «phần nguyên một số», xin nêu sơ lược ở đây khái niệm và một số tính chất đơn giản của *phần nguyên một số* đồng thời giải một vài bài toán giúp bạn đọc làm quen. Phần cuối cùng của bài này, sẽ nói qua về việc vẽ đồ thị hai dạng hàm số có chứa phần nguyên thường hay gặp nhất.

## Khái niệm và các tính chất cơ bản

*Phần nguyên của một số $x$ là số nguyên lớn nhất không vượt quá $x$*, ký hiệu là $[x]$. Chẳng hạn $[3{,}8] = 3$; $[0{,}4] = 0$; $[0] = 0$; $[-1{,}7] = -2$; $[8/3] = 2$; $[\sqrt{15}] = 3$, v.v... Với khái niệm phần nguyên của một số bạn đọc có thể dễ dàng chứng minh các tính chất đơn giản sau đây:

- **I.** Từ đẳng thức $[y] = n$, ta suy ra: 1) $n$ là số nguyên; 2) $y = n + \alpha$ ($0 \le \alpha < 1$); 3) $0 \le y - n < 1$.
- **II.** Nếu $[u] = [v]$ thì $u = m + \alpha$ và $v = m + \beta$ ($0 \le \alpha < 1$ và $0 \le \beta < 1$). Do đó, $u - v = \alpha - \beta$ và $-1 < u - v < 1$.
- **III.** Nếu $[x + y] = x$ thì $x$ là số nguyên, $0 \le y < 1$.
- **IV.** Nếu $n$ là số nguyên thì $[n + x] = n + [x]$.
- **V.** Với mọi số thực $x, y$, $[x + y] \ge [x] + [y]$.
- **VI.** Với $n$ là số nguyên không âm, $[nx] \ge n[x]$.
- **VII.** Với mọi số tự nhiên $N$ và $q$, $[N/q]\cdot q \le N$, $([N/q] + 1)\cdot q > N$.

## Một số bài toán vận dụng

### 1. Giải phương trình

$$\left[\frac{2x - 1}{3}\right] + \left[\frac{4x + 1}{6}\right] = \frac{5x - 4}{3}.$$

Đặt $(2x - 1)/3 = y$, phương trình đã cho có dạng

$$[y] + \left[y + \frac{1}{2}\right] = \frac{5y - 1}{2}$$
$$[2y] = \frac{5y - 1}{2}.$$

Đặt $(5y - 1)/2 = t$, ta sẽ có: $[(4t + 2)/5] = t$, trong đó $t$ là số nguyên.

Theo tính chất I thì $0 \le (4t + 2)/5 - t < 1$. Từ đó, ta suy ra $-3 < t \le 2$. Do đó, $t$ chỉ lấy những giá trị nguyên $-2; -1; 0; 1; 2$ và các giá trị tương ứng của $x$ sẽ là: $-2/5;\ 1/5;\ 4/5;\ 7/5;\ 2$.

### 2. Giải phương trình

$$[-x^2 + 3x] = [x^2 + 1/2]. \qquad (1)$$

Vì $x^2 + 1/2 > 0$ nên $[x^2 + 1/2] \ge 0$. Do đó $[-x^2 + 3x] = [x^2 + 1/2] = n \ge 0\ (2)$, trong đó $n$ là số nguyên.

Biểu thức $x^2 + 1/2$ có thể lấy giá trị lớn bao nhiêu cũng được. Nhưng biểu thức $-x^2 + 3x$ thì không như vậy. Thật thế,

$$-x^2 + 3x = -(x^2 - 3x) = -\big((x - 3/2)^2 - 9/4\big) = \frac{9}{4} - \left(x - \frac{3}{2}\right)^2 \le \frac{9}{4}.$$

Từ đó suy ra rằng, giá trị lớn nhất của $-x^2 + 3x$ là $9/4$. Do đó $[-x^2 + 3x] < 3$, và trong $(2)$ $n$ chỉ có thể lấy những giá trị $0, 1, 2$. Với ba giá trị này, ta có:

$$1)\ \begin{cases} [-x^2 + 3x] = 0 \\ [x^2 + 1/2] = 0 \end{cases} \qquad 2)\ \begin{cases} [-x^2 + 3x] = 1 \\ [x^2 + 1/2] = 1 \end{cases} \qquad 3)\ \begin{cases} [-x^2 + 3x] = 2 \\ [x^2 + 1/2] = 2. \end{cases}$$

Căn cứ vào tính chất I, từ ba hệ phương trình trên, ta suy ra:

$$1)\ \begin{cases} 0 \le -x^2 + 3x < 1 \\ 0 \le x^2 + 1/2 < 1 \end{cases} \qquad 2)\ \begin{cases} 1 \le -x^2 + 3x < 2 \\ 1 \le x^2 + 1/2 < 2 \end{cases} \qquad 3)\ \begin{cases} 2 \le -x^2 + 3x < 3 \\ 2 \le x^2 + 1/2 < 3. \end{cases}$$

Từ ba hệ bất phương trình này, ta rút ra được

$$0 \le x < \frac{3 - \sqrt{5}}{2}; \qquad \frac{\sqrt{2}}{2} \le x < 1; \qquad \frac{\sqrt{3}}{2} \le x < \frac{\sqrt{10}}{2}.$$

Đó là nghiệm của $(1)$.

### 3. Bài toán thực tế về thời gian chuyển quân

*Một đoàn quân bành trướng âm mưu sau một số ngày sẽ chuyển quân hết xuống biên giới. Mỗi ngày chúng định vượt một chặng đường mà số kilômét vừa bằng số ngày đã định để chuyển quân. Nhưng, mỗi ngày chúng trung bình chỉ nhích được $20\text{ km}$ và tính ra cứ $2$ ngày đi chúng lại phải chốt quân một ngày. Do đó, thời gian chuyển quân của chúng kéo dài thêm $37$ ngày nữa. Hỏi, lúc trước, chúng định chuyển quân trong bao nhiêu ngày?*

**Giải.** Đặt $x$ là số ngày dự định chuyển quân. Như vậy, đường chuyển quân dài $x^2\text{ km}$. Nhưng trên thực tế số ngày chuyển quân là $x + 37$, trong đó số ngày nghỉ lại là $[(x + 37)/3]$. Do đó số ngày thực tế đi đường là

$$(x + 37) - \left[\frac{x + 37}{3}\right].$$

Vậy có phương trình:

$$20\left(x + 37 - \left[\frac{x + 37}{3}\right]\right) = x^2.$$

Vì phần nguyên của một số $u$ là số nguyên lớn nhất không vượt quá $u$, nên từ định nghĩa đó, ta suy ra $[u] = u - \alpha$ ($0 \le \alpha < 1$). Ở đây, ta có:

$$\left[\frac{x + 37}{3}\right] = \frac{x + 37}{3} - \alpha,$$

trong đó $\alpha$ chỉ có thể lấy những giá trị $0, 1/3, 2/3$ vì $0 \le \alpha < 1$ và $x + 37$ là số nguyên.

1) Với $\alpha = 0$ thì $[(x + 37)/3] = (x + 37)/3$ và phương trình cần giải biến đổi được thành:

$$3x^2 - 40x - 1480 = 0.$$

Do đó, ta không rút ra được $x$ nguyên.

2) Với $\alpha = 1/3$ thì $[(x + 37)/3] = (x + 36)/3$ và phương trình cần giải biến đổi được thành:

$$3x^2 - 40x - 1500 = 0 \implies x = 30.$$

3) Với $\alpha = 2/3$ thì $[(x + 37)/3] = (x + 35)/3$ và phương trình cần giải biến đổi được thành:

$$3x^2 - 40x - 1520 = 0.$$

Do đó, ta không rút ra được $x$ nguyên.

Vậy đáp số bài toán là $30$ ngày.

### 4. Đếm bội số trong dãy tự nhiên

*Chứng minh trong dãy số tự nhiên $(A)$: $1, 2, 3, 4, \dots, n$ tồn tại $[n/q]$ phần tử chia hết cho số tự nhiên $q$.*

Nếu $q > n$ thì hiển nhiên mệnh đề trên là đúng.

Giả sử $q \le n$. Ta phải chứng minh các phần tử của $(A)$ chia hết cho $q$ là như sau:

$$1\cdot q,\ 2\cdot q,\ \dots,\ [n/q]\cdot q. \qquad (B)$$

Theo tính chất VII, ta có $[n/q]\cdot q \le n$. Do đó số tự nhiên $[n/q]\cdot q$ chia hết cho $q$ có mặt trong dãy số $(A)$. Số $([n/q] + 1)\cdot q$ cũng chia hết cho $q$, nhưng không có mặt trong dãy số $(A)$, vì nó lớn hơn $n$. Như vậy, ta đã chứng minh được các phần tử của $(A)$ chia hết cho $q$ là mọi phần tử $(B)$ mà trong $(B)$ có đúng $[n/q]$ phần tử.

### 5. Số mũ nguyên tố trong $n!$

*Chứng minh: Trong sự phân tích ra thừa số nguyên tố của số $n!$ thì số mũ của thừa số nguyên tố $p$ nào đó sẽ là: $[n/p] + [n/p^2] + \dots + [n/p^m]$, trong đó $p^m \le n$ và $p^{m+1} > n$.*

Theo mệnh đề đã chứng minh trong bài toán 4 thì số các thừa số của tích $1, 2, 3, \dots, n$ chia hết cho $p$ là $[n/p]$, chia hết cho $p^2$ là $[n/p^2]$, chia hết cho $p^3$ là $[n/p^3]$, v.v... Điều này chứng tỏ rằng số lần mà số nguyên tố $p$ có mặt trong sự phân tích $n!$ ra thừa số nguyên tố là bằng tổng $[n/p] + [n/p^2] + \dots + [n/p^m]$ với $p^m \le n$ và $p^{m+1} > n$.

### 6. Tính tổng

$$\left[\frac{n + 1}{2}\right] + \left[\frac{n + 2}{2^2}\right] + \dots + \left[\frac{n + 2^k}{2^{k+1}}\right] + \dots$$

*trong đó $n$ là số tự nhiên.*

*(Bài toán này rút ra từ một trong các bài toán thi toán phổ thông quốc tế tháng 5 năm 1968, tổ chức tại Mátxcơva. Lời giải trình bày sau đây là phỏng theo bài giải của học sinh phổ thông M. Uýnliam (Anh).)*

Trước hết, ta thấy các số hạng của tổng cần tìm có dạng $[x + 1/2]$. Vậy ta hãy xét xem có thể biến đổi biểu thức $[x + 1/2]$ như thế nào.

Mọi số $x$ đều có thể biểu diễn được dưới dạng $x = k + \alpha$ hoặc $x = k + 1/2 + \alpha$, trong đó $k$ là số nguyên và $0 \le \alpha < 1/2$.

- Với $x = k + \alpha$, ta có $[k + \alpha + 1/2] = k$, $[2k + 2\alpha] = 2k$, $[k + \alpha] = k$, tức là $[x + 1/2] = [2x] - [x]$.
- Với $x = k + 1/2 + \alpha$, ta có $[k + 1/2 + \alpha + 1/2] = k + 1$, $[2k + 2\alpha + 1] = 2k + 1$, $[k + 1/2 + \alpha] = k$, tức là trong trường hợp này cũng có:

$$\left[x + \frac{1}{2}\right] = [2x] - [x].$$

Gọi tổng cần tính là $S$ và viết dưới dạng $[n/2 + 1/2] + [n/4 + 1/2] + \dots + [n/2^{k+1} + 1/2] + \dots$. Do đó, ta có:

$$S = [n] - [n/2] + [n/2] - [n/4] + \dots + [n/2^k] - [n/2^{k+1}] + \dots$$

Vì với $k > \log_2 n$ thì số hạng $[n/2^k]$ và các số hạng sau nữa đều bằng không, nên ta có $S = n$.

## Vẽ đồ thị hai dạng hàm số chứa phần nguyên

Bây giờ xin nói qua về cách vẽ đồ thị các hàm số có dạng $y = [f(x)]$ và $y = f([x])$ suy từ đồ thị hàm số $y = f(x)$.

### Vẽ đồ thị hàm số $y = [f(x)]$

Giả sử đã có đồ thị hàm số $y = f(x)$. Muốn vẽ đồ thị của hàm số $y = [f(x)]$, ta làm như sau:

1) Kẻ các đường thẳng $y = n$ ($n = 0, \pm 1, \pm 2, \dots$) và ta có các băng tạo bởi các đường thẳng $y = n$ và $y = n + 1$.

2) Lấy những điểm giao của các đường thẳng $y = n$ và $y = n + 1$ với đồ thị hàm số $y = f(x)$. Những điểm này phải thuộc vào đồ thị hàm số $y = [f(x)]$ vì có tung độ là những số nguyên (trong hình dưới là các điểm $A, B, C, D$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/figures/fig-05-h1.svg' | relative_url }}" alt="Cách vẽ đồ thị hàm số y = [f(x)] từ đồ thị y = f(x)">
  <figcaption>Vẽ đồ thị hàm số $y = [f(x)]$ từ đồ thị $y = f(x)$</figcaption>
</figure>

3) Muốn có các điểm khác của đồ thị hàm số $y = [f(x)]$, ta vẽ các hình chiếu vuông góc của các phần đồ thị hàm số $y = f(x)$ trong mỗi băng tạo bởi các đường thẳng $y = n$ và $y = n + 1$ trên đường thẳng $y = n$. Hình chiếu đó thuộc vào đồ thị hàm số $y = [f(x)]$ vì một điểm $M$ bất kỳ trên phần đồ thị hàm số $y = f(x)$ có tung độ là $y_0$, mà $n < y_0 < n + 1$ thì $[y_0] = n$.

### Vẽ đồ thị hàm số $y = f([x])$

Giả sử đã có đồ thị hàm số $y = f(x)$. Muốn vẽ đồ thị của hàm số $y = f([x])$ ta làm như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/figures/fig-05-h2.svg' | relative_url }}" alt="Cách vẽ đồ thị hàm số y = f([x]) từ đồ thị y = f(x)">
  <figcaption>Vẽ đồ thị hàm số $y = f([x])$ từ đồ thị $y = f(x)$</figcaption>
</figure>

1) Kẻ các đường thẳng $x = n$, $n = 0, \pm 1, \pm 2, \dots$ và ta có các băng tạo bởi các đường thẳng $x = n$ và $x = n + 1$.

2) Lấy những giao điểm của các đường thẳng $x = n$ và $x = n + 1$ với đồ thị hàm số $y = f(x)$. Những điểm này phải thuộc vào đồ thị hàm số $y = f([x])$ vì có hoành độ là những số nguyên (trong hình trên là các điểm $A, B$).

3) Muốn có các điểm khác của đồ thị hàm số $y = f([x])$, ta vẽ các hình chiếu vuông góc của phần đồ thị hàm số $y = f(x)$ trong mỗi băng tạo bởi các đường thẳng $x = n$ và $x = n + 1$ trên đường thẳng $y = f(n)$. Hình chiếu đó thuộc vào đồ thị hàm số $y = f([x])$ vì một điểm $N$ bất kỳ trên phần đồ thị hàm số $y = f(x)$ có hoành độ là $x_0$, mà $n < x_0 < n + 1$ thì $[x_0] = n$.

## Bài tập tự luyện

Bạn đọc hãy thử sức với các bài tập sau:

1. Giải phương trình:
   1) $\left[\dfrac{8x + 19}{7}\right] = \left[\dfrac{16(x + 1)}{11}\right]$;
   2) $\left[\dfrac{2x - 1}{3}\right] = \left[\dfrac{x + 1}{2}\right]$;
   3) $[x]^2 - [x] = 2$.
2. Chứng minh $n!$ không chia hết cho $2^n$.
3. Chứng minh:
   $$[x] + [x + 1/n] + \dots + [x + (n - 1)/n] = [nx].$$
4. Vẽ đồ thị các hàm số $y = [x]^2$; $y = [a^x]$ với $a > 1$; $y = [\sin x]$; $y = [\lg x]$; $y = \cos[x]$; $y = a^{[x]}$ ($0 < a < 1$).
5. Giải bằng đồ thị các phương trình 2) và 3) của bài 1.
