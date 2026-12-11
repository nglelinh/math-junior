---
layout: thtt_article
title: "Giải các bài toán kỳ trước (Bài 1/98 – Bài 10/98)"
slug: "03-giai-bai-ky-truoc-98"
section: "Giải bài kỳ trước"
issue: 101
month: "3–4"
year: 1978
magazine_pages: "5–9"
lang: vi
permalink: /thtt/101/03-giai-bai-ky-truoc-98/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 101, tr. 5)</figcaption>
</figure>

## Bài 1/98

**Đề bài.** Cho $a$ và $b$ là hai số nguyên tố cùng nhau. Đặt

$$A_k = a^{2k} + b^{2k},\quad k = 1, 2, \dots; \qquad B = a + b.$$

Chứng minh rằng $A_k$ và $B$ không có ước số chung nào khác $1$ và $2$.

*Lời giải.* Ta có:

$$\begin{aligned}
A_k &= a^{2k} + b^{2k} = (a^{2k} - b^{2k}) + 2b^{2k} \\
&= (a^2 - b^2)C + 2b^{2k} \qquad (C \text{ nguyên}) \\
&= (a + b)(a - b)C + 2b^{2k} \\
&= B \cdot D + 2b^{2k} \qquad (D \text{ nguyên}).
\end{aligned}$$

Qua đó ta thấy, nếu $d$ là ước số chung của $A_k$ và $B$ thì $d$ là ước số của $2b^{2k}$. Tương tự $d$ cũng là ước số của $2a^{2k}$.

Nếu ký hiệu $(n, m)$ là ước số chung lớn nhất của hai số $n$ và $m$, thì từ điều đã cho $(a, b) = 1$ ta có thể suy ra $(a^{2k}, b^{2k}) = 1$ và do đó $(2a^{2k}, 2b^{2k}) = 2$. Vì $d$ là ước số chung của $2a^{2k}$ và $2b^{2k}$ nên $2 \;\vdots\; d$. Vậy ước số chung $d$ của $A_k$ và $B$ chỉ có thể là $1$ hoặc $2$. Dễ thấy rằng nếu $a$ và $b$ là những số lẻ thì $d = 1$ và $2$, trong những trường hợp còn lại $d = 1$.

*Nhận xét.* Nhiều bạn học sinh ở Hà Bắc, Hà Nội, TP. Hồ Chí Minh, ĐHSP Vinh và Vĩnh Phú đã gửi lời giải tốt cho bài toán này.

*C.T.*

## Bài 2/98

**Đề bài.** Chứng minh rằng với mọi số tự nhiên $n$ và $k$, các số dạng

$$(k + 1)^{6n-2} + k^{6n-2} + 1$$

có ít nhất một ước số là số chính phương khác $1$.

*Lời giải (của bạn Dương Tấn Thành, lớp $A_08$ ĐHTH Hà Nội).*

Biến đổi biểu thức cho trước ta được:

$$\begin{aligned}
(k + 1)^{6n-2} + k^{6n-2} + 1 &= (k + 1)^{6n-2} + (k + 1) + k^{6n-2} - k \\
&= (k + 1)\bigl[(k + 1)^{3(2n-1)} + 1\bigr] + k\bigl[k^{3(2n-1)} - 1\bigr] \\
&= (k + 1)\bigl[(k + 1)^3 + 1\bigr]\bigl[(k + 1)^{3(2n-2)} - (k + 1)^{3(2n-3)} + \dots + (-1)^{i+1}(k + 1)^{3(2n-i-1)} + \dots + 1\bigr] \\
&\quad + k(k^3 - 1)\bigl[k^{3(2n-2)} + k^{3(2n-3)} + \dots + k^{3(2n-i-1)} + \dots + 1\bigr] \\
&= (k + 1)(k + 2)(k^2 + k + 1)\Bigl\{\bigl[(k + 1)^{3(2n-2)} + (k + 1)^{3(2n-3)}\bigr] - \dots \\
&\qquad + (-1)^{i+1} i \bigl[(k + 1)^{3(2n-i-1)} + (k + 1)^{3(2n-i-2)}\bigr] + \dots - (2n - 2)\bigl[(k + 1)^3 - 1\bigr] + 2n - 1\Bigr\} \\
&\quad + k(k - 1)(k^2 + k + 1)\Bigl\{\bigl[k^{3(2n-2)} - k^{3(2n-3)}\bigr] + 2\bigl[k^{3(2n-3)} - k^{3(2n-4)}\bigr] + \dots \\
&\qquad + i\bigl[k^{3(2n-i-1)} - k^{3(2n-i-2)}\bigr] + \dots + (2n - 2)(k^3 - 1) + 2n - 1\Bigr\}.
\end{aligned}$$

