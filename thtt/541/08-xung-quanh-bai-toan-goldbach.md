---
layout: thtt_article
title: "Xung quanh bài toán Goldbach"
slug: "08-xung-quanh-bai-toan-goldbach"
section: "Lịch sử toán học"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 541
month: 7
year: 2022
magazine_pages: "37–42"
pages: "37–42"
lang: vi
permalink: /thtt/541/08-xung-quanh-bai-toan-goldbach/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Ngày 7 tháng 6 năm 1742 nhà toán học Phổ (nay thuộc nước Đức) *Goldbach (Christian Goldbach 1690–1764)* viết thư cho nhà toán học Thụy Sỹ *Euler (Leonhard Euler 1707–1783)*, trong đó nêu giả thuyết rằng:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/photos/portrait-goldbach.webp' | relative_url }}" alt="Chân dung nhà toán học Christian Goldbach (1690–1764)">
  <figcaption>Christian Goldbach (1690–1764)</figcaption>
</figure>

> *Mỗi số lẻ (lớn hơn $5$) biểu diễn được thành tổng của ba số nguyên tố* (giả thuyết Goldbach yếu, *the weak Goldbach Conjecture*, *the ternary Goldbach Conjecture*, viết tắt là GC-3).

Trong thư trả lời ngày 30 tháng 6 năm 1742, nhà toán học *L. Euler* cho rằng:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/photos/portrait-euler.webp' | relative_url }}" alt="Chân dung nhà toán học Leonhard Euler (1707–1783)">
  <figcaption>Leonhard Euler (1707–1783)</figcaption>
</figure>

> *Mỗi số chẵn (lớn hơn $2$) biểu diễn được thành tổng của hai số nguyên tố* (giả thuyết Euler hay giả thuyết Goldbach mạnh, *the strong Goldbach Conjecture*, *the binary Goldbach Conjecture*, viết tắt là GC-2).

Các giả thuyết trên (đã viết cho gọn và rõ ràng hơn bản gốc) lôi cuốn sự nghiên cứu của rất nhiều nhà toán học và người yêu toán. Xin trình bày một số kết quả liên quan đến các giả thuyết này.

**Định lí 1.** *Một số chẵn biểu diễn được thành dạng $2n = p + q$ với $p, q$ là các số lẻ ($1 \le p \le q$) khi và chỉ khi tồn tại số nguyên $k$ với $0 \le k \le n - 1$, thỏa mãn $k$ khác tính chẵn lẻ với $n$ và $n - k = p;\ n + k = q$.*

**Chứng minh.** Giả sử $2n = p + q$ với $p, q$ là các số lẻ, $p \le q$ thì $2p \le 2n \le 2q$ nên $p \le n \le q$.

Đặt $k = n - p$ thì $0 \le k = n - p \le n - 1$ và $n - k = p$ nên $n + k = 2n - p = q$. Vì $p, q$ là các số lẻ nên $k$ khác tính chẵn lẻ với $n$.

Đảo lại, nếu $n - k = p$ và $n + k = q$ thì $p, q$ là các số lẻ do $k$ khác tính chẵn lẻ với $n$ và $2n = p + q$.

Từ định lí 1 ta có thuật toán đơn giản xác minh tính đúng đắn của giả thuyết GC-2. Dễ thấy $2n = 4 = 2 + 2$, xét $2n \ge 6$:

- Nếu $n$ là số nguyên chẵn thì lấy số $k$ lần lượt bằng $1; 3; 5; \dots$ đến $n - 1$ và xét xem $n - k$ và $n + k$ có đều là số nguyên tố không, nếu đúng thì $2n = p + q$, nếu không đúng thì xét tiếp với số $k$ lẻ lớn hơn.
- Nếu $n$ là số nguyên lẻ thì lấy số $k$ lần lượt bằng $0; 2; 4; \dots$ đến $n - 1$ và xét xem $n - k$ và $n + k$ có đều là số nguyên tố không, nếu đúng thì $2n = p + q$, nếu không đúng thì xét tiếp với số $k$ chẵn lớn hơn.

