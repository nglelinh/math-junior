---
layout: thtt_article
title: "Sử dụng tính chẵn lẻ trong giải toán số học"
slug: "02-su-dung-tinh-chan-le-trong-giai-toan-so-hoc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Trường"
issue: 339
month: "09"
year: 2005
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/339/02-su-dung-tinh-chan-le-trong-giai-toan-so-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*NGUYỄN ĐỨC TRƯỜNG (GV THCS Đa Tốn, Gia Lâm, Hà Nội)*

Trong nhiều bài toán về số nguyên hoặc số hữu tỉ, đôi khi chỉ cần xét tính chẵn lẻ của giá trị một biểu thức, coi như một điều kiện cần, có thể dẫn đến việc giải quyết bài toán đó. Dưới đây xin nêu ra một số tính chất của các phép toán và biểu thức có số chẵn và số lẻ để sử dụng khi lập luận, sau đó trình bày một số dạng toán mà sử dụng tính chẵn lẻ sẽ rất thuận lợi.

Ta gọi các số nguyên chia hết cho $2$ là *số chẵn*, còn số nguyên không chia hết cho $2$ là *số lẻ*.

### Tính chất

1. Tổng (hoặc hiệu) của một số chẵn và một số lẻ là một số lẻ.
2. Tổng (hoặc hiệu) hai số chẵn, hoặc hai số lẻ, là một số chẵn.
3. Tích các số lẻ là một số lẻ.
4. Tích các số, trong đó có ít nhất một số chẵn, là một số chẵn.
5. Trong hai số nguyên liên tiếp thì có một số lẻ và một số chẵn.

---

### Tính chẵn lẻ trong các bài toán về chia hết

**Thí dụ 1.** *Cho bảy số nguyên $a_1, a_2, \dots, a_7$. Viết các số nguyên đó theo một thứ tự khác được $b_1, b_2, \dots, b_7$. Chứng minh rằng tích số $(a_1 - b_1)(a_2 - b_2)\cdots(a_7 - b_7)$ chia hết cho $2$.*

**Hướng dẫn giải.** Đặt $c_i = a_i - b_i$ với $i = 1, 2, 3, 4, 5, 6, 7$. Có:

$$c_1 + c_2 + \dots + c_7 = (a_1 - b_1) + (a_2 - b_2) + \dots + (a_7 - b_7) = (a_1 + a_2 + \dots + a_7) - (b_1 + b_2 + \dots + b_7) = 0.$$

Theo các tính chất 1, 2 thì trong các số $c_1, c_2, \dots, c_7$ phải có ít nhất một số chẵn, lại theo tính chất 4 thì tích $c_1 c_2 \cdots c_7$ phải là một số chẵn.

**Thí dụ 2.** *Số $3^n + 2003$, trong đó $n$ là số nguyên dương, có chia hết cho $184$ không?*

**Hướng dẫn giải.** Ta thấy $184 = 8 \cdot 23$ và $3^{2m} - 1$ chia hết cho $3^2 - 1 = 8$.

- Nếu $n = 2m$ chẵn, thì $3^{2m} + 2003 = (3^{2m} - 1) + 250 \cdot 8 + 4$ không chia hết cho $8$.
- Nếu $n = 2m + 1$ lẻ, thì $3^{2m+1} + 2003 = 3(3^{2m} - 1) + 250 \cdot 8 + 6$ không chia hết cho $8$.

Vậy với mọi số nguyên dương $n$ thì số $3^n + 2003$ đều không chia hết cho $184$.

#### Các bài luyện tập

- **Bài 1.** Cho $n > 3, n \in \mathbb{N}$. Chứng minh rằng nếu $2^n = 10a + b$ với $0 < b < 9$ thì $ab$ chia hết cho $6$.
- **Bài 2.** Cho các số nguyên dương $x, y, z$ thỏa mãn $x^2 + y^2 = 2z^2$. Chứng minh rằng $x^2 - y^2$ chia hết cho $48$.
- **Bài 3.** Cho các số nguyên dương $x, y, z$ thỏa mãn $x^2 + y^2 = z^2$. Chứng minh rằng $xyz$ chia hết cho $60$.
- **Bài 4.** Biết $a$ là một số nguyên dương.
  - a) Nếu $a + 1$ và $2a + 1$ là các số chính phương thì số $a$ có chia hết cho $24$ không?
  - b) Nếu $2a + 1$ và $3a + 1$ là các số chính phương thì số $a$ có chia hết cho $40$ không?

