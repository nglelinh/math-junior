---
layout: thtt_article
title: "Giải bài kỳ trước (T1/493 – T12/493, L1/493 – L2/493)"
slug: 08-giai-bai-ky-truoc-493
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 497
month: "11"
year: 2018
magazine_pages: "22–29"
pages: [28, 29, 30, 31, 33, 34, 35, 37]
lang: vi
permalink: /thtt/497/08-giai-bai-ky-truoc-493/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/493

*Tìm $2018$ số sao cho mỗi số bằng bình phương của tổng các số còn lại.*

**Lời giải.** Gọi $2018$ số cần tìm là $a_1, a_2, a_3, \dots, a_{2018}$. Đặt $s = a_1 + a_2 + a_3 + \dots + a_{2018}$. Theo giả thiết mỗi số bằng bình phương của tổng các số còn lại nên $2018$ số cần tìm đều là các số không âm.

*Cách giải 1.* Giả sử $0 \le a_1 \le a_2 \le a_3 \le \dots \le a_{2018}$ thì theo giả thiết $s - a_1 \ge s - a_2 \ge \dots \ge s - a_{2018}$, do đó

$$a_1 = (s-a_1)^2 \ge (s-a_2)^2 \ge \dots \ge (s-a_{2018})^2 = a_{2018},$$

tức là $a_1 \ge a_2 \ge \dots \ge a_{2018}$. Từ đó và điều giả sử thì $a_1 = a_2 = a_3 = \dots = a_{2018} = a$, tức là $s = 2018a$. Thay vào $a_1 = (s-a_1)^2$ được $a = (2017a)^2 = 2017^2 a^2$, hay là $a(1 - 2017^2 a) = 0$. Xảy ra hai trường hợp sau:
1) Nếu $a = 0$ thì tất cả $2018$ số cần tìm đều bằng $0$, thỏa mãn đề bài;
2) Nếu $a \neq 0$ thì có $2017^2 a = 1$, hay là mỗi số cần tìm đều bằng $a = \dfrac{1}{2017^2} = \dfrac{1}{4068289}$.

*Cách giải 2.* Đặt $a = a_1$ và $b$ là một số tùy ý trong $2017$ số còn lại. Từ giả thiết ta có $a = (s-a)^2$ và $b = (s-b)^2$. Từ đó

$$a - b = (s-a)^2 - (s-b)^2 = (s-a-s+b)(s-a+s-b) = (b-a)(2s-a-b),$$

do đó $(b-a)(2s-a-b+1) = 0$ $(*)$. Do tất cả $2018$ số đều không âm nên $2s-a-b \ge 0$, do đó $2s-a-b+1 \ge 1$. Từ đó và $(*)$ suy ra $b = a$ với $b$ là một số tùy ý trong $2017$ số còn lại, tức là $2018$ số cần tìm đều bằng nhau và bằng $a$. Tiếp tục giải như ở cách 1, dẫn đến kết quả. $\square$

*Nhận xét (Việt Hải):* Một số bạn thiếu lập luận rằng tất cả các số cần tìm đều không âm. Nhiều bạn kết luận là bài toán chỉ có nghiệm gồm $2018$ số $0$.

---

## Bài T2/493

*Tính tổng: $S = (1 + 2\cdot 3 + 3\cdot 5 + \dots + 101\cdot 201) + (1^2 + 2^2 + 3^2 + \dots + 100^2)$.*

**Lời giải.** Biến đổi tổng trên thành như sau:

$$S = 1 + (2\cdot 3 + 1^2) + (3\cdot 5 + 2^2) + (4\cdot 7 + 3^2) + \dots + (101\cdot 201 + 100^2).$$

Đặt $f(n) = n^3$, $n$ là số tự nhiên. Khi đó ta có:

$$f(n+1) - f(n) = (n+1)^3 - n^3 = 3n^2 + 3n + 1 = (n+1)(2n+1) + n^2.$$

