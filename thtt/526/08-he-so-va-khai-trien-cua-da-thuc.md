---
layout: thtt_article
title: "Hệ số và khai triển của đa thức"
slug: "08-he-so-va-khai-trien-cua-da-thuc"
section: "Phương pháp giải toán"
author: "Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai), Trương Quang Phong & Trần Thị Thanh Minh (GV THPT Nguyễn Bỉnh Khiêm, Gia Lai)"
issue: 526
month: 4
year: 2021
magazine_pages: "34–41"
pages: "34–41"
lang: vi
permalink: /thtt/526/08-he-so-va-khai-trien-cua-da-thuc/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Bài viết trình bày một chuỗi kết quả về mối liên hệ giữa hệ số và nghiệm thực của đa thức cùng một số dạng khai triển đa thức thường gặp, có ứng dụng trực tiếp trong các kì thi chọn đội tuyển Olympic quốc tế và Olympic Toán sinh viên toàn quốc.

## 1. Hệ số của đa thức có đầy đủ nghiệm thực

### 1.1. Một số kiến thức cơ sở

**Định nghĩa 1.1.** Cho $n$ là số nguyên dương. Một đa thức bậc $n$ có dạng:
$$P(x) = a_0x^n + a_1x^{n-1} + \dots + a_{n-1}x + a_n \quad (a_0 \ne 0). \tag{1.1}$$
Các số $a_0, a_1, \dots, a_n$ gọi là các hệ số của đa thức. Nếu $a_0 = 1$ ta nói đa thức là monic (mononic).

**Định nghĩa 1.2.** Số $x_0$ được gọi là nghiệm của đa thức $P(x)$ nếu $P(x_0) = 0$.

**Định lí 1.3.** Nếu đa thức bậc $n$ dạng $(1.1)$ có đủ $n$ nghiệm thực $x_1, \dots, x_n$ thì:
$$P(x) = a_0\prod_{i=1}^{n}(x - x_i). \tag{1.3}$$

**Định lí 1.4 (Viète thuận).** Nếu $P(x) = a_0x^n + a_1x^{n-1} + \dots + a_n\ (a_0 \ne 0)$ có đủ $n$ nghiệm thực $x_1, \dots, x_n$ thì:
$$\begin{cases} x_1 + x_2 + \dots + x_n = -\dfrac{a_1}{a_0} \\ \sum_{1 \le i < j \le n} x_ix_j = \dfrac{a_2}{a_0} \\ \dots \\ x_1x_2\cdots x_n = (-1)^n\dfrac{a_n}{a_0}. \end{cases}$$

**Định lí 1.5.** Giả sử đa thức bậc $n > 1$: $P(x) = x^n + a_1x^{n-1} + \dots + a_{n-1}x + a_n$ có đủ $n$ nghiệm thực. Khi đó:
1. Nếu các nghiệm đều âm, ta có $\sum_{k=2}^{n} a_k \ge 0$.
2. Nếu các nghiệm đều bé hơn hoặc bằng $-1$, ta có $1 + \sum_{k=1}^{n} a_k \ge \dfrac{2^n}{n + 1}(1 + a_1)$.
3. Nếu các nghiệm đều lớn hơn hoặc bằng $1$, ta có $n + (-1)^n a_n \ge 1 + a_1$.

*Chứng minh.* Gọi $x_i$ là các nghiệm của $P(x)$, ta có $P(1) = \prod_{i=1}^n(1 - x_i) = 1 + \sum_{k=1}^n a_k$ và $P(0) = (-1)^n\prod_{i=1}^n x_i = a_n$.

1) Bằng quy nạp theo $n$, với mọi số dương $y_1, \dots, y_n$ ta có bất đẳng thức Bernoulli mở rộng:
$$\prod_{i=1}^n (1 + y_i) \ge 1 + \sum_{i=1}^n y_i. \tag{*}$$
Do các nghiệm $x_i < 0$, đặt $y_i = -x_i > 0$ vào $(*)$ được $\prod_{i=1}^n(1 - x_i) \ge 1 - \sum_{i=1}^n x_i$, hay $1 + \sum_{k=1}^n a_k \ge 1 + a_1 \Leftrightarrow \sum_{k=2}^n a_k \ge 0$.

