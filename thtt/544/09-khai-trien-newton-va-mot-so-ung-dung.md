---
layout: thtt_article
title: "Khai triển Newton và một số ứng dụng"
slug: "09-khai-trien-newton-va-mot-so-ung-dung"
section: "Phương pháp giải toán"
author: "Cao Minh Quang – Lê Văn Nhân (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 544
month: 10
year: 2022
magazine_pages: "34–38"
pages: "34–38"
lang: vi
permalink: /thtt/544/09-khai-trien-newton-va-mot-so-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Khai triển Newton có nhiều ứng dụng trong giải các bài toán đại số sơ cấp như xác định hệ số sau khi khai triển của một nhị thức, chứng minh một đẳng thức tổ hợp, ... Ngoài ra, nó còn có nhiều ứng dụng trong các bài toán về tìm giới hạn dãy số, chứng minh một tính chất số học hay chứng minh bất đẳng thức ... Bài viết sau sẽ giúp bạn đọc tìm hiểu rõ hơn nội dung này.

### 1. Khai triển Newton

Cho $a, b$ là các số thực và $n$ là một số nguyên dương. Khi đó
$$(a + b)^n = \sum_{k=0}^{n} C_n^k a^{n-k} b^k \quad (*).$$

*Chứng minh.* Trước hết ta chứng minh $(1 + x)^n = \sum_{k=0}^{n} C_n^k x^k$ $(**)$ bằng phương pháp quy nạp. Ta có $(1 + x)^1 = 1 + x = \sum_{k=0}^{1} C_1^k x^k$, tức là mệnh đề $(**)$ đúng với $n = 1$.

Giả sử mệnh đề $(**)$ đúng với số nguyên dương $n$ nào đó, tức là $(1 + x)^n = \sum_{k=0}^{n} C_n^k x^k$. Kết hợp sử dụng đẳng thức $C_n^k + C_n^{k-1} = C_{n+1}^k$ với mọi $1 \le k \le n$, ta có:
$$\begin{aligned}
(1 + x)^{n+1} &= (1 + x)(1 + x)^n = (1 + x)\sum_{k=0}^{n} C_n^k x^k = \sum_{k=0}^{n} C_n^k x^k + \sum_{k=0}^{n} C_n^k x^{k+1} \\
&= (1 + C_n^1 x + C_n^2 x^2 + \ldots + C_n^n x^n) + (x + C_n^1 x^2 + C_n^2 x^3 + \ldots + C_n^{n-1} x^n + x^{n+1}) \\
&= 1 + (C_n^1 + C_n^0)x + (C_n^2 + C_n^1)x^2 + \ldots + (C_n^n + C_n^{n-1})x^n + x^{n+1} \\
&= 1 + C_{n+1}^1 x + C_{n+1}^2 x^2 + \ldots + C_{n+1}^n x^n + x^{n+1} \\
&= C_{n+1}^0 x^0 + C_{n+1}^1 x + C_{n+1}^2 x^2 + \ldots + C_{n+1}^n x^n + C_{n+1}^{n+1} x^{n+1} = \sum_{k=0}^{n+1} C_{n+1}^k x^k.
\end{aligned}$$
Từ đó suy ra $(1 + x)^{n+1} = \sum_{k=0}^{n+1} C_{n+1}^k x^k$.

Trở lại bài toán, nếu $a = 0$ thì kết quả $(*)$ là hiển nhiên. Với $a \neq 0$, từ $(**)$, với $x = \dfrac{b}{a}$, ta có
$$\left(1 + \frac{b}{a}\right)^n = \sum_{k=0}^{n} C_n^k \left(\frac{b}{a}\right)^k \Leftrightarrow (a + b)^n = \sum_{k=0}^{n} C_n^k a^{n-k} b^k.$$

### 2. Một số kết quả quan trọng

Từ đẳng thức $(*)$, với việc chọn các giá trị của $a, b$, kết hợp việc lấy đạo hàm hoặc tích phân, ta nhận được một số kết quả quan trọng sau:

1. Nếu $a = b = 1$ thì
   $$2^n = C_n^0 + C_n^1 + C_n^2 + \ldots + C_n^{n-1} + C_n^n \quad (1).$$
2. Nếu $a = 1,\ b = -1$ thì
   $$0 = C_n^0 - C_n^1 + C_n^2 - \ldots + (-1)^{n-1} C_n^{n-1} + (-1)^n C_n^n \quad (2).$$
3. Đặt $A = C_n^0 + C_n^2 + C_n^4 + \ldots$ và $B = C_n^1 + C_n^3 + C_n^5 + \ldots$ thì $A = B = 2^{n-1}$ $(3)$.
4. Nếu $a = x,\ b = 1$ thì
   $$(x + 1)^n = C_n^0 x^n + C_n^1 x^{n-1} + \ldots + C_n^{n-2} x^2 + C_n^{n-1} x + C_n^n \quad (4).$$
5. Từ kết quả $(4)$, bằng cách lấy đạo hàm hai vế, sau đó cho $x = 1$ ta nhận được:
   $$n(x + 1)^{n-1} = n C_n^0 x^{n-1} + (n - 1) C_n^1 x^{n-2} + (n - 2) C_n^2 x^{n-3} + \ldots + 2 C_n^{n-2} x + 1 \cdot C_n^{n-1} \quad (5.1),$$
   $$n \cdot 2^{n-1} = n C_n^0 + (n - 1) C_n^1 + (n - 2) C_n^2 + \ldots + 2 C_n^{n-2} + C_n^{n-1} \quad (5.2).$$
6. Từ kết quả $(5.1)$, bằng cách lấy đạo hàm hai vế, sau đó cho $x = 1$ ta nhận được:
   $$n(n - 1)(x + 1)^{n-2} = n(n - 1) C_n^0 x^{n-2} + (n - 1)(n - 2) C_n^1 x^{n-3} + \ldots + 2 C_n^{n-2} \quad (6.1),$$
   $$n(n - 1) 2^{n-2} = n(n - 1) C_n^0 + (n - 1)(n - 2) C_n^1 + (n - 2)(n - 3) C_n^2 + \ldots + 2 C_n^{n-2} \quad (6.2).$$
7. Từ kết quả $(4)$, bằng cách lấy tích phân hai vế cận từ $0$ đến $1$, ta có:
   $$\int_0^1 (x + 1)^n \, dx = \int_0^1 \left(C_n^0 x^n + C_n^1 x^{n-1} + C_n^2 x^{n-2} + \ldots + C_n^{n-1} x + C_n^n\right) dx$$
   hay
   $$\frac{1}{n + 1}(2^{n+1} - 1) = \frac{1}{n + 1} C_n^0 + \frac{1}{n} C_n^1 + \frac{1}{n - 1} C_n^2 + \ldots + \frac{1}{2} C_n^{n-1} + \frac{1}{1} C_n^n \quad (7).$$
8. Tiếp tục, từ $(*)$, cho $a = 1$, ta có:
   $$(1 + b)^n = 1 + nb + \frac{(n - 1)n}{2} b^2 + \ldots + nb^{n-1} + b^n \quad (8).$$
   Nếu $b$ là một số thực không âm thì từ $(8)$ ta có các đánh giá khá thú vị sau:
   - (a) $(1 + b)^n \ge 1 + nb$.
   - (b) $(1 + b)^n \ge 1 + nb + \dfrac{(n - 1)n}{2} b^2$.
   - (c) $(1 + b)^n \ge 1 + nb^{n-1} + b^n$, với $n \ge 2$.

   Tiếp theo, trong $(8)$, ta thay $b = \dfrac{1}{n}$, khi đó:
   $$\left(1 + \frac{1}{n}\right)^n = C_n^0 + C_n^1 \left(\frac{1}{n}\right) + C_n^2 \left(\frac{1}{n^2}\right) + \ldots + C_n^n \left(\frac{1}{n^n}\right).$$
   Ta chú ý rằng, với mọi $1 \le k \le n$, ta có:
   $$C_n^k \cdot \frac{1}{n^k} = \frac{n!}{k!(n - k)! n^k} = \frac{1}{k!} \cdot \frac{n!}{(n - k)! n^k} < \frac{1}{k!}.$$
   Suy ra $\left(1 + \dfrac{1}{n}\right)^n < 1 + \dfrac{1}{1!} + \dfrac{1}{2!} + \ldots + \dfrac{1}{n!}$.