Cho $n$ lần lượt từ $0$ đến $100$ thì thu được:

$$S = f(1) - f(0) + f(2) - f(1) + f(3) - f(2) + \dots + f(101) - f(100) = f(101) - f(0) = 101^3. \quad \square$$

*(Nguyễn Thị Trường)*

---

## Bài T3/493

*Tìm các cặp số nguyên dương $m, n$ thỏa mãn $n^3 - 5n + 10 = 2^m$ $(1)$.*

**Lời giải.**
- Với $m \le 2$ thì từ $(1)$ suy ra $n^3 - 5n + 10 = 2^m \le 4 \Rightarrow n^3 - 5n + 6 \le 0$ $(2)$. Mặt khác do $n \in \mathbb{N}^*$ nên $n^3 - 5n + 6 > 0$, điều này mâu thuẫn với $(2)$. Vậy $m > 2$.
- Với $m = 3$ thì thay vào $(1)$ ta có $n^3 - 5n + 10 = 8 \Leftrightarrow (n-2)(n^2+2n-1) = 0$. Do $n \in \mathbb{N}^*$ nên $n^2+2n-1 > 0$, suy ra $n - 2 = 0 \Leftrightarrow n = 2$.
- Với $m \ge 4$ thì biến đổi $(1)$ thành

$$(n-2)(n^2+2n-1) = 8(2^{m-3} - 1). \qquad (3)$$

Nhận thấy $(n^2+2n-1) - (n-2) = n^2 + n + 1 = n(n+1) + 1$ là số lẻ và $n \in \mathbb{N}^*$, nên hai số $n^2+2n-1$ và $n-2$ là hai số tự nhiên khác tính chẵn lẻ. Do đó từ $(3)$ xảy ra hai khả năng:
a) $\begin{cases} n - 2 = 8 \\ n^2 + 2n - 1 = 2^{m-3} - 1 \end{cases} \Leftrightarrow \begin{cases} n = 10 \\ 2^{m-3} = 120. \end{cases}$ Do $2^{m-3}$ là số tự nhiên có chữ số tận cùng khác $0$ nên $2^{m-3} \neq 120$. Vì vậy trường hợp này không xảy ra.
b) $\begin{cases} n - 2 = 2^{m-3} - 1 \\ n^2 + 2n - 1 = 8 \end{cases} \Leftrightarrow \begin{cases} 2^{m-3} = n - 1 \\ n^2 + 2n - 9 = 0. \end{cases}$ Do phương trình $n^2 + 2n - 9 = 0$ không có nghiệm tự nhiên nên trường hợp này cũng không xảy ra.

Vậy có một cặp số nguyên dương duy nhất thỏa mãn là $(m; n) = (3; 2)$. $\square$

*(Phạm Thị Bạch Ngọc)*

---

## Bài T4/493

*Cho tam giác $ABC$ (với $a = BC, \; b = CA, \; c = AB$) có $3\widehat{B} + 2\widehat{C} = 180^\circ$. Chứng minh rằng $b + c \le \dfrac{5}{4}a$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-16-t4-493.svg' | relative_url }}" alt="Hình vẽ Bài T4/493 với tam giác ABC và điểm D trên BC sao cho BD = BA">
<figcaption>Hình vẽ Bài T4/493.</figcaption>
</figure>

**Lời giải.** Từ giả thiết suy ra $3\widehat{B} + 2\widehat{C} = \widehat{A} + \widehat{B} + \widehat{C} \Leftrightarrow \widehat{A} = 2\widehat{B} + \widehat{C} \Leftrightarrow 2\widehat{A} = \widehat{B} + 180^\circ$.

Vậy $BC$ là cạnh lớn nhất trong tam giác $ABC$. Trên cạnh $BC$ lấy điểm $D$ sao cho $BD = BA$. Ta có

