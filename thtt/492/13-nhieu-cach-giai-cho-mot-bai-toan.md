---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 13: Có vô hạn số nguyên tố"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Lê Mai, Nguyễn Việt Hải"
issue: 492
month: "06"
year: 2018
magazine_pages: "43-45"
pages: [45, 46, 47]
lang: vi
permalink: /thtt/492/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 13.** *Chứng minh rằng tập hợp các số nguyên dương chứa vô hạn số nguyên tố.*

Từ định nghĩa số nguyên tố ta thấy rằng mỗi số $2, 3, 5$ không có ước số nào khác $1$ và chính nó nên $p_1 = 2, p_2 = 3, p_3 = 5$ là các số nguyên tố. Ta biết ít nhất $3$ số nguyên tố phân biệt. Kí hiệu tích của $m$ số nguyên liên tiếp từ $1$ đến $m$ là $m!$ và gọi là $m$ giai thừa. Để giải bài toán này ta cần Bổ đề 1 về sự tồn tại số nguyên tố.

**Bổ đề 1.** *Cho số tự nhiên $a \ge 4$ thì ước số dương $q$ nhỏ nhất khác $1$ của $a$ là số nguyên tố.*

**Chứng minh.** Do tập hợp các ước số dương khác $1$ của $a$ là hữu hạn nên tồn tại ước số nhỏ nhất $q$ khác $1$ của $a$. Nếu $a$ là số nguyên tố thì $q = a$ là ước số dương nhỏ nhất khác $1$ của $a$. Nếu $a$ là hợp số thì $a = qt$ với $t$ là số nguyên dương. Khi $q$ là hợp số thì $q = rs$ với $s$ là số nguyên dương và số $r$ thỏa mãn $1 < r < q$, lúc đó $a = rst$ với $r$ là ước số của $a$ mà $1 < r < q$, trái với giả thiết. Vậy $q$ phải là số nguyên tố.

Trở về giải Bài toán 13.

## Định hướng 1. Phương pháp phản chứng

*Giả sử chỉ có hữu hạn số nguyên tố phân biệt mà ta tìm được thêm số nguyên tố khác nữa, dựa vào việc xét tích các số nguyên tố đã cho cộng hoặc trừ với $1$ và Bổ đề 1, thì điều giả sử là sai, tức là phải có vô hạn số nguyên tố.*

**Cách giải 1.** *Chứng minh phản chứng, dựa theo ý tưởng của nhà toán học Euclid, thế kỷ III trước Công nguyên.*

Giả sử chỉ có $n$ số nguyên tố phân biệt là $p_1 = 2, p_2 = 3, p_3 = 5, \dots, p_n$ với $n \ge 2$ (không nhất thiết là dãy số nguyên tố liên tiếp). Xét số $a = p_1 p_2 \cdots p_n + 1$. Gọi $q$ là ước số nhỏ nhất khác $1$ của $a$ thì $a = qt$ và $q$ là số nguyên tố theo Bổ đề 1. Nếu $q$ bằng một trong các số nguyên tố $p_1, p_2, \dots, p_n$ thì $q$ là ước của hiệu số $qt - p_1 p_2 \cdots p_n = a - p_1 p_2 \cdots p_n = 1$, không xảy ra. Do đó tồn tại số nguyên tố $q$ khác $n$ số nguyên tố trên, ta có $n + 1$ số nguyên tố phân biệt, trái với điều giả sử. Vậy phải có vô hạn số nguyên tố.

**Cách giải 2.** Tương tự như Cách giải 1, khi xét số nguyên $a = p_1 p_2 \cdots p_n - 1$ với $n \ge 2$.

## Định hướng 2. Phương pháp kiến thiết

*Giả sử có $n$ ($n \ge 2$) số nguyên tố phân biệt, sử dụng Bổ đề 1 ta xây dựng dãy số chứa số nguyên tố khác với $n$ số nguyên tố đã biết thì có $n + 1$ số nguyên tố phân biệt, và cứ làm như thế sẽ có vô hạn số nguyên tố.*