Với mỗi $i = 1, 2, \dots, 2n - 2$ ta có:

1. $(k + 1)^{3(2n-i-1)} + (k + 1)^{3(2n-i-2)} = (k + 1)^{3(2n-i-2)}\bigl[(k + 1)^3 + 1\bigr] = (k + 1)^{3(2n-i-2)}(k + 2)(k^2 + k + 1)$,
2. $k^{3(2n-i-1)} - k^{3(2n-i-2)} = k^{3(2n-i-2)}(k^3 - 1) = k^{3(2n-i-2)}(k - 1)(k^2 + k + 1)$.

Thay hai đẳng thức này vào biểu thức trên ta được:

$$\begin{aligned}
(k + 1)^{6n-2} + k^{6n-2} + 1 &= (k^2 + k + 1)^2 p + (2n - 1)(k + 1)(k + 2)(k^2 + k + 1) \\
&\quad + (k^2 + k + 1)^2 q + (2n - 1)(k - 1)k(k^2 + k + 1) \\
&= (k^2 + k + 1)^2 (p + q) + (2n - 1)(k^2 + k + 1)(k^2 - k + k^2 + 3k + 2) \\
&= (k^2 + k + 1)^2 (p + q + 4n - 2),
\end{aligned}$$

trong đó $p, q$ là những số tự nhiên.

Vậy $(k + 1)^{6n-2} + k^{6n-2} + 1$ có một ước số là số chính phương $(k^2 + k + 1)^2 \ne 1$, với mọi số tự nhiên $n$ và $k$.

*C.T.*

## Bài 3/98

**Đề bài.** Trên hai cạnh $BC$ và $CA$ của một tam giác đều $ABC$ người ta lấy tương ứng hai điểm $M$ và $N$ sao cho $BM = CN$. Tìm quỹ tích điểm giữa của $MN$ khi $M$ và $N$ chạy trên $BC$ và $CA$. Từ đó suy ra vị trí của $M$ khi độ dài của $MN$ có giá trị nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-03-bai3-h1.svg' | relative_url }}" alt="Bài 3/98: Tam giác đều ABC, tam giác đều MNP cùng tâm O, đường trung bình EF và trung điểm I của MN">
  <figcaption>Minh họa lời giải Bài 3/98</figcaption>
</figure>

*Lời giải.* Trên $AB$ lấy điểm $P$ sao cho $AP = BM$. Dễ chứng minh được rằng tam giác $MNP$ là tam giác đều và có cùng tâm $O$ với tam giác $ABC$. Như vậy nếu gọi $I$ là điểm giữa của $MN$ thì $OI \perp MN$. Gọi $E$ và $F$ tương ứng là các điểm giữa của $BC$ và $AC$. Thế thì các tứ giác $OEMI$ và $OINF$ nội tiếp được đường tròn. Từ đó ta có:

$$\widehat{MIE} = \widehat{MOE} \qquad \text{và} \qquad \widehat{NIF} = \widehat{NOF}.$$

Nhưng hai tam giác $OME$ và $ONF$ bằng nhau nên $\widehat{MOE} = \widehat{NOF}$.

Vậy $\widehat{MIE} = \widehat{NIF}$, tức là ba điểm $E, I, F$ thẳng hàng. Do đó trung điểm $I$ của $MN$ nằm trên đường trung bình $EF$ của tam giác $CAB$.

