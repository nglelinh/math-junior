---
layout: thtt_article
title: "Nguyên lý bù trừ và một vài ứng dụng"
slug: 11-nguyen-ly-bu-tru-va-mot-vai-ung-dung
section: "Phương pháp giải toán"
author: "Phạm Thị Thu Hiền (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 482
month: "08"
year: 2017
magazine_pages: "35–41"
pages: [37, 38, 39, 40, 41, 42, 43]
lang: vi
permalink: /thtt/482/11-nguyen-ly-bu-tru-va-mot-vai-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán — THTT Số 482">
  <figcaption>Mục Phương pháp giải toán — Số 482 (08/2017)</figcaption>
</figure>

Bài toán đếm trong Tổ hợp luôn có sức hấp dẫn đặc biệt và nhiều ứng dụng thực tiễn. Trong chuyên đề này, ta hệ thống lại **Nguyên lý bù trừ** (Inclusion–Exclusion Principle) cùng các dạng ứng dụng điển hình từ cơ bản đến nâng cao.

## I. Một số nguyên lý cơ bản cho các bài toán đếm

Với mỗi tập hợp hữu hạn $A$, ký hiệu $|A|$ là số phần tử của $A$.

1. **Nguyên lý cộng:** Nếu $A_1, A_2, \dots, A_m$ là các tập hữu hạn đôi một rời nhau thì:
$$|A_1 \cup A_2 \cup \dots \cup A_m| = \sum_{i=1}^m |A_i|.$$

2. **Nguyên lý nhân:** Nếu $A_1, A_2, \dots, A_m$ là các tập hữu hạn thì:
$$|A_1 \times A_2 \times \dots \times A_m| = |A_1|\cdot |A_2| \cdots |A_m|.$$

3. **Nguyên lý trừ:** Nếu $Y \subset X$ với $X$ hữu hạn thì $|X \setminus Y| = |X| - |Y|$.

4. **Nguyên lý bù trừ:**

### Công thức tính lực lượng của hợp các tập hợp
- Với hai tập $A, B$: $|A \cup B| = |A| + |B| - |A \cap B|$.
- Với ba tập $A, B, C$:
$$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |B \cap C| - |C \cap A| + |A \cap B \cap C|.$$
- Tổng quát, với các tập hữu hạn $A_1, A_2, \dots, A_m$, đặt:
$$N_1 = \sum_{i=1}^m |A_i|, \quad N_2 = \sum_{1 \le i < j \le m} |A_i \cap A_j|, \quad \dots, \quad N_k = \sum_{1 \le i_1 < i_2 < \dots < i_k \le m} |A_{i_1} \cap A_{i_2} \cap \dots \cap A_{i_k}|, \quad N_m = |A_1 \cap \dots \cap A_m|.$$
Khi đó:
$$|A_1 \cup A_2 \cup \dots \cup A_m| = \sum_{i=1}^m (-1)^{i-1} N_i. \qquad (1)$$

**Chứng minh.** Xét một phần tử bất kỳ $a \in \bigcup_{i=1}^m A_i$. Giả sử $a$ thuộc đúng $k$ tập trong số $m$ tập đã cho ($1 \le k \le m$). Ở vế trái của $(1)$, $a$ được đếm đúng $1$ lần. Ở vế phải, $a$ xuất hiện $C_k^1$ lần trong $N_1$, $C_k^2$ lần trong $N_2$, ..., $C_k^k$ lần trong $N_k$. Do đó số lần $a$ được đếm ở vế phải là:
$$C_k^1 - C_k^2 + C_k^3 - \dots + (-1)^{k-1} C_k^k = C_k^0 - \sum_{j=0}^k (-1)^j C_k^j = 1 - (1 - 1)^k = 1.$$
Còn với $a \notin \bigcup_{i=1}^m A_i$, cả hai vế đều đếm $a$ bằng $0$ lần. Vậy $(1)$ được chứng minh.