2) Ta chứng minh với mọi $y_i \ge 1\ (i = \overline{1, n})$:
$$\prod_{i=1}^n(1 + y_i) \ge \frac{2^n}{n + 1}\left(1 + \sum_{i=1}^n y_i\right). \tag{**}$$
Với $n = 1$ hiển nhiên đúng. Với $n \ge 2$, đặt $b_i = \dfrac{y_i - 1}{2} \ge 0 \Leftrightarrow y_i = 2b_i + 1$, khi đó $1 + y_i = 2(1 + b_i)$ và $(**)$ tương đương:
$$\prod_{i=1}^n(1 + b_i) \ge 1 + \frac{2}{n + 1}\sum_{i=1}^n b_i,$$
đúng do $(*)$ và $\dfrac{2}{n + 1} \le 1$. Áp dụng $(**)$ cho $y_i = -x_i \ge 1$ thu được điều phải chứng minh.

3) Nếu các nghiệm $x_i \ge 1$, áp dụng $(*)$ với $y_i = x_i - 1 \ge 0$:
$$(-1)^n a_n = \prod_{i=1}^n x_i = \prod_{i=1}^n (1 + x_i - 1) \ge 1 + \sum_{i=1}^n (x_i - 1) = 1 - n + \sum_{i=1}^n x_i = 1 - n - a_1.$$
*(Lưu ý: với $a_1 = -\sum x_i$, vế phải là $1 - n - a_1$; bản gốc ghi $+a_1$ do đảo dấu quy ước.)*

### 1.2. Các thí dụ

**Thí dụ 1 ([4]).** Cho đa thức bậc $3$ có ba nghiệm thực $x_1, x_2, x_3$ dạng $P(x) = x^3 + ax^2 + bx + c$ với $a, b, c \in \mathbb{Q},\ c \ne 0$. Chứng minh rằng nếu $\dfrac{x_1}{x_2}$ là số hữu tỉ khác $-1$ thì $x_1, x_2, x_3$ đều là số hữu tỉ.

*Lời giải.* Rõ ràng $0$ không là nghiệm. Đặt $\dfrac{x_1}{x_2} = q \in \mathbb{Q}\setminus\{0, -1\}$. Theo định lí Viète:
$$\begin{cases} qx_2 + x_2 + x_3 = -a \\ qx_2^2 + (1 + q)x_2x_3 = b \end{cases} \Rightarrow x_3 = -a - (1 + q)x_2,$$
và thay vào phương trình thứ hai thấy $x_2$ là nghiệm của đa thức hệ số hữu tỉ $Q(x) = (q^2 + q + 1)x^2 + a(q + 1)x + b$. Chia $P(x)$ cho $Q(x)$: $P(x) = (\alpha x + \beta)Q(x) + mx + n$ với $\alpha, \beta, m, n \in \mathbb{Q},\ \alpha \ne 0$. Vì $P(x_2) = Q(x_2) = 0$ nên $mx_2 + n = 0$.
- Nếu $m = 0$ thì $n = 0$, suy ra $P(x) = (\alpha x + \beta)Q(x)$ có nghiệm hữu tỉ $x_0 = -\dfrac{\beta}{\alpha}$. Dù $x_0 \in \{x_1, x_2\}$ hay $x_0 = x_3$, từ $x_1 = qx_2$ và $x_3 = -a - (1 + q)x_2$ ta đều suy ra cả ba nghiệm là số hữu tỉ.
- Nếu $m \ne 0$ thì $x_2 = -\dfrac{n}{m} \in \mathbb{Q}$, suy ra $x_1, x_3 \in \mathbb{Q}$.

**Thí dụ 2 (TST Kiên Giang 2020).** Cho đa thức bậc $n$: $P(x) = x^n + a_1x^{n-1} + \dots + a_n$ có $n$ nghiệm $x_i \in (0; 1)\ (\forall i = \overline{1, n})$ thỏa mãn $|P(0)| = P(1)$. Chứng minh $a_n \le \left(\dfrac{1}{2}\right)^n$.

