---
layout: thtt_article
title: "Ứng dụng của một số đồng nhất thức"
slug: "03-ung-dung-cua-mot-so-dong-nhat-thuc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Hà Huy Bằng"
issue: 137
month: "5–6"
year: 1984
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/137/03-ung-dung-cua-mot-so-dong-nhat-thuc/
---

Chúng ta xét hai bài toán sau đây:

**Bài toán 1.** Giả sử $m, n, p$ là các số nguyên khác nhau bất kỳ. Chứng minh rằng

$$\frac{m^k}{(m-n)(m-p)} + \frac{n^k}{(n-p)(n-m)} + \frac{p^k}{(p-m)(p-n)}$$

là số nguyên với mọi số nguyên $k \ge 0$.

**Bài toán 2.** Giả sử $m, n, p, q$ là các số nguyên khác nhau bất kỳ. Chứng minh rằng

$$\frac{m^k}{(m-n)(m-p)(m-q)} + \frac{n^k}{(n-p)(n-q)(n-m)} + \frac{p^k}{(p-q)(p-m)(p-n)} + \frac{q^k}{(q-m)(q-n)(q-p)}$$

là số nguyên với mọi số nguyên $k \ge 0$.

Các bài toán này nếu giải bằng phương pháp thông thường thì rất phức tạp. Nhưng chúng sẽ trở thành đơn giản nếu sử dụng phương pháp như sau:

Ta có đồng nhất thức:

$$(x-a)(x-b)(x-c)x^k = x^{k+3} - (a+b+c)x^{k+2} + (ab+bc+ca)x^{k+1} - abcx^k, \quad k = 0, 1, \dots$$

Đặt $x = a,\; x = b,\; x = c$ ta được:

$$\begin{aligned}
a^{k+3} - (a+b+c)a^{k+2} + (ab+bc+ca)a^{k+1} - abc\,a^k &= 0, \\
b^{k+3} - (a+b+c)b^{k+2} + (ab+bc+ca)b^{k+1} - abc\,b^k &= 0, \\
c^{k+3} - (a+b+c)c^{k+2} + (ab+bc+ca)c^{k+1} - abc\,c^k &= 0.
\end{aligned}$$

Giả sử $a, b, c$ khác nhau. Chia hai vế của đẳng thức thứ nhất cho $(a-b)(a-c)$, thứ hai cho $(b-c)(b-a)$, thứ ba cho $(c-a)(c-b)$ rồi cộng lại, ta được:

$$\begin{aligned}
&\left[\frac{a^{k+3}}{(a-b)(a-c)} + \frac{b^{k+3}}{(b-c)(b-a)} + \frac{c^{k+3}}{(c-a)(c-b)}\right] \\
&- (a+b+c)\left[\frac{a^{k+2}}{(a-b)(a-c)} + \frac{b^{k+2}}{(b-c)(b-a)} + \frac{c^{k+2}}{(c-a)(c-b)}\right] \\
&+ (ab+bc+ca)\left[\frac{a^{k+1}}{(a-b)(a-c)} + \frac{b^{k+1}}{(b-c)(b-a)} + \frac{c^{k+1}}{(c-a)(c-b)}\right] \\
&- abc\left[\frac{a^k}{(a-b)(a-c)} + \frac{b^k}{(b-c)(b-a)} + \frac{c^k}{(c-a)(c-b)}\right] = 0, \qquad k = 0, 1, \dots \tag{1}
\end{aligned}$$

Đặt

$$S_k = \frac{a^k}{(a-b)(a-c)} + \frac{b^k}{(b-c)(b-a)} + \frac{c^k}{(c-a)(c-b)}; \qquad k = 0, 1, \dots \tag{2}$$

Khi đó $(1)$ trở thành

$$S_{k+3} - (a+b+c)S_{k+2} + (ab+bc+ca)S_{k+1} - abc\,S_k = 0; \qquad k = 0, 1, \dots \tag{3}$$

Bởi vậy, nếu biết $S_0, S_1, S_2$ ta có thể tính được $S_k$ ($k \ge 3$) nhờ công thức truy toán $(3)$.

Ta tính $S_0, S_1, S_2$ trực tiếp từ $(2)$:

$$\begin{aligned}
S_0 &= \frac{1}{(a-b)(a-c)} + \frac{1}{(b-c)(b-a)} + \frac{1}{(c-a)(c-b)} = \frac{b-c - a+c + a-b}{(a-b)(a-c)(b-c)} = 0, \\
S_1 &= \frac{a}{(a-b)(a-c)} + \frac{b}{(b-c)(b-a)} + \frac{c}{(c-a)(c-b)} = \frac{a(b-c) - b(a-c) + c(a-b)}{(a-b)(a-c)(b-c)} = 0, \\
S_2 &= \frac{a^2}{(a-b)(a-c)} + \frac{b^2}{(b-c)(b-a)} + \frac{c^2}{(c-a)(c-b)} = \frac{(a-b)(a-c)(b-c)}{(a-b)(a-c)(b-c)} = 1.
\end{aligned}$$

Thay $k = 0$ vào $(3)$ ta được:

$$S_3 = a + b + c,$$

và từ đó sẽ tính được $S_4, S_5, \dots$

Như vậy là nhờ $(3)$ và $S_0 = S_1 = 0,\; S_2 = 1$, ta giải được bài toán 1 và tính được mọi tổng $S_k$ ($k \ge 3$).

Ta lại có đồng nhất thức:

$$\begin{aligned}
(x-a)(x-b)(x-c)(x-d)x^k &= x^{k+4} - (a+b+c+d)x^{k+3} \\
&\quad + (ab+bc+cd+da+ac+bd)x^{k+2} \\
&\quad - (abc+bcd+cda+dab)x^{k+1} + abcd\,x^k; \qquad k = 0, 1, \dots
\end{aligned}$$

*(Chú thích: nguyên bản viết gọn hệ số bậc $k+2$ là $ab+bc+cd+da$, đầy đủ là tổng 6 tích đôi $ab+ac+ad+bc+bd+cd$.)*

Giả sử $a, b, c, d$ khác nhau; làm tương tự như trước được:

$$S_{k+4}^* - (a+b+c+d)S_{k+3}^* + (ab+ac+ad+bc+bd+cd)S_{k+2}^* - (abc+bcd+cda+dab)S_{k+1}^* + abcd\,S_k^* = 0 \tag{4}$$

với

$$S_k^* = \frac{a^k}{(a-b)(a-c)(a-d)} + \frac{b^k}{(b-c)(b-d)(b-a)} + \frac{c^k}{(c-d)(c-a)(c-b)} + \frac{d^k}{(d-a)(d-b)(d-c)}; \quad k = 0, 1, \dots \tag{5}$$

Tính trực tiếp $S_0^*, S_1^*, S_2^*, S_3^*$, ta được $S_0^* = S_1^* = S_2^* = 0$ và $S_3^* = 1$.

Thay giá trị của $S_0^*, S_1^*, S_2^*, S_3^*$ vào $(4)$ ta được

$$S_4^* = \frac{a^4}{(a-b)(a-c)(a-d)} + \frac{b^4}{(b-c)(b-d)(b-a)} + \frac{c^4}{(c-d)(c-a)(c-b)} + \frac{d^4}{(d-a)(d-b)(d-c)} = a + b + c + d.$$

Như vậy là nhờ $(4)$ và $S_0^* = S_1^* = S_2^* = 0,\; S_3^* = 1$ ta giải được bài toán 2 và tính được mọi tổng $S_k^*$ ($k \ge 4$).

Chúng tôi dành cho độc giả việc tổng quát hóa bài toán này. Sau đây chúng ta xét một vài ứng dụng khác của phương pháp này:

### 1. Đơn giản biểu thức

$$A = \frac{1}{a^2(a-b)(a-c)} + \frac{1}{b^2(b-c)(b-a)} + \frac{1}{c^2(c-a)(c-b)}.$$

**Lời giải:** Biến đổi số hạng:

$$\frac{1}{a^2(a-b)(a-c)} = \frac{1}{a^2 \cdot a^2 bc \left(\dfrac{1}{a} - \dfrac{1}{b}\right)\left(\dfrac{1}{a} - \dfrac{1}{c}\right)} = \frac{1}{abc} \cdot \frac{\left(\dfrac{1}{a}\right)^3}{\left(\dfrac{1}{a} - \dfrac{1}{b}\right)\left(\dfrac{1}{a} - \dfrac{1}{c}\right)},$$

*(nguyên bản in số mũ $2$ ở tử thức, đúng phải là $\left(\frac{1}{a}\right)^3$ vì $\frac{1}{a^4 bc} = \frac{1}{abc}\cdot \frac{1}{a^3}$, khớp với kết quả $\frac{1}{abc} S_3$)*, và làm tương tự với các biểu thức còn lại. Từ đó ta có:

$$A = \frac{1}{abc}\left[\frac{\left(\dfrac{1}{a}\right)^3}{\left(\dfrac{1}{a} - \dfrac{1}{b}\right)\left(\dfrac{1}{a} - \dfrac{1}{c}\right)} + \frac{\left(\dfrac{1}{b}\right)^3}{\left(\dfrac{1}{b} - \dfrac{1}{c}\right)\left(\dfrac{1}{b} - \dfrac{1}{a}\right)} + \frac{\left(\dfrac{1}{c}\right)^3}{\left(\dfrac{1}{c} - \dfrac{1}{a}\right)\left(\dfrac{1}{c} - \dfrac{1}{b}\right)}\right] = \frac{1}{abc} S_3 = \frac{1}{abc}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

### 2. Đơn giản biểu thức

$$B = \frac{1}{a(a-b)(a-c)} + \frac{1}{b(b-a)(b-c)} + \frac{1}{c(c-a)(c-b)}.$$

**Lời giải:** Đặt $d = 0$, khi đó

$$S_0^* = \frac{1}{(a-b)(a-c)(a-d)} + \frac{1}{(b-c)(b-d)(b-a)} + \frac{1}{(c-d)(c-a)(c-b)} + \frac{1}{(d-a)(d-b)(d-c)} = 0.$$

Bởi vậy $B = \dfrac{1}{abc}$.

### 3. Chứng minh rằng

$$T_m = a^m \frac{(a+b)(a+c)}{(a-b)(a-c)} + b^m \frac{(b+c)(b+a)}{(b-c)(b-a)} + c^m \frac{(c+a)(c+b)}{(c-a)(c-b)}$$

luôn là số nguyên với mọi số nguyên $a, b, c, m;\; m \ge 1$ ($a, b, c$ đôi một khác nhau).

**Lời giải:** Ta thấy:

$$\frac{a^m(a+b)(a+c)}{(a-b)(a-c)} = \frac{(a+b+c)a^{m+1} + abc\,a^{m-1}}{(a-b)(a-c)}.$$

Biến đổi tương tự các số hạng sau, ta được:

$$T_m = (a+b+c)S_{m+1} + abc\,S_{m-1}.$$

Áp dụng kết quả bài toán 1 ta được điều phải chứng minh.