### Nguyên lý bù trừ (Công thức Sieve)
Giả sử $A_1, A_2, \dots, A_m$ là các tập con của tập hữu hạn $X$, ký hiệu $\overline{A_i} = X \setminus A_i$. Theo công thức De Morgan và nguyên lý trừ, ta có:
$$\left|\overline{A_1} \cap \overline{A_2} \cap \dots \cap \overline{A_m}\right| = \left|\overline{A_1 \cup A_2 \cup \dots \cup A_m}\right| = |X| - |A_1 \cup \dots \cup A_m| = |X| + \sum_{k=1}^m (-1)^k N_k.$$

## II. Ứng dụng nguyên lý bù trừ giải một số bài toán THPT

### 1. Bài toán mở rộng giản đồ Ven

**Thí dụ 1.1.** Một số điện thoại $d_1d_2d_3d_4d_5d_6d_7$ ($d_i \in \{0, 1, \dots, 9\}$) được gọi là dễ nhớ nếu dãy $d_1d_2d_3$ giống $d_4d_5d_6$ hoặc giống $d_5d_6d_7$. Tính số các số điện thoại dễ nhớ.

*Lời giải.* Gọi $A$ là tập các số có $d_1d_2d_3 = d_4d_5d_6$ và $B$ là tập các số có $d_1d_2d_3 = d_5d_6d_7$. Khi đó $A \cap B$ gồm các số có $d_1 = d_2 = \dots = d_7$. Ta có:
$$|A \cup B| = |A| + |B| - |A \cap B| = 10^3 \cdot 1 \cdot 10 + 10^3 \cdot 10 \cdot 1 - 10 = 19\,990.$$

**Thí dụ 1.2.** Trong một kỳ thi HSG Toán có 100 học sinh tham dự gồm 3 bài: Hình học, Đại số, Tổ hợp. Có 80 em giải được Hình học, 70 em giải được Đại số, 50 em giải được Tổ hợp; 60 em giải được cả Hình học và Đại số, 50 em giải được cả Hình học và Tổ hợp, 40 em giải được cả Đại số và Tổ hợp; và 30 em giải được cả 3 bài. Hỏi có bao nhiêu em giải được ít nhất một bài?

*Lời giải.* Gọi $A_1, A_2, A_3$ lần lượt là tập các học sinh giải được bài Hình học, Đại số, Tổ hợp. Số học sinh giải được ít nhất một bài là:
$$|A_1 \cup A_2 \cup A_3| = 80 + 70 + 50 - 60 - 50 - 40 + 30 = 80.$$

### 2. Đếm số phần tử không thỏa mãn tính chất $\alpha_k$ nào

**Thí dụ 2.1.** Cho số nguyên dương $n$. Tính số các số nguyên dương không lớn hơn $n(n+1)(n+2)$ mà không chia hết cho cả ba số $n, n+1, n+2$.

*Lời giải.* Đặt $X = \{1, 2, \dots, n(n+1)(n+2)\}$ và $A_1, A_2, A_3$ lần lượt là tập các phần tử của $X$ chia hết cho $n, n+1, n+2$. Cần tính $|A| = |X \setminus (A_1 \cup A_2 \cup A_3)|$.
Ta có $|A_1| = (n+1)(n+2)$, $|A_2| = n(n+2)$, $|A_3| = n(n+1)$, $|A_1 \cap A_2| = n+2$, $|A_2 \cap A_3| = n$.
- Nếu $n$ lẻ: $(n, n+2) = 1 \Rightarrow |A_3 \cap A_1| = n+1$ và $|A_1 \cap A_2 \cap A_3| = 1$. Do đó $|A_1 \cup A_2 \cup A_3| = 3n(n+1)$, suy ra $|A| = n^3 - n$.
- Nếu $n$ chẵn: $(n, n+2) = 2 \Rightarrow |A_3 \cap A_1| = 2(n+1)$ và $|A_1 \cap A_2 \cap A_3| = 2$. Do đó $|A_1 \cup A_2 \cup A_3| = n(3n+2)$, suy ra $|A| = n^3$.

**Thí dụ 2.2.** Cho số $1122334567$. Hỏi có bao nhiêu cách sắp xếp các chữ số của số này sao cho không có hai chữ số giống nhau nào đứng cạnh nhau?

