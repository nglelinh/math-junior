---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/117 – Bài 9/117)"
slug: "02-giai-bai-ky-truoc-117"
section: "Giải bài kỳ trước"
issue: 121
month: "9–10"
year: 1981
magazine_pages: "4–8"
lang: vi
permalink: /thtt/121/02-giai-bai-ky-truoc-117/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/117

**Đề bài.** Chứng minh rằng:

a) Từ $6$ người tùy ý ta có thể chọn ra $3$ người hoặc đôi một quen biết nhau, hoặc đôi một không quen biết nhau.

b) Từ $18$ người tùy ý ta có thể chọn ra $4$ người hoặc đôi một quen biết nhau, hoặc đôi một không quen biết nhau.

*(Bài toán đặt ra với điều kiện nếu $A$ quen $B$ thì $B$ cũng quen $A$.)*

**Lời giải.**

a) Xét $A_0$ từ $6$ người. Khi đó từ $5$ người còn lại phải tìm được $3$ người, ví dụ $A_1, A_2, A_3$, hoặc quen $A_0$, hoặc không quen $A_0$. Giả sử $A_1, A_2, A_3$ quen $A_0$ (trường hợp trái lại chứng minh tương tự). Nếu $2$ trong số $A_1, A_2, A_3$ quen biết nhau, ví dụ $A_1$ quen $A_2$, thì $A_0, A_1, A_2$ đôi một quen biết nhau; trong trường hợp ngược lại thì đã có điều phải chứng minh là $A_1, A_2, A_3$ đôi một không quen biết nhau.

b) Xét $A_0$ từ $18$ người. Trong số $17$ người còn lại phải có $9$ người hoặc quen $A_0$, hoặc không quen $A_0$. Giả sử $A_1, A_2, \dots, A_9$ quen $A_0$ (trường hợp có $9$ người không quen $A_0$ chứng minh tương tự).

Nếu trong số $9$ người nói trên có một người, ví dụ $A_1$ quen ít nhất $4$ người trong số $8$ người còn lại, ví dụ $A_1$ quen $A_2, A_3, A_4, A_5$, thì hoặc $A_2, A_3, A_4, A_5$ đôi một không quen nhau, hoặc có hai người quen nhau, chẳng hạn $A_2$ quen $A_3$, khi đó $A_0, A_1, A_2, A_3$ đôi một quen nhau.

Nếu mỗi người trong số $9$ người có số người quen trong số $8$ người còn lại ít hơn $4$ thì phải có ít nhất $1$ người có số người quen trong số còn lại ít hơn $3$, vì người nào cũng quen $3$ thì số cặp quen nhau trong $9$ người là $3 \cdot 9 : 2$ không nguyên, vô lý. Giả sử $A_1$ quen ít hơn $3$ người trong số $A_2, \dots, A_9$, tức là có $6$ người $B_1, \dots, B_6$ trong số $A_2, \dots, A_9$ không quen $A_1$. Theo a) có $3$ người đôi một quen nhau hoặc đôi một không quen nhau. Nếu chẳng hạn có $B_1, B_2, B_3$ đôi một quen nhau thì $A_0, B_1, B_2, B_3$ đôi một quen nhau. Nếu có $3$ người đôi một không quen nhau thì $3$ người đó cùng với $A_1$ là $4$ người đôi một không quen nhau.

*Trong số các bạn gửi bài giải không có bạn nào giải hoàn chỉnh bài này.* — **N.K.M.**

## Bài 2/117

**Đề bài.** Trên giấy kẻ ô vuông người ta viết tất cả các số tự nhiên từ nhỏ đến lớn, mỗi số trong một ô theo kiểu xoắn ốc như hình 1.

