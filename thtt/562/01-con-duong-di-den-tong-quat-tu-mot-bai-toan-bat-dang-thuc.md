---
layout: thtt_article
title: "Con đường đi đến tổng quát từ một bài toán bất đẳng thức"
slug: "01-con-duong-di-den-tong-quat-tu-mot-bai-toan-bat-dang-thuc"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Minh Thắng (GV THCS Nguyễn Du, TP. Hà Tĩnh, Hà Tĩnh)"
issue: 562
month: 4
year: 2024
magazine_pages: "1–6, 12"
pages: "1–6, 12"
lang: vi
permalink: /thtt/562/01-con-duong-di-den-tong-quat-tu-mot-bai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong toán học nói chung và chủ đề bất đẳng thức nói riêng, việc tìm cách khai thác bài toán và đưa ra dạng tổng quát là con đường đúng đắn trong học toán. Bài viết này trình bày ba bài toán mẫu cùng quá trình tổng quát hóa chúng.

## I. Bài toán thứ nhất

**Bài toán 1.1 (Bài toán gốc).** *Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 6$. Tìm GTLN của $M_1 = a^2b + b^2c + c^2a$.*

*Lời giải.* Không mất tính tổng quát giả sử $a = \max\{a, b, c\}$. Ta có:
$$M_1 = a^2b + b^2c + \frac{c\cdot ca}{2} + \frac{c^2a}{2} \le a^2b + abc + \frac{aca}{2} + \frac{c^2a}{2} = a(a + c)\left(b + \frac{c}{2}\right).$$
Suy ra theo bất đẳng thức Cauchy:
$$2M_1 \le a(a + c)(2b + c) \le \left(\frac{a + (a + c) + (2b + c)}{3}\right)^3 = \left(\frac{2(a + b + c)}{3}\right)^3 = 64 \Rightarrow M_1 \le 32.$$
Dấu bằng xảy ra khi $(a, b, c) = (4, 2, 0)$ và các hoán vị vòng quanh. Vậy $\max M_1 = 32$.

**Bài toán 1.2.** *Cho các số thực $a, b, c$ không âm thỏa mãn $a + b + c = 8$. Tìm GTLN của $M_2 = a^3b + b^3c + c^3a$.*

*Lời giải.* Giả sử $a = \max\{a, b, c\}$. Tương tự:
$$M_2 \le a^3b + a^2bc + \frac{a^2ca}{2} + \frac{ac^2a}{2} = a^2(a + c)\left(b + \frac{c}{2}\right) \Rightarrow 3M_2 \le a \cdot a \cdot (a + c)(3b + 2c).$$
Theo Cauchy cho $4$ số:
$$3M_2 \le \left(\frac{3(a + b + c)}{4}\right)^4 = 6^4 \Rightarrow M_2 \le 432.$$
Vậy $\max M_2 = 432$ khi $(a, b, c) = (6, 2, 0)$ và các hoán vị vòng quanh.

**Bài toán 1.3 (Bài toán tổng quát 1).** *Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = k$. Tìm GTLN của $M = a^nb + b^nc + c^na$ với $n \in \mathbb{N}, n \ge 2$.*

*Lời giải.* Giả sử $a = \max\{a, b, c\}$. Tương tự ta có:
$$M \le a^{n-1}(a + c)\left(b + \frac{c}{2}\right) \Rightarrow nM \le a^{n-1}\left(a + \frac{nc}{2}\right)\left(nb + \frac{nc}{2}\right) \quad \left(\text{do } c \le \frac{nc}{2}\right).$$
Áp dụng bất đẳng thức Cauchy cho $n + 1$ số không âm:
$$nM \le \left(\frac{(n - 1)a + \left(a + \dfrac{nc}{2}\right) + \left(nb + \dfrac{nc}{2}\right)}{n + 1}\right)^{n+1} = \left(\frac{nk}{n + 1}\right)^{n+1}.$$
Vậy $\max M = \dfrac{1}{n}\left(\dfrac{nk}{n + 1}\right)^{n+1}$, đạt được khi $a = \dfrac{nk}{n + 1}, b = \dfrac{k}{n + 1}, c = 0$ và các hoán vị vòng quanh.