*Lời giải.* Tổng số hoán vị lặp là $\dfrac{10!}{2!2!2!}$. Gọi $X_1, X_2, X_3$ lần lượt là tập các cách xếp có hai chữ số $1$, hai chữ số $2$, hai chữ số $3$ đứng cạnh nhau. Ta có:
$$|X_1| = |X_2| = |X_3| = \frac{9!}{2!2!}, \quad |X_1 \cap X_2| = |X_2 \cap X_3| = |X_3 \cap X_1| = \frac{8!}{2!}, \quad |X_1 \cap X_2 \cap X_3| = 7!.$$
Theo nguyên lý bù trừ, số cách xếp thỏa mãn là:
$$\frac{10!}{2!2!2!} - 3 \cdot \frac{9!}{2!2!} + 3 \cdot \frac{8!}{2!} - 7! = 236\,880.$$

**Thí dụ 2.3 (China Mathematical Competition 1994).** Giả sử tất cả các số nguyên dương nguyên tố cùng nhau với $105$ được xếp thành dãy tăng $a_1, a_2, a_3, \dots$. Tính $a_{1000}$.

*Lời giải.* Đặt $a_{1000} = n$, $S = \{1, 2, \dots, n\}$ và $A_i = \{k \in S \mid k \;\vdots\; i\}$ ($i \in \{3, 5, 7\}$). Vì $105 = 3 \cdot 5 \cdot 7$:
$$1000 = |\overline{A_3} \cap \overline{A_5} \cap \overline{A_7}| = n - \left[\frac{n}{3}\right] - \left[\frac{n}{5}\right] - \left[\frac{n}{7}\right] + \left[\frac{n}{15}\right] + \left[\frac{n}{35}\right] + \left[\frac{n}{21}\right] - \left[\frac{n}{105}\right]. \quad (*)$$
Áp dụng bất đẳng thức $\alpha - 1 < [\alpha] \le \alpha$, ta thu được $2178\dfrac{3}{4} < n < 2194\dfrac{1}{16}$. Vì $(n, 105) = 1$, thử các ứng viên $2179, 2182, 2183, 2186, 2188, 2189, 2192, 2194$ vào $(*)$ được $n = 2186$. Vậy $a_{1000} = 2186$.

**Thí dụ 2.4.** Dãy số $\{a_n\}$ thu được từ $\{1, 2, 3, \dots\}$ bằng cách xóa đi các số là bội của $3$ hoặc $4$, nhưng không là bội của $5$. Tính $a_{2009}$.

*Lời giải.* Đặt $a_{2009} = n$, $S = \{1, 2, \dots, n\}$ và $A_i = \{k \in S \mid k \;\vdots\; i\}$ ($i = 3, 4, 5$). Tập các số không bị xóa là $(\overline{A_3} \cap \overline{A_4} \cap \overline{A_5}) \cup A_5$, nên:
$$2009 = n - \left[\frac{n}{3}\right] - \left[\frac{n}{4}\right] + \left[\frac{n}{12}\right] + \left[\frac{n}{15}\right] + \left[\frac{n}{20}\right] - \left[\frac{n}{60}\right]. \quad (*)$$
Dùng $\alpha - 1 < [\alpha] \le \alpha$ suy ra $\dfrac{3}{5}n - 3 < 2009 < \dfrac{3}{5}n + 3$, tức $3343\dfrac{1}{3} < n < 3353\dfrac{1}{3}$. Xét các số thuộc dãy $\{a_n\}$ trong khoảng này ($3345, 3346, 3347, 3349, 3350, 3353$) và thay trực tiếp vào $(*)$ tìm được $n = 3347$. Vậy $a_{2009} = 3347$.

### 3. Đếm số bộ nghiệm nguyên của phương trình nghiệm nguyên

