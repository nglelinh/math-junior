---
layout: thtt_article
title: "Giải các bài toán tổ hợp nhờ đếm số lần xuất hiện của mỗi phần tử trong tập hợp"
slug: "12-giai-cac-bai-toan-to-hop-nho-dem-so-lan-xuat-hien"
section: "Diễn đàn phương pháp giải toán"
author: "Đỗ Văn Đức (GV THPT chuyên Lương Văn Tụy, Ninh Bình)"
issue: 454
month: "04"
year: 2015
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/454/12-giai-cac-bai-toan-to-hop-nho-dem-so-lan-xuat-hien/
---

*Bài toán tổ hợp là bài toán khó thường xuyên xuất hiện trong các đề thi HSG Quốc gia, Quốc tế... Có rất nhiều phương pháp để giải quyết các loại toán dạng này như dùng công thức truy hồi, số phức, đa thức, công thức đếm số phần tử của hợp các tập hợp,... Qua bài viết này chúng tôi muốn giới thiệu tới các bạn đọc một phương pháp khá thú vị là đếm số lần xuất hiện của mỗi phần tử trong tập hợp thông qua một số thí dụ sau đây.*

**Thí dụ 1.** *(Đề thi HSG Ba Lan)* Cho tập hợp $M$ có $n$ phần tử, với hai tập con tùy ý $A, B$ của $M$. Tính số phần tử $A \cap B$. Chứng minh rằng tổng tất cả các số phần tử của mọi giao có thể gồm hai tập con của $M$ là $n \cdot 4^{n-1}$.

*Lời giải.* Với mỗi phần tử $a \in M$, có $2^n - 2^{n-1} = 2^{n-1}$ tập con $A$ của $M$ có chứa phần tử $a$. Suy ra có $(2^{n-1})^2 = 4^{n-1}$ cặp hai tập con của $M$ có chứa phần tử $a$ thuộc giao của hai tập hợp đó. Vậy mỗi phần tử $a \in M$ nó được đếm $4^{n-1}$ lần nên

$$\sum_{A, B \subset M} |A \cap B| = n \cdot 4^{n-1}.$$

Theo cách giải trên có thể giải bài toán tổng quát sau:

**Thí dụ 2.** Cho $M$ là tập hợp có $n$ phần tử, $E$ là tập hợp tất cả các bộ (có thứ tự) $(A_1; A_2; \dots; A_k)$ trong đó $A_i \subset M$, $k \ge 2$ là số tự nhiên đã cho. Chứng minh rằng:

$$\sum_{(A_1; A_2; \dots; A_k) \in E} \left|\bigcap_{i=1}^k A_i\right| = n \cdot 2^{(n-1)k}.$$

**Thí dụ 3.** *(Đề thi HSG Tiệp Khắc)* Hãy tìm số các cặp khác nhau của các cặp tập hợp con không giao nhau thuộc tập hợp $n$ phần tử.

*Lời giải.* Với mỗi số tự nhiên $t$ ($t = 1, 2, 3, \dots, n$) ta tìm số cặp $(A_i; A_j)$ mà $A_i \cap A_j = \varnothing$ và $|A_i| + |A_j| = t$. Gọi $A$ là tập hợp $n$ phần tử, mỗi cách chọn ra $t$ phần tử có $C_t^k$ cách chọn ra từ đây $k$ phần tử để làm tập $A_i$ và có $(t - k)$ phần tử còn lại làm tập $A_j$ nên số bộ $(A_i; A_j)$ là $\sum_{k=0}^t \dfrac{C_t^k}{2} = 2^{t-1}$, do có một cặp $(\varnothing; \varnothing)$ nên số cặp cần tìm là:

$$\sum_{t=1}^n C_n^t \cdot 2^{t-1} + 1 = \frac{1}{2}\left[\sum_{t=0}^n C_n^t \cdot 2^t - 1\right] + 1 = \frac{3^n + 1}{2}.$$

**Thí dụ 4.** *(Thi Olympic Toán Châu Á – Thái Bình Dương lần 10 – 1997)* Giả sử $F$ là tập hợp tất cả các bộ $(A_1; A_2; \dots; A_k)$ trong đó $A_i$ là một tập con của $\{1; 2; \dots; 1998\}$ ($i = 1, 2, \dots, k$ và $k \in \mathbb{N}$). Hãy tính:

$$S = \sum_{(A_1; A_2; \dots; A_k) \in F} |A_1 \cup A_2 \cup \dots \cup A_k|.$$

*Lời giải.* Đặt $n = 1998$, gọi $S_k(i)$ là số bộ $(A_1; A_2; \dots; A_k) \in F$ mà $i \in \bigcup_{j=1}^k A_j$ ($1 \le i \le n$). Do có $2^n$ tập con của tập $A = \{1; 2; \dots; n\}$ và có $2^{n-1}$ tập con của $A \setminus \{i\}$ nên $S_k(i) = 2^{nk} - 2^{(n-1)k} = 2^{(n-1)k}(2^k - 1) \Rightarrow S = n(2^k - 1) \cdot 2^{(n-1)k}$.

**Thí dụ 5.** Cho số tự nhiên $k, n$. Gọi $A = \{1; 2; \dots; n\}$, $A_i \subset A$ ($i = 1, 2, \dots, k$). Gọi $F$ là tập hợp các bộ có thứ tự $(A_1; A_2; \dots; A_k)$ và $E$ là tập hợp các bộ không kể thứ tự $(A_1; A_2; \dots; A_k)$. Hãy tính:  
1) $S_1 = \sum_{(A_1; A_2; \dots; A_k) \in F} |A_1 \cup A_2 \cup \dots \cup A_k|$.  
2) $S_2 = \sum_{(A_1; A_2; \dots; A_k) \in F} \sum_{m \in \bigcup_{i=1}^k A_i} m$.  
3) $S_3 = \sum_{(A_1; A_2; \dots; A_k) \in F} \sum_{i=1}^k \sum_{m \in A_i} m$.  
4) $S_4 = \sum_{(A_1; A_2; \dots; A_k) \in E} |A_1 \cup A_2 \cup \dots \cup A_k|$.  
5) $S_5 = \sum_{(A_1; A_2; \dots; A_k) \in E} \sum_{m \in \bigcup_{i=1}^k A_i} m$.  
6) $S_6 = \sum_{(A_1; A_2; \dots; A_k) \in E} \sum_{i=1}^k \sum_{m \in A_i} m$.

*Lời giải.*  
1) $S_1 = n(2^k - 1) \cdot 2^{(n-1)k}$ (theo thí dụ 4).  
2) $S_2 = \sum_{i=1}^n i S_k(i) = \sum_{i=1}^n i(2^k - 1) 2^{(n-1)k} = \dfrac{n(n + 1)}{2}(2^k - 1) 2^{(n-1)k}$.  
3) Để tính $S_3$ thì với mỗi $j \in \mathbb{N}$ ($1 \le j \le k$), ta tìm số bộ $(A_1; A_2; \dots; A_k) \in F$ mà mỗi $a \in A$, $a$ thuộc đúng $j$ tập con của bộ. Do có $2^{n-1}$ tập con của $A \setminus \{a\}$ nên có tất cả $2^{(n-1)k}$ bộ $(A_1; A_2; \dots; A_k) \in F$ mà $a \notin \bigcup_{i=1}^k A_i$. Mỗi bộ như vậy ta có $C_k^j$ cách chọn ra $j$ tập. Để mỗi tập ta đưa thêm vào phần tử $a$ nên có $2^{(n-1)k} \cdot C_k^j$ bộ thuộc $F$ có đúng $j$ tập chứa $a$. Suy ra:

$$S_3 = \sum_{a=1}^n \sum_{j=1}^k j a \left(2^{(n-1)k} \cdot C_k^j\right) = \sum_{a=1}^n a \cdot 2^{(n-1)k} \sum_{j=1}^k j C_k^j = \frac{n(n + 1)}{2} \cdot 2^{(n-1)k} \sum_{j=1}^k k C_{k-1}^{j-1} = \frac{n(n + 1)}{2} \cdot 2^{(n-1)k} \cdot k \cdot 2^{k-1} = n(n + 1)k \cdot 2^{nk - 2}.$$

Các ý còn lại coi như bài tập bạn đọc tự giải.

**Thí dụ 6.** *(Đề thi Olympic Tây Ban Nha)* Xét các tập hợp $A$ thỏa mãn: $A$ gồm $100$ số tự nhiên phân biệt sao cho $a, b, c$ là các phần tử của $A$ (có thể phân biệt hoặc không) thì tồn tại tam giác cạnh $a, b, c$ mà không có góc tù. Gọi $S(A)$ là tổng các chu vi của tam giác được xét khi xác định tập $A$. Tìm giá trị nhỏ nhất của $S(A)$.