$$\widehat{DAC} = \widehat{A} - \widehat{DAB} = \frac{\widehat{B}}{2} + 90^\circ - \left(90^\circ - \frac{\widehat{B}}{2}\right) = \widehat{B}.$$

Suy ra $\triangle CAD \backsim \triangle CBA$ (g.g). Ta có

$$\frac{CA}{CB} = \frac{CD}{CA} \Leftrightarrow b^2 = a(a-c) \Leftrightarrow a(b+c) = a^2 - b^2 + ab \Leftrightarrow a(b+c) = \frac{5}{4}a^2 - \left(\frac{a}{2} - b\right)^2 \le \frac{5}{4}a^2.$$

Do đó $b + c \le \dfrac{5}{4}a$. Đẳng thức xảy ra khi $a = 2b$ và $b + c = \dfrac{5}{4}a$, hay $\dfrac{a}{4} = \dfrac{b}{2} = \dfrac{c}{3}$. $\square$

*(Nguyễn Thanh Hồng)*

---

## Bài T5/493

*Giải hệ phương trình:*

$$\begin{cases} x^2 - y^2 + \sqrt{x} - y + 2 = 0 \\ x + 8y + 4\sqrt{x} - 8\sqrt{y} - 4\sqrt{xy} = 0. \end{cases}$$

**Lời giải.** ĐK: $x \ge 0; \; y \ge 0$. Phương trình thứ nhất trong hệ tương đương với $x^2 + \sqrt{x} = y^2 + y - 2$.
Ta có: $x^2 + \sqrt{x} \ge 0 \Rightarrow y^2 + y - 2 \ge 0 \Rightarrow (y-1)(y+2) \ge 0 \Rightarrow y \ge 1$ $(1)$.
Mặt khác phương trình thứ hai có thể viết thành

$$(x + 4y + 4 - 4\sqrt{xy} + 4\sqrt{x} - 8\sqrt{y}) + 4(y-1) = 0 \Leftrightarrow (\sqrt{x} - 2\sqrt{y} + 2)^2 = 4(1-y) \ge 0 \Rightarrow y \le 1. \qquad (2)$$

Từ $(1), (2)$ suy ra $y = 1$. Thay $y = 1$ vào phương trình thứ hai trong hệ, ta được $x = 0$. Nhận thấy $x = 0; \; y = 1$ thỏa mãn điều kiện bài toán. Vậy hệ phương trình đã cho có nghiệm duy nhất $(x; y) = (0; 1)$. $\square$

*(Nguyễn Anh Dũng)*

---

## Bài T6/493

*Cho $a, b, c$ là các số thực dương thỏa mãn: $a + b + c = 3$. Chứng minh rằng:*

$$\frac{1}{(a+b)^2 + c^2} + \frac{1}{(b+c)^2 + a^2} + \frac{1}{(c+a)^2 + b^2} \le \frac{3}{5}.$$

**Lời giải.** Từ giả thiết ta có $0 < a < 3$ và

$$(b+c)^2 + a^2 = (3-a)^2 + a^2 = 2(a-1)^2 - 2(a-1) + 5 = 2x^2 - (2x - 5),$$

trong đó $x = a - 1, \; -1 < x < 2$. Chú ý

$$[2x^2 - (2x-5)](2x+5) = 2x^2(2x+5) - (4x^2-25) = 2x^2(2x+3) + 25 \ge 25.$$

Vì $1 < 2x + 3$ suy ra $\dfrac{1}{(b+c)^2 + a^2} \le \dfrac{2x+5}{25} = \dfrac{2a+3}{25}$ $(1)$.
Kết hợp với hai kết quả tương tự ta nhận được

$$\frac{1}{(a+b)^2+c^2} + \frac{1}{(b+c)^2+a^2} + \frac{1}{(c+a)^2+b^2} \le \frac{2c+3}{25} + \frac{2a+3}{25} + \frac{2b+3}{25} = \frac{2(a+b+c)+9}{25} = \frac{3}{5}.$$