**Ví dụ.**
1) $6 = 2 \cdot 3 = 3 + 3$; $8 = 2 \cdot 4 = 3 + 5$; $10 = 2 \cdot 5 = 5 + 5 = 3 + 7$; $12 = 2 \cdot 6 = 5 + 7$.
2) $24 = 2 \cdot 12 = 11 + 13 = 7 + 17 = 5 + 19$.
3) $26 = 2 \cdot 13 = 13 + 13 = 7 + 19 = 3 + 23$.
4) $30 = 2 \cdot 15 = 13 + 17 = 11 + 19 = 7 + 23$.

**Định lí 2.**
a) *Nếu giả thuyết Euler GC-2 đúng với số chẵn bất kì lớn hơn $2$ thì giả thuyết GC-3 đúng với số lẻ bất kì lớn hơn $5$.*

b) *Nếu giả thuyết Euler GC-2 đúng đến số chẵn $2n\ (n \ge 2)$ thì giả thuyết GC-3 đúng với các số lẻ $3n$ và $3n - 2$ khi $n$ là lẻ và đúng với số lẻ $3n + 1$ khi $n$ là chẵn.*

**Chứng minh.** a) Với $4 = 2 + 2$, tức là GC-2 đúng với số chẵn $2n = 4$, ta có $7 = 2 + 2 + 3$, tức là GC-3 đúng với số lẻ $7$. Nếu $2n = p + q \ge 6\ (n \ge 3)$ với $p, q$ là các số nguyên tố thì $2n + 3 = p + q + 3 \ge 9$, tức là GC-3 đúng với mọi số lẻ lớn hơn $7$.

b) Ta thấy giả thuyết Euler GC-2 đúng với số chẵn $4\ (n = 2)$, $6\ (n = 3)$, $8\ (n = 4)$ và $10\ (n = 5)$ ở ví dụ trên. Tương ứng, ta có:
- Với $n = 2$ thì $3n + 1 = 7 = 2 + 2 + 3$.
- Với $n = 3$ thì $3n = 9 = 2 + 2 + 5 = 3 + 3 + 3$; $3n - 2 = 7 = 2 + 2 + 3$.
- Với $n = 4$ thì $3n + 1 = 13 = 3 + 5 + 5$.
- Với $n = 5$ thì $3n = 15 = 5 + 5 + 5 = 3 + 5 + 7$; $3n - 2 = 13 = 3 + 5 + 5$.

Giả sử giả thuyết Euler GC-2 đúng đến số chẵn $2n$, tức là có $2n = p + q$ với $p, q$ là các số nguyên tố và $p \le n \le q$.

Khi $n$ là số lẻ, lấy số lẻ $k$ với $1 \le k \le n$ có $2n + k = p + q + k \le 3n$. Do số chẵn $p + k \le n + n = 2n$ (khi $k = n - 2$ thì $p + k \le n + n - 2 = 2n - 2 < 2n$) nên theo giả thiết GC-2 đúng thì $p + k = r + s$ với $r, s$ là các số nguyên tố, lúc đó $2n + k = q + p + k = q + r + s$, giả thuyết GC-3 đúng.

Khi $n$ là số chẵn thì $p \le n - 1$, lấy số lẻ $k$ với $1 \le k \le n + 1$ có $2n + k = p + q + k \le 3n + 1$. Do số chẵn $p + k \le n - 1 + n + 1 = 2n$ nên theo giả thiết GC-2 đúng thì $p + k = r + s$ với $r, s$ là các số nguyên tố, lúc đó $2n + k = q + p + k = q + r + s$, giả thuyết GC-3 đúng.

Vậy giả thuyết GC-3 đúng với các số lẻ $3n$ và $3n - 2$ khi $n$ là số lẻ và đúng với số lẻ $3n + 1$ khi $n$ là số chẵn.

**Định lí 3.** *Tồn tại vô hạn hợp số lẻ biểu diễn được thành tổng của ba số nguyên tố khác nhau nhưng số đó không thể biểu diễn được thành tổng của hai số nguyên tố.*