**Cách giải 3.** Ta xây dựng dãy số sau: Số thứ nhất là $a_1 = 2$, số thứ hai là $a_2 = 2! + 1 = 3$, số thứ ba là $a_3 = 3! + 1 = 7$, cả ba số $p_1 = 2, p_2 = 3, p_3 = 7$ đều là số nguyên tố; số thứ tư là $a_4 = 7! + 1 = 5041 = 71^2$ với $p_4 = 71$ là ước số nhỏ nhất khác $1$ của $5041$ nên là số nguyên tố.

Giả sử đã biết $n$ số nguyên tố là $p_1, p_2, \dots, p_n$, trong đó $p_n$ là số nguyên tố lớn nhất, ta xét số $a = (p_n)! + 1$. Gọi $q$ là ước số nhỏ nhất khác $1$ của $a$ thì $a = qt$ và $q$ là số nguyên tố theo Bổ đề 1. Nếu $q$ bằng một trong các số nguyên tố $p_1, p_2, \dots, p_n$ thì $q \le p_n$ nên $q$ là ước của $(p_n)!$, suy ra $q$ là ước của hiệu $qt - (p_n)! = 1$, không xảy ra. Vậy ta tìm được số nguyên tố $q = p_{n+1} > p_n$. Tiếp tục xét $b = (p_{n+1})! + 1$ thì tồn tại số nguyên tố $p_{n+2} > p_{n+1}$ và cứ như thế ta xây dựng được dãy vô hạn số nguyên tố.

**Cách giải 4.** Tương tự như Cách giải 3, khi xét dãy số nguyên $a = (p_n)! - 1$ với $n \ge 2$ và $p_n$ là số nguyên tố lớn nhất. Có thể chuyển việc chứng minh từ Phương pháp kiến thiết sang Phương pháp phản chứng, chỉ khác là trong Phương pháp kiến thiết thì số mới tìm được phải lớn hơn mọi số đã biết, còn trong Phương pháp phản chứng thì điều đó không nhất thiết xảy ra.

## Định hướng 3. Phương pháp phản chứng (tách tích thành các thừa số nguyên tố cùng nhau)

**Cách giải 5.** *Chứng minh của nhà toán học Stieltjes vào năm 1890.*

Giả sử chỉ có $n$ số nguyên tố phân biệt là $p_1 = 2, p_2 = 3, \dots, p_n$ với $n \ge 3$. Ta tách tích các số nguyên tố đã biết thành hai thừa số $p_1 p_2 \cdots p_n = bc$ sao cho mỗi thừa số $b, c$ lớn hơn $2$ và $\gcd(b, c) = 1$, rồi xét tổng $a = b + c$. Gọi $q$ là ước số nhỏ nhất khác $1$ của $a = b + c$ thì $a = qt$ và $q$ là số nguyên tố theo Bổ đề 1.
- Nếu $q$ bằng một trong các số nguyên tố $p_1, p_2, \dots, p_n$ thì $q$ là ước của một trong hai số $b, c$.
- Nếu $q$ là ước của $b$ thì $q$ là ước của $a - b = c$, nhưng do $(b, c) = 1$ nên điều này không xảy ra, tức là $q$ không là ước của $b$. Lập luận tương tự, $q$ không là ước của $c$.

Như vậy, số nguyên tố $q$ khác với tất cả các số nguyên tố $p_1, p_2, \dots, p_n$. Điều giả sử là sai, tức là phải có vô hạn số nguyên tố.

**Cách giải 6.** *Chứng minh của nhà toán học Métrol vào năm 1917.*

Giả sử chỉ có $n$ số nguyên tố phân biệt là $p_1 = 2, p_2 = 3, \dots, p_n$. Xét tổng $a$ gồm $n$ số hạng ($n \ge 3$):

$$a = p_2 p_3 \cdots p_n + p_1 p_3 \cdots p_n + \dots + p_1 p_2 \cdots p_{n-1},$$

trong đó mỗi số hạng là tích của $n - 1$ số nguyên tố trong $n$ số nguyên tố trên và hai số hạng bất kì là khác nhau. Gọi $q$ là ước số nhỏ nhất khác $1$ của $a$ thì $a = qt$ và $q$ là số nguyên tố theo Bổ đề 1. Lập luận tương tự như ở Cách giải 5 thì số nguyên tố $q$ khác với tất cả các số nguyên tố $p_1, p_2, \dots, p_n$. Vậy phải có vô hạn số nguyên tố.

---