*Đảo lại,* nếu $I$ là điểm bất kỳ trên $EF$, qua $I$ ta kẻ đường thẳng cắt $BC$ và $AC$ tương ứng ở $M$ và $N$ sao cho $BM = CN$, thì rõ ràng $I$ là điểm giữa của $MN$ (vì phần thuận đã chứng minh được nếu $M$ và $N$ trên $BC$ và $CA$ thỏa mãn $BM = CN$ thì điểm giữa của $MN$ nằm trên $EF$, mà $MN$ và $EF$ chỉ cắt nhau ở $1$ điểm).

*Kết luận:* Quỹ tích điểm giữa của $MN$ là đường trung bình $EF$ của tam giác $CAB$.

Ta có nhận xét là tỷ số $IO : IM$ không đổi bằng $1 : \sqrt{3}$. Do đó $MN$ có giá trị nhỏ nhất khi $IO$ có giá trị nhỏ nhất. $I$ chạy trên $EF$ nên $OI$ nhỏ nhất khi $OI \perp EF$, tức là khi $M$ trùng với $E$ ($N$ trùng với $F$).

*Nhận xét.* Một số bạn còn giải theo cách khác cũng ngắn gọn; nhưng khi tìm vị trí của $M$ khi $MN$ có giá trị nhỏ nhất thì các cách giải đó không sử dụng đến quỹ tích đã tìm ra, như vậy không đáp ứng được yêu cầu của bài toán.

*T.T.*

## Bài 4/98

**Đề bài.** Giải hệ bất phương trình:

$$\begin{cases}
x_1(x_2 - x_3 + x_4) < 0 \\
x_2(x_3 - x_4 + x_5) < 0 \\
\dots\dots\dots\dots\dots\dots \\
x_8(x_9 - x_1 + x_2) < 0 \\
x_9(x_1 - x_2 + x_3) < 0
\end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-03-bai4-h2.svg' | relative_url }}" alt="Bài 4/98: Sắp xếp 9 số x1 đến x9 trên đường tròn theo chiều kim đồng hồ">
  <figcaption>Sắp xếp $x_1, x_2, \dots, x_9$ trên đường tròn để xét dấu</figcaption>
</figure>

*Lời giải.* Hệ đã cho không có nghiệm.

Giả thiết trái lại rằng hệ đã cho có nghiệm $(x_1, x_2, \dots, x_9)$. Dĩ nhiên khi đó $x_i \ne 0$ với mọi $i = 1, 2, \dots, 9$. Ta hãy xét dấu các $x_i$. Đặt các số ấy trên đường tròn theo hình vẽ, ta thấy rằng phải có $2$ số liên tiếp có cùng dấu (vì số các $x_i$ là lẻ). Bằng cách hoán vị vòng quanh nếu cần ta có thể giả thiết $x_1, x_2$ cùng dấu.

1. Giả thiết $x_1 > 0$ và $x_2 > 0$. Khi đó từ hai bất phương trình đầu suy ra:

$$x_2 - x_3 + x_4 < 0 \tag{*}$$

$$x_3 - x_4 + x_5 < 0.$$

Cộng lại ta được $x_2 + x_5 < 0$, mà $x_2 > 0$, vậy $x_5 < 0$.

Xét dấu của $x_3$. Nếu $x_3 > 0$ thì kết hợp lập luận trên với $x_2 > 0$ ta suy ra $x_6 < 0$. Từ $x_5 < 0,\; x_6 < 0$ suy ra $x_9 > 0$. Từ $x_9 > 0,\; x_1 > 0$ suy ra $x_4 < 0$. Từ $x_4 < 0,\; x_5 < 0$ suy ra $x_8 > 0$. Từ $x_8 > 0,\; x_9 > 0$ suy ra $x_3 < 0$, mâu thuẫn! Vì vậy phải có $x_3 < 0$.

Lại xét dấu của $x_4$. Nếu $x_4 < 0$ thì từ $x_3 < 0,\; x_4 < 0$ suy ra $x_7 > 0$. Từ $x_4 < 0,\; x_5 < 0$ suy ra $x_8 > 0$. Từ $x_7 > 0,\; x_8 > 0$ suy ra $x_2 < 0$, mâu thuẫn! Thành thử phải có $x_4 > 0$.

Nhưng vì $x_2 > 0,\; x_3 < 0,\; x_4 > 0$ nên $x_2 - x_3 + x_4 > 0$, trái với $(*)$.