Hãy xác định các số $1930$ và $1981$ nằm ở dòng, cột thứ mấy nếu coi số $1$ nằm ở dòng $51$, cột $51$ (đánh số tăng dần từ trái sang phải, từ dưới lên trên).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/figures/fig-02-bai2-h1.svg' | relative_url }}" alt="Hình 1 — Bảng số viết theo kiểu xoắn ốc">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Ký hiệu ô ở dòng thứ $x$, cột thứ $y$ là ô $(x; y)$.

Xét các hình vuông có tâm nằm tại ô chứa số $1$. Khi đó đỉnh trên bên phải của các hình vuông này là các ô $(N, N)$ (hiển nhiên $N \ge 51$) và số ô trên mỗi cạnh hình vuông đó bằng $2(N - 51) + 1$. Dễ dàng chứng minh được rằng (bằng quy nạp) các ô $(N, N)$ nói trên chứa các số $(2n)^2 + 1$, ở đây $n = N - 51$.

Ta có $1937 = (2 \cdot 22)^2 + 1$. Suy ra $1937$ nằm tại ô $(51 + 22, 51 + 22)$ tức là ô $(73, 73)$. Hình vuông có ô $(73, 73)$ có số ô trên mỗi cạnh bằng $2 \cdot 22 + 1 = 45$.

Do $1937 - 1930 = 7 < 45$ nên hai số $1937$ và $1930$ nằm trên cùng một cột. Số $1930$ nằm ở dòng thứ $73 - 7 = 66$.

Do $1981 - 1937 = 44 < 45$ nên số $1981$ nằm trên cùng một dòng với số $1937$. Số $1981$ nằm ở cột thứ $73 - 44 = 29$.

Tóm lại, số $1930$ nằm ở dòng $66$, cột $73$ và số $1981$ nằm ở dòng $73$, cột $29$.

*Nhận xét:* Chỉ có một số ít bạn gửi bài tìm ra được đáp số của bài toán. Bạn **Phan Văn Tùng** (lớp 12 trường Lộc Ninh, Sông Bé) có lời giải hoàn chỉnh hơn cả. — **N.K.M.**

## Bài 3/117

**Đề bài.** Tìm tất cả các số nguyên không âm $x, y, z$ sao cho

$$3^x = 2^y + 1930^z \qquad (1)$$

**Lời giải** *(của Nguyễn Linh Vũ — Lớp 10P1 trường Trưng Vương, thành phố Hồ Chí Minh).*

Điều kiện $(1)$ tương đương với $3^x = 2^y + 1930^z$.

Vế phải đẳng thức trên lớn hơn $1$, suy ra $x \ne 0$. Ta cũng có $y \ne 0$ vì nếu $y = 0$ thì vế phải bằng $1930^z + 1 \equiv 2 \pmod{3}$, trong khi đó vế trái chia hết cho $3$.

Vì vế trái của $(1)$ (khi $x, y \ne 0$) là một số lẻ nên suy ra $z = 0$. Vậy phương trình đã cho trở thành:

$$3^x = 1 + 2^y \qquad (2)$$

a) Nếu $x$ lẻ thì $3^x \equiv 3 \pmod{4}$. Do đó $2^y \equiv 2 \pmod{4}$. Suy ra $y = 1$ vì nếu $y > 1$ thì $2^y \mathrel{\vdots} 4$. Với $y = 1$, từ $(2)$ suy ra $x = 1$.

b) Nếu $x = 2k$ ($k = 1, 2, 3, \dots$) thì khi đó $(2)$ tương đương với $3^{2k} - 1 = 2^y \iff (3^k - 1)(3^k + 1) = 2^y$. Vì một số chỉ có duy nhất cách phân tích ra thừa số nguyên tố nên để vế trái bằng vế phải thì $3^k - 1 = 2^m$, $3^k + 1 = 2^n$. Vì $3^k - 1$ và $3^k + 1$ là hai số chẵn liên tiếp nên chỉ có thể $m = 1$, $n = 2$, tức là $k = 1$. Khi đó $y = 3$ và từ $(2)$ cho $x = 2$.