*Lời giải.* Giả sử $A = \{a_1, a_2, \dots, a_{100}\}, 1 \le a_1 < a_2 < \dots < a_{100}$. Xét tam giác có $3$ cạnh là $a_1, a_1, a_{100}$ ta có:

$$\begin{cases} 2a_1 > a_{100} \\ a_1^2 + a_1^2 \ge a_{100}^2 \end{cases} \Rightarrow 2a_1^2 \ge a_{100}^2 \ge (a_1 + 99)^2 \Rightarrow a_1 \ge (1 + \sqrt{2}) \cdot 99.$$

Do $a_1$ nguyên nên $a_1 \ge 240$. Với mỗi $a_i \in A$ nó là cạnh của một tam giác đều có ba cạnh $a_i$, $99$ tam giác cân mà hai cạnh bên là $a_i$, $99$ tam giác cân mà $a_i$ là cạnh đáy, $C_{99}^2$ là tam giác thường mà $a_i$ là một cạnh. Vậy

$$S(A) = (3 + 2 \cdot 99 + 99 + C_{99}^2)\sum_{i=1}^{100} a_i \ge (3 + 297 + C_{99}^2)\sum_{i=1}^{100} (a_1 + i - 1) \ge (300 + C_{99}^2)\sum_{i=1}^{100} (240 + i - 1) = 149121450.$$

Có đẳng thức $\Leftrightarrow a_i = 239 + i$.

**Thí dụ 7.** *(Vô địch Moskva 1985)* Cho $1985$ tập hợp, mỗi tập hợp trong đó gồm $45$ phần tử, hợp của hai tập hợp bất kì là $89$ phần tử. Có bao nhiêu phần tử chứa trong $1985$ tập hợp đó.

Bài toán trên là trường hợp riêng của bài sau:

**Thí dụ 8.** Cho các số nguyên dương $k, n$ thỏa mãn: $n > k^2 - k + 1$, giả sử $n$ tập hợp $A_1; A_2; \dots; A_n$ thỏa mãn đồng thời hai điều kiện:  
a) $|A_i| = k$ ($1 \le i \le n$).  
b) $|A_i \cup A_j| = 2k - 1$ ($\forall i \neq j$).  
Xác định số phần tử của $\bigcup_{i=1}^n A_i$.

*Lời giải.* $|A_i \cup A_j| = |A_i| + |A_j| - |A_i \cap A_j| \Leftrightarrow |A_i \cap A_j| = 1$ ($\forall i \neq j$). Xét tập $A_1$ suy ra $|A_1 \cap A_j| = 1$ ($\forall j = 2, 3, \dots, n$). Gọi $x$ là phần tử bất kì của $A_1$. Khi đó: $\begin{cases} x \notin A_j \; (\forall j = 2, 3, \dots, n) \\ x \in B_j \; (1 \le j \le t \le n - 1) \end{cases}$ trong đó $B_j \in \{A_2, A_3, \dots, A_n\}$.
- a) Nếu $t = n - 1 \Rightarrow x \in \bigcap_{i=1}^n A_i \Rightarrow \left|\bigcup_{i=1}^n A_i\right| = n(k - 1) + 1$.
- b) Nếu $2 \le t \le n - 2 \Rightarrow \exists A_2$ sao cho $x \notin A_2$. Khi đó: $B_i \cap A_2 \neq B_j \cap A_2$ ($\forall i \neq j$) vì nếu $y \in B_i \cap A_2 = B_j \cap A_2$ ($\forall i \neq j$) $\Rightarrow y \in B_i \cap B_j$ và $y \neq x$, suy ra $x, y$ thuộc $B_i \cap B_j$ (mâu thuẫn). Vậy $A_2$ chứa $t$ phần tử phân biệt của $B_1, B_2, \dots, B_t$ và phần tử từ $A_1 \cap A_2$. Vậy $|A_2| \ge t + 1 \Leftrightarrow k \ge t + 1 \Leftrightarrow t \le k - 1$.
- c) Nếu $t = 1$, phần tử $x$ của $A_1$ là phần tử chung của $A_1$ và đúng một tập khác $A_1$.