Đẳng thức xảy ra khi và chỉ khi $a - 1 = b - 1 = c - 1 = 0 \Leftrightarrow a = b = c = 1$. $\square$

*(Nguyễn Minh Đức)*

---

## Bài T7/493

*Giải hệ phương trình:*

$$\begin{cases} x - 1 = \sqrt[4]{9 + 12y - 6y^2} \\ y - 1 = \sqrt[4]{9 + 12x - 6x^2}. \end{cases}$$

**Lời giải.** ĐK: $\begin{cases} x \ge 1, \; y \ge 1 \\ 9 + 12x - 6x^2 \ge 0 \\ 9 + 12y - 6y^2 \ge 0 \end{cases} \Leftrightarrow 1 \le x, y \le \dfrac{\sqrt{10}}{2} + 1$.

Đặt $x - 1 = a, \; y - 1 = b$ với $0 \le a, b \le \dfrac{\sqrt{10}}{2}$, ta thu được hệ phương trình tương đương với hệ ban đầu là

$$\begin{cases} a = \sqrt[4]{15 - 6b^2} \\ b = \sqrt[4]{15 - 6a^2} \end{cases} \Leftrightarrow \begin{cases} a^4 = 15 - 6b^2 \\ b^4 = 15 - 6a^2. \end{cases}$$

- Trong trường hợp $a = b$, ta có phương trình trùng phương $a^4 = 15 - 6a^2$ và nghiệm duy nhất thỏa mãn $0 \le a, b \le \dfrac{\sqrt{10}}{2}$ là $a = b = \sqrt{2\sqrt{6} - 3}$. Thay trở lại $x - 1 = a, \; y - 1 = b$ ta có nghiệm $x = y = 1 + \sqrt{2\sqrt{6} - 3}$.
- Trong trường hợp $a \neq b$, đem trừ theo vế các phương trình của hệ cuối, ta được phương trình $a^4 - b^4 = 6(a^2 - b^2) \Leftrightarrow (a^2 - b^2)(a^2 + b^2 - 6) = 0$. Ta thu được mâu thuẫn vì $a \neq b$ và do $0 \le a, b \le \dfrac{\sqrt{10}}{2}$ nên $a^2 + b^2 - 6 \le 5 - 6 = -1 < 0$.

Tóm lại hệ phương trình có duy nhất một nghiệm $x = y = 1 + \sqrt{2\sqrt{6} - 3}$. $\square$

*(Vũ Đình Hòa)*

---

## Bài T8/493

*Cho lăng trụ tam giác đều $ABC.A'B'C'$. Gọi $\alpha$ là góc giữa đường thẳng $BC'$ và mặt phẳng $(A'BC)$. Chứng minh rằng $\sin\alpha \le 2\sqrt{3} - 3$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-17-t8-493.svg' | relative_url }}" alt="Hình vẽ Bài T8/493 lăng trụ tam giác đều ABC.A'B'C'">
<figcaption>Hình vẽ Bài T8/493.</figcaption>
</figure>

**Lời giải.** Gọi $H$ là hình chiếu vuông góc của $C'$ trên mặt phẳng $(A'BC)$; $I, M$ theo thứ tự là trung điểm của $B'C', BC$. Trong mặt phẳng $(A'IM)$ kẻ $IK \perp A'M$. Khi đó do $BC \perp IM, \; BC \perp A'M$ nên $BC \perp (A'IM) \Rightarrow BC \perp IK$.