Tóm lại phương trình đã cho có hai bộ nghiệm: $(x = 1, y = 1, z = 0)$ và $(x = 2, y = 3, z = 0)$.

*Các bạn Trịnh Xuân Bình (Hải Hưng) và Phạm Xuân Hải (6A Chu Văn An, Hà Nội) có lời giải tương tự. Một số bạn khác tìm ra nghiệm nhưng biện luận còn thiếu chặt chẽ.* — **N.K.M.**

## Bài 4/117

**Đề bài.** Viết tất cả các số có $1980$ chữ số bắt đầu từ số $\overline{19641964\dots 1964}$ đến số $\overline{19811981\dots 1981}$ liên tiếp theo hàng ngang với thứ tự tùy ý.

Chứng minh rằng tất cả các số thu được theo cách viết trên đều có chung một ước số chỉ chứa toàn số $0$ và $1$.

**Lời giải.** Gọi $A$ là một số nhận được theo cách viết nói trong đầu bài. Phân số $A$ thành từng đoạn, mỗi đoạn gồm $1980$ chữ số. Gọi $S(A)$ là tổng của các đoạn đó. Như vậy:

$$A = A_1 + 10^{1980} A_2 + 10^{1980 \cdot 2} A_3 + \dots + 10^{1980(n-1)} A_n$$

$$S(A) = A_1 + A_2 + \dots + A_n$$

ở đây $n = \overline{1981\dots 1981} - \overline{1964\dots 1964} + 1$.

Ta có:

$$A - S(A) = (10^{1980} - 1)A_1 + (10^{1980 \cdot 2} - 1)A_2 + \dots + (10^{1980(n-1)} - 1)A_n.$$

Vậy $A \equiv S(A) \pmod{10^{1980} - 1}$.

Mà:

$$S(A) = \sum_{i=1}^{n} A_i = \sum_{i=\overline{1964\dots 1964}}^{\overline{1981\dots 1981}} i = \sum_{i=1}^{\overline{1981\dots 1981}} i - \sum_{i=1}^{\overline{1964\dots 1964} - 1} i$$

$$S(A) = \frac{1}{2}\Bigl[\overline{1981\dots 1981}\bigl(\overline{1981\dots 1981} + 1\bigr) - \overline{1964\dots 1964}\bigl(\overline{1964\dots 1964} - 1\bigr)\Bigr].$$

Ta có:

$$\overline{1981\dots 1981} = 1981\left(1 + 10^4 + 10^{4 \cdot 2} + \dots + 10^{4 \cdot 494}\right),$$

$$\overline{1964\dots 1964} = 1964\left(1 + 10^4 + 10^{4 \cdot 2} + \dots + 10^{4 \cdot 494}\right).$$

Vậy $S(A) \mathrel{\vdots} \left(1 + 10^4 + 10^{4 \cdot 2} + \dots + 10^{4 \cdot 494}\right)$.

Vì $10^{1980} - 1 = (10^4 - 1)\left(1 + 10^4 + \dots + 10^{4 \cdot 494}\right)$ nên:

$$A \mathrel{\vdots} \left(1 + 10^4 + \dots + 10^{4 \cdot 494}\right).$$

Như vậy các số nhận được theo cách viết nói trong đầu bài có một ước chung là

$$1 + 10^4 + 10^{4 \cdot 2} + \dots + 10^{4 \cdot 494}$$

chỉ chứa toàn số $0$ và $1$ trong cách viết thập phân. — **P.H.**

## Bài 5/117

**Đề bài.** Cho:

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \alpha \qquad (1)$$

$$\left(\frac{1}{a} + \frac{1}{b}\right)\left(\frac{1}{a} + \frac{1}{c}\right)\left(\frac{1}{b} + \frac{1}{c}\right) = \beta \qquad (2)$$

$$abc = \gamma \qquad (3)$$

Tính $a + b + c$ theo $\alpha, \beta, \gamma$ ($\alpha \ne 0$).

**Lời giải.** Từ $(1)$ và $(2)$ suy ra:

$$\left(\alpha - \frac{1}{c}\right)\left(\alpha - \frac{1}{b}\right)\left(\alpha - \frac{1}{a}\right) = \beta.$$

Sau khi khai triển và rút gọn ta có:

$$\begin{aligned}
&\alpha^3 - \alpha^2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \alpha\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) - \frac{1}{abc} = \beta \\
&\iff \alpha^3 - \alpha^2 \alpha + \alpha \frac{a + b + c}{abc} - \frac{1}{\gamma} = \beta \\
&\iff \frac{\alpha(a + b + c)}{\gamma} - \frac{1}{\gamma} = \beta.
\end{aligned}$$

Vậy:

$$a + b + c = \frac{\beta \gamma + 1}{\alpha}.$$

— **N.K.M.**

## Bài 6/117

**Đề bài.** Giải phương trình:

$$a \cdot \frac{7x^6 + 35x^4 + 21x^2 + 1}{x^6 + 21x^4 + 35x^2 + 7} + \frac{7a^6 + 35a^4 + 21a^2 + 1}{a^6 + 21a^4 + 35a^2 + 7} \cdot x = 0.$$

**Lời giải.** Ta đặt:

$$f(x) = \frac{7x^6 + 35x^4 + 21x^2 + 1}{x^6 + 21x^4 + 35x^2 + 7}.$$

Khi ấy phương trình đã cho có dạng:

$$a f(x) + x f(a) = 0 \qquad (1)$$

Nếu $a = 0$ thì $f(a) \ne 0$ nên từ $(1)$ suy ra $x = 0$.

Dễ thấy nếu $a \ne 0$ thì $x \ne 0$. $(1)$ tương đương với:

$$\frac{f(x)}{x} + \frac{f(a)}{a} = 0 \qquad (2)$$

Ta lại có:

$$x - f(x) = \frac{x^7 - 7x^6 + 21x^5 - 35x^4 + 35x^3 - 21x^2 + 7x - 1}{x^6 + 21x^4 + 35x^2 + 7} = \frac{(x - 1)^7}{x^6 + 21x^4 + 35x^2 + 7} \qquad (3)$$

$$x + f(x) = \frac{x^7 + 7x^6 + 21x^5 + 35x^4 + 35x^3 + 21x^2 + 7x + 1}{x^6 + 21x^4 + 35x^2 + 7} = \frac{(x + 1)^7}{x^6 + 21x^4 + 35x^2 + 7} \qquad (4)$$

Nếu $a = 1$ thì $f(a) = f(1) = 1$. Do đó $(2) \iff f(x) + x = 0$. Vì vậy từ $(4)$ ta suy ra $x = -1$. Tương tự nếu $a = -1$ thì $x = 1$.

Dễ thấy $a \ne \pm 1$ thì $x \ne \pm 1$. Do đó $x \pm f(x) \ne 0$. Vì vậy từ $(3)$ và $(4)$ suy ra:

$$\frac{x - f(x)}{x + f(x)} = \frac{(x - 1)^7}{(x + 1)^7} \qquad (5)$$

Đặt $\frac{x - 1}{x + 1} = y$ và $\frac{a - 1}{a + 1} = b$. Từ $(5)$ suy ra:

$$x - f(x) = y^7 x + y^7 f(x) \iff x(1 - y^7) = f(x)(1 + y^7) \iff \frac{f(x)}{x} = \frac{1 - y^7}{1 + y^7}$$

(vì $x \ne 0$ và $1 + y^7 \ne 0$). Trong đẳng thức trên thay $x$ bởi $a$ thì được $\frac{f(a)}{a} = \frac{1 - b^7}{1 + b^7}$. Lúc này $(2)$ tương đương với:

$$\frac{1 - y^7}{1 + y^7} + \frac{1 - b^7}{1 + b^7} = 0 \iff (1 - y^7)(1 + b^7) + (1 - b^7)(1 + y^7) = 0 \iff yb = 1.$$

