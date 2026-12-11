---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/108 – Bài 10/108)"
slug: "03-giai-bai-ky-truoc-108"
section: "Giải bài kỳ trước"
author: "Ban Biên tập"
issue: 111
month: "11–12"
year: 1979
magazine_pages: "6–10"
lang: vi
permalink: /thtt/111/03-giai-bai-ky-truoc-108/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước — Toán học và Tuổi trẻ Số 111">
</figure>

### Bài 1/108

*Các số nguyên $a, b, m, n$ ($m \neq n$) thỏa mãn các tính chất sau đây: phương trình $x^2 + ax + b = 0$ có nghiệm nguyên,*

$$(m^2 + am + b)(n^2 + an + b) = 1.$$

*Chứng minh rằng:*

$$a + 4b = (m + n)(m + n - 1).$$

**Lời giải** *(của Đàm Quyết Thắng – 4E, khoa Toán Đại học Sư phạm Hà Nội 1).*

Từ các tính chất của các số $a, b, m, n$ dễ chứng minh được rằng:

Nếu $a = 0$ thì $b = 0$ và nếu $b = 0$ thì $a = 0$; trong cả hai trường hợp $m$ và $n$ nhận hai giá trị $1$ và $-1$ và đẳng thức cần chứng minh được nghiệm đúng.

Bây giờ giả sử $a$ và $b$ khác $0$.

Phương trình $x^2 + ax + b = 0$ có nghiệm nguyên nên biệt số của nó là số chính phương:

$$a^2 - 4b = k^2.$$

Song vì các số chính phương khác $0$ không thể hơn kém nhau $4$ nên $k = 0$, tức là:

$$a^2 = 4b \qquad (1)$$

Từ giả thiết $(m^2 + am + b)(n^2 + an + b) = 1$ suy ra hai thừa số ở vế trái hoặc cùng bằng $1$, hoặc cùng bằng $-1$ (vì là hai số nguyên), nên ta có:

$$\text{(I)}\quad \begin{cases} m^2 + am + b - 1 = 0 \\ n^2 + an + b - 1 = 0 \end{cases} \qquad \text{hoặc} \qquad \text{(II)}\quad \begin{cases} m^2 + am + b + 1 = 0 \\ n^2 + an + b + 1 = 0. \end{cases}$$

Xét (I): Vì $m \neq n$ nên $m$ và $n$ là hai nghiệm của phương trình:

$$x^2 + ax + b - 1 = 0$$

(biệt số của phương trình này bằng $4$). Theo định lý Vi-ét ta có:

$$m + n = -a \qquad (2)$$

Từ đó (1) và (2) ta có:

$$a + 4b = a + a^2 = -(m + n) + (m + n)^2 = (m + n)(m + n - 1) \qquad (\text{đ.p.c.m.}).$$

Trường hợp (II) không xảy ra vì phương trình $x^2 + ax + b + 1 = 0$ có biệt số $\Delta = a^2 - 4(b + 1) = a^2 - 4b - 4 = -4 < 0$.

---

### Bài 2/108

*Cho $n$ là một số tự nhiên lớn hơn $1$. Chứng minh bất đẳng thức:*

$$\frac{3 \cdot 7 \cdots (2^n - 1)}{2 \cdot 4 \cdots 2^{n-1}} < \left(2 - \frac{2}{n} + \frac{1}{n \cdot 2^{n-1}}\right)^n.$$

**Lời giải** *(của nhiều bạn).*

Ta có:

$$\begin{aligned}
A &= \frac{3 \cdot 7 \cdots (2^n - 1)}{2 \cdot 4 \cdots 2^{n-1}} = 2^n \cdot \frac{1}{2} \cdot \frac{3}{4} \cdot \frac{7}{8} \cdots \frac{2^n - 1}{2^n} \\
&= 2^n\left(1 - \frac{1}{2}\right)\left(1 - \frac{1}{4}\right)\cdots\left(1 - \frac{1}{2^n}\right).
\end{aligned}$$