### 3. Ứng dụng

**Bài toán 1.** *Chứng minh rằng $(C_n^0)^2 + (C_n^1)^2 + \ldots + (C_n^n)^2 \ge \dfrac{4^n}{n + 1}$ với $n \in \mathbb{N},\ n \ge 2$.*

*Lời giải.* Từ $(1)$, kết hợp bất đẳng thức Bunyakovsky, ta có:
$$4^n = (1 \cdot C_n^0 + 1 \cdot C_n^1 + \ldots + 1 \cdot C_n^{n-1} + 1 \cdot C_n^n)^2 \le (1^2 + 1^2 + \ldots + 1^2)\left[(C_n^0)^2 + (C_n^1)^2 + \ldots + (C_n^n)^2\right].$$
Do đó $(C_n^0)^2 + (C_n^1)^2 + \ldots + (C_n^n)^2 \ge \dfrac{4^n}{n + 1}$.

---

**Bài toán 2 (Đề thi Đại học năm 2007 – khối B).** *Tìm hệ số chứa $x^{10}$ trong khai triển của nhị thức $(2 + x)^n$, biết $3^n C_n^0 - 3^{n-1} C_n^1 + 3^{n-2} C_n^2 - 3^{n-3} C_n^3 + \ldots + (-1)^n C_n^n = 2048$ với $n$ là số nguyên dương.*

*Lời giải.* Trong $(*)$, cho $a = 3,\ b = -1$, ta được
$$(3 - 1)^n = 2^n = 3^n C_n^0 - 3^{n-1} C_n^1 + 3^{n-2} C_n^2 - 3^{n-3} C_n^3 + \ldots + (-1)^n C_n^n = 2048 \Rightarrow n = 11.$$
Do đó, hệ số chứa $x^{10}$ trong khai triển của $(2 + x)^{11}$ là $C_{11}^{10} \cdot 2^1 = 22$.

---

**Bài toán 3 (Đề thi Cao đẳng – Đại học năm 2005).** *Tìm số nguyên dương $n$ sao cho*
$$C_{2n+1}^1 - 2 \cdot 2 C_{2n+1}^2 + 3 \cdot 2^2 C_{2n+1}^3 - 4 \cdot 2^3 C_{2n+1}^4 + \ldots + (2n + 1) \cdot 2^{2n} C_{2n+1}^{2n+1} = 2005.$$

*Lời giải.* Từ $(4)$, ta thay $n$ bởi $2n + 1$, ta nhận được:
$$(1 + x)^{2n+1} = C_{2n+1}^0 + C_{2n+1}^1 x + C_{2n+1}^2 x^2 + C_{2n+1}^3 x^3 + \ldots + C_{2n+1}^{2n+1} x^{2n+1}, \quad \forall x \in \mathbb{R}.$$
Lấy đạo hàm cấp $1$ hai vế, ta được:
$$(2n + 1)(1 + x)^{2n} = C_{2n+1}^1 + 2 C_{2n+1}^2 x + 3 C_{2n+1}^3 x^2 + \ldots + (2n + 1) C_{2n+1}^{2n+1} x^{2n}, \quad \forall x \in \mathbb{R}.$$
Thay $x = -2$, ta có:
$$C_{2n+1}^1 - 2 \cdot 2 C_{2n+1}^2 + 3 \cdot 2^2 C_{2n+1}^3 - 4 \cdot 2^3 C_{2n+1}^4 + \ldots + (2n + 1) \cdot 2^{2n} C_{2n+1}^{2n+1} = 2n + 1.$$
Suy ra $n = 1002$.

---

**Bài toán 4.** *Chứng minh rằng $C_n^2 + 2 C_n^3 + \ldots + (n - 1) C_n^n > (n - 2) \cdot 2^{n-1},\ n \in \mathbb{N},\ n \ge 3$.*