Vì vậy ta có:

$$(x - 1)(a - 1) = (x + 1)(a + 1) \iff x = -a.$$

Như vậy trong mọi trường hợp đều có $x = -a$. Vậy nghiệm của phương trình là $x = -a$.

## Bài 7/117

**Đề bài.** Trong mặt phẳng cho hai đường tròn $(v_1), (v_2)$ và một điểm $A$ không nằm trên $(v_1)$ cũng như $(v_2)$. Dựng một đường tròn đi qua $A$ và cắt hai đường tròn đã cho, mỗi đường tại một cặp điểm xuyên tâm đối.

Xác định bán kính của đường tròn đó.

**Lời giải.** Gọi $O_1, O_2$ tương ứng là tâm hai đường tròn $(v_1), (v_2)$; $r_1, r_2$ tương ứng là các bán kính của các đường tròn đó. Ta không xét trường hợp tầm thường là $O_1$ trùng với $O_2$.

### 1. $A$ không nằm trên đường thẳng $O_1 O_2$

*Phân tích:* Giả sử đã dựng được đường tròn $(v)$ cắt đường tròn $(v_1)$ tại hai điểm xuyên tâm đối $B_1, C_1$ và cắt $(v_2)$ tại hai điểm xuyên tâm đối $B_2, C_2$. $AO_1$ cắt đường tròn đã dựng tại $M_1$, $AO_2$ cắt đường tròn đã dựng tại $M_2$.

Ta có:

$$AO_1 \cdot O_1 M_1 = O_1 B_1 \cdot O_1 C_1 = r_1^2 \implies O_1 M_1 = \frac{r_1^2}{AO_1} \qquad (1)$$

Tương tự:

$$O_2 M_2 = \frac{r_2^2}{AO_2} \qquad (2)$$

Như vậy $M_1$ và $M_2$ là hai điểm xác định được.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/figures/fig-02-bai7-h1.svg' | relative_url }}" alt="Hình 1 — Đường tròn (v) cắt (v1) và (v2) tại các cặp điểm xuyên tâm đối">
  <figcaption>Hình 1</figcaption>
</figure>

*Cách dựng:* Trên $AO_1$ lấy $M_1$ và trên $AO_2$ lấy $M_2$ thỏa mãn $(1)$ và $(2)$. Đường tròn $(v)$ dựng qua $A, M_1, M_2$ là đường tròn cần dựng.

*Chứng minh:* Ta chứng minh $(v)$ cắt $(v_1), (v_2)$ tại các điểm xuyên tâm đối.

Thật vậy, giả sử $(v)$ có $1$ giao điểm với $(v_1)$ là $B_1$, $B_1 O_1$ cắt $(v)$ tại điểm $C_1$. Thế thì:

$$AO_1 \cdot O_1 M_1 = O_1 B_1 \cdot O_1 C_1 \implies O_1 M_1 = \frac{r_1 \cdot O_1 C_1}{AO_1} \qquad (3)$$

Từ $(1)$ và $(3)$ suy ra $O_1 C_1 = r_1 \implies C_1$ nằm trên $(v_1)$, tức là $C_1$ là giao điểm thứ hai của $(v)$ và $(v_1)$. Chứng minh tương tự cho $(v_2)$.

*Biện luận:* Bao giờ cũng xác định được và duy nhất cặp $M_1, M_2$ nên bao giờ cũng dựng được duy nhất một đường tròn thỏa mãn điều kiện bài toán.

*Xác định bán kính:*

$$AM_1 = AO_1 + O_1 M_1 = AO_1 + \frac{r_1^2}{AO_1} = \frac{AO_1^2 + r_1^2}{AO_1} \qquad (4)$$

$$AM_2 = AO_2 + O_2 M_2 = AO_2 + \frac{r_2^2}{AO_2} = \frac{AO_2^2 + r_2^2}{AO_2} \qquad (5)$$