Áp dụng bất đẳng thức Côsi cho các số dương $(1 - 1/2), (1 - 1/4), \dots, (1 - 1/2^n)$, ta có:

$$\begin{aligned}
A &< 2^n \left[\frac{(1 - 1/2) + (1 - 1/4) + \dots + (1 - 1/2^n)}{n}\right]^n \\
&= 2^n \left[\frac{n - (1/2 + 1/4 + \dots + 1/2^n)}{n}\right]^n \\
&= 2^n \left(1 - \frac{1 - 1/2^n}{n}\right)^n \\
&= \left(2 - \frac{2}{n} + \frac{1}{n \cdot 2^{n-1}}\right)^n \qquad (\text{đ.p.c.m.}).
\end{aligned}$$

---

### Bài 3/108

*Chứng minh rằng tất cả các nghiệm $x$ của phương trình:*

$$22\cos x + 6194 = x$$

*đều thỏa mãn:*

$$1964 < \frac{x}{\pi} < 1979.$$

*Hãy tính số nghiệm của phương trình trên.*

**Lời giải.** Ta viết phương trình về dạng:

$$\cos x = \frac{x}{22} - \frac{3097}{11}.$$

Số các nghiệm của phương trình bằng số giao điểm của hai đồ thị hai hàm số:

$$\begin{aligned}
y_1 &= \cos x && (1) \\
y_2 &= \frac{x}{22} - \frac{3097}{11} && (2)
\end{aligned}$$

Ta có khi $x = 6172$ thì $y_2 = -1$ và khi $x = 6216$ thì $y_2 = 1$. Vậy đường thẳng có phương trình (2) đi qua hai điểm $M_1(6172, -1)$ và $M_2(6216, 1)$. Mặt khác ta có:

$$\begin{aligned}
1964\pi &< 6172 < 1965\pi \\
1978\pi &< 6216 < 1979\pi
\end{aligned}$$

Do $-1 \le \cos x \le 1$ với mọi $x$ nên $y_1$ và $y_2$ chỉ cắt nhau trong khoảng $(1964\pi, 1979\pi)$. Nếu chia khoảng đó ra thành $15$ khoảng có độ dài bằng $\pi$ thì trong mỗi khoảng nhỏ đó có một và chỉ một điểm $y_1$ và $y_2$ cắt nhau. Vậy phương trình đã cho có $15$ nghiệm và tất cả các nghiệm đều thỏa mãn:

$$1964\pi < x < 1979\pi,$$

tức là:

$$1964 < \frac{x}{\pi} < 1979.$$

*Các bạn: Ngô Duy Ninh (12C Quang Trung, Qui Nhơn), Nguyễn Quốc Quân (phường 3, thị xã Bến Tre) có lời giải tốt.*

---

### Bài 4/108

*Cho $0 < \alpha < \pi/2$. Chứng minh rằng:*

$$(\cos\alpha + \sin\alpha - 1)\sin\frac{\alpha}{2} < \frac{2\sqrt{3}}{9}.$$

**Lời giải.** Nhiều bạn đã chứng minh bất đẳng thức mạnh hơn:

$$(\cos\alpha + \sin\alpha - 1)\sin\frac{\alpha}{2} < \frac{2 - \sqrt{2}}{2}$$

$$\left(\frac{2 - \sqrt{2}}{2} < \frac{2 - 1{,}4}{2} = 0{,}3 < \frac{3{,}4}{9} < \frac{2\sqrt{3}}{9}\right).$$

Cách chứng minh như sau:

$$\cos\alpha + \sin\alpha = \sqrt{2}\sin\left(\alpha + \frac{\pi}{4}\right) \le \sqrt{2}.$$

Do $0 < \alpha < \pi/2$ nên $\cos\alpha + \sin\alpha > 1$. Vậy:

$$0 < \cos\alpha + \sin\alpha - 1 < \sqrt{2} - 1 \qquad (1)$$

Mặt khác:

$$\sin\frac{\alpha}{2} < \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2} \qquad (2)$$

Từ (1) và (2) ta có:

$$(\cos\alpha + \sin\alpha - 1)\sin\frac{\alpha}{2} < (\sqrt{2} - 1)\cdot\frac{\sqrt{2}}{2} = \frac{2 - \sqrt{2}}{2} \qquad (\text{đ.p.c.m.}).$$

---

### Bài 5/108

*Giả sử $O$ là tâm và $r$ là bán kính đường tròn nội tiếp tam giác $ABC$. Gọi $R, R_1, R_2, R_3$ tương ứng là bán kính các đường tròn ngoại tiếp các tam giác $ABC, OBC, OCA, OAB$. Chứng minh hệ thức:*

$$R_1R_2R_3 = 2R^2 r.$$

**Lời giải** *(của Nguyễn Ngọc Khánh – 9C Đoàn Kết, Hà Nội).*

Ta có:

$$\widehat{BOC} = 90^\circ + \frac{A}{2}, \qquad \widehat{COA} = 90^\circ + \frac{B}{2}, \qquad \widehat{AOB} = 90^\circ + \frac{C}{2}.$$

Do đó nếu gọi $a, b, c$ là ba cạnh của tam giác $ABC$ như hình vẽ thì:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/figures/fig-03-b5.svg' | relative_url }}" alt="Hình minh họa Bài 5/108: Tam giác ABC với tâm đường tròn nội tiếp O và bán kính r">
</figure>

$$\begin{aligned}
a &= 2R_1\sin\left(90^\circ + \frac{A}{2}\right) = 2R_1\cos\frac{A}{2}, \\
b &= 2R_2\cos\frac{B}{2}, \\
c &= 2R_3\cos\frac{C}{2}.
\end{aligned}$$

Vậy:

$$abc = 8R_1R_2R_3\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.$$

Từ đó:

$$R_1R_2R_3 = \frac{abc}{8\cos(A/2)\cos(B/2)\cos(C/2)} \qquad (*)$$

Từ định lý hàm số cosin ta có:

$$\frac{b^2 + c^2 - a^2}{2bc} = \cos A = 2\cos^2\frac{A}{2} - 1.$$

Vậy:

$$2\cos^2\frac{A}{2} = \frac{b^2 + c^2 - a^2 + 2bc}{2bc} = \frac{(b + c)^2 - a^2}{2bc} = \frac{(b + c + a)(b + c - a)}{2bc}.$$

Từ đó:

$$\cos\frac{A}{2} = \sqrt{\frac{p(p - a)}{bc}}$$

($p$ là nửa chu vi của tam giác $ABC$). Tương tự:

$$\cos\frac{B}{2} = \sqrt{\frac{p(p - b)}{ca}}, \qquad \cos\frac{C}{2} = \sqrt{\frac{p(p - c)}{ab}}.$$

Thay vào $(*)$ ta được:

$$R_1R_2R_3 = abc : \frac{8pS}{abc} = \frac{a^2b^2c^2}{8pS} \qquad (1)$$

Mặt khác:

$$2R^2 r = 2\left(\frac{abc}{4S}\right)^2 \cdot \frac{S}{p} = \frac{a^2b^2c^2}{8pS} \qquad (2)$$

Từ (1) và (2) suy ra điều phải chứng minh.

---

### Bài 6/108

*Trong tam giác $ABC$ có $\cot(A/2), \cot(B/2), \cot(C/2)$ lập thành cấp số cộng.*

*a) Chứng minh rằng độ dài các cạnh của tam giác lập thành cấp số cộng.*

*b) Tìm góc lớn nhất của tam giác biết $\cot(A/2), \cot(B/2), \cot(C/2)$ là ba số nguyên liên tiếp.*