Mặt khác $IK \perp A'M$, suy ra $IK \perp (A'BC)$. Từ đó kết hợp với $B'C' \parallel (A'BC)$ ta thấy $IK = C'H$. Gọi $a$ là độ dài cạnh đáy, $h$ là độ dài cạnh bên của lăng trụ $ABC.A'B'C'$. Ta có

$$IK = \frac{IA' \cdot IM}{A'M} = \frac{\dfrac{a\sqrt{3}}{2}\cdot h}{\sqrt{\dfrac{3a^2}{4} + h^2}} = \frac{ah\sqrt{3}}{\sqrt{3a^2 + 4h^2}}, \qquad BC' = \sqrt{BC^2 + CC'^2} = \sqrt{a^2 + h^2}.$$

Từ đây

$$\sin\alpha = \sin\widehat{C'BH} = \frac{C'H}{BC'} = \frac{IK}{BC'} = \frac{ah\sqrt{3}}{\sqrt{3a^2+4h^2}\cdot\sqrt{a^2+h^2}} = \frac{ah\sqrt{3}}{\sqrt{(4h^4+3a^4)+7a^2h^2}}$$

$$\le \frac{ah\sqrt{3}}{\sqrt{4a^2h^2\sqrt{3} + 7a^2h^2}} = \frac{\sqrt{3}}{\sqrt{(2+\sqrt{3})^2}} = 2\sqrt{3} - 3.$$

Đẳng thức xảy ra khi $4h^4 = 3a^4 \Leftrightarrow h = a\sqrt[4]{\dfrac{3}{4}}$. $\square$

*(Hồ Quang Vinh)*

---

## Bài T9/493

*Cho các số dương $a, b$. Chứng minh rằng:*

$$\frac{1}{2}\left[1 - \frac{\min(a, b)}{\max(a, b)}\right]^2 \le \frac{b-a}{a} - \ln b + \ln a \le \frac{1}{2}\left[\frac{\max(a, b)}{\min(a, b)} - 1\right]^2.$$

**Lời giải.** BĐT cần chứng minh tương đương với

$$\frac{1}{2}\left[1 - \frac{\min(a,b)}{\max(a,b)}\right]^2 \le \frac{b}{a} - 1 - \ln\frac{b}{a} \le \frac{1}{2}\left[\frac{\max(a,b)}{\min(a,b)} - 1\right]^2.$$

- Xét hàm số $f(x) = x - 1 - \ln x - \dfrac{1}{2}(1-x)^2$ trên khoảng $(0; +\infty)$. Ta có $f'(x) = 1 - \dfrac{1}{x} + 1 - x = -\dfrac{(x-1)^2}{x} \le 0 \; \forall x > 0$ nên hàm $f$ nghịch biến trên khoảng $(0; +\infty)$.
- Xét hàm số $g(x) = x - 1 - \ln x - \dfrac{1}{2}\left(1 - \dfrac{1}{x}\right)^2$ trên khoảng $(0; +\infty)$. Ta có $g'(x) = 1 - \dfrac{1}{x} - \dfrac{1}{x^2} + \dfrac{1}{x^3} = \dfrac{(x-1)^2(x+1)}{x^3} \ge 0 \; \forall x > 0$ nên hàm $g$ đồng biến trên khoảng $(0; +\infty)$.

Xét hai trường hợp:
- TH1: $a \ge b > 0$. Khi đó $\dfrac{b}{a} \le 1$. Ta có $f\left(\dfrac{b}{a}\right) \ge f(1) = 0$ và $g\left(\dfrac{b}{a}\right) \le g(1) = 0$, suy ra

$$\frac{1}{2}\left(1 - \frac{b}{a}\right)^2 \le \frac{b}{a} - 1 - \ln\frac{b}{a} \le \frac{1}{2}\left(1 - \frac{a}{b}\right)^2. \qquad (3)$$

- TH2: $b \ge a > 0$. Khi đó $\dfrac{b}{a} \ge 1$. Ta có $f\left(\dfrac{b}{a}\right) \le f(1) = 0$ và $g\left(\dfrac{b}{a}\right) \ge g(1) = 0$, suy ra

