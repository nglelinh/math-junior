---
layout: thtt_article
title: "Một kiểu đổi biến có nhiều ứng dụng"
slug: "07-mot-kieu-doi-bien-co-nhieu-ung-dung"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Dũng (GV K22, Học viện Kĩ thuật Quân sự, Hà Nội) – Võ Quốc Bá Cẩn (SV K32, ĐH Y Dược Cần Thơ)"
issue: 399
month: "09"
year: 2010
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/399/07-mot-kieu-doi-bien-co-nhieu-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/photos/header-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

### I. Đặt vấn đề

Các bài toán bất đẳng thức (BĐT) ba biến có điều kiện liên quan tới tích (tích ba biến là một hằng số) thường rất khó xử lí trực tiếp. Bài viết này chúng tôi muốn chia sẻ cùng bạn đọc ba phép đổi biến đơn giản nhưng có thể giúp ta giải được một lớp các bài toán dạng này. Đây là ba phép đổi biến hữu ích mà khi sử dụng chúng, ta có thể giải được các bài toán khó về BĐT.

### II. Giới thiệu về ba phép đổi biến

Với ba số thực khác không $x, y, z$ thỏa mãn $xyz = k^3$, ta có:

a) Tồn tại các số thực khác không $a, b, c$ sao cho $x = \dfrac{ka^2}{bc}$, $y = \dfrac{kb^2}{ca}$, $z = \dfrac{kc^2}{ab}$.

b) Tồn tại các số thực khác không $m, n, p$ sao cho $x = \dfrac{knp}{m^2}$, $y = \dfrac{kpm}{n^2}$, $z = \dfrac{kmn}{p^2}$.

c) Tồn tại các số thực khác không $u, v, w$ sao cho $x = \dfrac{ku}{v}$, $y = \dfrac{kv}{w}$, $z = \dfrac{kw}{u}$.

**Chứng minh.**

a) Chọn $a = \sqrt[3]{x}$, $b = \sqrt[3]{y}$ và $c = \sqrt[3]{z}$ thì ta có

$$\frac{ka^2}{bc} = \frac{k\sqrt[3]{x^2}}{\sqrt[3]{yz}} = \frac{kx}{\sqrt[3]{xyz}} = \frac{kx}{\sqrt[3]{k^3}} = x.$$

Tương tự, ta cũng có $y = \dfrac{kb^2}{ca}$ và $z = \dfrac{kc^2}{ab}$.

b) Chọn $m = \dfrac{1}{a}$, $n = \dfrac{1}{b}$ và $p = \dfrac{1}{c}$.

c) Chọn $u = \dfrac{a}{c}$, $v = \dfrac{b}{a}$ và $w = \dfrac{c}{b}$.

Ý tưởng của ba phép đổi biến này đơn giản là thế nhưng ứng dụng của chúng trong giải toán thật không hề nhỏ chút nào. Chúng ta sẽ cùng đến với một số thí dụ để minh chứng cho điều này.

### III. Một số thí dụ áp dụng

**Thí dụ 1.** *Với $x, y, z$ là ba số thực thỏa mãn $xyz = 1$. Chứng minh rằng*

$$\frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} + \frac{1}{(1 + z)^2} \ge \frac{3}{4}.$$

**Chứng minh.** Từ giả thiết có $k = 1$. Do đó theo b), ta thấy tồn tại các số thực khác không $m, n, p$ sao cho $x = \dfrac{np}{m^2}$, $y = \dfrac{pm}{n^2}$ và $z = \dfrac{mn}{p^2}$. Thay vào BĐT đã cho, nó được viết lại thành

$$\frac{m^4}{(m^2 + np)^2} + \frac{n^4}{(n^2 + pm)^2} + \frac{p^4}{(p^2 + mn)^2} \ge \frac{3}{4}.$$

Sử dụng BĐT Cauchy–Schwarz, ta có $(m^2 + np)^2 \le (m^2 + n^2)(m^2 + p^2)$. Từ đó có thể đưa bài toán về chứng minh BĐT mạnh hơn là

$$\frac{m^4}{(m^2 + n^2)(m^2 + p^2)} + \frac{n^4}{(n^2 + p^2)(n^2 + m^2)} + \frac{p^4}{(p^2 + m^2)(p^2 + n^2)} \ge \frac{3}{4}.$$

Quy đồng mẫu số và thu gọn, ta viết BĐT này dưới dạng

$$m^2 n^2(m^2 + n^2) + n^2 p^2(n^2 + p^2) + p^2 m^2(p^2 + m^2) \ge 6m^2 n^2 p^2.$$

Ta thấy BĐT cuối đúng theo BĐT AM–GM. Bài toán được chứng minh xong. $\square$

*Nhận xét.* Sử dụng phép đặt ẩn ở c), ta có thể viết được BĐT đã cho dưới dạng