- **Bài toán 3.1 (Bài toán chia kẹo):** Số nghiệm nguyên không âm của $x_1 + x_2 + \dots + x_n = m$ ($m, n \in \mathbb{N}^*$) là $C_{m+n-1}^{n-1}$.
- **Bài toán 3.2:** Số nghiệm tự nhiên của $x_1 + \dots + x_n = m$ thỏa $x_i \ge a_i$ (đặt $S = \sum_{i=1}^n a_i$) là $0$ nếu $m < S$, $1$ nếu $m = S$, và $C_{m-S+n-1}^{n-1}$ nếu $m > S$.
- **Bài toán 3.3:** Số nghiệm nguyên không âm của $x_1 + \dots + x_n \le m$ (thêm ẩn phụ $x_{n+1} = m - \sum_{i=1}^n x_i \ge 0$) là $C_{m+n}^n$.

**Thí dụ 3.1.** Tìm số nghiệm nguyên của $x_1 + x_2 + x_3 + x_4 = 30$ với $5 \le x_i \le 10$ ($i = 1, 2, 3, 4$).

*Lời giải.* Đặt $y_i = x_i - 5 \in [0, 5]$, phương trình trở thành $y_1 + y_2 + y_3 + y_4 = 10$ $(*)$. Tổng số nghiệm không âm là $|X| = C_{13}^3$. Gọi $A, B, C, D$ là tập nghiệm thỏa $y_1 \ge 6, y_2 \ge 6, y_3 \ge 6, y_4 \ge 6$ tương ứng. Ta có $|A| = |B| = |C| = |D| = C_7^3$ và mọi giao từ hai tập trở lên đều rỗng (vì tổng tối đa chỉ bằng $10 < 12$). Theo nguyên lý bù trừ:
$$C_{13}^3 - 4C_7^3 = 286 - 4 \cdot 35 = 146.$$

**Thí dụ 3.2.** Cho số nguyên dương $n$ chia hết cho $6$. Gọi $a_n$ là số các bộ $(x, y, z)$ gồm ba số nguyên không âm đôi một khác nhau có tổng không vượt quá $n$. Tìm $a_n$ theo $n$.

*Lời giải.* Đặt $A = \{(x, y, z) \in \mathbb{Z}^3 \mid x, y, z \ge 0,\; x + y + z \le n\}$, ta có $|A| = C_{n+3}^3 = \dfrac{(n+1)(n+2)(n+3)}{6}$. Gọi $A_1, A_2, A_3$ lần lượt là tập con ứng với $x = y$, $y = z$, $z = x$.
- Nếu $(x, y, z) \in A_1$ thì $2x = 2k$ ($0 \le k \le n/2$), ứng với mỗi $k$ có $n - 2k + 1$ cách chọn $z$. Vậy $|A_1| = |A_2| = |A_3| = \sum_{k=0}^{n/2}(n - 2k + 1) = \dfrac{(n+2)^2}{4}$.
- Giao từ hai tập trở lên ứng với $x = y = z \le n/3$, nên $|A_1 \cap A_2| = |A_2 \cap A_3| = |A_3 \cap A_1| = |A_1 \cap A_2 \cap A_3| = \dfrac{n}{3} + 1$.
Theo nguyên lý bù trừ:
$$a_n = \frac{(n+1)(n+2)(n+3)}{6} - 3\frac{(n+2)^2}{4} + 3\left(\frac{n}{3} + 1\right) - \left(\frac{n}{3} + 1\right) = \frac{n(2n^2 + 3n - 6)}{12}.$$

### 4. Bài toán Bernoulli–Euler và bài toán Lucas

**Bài toán 4.1 (Bernoulli–Euler).** Có $n$ lá thư và $n$ phong bì ghi sẵn địa chỉ, bỏ ngẫu nhiên các lá thư vào phong bì.
a) Xác suất không lá thư nào đúng địa chỉ là bao nhiêu?
b) Xác suất có đúng $r$ lá thư đúng địa chỉ ($r \le n$) là bao nhiêu?

*Lời giải.*
a) Gọi $A_i$ là tập các cách bỏ mà lá thư thứ $i$ đúng địa chỉ. Ta có $|A_{i_1} \cap \dots \cap A_{i_k}| = (n-k)!$. Số cách bỏ không lá nào đúng địa chỉ (số mất trật tự $D_n$) là:
$$D_n = n! - C_n^1(n-1)! + C_n^2(n-2)! - \dots + (-1)^n C_n^n 0! = n!\sum_{k=0}^n \frac{(-1)^k}{k!}.$$
Xác suất tương ứng là $\sum_{k=0}^n \dfrac{(-1)^k}{k!}$.

