---
layout: thtt_article
title: "Một số dạng toán sử dụng công thức tổ hợp và nhị thức Newton"
slug: "05-mot-so-dang-toan-su-dung-cong-thuc-to-hop-va-nhi-thuc-newton"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 370
month: "04"
year: 2008
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/370/05-mot-so-dang-toan-su-dung-cong-thuc-to-hop-va-nhi-thuc-newton/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/photos/banner-chuan-bi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Các dạng toán sử dụng công thức tổ hợp, chỉnh hợp, hoán vị và nhị thức Newton khá phong phú, thường xuất hiện trong các kì thi tốt nghiệp trung học phổ thông và tuyển sinh vào Đại học và Cao đẳng. Sau đây là một số kiến thức cơ bản và dạng toán thường gặp.

## I. Tóm tắt lí thuyết

Trong bài viết này ta quy ước $n, k$ là các số tự nhiên với $n \ge 1$; $k \le n$. Cho một tập hợp $A$ gồm $n$ phần tử.

- Mỗi cách sắp xếp thứ tự $n$ phần tử đó tạo thành một hoán vị. Số hoán vị của $n$ phần tử là $P_n = n!$.
- $k$ phần tử sắp thứ tự của $A$ tạo thành một chỉnh hợp chập $k$ của $n$ phần tử đó. Số chỉnh hợp là $A_n^k = \dfrac{n!}{(n - k)!}$.
- $k$ phần tử không phân biệt thứ tự của $A$ tạo thành một tổ hợp chập $k$ của $n$ phần tử đó. Số tổ hợp là $C_n^k = \dfrac{A_n^k}{k!} = \dfrac{n!}{k!(n - k)!}$.
- Công thức khai triển nhị thức Newton: $(a + b)^n = \sum_{k=0}^n C_n^k a^{n-k} b^k$.
- Các công thức thường dùng:

$$C_n^k = C_n^{n-k} \qquad (1)$$

$$C_n^k + C_n^{k+1} = C_{n+1}^{k+1} \qquad (2)$$

$$C_n^0 + C_n^1 + C_n^2 + \cdots + C_n^n = 2^n \qquad (3)$$

$$C_n^0 + C_n^2 + C_n^4 + \cdots + C_n^{2\left[\frac{n}{2}\right]} = C_n^1 + C_n^3 + \cdots + C_n^{2\left[\frac{n-1}{2}\right]+1} = 2^{n-1} \qquad (4)$$

Sử dụng (2), ta chứng minh được hai công thức:

$$C_n^k + 2C_n^{k+1} + C_n^{k+2} = C_{n+2}^{k+2}, \qquad C_n^k + 3C_n^{k+1} + 3C_n^{k+2} + C_n^{k+3} = C_{n+3}^{k+3}.$$

## II. Một số dạng toán thường gặp

### 1. Bài toán tính tổng

**Thí dụ 1.** *Rút gọn biểu thức $S_k = C_n^0 - C_n^1 + C_n^2 - C_n^3 + \cdots + (-1)^k C_n^k$, với $k \le n, n > 1$.*

**Lời giải.** Với $k < n$, áp dụng công thức (2) và lưu ý $C_n^0 = C_{n-1}^0 = 1$, ta có:

$$S_k = C_{n-1}^0 - (C_{n-1}^0 + C_{n-1}^1) + (C_{n-1}^1 + C_{n-1}^2) - (C_{n-1}^2 + C_{n-1}^3) + \cdots + (-1)^k (C_{n-1}^{k-1} + C_{n-1}^k).$$

Vậy $S_k = (-1)^k C_{n-1}^k$.

Nếu $k = n$ thì $S_n = C_n^0 - C_n^1 + C_n^2 - C_n^3 + \cdots + (-1)^n C_n^n = (1 - 1)^n = 0$. $\square$

*Lưu ý.* Nhiều bạn đã mắc sai lầm khi viết $S_k = C_n^0 - C_n^1 + C_n^2 - C_n^3 + \cdots + (-1)^k C_n^k = (1 - 1)^n = 0$ (!). Phải xét hai trường hợp đối với $k$ như trong lời giải trên.

**Thí dụ 2.** *Tính tổng $S = C_{4n}^1 + C_{4n}^3 + C_{4n}^5 + \cdots + C_{4n}^{2n-1}$.*

**Lời giải.** Áp dụng công thức (1), ta có $C_{4n}^1 = C_{4n}^{4n-1}$, $C_{4n}^3 = C_{4n}^{4n-3}$, $\ldots$, $C_{4n}^{2n-1} = C_{4n}^{2n+1}$.