$$\left(\frac{v}{u + v}\right)^2 + \left(\frac{w}{v + w}\right)^2 + \left(\frac{u}{w + u}\right)^2 \ge \frac{3}{4}.$$

Trong trường hợp $u, v, w$ là các số dương, ta có thể sử dụng BĐT AM–GM như sau:

$$\left(\frac{v}{u + v}\right)^3 + \left(\frac{v}{u + v}\right)^3 + \frac{1}{8} \ge \frac{3}{2}\left(\frac{v}{u + v}\right)^2.$$

Từ đó, suy ra

$$\left(\frac{v}{u + v}\right)^3 + \left(\frac{w}{v + w}\right)^3 + \left(\frac{u}{w + u}\right)^3 \ge \frac{3}{8}.$$

Có thể thấy rằng kết quả này tương đương với bài BĐT trong Kì thi chọn Đội tuyển Việt Nam dự thi Olympic Toán học Quốc tế năm 2005. $\square$

**Thí dụ 2.** *Cho $x, y, z$ là các số thực thỏa mãn $xyz = 8$. Chứng minh rằng*

$$\frac{x^2}{x^2 + 2x + 4} + \frac{y^2}{y^2 + 2y + 4} + \frac{z^2}{z^2 + 2z + 4} \ge 1.$$

**Chứng minh.** Ta có $k = 2$, theo a) có thể đặt $x = \dfrac{2a^2}{bc}$, $y = \dfrac{2b^2}{ca}$ và $z = \dfrac{2c^2}{ab}$.

Thay vào BĐT đã cho và viết nó dưới dạng

$$P = \frac{a^4}{a^4 + a^2 bc + b^2 c^2} + \frac{b^4}{b^4 + b^2 ca + c^2 a^2} + \frac{c^4}{c^4 + c^2 ab + a^2 b^2} \ge 1.$$

Áp dụng BĐT Cauchy–Schwarz, ta có

$$P \ge \frac{(a^2 + b^2 + c^2)^2}{(a^4 + b^4 + c^4) + abc(a + b + c) + (a^2 b^2 + b^2 c^2 + c^2 a^2)}.$$

Vậy chỉ cần chứng minh BĐT

$$(a^2 + b^2 + c^2)^2 \ge a^4 + b^4 + c^4 + abc(a + b + c) + a^2 b^2 + b^2 c^2 + c^2 a^2 \qquad (*)$$

Thật vậy:

$$(*) \Leftrightarrow a^2 b^2 + b^2 c^2 + c^2 a^2 \ge abc(a + b + c) \Leftrightarrow (ab - ac)^2 + (bc - ba)^2 + (ca - cb)^2 \ge 0$$

(luôn đúng), (đpcm). $\square$

**Thí dụ 3 (IMO 2000).** *Cho $x, y, z$ là các số dương thỏa mãn $xyz = 1$. Chứng minh rằng*

$$\left(x + \frac{1}{y} - 1\right)\left(y + \frac{1}{z} - 1\right)\left(z + \frac{1}{x} - 1\right) \le 1.$$

**Chứng minh.** Đặt $x = \dfrac{u}{v}$, $y = \dfrac{v}{w}$ và $z = \dfrac{w}{u}$ với $u, v, w$ là các số dương, BĐT cần chứng minh được đưa về

$$\left(\frac{u}{v} + \frac{w}{v} - 1\right)\left(\frac{v}{w} + \frac{u}{w} - 1\right)\left(\frac{w}{u} + \frac{v}{u} - 1\right) \le 1 \Leftrightarrow uvw \ge (u + v - w)(v + w - u)(w + u - v).$$

Đây là một kết quả quen thuộc. $\square$

**Thí dụ 4.** *Cho các số thực dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng*

$$\frac{1}{\sqrt{1 + 8x}} + \frac{1}{\sqrt{1 + 8y}} + \frac{1}{\sqrt{1 + 8z}} \ge 1.$$

**Chứng minh.** Đặt $x = \dfrac{np}{m^2}$, $y = \dfrac{pm}{n^2}$ và $z = \dfrac{mn}{p^2}$ với $m, n, p$ là các số dương. BĐT cần chứng minh trở thành

$$\frac{m}{\sqrt{m^2 + 8np}} + \frac{n}{\sqrt{n^2 + 8pm}} + \frac{p}{\sqrt{p^2 + 8mn}} \ge 1.$$

Để chứng minh BĐT này, rõ ràng ý tưởng tự nhiên nhất chính là tìm cách khử đi các căn thức. Muốn vậy, viết lại vế trái rồi sử dụng BĐT Cauchy–Schwarz ta được

$$\frac{m^2}{m\sqrt{m^2 + 8np}} + \frac{n^2}{n\sqrt{n^2 + 8pm}} + \frac{p^2}{p\sqrt{p^2 + 8mn}} \ge \frac{(m + n + p)^2}{m\sqrt{m^2 + 8np} + n\sqrt{n^2 + 8pm} + p\sqrt{p^2 + 8mn}},$$

