---
layout: thtt_article
title: "Ứng dụng tích phân để chứng minh bất đẳng thức"
slug: "06-ung-dung-tich-phan-chung-minh-bat-dang-thuc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Sinh Nguyên"
issue: 203
month: 5
year: 1994
magazine_pages: "14–15"
lang: vi
permalink: /thtt/203/06-ung-dung-tich-phan-chung-minh-bat-dang-thuc/
---

Trong chương trình PT ta có một ứng dụng của phép tính tích phân:

Diện tích hình phẳng giới hạn bởi hai đường thẳng $x = a$, $x = b$ và đồ thị của hai hàm $y_1 = f_1(x)$ và $y_2 = f_2(x)$ liên tục trên $[a, b]$ sao cho $f_1(x) \ge f_2(x)$ với mọi $x \in [a, b]$ được cho bởi công thức:

$$S = \int_a^b \bigl[f_1(x) - f_2(x)\bigr]\,dx$$

(xem *Giải tích 12* Ngô Thúc Lanh trang 128, Phan Đức Chính trang 159, Trần Văn Hạo trang 137). Trong các kì thi tốt nghiệp PTTH của miền Nam trước đây hầu như năm nào cũng có dạng toán này. Ở đây, bài báo này đề cập đến một ứng dụng bài toán tính diện tích bằng tích phân này để chứng minh một số bất đẳng thức. Phương pháp này có hiệu lực đối với các bất đẳng thức có chứa hàm mũ hay lôgarit.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Diện tích hình phẳng giới hạn bởi hai đồ thị y1 = f1(x) và y2 = f2(x) trên đoạn [a, b]">
  <figcaption>Hình 1</figcaption>
</figure>

## Ví dụ 1 (Bất đẳng thức Young)

Cho các số $p > 1,\; q > 1$ liên hệ với nhau bởi $\dfrac{1}{p} + \dfrac{1}{q} = 1$. Thế thì với mọi $a, b$ dương ta có:

$$ab \le \frac{a^p}{p} + \frac{b^q}{q}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Minh họa bất đẳng thức Young bằng diện tích S1, S2 dưới đường cong y = x^(p-1)">
  <figcaption>Hình 2</figcaption>
</figure>

**Giải.** Xét đường cong $y = x^{p-1}$ với $x > 0,\; p > 1$. Ta cũng có $x = y^{q-1}$. Ta thấy (hình 2) tổng diện tích $S_1, S_2$ lớn hơn hoặc bằng diện tích hình chữ nhật $ACBO$. Ta tính $S_1, S_2$:

$$S_1 = \int_0^a x^{p-1}\,dx = \left.\frac{x^p}{p}\right|_0^a = \frac{a^p}{p},$$

$$S_2 = \int_0^b y^{q-1}\,dy = \left.\frac{y^q}{q}\right|_0^b = \frac{b^q}{q}.$$

Vậy:

$$S_{AOBC} = ab \le S_1 + S_2 \implies ab \le \frac{a^p}{p} + \frac{b^q}{q} \quad (\text{đpcm}).$$

## Ví dụ 2

Cho $a, b$ là các số lớn hơn hay bằng $1$. Chứng minh rằng:

$$ab \le e^{a-1} + b\ln b.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3: Minh họa bất đẳng thức ab <= e^(a-1) + b ln b bằng đường cong y = ln x">
  <figcaption>Hình 3</figcaption>
</figure>

**Giải.** Xét đường cong $y = \ln x$ ($x \ge 1$) và các điểm $A, B, C$ (hình 3). Diện tích hình chữ nhật $ACBO$ không lớn hơn tổng diện tích $S_1, S_2$. Mà $S_{ACBO} = b(a - 1)$, và:

$$S_1 = \int_0^{a-1} e^y\,dy = \left.e^y\right|_0^{a-1} = e^{a-1} - 1,$$

$$S_2 = \int_1^b \ln x\,dx = \left.(x\ln x - x)\right|_1^b = b\ln b - b + 1.$$

Vậy:

$$(a - 1)b \le b\ln b - b + 1 + e^{a-1} - 1 = b\ln b - b + e^{a-1} \iff ab \le b\ln b + e^{a-1} \quad (\text{đpcm}).$$

## Ví dụ 3

Chứng minh rằng với mọi số tự nhiên $n > 1$ ta có:

$$n! < n^{n + \frac{1}{2}} e^{1 - n}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-06-h4.svg' | relative_url }}" alt="Hình 4: Các hình thang nội tiếp dưới đồ thị y = ln x chứng minh bất đẳng thức cho n!">
  <figcaption>Hình 4</figcaption>
</figure>

**Giải.** Trong mặt phẳng tọa độ, lấy các điểm $A_i$ có hoành độ $x_{A_i} = i$ ($i = 1, \ldots, n$). Gọi $B_i$ là các điểm trên đường cong $y = \ln x$ có hình chiếu trên trục hoành là $A_i$ ($i = 1, 2, \ldots, n$). Diện tích hình thang cong $A_1 B_n A_n$ lớn hơn tổng diện tích các hình thang $A_1 A_2 B_2,\; B_2 A_2 A_3 B_3,\; \ldots,\; A_{n-1} A_n B_n B_{n-1}$:

$$\begin{aligned}
&\frac{\ln 1 + \ln 2}{2} + \frac{\ln 2 + \ln 3}{2} + \ldots + \frac{\ln(n - 1) + \ln n}{2} < \int_1^n \ln x\,dx \\
&\iff \ln 1 + \ln 2 + \ln 3 + \ldots + \ln(n - 1) + \frac{\ln n}{2} < n\ln n - n + 1 \\
&\iff \ln n! < \left(n + \frac{1}{2}\right)\ln n - n + 1 = \ln\left(n^{n + \frac{1}{2}} e^{1 - n}\right) \\
&\iff n! < n^{n + \frac{1}{2}} e^{1 - n}.
\end{aligned}$$

## Bài tập áp dụng

Các bạn thử vận dụng phương pháp này để chứng minh các bất đẳng thức:

1. $b(a + 1) \le e^a + b\ln b$ với $a, b > 0$.
2. $(n + 1)ab \le a^{n+1} + n b^{\frac{n+1}{n}}$ ($a, b > 0$, $n$ nguyên dương).
3. Chứng minh rằng với mọi $n$ nguyên dương:

$$\ln(n + 1) < 1 + \frac{1}{2} + \ldots + \frac{1}{n}.$$