**Chứng minh.** Mỗi số nguyên tố lớn hơn $30$ (không là bội của $2, 3, 5$) có dạng $30k + r$ với $k$ là số tự nhiên và $r$ là một trong các số $1; 7; 11; 13; 17; 19; 23; 29$. Vì các số nguyên tố là vô hạn nên ít nhất với một số $r_0$ nào đó ở trên thì dãy số dạng $30k + r_0$, với $k$ là số tự nhiên, phải chứa vô hạn số nguyên tố.

Số $n$ là số lẻ nên nếu nó biểu diễn được thành tổng của hai số nguyên tố thì một số hạng phải là $2$, còn số kia là $n - 2$, ta sẽ chỉ ra rằng số $n - 2$ đó là hợp số:

- Nếu có vô hạn số nguyên tố dạng $p = 30k + 1$ thì có vô hạn hợp số lẻ dạng $n = 7 + 19 + p = 3(10k + 9)$, và khi đó $n - 2 = 5(6k + 5)$ là hợp số.
- Nếu có vô hạn số nguyên tố $p = 30k + 7$ thì $n = 7 + 13 + p = 3(10k + 9)$ và $n - 2 = 5(6k + 5)$.
- Nếu có vô hạn số nguyên tố $p = 30k + 11$ thì $n = 11 + 13 + p = 5(6k + 7)$ và $n - 2 = 3(10k + 11)$.
- Nếu có vô hạn số nguyên tố $p = 30k + 13$ thì $n = 3 + 11 + p = 3(10k + 9)$ và $n - 2 = 5(6k + 5)$.
- Nếu có vô hạn số nguyên tố $p = 30k + 17$ thì $n = 3 + 7 + p = 3(10k + 9)$ và $n - 2 = 5(6k + 5)$.
- Nếu có vô hạn số nguyên tố $p = 30k + 19$ thì $n = 3 + 5 + p = 3(10k + 9)$ và $n - 2 = 5(6k + 5)$.
- Nếu có vô hạn số nguyên tố $p = 30k + 23$ thì $n = 5 + 7 + p = 5(6k + 7)$ và $n - 2 = 3(10k + 11)$.
- Nếu có vô hạn số nguyên tố $p = 30k + 29$ thì $n = 5 + 31 + p = 5(6k + 13)$ và $n - 2 = 3(10k + 21)$.

## Định đề Bertrand

Năm 1845 nhà toán học người Pháp *J. Bertrand* đã công bố một mệnh đề như sau:

**Định đề Bertrand.** *Với bất kì số nguyên dương $n$ thì giữa hai số $n$ và $2n$ luôn tồn tại ít nhất một số nguyên tố.*

*Chú ý:* Khi $n = 1$ thì tồn tại số nguyên tố $p = 2 \le 2 \cdot 1$, còn với $n > 1$ thì theo mệnh đề trên tồn tại số nguyên tố $p$ thỏa mãn $n < p < 2n$. Ông đã thử thấy khẳng định này đúng với mọi số nguyên dương $n < 3\,000\,000$, nhưng chưa chứng minh được đúng với các số nguyên lớn hơn nữa, vì thế mệnh đề trên được gọi là định đề (*postulate*).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/photos/portrait-bertrand.webp' | relative_url }}" alt="Chân dung Joseph Bertrand (1822–1900)">
  <figcaption>Joseph Bertrand (1822–1900)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/photos/portrait-chebyshev.webp' | relative_url }}" alt="Chân dung Pafnuty Lvovich Chebyshev (1821–1894)">
  <figcaption>Pafnuty Lvovich Chebyshev (1821–1894)</figcaption>
</figure>

Vào năm 1850 nhà toán học người Nga *Chebyshev* (П.Л. Чебышев, *P. L. Chebyshev*) đã chứng minh được định đề trên bằng cách đánh giá $C_{2n}^n$ và xét hàm số giải tích, sau đó cách chứng minh sơ cấp định đề này (dựa vào một số kết quả của *Chebyshev*) được công bố bởi nhà toán học người Ấn Độ *S. Ramanujan* năm 1919 và bởi nhà toán học người Hungary *P. Erdős* năm 1932 (khi *Erdős* mới 19 tuổi). Chứng minh Định đề Bertrand dựa theo cách của *Erdős* do *László Kalmár* viết, có trong sách của *W. Sierpiński* ([6] tr. 137–145).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/photos/portrait-erdos.webp' | relative_url }}" alt="Chân dung Paul Erdős (1913–1996)">
  <figcaption>Paul Erdős (1913–1996)</figcaption>