*Lời giải.* Sử dụng $(1)$ và $(5.2)$, ta có:
$$n \cdot 2^{n-1} - 2^n = -C_n^0 + C_n^2 + 2 C_n^3 + \ldots + (n - 1) C_n^n.$$
Suy ra $C_n^2 + 2 C_n^3 + \ldots + (n - 1) C_n^n = 1 + (n - 2) \cdot 2^{n-1} > (n - 2) \cdot 2^{n-1}$.

---

**Bài toán 5.** *Chứng minh rằng $C_n^1 + 2 C_n^2 + \ldots + (n - 1) C_n^{n-1} + n C_n^n < n \cdot n!,\ n \in \mathbb{N},\ n \ge 3$.*

*Lời giải.* Chú ý kết quả $(5.2)$, bất đẳng thức cần chứng minh tương đương với:
$$\frac{C_n^1 + 2 C_n^2 + \ldots + (n - 1) C_n^{n-1} + n C_n^n}{n} < n! \Leftrightarrow 2^{n-1} < n!.$$
Bất đẳng thức trên luôn đúng vì với mọi $n \ge 3$, ta có $n! = 2 \cdot 3 \cdot 4 \cdots n > 2 \cdot 2 \cdot 2 \cdots 2 = 2^{n-1}$.

---

**Bài toán 6.** *Chứng minh đẳng thức*
$$2 C_n^0 + \frac{2^2}{2} C_n^1 + \frac{2^3}{3} C_n^2 + \ldots + \frac{2^{n+1} }{n + 1} C_n^n = \frac{3^{n+1} - 1}{n + 1}.$$

*Lời giải.* Từ $(4)$, bằng cách lấy tích phân hai vế cận từ $0$ đến $2$, ta có:
$$\int_0^2 (1 + x)^n \, dx = \int_0^2 \left(C_n^0 x^0 + C_n^1 x^1 + \ldots + C_n^{n-1} x^{n-1} + C_n^n x^n\right) dx$$
$$\Leftrightarrow \left. \frac{1}{n + 1} (1 + x)^{n+1} \right|_0^2 = \left. \left(\frac{1}{1} C_n^0 x + \frac{1}{2} C_n^1 x^2 + \ldots + \frac{1}{n} C_n^{n-1} x^n + \frac{1}{n + 1} C_n^n x^{n+1}\right) \right|_0^2$$
$$\Leftrightarrow \frac{1}{n + 1}(3^{n+1} - 1) = 2 C_n^0 + \frac{2^2}{2} C_n^1 + \ldots + \frac{2^n}{n} C_n^{n-1} + \frac{2^{n+1} }{n + 1} C_n^n.$$

---

**Bài toán 7 (T7/248, THTT).** *Chứng minh rằng*
$$(1 - C_n^2 + C_n^4 - \ldots)^2 + (C_n^1 - C_n^3 + C_n^5 - \ldots)^2 = 2^n.$$

*Lời giải.* Xét số phức $z = 1 + i$. Khi đó, sử dụng khai triển Newton, ta có:
$$(1 + i)^n = \sum_{k=0}^{n} C_n^k i^k = (C_n^0 + C_n^2 i^2 + C_n^4 i^4 + \ldots) + (C_n^1 + C_n^3 i^3 + C_n^5 i^5 + \ldots) = (1 - C_n^2 + C_n^4 - \ldots) + (C_n^1 - C_n^3 + C_n^5 - \ldots)i.$$
Bình phương môđun hai vế, ta nhận được:
$$|(1 + i)^n|^2 = (1 - C_n^2 + C_n^4 - \ldots)^2 + (C_n^1 - C_n^3 + C_n^5 - \ldots)^2$$
hay $(1 - C_n^2 + C_n^4 - \ldots)^2 + (C_n^1 - C_n^3 + C_n^5 - \ldots)^2 = 2^n$.

---