---

### Tính chẵn lẻ với các phương trình nghiệm nguyên

**Thí dụ 3.** *Giải phương trình nghiệm nguyên dương $x^2 - 2y^2 = 5$.*

**Hướng dẫn giải.** Từ phương trình (PT) suy ra $x^2$ lẻ nên $x = 2n + 1$ lẻ, thay vào PT được $2n^2 + 2n - y^2 = 2$ $(*)$, suy ra $y$ chẵn. Đặt $y = 2m$ thay vào $(*)$ được $n(n + 1) - 2m^2 = 1$. Vế trái chẵn mà vế phải lẻ, mâu thuẫn. Vậy PT đã cho vô nghiệm.

**Thí dụ 4.** *Tìm nghiệm nguyên dương của hệ phương trình*

$$\begin{cases} xy + y - x! = 1 & (1) \\ yz + z - y! = 1 & (2) \\ x^2 - 2y^2 + 2x - 4y = 2 & (3) \end{cases}$$

**Hướng dẫn giải.** Từ PT $(3)$ suy ra $x$ phải chẵn, thay vào $(1)$ thì $y$ phải lẻ. Vì $z(y + 1)$ chẵn nên từ $(2)$ suy ra $y!$ lẻ, do đó chỉ có thể $y = 1$. Thay vào các PT trên có một nghiệm $(x, y, z)$ bằng $(2, 1, 1)$.

#### Các bài luyện tập

- **Bài 5.** Chứng minh rằng không có các số nguyên $x, y, z$ nào thỏa mãn:
  $$19^x + 5^y + 1980z = 1975^{4^{30}} + 1993.$$
- **Bài 6.** Tìm nghiệm nguyên dương của mỗi phương trình sau:
  - a) $2^x + 2^y + 2^z = 2336$ với $x < y < z$.
  - b) $2^x + 2^y + 2^z = 2^t$.
  - c) $x^3 + 2y^3 = 4z^3$.
  - d) $3^x = 4y + 1$.
  - e) $x^2 + y^2 + z^2 = x^2 y^2$.

---

### Tính chẵn lẻ trong các bài toán số học khác

**Thí dụ 5.** *Chứng minh rằng một phương trình bậc hai với các hệ số đều là số nguyên lẻ thì không thể có nghiệm hữu tỉ.*

**Lời giải.** Giả sử PT $ax^2 + bx + c = 0$ với $a, b, c$ là các số nguyên lẻ có nghiệm hữu tỉ $x = \dfrac{p}{q}$ với $(p, q) = 1$. Thay giá trị của $x$ vào PT và biến đổi được $ap^2 + bpq + cq^2 = 0$ $(*)$. Từ $q$ là ước của $ap^2$ mà $(p, q) = 1$ suy ra $q$ là ước của số lẻ $a$ nên $q$ là số lẻ. Lập luận tương tự thì $p$ cũng là số lẻ, lúc đó vế trái của $(*)$ là số lẻ (theo các tính chất 1, 2, 3) mà vế phải của $(*)$ là số chẵn, mâu thuẫn. Vậy PT bậc hai trên không thể có nghiệm hữu tỉ.

Với cùng cách giải trên có thể chứng minh bài toán tổng quát như sau:

*Chứng minh rằng một phương trình bậc $n$ chẵn với các hệ số đều là số nguyên lẻ thì không thể có nghiệm hữu tỉ.*

**Thí dụ 6.** *Tìm số nguyên dương $n$ để $\dfrac{n - 37}{n + 43}$ là bình phương của một số hữu tỉ dương.*

**Hướng dẫn giải.** Giả sử $\dfrac{n - 37}{n + 43} = \left(\dfrac{q}{p}\right)^2$ với các số nguyên dương $p, q$ mà $(p, q) = 1$. Ta có $n - 37 = kq^2$ và $n + 43 = kp^2$ với số nguyên dương $k$. Từ đó $k(p - q)(p + q) = 80$ $(1)$ với $80 = 2^4 \cdot 5 \cdot 1$.