$$\frac{1}{2}\left(1 - \frac{a}{b}\right)^2 \le \frac{b}{a} - 1 - \ln\frac{b}{a} \le \frac{1}{2}\left(1 - \frac{b}{a}\right)^2. \qquad (6)$$

Từ $(3)$ và $(6)$ ta có điều phải chứng minh. $\square$

*(Trần Hữu Nam)*

---

## Bài T10/493

*Tìm số dương $k$ lớn nhất sao cho: $a^2 + b^2 + c^2 + k(a+b+c) \ge 3 + k(ab+bc+ca)$ $(1)$ đúng với mọi số dương $a, b, c$ thỏa mãn $abc = 1$.*

**Lời giải** *(Dựa trên lời giải của bạn Nguyễn Văn Cảnh, 12A8, THPT An Thới, Mỏ Cày Nam, Bến Tre)*.
Trước hết ta chứng minh: Với mọi số dương $a, b, c$ ta luôn có

$$a^2 + b^2 + c^2 + 2abc + 1 \ge 2(ab + bc + ca). \qquad (2)$$

Thật vậy, theo nguyên lý Dirichlet thì hai trong ba số $a-1, b-1, c-1$ có tích không âm. Giả sử $(a-1)(b-1) \ge 0 \Rightarrow c(a-1)(b-1) \ge 0 \Rightarrow 2abc \ge 2bc + 2ca - 2c$. Vậy chỉ cần chứng minh $a^2 + b^2 + c^2 + 1 \ge 2(ab + c) \Leftrightarrow (a-b)^2 + (c-1)^2 \ge 0$ (đúng). Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$. Vậy BĐT $(2)$ được chứng minh.

Trở lại bài toán: Với mọi $x$ dương, chọn $a = b = x, \; c = \dfrac{1}{x^2}$. Khi đó $a, b, c > 0$ và $abc = 1$, bất đẳng thức $(1)$ trở thành

$$2x^2 + \frac{1}{x^4} + k\left(2x + \frac{1}{x^2}\right) \ge 3 + k\left(x^2 + \frac{2}{x}\right) \Leftrightarrow \frac{(x-1)^2(x+1)^2(2x^2+1)}{x^4} \ge k\frac{(x-1)^3(x+1)}{x^2}$$

$$\Leftrightarrow k \le \frac{(x+1)(2x^2+1)}{x^2(x-1)} \quad \forall x > 1 \Rightarrow k \le \lim_{x \to +\infty} \frac{(x+1)(2x^2+1)}{x^2(x-1)} = 2.$$

Tiếp theo ta chứng minh $(1)$ đúng với $k = 2$. Áp dụng $(2)$ với $a, b, c > 0, \; abc = 1$ ta có $a^2 + b^2 + c^2 + 3 \ge 2(ab + bc + ca)$ $(3)$. Theo bất đẳng thức Cauchy ta có $2(a+b+c) \ge 2 \cdot 3\sqrt[3]{abc} = 6$ $(4)$. Cộng $(3)$ và $(4)$ vế với vế ta được

$$a^2 + b^2 + c^2 + 2(a+b+c) + 3 \ge 2(ab+bc+ca) + 6 \Leftrightarrow a^2 + b^2 + c^2 + 2(a+b+c) \ge 3 + 2(ab+bc+ca).$$

Dấu bằng xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*(Đặng Hùng Thắng)*

---

## Bài T11/493

*Cho dãy số $(x_n)$ xác định như sau:*

$$\begin{cases} x_2 = x_3 = 1 \\ (n+1)(n-2)x_{n+1} = (n^3 - n^2 - n)x_n - (n-1)^3 x_{n-1}, \quad \forall n \ge 3. \end{cases} \qquad (1)$$

*Tìm tất cả các số nguyên dương $n$ sao cho $x_n$ là số nguyên.*

**Lời giải.** Ta viết lại $(1)$ dưới dạng