**Lời giải** *(của Ngô Duy Ninh – 12C Quang Trung, Qui Nhơn; Nguyễn Thanh Nhã – 11C8 Lê Hồng Phong, T.P. Hồ Chí Minh).*

a) Ta đã biết:

$$r = (p - a)\tan\frac{A}{2} = (p - b)\tan\frac{B}{2} = (p - c)\tan\frac{C}{2}.$$

Từ đó:

$$\cot\frac{A}{2} = \frac{p - a}{r}, \qquad \cot\frac{B}{2} = \frac{p - b}{r}, \qquad \cot\frac{C}{2} = \frac{p - c}{r}.$$

Theo giả thiết:

$$2\cot\frac{B}{2} = \cot\frac{A}{2} + \cot\frac{C}{2},$$

do đó:

$$2(p - b) = (p - a) + (p - c) \quad \text{hay} \quad 2b = a + c.$$

Đẳng thức trên chứng tỏ $a, b, c$ lập thành cấp số cộng.

b) Từ $2\cot(B/2) = \cot(A/2) + \cot(C/2)$ suy ra:

$$2\tan\frac{A + C}{2} = \frac{1}{\tan(A/2)} + \frac{1}{\tan(C/2)},$$

hay:

$$2\frac{\tan(A/2) + \tan(C/2)}{1 - \tan(A/2)\tan(C/2)} = \frac{\tan(A/2) + \tan(C/2)}{\tan(A/2)\tan(C/2)}.$$

Chia cả hai vế cho $\tan(A/2) + \tan(C/2)$ ta được:

$$2\tan\frac{A}{2}\tan\frac{C}{2} = 1 - \tan\frac{A}{2}\tan\frac{C}{2} \quad \text{hay} \quad 3\tan\frac{A}{2}\tan\frac{C}{2} = 1.$$

Từ đó:

$$\begin{aligned}
\cot\frac{A}{2}\cot\frac{C}{2} &= 3 \\
\cot\frac{A}{2}\left[\cot\frac{A}{2} + 2\right] &= 3 \\
\cot^2\frac{A}{2} + 2\cot\frac{A}{2} - 3 &= 0.
\end{aligned}$$

Giải phương trình trên được một nghiệm thích hợp $\cot(A/2) = 1$, $A = \pi/2$. Vậy góc lớn nhất của tam giác bằng $\pi/2$.

*Bạn Nguyễn Trọng Thắng (10K Lê Quý Đôn, Hà Nội) giải phần b ngắn gọn hơn như sau:*

Góc $A$ là góc lớn nhất của tam giác nên $60^\circ < A < 180^\circ$, hay $30^\circ < A/2 < 90^\circ$.

Ta có $\cot 30^\circ > \cot(A/2) > \cot 90^\circ$, hay $\sqrt{3} > \cot(A/2) > 0$.

Vì $\cot(A/2)$ là số nguyên nên $\cot(A/2) = 1$, tức $A = 90^\circ$.

---

### Bài 7/108

*Hai mặt cầu $S_1, S_2$ có các tiếp tuyến chung $A_1A_2, B_1B_2$ ($A_1, B_1$ thuộc $S_1$; $A_2, B_2$ thuộc $S_2$). Chứng minh rằng các hình chiếu của các dây $A_1B_1$ và $A_2B_2$ trên đường nối tâm hai mặt cầu là những đoạn thẳng bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/figures/fig-03-b7.svg' | relative_url }}" alt="Hình minh họa Bài 7/108: Hai mặt cầu S1, S2, mặt phẳng đẳng phương và tiếp tuyến chung A1A2">
</figure>