$$M_1 M_2^2 = AM_1^2 + AM_2^2 - 2 AM_1 \cdot AM_2 \cos \widehat{O_1 A O_2}$$

$$\implies M_1 M_2 = \sqrt{AM_1^2 + AM_2^2 - 2 AM_1 \cdot AM_2 \cos \widehat{O_1 A O_2}}.$$

Vậy:

$$R = \frac{M_1 M_2}{2 \sin \widehat{O_1 A O_2}} = \frac{\sqrt{AM_1^2 + AM_2^2 - 2 AM_1 \cdot AM_2 \cos \widehat{O_1 A O_2}}}{2 \sin \widehat{O_1 A O_2}},$$

trong đó $AM_1, AM_2$ được tính bằng $(4), (5)$.

### 2. $A$ nằm trên đường thẳng qua $O_1 O_2$

Nếu $(v)$ là một đường tròn bất kỳ nào đó cắt $(v_1), (v_2)$ tại các điểm xuyên tâm đối và $(v)$ cắt đường $O_1 O_2$ tại $A_1$ và $A_2$ (hình 1) thì:

$$\begin{cases} O_1 A_1 \cdot O_1 A_2 = r_1^2 \\ O_2 A_1 \cdot O_2 A_2 = r_2^2 \end{cases} \qquad (*)$$

Như vậy $A_1$ và $A_2$ là cố định với mọi $(v)$. *(Để xác định $A_1, A_2$ ta dựng các bán kính $O_1 D_1, O_2 D_2$ vuông góc với $O_1 O_2$. Đường tròn có tâm trên $O_1 O_2$, dựng qua $D_1, D_2$ sẽ cắt $O_1 O_2$ tại $A_1$ và $A_2$.)*

Vậy nếu $A$ nằm trên $O_1 O_2$ thì chỉ có $A$ trùng với $A_1$ hoặc $A$ trùng với $A_2$ thì mới dựng được $(v)$ thỏa mãn điều kiện bài toán.

*Cách dựng:* Xác định $A_1, A_2$. Dựng đường tròn tùy ý qua $A_1, A_2$.

*Chứng minh:* Chứng minh tương tự trường hợp 1.

### 3. Kết luận

- Nếu $A$ nằm ngoài đường thẳng $O_1 O_2$ thì bài toán có một nghiệm hình.
- Nếu $A$ trùng với $A_1$ hoặc $A_2$ xác định bởi $(*)$ thì bài toán có vô số nghiệm hình.
- Nếu $A$ nằm trên $O_1 O_2$ mà khác $A_1, A_2$ thì bài toán không có nghiệm.

*Nhận xét:* Rất ít bạn tham gia giải bài này. Trong số các bài giải gửi đến tòa soạn không có bài nào làm đúng phần biện luận; tất cả đều kết luận trong trường hợp $A, O_1, O_2$ thẳng hàng thì bài toán vô nghiệm (trong khi $A_1$ và $A_2$ hiển nhiên tồn tại!).

## Bài 8/113

**Đề bài.** Cho tứ diện gần đều $ABCD$ có $BC = DA = a$, $CA = DB = b$, $AB = DC = c$. Chứng minh rằng:

$$\frac{(a^2 + b^2 + c^2)^2(2a^2 b^2 + 2b^2 c^2 + 2c^2 a^2 - a^4 - b^4 - c^4)}{2a^4 b^4 + 2b^4 c^4 + 2c^4 a^4 - a^8 - b^8 - c^8} \ge 9.$$

Đẳng thức xảy ra khi và chỉ khi $ABCD$ là tứ diện đều.

**Lời giải.** Qua các cạnh đối diện của tứ diện dựng các mặt phẳng song song với nhau, các mặt phẳng đó cắt nhau theo một hình hộp chữ nhật nhận các cạnh tứ diện là đường chéo của các mặt.

