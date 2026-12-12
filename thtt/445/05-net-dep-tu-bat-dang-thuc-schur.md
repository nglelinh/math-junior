---
layout: thtt_article
title: "Nét đẹp từ bất đẳng thức Schur"
slug: "05-net-dep-tu-bat-dang-thuc-schur"
section: "Phương pháp giải toán"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 445
month: "07"
year: 2014
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/445/05-net-dep-tu-bat-dang-thuc-schur/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/photos/header-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Trên tạp chí TH&amp;TT số 348, tháng 6 năm 2006, tác giả *Trần Xuân Đáng*, giáo viên trường THPT chuyên Lê Hồng Phong, Nam Định đã giới thiệu cho bạn đọc bất đẳng thức Schur và một số ứng dụng. Trong bài viết này, chúng tôi xin mời các bạn tiếp tục khai thác những kết quả đẹp của bất đẳng thức này.

**Trước hết xin nhắc lại bất đẳng thức Schur:** *Cho $a, b, c$ là các số thực không âm và $r$ là số thực dương. Khi đó:*

$$a^r(a - b)(a - c) + b^r(b - c)(b - a) + c^r(c - a)(c - b) \ge 0.$$

*Đẳng thức xảy ra khi và chỉ khi $a = b = c$ hoặc hai trong ba số bằng nhau, số còn lại bằng $0$.*

Bất đẳng thức Schur là một trong những bất đẳng thức có nhiều ứng dụng cho lớp các bất đẳng thức đồng bậc ba biến. Tuy hình thức tương đối phức tạp nhưng bất đẳng thức Schur lại có một cách chứng minh vô cùng đơn giản và đẹp đẽ như sau.

**Chứng minh.** Không mất tính tổng quát, giả sử $a \ge b \ge c \ge 0$. Ta có

$$a^r(a - b)(a - c) + b^r(b - c)(b - a) + c^r(c - a)(c - b) = c^r(a - c)(b - c) + (a - b)\left[a^r(a - c) - b^r(b - c)\right] \ge 0.$$

Trong nhiều trường hợp, ta thường chỉ áp dụng bất đẳng thức Schur ứng với những giá trị tương đối nhỏ của số thực dương $r$.

Nếu $r = 1$ thì ta có $a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) \ge 0$. Một dạng tương đương của trường hợp này mà ta đặc biệt quan tâm đến là bất đẳng thức sau:

$$(a + b + c)^3 + 9abc \ge 4(a + b + c)(ab + bc + ca). \tag{*}$$

Đặt $s = a + b + c$.

- Khi $s = 1$, ta nhận được kết quả:

**Bài toán 1.** *Nếu $a, b, c$ là ba số thực không âm có tổng bằng $1$ thì*

$$9abc \ge 4(ab + bc + ca) - 1. \tag{1}$$

Bất đẳng thức (1) thật sự rất có ý nghĩa. Ta để ý rằng $ab + bc + ca \le \dfrac{(a + b + c)^2}{3} = \dfrac{1}{3}$. Phối hợp với (1) ta thu được hai bất đẳng thức sau đây.

**Bài toán 2 [United Kingdom 1999].** *Cho $a, b, c$ là các số thực dương có tổng bằng $1$. Chứng minh rằng $7(ab + bc + ca) \le 2 + 9abc$.*

**Bài toán 3 [IMO 1984].** *Cho $a, b, c$ là các số thực không âm có tổng bằng $1$. Chứng minh rằng $0 \le ab + bc + ca - 2abc \le \dfrac{7}{27}$.*

Chú ý rằng với các số thực bất kì $a, b, c$ ta có đẳng thức

$$a^3 + b^3 + c^3 - 3abc = (a + b + c)\left[(a + b + c)^2 - 3(ab + bc + ca)\right]. \tag{**}$$

Do đó từ (1), ta nhận được:

**Bài toán 4.** *Cho $a, b, c$ là các số thực dương có tổng bằng $1$. Chứng minh rằng $4(a^3 + b^3 + c^3) + 15abc \ge 1$.*

**Lời giải.** Sử dụng (1) và (**), ta có:

$$4(a^3 + b^3 + c^3) + 15abc = 27abc + 4 - 12(ab + bc + ca) \ge 3\left[4(ab + bc + ca) - 1\right] + 4 - 12(ab + bc + ca) = 1.$$

Và một kết quả yếu hơn là:

**Bài toán 5 [USA 1979].** *Cho $a, b, c$ là các số thực dương có tổng bằng $1$. Chứng minh rằng $a^3 + b^3 + c^3 + 6abc \ge \dfrac{1}{4}$.*