**Bài tập áp dụng:** Cho $a, b, c \ge 0$, tìm GTLN của:
1. $M = a^2b + b^2c + c^2a$ với $a + b + c = 9$.
2. $M = a^3b + b^3c + c^3a$ với $a + b + c = 8$.
3. $M = a^4b + b^4c + c^4a$ với $a + b + c = 10$.
4. $M = a^5b + b^5c + c^5a$ với $a + b + c = 6$.

## II. Bài toán thứ hai

**Bài toán 2.1 (Bài toán gốc).** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của $N_1 = a^2 + b^2 + c^2$.*

*Lời giải.*
- **Cách 1:** Từ $(2 - a)(2 - b)(2 - c) + abc \ge 0$ khai triển thu được $2(ab + bc + ca) \ge 4$, suy ra $N_1 = (a + b + c)^2 - 2(ab + bc + ca) \le 9 - 4 = 5$.
- **Cách 2:** Giả sử $a = \max\{a, b, c\} \Rightarrow 1 \le a \le 2 \Rightarrow a^2 - 3a + 2 \le 0$. Khi đó $N_1 = a^2 + (3 - a)^2 - 2bc \le 2(a^2 - 3a + 2) + 5 \le 5$.

Vậy $\max N_1 = 5$ khi $(a, b, c) = (2, 1, 0)$ và các hoán vị.

**Bài toán 2.2.** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của $N_2 = a^3 + b^3 + c^3$.*

*Lời giải.*
- **Cách 1:** Giả sử $a \ge b \ge c \Rightarrow 1 \le a \le 2$. Ta có $N_2 \le a^3 + (b + c)^3 = a^3 + (3 - a)^3 = 9(a^2 - 3a + 2) + 9 \le 9$.
- **Cách 2:** Từ $a^2 \le 3a - 2$ suy ra $a^3 \le 3a^2 - 2a \le 7a - 6$. Xét hai trường hợp $b \le 1$ và $b > 1$ đều thu được $N_2 \le 9$.

Vậy $\max N_2 = 9$ khi $(a, b, c) = (2, 1, 0)$ và các hoán vị.

**Bài toán 2.3.** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của $N_3 = a^4 + b^4 + c^4$.*

*Lời giải.* Với $1 \le a \le 2$, hạ bậc liên tiếp: $a^2 \le 3a - 2 \Rightarrow a^3 \le 7a - 6 \Rightarrow a^4 \le 15a - 14$. Xét $0 \le b \le 1$ và $1 \le b \le 2$ đều suy ra $N_3 \le 17$. Vậy $\max N_3 = 17$ khi $(a, b, c) = (2, 1, 0)$ và các hoán vị.

**Bài toán 2.4 (Bài toán tổng quát 2).** *Cho $a, b, c \in [0; 2]$ thỏa mãn $a + b + c = 3$. Tìm GTLN của $N = a^n + b^n + c^n$ với $n \in \mathbb{N}^*, n \ge 2$.*

*Lời giải.* Trước hết chứng minh với mọi $a \in [1; 2]$ và $n \ge 2$:
$$a^n \le (2^n - 1)a - (2^n - 2).$$
Biến đổi tương đương thành:
$$(2 - a)\left[a(2^{n-2} + 2^{n-3}a + \cdots + a^{n-2}) - (2^{n-1} - 1)\right] \ge 0.$$
Biểu thức trong ngoặc vuông bằng $2^{n-2}(a - 1) + 2^{n-3}(a^2 - 1) + \cdots + (a^{n-1} - 1) \ge 0$ nên bất đẳng thức đúng.

Giả sử $a \ge b \ge c$ ($1 \le a \le 2, 0 \le c \le 1$).
- **TH1 ($0 \le b \le 1$):** $N \le (2^n - 1)a - (2^n - 2) + b + c = a(2^n - 2) - 2^n + 5 \le 2(2^n - 2) - 2^n + 5 = 2^n + 1$.
- **TH2 ($1 \le b \le 2$):** $N \le (2^n - 1)(a + b) - 2(2^n - 2) + c^n \le (2^n - 1)(a + b + c) - 2\cdot 2^n + 4 = 2^n + 1$.