**Bài toán 8 (CRUX PROBLEM 4303, Vol 45, N1, 2019).** *Tính $\lim \left\{ (6 + \sqrt{35})^n \right\}$, kí hiệu $\{x\} = x - [x]$ và $[x]$ là phần nguyên của số thực $x$.*

*Lời giải.* Chúng ta sẽ chứng minh kết quả tổng quát: *Với mọi $a, b \in \mathbb{N}$, với $(a - 1)^2 < b < a^2$, ta có $\lim \left\{ (a + \sqrt{b})^n \right\} = 1$.*

Sử dụng khai triển Newton, ta có:
$$(a + \sqrt{b})^n + (a - \sqrt{b})^n = \sum_{k=0}^{n} C_n^k \left(1 + (-1)^k\right) a^{n-k} b^{\frac{k}{2} }$$
là một số nguyên, có dạng $c_n$. Vì $0 < a - \sqrt{b} < 1$ nên ta có:
$$\left[(a + \sqrt{b})^n\right] = \left[c_n - (a - \sqrt{b})^n\right] = c_n - 1.$$
Do đó:
$$\left\{ (a + \sqrt{b})^n \right\} = (a + \sqrt{b})^n - \left[(a + \sqrt{b})^n\right] = c_n - (a - \sqrt{b})^n - (c_n - 1) = 1 - (a - \sqrt{b})^n.$$
Suy ra $\lim \left\{ (a + \sqrt{b})^n \right\} = 1$. Vậy $\lim \left\{ (6 + \sqrt{35})^n \right\} = 1$.

---

**Bài toán 9 (Problem of the Month, 1/2007, Bilkent University).** *Tìm ước số chung lớn nhất của các số tự nhiên $a$ và $b$ thoả mãn $(1 + \sqrt{2})^{2021} = a + b\sqrt{2}$.*

*Lời giải.* Sử dụng khai triển Newton, ta có:
$$(1 + \sqrt{2})^{2021} = a + b\sqrt{2} \quad \text{và} \quad (1 - \sqrt{2})^{2021} = a - b\sqrt{2}$$
(vì các số hạng vô tỉ của biểu thức ứng với luỹ thừa lẻ của $\sqrt{2}$). Do đó:
$$-1 = (1 + \sqrt{2})^{2021} (1 - \sqrt{2})^{2021} = (a + b\sqrt{2})(a - b\sqrt{2}) = a^2 - 2b^2.$$
Gọi $d = (a, b)$, suy ra $d$ là ước của $a^2$ và $b^2$, do đó $d \mid (-1)$ hay $d = 1$.

---

**Bài toán 10 (CRUX PROBLEM 3242, Vol 33, N4, 2007).** *Cho tập $A = \left\{ z \in \mathbb{C}^* : \left| z + \dfrac{1}{z} \right| \le 2 \right\}$. Chứng minh rằng với mỗi số nguyên $n \ge 2$, nếu $\alpha^n \in A$ thì $\alpha \in A$.*

*Lời giải.* Vì $\alpha^n \in A$ nên $\left|\alpha^n + \dfrac{1}{\alpha^n}\right| \le 2$, trong đó $n \ge 2$ và $\alpha \in \mathbb{C}^*$. Chúng ta sẽ chứng minh $\left|\alpha + \dfrac{1}{\alpha}\right| \le 2$ hay $\left|\alpha + \dfrac{1}{\alpha}\right|^n \le 2^n$, tức là $\left|\left(\alpha + \dfrac{1}{\alpha}\right)^n\right| \le 2^n$.

Ta xét hai trường hợp có thể xảy ra đối với số nguyên dương $n$.