Do đó $S = C_{4n}^{4n-1} + C_{4n}^{4n-3} + \cdots + C_{4n}^{2n+1}$.

Ta được $2S = C_{4n}^1 + C_{4n}^3 + C_{4n}^5 + \cdots + C_{4n}^{4n-1} = 2^{4n-1}$ (xem công thức (4)). Vậy $S = 2^{4n-2}$. $\square$

**Thí dụ 3.** *(Sử dụng phép tính đạo hàm).* *Tính tổng $S = C_n^0 - 2C_n^1 + 3C_n^2 - \cdots + (-1)^n (n + 1)C_n^n$.*

**Lời giải.** Xét đa thức $p(x) = x(1 + x)^n$, ta có $p(x) = C_n^0 x + C_n^1 x^2 + C_n^2 x^3 + \cdots + C_n^n x^{n+1}$, nên:

$$p'(x) = C_n^0 + 2C_n^1 x + 3C_n^2 x^2 + \cdots + (n + 1)C_n^n x^n;$$

$$p'(-1) = C_n^0 - 2C_n^1 + 3C_n^2 - \cdots + (-1)^n (n + 1)C_n^n = S.$$

Mặt khác $p(x) = x(1 + x)^n \Rightarrow p'(x) = (1 + x)^n + nx(1 + x)^{n-1}$. Vậy $S = p'(-1) = 0$. $\square$

*Lưu ý.* Để tính các tổng:

- $S_1 = C_n^0 + 2aC_n^1 + 3a^2C_n^2 + \cdots + (n + 1)a^nC_n^n$,
- $S_2 = C_{2n}^0 + 3a^2C_{2n}^2 + 5a^4C_{2n}^4 + \cdots + (2n + 1)a^{2n}C_{2n}^{2n}$,
- $S_3 = 2aC_{2n}^1 + 4a^3C_{2n}^3 + 6a^5C_{2n}^5 + \cdots + 2na^{2n-1}C_{2n}^{2n-1}$,

ta xét đa thức $p(x) = x(1 + x)^n$ và chứng tỏ rằng $S_1 = p'(a)$; xét đa thức $q(x) = x(1 + x)^{2n}$ và chứng tỏ rằng $2S_2 = q'(a) + q'(-a)$; $2S_3 = q'(a) - q'(-a)$.

**Thí dụ 4.** *(Sử dụng phép tính tích phân).* *Tính tổng $S = C_n^0 + \dfrac{1}{2}C_n^1 + \dfrac{1}{3}C_n^2 + \cdots + \dfrac{1}{n + 1}C_n^n$.*

**Lời giải.** Xét đa thức $p(x) = (1 + x)^n$, ta có $p(x) = C_n^0 + C_n^1 x + C_n^2 x^2 + \cdots + C_n^n x^n$. Suy ra:

$$\int_0^1 p(x)\,dx = C_n^0 + \frac{1}{2}C_n^1 + \frac{1}{3}C_n^2 + \cdots + \frac{1}{n + 1}C_n^n = S.$$

Do đó $S = \int_0^1 (1 + x)^n\,dx = \dfrac{2^{n+1} - 1}{n + 1}$.

*Lưu ý.* Để tính tổng $S = (b - a)C_n^0 + \dfrac{b^2 - a^2}{2}C_n^1 + \dfrac{b^3 - a^3}{3}C_n^2 + \cdots + \dfrac{b^{n+1} - a^{n+1}}{n + 1}C_n^n$, hãy chứng tỏ rằng $S = \int_a^b p(x)\,dx$ với $p(x) = (1 + x)^n$. Ta thường gặp bài toán với một trong hai cận của tích phân là $0$ hoặc $\pm 1$. Trong một số trường hợp, ta phải xét đa thức $p(x) = x^k(1 + x)^n$ với $k = 1, 2, \ldots$

### 2. Chứng minh hệ thức tổ hợp

**Thí dụ 5.** *Chứng minh rằng $(C_n^0)^2 + (C_n^1)^2 + (C_n^2)^2 + \cdots + (C_n^n)^2 = C_{2n}^n$.*

**Lời giải.** Ta có $(x + 1)^n(1 + x)^n = (x + 1)^{2n}$. Vế trái của hệ thức trên chính là:

$$(C_n^0 x^n + C_n^1 x^{n-1} + \cdots + C_n^n)(C_n^0 + C_n^1 x + \cdots + C_n^n x^n).$$