2. Nếu $x_1 < 0,\; x_2 < 0$ thì bất đẳng thức $(*)$ và tất cả các bất đẳng thức sau đó đều đổi chiều, cũng dẫn đến mâu thuẫn.

Cả hai trường hợp đều dẫn đến mâu thuẫn, chứng tỏ hệ bất phương trình đã cho vô nghiệm.

*(Một số bạn học sinh ở Hải Hưng và Hà Nội đã gửi lời giải tương đối tốt cho bài này.)*

*T.T.*

## Bài 5/98

**Đề bài.** Chứng minh bất đẳng thức

$$\frac{1}{n + 1} + \frac{1}{n + 1 + n^2} \ge \frac{1}{n + m} + \frac{1}{n + 1 + \left[\dfrac{n^2}{m}\right]},$$

trong đó $n$ và $m$ là hai số nguyên dương tùy ý và $[a]$ là phần nguyên của số $a$.

*Lời giải (của bạn Ngô Hữu Liêm, lớp 11 Bùi Thị Xuân, TP. Hồ Chí Minh và Trần Cao Sơn, lớp 9 chuyên toán ĐHSP Vinh).*

Với $m = 1$ bất đẳng thức đã cho là một đồng nhất thức. Với $m > 1$ ta xét các trường hợp:

1. **$1 \le n^2 < m$.** Bất đẳng thức đã cho trở thành

$$\frac{1}{n + 1} + \frac{1}{n + 1 + n^2} \ge \frac{1}{n + m} + \frac{1}{n + 1},$$

hay

$$\frac{1}{n + 1 + n^2} \ge \frac{1}{n + m}.$$

Bất đẳng thức này đúng, bởi vì $n$ và $m$ là hai số nguyên dương và nếu $m > n^2$ thì $m \ge 1 + n^2$, do đó $n + m \ge n + 1 + n^2$.

2. **$1 < m = n^2$.** Bất đẳng thức đã cho trở thành

$$\frac{1}{n + 1} + \frac{1}{n + 1 + n^2} \ge \frac{1}{n + n^2} + \frac{1}{n + 2}.$$

Bất đẳng thức này tương đương với

$$\frac{1}{n + 1} - \frac{1}{n + 2} \ge \frac{1}{n + n^2} - \frac{1}{n + n^2 + 1},$$

hay

$$\frac{1}{(n + 1)(n + 2)} \ge \frac{1}{(n + n^2)(n + n^2 + 1)}.$$

Bất đẳng thức này hiển nhiên đúng bởi vì $n + n^2 \ge n + 1$ và $n + n^2 + 1 \ge n + 2$.

3. **$1 < m < n^2$.** Trước hết ta để ý rằng nếu $n^2 = pm + q$ với $p$ nguyên dương và $q$ nguyên, $0 \le q \le m - 1$, thì

$$\left[\frac{n^2}{m}\right] = \frac{n^2}{m} - \frac{q}{m} \ge \frac{n^2}{m} - \frac{m - 1}{m} > 0.$$

Từ đây ta suy ra

$$\frac{1}{n + 1 + \dfrac{n^2}{m} - 1 + \dfrac{1}{m}} \ge \frac{1}{n + 1 + \left[\dfrac{n^2}{m}\right]},$$

hay

$$\frac{m}{n^2 + 1 + nm} \ge \frac{1}{n + 1 + \left[\dfrac{n^2}{m}\right]}.$$

Vì vậy để có bất đẳng thức cần chứng minh, ta hãy chứng tỏ rằng

$$\frac{1}{n + 1} + \frac{1}{n + 1 + n^2} \ge \frac{1}{n + m} + \frac{m}{n^2 + 1 + nm}. \tag{*}$$

Bất đẳng thức này tương đương với

$$\frac{1}{n + 1} - \frac{1}{n + m} \ge \frac{m}{n^2 + 1 + nm} - \frac{1}{n^2 + 1 + n},$$

hay

$$\frac{m - 1}{(n + 1)(n + m)} \ge \frac{(m - 1)(n^2 + 1)}{(n^2 + 1 + nm)(n^2 + 1 + n)}.$$

Vì $m > 1$ nên bất đẳng thức này tương đương với