Vậy mỗi phần tử của $A_1$ có chung với các tập $A_j$ ($j \neq 1$) nhiều nhất $k - 1$ tập với $k \ge 2$. Suy ra số tập hợp nhỏ hơn hoặc bằng $k(k - 1) + 1 < n$ (mâu thuẫn). Vậy $t = n - 1 \Rightarrow \left|\bigcup_{i=1}^n A_i\right| = n(k - 1) + 1$ $(*)$. Chú ý rằng với $k = 1$ kiểm tra trực tiếp ta thấy $(*)$ đúng.

**Thí dụ 9.** *(Đề thi của Áo – Ba Lan năm 1979)* Cho số tự nhiên $k, n$ thỏa mãn $k^2 \le n - 2$. Cho $n$ tập hợp, mỗi tập hợp có $k$ phần tử. Biết rằng hai tập hợp bất kì có đúng một phần tử chung. Chứng minh rằng tồn tại một phần tử chung cho $n$ tập hợp trên.

*Lời giải.* Theo giả thiết $k^2 + 2 \le n$. Do $k^2 + 2 > k^2 - k + 1$, suy ra $k^2 - k + 1 < n$ (thỏa mãn điều kiện thí dụ 8) nên theo chứng minh thí dụ 8 thì $n$ tập hợp này có đúng một phần tử chung.

*Chú ý:* Điều kiện $k^2 - k + 1 < n$ là tối ưu nhất vì $k = 2$ và $n = 3$ thì $k^2 - k + 1 = n$ bài toán trên không đúng. Chọn $A_1 = \{a; b\}, A_2 = \{c; b\}, A_3 = \{a; c\}$ thỏa mãn điều kiện đề bài. Khi đó $A_1 \cap A_2 \cap A_3 = \varnothing, |A_1 \cup A_2 \cup A_3| = 3 \neq n(k - 1) + 1$.

**Thí dụ 10.** *(Phần Lan 1982)* Tìm tổng $S$ tất cả các số tự nhiên mà trong cách viết thập phân của mỗi số đó các chữ số tạo thành dãy tăng hoặc giảm.

Để giải thí dụ này ta có sử dụng tính tổng $S = \sum_{k=1}^9 ka^k = \dfrac{a - a^{10}}{(1 - a)^2} - \dfrac{9a^{10}}{1 - a}$ ($a \neq 1$).

*Lời giải.* Ta tách bài toán ra hai bài toán sau:

- *Bài toán 1.* Tìm tổng $S_1$ tất cả các số tự nhiên mà trong cách viết thập phân của mỗi số đó các chữ số tạo thành dãy tăng.  
  Gọi $A$ là tập hợp tất cả các số của bài toán. Xét $a = \overline{a_p a_{p-1} \dots a_1} \in A$ ($a_p < a_{p-1} < \dots < a_1$). Với mỗi số $k, j$ đã định, $k, j \in \{1, 2, 3, \dots, 9\}$, ta tìm số các số $a \in A$ mà $a_j = k$. Do sau $k$ có $9 - k$ số lớn hơn $k$ và trước $k$ có $k - 1$ số tự nhiên khác $0$ bé hơn $k$ nên số các số $a$ là $S(k; j) = \sum_{i=0}^{k-1} C_{k-1}^i C_{9-k}^{j-1} = 2^{k-1} C_{9-k}^{j-1}$. Suy ra:
  $$S_1 = \sum_{k=1}^9 \sum_{j=1}^{10-k} S(k; j) k \cdot 10^{j-1} = \sum_{k=1}^9 \sum_{j=1}^{10-k} 2^{k-1} C_{9-k}^{j-1} k \cdot 10^{j-1} = \sum_{k=1}^9 k 2^{k-1} 11^{9-k} = \frac{11^9}{2}\sum_{k=1}^9 k\left(\frac{2}{11}\right)^k = \frac{11^{10} - 46 \cdot 2^{10}}{81}.$$
- *Bài toán 2.* Tìm tổng $S_2$ tất cả các số tự nhiên mà trong cách viết thập phân của mỗi số đó các chữ số tạo thành dãy giảm.  
  Gọi $B$ là tập hợp tất cả các số của bài toán. Xét $b = \overline{b_p b_{p-1} \dots b_1} \in B$ ($b_p > b_{p-1} > \dots > b_1$). Với mỗi số $k, j$ đã định, $k, j \in \{1, 2, 3, \dots, 9\}$, số các số $b \in B$ mà $b_j = k$ là $S(k; j) = \sum_{i=0}^{9-k} C_{9-k}^i C_k^{j-1} = 2^{9-k} C_k^{j-1}$. Suy ra:
  $$S_2 = \sum_{k=1}^9 \sum_{j=1}^{k+1} 2^{9-k} C_k^{j-1} k \cdot 10^{j-1} = \sum_{k=1}^9 k \cdot 2^{9-k} 11^k = 2^9 \sum_{k=1}^9 k\left(\frac{11}{2}\right)^k = \frac{79 \cdot 11^{10} + 11 \cdot 2^{10}}{81}.$$