- **TH1:** $n$ là một số nguyên dương chẵn. Ta đặt $n = 2k$, trong đó $k$ là một số nguyên dương. Ta cần phải chứng minh bất đẳng thức $\left|\left(\alpha + \dfrac{1}{\alpha}\right)^{2k}\right| \le 2^{2k}$. Sử dụng khai triển Newton, ta nhận được:
  $$\left(\alpha + \frac{1}{\alpha}\right)^{2k} = \sum_{i=0}^{2k} C_{2k}^i \alpha^{2k-i} \left(\frac{1}{\alpha}\right)^i = C_{2k}^0 \left(\alpha^{2k} + \frac{1}{\alpha^{2k} }\right) + C_{2k}^1 \left(\alpha^{2k-2} + \frac{1}{\alpha^{2k-2} }\right) + \ldots + C_{2k}^{k-1} \left(\alpha^2 + \frac{1}{\alpha^2}\right) + C_{2k}^k.$$
  Do đó:
  $$\begin{aligned}
  \left|\left(\alpha + \frac{1}{\alpha}\right)^{2k}\right| &\le C_{2k}^0 \left|\alpha^{2k} + \frac{1}{\alpha^{2k} }\right| + C_{2k}^1 \left|\alpha^{2k-2} + \frac{1}{\alpha^{2k-2} }\right| + \ldots + C_{2k}^{k-1} \left|\alpha^2 + \frac{1}{\alpha^2}\right| + C_{2k}^k \\
  &\le 2\left(C_{2k}^0 + C_{2k}^1 + \ldots + C_{2k}^{k-1}\right) + C_{2k}^k = C_{2k}^0 + C_{2k}^1 + \ldots + C_{2k}^{2k} = 2^{2k}.
  \end{aligned}$$

- **TH2:** $n$ là một số nguyên dương lẻ. Ta đặt $n = 2k + 1$, trong đó $k$ là một số nguyên dương. Ta cần phải chứng minh bất đẳng thức $\left|\left(\alpha + \dfrac{1}{\alpha}\right)^{2k+1}\right| \le 2^{2k+1}$. Sử dụng khai triển Newton, ta nhận được:
  $$\left(\alpha + \frac{1}{\alpha}\right)^{2k+1} = \sum_{i=0}^{2k+1} C_{2k+1}^i \alpha^{2k+1-i} \left(\frac{1}{\alpha}\right)^i = C_{2k+1}^0 \left(\alpha^{2k+1} + \frac{1}{\alpha^{2k+1} }\right) + \ldots + C_{2k+1}^{k-1} \left(\alpha^3 + \frac{1}{\alpha^3}\right) + C_{2k+1}^k \left(\alpha + \frac{1}{\alpha}\right).$$
  Do đó:
  $$\begin{aligned}
  \left|\left(\alpha + \frac{1}{\alpha}\right)^{2k+1}\right| &\le 2\left(C_{2k+1}^0 + C_{2k+1}^1 + \ldots + C_{2k+1}^{k-1}\right) + C_{2k+1}^k \left|\alpha + \frac{1}{\alpha}\right| \\
  &= 2^{2k+1} + C_{2k+1}^k \left(\left|\alpha + \frac{1}{\alpha}\right| - 2\right).
  \end{aligned}$$
  Đặt $a = \left|\alpha + \dfrac{1}{\alpha}\right|$, từ đánh giá trên, ta có:
  $$a^{2k+1} - C_{2k+1}^k (a - 2) - 2^{2k+1} \le 0 \Leftrightarrow (a - 2)\left[(a^{2k} + 2a^{2k-1} + 2^2 a^{2k-2} + \ldots + 2^{2k-1} a + 2^{2k}) - C_{2k+1}^k\right] \le 0 \quad (***).$$
  Ta cần chứng minh $a \le 2$. Giả sử $a > 2$, khi đó:
  $$\begin{aligned}
  \left(a^{2k} + 2a^{2k-1} + \ldots + 2^{2k}\right) - C_{2k+1}^k &> (2k + 1) 2^{2k} - \frac{(2k + 1)!}{k!(k + 1)!} \\
  &= \frac{2k + 1}{k!(k + 1)!}\left[k!(k + 1)! 2^{2k} - (2k)!\right].
  \end{aligned}$$
  **Bổ đề.** *Với mọi số nguyên dương $k$, ta có $k!(k + 1)! 2^{2k} > (2k)!$.*
  Thật vậy, kết quả hiển nhiên đúng với $k = 1$. Giả sử $k!(k + 1)! 2^{2k} > (2k)!$ với mỗi $k \ge 1$. Khi đó:
  $$(k + 1)!(k + 2)! 2^{2k+2} = k!(k + 1)! 2^{2k} \cdot 4(k + 1)(k + 2) > (2k)!(2k + 1)(2k + 2) = (2(k + 1))!,$$
  vì $4(k + 1)(k + 2) > (2k + 1)(2k + 2)$ với mọi số nguyên dương $k$. Do đó kết quả trên đúng với $k + 1$.
  Từ bổ đề trên, suy ra $(***)$ là một bất đẳng thức sai. Mâu thuẫn này kết thúc bài toán.