$$\frac{1}{(n + 1)(n + m)} \ge \frac{n^2 + 1}{(n^2 + 1 + nm)(n^2 + 1 + n)},$$

hay $(n^2 + 1 + nm)(n^2 + 1 + n) \ge (n^2 + 1)(n + 1)(n + m)$, hay sau khi khai triển cả hai vế và rút gọn:

$$n^2 + 1 \ge m.$$

Bất đẳng thức này đúng vì ta đã giả thiết rằng $n^2 > m$. Thành thử ta có $(*)$ và từ đó suy ra bất đẳng thức cần chứng minh.

*T.T.*

## Bài 6/98

Xem **Bài toán 2** trong bài *[Áp dụng một tính chất của hàm số liên tục để giải toán]({{ '/thtt/101/02-ap-dung-mot-tinh-chat-cua-ham-so-lien-tuc-de-giai-toan/' | relative_url }})* trong cùng số báo này. Cách giải bài toán 2 trong bài báo đó tương tự cách giải của các bạn Đặng Ngọc Long và Nguyễn Quang Thịnh (10I Chu Văn An, Hà Nội).

## Bài 7/98

**Đề bài.** Cho phương trình

$$x^{12} - 4x^4\sqrt{x^n - 1} + 1 = 0.$$

Với những giá trị nào của $n$ thì phương trình trên vô nghiệm; tồn tại ít nhất một nghiệm?

*Lời giải.* Trước hết ta nhận xét rằng chỉ cần xét bài toán với $x > 0$, vì rằng với $n$ lẻ thì $x > 0$ mới có nghĩa còn với $n$ chẵn thì nếu $x_0$ là một nghiệm thì $-x_0$ cũng là nghiệm. Vậy $x^n - 1 \ge 0 \Rightarrow x \ge 1$ ($x = 1$ không phải là nghiệm).

Ta có $x^{12} + 1 = (x^4 + 1)(x^8 - x^4 + 1)$.

Áp dụng bất đẳng thức Cô-si:

$$x^4 + 1 \ge 2\sqrt{x^4 \cdot 1} = 2x^2,$$

$$x^8 - x^4 + 1 = x^4(x^4 - 1) + 1 \ge 2\sqrt{x^4(x^4 - 1) \cdot 1} = 2x^2\sqrt{x^4 - 1}.$$

Vậy

$$x^{12} + 1 \ge 4x^4\sqrt{x^4 - 1} > 4x^4\sqrt{x^3 - 1} > 4x^4\sqrt{x^2 - 1} > 4x^4\sqrt{x - 1} > 0$$

(với $x > 1$; hơn nữa dấu bằng ở $x^{12} + 1 = 4x^4\sqrt{x^4 - 1}$ đòi hỏi đồng thời $x^4 = 1$ và $x^4(x^4 - 1) = 1$, vô lý).

Vậy nên phương trình $x^{12} - 4x^4\sqrt{x^n - 1} + 1 = 0$ vô nghiệm với $n = 1, 2, 3, 4$.

Ta chứng minh rằng với $n \ge 5$ phương trình bao giờ cũng có nghiệm.

- Xét $n = 5$. Đặt $f(x) = x^{12} - 4x^4\sqrt{x^5 - 1} + 1$. $f(x)$ là một hàm liên tục trên $[1, +\infty)$. Mặt khác ta thấy với $x = 1$ thì $f(1) = 2 > 0$; với $x = 1{,}2$ thì

$$x^{12} + 1 = (1{,}2)^{12} + 1 < 10, \qquad 4x^4\sqrt{x^5 - 1} = 4(1{,}2)^4\sqrt{(1{,}2)^5 - 1} > 10,$$

suy ra $f(1{,}2) < 0$. Theo tính chất của hàm số liên tục, tồn tại $x_0 \in [1;\; 1{,}2]$ sao cho $f(x_0) = 0$; $x_0$ là nghiệm của phương trình.