**Lời giải.** Giả sử mặt phẳng đẳng phương của hai mặt cầu cắt $A_1A_2$ ở $A$ và cắt đường nối tâm $O_1O_2$ ở $I$; hình chiếu của $A_1, A_2$ lên đường nối tâm là $A'_1, A'_2$. Do $AA_1 = AA_2$ nên $IA'_1 = IA'_2$, tức là $A'_1$ và $A'_2$ đối xứng với nhau qua $I$. Tương tự, nếu $B'_1$ và $B'_2$ là các hình chiếu của $B_1$ và $B_2$ trên đường nối tâm thì $B'_1$ và $B'_2$ đối xứng với nhau qua $I$. Từ đó các đoạn $A'_1B'_1$, $A'_2B'_2$ cũng đối xứng với nhau qua $I$, do đó chúng bằng nhau.

---

### Bài 8/108

*Cho ba số $a, b, c$ khác $0$ và khác nhau thỏa mãn đẳng thức:*

$$2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - \left(\frac{a}{bc} + \frac{b}{ca} + \frac{c}{ab}\right) = \frac{8}{a + b + c}.$$

*Chứng minh rằng nếu $n$ là số nguyên lẻ thì:*

$$\left[\left(\frac{a}{b - c}\right)^n + \left(\frac{b}{c - a}\right)^n + \left(\frac{c}{a - b}\right)^n\right] \times \left[\left(\frac{b - c}{a}\right)^n + \left(\frac{c - a}{b}\right)^n + \left(\frac{a - b}{c}\right)^n\right] = 1.$$

**Lời giải** *(của Ngô Duy Ninh – 12C Quang Trung, Qui Nhơn; Nguyễn Ngọc Khánh – 9C Đoàn Kết, Hà Nội).*

Đẳng thức ở đầu bài tương đương với:

$$\begin{aligned}
&(a + b + c)(2bc + 2ca + 2ab - a^2 - b^2 - c^2) = 8abc \\
&\Leftrightarrow (a + b + c)\left[2c(a + b - c) + c^2 - (a - b)^2\right] = 8abc \\
&\Leftrightarrow 2c(a + b + c)(a + b - c) + (a + b + c)(c - a + b)(c + a - b) = 8abc \\
&\Leftrightarrow 2c\left[(a + b)^2 - c^2 - 4ab\right] + (a + b + c)(c - a + b)(c + a - b) = 0 \\
&\Leftrightarrow 2c\left[(a - b)^2 - c^2\right] + (a + b + c)(c - a + b)(c + a - b) = 0 \\
&\Leftrightarrow (a - b + c)(-a + b + c)(a + b + c - 2c) = 0 \\
&\Leftrightarrow (a - b + c)(a + b - c)(-a + b + c) = 0 \\
&\Leftrightarrow \frac{(a - b + c)(c - a)}{(a - b)(b - c)} \cdot \frac{(a + b - c)(a - b)}{(b - c)(c - a)} \cdot \frac{(-a + b + c)(b - c)}{(c - a)(a - b)} = 0 \\
&\Leftrightarrow \frac{a(a - b) + c(b - c)}{(a - b)(b - c)} \cdot \frac{b(b - c) + a(c - a)}{(b - c)(c - a)} \cdot \frac{c(c - a) + b(a - b)}{(c - a)(a - b)} = 0 \\
&\Leftrightarrow \left(\frac{c}{a - b} + \frac{a}{b - c}\right)\left(\frac{a}{b - c} + \frac{b}{c - a}\right)\left(\frac{b}{c - a} + \frac{c}{a - b}\right) = 0.
\end{aligned}$$

Một trong ba thừa số ở vế trái phải bằng $0$, vì vậy với $n$ lẻ ta có:

$$\left[\left(\frac{c}{a - b}\right)^n + \left(\frac{a}{b - c}\right)^n\right]\left[\left(\frac{a}{b - c}\right)^n + \left(\frac{b}{c - a}\right)^n\right]\left[\left(\frac{b}{c - a}\right)^n + \left(\frac{c}{a - b}\right)^n\right] = 0.$$

Từ đó suy ra điều phải chứng minh.

---