Xét hai trường hợp:

1. Trong hai số $p, q$ có một số lẻ và một số chẵn. Lúc đó $p + q$ và $p - q$ đều là lẻ, nên từ $(1)$ suy ra $p + q = 5, p - q = 1, k = 16 \Rightarrow p = 3, q = 2, n = 101$.
2. Cả hai số $p, q$ đều lẻ. Đặt $p = 2a - 1, q = 2b - 1$ với $a, b$ là các số nguyên dương. Lúc đó $(1)$ trở thành $k(a - b)(a + b - 1) = 20$, với $20 = 2^2 \cdot 5 \cdot 1$.

Chú ý rằng $a + b - 1 > a - b$, $a + b - 1$ và $a - b$ khác tính chẵn lẻ. Cho cặp số $(a - b, a + b - 1)$ lần lượt bằng $(1, 2), (1, 4), (1, 20), (5, 20), (2, 5), (4, 5)$ rồi tính $a, b, p, q, k$ ta được các nghiệm $n$ bằng $38, 47, 55, 82, 199, 398$. Bài toán có 7 nghiệm như trên.

**Thí dụ 7.** *Tìm tất cả các số nguyên tố $a, b, c$ thỏa mãn $a^b + b^a = c$.*

**Hướng dẫn giải.** Chú ý $c > 2$ và lẻ thì $a, b$ phải khác tính chẵn lẻ. Vì vai trò $a, b$ như nhau, giả sử $a$ lẻ, $b$ chẵn thì $b = 2$ nên có $a^2 + 2^a = c$. Nếu $a = 3$ thì có $3^2 + 2^3 = 17$ thỏa mãn. Nếu $a \ne 3$ thì $a^2 = 3n + 1$ với $n$ nguyên dương, $2^a = (3 - 1)^a = 3t - 1$ vì $a$ lẻ. Từ đó $c = a^2 + 2^a = 3n + 1 + 3t - 1 = 3(n + t)$ là hợp số.

Vậy bài toán có nghiệm $(a, b, c)$ bằng $(3, 2, 17)$ và $(2, 3, 17)$.

**Thí dụ 8.** *Kí hiệu $s(a)$ là số các chữ số của số nguyên dương $a$. Hỏi $n$ lấy giá trị nguyên dương nào thì $s(5^n) - s(2^n)$ là số chẵn?*

**Hướng dẫn giải.** Giả sử $2^n$ có $a$ chữ số và $5^n$ có $b$ chữ số, lúc đó $10^{a-1} < 2^n < 10^a$ và $10^{b-1} < 5^n < 10^b$. Suy ra $10^{a+b-2} < 10^n < 10^{a+b}$ nên $a + b - 2 < n < a + b \Rightarrow n = a + b - 1$. Mặt khác $s(5^n) - s(2^n)$ và $s(5^n) + s(2^n) = b + a$ có cùng tính chẵn lẻ, vì vậy để $s(5^n) - s(2^n)$ là số chẵn thì $a + b$ là số chẵn, nghĩa là $n + 1$ phải là số lẻ (tức $n$ chẵn).

#### Các bài luyện tập

- **Bài 7.** Biết các số $p = a + b^c$, $q = b + c^a$, $r = c + a^b$ đều là số nguyên tố, trong đó $a, b, c$ là các số nguyên dương. Chứng minh rằng trong ba số $p, q, r$ có ít nhất hai số bằng nhau.
- **Bài 8.** Cho các số $a = 2^n + 3^n$ và $b = 2^{n+2} + 3^{n+2}$ với $n$ là số nguyên dương. Tìm ước chung lớn nhất của $a$ và $b$.
- **Bài 9.** Chứng minh rằng $3^n + 4$ không thể là số chính phương với $n$ là số nguyên dương bất kì.
- **Bài 10.** Tìm các số nguyên dương $m, n$ lớn hơn $1$ sao cho $2^m + 3^n$ là số chính phương.
- **Bài 11.** Tìm các số nguyên dương $n$ sao cho $n^2 + 2002$ là số chính phương. *(Đề thi tuyển sinh lớp 10 chuyên ĐHKHTN, HN 2002)*