Dễ thấy hệ số của $x^n$ (tương đương $x^n$ sau khi viết lại hệ thức $(x+1)^n(1+x)^n$) trong vế trái là $(C_n^0)^2 + (C_n^1)^2 + (C_n^2)^2 + \cdots + (C_n^n)^2$; hệ số của $x^n$ trong vế phải ($(x + 1)^{2n}$) là $C_{2n}^n$. Do đó $(C_n^0)^2 + (C_n^1)^2 + (C_n^2)^2 + \cdots + (C_n^n)^2 = C_{2n}^n$ (đpcm). $\square$

*Lưu ý.* Xét đẳng thức $(x + 1)^n(1 + x)^m = (x + 1)^{n+m}$. Sử dụng công thức khai triển nhị thức Newton để viết cả hai vế thành đa thức đối với $x$, đồng nhất hệ số của các số hạng cùng bậc trong hai vế, bạn có thể viết ra được nhiều hệ thức về tổ hợp.

### 3. Phương trình tổ hợp

Phương trình tổ hợp là PT có chứa ẩn số trong công thức tổ hợp, chỉnh hợp, hoán vị.

**Thí dụ 6.** *Giải phương trình $A_x^3 + 2C_{x+1}^{x-1} - 3C_{x-1}^{x-3} = 3x^2 + P_6 + 159$.*

**Lời giải.** ĐK $x \ge 3, x \in \mathbb{N}$. PT đã cho có dạng:

$$\frac{x!}{(x - 3)!} + \frac{2(x + 1)!}{2!(x - 1)!} - \frac{3(x - 1)!}{2!(x - 3)!} = 3x^2 + 6! + 159$$

$$\Leftrightarrow x(x - 1)(x - 2) + x(x + 1) - \frac{3}{2}(x - 1)(x - 2) = 3x^2 + 879$$

$$\Leftrightarrow (x - 12)(2x^2 + 11x + 147) = 0.$$

PT có nghiệm $x = 12$.

*Lưu ý.* Khi giải PT tổ hợp ta làm như sau: đặt điều kiện cho ẩn số; sử dụng các công thức về hoán vị, chỉnh hợp, tổ hợp để biến đổi, rút gọn và giải PT; đối chiếu nghiệm tìm được với điều kiện của bài toán để kết luận.

**Thí dụ 7.** *(Bài toán lập phương trình tổ hợp).* *Hãy tìm ba số hạng liên tiếp lập thành một cấp số cộng trong dãy số sau $C_{23}^0, C_{23}^1, C_{23}^2, \ldots, C_{23}^{23}$.*

**Lời giải.** Ba số $C_{23}^n, C_{23}^{n+1}, C_{23}^{n+2}$ theo thứ tự đó lập thành một cấp số cộng khi và chỉ khi:

$$2C_{23}^{n+1} = C_{23}^n + C_{23}^{n+2} \Leftrightarrow 4C_{23}^{n+1} = C_{23}^n + C_{23}^{n+1} + C_{23}^{n+1} + C_{23}^{n+2} \Leftrightarrow 4C_{23}^{n+1} = C_{25}^{n+2}$$

$$\Leftrightarrow \frac{4 \cdot 23!}{(n + 1)!(22 - n)!} = \frac{25!}{(n + 2)!(23 - n)!}.$$

Suy ra $(n + 2)(23 - n) = 150 \Leftrightarrow n = 8;\; n = 13$. Ta được $C_{23}^8, C_{23}^9, C_{23}^{10}$ và $C_{23}^{13}, C_{23}^{14}, C_{23}^{15}$. $\square$

*Lưu ý.* Một số tình huống thường gặp khi lập PT tổ hợp là: ba số $a, b, c$ lập thành một cấp số cộng (hoặc cấp số nhân) khi và chỉ khi $2b = a + c$ (hoặc $b^2 = ac$); cho tập hợp $A$ có $n$ phần tử, số tập con của $A$ gồm $x$ phần tử bằng $k$ lần số tập con của $A$ gồm $y$ phần tử, tương ứng với PT $C_n^x = kC_n^y\ldots$

### 4. Tính hệ số của đa thức

**Thí dụ 8.** *Tính số hạng không chứa $x$, khi khai triển $P(x) = \left(\sqrt[3]{x} + \dfrac{2}{\sqrt{x}}\right)^n$ biết rằng $n$ thoả mãn $C_n^6 + 3C_n^7 + 3C_n^8 + C_n^9 = 2C_{n+2}^8$.*

**Lời giải.** Áp dụng công thức (2), ta có:

$$C_n^6 + 3C_n^7 + 3C_n^8 + C_n^9 = C_n^6 + C_n^7 + 2(C_n^7 + C_n^8) + C_n^8 + C_n^9 = C_{n+1}^7 + 2C_{n+1}^8 + C_{n+1}^9 = C_{n+2}^8 + C_{n+2}^9 = C_{n+3}^9.$$