Ký hiệu ba kích thước hình hộp là $x, y, z$ (hình 2) ta có các kết quả:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/figures/fig-02-bai8-h2.svg' | relative_url }}" alt="Hình 2 — Hình hộp chữ nhật ngoại tiếp tứ diện gần đều ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

1) Gọi $R$ là bán kính mặt cầu ngoại tiếp tứ diện và hình hộp thì:

$$R^2 = \frac{x^2 + y^2 + z^2}{4}.$$

Nhưng $x^2 + y^2 + z^2 = \frac{a^2 + b^2 + c^2}{2}$ nên:

$$R^2 = \frac{a^2 + b^2 + c^2}{8}.$$

2) Gọi $r$ là bán kính mặt cầu nội tiếp tứ diện, $V$ là thể tích và $S$ là diện tích toàn phần tứ diện, thì ta có $V = \frac{1}{3}Sr \implies r = \frac{3V}{S}$.

Ta có:

$$\begin{cases} x^2 + y^2 = c^2 \\ y^2 + z^2 = a^2 \\ z^2 + x^2 = b^2 \end{cases} \iff \begin{cases} x^2 = \dfrac{b^2 + c^2 - a^2}{2} \\[6pt] y^2 = \dfrac{c^2 + a^2 - b^2}{2} \\[6pt] z^2 = \dfrac{a^2 + b^2 - c^2}{2} \end{cases}$$

$$V = \frac{xyz}{3} = \frac{\sqrt{(b^2 + c^2 - a^2)(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)}}{6\sqrt{2}}.$$

Theo công thức Hê-rông:

$$S = 4 \cdot \frac{\sqrt{(a + b + c)(a + b - c)(b + c - a)(c + a - b)}}{4} = \sqrt{(a + b + c)(a + b - c)(b + c - a)(c + a - b)}.$$

Vậy:

$$r = \frac{3V}{S} = \frac{1}{4}\sqrt{\frac{2(b^2 + c^2 - a^2)(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)}{(a + b + c)(a + b - c)(b + c - a)(c + a - b)}}.$$

3) Như vậy ta có thể viết:

$$\frac{R^2}{r^2} = \frac{(a^2 + b^2 + c^2)^2(a + b + c)(a + b - c)(b + c - a)(c + a - b)}{(a^2 + b^2 + c^2)(b^2 + c^2 - a^2)(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)} \qquad (1)$$

Bây giờ ta chứng minh:

$$(a + b + c)(a + b - c)(b + c - a)(c + a - b) = 2a^2 b^2 + 2b^2 c^2 + 2c^2 a^2 - a^4 - b^4 - c^4 \qquad (2)$$

Thật vậy, xét $P(a, b, c) = 2a^2 b^2 + 2b^2 c^2 + 2c^2 a^2 - a^4 - b^4 - c^4 = -a^4 + 2(b^2 + c^2)a^2 - (b^2 - c^2)^2$.

Vậy $P(a, b, c)$ là tam thức bậc hai đối với $a^2$ có nghiệm:

$$a^2 = b^2 + c^2 \pm 2bc = (b \pm c)^2 \iff a = b + c,\; b - c,\; -b - c,\; -b + c.$$

Do đó có thể phân tích được:

$$P(a, b, c) = (a + b + c)(a + b - c)(b + c - a)(c + a - b),$$

tức là $(2)$ được chứng minh.

Từ $(1)$ và $(2)$ (và áp dụng tương tự $(2)$ cho $a^2, b^2, c^2$ ở mẫu số) ta có:

$$\frac{R^2}{r^2} = \frac{(a^2 + b^2 + c^2)^2(2a^2 b^2 + 2b^2 c^2 + 2c^2 a^2 - a^4 - b^4 - c^4)}{2a^4 b^4 + 2b^4 c^4 + 2c^4 a^4 - a^8 - b^8 - c^8} \qquad (3)$$

Do $(3)$, để chứng minh kết luận bài toán thì chỉ cần chứng minh $\frac{R^2}{r^2} \ge 9 \iff R \ge 3r$.