Trong định hướng giải bài toán dưới đây ta cần dùng đến Bổ đề 2.

**Bổ đề 2.** *Nếu hai số $a$ và $b$ nguyên tố cùng nhau thì ước số của chúng cũng nguyên tố cùng nhau, do đó ước số nguyên tố $p$ của $a$ phải khác ước số nguyên tố $q$ của $b$.*

**Chứng minh.** Giả sử $(a, b) = 1$ và $p$ là ước số của $a$, còn $q$ là ước số của $b$. Nếu $p$ và $q$ có ước số chung $d$ thì $d$ là ước số của $a$ và $b$, mà $(a, b) = 1$ nên $d = 1$.

## Định hướng 4. Xây dựng dãy số nguyên tố cùng nhau từng đôi một

**Cách giải 7.** *Chứng minh dựa theo nhà toán học Hurwitz vào năm 1891.*

Giả sử chỉ có $n$ số nguyên tố phân biệt. Ta xây dựng một dãy $n + 1$ số như sau: $a_1 = 2$, $a_2 = a_1 + 1 = 3$, $a_3 = a_1 a_2 + 1 = 7$, $a_4 = a_1 a_2 a_3 + 1 = 43, \dots$, tổng quát là:

$$a_{k+1} = a_1 a_2 a_3 \cdots a_k + 1; \qquad k = 1, 2, 3, \dots, n.$$

Xét hai số bất kì $a_k$ và $a_j$ trong dãy số này, giả sử $k > j$ tức là $k = j + t$ với $t \ge 1$ thì $a_k = a_j b + 1$ với số nguyên dương $b$, nên $(a_k, a_j) = (a_j b + 1, a_j) = 1$. Dãy số vừa được xây dựng có $n + 1$ số nguyên tố cùng nhau từng đôi một nên chứa ít nhất $n + 1$ ước số nguyên tố phân biệt (theo Bổ đề 2), trái với giả thiết. Vậy phải có vô hạn số nguyên tố.

**Cách giải 8.** *Chứng minh của nhà toán học Goldbach vào năm 1730.*

Giả sử chỉ có $n$ số nguyên tố phân biệt. Xét dãy số Fermat

$$F_m = 2^{2^m} + 1 \quad \text{với } m = 0, 1, 2, \dots, n$$

thì $F_m$ là số lẻ ($F_0 = 3, F_1 = 5, F_2 = 17, F_3 = 257, \dots$). Bằng quy nạp ta có:

$$F_m - 2 = F_0 F_1 \cdots F_{m-1}.$$

Thật vậy, $F_1 - 2 = 5 - 2 = 3 = F_0$, hệ thức đúng với $m = 1$. Giả sử hệ thức đúng với $s$, xét

$$F_{s+1} - 2 = 2^{2^{s+1}} - 1 = 2^{2^s \cdot 2} - 1 = (2^{2^s} - 1)(2^{2^s} + 1) = (F_s - 2)F_s = F_0 F_1 \cdots F_{s-1} F_s,$$

hệ thức đúng với $s + 1$. Với $0 \le k < m \le n$, xét $\gcd(F_k, F_m) = \gcd(F_k, F_0 \cdots F_k \cdots F_{m-1} + 2) = d$ thì $d$ là ước số của $2$; mà các số $F_i$ là số lẻ nên $d = 1$. Hai số phân biệt bất kì trong dãy số trên là nguyên tố cùng nhau, do đó có ít nhất $n + 1$ ước số nguyên tố phân biệt theo Bổ đề 2, trái với giả thiết. Vậy phải có vô hạn số nguyên tố.

*Nhận xét (Lê Mai, Hà Nội):* Ngoài $8$ cách giải mà tác giả Nguyễn Việt Hải giới thiệu ở trên, Tòa soạn còn nhận được một cách giải tương tự Cách giải 1 của bạn Nguyễn Thái Bình (11CT1, THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh).

---

### Bài toán đề nghị kỳ mới

Mời các bạn gửi lời giải Bài toán 15 sau đây về Tòa soạn Tạp chí TH&TT trước ngày 31/7/2018.

**BÀI TOÁN 15.** *Tìm các số tự nhiên $x, y$ thỏa mãn:*

$$(x + y)^2 = 3(xy + x + y).$$

*(Thái Nhật Phượng — GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*