$$\begin{cases} a_2 = 2, \; a_3 = 3 \\ (n-2)a_{n+1} = (n^2 - n - 1)a_n - (n-1)^2 a_{n-1}, \quad \forall n \ge 3, \end{cases} \qquad (2)$$

trong đó $a_n = nx_n, \; n \ge 2$. Để ý rằng

$$(n-2)a_{n+1} = (n^2-n-1)a_n - (n-1)^2 a_{n-1} \Leftrightarrow \frac{a_{n+1}-a_n}{n-1} = (n-1)\frac{a_n - a_{n-1}}{n-2}, \quad \forall n \ge 3,$$

nên có thể viết $(2)$ dưới dạng $b_n = (n-1)b_{n-1}, \; b_2 = 1$, trong đó $b_n = \dfrac{a_{n+1}-a_n}{n-1}$. Suy ra $b_n = (n-1)!$ nên $a_{n+1} - a_n = (n-1)b_n = (n-1)\cdot(n-1)! = n! - (n-1)!$. Do đó

$$a_n = a_2 + \sum_{k=2}^{n-1} (a_{k+1} - a_k) = 2 + (n-1)! - 1! = 1 + (n-1)!.$$

Suy ra $x_n = \dfrac{a_n}{n} = \dfrac{1 + (n-1)!}{n}, \; \forall n \ge 2$.
Vậy nên $x_n \in \mathbb{Z}$ khi $\dfrac{1 + (n-1)!}{n} \in \mathbb{Z}$. Theo định lý Wilson thì $\dfrac{1+(n-1)!}{n} \in \mathbb{Z}$ khi và chỉ khi $n$ là số nguyên tố. Vậy $x_n$ là số nguyên khi $n$ là số nguyên tố. $\square$

*(Nguyễn Văn Mậu)*

---

## Bài T12/493

*Cho tứ giác nội tiếp $ABCD$. $K$ là giao điểm của $AC$ và $BD$. $M, N, P, Q$ theo thứ tự là hình chiếu của $K$ trên $AB, BC, CD, DA$. $X, Y, Z, T$ theo thứ tự là hình chiếu của $K$ trên $MN, NP, PQ, QM$. Chứng minh rằng diện tích của hai tứ giác $AXCZ$ và $BYDT$ là bằng nhau.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-18-t12-493.svg' | relative_url }}" alt="Hình vẽ Bài T12/493 tứ giác nội tiếp ABCD với các hình chiếu M, N, P, Q và X, Y, Z, T">
<figcaption>Hình vẽ Bài T12/493.</figcaption>
</figure>

**Lời giải** *(Theo bạn Võ Minh Quân, 11T, THPT chuyên Thăng Long, TP. Đà Lạt, Lâm Đồng)*.
Dễ thấy các bộ bốn điểm $(A, K, M, Q)$, $(M, K, X, T)$, $(B, K, M, N)$ cùng thuộc một đường tròn $(1)$.
Theo giả thiết, $KM \perp MB, \; KX \perp MN$ $(2)$.
Dễ thấy các tam giác $KAD, KBC$ đồng dạng ngược hướng. Từ đó, chú ý rằng $KQ \perp AD, \; KN \perp BC$, suy ra các tam giác $KAQ, KBN$ đồng dạng ngược hướng $(3)$.
Từ $(1)$, $(2)$ và $(3)$ suy ra

$$(AB, TX) \equiv (MA, MQ) + (TM, TX) \equiv (KA, KQ) + (KM, KX) \pmod\pi$$

$$\equiv (KA, KQ) + (MB, MN) \equiv -(KB, KN) + (KB, KN) \equiv 0 \pmod\pi.$$

Do đó $AB \parallel TX$. Điều đó có nghĩa là $S_{ATX} = S_{BTX}$.
Tương tự $S_{CXY} = S_{BXY}, \; S_{CYZ} = S_{DYZ}, \; S_{AZT} = S_{DZT}$.
Cộng vế với vế bốn đẳng thức trên, ta có