b) Chọn $r$ lá thư đúng địa chỉ có $C_n^r$ cách, $n - r$ lá còn lại sai hết có $D_{n-r}$ cách. Số cách là $C_n^r D_{n-r} = \dfrac{n!}{r!}\sum_{k=0}^{n-r}\dfrac{(-1)^k}{k!}$, nên xác suất là $\dfrac{1}{r!}\sum_{k=0}^{n-r}\dfrac{(-1)^k}{k!}$.

**Thí dụ 4.2.** Có bao nhiêu cách xếp $n$ cặp vợ chồng thành một hàng ngang sao cho không có anh nào ngồi cạnh vợ mình?

*Lời giải.* Tổng số cách xếp là $(2n)!$. Gọi $A_i$ là tập cách xếp mà cặp vợ chồng thứ $i$ ngồi kề nhau. Khi $k$ cặp ngồi kề nhau, ta có $2^k(2n - k)!$ cách xếp. Theo nguyên lý bù trừ:
$$\left|\bigcap_{i=1}^n \overline{A_i}\right| = (2n)! + \sum_{k=1}^n (-1)^k C_n^k \cdot 2^k (2n - k)!.$$

**Thí dụ 4.3.** Cho $A = \{a_1, a_2, \dots, a_n\}$ ($n \ge 2$). Có bao nhiêu cách xếp các phần tử của $A$ sao cho $a_{i+1}$ không nằm ngay sau $a_i$ với mọi $i \in \{1, 2, \dots, n-1\}$?

*Lời giải.* Gọi $A_i$ là tập cách xếp mà $a_{i+1}$ nằm ngay sau $a_i$. Với $r$ chỉ số phân biệt $i_1 < \dots < i_r$ trong $\{1, \dots, n-1\}$, các phần tử liên tiếp ghép thành khối sao cho tổng số khối và phần tử lẻ luôn là $n - r$, nên $|A_{i_1} \cap \dots \cap A_{i_r}| = (n-r)!$. Do đó:
$$M_n = n! - \sum_{r=1}^{n-1} (-1)^{r-1} C_{n-1}^r (n - r)! = \sum_{r=0}^{n-1} (-1)^r C_{n-1}^r (n - r)! = (n-1)!\sum_{r=0}^{n-1}(-1)^r\frac{n-r}{r!}.$$

**Bài toán 4.4 (Bài toán Lucas — Problème des ménages).** Xung quanh bàn tròn có $2n$ ghế (đánh số cố định). Có bao nhiêu cách xếp $n$ cặp vợ chồng sao cho nam nữ ngồi xen kẽ và không cặp vợ chồng nào ngồi cạnh nhau?

*Lời giải.* Xếp chỗ cho $n$ bà trước (chọn dãy ghế lẻ hoặc chẵn rồi hoán vị) có $2 \cdot n!$ cách. Đánh số các bà theo vòng tròn từ $1$ đến $n$, ghế $i$ nằm giữa bà $i$ và bà $i+1$ (quy ước $n+1 \equiv 1$). Cần đếm số song ánh $F: \{1, \dots, n\} \to \{1, \dots, n\}$ sao cho $F(i) \neq i$ và $F(i) \neq i+1$ với mọi $i$.
Đặt $2n$ tính chất $P_1, Q_1, P_2, Q_2, \dots, P_n, Q_n$ trên vòng tròn ($P_i: F(i) = i$, $Q_i: F(i) = i+1$). Hai tính chất kề nhau trên vòng tròn không thể đồng thời xảy ra.
- Bổ đề 1 (đường thẳng): Số cách chọn $k$ phần tử không kề nhau từ $m$ phần tử trên đường thẳng là $C_{m-k+1}^k$.
- Bổ đề 2 (vòng tròn): Số cách chọn $k$ phần tử không kề nhau từ $m$ phần tử trên vòng tròn là $C_{m-k-1}^{k-1} + C_{m-k}^k = \dfrac{m}{m-k} C_{m-k}^k$.
Áp dụng với $m = 2n$, ta có $N_k = \dfrac{2n}{2n-k} C_{2n-k}^k (n-k)!$. Vậy số cách xếp là:
$$M_n = 2 \cdot n! \sum_{k=0}^n (-1)^k (n-k)! \frac{2n}{2n-k} C_{2n-k}^k.$$