và

$$m\sqrt{m^2 + 8np} + n\sqrt{n^2 + 8pm} + p\sqrt{p^2 + 8mn} \le \sqrt{(m + n + p)(m^3 + 8mnp + n^3 + 8mnp + p^3 + 8mnp)}.$$

Nên

$$\frac{m}{\sqrt{m^2 + 8np}} + \frac{n}{\sqrt{n^2 + 8pm}} + \frac{p}{\sqrt{p^2 + 8mn}} \ge \sqrt{\frac{(m + n + p)^3}{m^3 + n^3 + p^3 + 24mnp}}.$$

Như thế, chỉ cần chứng minh

$$(m + n + p)^3 \ge m^3 + n^3 + p^3 + 24mnp \Leftrightarrow m(n - p)^2 + n(p - m)^2 + p(m - n)^2 \ge 0$$

(BĐT này luôn đúng), (đpcm). $\square$

**Thí dụ 5 (IMO 2008).** *Cho $x, y, z$ là các số thực khác $1$ thỏa mãn $xyz = 1$. Chứng minh rằng*

$$\left(\frac{x}{x - 1}\right)^2 + \left(\frac{y}{y - 1}\right)^2 + \left(\frac{z}{z - 1}\right)^2 \ge 1.$$

**Chứng minh.** Đặt $x = \dfrac{a^2}{bc}$, $y = \dfrac{b^2}{ca}$ và $z = \dfrac{c^2}{ab}$. Khi đó BĐT cần chứng minh trở thành

$$\frac{a^4}{(a^2 - bc)^2} + \frac{b^4}{(b^2 - ca)^2} + \frac{c^4}{(c^2 - ab)^2} \ge 1.$$

Đến đây, sử dụng BĐT Cauchy–Schwarz, ta được

$$\frac{a^4}{(a^2 - bc)^2} + \frac{b^4}{(b^2 - ca)^2} + \frac{c^4}{(c^2 - ab)^2} \ge \frac{(a^2 + b^2 + c^2)^2}{(a^2 - bc)^2 + (b^2 - ca)^2 + (c^2 - ab)^2}.$$

Ta thấy BĐT

$$(a^2 + b^2 + c^2)^2 \ge (a^2 - bc)^2 + (b^2 - ca)^2 + (c^2 - ab)^2 \Leftrightarrow (bc + ca + ab)^2 \ge 0 \quad (\text{luôn đúng}).$$

Vậy bài toán được chứng minh xong. $\square$

*Nhận xét.* Ta cũng có thể sử dụng phép đặt c) để giải bài toán này.

### IV. Lời kết

Qua những thí dụ ở trên, chúng ta có thể thấy được phạm vi ứng dụng của ba phép đổi biến a), b), c) là rất rộng. Chúng rất thích hợp để sử dụng giải toán bất đẳng thức trong các kì thi chọn học sinh giỏi. Ngoài ra, ta cũng có thể tổng quát chúng để có thể giải được các bài toán có nhiều biến số hơn. Chúng tôi sẽ nói rõ hơn về vấn đề này vào một dịp khác. Cuối cùng, xin được nêu ra một số bài tập để các bạn rèn luyện thêm.

### V. Bài tập

1. Cho các số thực dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh các BĐT sau:
   a) $\dfrac{1}{1 + (1 + x)^3} + \dfrac{1}{1 + (1 + y)^3} + \dfrac{1}{1 + (1 + z)^3} \ge \dfrac{1}{3}$;
   b) $\dfrac{x + 3}{(x + 1)^2} + \dfrac{y + 3}{(y + 1)^2} + \dfrac{z + 3}{(z + 1)^2} \ge 3$ *(UK 2005)*;
   c) $\dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} + \dfrac{1}{(1 + z)^2} + \dfrac{2}{(1 + x)(1 + y)(1 + z)} \ge 1$;
   d) $\dfrac{1}{\sqrt{4x^2 + x + 4}} + \dfrac{1}{\sqrt{4y^2 + y + 4}} + \dfrac{1}{\sqrt{4z^2 + z + 4}} \le 1$.

2. Cho $x, y, z$ là các số dương thỏa mãn $xyz = 27$. Chứng minh rằng

$$\frac{1}{\sqrt{x^2 + 21x + 9}} + \frac{1}{\sqrt{y^2 + 21y + 9}} + \frac{1}{\sqrt{z^2 + 21z + 9}} \ge \frac{1}{3}.$$

3. Cho $x, y, z$ là các số dương thỏa mãn $xyz = 8$. Chứng minh rằng

$$\frac{x^2}{\sqrt{(x^3 + 1)(y^3 + 1)}} + \frac{y^2}{\sqrt{(y^3 + 1)(z^3 + 1)}} + \frac{z^2}{\sqrt{(z^3 + 1)(x^3 + 1)}} \ge \frac{4}{3}. \qquad (\text{APMO 2005})$$