Vậy $\max N = 2^n + 1$ khi $(a, b, c) = (2, 1, 0)$ và các hoán vị.

**Bài tập áp dụng:** Cho $a, b, c \in [0; 2], a + b + c = 3$. Tìm GTLN của $a^5 + b^5 + c^5$; $a^6 + b^6 + c^6$; $a^7 + b^7 + c^7$; $a^{2023} + b^{2023} + c^{2023}$.

**Bài toán 2.5 (Bài toán tổng quát 3).** *Cho $a, b, c \in [m; n]$ thỏa mãn $a + b + c = k$. Tìm GTLN của $P = a^2 + b^2 + c^2$.*

*Lời giải.* Từ $(a - m)(b - m)(c - m) + (n - a)(n - b)(n - c) \ge 0$, khai triển và chia hai vế cho $n - m > 0$:
$$ab + bc + ca - (n + m)k + n^2 + mn + m^2 \ge 0.$$
Suy ra:
$$P = k^2 - 2(ab + bc + ca) \le (n + m - k)^2 + m^2 + n^2.$$
Vậy $\max P = (n + m - k)^2 + m^2 + n^2$ khi $(a, b, c) = (m, n, k - m - n)$ và các hoán vị (trong điều kiện $k - m - n \in [m; n]$).

**Bài tập áp dụng:** Tìm GTLN của $a^2 + b^2 + c^2$ với:
a) $a, b, c \in [-1; 5], a + b + c = 7$;
b) $a, b, c \in [2; 5], a + b + c = 10$;
c) $a, b, c \in [-3; 2], a + b + c = -2$;
d) $a, b, c \in [-2; 7], a + b + c = 10$.

## III. Bài toán thứ ba

**Bài toán 3.1 (Bài toán gốc).** *Cho $a, b > 0$ thỏa mãn $a + b = 4$. Tìm GTLN của $Q_1 = a^2b^2(a^2 + b^2)$.*

*Lời giải.* Dùng $(x + y)^2 \ge 4xy$:
$$32Q_1 = 4ab\left[4\cdot(2ab)(a^2 + b^2)\right] \le (a + b)^2\left[(2ab) + (a^2 + b^2)\right]^2 = (a + b)^6 = 4^6 \Rightarrow Q_1 \le 128.$$
Vậy $\max Q_1 = 128$ khi $a = b = 2$.

**Bài toán 3.2 (Bài toán tổng quát 4).** *Cho $a, b > 0$ thỏa mãn $a + b = k > 0$. Tìm GTLN của $Q = a^nb^n(a^2 + b^2)^m$ với $m, n \in \mathbb{N}^*, n \ge m$.*

*Lời giải.* Ta có:
$$4^{n-m} \cdot 4^m \cdot 2^m Q = (4ab)^{n-m}\left[4\cdot(2ab)(a^2 + b^2)\right]^m \le \left[(a + b)^2\right]^{n-m}\left[\left((a + b)^2\right)^2\right]^m = (a + b)^{2n + 2m} = k^{2n + 2m}.$$
Do đó $Q \le \dfrac{k^{2m + 2n} }{2^{2n + m} }$. Vậy $\max Q = \dfrac{k^{2m + 2n} }{2^{2n + m} }$ khi $a = b = \dfrac{k}{2}$.

**Bài tập áp dụng:** Cho $a, b > 0$, tìm GTLN của:
a) $Q_1 = ab(a^2 + b^2)$ với $a + b = 2$;
b) $Q_2 = a^3b^3(a^2 + b^2)^2$ với $a + b = 4$;
c) $Q_3 = a^4b^4(a^2 + b^2)^3$ với $a + b = 6$;
d) $Q_4 = a^{2023}b^{2023}(a^2 + b^2)^4$ với $a + b = 2$.