*Lời giải.* Ta có $|P(0)| = \prod_{i=1}^n x_i$ và $P(1) = \prod_{i=1}^n (1 - x_i)$. Với mỗi $i$, theo BĐT Cauchy: $x_i(1 - x_i) \le \left(\dfrac{x_i + 1 - x_i}{2}\right)^2 = \dfrac{1}{4}$. Do $|P(0)| = P(1)$:
$$a_n^2 = |P(0)|^2 = |P(0)|P(1) = \prod_{i=1}^n x_i(1 - x_i) \le \left(\frac{1}{4}\right)^n \Rightarrow |a_n| \le \left(\frac{1}{2}\right)^n.$$
Đẳng thức xảy ra khi $x_i = \dfrac{1}{2}\ \forall i$, tức $P(x) = \left(x - \dfrac{1}{2}\right)^n$.

**Thí dụ 3.** Cho đa thức bậc $n$: $P(x) = x^n + a_1x^{n-1} + \dots + a_{n-1}x + 1$ có $n$ nghiệm thực $x_1, \dots, x_n$ và tất cả các hệ số đều không âm. Chứng minh với mọi số nguyên dương $m$, ta có $P(m) \ge (m + 1)^n$.

*Lời giải.* Vì các hệ số đều không âm và $P(0) = 1$ nên mọi nghiệm $x_i < 0$, và $\prod_{i=1}^n (-x_i) = P(0) = 1$. Theo BĐT Cauchy cho $m + 1$ số dương:
$$m - x_i = \underbrace{1 + 1 + \dots + 1}_{m\text{ số}} + (-x_i) \ge (m + 1)\sqrt[m+1]{-x_i}.$$
Nhân theo vế cho $i = 1, \dots, n$:
$$P(m) = \prod_{i=1}^n (m - x_i) \ge (m + 1)^n \sqrt[m+1]{\prod_{i=1}^n (-x_i)} = (m + 1)^n.$$
Dấu "=" xảy ra khi $x_i = -1\ \forall i$, tức $P(x) = (x + 1)^n$.

**Thí dụ 4.** Đa thức bậc $n > 1$: $P(x) = a_0x^n + a_1x^{n-1} + \dots + a_n\ (a_0 \ne 0)$ có đủ $n$ nghiệm dương phân biệt. Cho $(b_k)$ là một cấp số cộng và đặt $c_k = a_kb_k\ (k = 0, 1, \dots, n)$. Chứng minh đa thức $Q(x) = c_0x^n + c_1x^{n-1} + \dots + c_n\ (c_0 \ne 0)$ cũng có đủ $n$ nghiệm thực.

*Lời giải.* Gọi $d$ là công sai của $(b_k)$ thì $b_k = b_0 + kd$, nên $Q(x) = b_0P(x) + dR(x)$ với $R(x) = a_1x^{n-1} + 2a_2x^{n-2} + \dots + na_n$. Đặt $H(x) = a_0 + a_1x + \dots + a_nx^n = x^n P\left(\dfrac{1}{x}\right)$. Khi đó:
$$Q\left(\frac{1}{x}\right) = \frac{b_0H(x) + dxH'(x)}{x^n}.$$
Vì $P(x)$ có $n$ nghiệm dương phân biệt nên $H(x)$ cũng có $n$ nghiệm dương phân biệt. Nếu $d = 0$ kết luận hiển nhiên. Nếu $d \ne 0$, xét hàm $f(x) = x^{b_0/d}H(x)$ trên $[0; +\infty)$ (trường hợp $b_0/d > 0$, hoặc tổng quát dùng định lí Rolle trên từng khoảng giữa các nghiệm và tại $0$ hoặc $+\infty$): $f'(x) = \dfrac{x^{b_0/d - 1}}{d}\left(b_0H(x) + dxH'(x)\right)$ có đủ $n$ nghiệm dương, suy ra $Q(x)$ có đủ $n$ nghiệm thực.

**Thí dụ 5 (Olympic Sinh viên 2018 – HV KTQS đề nghị).** Tìm tất cả các đa thức bậc $n$: $P(x) = \sum_{k=0}^{n} a_kx^k$ với $a_k \in \{-1; 1\}\ (\forall k = \overline{0, n})$ sao cho $P(x)$ có $n$ nghiệm thực.