### Bài 9/108

*Tìm tất cả các số liệt không giảm $x_1, x_2, \dots, x_{1979}$ gồm $1979$ số hạng là những số nguyên dương sao cho mỗi số hạng không lớn hơn $1964$ và:*

$$P = \frac{x_1^2 + x_2^2 + \dots + x_{1979}^2}{(x_1 + x_2 + \dots + x_{1979})^2}$$

*đạt giá trị lớn nhất.*

**Lời giải.** Đặt $a = x_1 = \min(x_1, x_2, \dots, x_{1979})$, ta có:

$$(x_k - a)(x_k - 1964) \le 0 \quad (k = 1, 2, \dots, 1979)$$
$$\Leftrightarrow x_k^2 - (a + 1964)x_k + 1964a \le 0.$$

Lấy tổng từ $1$ đến $1979$ và đặt:

$$A = \frac{x_1^2 + x_2^2 + \dots + x_{1979}^2}{1979}, \qquad B = \frac{x_1 + x_2 + \dots + x_{1979}}{1979},$$

thì ta được:

$$A - (a + 1964)B + 1964a \le 0$$

hay:

$$A \le (a + 1964)B - 1964a$$
$$\frac{A}{B^2} \le -\frac{1964a}{B^2} + \frac{a + 1964}{B}.$$

Đặt vế phải bằng $f(1/B)$, nó là tam thức bậc hai đối với $1/B$ có hệ số của $(1/B)^2$ là $-1964a < 0$, vì vậy:

$$f\left(\frac{1}{B}\right) \le f\left(\frac{a + 1964}{2 \cdot 1964a}\right) = \frac{(a + 1964)^2}{4 \cdot 1964a}.$$

Do đó:

$$\frac{A}{B^2} \le \frac{(a + 1964)^2}{4 \cdot 1964a}.$$

Ta có $P = 1979A / (1979^2 B^2) = A / (1979B^2)$, nên:

$$P \le \frac{1}{1979}\cdot\frac{(a + 1964)^2}{4 \cdot 1964a}.$$

Như vậy $P$ đạt giá trị lớn nhất khi và chỉ khi:

$$(x_k - a)(x_k - 1964) = 0 \quad (k = 1, 2, \dots, 1979)$$

và

$$B = \frac{2 \cdot 1964a}{a + 1964}.$$

Gọi $x$ là số các số hạng của số liệt bằng $1964$, ta có:

$$B = \frac{(1979 - x)a + 1964x}{1979} = \frac{2 \cdot 1964a}{a + 1964}$$
$$\Rightarrow (1964 - a)x = (1964 - a)\cdot\frac{1979a}{a + 1964}.$$

1. Nếu $1964 - a \neq 0$ thì $x = 1979a / (a + 1964)$. Dễ chứng minh được rằng $x$ nguyên khi và chỉ khi $a + 1964 = 1979$, tức là khi $a = 15, x = 15$ (chú ý $1979$ là số nguyên tố). Ta có số liệt:
$$x_1 = x_2 = \dots = x_{1964} = 15,$$
$$x_{1965} = x_{1966} = \dots = x_{1979} = 1964.$$
Khi đó:
$$P_1 = \frac{1}{1979}\cdot\frac{(15 + 1964)^2}{4 \cdot 1964 \cdot 15} = \frac{1979}{60 \cdot 1964}.$$

2. Nếu $1964 - a = 0$ thì $a = 1964$, khi đó:
$$x_1 = x_2 = \dots = x_{1979} = 1964$$
và $P_2 = 1/1979$.

Nhưng rõ ràng $P_2 < P_1$, vì vậy chỉ có một số liệt thỏa mãn điều kiện bài là liệt tìm ra ở phần 1).

---

### Bài 10/108

*Cho tứ diện nửa đều $ABCD$. Độ dài các cạnh cùng xuất phát từ một đỉnh là $a, b, c$, có $a + b + c = S$ không đổi.*