Giả thiết tương đương với $C_{n+3}^9 = 2C_{n+2}^8 \Leftrightarrow \dfrac{n + 3}{9} = 2 \Leftrightarrow n = 15$.

Khi đó:

$$P(x) = \left(\sqrt[3]{x} + \frac{2}{\sqrt{x}}\right)^{15} = \sum_{k=0}^{15} C_{15}^k (\sqrt[3]{x})^{15-k}\left(\frac{2}{\sqrt{x}}\right)^k = \sum_{k=0}^{15} C_{15}^k 2^k x^{\frac{30-5k}{6}}.$$

Số hạng không chứa $x$ tương ứng với $\dfrac{30 - 5k}{6} = 0 \Leftrightarrow k = 6$. Số hạng phải tìm là $C_{15}^6 \cdot 2^6 = 320320$.

*Lưu ý.* Tính hệ số của số hạng $x^\alpha$ ($\alpha$ là một số hữu tỉ cho trước) trong khai triển nhị thức Newton của $p(x) = (f(x))^n$, ta làm như sau: viết $P(x) = \sum_{k=0}^n a_k x^{g(k)}$; số hạng chứa $x^\alpha$ tương ứng với $g(k) = \alpha$; giải PT ta tìm được $k$. Nếu $k \in \mathbb{N}, k \le n$, hệ số phải tìm là $a_k$; nếu $k \notin \mathbb{N}$ hoặc $k > n$, thì trong khai triển không có số hạng chứa $x^\alpha$, hệ số phải tìm bằng $0$. $\square$

**Thí dụ 9.** *Hãy tìm hệ số có giá trị lớn nhất của đa thức $P(x) = (2x + 1)^{13} = a_0 x^{13} + a_1 x^{12} + \cdots + a_{13}$.*

**Lời giải.** Ta có $P(x) = (2x + 1)^{13} = \sum_{n=0}^{13} C_{13}^n (2x)^{13-n}$.

Vậy $a_n = C_{13}^n \cdot 2^{13-n} \Rightarrow a_{n-1} = C_{13}^{n-1} \cdot 2^{14-n}$ ($n = 1, 2, \ldots, 13$).

Xét BPT (với ẩn số $n$):

$$a_{n-1} \le a_n \Leftrightarrow C_{13}^{n-1} \cdot 2^{14-n} \le C_{13}^n \cdot 2^{13-n} \Leftrightarrow \frac{2 \cdot 13!}{(n - 1)!(14 - n)!} \le \frac{13!}{n!(13 - n)!} \Leftrightarrow \frac{2}{14 - n} \le \frac{1}{n} \Leftrightarrow n \le \frac{14}{3} \notin \mathbb{N}.$$

Do đó BĐT $a_{n-1} \le a_n$ đúng với $n \in \{1, 2, 3, 4\}$ và dấu đẳng thức không xảy ra. Ta được $a_0 < a_1 < a_2 < a_3 < a_4$ và $a_4 > a_5 > \cdots > a_{13}$.

Vậy $\max(a_n) = a_4 = C_{13}^4 \cdot 2^9 = 366080$.

*Lưu ý.* Để tìm hệ số có giá trị lớn nhất khi khai triển $(ax + b)^m$ thành một đa thức, ta làm như sau: tính hệ số của số hạng tổng quát; giải BPT $a_{n-1} \le a_n$ với ẩn số $n$; hệ số lớn nhất phải tìm tương ứng với số tự nhiên $n$ lớn nhất thoả mãn BPT trên.

### Bài tập làm thêm

1. Tính các tổng: $S = 1^2 C_n^1 + 2^2 C_n^2 + \cdots + n^2 C_n^n$; $P = \dfrac{1}{2}C_{2n}^0 + \dfrac{1}{4}C_{2n}^2 + \dfrac{1}{6}C_{2n}^4 + \cdots + \dfrac{1}{2n + 2}C_{2n}^{2n}$.
2. Tìm hệ số có giá trị lớn nhất trong khai triển đa thức $p(x) = \left(\dfrac{x}{2} + \dfrac{2}{3}\right)^{14}$.
3. Giải bất phương trình $\dfrac{1}{2}A_{2x}^2 - A_x^2 \le \dfrac{6}{x}C_x^3 + 10$.
4. Tìm số hạng không chứa $x$ trong khai triển $p(x) = \left(1 + x^2 + \dfrac{1}{x^3}\right)^8$.