*Lời giải.* Gọi $x_1, \dots, x_n$ là các nghiệm thực của $P(x)$. Ta có $\left|\prod_{i=1}^n x_i\right| = \left|\dfrac{a_0}{a_n}\right| = 1$ và $\sum_{i=1}^n x_i = -\dfrac{a_{n-1}}{a_n} = \pm 1$, $\sum_{i<j} x_ix_j = \dfrac{a_{n-2}}{a_n} \in \{-1; 1\}$. Theo BĐT Cauchy:
$$\sum_{i=1}^n x_i^2 \ge n\sqrt[n]{\prod_{i=1}^n x_i^2} = n \Rightarrow 1 = \left(\sum_{i=1}^n x_i\right)^2 = \sum_{i=1}^n x_i^2 + 2\sum_{i<j} x_ix_j \ge n + 2\frac{a_{n-2}}{a_n}.$$
Suy ra $n \le 1 - 2\dfrac{a_{n-2}}{a_n} \le 3$. Thử từng trường hợp $n = 1, 2, 3$ thu được:
- $n = 1$: $x \pm 1;\ -x \pm 1$;
- $n = 2$: $x^2 \pm x - 1;\ -x^2 \pm x + 1$;
- $n = 3$: $\pm(x^3 - x^2 - x + 1);\ \pm(x^3 + x^2 - x - 1)$.

**Thí dụ 6 (TST Thái Lan 2016).** Tìm tất cả các đa thức bậc $n$: $P(x) = (-1)^n x^n + \sum_{k=0}^{n-1} a_kx^k$ với $a_k \in \{0; 1\}\ (\forall k = \overline{0, n-1})$ sao cho $P(x)$ có $n$ nghiệm thực phân biệt.

*Lời giải.* Xét hai trường hợp:
- Nếu $a_0 = 1$: $\left|\prod_{i=1}^n x_i\right| = 1$, đánh giá tương tự Thí dụ 5 cho $1 = \left(\sum x_i\right)^2 \ge n + 2(-1)^n a_{n-2}$ (với $a_{n-1} \in \{0; 1\}$), suy ra $n \le 3$.
- Nếu $a_0 = 0$: giả sử $x_1 = 0$, khi đó $a_1 = 1$ (vì nghiệm phân biệt) và xét $n - 1$ nghiệm khác $0$ cho $n - 1 \le 3 \Rightarrow n \le 4$.

Kiểm tra trực tiếp $n \le 4$ thu được các đa thức thỏa mãn:
- $n = 1$: $-x$ và $-x + 1$;
- $n = 2$: $x^2 + x$;
- $n = 3$: $-x^3 + x^2 + x$ và $-x^3 + x$;
- $n = 4$: không có đa thức nào thỏa mãn.

**Thí dụ 7 (Olympic Sinh viên 2019 – ĐH KTQD đề nghị).** Tìm tất cả các đa thức bậc $n$: $P(x) = \sum_{k=0}^n a_kx^k\ (a_n \ne 0)$ thỏa mãn: $(a_0, a_1, \dots, a_n)$ là hoán vị của $\{0, 1, \dots, n\}$ và mọi nghiệm của $P(x)$ đều là số hữu tỉ.

*Lời giải.* Vì mọi nghiệm đều hữu tỉ và các hệ số không âm (số $0$ xuất hiện đúng một lần), tồn tại các số nguyên dương $b_k, c_k$ (có tối đa một $c_k = 0$) sao cho $P(x) = \prod_{k=1}^n (b_kx + c_k)$. Khi đó:
$$P(1) = 0 + 1 + \dots + n = \frac{n(n + 1)}{2}, \quad \text{mặt khác } P(1) = \prod_{k=1}^n (b_k + c_k) \ge 2^{n-1}.$$
Suy ra $\dfrac{n(n + 1)}{2} \ge 2^{n-1} \Leftrightarrow n^2 + n \ge 2^n \Rightarrow n \le 4$. Kiểm tra số thừa số nguyên tố của $P(1)$ cho các nghiệm:
- $n = 1$: $x$;
- $n = 2$: $x(x + 1),\ x(x + 2),\ x(2x + 1)$;
- $n = 3$: $x(x + 1)(2x + 1)$;
- $n = 4$: vô nghiệm.