Xét hai tứ diện $ABCD$ và $A'BCD$ có các đường cao tương ứng là $AH$ và $A'H'$. Đường chéo hình hộp cắt mặt $(BCD)$ tại $G$ thì dễ chứng minh được $GA = 2GA'$, từ đó suy ra $AH = 2A'H'$.

Nhưng $AH = 4r$ nên $AH + A'H' = 6r$.

Mặt khác $AA' = 2R$. Ta có:

$$AA' \ge AH + A'H' \iff 2R \ge 6r \iff R \ge 3r;$$

có dấu đẳng thức khi và chỉ khi $H, H'$ trùng với $G$, tức là khi tứ diện đã cho là tứ diện đều.

## Bài 9/117

**Đề bài.** Trên một mặt cầu tâm $O$, bán kính $R = 2a$ có $3$ đường tròn bằng nhau có bán kính $r = a$, đôi một tiếp xúc nhau. Tìm bán kính các đường tròn tiếp xúc với cả ba đường tròn nói trên.

**Lời giải.** Gọi $O_1, O_2, O_3$ là tâm ba đường tròn bán kính $a$ nói trong đầu bài thì dễ chứng minh được $O.O_1 O_2 O_3$ là góc tam diện có $3$ mặt bằng $60^\circ$.

*(Chẳng hạn muốn tính góc $\widehat{O_1 O O_2}$ ta khảo sát trên mặt phẳng $(O_1 O O_2)$. Mỗi đường tròn tâm $O_1$ và $O_2$ có một đường kính nằm trên mặt phẳng đó; hai đường kính đó kề nhau và lập với nhau góc $120^\circ \implies \widehat{O_1 O O_2} = 60^\circ$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/figures/fig-02-bai9-h3.svg' | relative_url }}" alt="Hình 3 — Thiết diện xác định bán kính r1 và r2">
  <figcaption>Hình 3</figcaption>
</figure>

Có hai đường tròn tiếp xúc với cả ba đường tròn bán kính $a$; giả sử đường tròn nhỏ có tâm $I_1$, bán kính $r_1$ và đường tròn lớn có tâm $I_2$, bán kính $r_2$.

Giả sử đường tròn tâm $O_1$ tiếp xúc với đường tròn tâm $I_1$ tại $M$ và tiếp xúc với đường tròn tâm $I_2$ tại $N$ (hình 3). Ta có $MN = 2a$, $OM = ON = 2a$. Vậy $\triangle OMN$ là tam giác đều, suy ra:

$$\widehat{N O O_1} = \widehat{O_1 O M} = 30^\circ.$$

Đặt $\widehat{O_1 O I_1} = \alpha$, ta có:

$$r_1 = OM \sin \widehat{M O I_1} = 2a \sin(\alpha - 30^\circ) = 2a(\sin \alpha \cos 30^\circ - \cos \alpha \sin 30^\circ).$$

Từ góc tam diện $O.O_1 O_2 O_3$ dễ dàng tính được $\sin \alpha = \frac{\sqrt{3}}{3}$, $\cos \alpha = \frac{\sqrt{6}}{3}$.

Vậy:

$$r_1 = 2a\left(\frac{\sqrt{3}}{3} \cdot \frac{\sqrt{3}}{2} - \frac{\sqrt{6}}{3} \cdot \frac{1}{2}\right) = 2a\left(\frac{1}{2} - \frac{1}{\sqrt{6}}\right) = a\left(1 - \frac{2}{\sqrt{6}}\right) \implies r_1 = a\left(1 - \frac{\sqrt{6}}{3}\right).$$

$$r_2 = ON \sin \widehat{N O I_2} = 2a \sin(\alpha + 30^\circ) = 2a(\sin \alpha \cos 30^\circ + \cos \alpha \sin 30^\circ) \implies r_2 = a\left(1 + \frac{\sqrt{6}}{3}\right).$$

— **P.H.**