Ngoài ra còn có một kết quả khá đẹp, đó là:

**Bài toán 6.** *Cho $a, b, c$ là các số thực dương có tổng bằng $1$. Chứng minh rằng $6(a^3 + b^3 + c^3) + 1 \ge 5(a^2 + b^2 + c^2)$.*

**Lời giải.** Sử dụng (1) và (**), ta có:

$$\begin{aligned}
6(a^3 + b^3 + c^3) + 1 &= 1 + 18abc + 6(a^2 + b^2 + c^2) - 6(ab + bc + ca) \\
&= 1 + 5(a^2 + b^2 + c^2) + 18abc + (a + b + c)^2 - 8(ab + bc + ca) \\
&= 5(a^2 + b^2 + c^2) + 2\left[9abc + 1 - 4(ab + bc + ca)\right] \ge 5(a^2 + b^2 + c^2).
\end{aligned}$$

Tuy nhiên, chưa dừng lại ở đó, BĐT (1) còn rất hữu ích cho lời giải của bài toán sau.

**Bài toán 7 [Cao Minh Quang, Problem 3533, Crux Mathematicorum].** *Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$ và $m, n$ là các số thực dương thỏa mãn $6m \ge 5n$. Chứng minh rằng*

$$\frac{ma + nbc}{b + c} + \frac{mb + nca}{c + a} + \frac{mc + nab}{a + b} \ge \frac{3m + n}{2}.$$

**Lời giải.** Sử dụng bất đẳng thức AM – GM, ta được:

$$\frac{ma + nbc}{b + c} + \frac{9(ma + nbc)(b + c)}{4} \ge 3(ma + nbc).$$

Từ đó suy ra:

$$\begin{aligned}
\frac{ma + nbc}{b + c} + \frac{mb + nca}{c + a} + \frac{mc + nab}{a + b}
&\ge 3m + 3n(ab + bc + ca) - \frac{9}{4}\left[(ma + nbc)(1 - a) + (mb + nca)(1 - b) + (mc + nab)(1 - c)\right] \\
&= \frac{3}{4}m + \frac{3}{4}\left[n(ab + bc + ca) + 3m(a^2 + b^2 + c^2) + 9nabc\right] \\
&\ge \frac{3}{4}m + \frac{3}{4}\left[n(ab + bc + ca) + 3m(1 - 2(ab + bc + ca)) + 4n(ab + bc + ca) - n\right] \\
&\ge 3m - \frac{3}{4}n + \frac{1}{4}(5n - 6m)\cdot 3(ab + bc + ca) \\
&\ge 3m - \frac{3}{4}n + \frac{1}{4}(5n - 6m)(a + b + c)^2 = \frac{3m + n}{2}.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$.

- Bây giờ, nếu cho $s = 3$, khai triển (*) và thu gọn ta nhận được:

$$3abc + 9 \ge 4(ab + bc + ca). \tag{2}$$

Với kết quả (2) ta sẽ giải quyết được bài toán khó sau.

**Bài toán 8 [Vasile Cirtoaje, Gabriel Dospinescu].** *Cho $a, b, c$ là các số thực thỏa mãn điều kiện $a^4 + b^4 + c^4 = 3$. Chứng minh rằng $(ab)^5 + (bc)^5 + (ca)^5 \le 3$.*

**Lời giải.** Áp dụng bất đẳng thức AM – GM, ta có:

$$a^4 + b^4 + 2 = a^4 + b^4 + 1 + 1 \ge 4\sqrt[4]{a^4 b^4} \ge 4ab.$$

Suy ra $4a^5 b^5 \le a^4 b^4(a^4 + b^4 + 2)$. Do đó, nếu đặt $x = a^4, y = b^4, z = c^4$ thì ta chỉ cần chứng minh

$$xy(x + y + 2) + yz(y + z + 2) + zx(z + x + 2) \le 12$$

trong đó $x, y, z$ là các số không âm có tổng bằng $3$. Ta có:

$$xy(x + y + 2) + yz(y + z + 2) + zx(z + x + 2) \le 12 \Leftrightarrow (x + y + z)(xy + yz + zx) + 2(xy + yz + zx) \le 12 + 3xyz$$
$$\Leftrightarrow 5(xy + yz + zx) \le 12 + 3xyz.$$

Từ (2) và chú ý rằng $xy + yz + zx \le 3$, ta suy ra $5(xy + yz + zx) \le 12 + 3xyz$.