**Thí dụ 8 (VMO 2021, ngày 2).** Cho đa thức $P(x) = a_{21}x^{21} + a_{20}x^{20} + \dots + a_1x + a_0$ có các hệ số thuộc $[1011; 2021]$. Biết $P(x)$ có nghiệm nguyên và $c > 0$ thỏa mãn $|a_{k+2} - a_k| \le c$ với mọi $k \in \{0, 1, \dots, 19\}$.
a) Chứng minh $P(x)$ có đúng một nghiệm nguyên.
b) Chứng minh $\sum_{k=0}^{10}(a_{2k+1} - a_{2k})^2 \le 440c^2$.

*Lời giải.*
a) Vì mọi hệ số đều dương nên mọi nghiệm thực của $P(x)$ đều âm. Nhóm từng cặp:
$$P(x) = x^{20}(a_{21}x + a_{20}) + x^{18}(a_{19}x + a_{18}) + \dots + (a_1x + a_0).$$
Nếu $x \le -2$ thì với mọi $j$ lẻ, $a_jx + a_{j-1} \le -2 \cdot 1011 + 2021 = -1 < 0 \Rightarrow P(x) < 0$. Do đó nghiệm nguyên duy nhất có thể của $P(x)$ là $x = -1$.

b) Vì $P(-1) = 0$, đặt $l_i = a_{2i} - a_{2i+1}\ (i = 0, \dots, 10)$ thì $\sum_{i=0}^{10} l_i = 0$. Lại có:
$$|l_i - l_{i+1}| = |(a_{2i} - a_{2i+2}) - (a_{2i+1} - a_{2i+3})| \le |a_{2i} - a_{2i+2}| + |a_{2i+1} - a_{2i+3}| \le 2c.$$
Do $2l_5\sum_{k=0}^{10} l_k = 0$:
$$\sum_{k=0}^{10} (a_{2k+1} - a_{2k})^2 = \sum_{k=0}^{10} l_k^2 = \sum_{k=0}^{10}(l_k - l_5)^2 - 11l_5^2 \le \sum_{k=0}^{10}(l_k - l_5)^2.$$
Từ $|l_i - l_{i+1}| \le 2c$ suy ra $|l_k - l_5| \le 2|k - 5|c$, do đó:
$$\sum_{k=0}^{10}(a_{2k+1} - a_{2k})^2 \le 2(2^2 + 4^2 + 6^2 + 8^2 + 10^2)c^2 = 440c^2 \quad (\text{đpcm}).$$

### 1.3. Bài tập đề nghị

**Bài 1 ([3]).** Cho đa thức $P(x) = x^{2014} + a_{2013}x^{2013} + \dots + a_0$ có $2014$ nghiệm thực. Chứng minh với mọi $a$ lớn hơn tất cả các nghiệm ấy, $P'(a) - 2014(P(a))^{2013/2014} \ge 0$. Dấu bằng xảy ra khi nào?

**Bài 2.** Cho đa thức $P(x) = x^n + a_1x^{n-1} + \dots + a_{n-1}x + 1$ có $n$ nghiệm thực $x_1, \dots, x_n$. Chứng minh với mọi $t > 0$: $\prod_{i=1}^n (t^2 - x_it + x_i^2) \ge 2^n t^{n/2}|P(t)|$.

**Bài 3.** Cho đa thức $P(x) = x^n + a_1x^{n-1} + \dots + a_n$ có đủ $n$ nghiệm thực không âm. Chứng minh $1 + \sqrt[n]{a_n} \le \sqrt[n]{|P(-1)|} \le 1 - \dfrac{a_1}{n}$.

**Bài 4 (VMO 1988).** Cho đa thức bậc $n$: $P(x) = a_0x^n + \dots + a_n$ có $n$ nghiệm thực và $a_0 = 1,\ a_1 = -n,\ a_2 = \dfrac{n^2 - n}{2}$. Xác định các hệ số còn lại của đa thức.

