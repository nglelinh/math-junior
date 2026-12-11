---
layout: thtt_article
title: "Khai thác thêm một bất đẳng thức quen thuộc để giải toán"
slug: "02-khai-thac-them-mot-bat-dang-thuc-quen-thuoc-de-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Trịnh Xuân Lưu (Hà Nội)"
issue: 352
month: "10"
year: 2006
magazine_pages: "1–2, tiếp 7"
pages: "1–2, tiếp 7"
lang: vi
permalink: /thtt/352/02-khai-thac-them-mot-bat-dang-thuc-quen-thuoc-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

> Thường tâm lí của các bạn học sinh khi gặp những bài toán bất đẳng thức (BĐT) hay bài toán cực trị thì cảm thấy bất an và tự hỏi: Liệu mình có làm được không? Bài viết này muốn trao đổi với các bạn cách giải một số bài toán cùng dạng mà có thể nhìn theo hướng của một BĐT quen thuộc trong chương trình phổ thông.

Trong chương trình phổ thông ta biết các bất đẳng thức cơ bản sau:

- Với hai số dương $x_1, x_2$ luôn có:

$$\frac{1}{x_1} + \frac{1}{x_2} \ge \frac{4}{x_1 + x_2}. \qquad (1)$$

- Với ba số dương $x_1, x_2, x_3$ ta có:

$$\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3} \ge \frac{9}{x_1 + x_2 + x_3}. \qquad (2)$$

- Mở rộng hơn, với $x_i > 0$ ($i = 1, 2, \dots, n$) thì:

$$\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n} \ge \frac{n^2}{x_1 + x_2 + \dots + x_n}. \qquad (3)$$

Cả ba BĐT trên đều có dấu "$=$" xảy ra khi và chỉ khi $x_i = x_j$ với mọi $i, j$ ($i \ne j$). Dễ dàng chứng minh được chúng bằng cách áp dụng BĐT Cauchy hoặc Bunhiacovski.

Tổng quát hơn, với $b_i > 0$ ($i = 1, 2, \dots, n$) thì luôn có:

$$\frac{a_1^2}{b_1} + \frac{a_2^2}{b_2} + \dots + \frac{a_n^2}{b_n} \ge \frac{(a_1 + a_2 + \dots + a_n)^2}{b_1 + b_2 + \dots + b_n}. \qquad (4)$$

Dấu "$=$" xảy ra khi và chỉ khi $\dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dots = \dfrac{a_n}{b_n}$. Bạn đọc có thể chứng minh BĐT $(4)$ bằng cách áp dụng BĐT Bunhiacovski *(xem bài «Một bất đẳng thức có nhiều ứng dụng», THTT số 328, tháng 10-2004)*.

Ta có thể áp dụng các BĐT trên để giải một số bài toán sau đây.

### Bài toán 1

*Cho $a, b, c$ là các số dương. Chứng minh rằng*

$$\frac{1}{a+3b} + \frac{1}{b+3c} + \frac{1}{c+3a} \ge \frac{1}{a+2b+c} + \frac{1}{b+2c+a} + \frac{1}{c+2a+b}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Áp dụng BĐT $(1)$ ta có:

$$\frac{1}{a+3b} + \frac{1}{b+2c+a} \ge \frac{2}{a+2b+c}; \qquad \frac{1}{b+3c} + \frac{1}{c+2a+b} \ge \frac{2}{b+2c+a}; \qquad \frac{1}{c+3a} + \frac{1}{a+2b+c} \ge \frac{2}{c+2a+b}.$$

Cộng theo từng vế ba BĐT trên, ta nhận được BĐT cần chứng minh. Dấu "$=$" xảy ra khi và chỉ khi $a + 3b = b + 2c + a$, $b + 3c = c + 2a + b$, $c + 3a = a + 2b + c \Leftrightarrow a = b = c$. $\square$

### Bài toán 2

*Chứng minh rằng nếu $a, b, c$ là các số thực dương thỏa mãn $abc = ab + bc + ca$ thì*

$$\frac{1}{a+2b+3c} + \frac{1}{2a+3b+c} + \frac{1}{3a+b+2c} < \frac{3}{16}.$$

**Lời giải.** Từ $abc = ab + bc + ca$ suy ra $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1$. Đặt $x = \dfrac{1}{a}, y = \dfrac{1}{b}, z = \dfrac{1}{c}$ thì $x + y + z = 1$. Áp dụng BĐT $(3)$ ta có:

$$a + 2b + 3c = \frac{1}{x} + \frac{2}{y} + \frac{3}{z} \ge \frac{36}{x + 2y + 3z} \Rightarrow \frac{1}{a + 2b + 3c} \le \frac{x + 2y + 3z}{36}.$$

Tương tự:

$$\frac{1}{b + 2c + 3a} \le \frac{y + 2z + 3x}{36}; \qquad \frac{1}{c + 2a + 3b} \le \frac{z + 2x + 3y}{36}.$$

Cộng theo từng vế ba BĐT trên dẫn đến:

$$\frac{1}{a+2b+3c} + \frac{1}{2a+3b+c} + \frac{1}{3a+b+2c} \le \frac{6(x+y+z)}{36} = \frac{1}{6} < \frac{3}{16}. \quad \square$$

### Bài toán 3

*Tìm giá trị nhỏ nhất của biểu thức*

$$B = \frac{a^6}{b^3+c^3} + \frac{b^6}{c^3+a^3} + \frac{c^6}{a^3+b^3},$$

*trong đó $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 1$.*

**Lời giải.** Áp dụng BĐT $(4)$ ta có:

$$B \ge \frac{(a^3 + b^3 + c^3)^2}{2(a^3 + b^3 + c^3)} = \frac{a^3 + b^3 + c^3}{2}.$$

Theo BĐT Bunhiacovski: $9(a+b+c)(a^3+b^3+c^3) \ge \bigl[3(a^2+b^2+c^2)\bigr]^2 \ge (a+b+c)^4$, suy ra $a^3 + b^3 + c^3 \ge \dfrac{1}{9} \Rightarrow B \ge \dfrac{1}{18}$. Vậy giá trị nhỏ nhất của $B$ bằng $\dfrac{1}{18}$ đạt được khi $a = b = c = \dfrac{1}{3}$. $\square$

### Bài toán 4

*Cho $a, b, c$ là ba số dương thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{1}{a^3(b+c)} + \frac{1}{b^3(c+a)} + \frac{1}{c^3(a+b)} \ge \frac{3}{2}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Biến đổi vế trái của BĐT trên và áp dụng BĐT $(4)$ ta có:

$$\frac{\frac{1}{a^2}}{ab+ac} + \frac{\frac{1}{b^2}}{bc+ba} + \frac{\frac{1}{c^2}}{ca+cb} = \frac{\frac{1}{a^2}}{\frac{1}{c}+\frac{1}{b}} + \frac{\frac{1}{b^2}}{\frac{1}{a}+\frac{1}{c}} + \frac{\frac{1}{c^2}}{\frac{1}{b}+\frac{1}{a}} \ge \frac{\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right)^2}{2\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right)} = \frac{1}{2}\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right).$$

Mặt khác, theo BĐT Cauchy: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 3\sqrt[3]{\dfrac{1}{abc}} = 3$. Từ đó ta suy ra BĐT cần chứng minh. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

### Bài toán 5

*Chứng minh rằng*

$$\frac{2x}{x^6+y^4} + \frac{2y}{y^6+z^4} + \frac{2z}{z^6+x^4} \le \frac{1}{x^4} + \frac{1}{y^4} + \frac{1}{z^4}$$

*với $x, y, z$ là các số dương. Đẳng thức xảy ra khi nào?*

**Lời giải.** Áp dụng BĐT $(4)$, ta có:

$$\frac{1}{x^4} + \frac{1}{y^4} = \frac{x^2}{x^6} + \frac{1}{y^4} \ge \frac{(x+1)^2}{x^6+y^4} \ge \frac{4x}{x^6+y^4}.$$

Tương tự, ta cũng có $\dfrac{1}{y^4} + \dfrac{1}{z^4} \ge \dfrac{4y}{y^6+z^4}$; $\dfrac{1}{z^4} + \dfrac{1}{x^4} \ge \dfrac{4z}{z^6+x^4}$. Cộng theo từng vế ba BĐT trên ta được BĐT cần chứng minh. Dấu "$=$" xảy ra khi và chỉ khi $x = y = z = 1$. $\square$

### Bài tập luyện tập

**Bài 1.** Cho hai số dương $x, y$ thỏa mãn $x + y = 6$. Tìm giá trị nhỏ nhất của $A = \dfrac{2}{x} + \dfrac{3}{y}$.

**Bài 2.** Chứng minh rằng $\dfrac{a^2}{b} + \dfrac{b^2}{c} + \dfrac{c^2}{a} \ge a + b + c$ với $a, b, c$ là các số thực dương.

**Bài 3.** Cho các số thực dương $x, y, z, t$ thỏa mãn $xyzt = 1$. Chứng minh rằng

$$\frac{1}{x^3(yz+zt+ty)} + \frac{1}{y^3(xz+zt+tx)} + \frac{1}{z^3(xt+ty+yx)} + \frac{1}{t^3(xy+yz+zx)} \ge \frac{4}{3}.$$

Đẳng thức xảy ra khi nào?

**Bài 4.** Tìm giá trị nhỏ nhất của biểu thức

$$\frac{a^8}{(a^2+b^2)^2} + \frac{b^8}{(b^2+c^2)^2} + \frac{c^8}{(c^2+a^2)^2},$$

trong đó $a, b, c$ là các số thực dương thỏa mãn điều kiện $ab + bc + ca = 1$.

**Bài 5.** Cho $x, y, z$ là các số dương thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 4$. Chứng minh rằng

$$\frac{1}{2x+y+z} + \frac{1}{x+2y+z} + \frac{1}{x+y+2z} \le 1.$$