- Trong trường hợp tổng quát $s \ge 0$, (*) có dạng:

$$9abc \ge 4s(ab + bc + ca) - s^3. \tag{3}$$

Kết quả này cho ta một lời giải đẹp đối với bất đẳng thức hay sau đây.

**Bài toán 9 [Darij Grinberg].** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng $a^2 + b^2 + c^2 + 2abc + 1 \ge 2(ab + bc + ca)$.*

**Lời giải.** BĐT cần chứng minh tương đương với $(a + b + c)^2 + 2abc + 1 \ge 4(ab + bc + ca) \Leftrightarrow 2abc + 1 \ge 4(ab + bc + ca) - s^2$ với $s = a + b + c$. Tuy nhiên, từ (3) ta có $\dfrac{9}{s}abc \ge 4(ab + bc + ca) - s^2$.

Do đó, ta chỉ cần chứng minh $2abc + 1 \ge \dfrac{9}{s}abc$ hay $\left(\dfrac{9}{s} - 2\right)abc \le 1$.

Nếu $s \ge \dfrac{9}{2}$ thì hiển nhiên bất đẳng thức đúng. Ngược lại, áp dụng bất đẳng thức AM – GM, ta được:

$$\left(\frac{9}{s} - 2\right)abc \le \frac{9 - 2s}{s} \cdot \frac{s^3}{27} \le \frac{1}{27}\left(\frac{s + s + (9 - 2s)}{3}\right)^3 = 1.$$

Nếu khéo léo vận dụng đẳng thức (**), ta sẽ có bài toán sau.

**Bài toán 10 [Cao Minh Quang].** *Cho $a, b, c$ là các số thực không âm thỏa mãn điều kiện $ab + bc + ca = 1$. Chứng minh rằng $a^3 + b^3 + c^3 + 6abc \ge a + b + c$.*

**Lời giải.** Với $s = a + b + c$, ta có:

$$\begin{aligned}
a^3 + b^3 + c^3 + 6abc &= 9abc + s(a^2 + b^2 + c^2 - ab - bc - ca) \\
&\ge 4s - s^3 + (a^2 + b^2 + c^2)s - s \\
&= s(3 - s^2 + a^2 + b^2 + c^2) = s.
\end{aligned}$$

Bài toán (*) sẽ còn rất nhiều ứng dụng. Chúc các bạn sẽ tiếp tục khám phá thêm những thú vị của kết quả đẹp này thông qua các bài tập sau.

## Bài tập

1. *[Cao Minh Quang]* Cho $a, b, c$ là các số thực dương có tổng bằng $1$. Chứng minh rằng $3(a^3 + b^3 + c^3) + 5(ab + bc + ca) \ge 2$.
2. *[Vasile Cirtoaje]* Cho $a, b, c$ là các số thực không âm thỏa mãn điều kiện $a^3 + b^3 + c^3 = 3$. Chứng minh rằng $(ab)^4 + (bc)^4 + (ca)^4 \le 3$.
3. *[Edward T.H. Wang]* Cho $a, b, c$ là các số thực không âm có tổng bằng $1$. Chứng minh rằng $ab + bc + ca \le a^3 + b^3 + c^3 + 6abc \le a^2 + b^2 + c^2 \le 2(a^3 + b^3 + c^3) + 3abc$.
4. *[Poland 2005]* Cho $a, b, c$ là các số thực không âm thỏa mãn điều kiện $ab + bc + ca = 3$. Chứng minh rằng $a^3 + b^3 + c^3 + 6abc \ge 9$.
5. Cho $a, b, c$ là các số thực không âm có tổng bằng $2$. Chứng minh rằng $27(a^2 + b^2 + c^2) + 54abc \ge 52$.
6. Cho $a, b, c$ là các số thực không âm có tổng bằng $3$. Chứng minh rằng $a^2 + b^2 + c^2 + abc \ge 4$.
7. Cho $a, b, c$ là các số thực dương thỏa mãn $abc = 1$. Chứng minh rằng $2(a^2 + b^2 + c^2) + 12 \ge 3(a + b + c) + 3(ab + bc + ca)$.
8. *[Olympic 30/4]* Cho $a, b, c$ là các số thực không âm có tổng bằng $1$. Chứng minh rằng $2(a^3 + b^3 + c^3) + 3(a^2 + b^2 + c^2) + 12abc \ge \dfrac{5}{3}$.
9. *[APMO 2004]* Cho $a, b, c$ là các số thực không âm. Chứng minh rằng $(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca)$.