</figure>

Một cách chứng minh Định đề Bertrand đã đăng trên tạp chí TH&TT số 432 tháng 6 năm 2013.

**Định lí 4 (Richert H. E., 1950).** *Mỗi số nguyên dương $n \ge 11$, kể cả các số $7; 8; 9; 10$, biểu diễn được thành tổng của hai hay nhiều số nguyên tố khác nhau.*

**Chứng minh** *(Chứng minh sơ cấp của Erdős).* Ta sẽ chứng minh: Mỗi số nguyên dương $n \ge 7$ là số nguyên tố $11$ hoặc biểu diễn được thành tổng nhiều số nguyên tố khác nhau, rồi loại bỏ số $11$.

*Nhận xét.* Khẳng định trên đúng với mọi số tự nhiên liên tiếp $n$ từ $7$ đến $19$ và biểu diễn được (không kể số $11$) thành tổng nhiều số nguyên tố khác nhau với tập các số nguyên tố là $P_5 = \{2; 3; 5; 7; 11\} = \{p_1, p_2, p_3, p_4, p_5\}$.

Thực vậy: $7 = 2 + 5$; $8 = 3 + 5$; $9 = 2 + 7$; $10 = 3 + 7 = 2 + 3 + 5$; $11$ là số nguyên tố; $12 = 5 + 7$; $13 = 2 + 11$; $14 = 3 + 11 = 2 + 5 + 7$; $15 = 3 + 5 + 7$; $16 = 5 + 11$; $17 = 2 + 3 + 5 + 7$; $18 = 7 + 11$; $19 = 3 + 5 + 11$.

Trở lại chứng minh định lí. Ta thấy $7 = 6 + 1; 8 = 6 + 2; \dots$ đến $19 = 6 + 13$ với $13 = p_6$.

Gọi $p_1, p_2, p_3, \dots, p_t, \dots$ là dãy các số nguyên tố liên tiếp. Đặt $S_t = \{6 + 1; 6 + 2; \dots; 6 + p_t\}$. Với $t = 6$ thì $S_6 = \{6 + 1; 6 + 2; \dots; 6 + p_6\} = \{7; 8; \dots; 19\}$ mà mỗi số của tập hợp $S_6$ đều biểu diễn được thành tổng nhiều số nguyên tố khác nhau trong tập các số nguyên tố $P_5$. Giả sử khẳng định của Định lí trên đúng với số tự nhiên $t$ khi $t \ge 6$ và tương ứng với tập hợp $S_t = \{6 + 1; 6 + 2; \dots; 6 + p_t\}$ với giả thiết rằng mỗi số của tập hợp $S_t$ đều biểu diễn được thành tổng nhiều số nguyên tố khác nhau trong tập các số nguyên tố $P_{t - 1}$. Vì $p_t < p_{t + 1}$ nên có tập hợp:
$$S_{t + 1} = \{6 + 1; 6 + 2; \dots; 6 + p_{t + 1}\} = \{6 + 1; 6 + 2; \dots; 6 + p_t; 6 + 1 + p_t; \dots; 6 + p_{t + 1}\}.$$

Đặt $R_t = \{b + p_t\} = \{6 + 1 + p_t; 6 + 2 + p_t; \dots; 6 + 2p_t\}$, trong đó $b$ là số trong tập hợp $S_t$, thì có $p_t < p_{t + 1} < 2p_t$ nên $6 + p_{t + 1} < 6 + 2p_t$ theo Định đề Bertrand, do đó $S_{t + 1}$ thuộc tập:
$$S_t \cup R_t = \{6 + 1; 6 + 2; \dots; 6 + p_{t + 1}; 6 + 1 + p_{t + 1}; 6 + 2 + p_t; \dots; 6 + p_{t + 1}; \dots; 6 + 2p_t\}.$$