*a) Chứng minh rằng nếu qua điểm giữa mỗi cạnh dựng các đường thẳng song song với cạnh đối của cạnh đó thì ta được tứ diện mới $A'B'C'D'$.*

*b) Từ một đỉnh của một trong hai tứ diện trên nối với các đỉnh của tứ diện còn lại và gọi $d$ là khoảng cách lớn nhất trong các khoảng cách trên. Tìm hệ thức giữa $a, b, c$ để $d$ đạt giá trị nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/figures/fig-03-b10.svg' | relative_url }}" alt="Hình minh họa Bài 10/108: Khối hộp chữ nhật AB'DC'·D'CA'B chứa hai tứ diện nửa đều ABCD và A'B'C'D'">
</figure>

**Lời giải.**

a) Gọi $I, K, M, N, P, Q$ là trung điểm của $AC, CD, DA, AB, BC, DB$. Dễ thấy $IK \parallel AD$. Qua $IK$ dựng mặt phẳng $R$ song song với $(ADB)$. Nếu qua $I, K$ dựng các đường thẳng $x$ song song với $BD$, $y$ song song với $AB$ thì $x, y \parallel (ADB)$ và $x, y \in R$. Vì $AB, BC$ không song song nên $x, y$ cũng không song song. Vậy $x$ và $y$ phải cắt nhau, giả sử tại $B'$.

Làm tương tự ta cũng tìm được các đỉnh $A', C', D'$. Ta được tứ diện mới $A'B'C'D'$.

b) Gọi:

- $\alpha_1$ là mặt phẳng qua $AC$ và $\parallel BD$, $\alpha_2$ là mặt phẳng qua $DB$ và $\parallel AC$;
- $\beta_1$ là mặt phẳng qua $CD$ và $\parallel AB$, $\beta_2$ là mặt phẳng qua $AB$ và $\parallel CD$;
- $\gamma_1$ là mặt phẳng qua $AD$ và $\parallel BC$, $\gamma_2$ là mặt phẳng qua $BC$ và $\parallel AD$.

Ta có $\alpha_1 \parallel \alpha_2$, $\beta_1 \parallel \beta_2$, $\gamma_1 \parallel \gamma_2$. Do đó hình $AB'DC' \cdot D'CA'B$ là khối hộp. Tứ giác $B'D'DB$ là hình bình hành nên $B'D' = BD$. Nhưng $BD = AC$ nên $B'D' = AC$ và hình bình hành $AB'CD'$ là hình chữ nhật. Chứng minh tương tự đối với các mặt khác ta cũng được chúng là các hình chữ nhật. Vậy khối hộp tạo được là khối hộp chữ nhật.

Đặt $AC = a, AB = b, AD = c$, ta có $d = AA'$. Gọi $D'A = x$, $D'C = y$, $D'B = z$, ta có:

$$a^2 = x^2 + y^2, \qquad b^2 = x^2 + z^2, \qquad c^2 = y^2 + z^2.$$

Do đó:

$$d = \sqrt{x^2 + y^2 + z^2} = \sqrt{\frac{a^2 + b^2 + c^2}{2}} = \frac{\sqrt{(1^2 + 1^2 + 1^2)(a^2 + b^2 + c^2)}}{\sqrt{6}}.$$

Theo bất đẳng thức Bu-nhia-cốp-xki ta có:

$$\sqrt{(1^2 + 1^2 + 1^2)(a^2 + b^2 + c^2)} \ge a + b + c,$$

đẳng thức xảy ra khi và chỉ khi $a = b = c$. Từ đó $d \ge (a + b + c)/\sqrt{6}$.

Giá trị nhỏ nhất của $d = (a + b + c)/\sqrt{6} = S/\sqrt{6}$ đạt được khi và chỉ khi $a = b = c$.

Vậy hệ thức phải tìm là $a = b = c = S/3$.