### Bài tập

1. Chứng minh rằng $C_{2n}^0 \cdot C_{2n}^2 \cdots C_{2n}^{2n} \le \left[\dfrac{4^n}{2(n + 1)}\right]^{n+1}$, với $n \in \mathbb{N}^*$.
2. Chứng minh rằng $1 - C_n^1 + C_n^2 - C_n^3 + \ldots + (-1)^p C_n^p = (-1)^p C_{n-1}^p$.
3. Chứng minh rằng $\left[\dfrac{(n + 2)2^{n-1} - 1}{n}\right]^n \ge (n + 1)! C_n^1 \cdot C_n^2 \cdots C_n^n,\ \forall n \in \mathbb{N}^*$.
4. *(Đề thi Cao đẳng – Đại học năm 2003).* Tính tổng $S = C_n^0 + \dfrac{2^2 - 1}{2} C_n^1 + \dfrac{2^3 - 1}{3} C_n^2 + \ldots + \dfrac{2^{n+1} - 1}{n + 1} C_n^n$.
5. Chứng minh rằng $1 + \dfrac{1}{2} C_n^1 + \dfrac{1}{3} C_n^2 + \ldots + \dfrac{1}{n} C_n^{n-1} + \dfrac{1}{n + 1} C_n^n \le \dfrac{2^{n+1} }{n + 1},\ \forall n \in \mathbb{N}^*$.
6. Chứng minh rằng $\dfrac{1}{2} C_n^1 - \dfrac{1}{3} C_n^2 + \ldots + \dfrac{(-1)^{n+1} }{n + 1} C_n^n < 1,\ \forall n \in \mathbb{N}^*$.
7. *(Đề thi đại học năm 2007, khối A).* Chứng minh rằng $\dfrac{1}{2} C_{2n}^1 + \dfrac{1}{4} C_{2n}^3 + \dfrac{1}{6} C_{2n}^5 + \ldots + \dfrac{1}{2n} C_{2n}^{2n-1} = \dfrac{2^{2n} - 1}{2n + 1}$.
8. *(T7/253, TH&TT).* Cho dãy số $(x_n)$ được xác định bởi $x_0 = 1,\ x_1 = 5$ và $x_{n+1} = 6x_n - x_{n-1}$, với mọi $n \ge 1$. Hãy tìm $\lim x_n \left\{ \sqrt{2} x_n \right\}$.
9. *(T9/258, TH&TT).* Cho tam giác $ABC$ có diện tích $S$, độ dài các cạnh lần lượt là $a, b, c$ và $n$ là một số nguyên dương. Chứng minh rằng
   $$a^{2n} + b^{2n} + c^{2n} \ge 3\left(\frac{4}{\sqrt{3} }\right)^n S^n + (a - b)^{2n} + (b - c)^{2n} + (c - a)^{2n}.$$
10. *(T3/279, TH&TT).* Chứng minh rằng $(x^2 + y^2)^n \ge 2^n x^n y^n + (x^n - y^n)^2$, trong đó $x, y$ là các số thực dương và $n$ là một số nguyên dương.
11. *(Russia 2000).* Cho $n$ là một số nguyên dương. Chứng minh rằng $\sin^n 2x + (\sin^n x - \cos^n x)^2 \le 1,\ \forall x \in \mathbb{R}$.
12. Cho $n$ là số nguyên dương, $n \ge 2$. Chứng minh rằng $C_{2n}^2 = 2 C_n^2 + n^2$.