$$S_{AXCZ} = S_{ATX} + S_{CXY} + S_{CYZ} + S_{AZT} + S_{XYZT} = S_{BTX} + S_{BXY} + S_{DYZ} + S_{DZT} + S_{XYZT} = S_{BYDT}. \quad \square$$

*(Nguyễn Minh Hà)*

---

## Bài L1/493

*Hai điểm $A, B$ nằm trên cùng một đường thẳng đi qua một nguồn âm và ở khác phía so với nguồn âm. Biết mức cường độ âm tại $A$ và tại trung điểm $AB$ lần lượt là $60\text{ dB}$ và $55\text{ dB}$. Xác định mức cường độ âm tại $B$.*

**Lời giải.** Gọi $M$ là trung điểm của $AB$. Do $L_A > L_M$ và $A, B$ nằm về hai phía của nguồn âm $O$ nên $OM = \dfrac{OB - OA}{2}$ $(1)$.
Mặt khác: $L_A - L_M = 20\log\dfrac{OM}{OA} = 5$; suy ra $\log\dfrac{OM}{OA} = \dfrac{1}{4}$ hay $OM = \sqrt[4]{10}\,OA$ $(2)$.
Từ $(1)$ và $(2)$ ta tìm được: $OB = OA(1 + 2\sqrt[4]{10})$ $(3)$.
Do đó: $L_A - L_B = 20\log\dfrac{OB}{OA}$ $(4)$.
Từ $(3)$ và $(4)$ ta tìm được: $L_B = 60 - 20\log(1 + 2\sqrt[4]{10}) \approx 46{,}8\text{ dB}$. $\square$

*(Nguyễn Xuân Quang)*

---

## Bài L2/493

*Đoạn mạch điện $AB$ mắc nối tiếp theo thứ tự lần lượt gồm cuộn dây thuần cảm, điện trở thuần $R = 60\,\Omega$ và tụ điện. Gọi $M$ và $N$ là điểm nối giữa cuộn cảm với điện trở và điện trở với tụ điện. Đặt vào hai đầu đoạn mạch $AB$ điện áp xoay chiều có biểu thức $u = U\sqrt{2}\cos\omega t\text{ (V)}$ thì thấy điện áp ở hai đầu đoạn mạch $AN$ và điện áp ở hai đầu đoạn mạch $MB$ biến thiên theo thời gian như đồ thị (hình vẽ). Hệ số công suất của mạch $AB$ lúc đó là $k = \dfrac{\sqrt{3}}{2}$. Xác định điện dung của tụ điện.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-19-l2-493.svg' | relative_url }}" alt="Đồ thị điện áp u_AN và u_MB theo thời gian t cho Bài L2/493">
<figcaption>Đồ thị điện áp Bài L2/493.</figcaption>
</figure>

**Lời giải.** Điện áp ở $u_{AN}$ và $u_{MB}$ dao động vuông pha với nhau: $\tan\varphi_{AN}\cdot\tan\varphi_{MB} = 1$, suy ra $\dfrac{Z_L}{R}\cdot\dfrac{Z_C}{R} = 1$ $(1)$.

$U_{0AN} > U_{0MB}$ suy ra $Z_L > Z_C$.

$$k = \frac{R}{Z} = \frac{1}{\sqrt{1 + \left(\dfrac{Z_L - Z_C}{R}\right)^2}} \Rightarrow Z_L - Z_C = R\sqrt{\frac{1}{k^2} - 1}. \qquad (2)$$

Từ $(1)$ và $(2)$: $Z_C^2 + R\sqrt{\dfrac{1}{k^2} - 1}\cdot Z_C - R^2 = 0$, thay số: $Z_C = 45\,\Omega \Rightarrow C = \dfrac{2\cdot 10^{-3}}{9\pi}\text{ (F)}$. $\square$

*(Đinh Thị Thái Quỳnh)*