Như vậy mỗi số của tập hợp $S_{t + 1}$ đều biểu diễn được thành tổng nhiều số nguyên tố khác nhau trong tập các số nguyên tố $P_t$, khẳng định đúng với $t + 1$. Do tập hợp các số tự nhiên lớn hơn $6$ bằng $\bigcup_{t \ge 6} S_t$ nên khẳng định của Định lí đúng với số tự nhiên bất kì lớn hơn $6$.

## Ghi chú và các mốc lịch sử

1. Năm 1950 nhà toán học Đức *H. E. Richert* sử dụng định đề Bertrand cũng chứng minh được: *Mỗi số nguyên $n \ge 10$ hoặc là số nguyên tố, hoặc biểu diễn được thành tổng của nhiều số nguyên tố lẻ phân biệt* ([6] tr. 152, 153). Năm 1972 nhà toán học *R. E. Dressler* sử dụng phương pháp Erdős đã chứng minh được: *Mỗi số nguyên $n \ge 10$ biểu diễn được thành tổng của nhiều số nguyên tố lẻ phân biệt.*
2. Nhà toán học Ba Lan *A. Mąkowski* năm 1960 đã chứng minh được:
   - a) Mỗi số nguyên $m \ge 56$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $4k - 1$.
   - b) Mỗi số nguyên $m \ge 122$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $4k + 1$.
   - c) Mỗi số nguyên $m \ge 162$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $6k - 1$.
   - d) Mỗi số nguyên $m \ge 206$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $6k + 1$.
3. Năm 1974 các nhà toán học *R. Dressler, A. Mąkowski, T. Parker* đã chứng minh được:
   - a) Mỗi số nguyên $m \ge 1970$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $12k + 1$.
   - b) Mỗi số nguyên $m \ge 1350$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $12k + 5$.
   - c) Mỗi số nguyên $m \ge 1388$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $12k + 7$.
   - d) Mỗi số nguyên $m \ge 1476$ biểu diễn được thành tổng của các số nguyên tố phân biệt dạng $12k + 11$ ([6] tr. 153).
4. Giả thuyết GC-2 (GC mạnh) đã được kiểm tra đúng từ $4$ đến $2n$ như sau:
   - $2n \le 10^5$ bởi *Nils Pipping* (1940);
   - $2n \le 33 \cdot 10^6$ bởi *Shen Mok Kong* (1964);
   - $2n \le 10^8$ bởi *M. L. Stein, P. R. Stein* (1965);
   - $2n \le 2 \cdot 10^{10}$ bởi *A. Granville, J. van de Lune, H. J. J. Te Riele* (1989);
   - $2n \le 4 \cdot 10^{11}$ bởi *M. K. Sinisalo* (1993);
   - $2n \le 10^{14}$ bởi *J. M. Deshouillers, Y. Saouter, H. J. J. Te Riele* (1991/1998);
   - $2n \le 4 \cdot 10^{14}$ bởi *J. Richstein* (2001);
   - $2n \le 4 \cdot 10^{18}$ bởi *T. Oliveira e Silva, S. Herzog, S. Pardi* (tháng 5/2012).
5. Giả thuyết GC-3 (GC yếu) đã được kiểm tra đúng từ $7$ đến $2n + 1$:
   - $2n \le 10^{20}$ bởi *Y. Saouter* (1998);
   - $2n \le 837 \cdot 10^{24}$ bởi *T. Oliveira e Silva, S. Herzog, S. Pardi* (5/2012);
   - $2n \le 887 \cdot 10^{28}$ bởi *H. A. Helfgott, D. J. Platt* (5/2013).
6. Năm 1930 nhà toán học Nga *Schnirelmann* (Лев Генрихович Шнирельман) đã chứng minh **Định lí Shnirelmann:** *Tồn tại hằng số $k$ để mỗi số nguyên $n > 1$ đều biểu diễn được thành tổng của không nhiều hơn $k$ số nguyên tố.*
   - Năm 1969 *N. I. Klimov* chứng minh với $k = 6 \cdot 10^9$.
   - Năm 1983 *H. Riesel* và *R. C. Vaughan* chứng minh với $k = 19$.
   - Năm 1995 *Olivier Ramaré* cải tiến: mỗi số nguyên chẵn đều biểu diễn được thành tổng của không nhiều hơn $6$ số nguyên tố.
   - Năm 2012 *Đào Triết Hiên (Terence Tao)* chứng minh: mỗi số nguyên lẻ $n > 1$ đều biểu diễn được thành tổng của nhiều nhất là $5$ số nguyên tố.