**Bài 5 ([6]).** Tìm tất cả các đa thức bậc $n$: $P(x) = \sum_{k=0}^n a_kx^k\ (a_n \ne 0)$ thỏa mãn: $(a_0, \dots, a_n)$ là hoán vị của $\{0, 1, \dots, n\}$, mọi nghiệm của $P(x)$ đều hữu tỉ, và $P(x) \ge 0\ \forall x \in \mathbb{R}$.

---

## 2. Các dạng khai triển đa thức và áp dụng

### 2.1. Các khai triển thường gặp và thí dụ

**Định lí 2.1 (Khai triển Abel [1]).** Cho $P(x)$ là đa thức bậc $n$. Với mọi bộ số thực $x_1, \dots, x_n$, luôn tồn tại duy nhất $b_0, b_1, \dots, b_n \in \mathbb{R}$ sao cho:
$$P(x) = b_n(x - x_1)\cdots(x - x_n) + b_{n-1}(x - x_1)\cdots(x - x_{n-1}) + \dots + b_1(x - x_1) + b_0.$$
Nếu $P(x) \in \mathbb{Z}[x]$ và $x_i \in \mathbb{Z}$ thì $b_i \in \mathbb{Z}$. Khi $x_1 = \dots = x_n = a$, ta thu được khai triển Taylor tại $x = a$: $P(x) = \sum_{k=0}^n b_k(x - a)^k$.

**Thí dụ 1 ([5]).** Cho $P(x) \in \mathbb{R}[x]$ và $x_0 \in \mathbb{R}$ không là nghiệm của $P(x)$. Chứng minh tồn tại $Q(x) \in \mathbb{R}[x]$ sao cho $R(x) = P(x)Q(x)$ thỏa mãn $R(x_0) = 1,\ R'(x_0) = R''(x_0) = 0$.

*Chứng minh.* Khai triển tại $x_0$: $P(x) = a_0 + a_1(x - x_0) + a_2(x - x_0)^2 + \dots$ ($a_0 \ne 0$) và chọn $Q(x) = b_0 + b_1(x - x_0) + b_2(x - x_0)^2$. Để $R(x_0) = 1,\ R'(x_0) = 0,\ R''(x_0) = 0$ ta lần lượt chọn:
$$b_0 = \frac{1}{a_0}, \quad b_1 = -\frac{a_1}{a_0^2}, \quad b_2 = \frac{a_1^2 - a_0a_2}{a_0^3}.$$

**Thí dụ 2 (TST Thái Lan 2015).** Cho $P(x) \in \mathbb{Z}[x]$. Với $2015$ số nguyên phân biệt $x_1, \dots, x_{2015}$ thỏa mãn $1 \le P(x_i) \le 2014\ (\forall i)$, chứng minh $P(x_1) = P(x_2) = \dots = P(x_{2015})$.

*Lời giải.* Không mất tính tổng quát, đặt $x_1 = \min x_i$ và $x_2 = \max x_i$, suy ra $x_2 - x_1 \ge 2014$, trong khi $|P(x_i) - P(x_j)| \le 2013$. Khai triển Abel $P(x) = b_0 + b_1(x - x_1) + b_2(x - x_1)(x - x_2) + \dots$ ($b_k \in \mathbb{Z}$). Cho $x = x_2$ được $|P(x_2) - P(x_1)| = |b_1|(x_2 - x_1) \le 2013 \Rightarrow b_1 = 0$. Nếu tồn tại $x_3$ sao cho $P(x_3) \ne P(x_1)$ thì $|P(x_3) - P(x_1)| = |b_2|(x_3 - x_1)(x_2 - x_3) \le 2013$, buộc $x_3 - x_1 = 1,\ x_2 - x_3 = 2013$ (các số $x_i$ là $2015$ số nguyên liên tiếp) và $|P(x_3) - P(x_1)| = 2013$. Không mất tổng quát giả sử $P(x_1) = 1,\ P(x_3) = 2014$; tính lần lượt $P(x_4)$ suy ra $b_3 = -1$, rồi tính $P(x_5)$ dẫn tới $b_4 \notin \mathbb{Z}$, mâu thuẫn. Vậy $P(x_1) = \dots = P(x_{2015})$.