Từ bài toán 1 và bài toán 2 ta có: $S = S_1 + S_2 - 45 = \dfrac{80 \cdot 11^{10} - 35 \cdot 2^{10}}{81} - 45$.

**Thí dụ 11.** Cho các số tự nhiên $q, n, k$. Xét bộ các số nguyên $c = (\alpha_1, \alpha_2, \dots, \alpha_k)$ sao cho $q + 1 \le \alpha_i \le q + n$. Gọi $m(c) = \min\{\alpha_1, \alpha_2, \dots, \alpha_k\}$, $M(c) = \max\{\alpha_1, \alpha_2, \dots, \alpha_k\}$, $T(c) = \dfrac{\alpha_1 + \alpha_2 + \dots + \alpha_k}{k}$. Tìm:  
a) $S_1$ bằng tổng tất cả các $m(c)$ lấy theo mọi bộ $c$.  
b) $S_2$ bằng tổng tất cả các $M(c)$ lấy theo mọi bộ $c$.  
c) $S_3$ bằng tổng tất cả các $T(c)$ lấy theo mọi bộ $c$.

*Lời giải.*  
a) Với mỗi số tự nhiên $j$ ($1 \le j \le n$). Số bộ $c$ mà $\alpha_i$ nhận giá trị từ $q + j$ đến $q + n$ là $(n + 1 - j)^k$ trong đó số bộ $c$ mà $\alpha_i$ nhận giá trị từ $q + j + 1$ đến $q + n$ là $(n - j)^k$. Vậy số bộ $c$ có $m(c) = q + j$ là $(n + 1 - j)^k - (n - j)^k$. Suy ra:
$$S_1 = \sum_{j=1}^n (q + j)[(n + 1 - j)^k - (n - j)^k] = q \cdot n^k + \sum_{i=1}^n i^k.$$
b) Tương tự số bộ $c$ có $M(c) = q + j$ là $j^k - (j - 1)^k$. Suy ra:
$$S_2 = \sum_{j=1}^n (q + j)[j^k - (j - 1)^k] = (q + n) \cdot n^k - \sum_{i=1}^n i^k.$$
c) *Cách 1.* Với mỗi số $\alpha \in \{q + 1; q + 2; \dots; q + n\}$ và $\alpha$ có mặt đúng $t$ lần trong bộ $c = (\alpha_1, \alpha_2, \dots, \alpha_k)$ ($1 \le t \le k$). Số lần $\alpha$ xuất hiện trong tổng $S_3$ là $A = \sum_{t=1}^k C_k^t (n - 1)^{k-t} t = (n - 1)^k \sum_{t=1}^k t \left(\dfrac{1}{n - 1}\right)^t C_k^t$. Suy ra
$$S_3 = A \sum_{\alpha = q + 1}^{q + n} \left(\frac{\alpha}{k}\right) = \frac{n(2q + n + 1)A}{2k} = \frac{n \cdot k \cdot (2q + 1 + n)(n - 1)^k}{2k(n - 1)}\left(\frac{1}{n - 1} + 1\right)^{k - 1} = \frac{n^k(n + 2q + 1)}{2}.$$
*Cách 2.* Do có $n^k$ bộ $c$, mỗi bộ $k$ phần tử mà mỗi phần tử $\alpha \in \{q + 1; q + 2; \dots; q + n\}$ có vai trò như nhau nên mỗi số $\alpha$ này được tính trong tổng $S_3$ là $\dfrac{kn^k}{n}$ lần. Do đó $S_3 = \dfrac{kn^k}{n \cdot k}\sum_{\alpha = q + 1}^{q + n} \alpha = \dfrac{n^k(n + 2q + 1)}{2}$.

**Thí dụ 12.** *(Đề thi Bungari 1982)* Chứng minh rằng với các số tùy ý $a_1, a_2, \dots, a_n \in [0; 2]$ ($n \ge 2$) ta có bất đẳng thức