7. Năm 1934 nhà toán học Nga *Vinogradov* (Иван Матвеевич Виноградов) chứng minh **Định lí Vinogradov:** *Tồn tại hằng số nguyên dương $m$ để mỗi số nguyên lẻ $n > m$ đều biểu diễn được thành tổng của ba số nguyên tố.*
   - *K. Borozdin* (1956) tính được $m \ge 3^{3^{15}} \approx 3,25 \cdot 10^{6846168}$ (khoảng $7$ tỉ chữ số thập phân).
   - *Chen J. R.* và *Wang T. Z.* (1989) tính được $m \ge 3,3334 \cdot 10^{43000}$; năm 2002 *Liu M. C.* và *Wang T. Z.* tính được $m \ge e^{3100} \approx 2 \cdot 10^{1346}$.
8. Vào tháng 5 năm 2013 nhà toán học Pêru *Harald Andrés Helfgott* đã tính được $m \ge 10^{27}$ trong định lí Vinogradov và kiểm tra giả thuyết G yếu đúng với mọi số $m \le 887 \cdot 10^{28}$, như thế *Helfgott* đã chứng minh được giả thuyết Goldbach yếu:
   - **Định lí.** *Mỗi số nguyên lẻ $n > 5$ biểu diễn được thành tổng của ba số nguyên tố.*
   - **Hệ quả.** *Mỗi số nguyên chẵn $2n > 2$ biểu diễn được thành tổng của nhiều nhất là bốn số nguyên tố.*
   - *Chứng minh.* Với $n = 2$ thì $2n = 4 = 2 + 2$, với $n = 3$ thì $2n = 6 = 3 + 3$, với $n = 4$ thì $2n = 8 = 3 + 5$, với $n \ge 5$ thì $2n - 3 > 5$ nên theo định lí trên viết được $2n - 3 = p + q + r$ với $p, q, r$ là các số nguyên tố nên số chẵn $2n = 3 + p + q + r$.
9. Năm 1973 nhà toán học Trung Quốc *Trần Cảnh Nhuận (Chen Jingrun)* đã chứng minh được **Định lí Chen 2:** *Mỗi số nguyên chẵn $n$ lớn hơn một số $v$ đều viết được thành dạng $n = p + q$, trong đó $p$ là số nguyên tố, còn $q$ hoặc là số nguyên tố hoặc là tích của hai số nguyên tố.*
   - Năm 1975 chứng minh của *Chen* đã được *P. M. Ross* rút gọn khá nhiều.
   - Năm 2002 nhà toán học Trung Quốc *Chun Ying Cai* chứng minh $p^{100} \le n^{95}$ trong ĐL Chen, và năm 2015 *Tomohiro Yamada* tính được $v = e^{e^{36}} \approx 1,7 \cdot 10^{1872344071119348}$.

## Tài liệu tham khảo

1. Goldbach Conjecture. Wikipedia.
2. *Hardig J.* Goldbach Conjecture. U.U.D.M. Project Report 2020. Uppsala Universitet.
3. *Helfgott H. A.* The Ternary Goldbach Problem. arXiv: 1404.2224v2 [math.NT], 12 Apr 2014.
4. *Helfgott H. A.* La Conjecture de Goldbach ternaire. Société Mathématique de France (SMF) Gazette, No 140, Avril 2014.
5. *Oliveira e Silva.* Goldbach Conjecture Verification. Universidade de Aveiro, Portugal, 12.2015.
6. *Sierpiński W.* Elementary Theory of Numbers. North-Holland, Amsterdam, PWN-Polish Scientific Publishers, Warszawa (1964), 1988.
7. *Wang Y.* Goldbach Conjecture. 2nd ed., 2002. Series in Pure Mathematics, Vol 4. World Scientific Publishing Co. Pte. Ltd.