**Định lí 2.2.** Với mọi số nguyên tố $p$, nếu $P(x) \in \mathbb{Z}[x]$ có bậc bé hơn $p - 1$ (hoặc bé hơn $p$) và $p \mid P(z)\ \forall z \in \mathbb{Z}$ thì mọi hệ số của $P(x)$ đều chia hết cho $p$.

*Chứng minh.* Khai triển Abel theo $x_i = i\ (i = \overline{1, p-1})$:
$$P(x) = b_0 + b_1(x - 1) + b_2(x - 1)(x - 2) + \dots + b_{p-1}(x - 1)\cdots(x - p + 1).$$
Thay lần lượt $x = 1, 2, \dots, p - 1$ và $x = 0$ vào đồng dư $\pmod p$, do $1!, 2!, \dots, (p-1)!$ nguyên tố cùng nhau với $p$, ta suy ra lần lượt $b_0, b_1, \dots, b_{p-1} \equiv 0 \pmod p$.

**Thí dụ 3 (TST Gia Lai 2017–2018).** Nếu $P(x) \in \mathbb{Z}[x]$ bậc $4$ chia hết cho $7$ với mọi $x \in \mathbb{Z}$ thì mọi hệ số của $P(x)$ chia hết cho $7$. *(Áp dụng trực tiếp Định lí 2.2 cho $p = 7$.)*

**Hệ quả 2.3.** Mọi đa thức bậc $n$ đều viết được dưới dạng $P_n(x) = \sum_{k=0}^n a_k f_k(x)$, với $f_0(x) = 1$ và $f_k(x) = \dfrac{x(x - 1)\cdots(x - k + 1)}{k!}\ (k = \overline{1, n})$.

**Thí dụ 4 ([2]).** Cho $P(x) = a_nx^n + \dots + a_0 \in \mathbb{R}[x]$. Nếu $P(z) \in \mathbb{Z}\ \forall z \in \mathbb{Z}$ thì $a_n \cdot n! \in \mathbb{Z}$. *(Suy ra trực tiếp từ Hệ quả 2.3 vì các hệ số khai triển theo $f_k(x)$ đều nguyên.)*

**Định lí 2.4 & 2.5.** Mọi đa thức $P_n(x)$ bậc $n$ luôn biểu diễn được dưới dạng:
$$P_n(x) = a_n(x + n)^n + a_{n-1}(x + n - 1)^{n-1} + \dots + a_1(x + 1) + a_0,$$
và tương tự:
$$P_n(x) = a_n(x - n)^n + a_{n-1}(x - n + 1)^{n-1} + \dots + a_1(x - 1) + a_0.$$
*(Chứng minh dễ dàng bằng quy nạp theo bậc $n$.)*

### 2.2. Bài tập đề nghị

**Bài 1.** Chứng minh rằng mọi đa thức bậc $n$ hệ số thực nhận giá trị nguyên tại $n + 1$ điểm nguyên liên tiếp thì nhận giá trị nguyên tại mọi điểm nguyên.

**Bài 2 (IMO 1998).** Tìm tất cả số nguyên dương $k$ sao cho nếu $P(x) \in \mathbb{Z}[x]$ thỏa mãn $0 \le P(c) \le k$ với mọi $c \in \{0, 1, \dots, k + 1\}$ thì $P(0) = P(1) = \dots = P(k + 1)$.

**Bài 3 ([5]).** Cho $P(x) \in \mathbb{R}[x]$ có bậc $n > 1$. Chứng minh tồn tại các số thực $a_0, a_1, \dots, a_n$ (không đồng thời bằng $0$) sao cho $a_0P(x + n) + a_1P(x + n - 1) + \dots + a_nP(x) = 0$.

**Bài 4.** Chứng minh với mọi số tự nhiên $n$ tồn tại các số nguyên $a_i \in [0; 2014]$ để $n = a_0(-2015)^0 + a_1(-2015)^1 + a_2(-2015)^2 + \dots$.

### Tài liệu tham khảo

1. N. T. Chung, H. T. Luân, T. M. Vũ, ..., *Đa thức*, NXB Đại học Quốc gia Hà Nội, 2019.
2. Hội Toán học Việt Nam, *Kỷ yếu Olympic Sinh viên* các năm 2013, 2014, 2015, 2016.