- Với $n > 5$ thì $f(1) = 2 > 0$ và với $x = 1{,}2$ thì $x^{12} + 1 < 10$ còn $4x^4\sqrt{x^n - 1} > 4x^4\sqrt{x^5 - 1} > 10$ nên $f(1{,}2) < 0$. Lý luận tương tự như trên ta thấy với $n > 5$ tồn tại một $x_0 \in [1;\; 1{,}2]$ sao cho $f(x_0) = 0$, tức là $x_0$ là nghiệm của phương trình.

## Bài 8/98

**Đề bài.** Chứng minh rằng trong $1900$ số tự nhiên liên tiếp tồn tại một số có tổng các chữ số chia hết cho $27$.

*Lời giải (của nhiều bạn).* Ta xét $1900$ số tự nhiên liên tiếp bất kỳ:

$$N,\; N + 1,\; N + 2,\; \dots,\; N + 1899. \tag{*}$$

Trong $1000$ số $N,\; N + 1,\; N + 2,\; \dots,\; N + 999$ phải có một số tận cùng bằng ba chữ số $0$. Ta gọi số này là $N_0$ và giả sử $N_0$ có tổng các chữ số là $n$. Khi đó tổng các chữ số của $27$ số

$$\begin{aligned}
&N_0,\; N_0 + 1,\; \dots,\; N_0 + 9,\; N_0 + 19,\; N_0 + 29,\; N_0 + 39,\; N_0 + 49,\; N_0 + 59, \\
&N_0 + 69,\; N_0 + 79,\; N_0 + 89,\; N_0 + 99,\; N_0 + 199,\; N_0 + 299,\; N_0 + 399, \\
&N_0 + 499,\; N_0 + 599,\; N_0 + 699,\; N_0 + 799,\; N_0 + 899
\end{aligned}$$

lần lượt là $n,\; n + 1,\; n + 2,\; \dots,\; n + 26$.

Do $N_0 \le N + 999$, nên $N_0 + 899 < N + 1899$, tức là $27$ số đang xét đều thuộc dãy $(*)$.

Trong $1900$ số tự nhiên liên tiếp bất kỳ ta đã chỉ ra một dãy gồm $27$ số có tổng các chữ số lập thành $27$ số tự nhiên liên tiếp, vì vậy phải có một số trong dãy có tổng các chữ số chia hết cho $27$ (đpcm).

*(Một số bạn hiểu đầu bài sai nên chỉ chứng minh cho $1900$ số tự nhiên từ $1$ đến $1900$.)*

## Bài 9/98

**Đề bài.** Chứng minh rằng phương trình

$$64x^6 - 96x^4 + 36x^2 - 3 = 0 \tag{*}$$

có nghiệm $x_0$ thỏa mãn điều kiện

$$\frac{\sqrt{2 + \sqrt{2 + \sqrt{2}}}}{2} < x_0 < \frac{\sqrt{2 + \sqrt{2 + \sqrt{3}}}}{2}. \tag{**}$$

*Lời giải (của bạn Đào Dũng, Hải Hưng, tỉnh Sơn La; nhiều bạn khác ở Quảng Ninh, ĐHSP Vinh, TP. Hồ Chí Minh và Hải Phòng cũng có cách giải tương tự).*

Từ công thức $\cos^2\alpha = \dfrac{1 + \cos 2\alpha}{2}$ ta suy ra

$$\cos\frac{\alpha}{4} = \frac{\sqrt{2 + \sqrt{2 + 2\cos\alpha}}}{2} \qquad \text{với } 0 < \alpha < \frac{\pi}{2}.$$

Theo công thức này ta có:

$$\cos\frac{\pi}{16} = \frac{\sqrt{2 + \sqrt{2 + \sqrt{2}}}}{2} \qquad \text{và} \qquad \cos\frac{\pi}{24} = \frac{\sqrt{2 + \sqrt{2 + \sqrt{3}}}}{2}.$$

Nghiệm $x_0$ của phương trình $(*)$ ta có thể tìm được dưới dạng $x_0 = \cos\beta$, sao cho $\pi/24 < \beta < \pi/16$ (điều kiện này tương đương với điều kiện $(**)$).

Ta có phương trình:

$$\begin{aligned}
(*) &\iff 64\cos^6\beta - 96\cos^4\beta + 36\cos^2\beta - 2 = 1 \\
&\iff 2\bigl[2(16\cos^6\beta - 24\cos^4\beta + 9\cos^2\beta) - 1\bigr] = 1 \\
&\iff 2(4\cos^3\beta - 3\cos\beta)^2 - 1 = \frac{1}{2} \\
&\iff 2\cos^2 3\beta - 1 = \frac{1}{2} \qquad (\text{do } \cos 3\beta = 4\cos^3\beta - 3\cos\beta) \\
&\iff \cos 6\beta = \frac{1}{2} \\
&\iff \beta = \pm \frac{\pi}{18} + \frac{k\pi}{3} \qquad (k = 0, 1, 2, \dots).
\end{aligned}$$

Lấy $\beta = \pi/18$ ta được $\pi/24 < \beta < \pi/16$ và nghiệm $x_0 = \cos\dfrac{\pi}{18}$ thỏa mãn điều kiện $(**)$.

*Nhận xét.* Ngoài cách giải trên, nhiều bạn ở ĐHSP Vinh, ĐHTH Hà Nội, Hà Bắc và Chu Văn An Hà Nội đã giải bài toán này bằng cách đặt

$$a = \frac{\sqrt{2 + \sqrt{2 + \sqrt{2}}}}{2}, \qquad b = \frac{\sqrt{2 + \sqrt{2 + \sqrt{3}}}}{2}, \qquad f(x) = 64x^6 - 96x^4 + 36x^2 - 3,$$

rồi chứng minh $f(a) < 0,\; f(b) > 0$ và áp dụng tính liên tục của hàm số $f(x)$ (xem *Bài toán 1* trong bài *[Áp dụng một tính chất của hàm số liên tục để giải toán]({{ '/thtt/101/02-ap-dung-mot-tinh-chat-cua-ham-so-lien-tuc-de-giai-toan/' | relative_url }})* cùng số báo này).

*C.T.*

## Bài 10/98

**Đề bài.** Cho tam giác $ABC$ cố định trong mặt phẳng $P$. Gọi $M$ là một điểm bất kỳ trong không gian; $B', C'$ là hình chiếu của $B, C$ xuống $AM$. Hãy tìm quỹ tích của $M$ sao cho tích $AM \cdot B'C'$ không đổi.

*Lời giải (của bạn Nguyễn Hồng Thái, 10I Chu Văn An, Hà Nội).*

Qua $A$ ta kẻ đường thẳng $d \parallel BC$. Lấy $P$ trên $d$ sao cho $AP = BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-03-bai10-h3.svg' | relative_url }}" alt="Bài 10/98: Đường thẳng d qua A song song BC, điểm P trên d với AP = BC, và các hình chiếu B', C', P', M'">
  <figcaption>Minh họa lời giải Bài 10/98</figcaption>
</figure>

*Phần thuận:* Gọi $P'$ là hình chiếu của $P$ trên $AM$ thì ta có $AP' = B'C'$.

Gọi $M'$ là hình chiếu của $M$ trên $d$ thì rõ ràng tứ giác $MM'PP'$ nội tiếp được đường tròn. Từ đó ta có:

$$AM' \cdot AP = AM \cdot AP'. \tag{1}$$

Thay $AP = BC$ và $AP' = B'C'$ vào $(1)$ ta được:

$$AM' \cdot BC = AM \cdot B'C'. \tag{2}$$

Vì $AM \cdot B'C' = k$ không đổi, nên từ $(2)$ ta suy ra $AM' = k/BC$ không đổi.

Vậy $M$ chỉ có thể nằm trên một trong hai mặt phẳng vuông góc với $d$ (cũng là vuông góc với $BC$) và cùng cách $A$ một khoảng bằng $AM' = k/BC$.

*Phần đảo:* Lấy $M$ là điểm bất kỳ trên một trong hai mặt phẳng nói trên. Kẻ đường thẳng qua $A, M$ và hạ $PP'$ vuông góc với đường này. Rõ ràng tứ giác $AM'PP'$ (hay $MM'PP'$) nội tiếp được đường tròn. Suy ra $AM \cdot AP' = AM' \cdot AP$ không đổi; nhưng $AP' = B'C'$ là hình chiếu của $BC$ trên đường $AM$, do đó $AM \cdot B'C'$ không đổi.