$$\sum_{i=1}^n \sum_{j=1}^n |a_i - a_j| \le n^2 \tag{1}$$

Hãy xác định với giá trị nào của $a_1, a_2, \dots, a_n$ thì xảy ra đẳng thức?

*Lời giải.* Không giảm tổng quát, ta giả sử $0 \le a_1 \le a_2 \le \dots \le a_n \le 2$. Khi đó:

$$\sum_{i=1}^n \sum_{j=1}^n |a_i - a_j| = 2\sum_{1 \le i \le j \le n} |a_i - a_j| = 2\sum_{i=1}^n (2i - n - 1)a_i.$$

Do mỗi số $a_i$ có trong $|a_i - a_j| = a_i - a_j$ ($j = 1, 2, \dots, i - 1$) là $i - 1$ số $a_i$; có trong $|a_i - a_j| = a_j - a_i$ ($j = i + 1, \dots, n$) là $n - i$ số $(-a_i)$. Suy ra hệ số của $a_i$ là $(i - 1) - (n - i) = 2i - n - 1$. Với $2i - n - 1 \le 0 \Leftrightarrow i \le \dfrac{n + 1}{2}$; $2i - n - 1 \ge 0 \Leftrightarrow i \ge \dfrac{n + 1}{2}$. Vậy:

$$\sum_{i=1}^n \sum_{j=1}^n |a_i - a_j| = 2\sum_{i=1}^{\left[\frac{n+1}{2}\right]} (2i - n - 1)a_i + 2\sum_{i = 1 + \left[\frac{n+1}{2}\right]}^n (2i - n - 1)a_i \le 0 + 2\sum_{i = 1 + \left[\frac{n+1}{2}\right]}^n (2i - n - 1) \cdot 2.$$

- Nếu $n$ chẵn thì $2\sum_{i = 1 + \left[\frac{n+1}{2}\right]}^n (2i - n - 1) \cdot 2 = n^2$.
- Nếu $n$ lẻ thì $2\sum_{i = 1 + \left[\frac{n+1}{2}\right]}^n (2i - n - 1) \cdot 2 = n^2 - 1$.

Do đó: $\sum_{i=1}^n \sum_{j=1}^n |a_i - a_j| \le n^2$. Đẳng thức xảy ra khi $n$ chẵn và $\dfrac{n}{2}$ số bằng $2$, $\dfrac{n}{2}$ số bằng $0$.

## Bài tập

1. Xét bất phương trình $a^3|x| \le \sqrt{3}(a^2 - y^2)$ (1). Ta xét tất cả các giá trị của $a$ để (1) có hữu hạn các cặp $(x, y)$ với $x, y \in \mathbb{Z}$ thỏa mãn (1). Với mỗi $a$ như thế gọi $N(a)$ là số các cặp khác nhau như vậy với mỗi $k \in \mathbb{N}$. Hãy tìm tất cả các giá trị $a$ để $N(a) = k$.
2. Tìm số các cặp khác nhau gồm ba tập con đôi một rời nhau của tập $n$ phần tử.
3. Gọi $E$ là tập các cặp $(A; B)$ trong đó $A, B$ rời nhau là các tập con của tập $n$ phần tử. Tìm $S = \sum_{(A, B) \in E} |A \cup B|$.
4. Chứng minh với $2n$ số tùy ý $x_{1i} \in [1; 2], x_{2i} \in [3; 4]$ thì $\sum_{p=1}^2 \sum_{k=1}^2 \sum_{j=1}^n \sum_{l=1}^n |x_{kj} - x_{pl}| \le 6n^2$. Đẳng thức xảy ra khi nào?
5. Cho tập $X = \{1, 2, 3, \dots, n\}$. Xét họ $H$ tất cả các tập hợp con $A$ của $X$ có tính chất mọi phần tử của $A$ đều chia hết cho phần tử nhỏ nhất của $A$. Hỏi có bao nhiêu tập hợp con $A$ như vậy?
6. Cho $A = \{a = \overline{a_1 a_2 a_3 a_4} \mid 1 \le a_1 < a_2, a_2 > a_3 > a_4 \ge 0\}$. Hãy tìm: a) $S_i = \sum_{a \in A} a_i$ ($i = 1, 2, 3, 4$). b) $S = \sum_{a \in A} a$.