**Thí dụ 4.5.** Vua Arthur mời $n$ cặp hiệp sĩ là đối thủ của nhau đến dự tiệc quanh bàn tròn $2n$ ghế (đánh số cố định). Hỏi có bao nhiêu cách xếp sao cho không có hai hiệp sĩ là đối thủ nào ngồi cạnh nhau?

*Lời giải.* Gọi $A_i$ là tập cách xếp mà cặp đối thủ thứ $i$ ngồi cạnh nhau. Với $r \ge 1$ cặp ngồi cạnh nhau, chọn 2 ghế liền kề cho cặp đầu tiên có $2n$ cách, xếp $r - 1$ cặp còn lại cùng $2n - 2r$ hiệp sĩ lẻ như $2n - r - 1$ đối tượng trên đường thẳng có $(2n - r - 1)!$? Chính xác theo bản in: có $(2n - 2r - 1 + r)$... kiểm tra lại: còn $r-1$ cặp và $2n-2r$ người lẻ, tổng cộng $(r-1) + (2n-2r) = 2n - r - 1$ đối tượng, nhưng ở trang 41 bản in ghi $|A_{i_1} \cap \dots \cap A_{i_r}| = 2^r \cdot 2n (2n - r - 1)!$ (cụ thể trong bản in có ghi công thức kết quả sau khi rút gọn cho $r$ cặp là $2^{r+1} n (2n - r - 1)!$ — ở bản in có lỗi đánh máy nhẹ viết `2n - 2r - 1` ở hai dòng trước khi ghi chú chia cho $2n$ được $(2n - r - 1)!$). Cụ thể:
$$M_n = (2n)! - \sum_{r=1}^n (-1)^{r-1} C_n^r 2^{r+1} n (2n - r - 1)! = \sum_{r=0}^n (-1)^r C_n^r 2^r \cdot \frac{2n}{2n - r}?$$
*Chú ý:* Nếu coi các cách xếp thu được từ nhau bằng phép quay là như nhau thì chia cho $2n$, số cách xếp là:
$$\frac{M_n}{2n} = \sum_{r=0}^n (-1)^r C_n^r 2^r (2n - r - 1)!.$$

## III. Bài tập đề nghị

1. Trong tập $\{1, 2, \dots, 2016\}$ có bao nhiêu số không chia hết cho $2, 3, 5, 7$?
2. Tìm số nghiệm nguyên không âm của phương trình $x_1 + x_2 + x_3 + x_4 = 17$ với $3 \le x_i \le 5$ ($i = 1, 2, 3, 4$).
3. Có bao nhiêu cách hoán vị các chữ cái M, A, T, H, I, S, F, U, N sao cho các từ `MATH`, `IS` và `FUN` không xuất hiện (chẳng hạn `INUMATHSF` không được tính)?
4. Một cửa hàng có $n$ loại hàng hóa khác nhau. Một người muốn mua $k$ sản phẩm ($k \ge n$) sao cho mỗi loại có ít nhất một sản phẩm. Hỏi có bao nhiêu sự lựa chọn?
5. Có bao nhiêu cách xếp $n$ cặp vợ chồng ngồi vào một bàn dài gồm hai dãy ghế song song sao cho tất cả các ông ngồi về một phía và không ai ngồi đối diện với vợ mình?
6. Giả sử $1 \le r < n$, có bao nhiêu cách xếp các phần tử của tập $A = \{a_1, a_2, \dots, a_n\}$ sao cho với mỗi $i = 1, 2, \dots, r$, phần tử $a_{i+1}$ không nằm ngay sau $a_i$?
