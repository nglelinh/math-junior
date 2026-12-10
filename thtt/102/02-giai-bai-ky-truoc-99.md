---
layout: thtt_article
title: "Giải các bài toán kỳ trước (Bài 1/99 – Bài 10/99)"
slug: "02-giai-bai-ky-truoc-99"
section: "Giải bài kỳ trước"
issue: 102
month: "5–6"
year: 1978
magazine_pages: "4–9"
lang: vi
permalink: /thtt/102/02-giai-bai-ky-truoc-99/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 102, tr. 4)</figcaption>
</figure>

## Bài 1/99

**Đề bài.** Tìm $4$ số tự nhiên $a_1 < a_2 < a_3 < a_4$ sao cho tất cả các số

$$\begin{aligned}
d_1 &= a_4 - a_3, & d_2 &= a_3 - a_2, \\
d_3 &= a_2 - a_1, & d_4 &= a_4 - a_2, \\
d_5 &= a_3 - a_1, & d_6 &= a_4 - a_1
\end{aligned}$$

đều là các số nguyên tố, trong đó có thể có những số nguyên tố trùng nhau.

*Lời giải (của các bạn Đỗ Đức Lưu, Vũ Đức Minh, lớp 9N Hồng Quang, Hải Hưng và nhiều bạn khác).*

Từ điều kiện của bài toán ta có:

$$d_4 = d_1 + d_2, \qquad d_5 = d_2 + d_3, \qquad d_6 = d_1 + d_2 + d_3.$$

Xét các khả năng:

1. $d_1, d_2, d_3$ là các số nguyên tố lẻ. Khi đó $d_4$ và $d_5$ là các số chẵn lớn hơn $2$, khả năng này không thể xảy ra vì $d_4, d_5$ là các số nguyên tố.
2. $d_1, d_2, d_3$ là các số nguyên tố chẵn (chỉ có thể bằng $2$). Khi đó $d_6 = 6$, khả năng này cũng không thể xảy ra vì $d_6$ là số nguyên tố.
3. Trong $3$ số $d_1, d_2, d_3$ chỉ có một số chẵn, hai số kia lẻ. Khi đó $d_6$ là một số chẵn lớn hơn $2$, trái với $d_6$ là số nguyên tố.
4. Trong $3$ số $d_1, d_2, d_3$ có một số lẻ và hai số chẵn (bằng $2$):
   - $d_1$ lẻ thì $d_2 = d_3 = 2$. Khi đó $d_5 = 4$, trái với $d_5$ là số nguyên tố.
   - $d_3$ lẻ thì $d_1 = d_2 = 2$. Khi đó $d_4 = 4$, trái với $d_4$ là số nguyên tố.
   - $d_2$ lẻ thì $d_1 = d_3 = 2$. Khi đó $d_4 = d_5 = d_2 + 2$ và $d_6 = d_2 + 4$. Mặt khác, trong $3$ số $d_2,\; d_2 + 2,\; d_2 + 4$ luôn luôn có một số chia hết cho $3$ và đều là các số nguyên tố. Khả năng này chỉ xảy ra khi $d_2 = 3,\; d_4 = d_5 = 5$ và $d_6 = 7$. Từ đó dễ dàng tìm được:

$$a_2 = a_1 + d_3 = a_1 + 2, \qquad a_3 = a_2 + d_2 = a_1 + 5, \qquad a_4 = a_3 + d_1 = a_1 + 7.$$

Vậy các số $a_1, a_2, a_3, a_4$ thỏa mãn điều kiện của bài toán phải có dạng:

$$a_1 = n, \qquad a_2 = n + 2, \qquad a_3 = n + 5, \qquad a_4 = n + 7,$$

trong đó $n$ là một số tự nhiên nào đó.

*T.T.*

## Bài 2/99

**Đề bài.** Các điểm đối xứng với trực tâm của một tam giác qua các cạnh của tam giác ấy tạo thành một tam giác mới. Các cạnh của hai tam giác này cắt nhau tạo thành một lục giác. Chứng minh rằng các đường thẳng nối các đỉnh đối diện của lục giác này cắt nhau tại một điểm.

*Lời giải (của bạn Phan Văn Vân, lớp 9N Hồng Quang, Hải Hưng).*

Gọi $H$ là trực tâm của tam giác $ABC$; $I, J, K$ lần lượt là các điểm đối xứng của $H$ qua các cạnh $BC, CA, AB$.

1. Trước hết ta chứng minh $I, J, K$ nằm trên đường tròn ngoại tiếp tam giác $ABC$. Thật vậy:

Do $H$ và $J$ đối xứng nhau qua $AC$ nên $\widehat{CAI} = \widehat{CAJ}$. Ta lại có $\widehat{CAI} = \widehat{CBJ}$ (góc có cạnh tương ứng vuông góc), do vậy $\widehat{CAJ} = \widehat{CBJ}$, nghĩa là $4$ điểm $A, B, C, J$ cùng nằm trên một đường tròn hay $J$ nằm trên đường tròn ngoại tiếp $ABC$. Bằng lập luận tương tự, $I$ và $K$ cũng nằm trên đường tròn ngoại tiếp $ABC$.

2. Gọi $M$ là giao điểm của $KJ$ và $AC$, $N$ là giao điểm của $KI$ và $BC$. Ta sẽ chứng minh $3$ điểm $H, M, N$ thẳng hàng. Thật vậy, theo trên ta có $\widehat{AIK} = \widehat{AJK}$ (cùng chắn cung $AK$). Kết hợp với $\widehat{AIK} = \widehat{IHN}$ (do $H$ và $I$ đối xứng nhau qua $BC$) và $\widehat{AJK} = \widehat{AHM}$ (do $H$ và $J$ đối xứng nhau qua $CA$) ta được $\widehat{IHN} = \widehat{AHM}$, điều này chứng tỏ $3$ điểm $M, H, N$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-02-bai2-h1.svg' | relative_url }}" alt="Hình 1 (Bài 2/99): Trực tâm H và tam giác IJK nội tiếp cùng đường tròn ngoại tiếp tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Bằng cách lập luận tương tự, ta chứng minh được các đường thẳng nối hai cặp đỉnh đối diện còn lại của lục giác (phần chung của hai tam giác $ABC$ và $IJK$) đều đi qua trực tâm $H$ của tam giác $ABC$.

**Nhận xét.** Nhiều bạn đã có lời giải đúng và theo cùng một lược đồ chứng minh như trên (trước hết chứng tỏ $A, B, C, I, J, K$ cùng nằm trên một đường tròn, rồi sau đó chứng minh các đường thẳng nối các đỉnh đối diện của lục giác cắt nhau tại $H$).

Chẳng hạn, để chứng minh $M, H, N$ thẳng hàng có thể lập luận như sau:

Do $\widehat{ABJ} = \widehat{ACK}$ (góc có cạnh tương ứng vuông góc), nên $\widehat{AK} = \widehat{AJ}$. Từ đó $\widehat{AIK} = \widehat{AIJ}$. Nhưng $\widehat{AIK} = \widehat{IHN}$ (do $I$ và $H$ đối xứng nhau qua $BC$) nên $\widehat{AIJ} = \widehat{IHN}$, nghĩa là $HN \parallel IJ$. Tương tự ta cũng có $HM \parallel IJ$. Từ đó suy ra $M, H, N$ thẳng hàng.

*T.T.*

## Bài 3/99

**Đề bài.** Cho đa thức bậc hai

$$f(x) = ax^2 + bx + c.$$

Biết rằng $|f(0)| \le 1,\; |f(-1)| \le 1,\; |f(1)| \le 1$, hãy chứng minh rằng

$$|f(x)| \le \frac{5}{4} \quad \text{với mọi } |x| \le 1.$$

*Lời giải.* Trước hết ta hãy lập đa thức bậc hai $g(x) = Ax(x - 1) + B(x^2 - 1) + Cx(x + 1)$.

Ta hãy chọn các hệ số $A, B, C$ sao cho $g(-1) = f(-1),\; g(0) = f(0)$ và $g(1) = f(1)$, tức là

$$\begin{aligned}
f(-1) &= g(-1) = 2A, \\
f(0) &= g(0) = -B, \\
f(1) &= g(1) = 2C,
\end{aligned}$$

hay $A = \dfrac{1}{2}f(-1),\; B = -f(0),\; C = \dfrac{1}{2}f(1)$.

Với cách chọn $A, B, C$ như vậy, thì đa thức $h(x) = f(x) - g(x)$ có bậc $\le 2$ và có (ít nhất) $3$ nghiệm khác nhau là $0, \pm 1$, thành thử ta phải có $h(x) = 0$ hay $f(x) = g(x)$, tức là

$$f(x) = \frac{1}{2}f(-1)\,x(x - 1) - f(0)(x^2 - 1) + \frac{1}{2}f(1)\,x(x + 1).$$

Vì vậy

$$\begin{aligned}
|f(x)| &\le \frac{1}{2}|f(-1)|\cdot|x(x - 1)| + |f(0)|\cdot|x^2 - 1| + \frac{1}{2}|f(1)|\cdot|x(x + 1)| \\
&\le \frac{1}{2}|x(x - 1)| + |x^2 - 1| + \frac{1}{2}|x(x + 1)| \\
&= |x^2 - 1| + \frac{1}{2}|x|(|x - 1| + |x + 1|).
\end{aligned}$$

Nếu $|x| \le 1$ thì $|x^2 - 1| = 1 - x^2$ và $|x - 1| + |x + 1| = 1 - x + 1 + x = 2$, do đó

$$|f(x)| \le 1 - x^2 + |x| \quad \text{khi } |x| \le 1,$$

tức là

$$|f(x)| \le \begin{cases} -x^2 - x + 1 & \text{khi } -1 \le x \le 0, \\ -x^2 + x + 1 & \text{khi } 0 \le x \le 1. \end{cases}$$

Bằng cách tìm giá trị lớn nhất của các tam thức bậc hai ở vế phải, ta được

$$|f(x)| \le \frac{5}{4} \quad \text{khi } |x| \le 1.$$

Các bạn: *Nguyễn Quang Sơn* (9CT ĐHSP Vinh), *Trần Anh Sơn* (10A Thái Phiên, Hải Phòng) và *Lê Ngọc Uyên* (1R 121 Hà Nam Ninh) còn có các cách giải khác; trong đó cách giải của bạn *Nguyễn Quang Sơn* áp dụng công thức nội suy La-grăng-giơ nên ngắn gọn hơn cả.

## Bài 4/99

**Đề bài.** Giải hệ phương trình

$$\begin{cases}
x_1^2 = x_2 + 1, \\
x_2^2 = x_3 + 1, \\
\dots\dots\dots \\
x_{n-1}^2 = x_n + 1, \\
x_n^2 = x_1 + 1,
\end{cases}$$

trong đó $n$ là một số tự nhiên $\ge 2$ cho trước.

*Lời giải.* Nếu $x_1 = x_2$, thì $x_1^2 = x_2^2$ và từ hai phương trình đầu suy ra $x_2 = x_3$. Tiếp tục lập luận, ta thấy rằng $x_1 = x_2 = \dots = x_n$; và hệ phương trình đã cho thu về phương trình

$$x^2 - x - 1 = 0.$$

Như vậy trong trường hợp này, ta suy ra rằng hệ có nghiệm

$$x_1 = x_2 = \dots = x_n = \frac{1 + \sqrt{5}}{2}, \tag{A}$$

$$x_1 = x_2 = \dots = x_n = \frac{1 - \sqrt{5}}{2}. \tag{B}$$

Ta hãy xét trường hợp $x_1 \neq x_2$. Dĩ nhiên ta cũng phải có $x_2 \neq x_3,\; x_3 \neq x_4, \dots, x_{n-1} \neq x_n$ và $x_n \neq x_1$. Bằng phép hoán vị vòng quanh ta có thể giả thiết rằng

$$x_1 = \max\{x_1, x_2, \dots, x_n\}. \tag{1}$$

Thế thì

$$x_n^2 = x_1 + 1 = \max\{x_1 + 1, x_2 + 1, \dots, x_n + 1\} = \max\{x_1^2, x_2^2, \dots, x_n^2\}$$

hay cũng vậy

$$|x_n| = \max\{|x_1|, |x_2|, \dots, |x_n|\}. \tag{2}$$

Nếu $x_n \ge 0$ thì $x_1 > x_n \ge 0$, nên suy ra $|x_1| > |x_n|$, trái với kết quả trên, thành thử ta phải có $x_n < 0$.

Nếu $x_1 > 0$ thì $x_n^2 = x_1 + 1 > 1$, vậy $|x_n| > 1$, và do $x_n < 0$, ta có $x_n < -1$, từ đó suy ra $x_{n-1}^2 = x_n + 1 < 0$, vô lý. Thành thử $x_1 \le 0$, và do (1) ta có $x_i \le 0$ với mọi $i = 1, 2, \dots, n$.

Như vậy từ (2) suy ra

$$x_n = \min\{x_i\}.$$

Vì $x_i \le x_1 \le 0$ với mọi $i = 1, 2, \dots, n$ ta có $|x_1| = \min\{|x_i|\}$ hay $x_1^2 = \min\{x_i^2\}$, vậy $x_2 = x_1^2 - 1 = \min\{x_i^2 - 1\} = \min\{x_i\}$. Thành thử $x_2 = x_n$, và $x_3 = x_2^2 - 1 = x_n^2 - 1 = x_1$. Tiếp tục lập luận như vậy ta được:

$$\begin{aligned}
x_1 &= x_3 = \dots = \max\{x_i\}, \\
x_2 &= x_4 = \dots = x_n = \min\{x_i\}.
\end{aligned}$$

Điều đó chỉ có thể xảy ra khi $n$ chẵn, khi đó hệ phương trình thu về hệ hai phương trình

$$\begin{cases}
x_1^2 = x_2 + 1, \\
x_2^2 = x_1 + 1
\end{cases} \quad \text{với } x_1 > x_2.$$

Giải ra ta được $x_1 = 0,\; x_2 = -1$.

Ta đi đến kết quả này với giả thiết $x_1 \neq x_2$ và $x_1 = \max\{x_i\}$. Hoán vị vòng quanh các $x_i$, ta thấy rằng ngoài các nghiệm (A) và (B) thì trong trường hợp $n$ chẵn, ta còn có thêm hai nghiệm (C) và (D) sau đây:

$$\begin{cases}
x_1 = x_3 = \dots = x_{n-1} = 0, \\
x_2 = x_4 = \dots = x_n = -1,
\end{cases} \tag{C}$$

và

$$\begin{cases}
x_1 = x_3 = \dots = x_{n-1} = -1, \\
x_2 = x_4 = \dots = x_n = 0.
\end{cases} \tag{D}$$

**Nhận xét.** Các bạn *Đặng Ngọc Thủy* (lớp 10 chuyên toán ĐHSP Vinh), *Trần Anh Sơn* (lớp 10A – Ngô Quyền – Hải Phòng) và *Đào Xuân Dũng* (Hà Nội) đã có lời giải đúng, nhưng lập luận chưa rành mạch, chính xác.

*T.T.*

## Bài 5/99

**Đề bài.** Cho biết đường cong $(C)$: $y = f(x)$, $-\infty < x < \infty$, có điểm $I$ là tâm đối xứng và đường thẳng $d$ không qua $I$ là trục đối xứng. Chứng minh rằng $(C)$ có vô vàn trục đối xứng song song với nhau. Tìm một đường cong $(C)$ như trên sao cho không có trục đối xứng nào của $(C)$ đi qua $I$.

*Lời giải.* Trước hết ta chứng tỏ rằng đường thẳng $d_1$ đối xứng với $d$ qua $I$ cũng là trục đối xứng của $(C)$ (hình 2). Muốn vậy ta chứng minh rằng với một điểm $M$ bất kỳ trên $(C)$ thì bao giờ cũng có một điểm trên $(C)$ đối xứng với $M$ qua $d_1$. Vì $I$ là tâm đối xứng và $d$ là trục đối xứng nên $M_1$ đối xứng với $M$ qua $I$ phải thuộc $(C)$, $M_2$ đối xứng với $M_1$ qua $d$ phải thuộc $(C)$; $M_3$ đối xứng với $M_2$ qua $I$ phải thuộc $(C)$. Ta chỉ cần chứng minh hai điểm $M$ và $M_3$ đối xứng với nhau qua $d_1$. Ta thấy rằng hai tam giác $IM_1M_2$ và $IMM_3$ bằng nhau (c.g.c). Mặt khác do $d$ và $d_1$ đối xứng nhau qua $I$ nên $IK = IL$. Suy ra $KM_2 = LM_3$ và do đó hai tam giác $EKM_2$ và $JLM_3$ bằng nhau ($E$ là giao của $M_1M_2$ với $d$). Từ các cặp tam giác bằng nhau trên ta suy ra $MM_3 \perp d_1$ và $J$ là điểm giữa của $MM_3$; tức là $M_3$ đối xứng với $M$ qua $d_1$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-02-bai5-h2.svg' | relative_url }}" alt="Hình 2 (Bài 5/99): Họ các trục đối xứng song song d1, d, d2 của đường cong (C)">
  <figcaption>Hình 2</figcaption>
</figure>

Bây giờ ta chứng minh rằng họ các đường thẳng song song nhau, trong đó có $d$ và $d_1$, cách đều nhau một khoảng bằng khoảng cách giữa $d$ và $d_1$, đều là các trục đối xứng của đường cong $(C)$.

Thật vậy, ví dụ ta xét đường thẳng $d_2$ gần $d$ nhất. Lấy điểm $N$ bất kỳ trên $(C)$, bao giờ cũng tìm được $N_1$ thuộc $(C)$ đối xứng với $N$ qua $d$, lại tìm được $N_2$ thuộc $(C)$ đối xứng với $N_1$ qua $d_1$; lại tìm được $N_3$ thuộc $(C)$ đối xứng với $N_2$ qua $d$. Dễ thấy chứng minh được $N_3$ đối xứng với $N$ qua $d_2$, ... Chứng minh tương tự lần lượt cho các đường khác.

Đường cong $y = \sin x$ thỏa mãn các yêu cầu của bài toán. Chẳng hạn xét tâm đối xứng là gốc tọa độ thì tất cả các trục đối xứng: $x = \dfrac{\pi}{2} + k\pi,\; k = 0, \pm 1, \pm 2, \dots$ (và chỉ gồm các đường thẳng này) đều không đi qua gốc tọa độ.

## Bài 6/99

**Đề bài.** Cho đa giác đều $n$ cạnh $A_1A_2\dots A_n$ nội tiếp trong hình tròn bán kính $R$. $I$ là điểm giữa của cung nhỏ $A_nA_1$. Gọi $S_n$ là tổng các khoảng cách từ $I$ đến tất cả các cạnh của đa giác. Chứng minh rằng

$$\lim_{n \to \infty} \frac{S_n}{n} = R.$$

*Lời giải (của Lê Anh Dũng, 10CT Thái Phiên, Hải Phòng).*

Gọi $B_1, B_2, \dots, B_{n-1}, B_n$ lần lượt là diện tích các tam giác có đỉnh là $I$ và các cạnh đáy lần lượt là $A_1A_2, A_2A_3, \dots, A_{n-1}A_n, A_nA_1$ và $h_1, h_2, \dots, h_n$ là các đường cao tương ứng của chúng, các tam giác này có các cạnh đáy bằng nhau, ta đặt bằng $a$. Như vậy ta có

$$S_n = h_1 + h_2 + \dots + h_{n-1} + h_n = \frac{2(B_1 + B_2 + \dots + B_{n-1})}{a} + h_n = \frac{2(B + B_n)}{a} + h_n,$$

với $B$ là diện tích của đa giác đều. Gọi $d$ là trung đoạn của đa giác đều thì

$$\begin{aligned}
\frac{S_n}{n} &= \frac{2B + 2B_n}{na} + \frac{h_n}{n} = \frac{2B}{na} + \frac{2B_n}{na} + \frac{h_n}{n} \\
&= d + \frac{h_n}{n} + \frac{h_n}{n} = d + h_n - \frac{n - 2}{n}h_n = R - \frac{n - 2}{n}h_n.
\end{aligned}$$

Khi $n \to \infty$ thì $\dfrac{n - 2}{n} \to 1,\; h_n \to 0$, nên

$$\lim_{n \to \infty} \frac{S_n}{n} = R \quad (\text{đpcm}).$$

Các bạn *Trần Lê Minh* (9G Yên Định 2, Thanh Hóa); *Nguyễn Duy Quân*, *Phạm Văn Vân* (9N Hồng Quang, Hải Hưng); *Tường Duy Nhân* (10N Hồng Quang); *Đặng Ngọc Thủy* (10CT ĐHSP Vinh); *Nguyễn Viết Thành* (Nghệ Tĩnh) và *Đào Xuân Dũng* (Hà Nội) có lời giải tương đối tốt.

## Bài 7/99

**Đề bài.** Giải và biện luận phương trình

$$ax^4 + (a + 1)x^3 + (a^2 + 2)x^2 + (a + 1)x + a = 0 \tag{*}$$

với $a$ là tham số.

*Lời giải.* Khi $a = 0$ thấy ngay rằng phương trình đã cho có một nghiệm đơn $x_1 = 0$ và một nghiệm kép $x_2 = -1$.

Xét trường hợp $a \neq 0$. Trong trường hợp này phương trình đã cho $(*)$ không thể có nghiệm $x = 0$. Biến đổi $(*)$ thành phương trình tương đương sau đây:

$$x^2 a^2 + (x + 1)(x^3 + 1)a + x(x + 1)^2 = 0 \qquad (x \neq 0).$$

Giải phương trình bậc $2$ này đối với $a$, ta có:

$$\Delta = (x + 1)^2(x^3 + 1)^2 - 4x^3(x + 1)^2 = (x + 1)^2(x^3 - 1)^2 \ge 0,$$

và hai nghiệm

$$\begin{aligned}
a &= \frac{-(x + 1)(x^3 + 1) + (x + 1)(x^3 - 1)}{2x^2}, \\
a &= \frac{-(x + 1)(x^3 + 1) - (x + 1)(x^3 - 1)}{2x^2}.
\end{aligned}$$

Biến đổi hai phương trình cuối này, ta được

$$ax^2 + x + 1 = 0, \tag{**}$$

$$x^2 + x + a = 0. \tag{***}$$

Khi giải các phương trình $(**)$ và $(***)$ ta thấy chúng có chung biệt thức $\delta = 1 - 4a$. Vì vậy, khi $a > 1/4$ thì $\delta < 0$ và, do đó, cả hai phương trình trên đều vô nghiệm. Với $a = 1/4$ thì $\delta = 0$ và mỗi phương trình $(**)$, $(***)$ có một nghiệm kép: $x_1 = -2,\; x_2 = -1/2$. Trường hợp $a < 1/4$, mỗi phương trình trên có hai nghiệm phân biệt:

$$x_{1,2} = \frac{-1 \pm \sqrt{1 - 4a}}{2a}, \qquad x_{3,4} = \frac{-1 \pm \sqrt{1 - 4a}}{2}.$$

Nhận thấy rằng phương trình $(*)$ tương đương với hai phương trình $(**)$ và $(***)$. Vì vậy $x_1, x_2, x_3, x_4$ là $4$ nghiệm của phương trình $(*)$.

Để phân biệt được những nghiệm kép của $(*)$ ta cần phải tìm những giá trị của $a$ ($0 \neq a < 1/4$) sao cho $x_i = x_j$ ($i = 1, 2;\; j = 3, 4$), tức là nghiệm của một trong bốn phương trình sau đây:

$$\frac{-1 \pm \sqrt{1 - 4a}}{2a} = \frac{-1 \pm \sqrt{1 - 4a}}{2} \qquad (0 \neq a < 1/4).$$

Bạn đọc dễ dàng tìm thấy rằng chỉ có $a = -2$ là thỏa mãn các điều kiện nói trên. Cụ thể ta có

$$x_2 = \frac{-1 - \sqrt{1 - 4a}}{2a} = 1 = \frac{-1 + \sqrt{1 - 4a}}{2} = x_3 \qquad (\text{với } a = -2).$$

Cuối cùng ta đi đến những kết luận sau:

1. Khi $a = 0$, phương trình đã cho $(*)$ có một nghiệm đơn $x_1 = 0$ và một nghiệm kép $x_2 = -1$.
2. Khi $a = -2$, phương trình $(*)$ có hai nghiệm đơn $x_1 = -1/2,\; x_2 = -2$ và một nghiệm kép $x_3 = 1$.
3. Khi $a = 1/4$, phương trình $(*)$ có hai nghiệm kép $x_1 = -1/2,\; x_2 = -2$.
4. Khi $a < 1/4$ và $-2 \neq a \neq 0$, phương trình $(*)$ có bốn nghiệm phân biệt

$$x_{1,2} = \frac{-1 \pm \sqrt{1 - 4a}}{2a}, \qquad x_{3,4} = \frac{-1 \pm \sqrt{1 - 4a}}{2}.$$

5. Khi $a > 1/4$, phương trình $(*)$ vô nghiệm.

**Nhận xét.** Các bạn *Đào Xuân Dũng* (Hà Nội), *Vũ Đức Minh*, *Nguyễn Duy Quân*, *Đỗ Đức Lưu* (9N Hồng Quang, Hải Hưng) và một số bạn khác có cách giải tương tự như trên. Tuy vậy nhiều bạn do không chú ý tìm nghiệm kép của phương trình $(*)$ nên đi đến những kết luận thiếu chính xác.

Bạn *Đoàn Kim Bản* (Trường công nhân kỹ thuật, nhà máy cơ khí Hạ Long Hải Phòng), *Nguyễn Văn Cường* (2Đ Khoa Toán ĐHSP Việt Bắc) và một vài bạn khác đã giải và biện luận phương trình $(*)$ bằng cách đặt $y = x + 1/x$ và đưa về phương trình bậc $2$ đối với $y$:

$$ay^2 + (a + 1)y + a^2 - 2a + 2 = 0.$$

Sau đó các bạn giải và biện luận phương trình này. Song một số bạn do lập luận không chặt chẽ nên kết luận không rõ ràng; thậm chí có bạn còn kết luận sai là phương trình $(*)$ vô nghiệm với mọi $a > 0$, v.v...

*C.T.*

## Bài 8/99

**Đề bài.** Chứng minh rằng mọi đa giác $n$ cạnh đều chia được thành $p$ tứ giác nội tiếp với $p \ge 3n$.

*Lời giải.* Trước hết ta đưa ra bổ đề:

**Bổ đề.** Một tam giác bất kỳ có thể chia được thành ba tứ giác nội tiếp.

Ta có các nhận xét sau:

- Nếu từ một điểm bất kỳ bên trong một góc nhọn ta kẻ các đường vuông góc xuống các cạnh thì chân các đường vuông góc bao giờ cũng nằm trên các nửa đường thẳng tạo thành góc nhọn đó.
- Nếu từ một điểm bất kỳ trên phần đường phân giác của một góc lồi nằm trong góc lồi đó ta kẻ các đường vuông góc xuống các cạnh của góc thì chân các đường vuông góc bao giờ cũng nằm trên các nửa đường thẳng tạo thành góc đó.

*Chứng minh bổ đề:* Cho một tam giác $ABC$ bất kỳ. Với các nhận xét trên, bao giờ ta cũng tìm được một điểm $M$ bên trong tam giác sao cho từ $M$ hạ các đường vuông góc $MA_1, MB_1, MC_1$ xuống các cạnh của tam giác thì tam giác được chia thành ba tứ giác (hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-02-bai8-h3.svg' | relative_url }}" alt="Hình 3 (Bài 8/99): Chia tam giác ABC thành ba tứ giác nội tiếp">
  <figcaption>Hình 3</figcaption>
</figure>

Rõ ràng ba tứ giác $AC_1MB_1,\; BA_1MC_1,\; CB_1MA_1$ đều nội tiếp được đường tròn vì đều có một cặp góc đối bằng $90^\circ$. Bổ đề được chứng minh.

*Chứng minh bài toán:* Dễ thấy rằng một đa giác bất kỳ bao giờ cũng chia được thành vô số tam giác. Áp dụng bổ đề trên ta có một đa giác bất kỳ bao giờ cũng chia được thành vô số tứ giác nội tiếp.

Như vậy ta có kết luận mạnh hơn kết luận của bài toán ban đầu.

## Bài 9/99

**Đề bài.** Cho $\alpha$ và $\beta$ thỏa mãn $\dfrac{\pi}{2} \ge \alpha \ge \beta > 0$. Chứng minh rằng với mọi số tự nhiên $n$

$$\sin^n\alpha - \sin^n\beta \ge \frac{\sin^{n+1}\alpha - \sin^{n+1}\beta}{2}.$$

*Lời giải.* Theo giả thiết, ta có

$$1 \ge \frac{\sin\alpha + \sin\beta}{2} > 0.$$

Vì vậy

$$\begin{aligned}
\sin^n\alpha - \sin^n\beta &\ge (\sin^n\alpha - \sin^n\beta)\frac{\sin\alpha + \sin\beta}{2} \\
&= \frac{1}{2}(\sin^{n+1}\alpha - \sin^{n+1}\beta) + \frac{1}{2}\sin\alpha\sin\beta(\sin^{n-1}\alpha - \sin^{n-1}\beta).
\end{aligned}$$

Do $\dfrac{\pi}{2} \ge \alpha \ge \beta > 0$ nên $\sin\alpha \ge \sin\beta > 0$ và $\sin^{n-1}\alpha \ge \sin^{n-1}\beta$, suy ra

$$\frac{1}{2}\sin\alpha\sin\beta(\sin^{n-1}\alpha - \sin^{n-1}\beta) \ge 0,$$

do đó

$$\sin^n\alpha - \sin^n\beta \ge \frac{\sin^{n+1}\alpha - \sin^{n+1}\beta}{2} \quad (\text{đpcm}).$$

**Nhận xét.** Các bạn *Trần Lê Minh* (9G, Yên Định 2, Thanh Hóa); *Đoàn Kim Bản* (Nhà máy cơ khí Hạ Long, Hải Phòng); *Nguyễn Quang Sơn*, *Đặng Thanh Hải*, *Đặng Ngọc Thủy* (CT ĐHSP Vinh); *Vũ Đức Minh*, *Nguyễn Duy Quân*, *Bùi Quý Tùng* (9N Hồng Quang, Hải Hưng); *Lê Thị Thu Hà* (9 Trường PTCN Việt Trì, Vĩnh Phú); *Nguyễn Xuân Huy* (6T 2816 Hà Sơn Bình) và nhiều bạn khác có lời giải ngắn gọn dễ hiểu. Ngoài ra có một vài bạn chưa nắm vững các tính chất của bất đẳng thức nên đã mắc những sai lầm. Chẳng hạn, từ những bất đẳng thức $a \ge b,\; c \ge d,\; b \ge d,\; a \ge c$ có bạn suy ra $a - c \ge b - d$. Rõ ràng điều này không phải bao giờ cũng đúng.

*C.T.*

## Bài 10/99

**Đề bài.** Cho ba số $a, b, c$ thỏa mãn $a \ge b \ge c > a - b$ và $a + b + c = 2m$. Chứng minh rằng

$$[m(a + b - c) - ab]\,[m(b + c - a) - bc]\,[m(c + a - b) - ca] \le \frac{a^2b^2c^2}{8}.$$

*Lời giải.* Ta có

$$m(a + b - c) - ab = \frac{a + b + c}{2}(a + b - c) - ab = \frac{a^2 + b^2 - c^2}{2}.$$

Tương tự

$$m(b + c - a) - bc = \frac{b^2 + c^2 - a^2}{2}, \qquad m(c + a - b) - ca = \frac{c^2 + a^2 - b^2}{2}.$$

Như vậy, điều phải chứng minh tương đương với

$$(a^2 + b^2 - c^2)(b^2 + c^2 - a^2)(c^2 + a^2 - b^2) \le a^2b^2c^2. \tag{*}$$

Theo giả thiết $a \ge b \ge c > a - b$ ta có $a^2 + b^2 - c^2 \ge 0$ và $c^2 + a^2 - b^2 \ge 0$. Nhưng $b^2 + c^2 - a^2$ có thể dương hoặc âm.

Trong trường hợp $b^2 + c^2 - a^2 < 0$, vế trái của $(*)$ là một số âm, cho nên bất đẳng thức $(*)$ là đúng.

Giả sử $b^2 + c^2 - a^2 \ge 0$. Áp dụng bất đẳng thức Côsi cho từng cặp các số không âm $a^2 + b^2 - c^2,\; b^2 + c^2 - a^2,\; c^2 + a^2 - b^2$, ta có:

$$\sqrt{(a^2 + b^2 - c^2)(c^2 + a^2 - b^2)} \le \frac{(a^2 + b^2 - c^2) + (c^2 + a^2 - b^2)}{2} = a^2,$$

$$\sqrt{(a^2 + b^2 - c^2)(b^2 + c^2 - a^2)} \le \frac{(a^2 + b^2 - c^2) + (b^2 + c^2 - a^2)}{2} = b^2,$$

$$\sqrt{(b^2 + c^2 - a^2)(a^2 + c^2 - b^2)} \le \frac{(b^2 + c^2 - a^2) + (a^2 + c^2 - b^2)}{2} = c^2.$$

Nhân vế với vế các bất đẳng thức đó với nhau ta được $(*)$.

**Nhận xét.** Bài này có thể giải bằng nhiều cách. Các bạn *Đoàn Kim Bản* (Nhà máy cơ khí Hạ Long, Hải Phòng), *Trần Anh Sơn* (10A7 Ngô Quyền, Hải Phòng), *Nguyễn Duy Quân* (9N Hồng Quang, Hải Hưng), *Nguyễn Quang Sơn* và *Đặng Ngọc Thủy* (CT ĐHSP Vinh) có lời giải tốt, tương tự như cách giải trên.

Một số bạn khác cũng giải bằng cách này, nhưng do không chú ý $b^2 + c^2 - a^2$ có thể âm nên lời giải không đầy đủ.

Ngoài ra, có một số bạn giải bài toán bằng cách chứng minh ba số $a, b, c$ là độ dài $3$ cạnh của một tam giác, sau đó áp dụng định lý hàm số côsin cho tam giác đó, ta cũng nhận được bất đẳng thức cần phải chứng minh.

*C.T.*

> **Sửa lại:** Trong số báo 2 – 1978, hình vẽ ở trang 16: hình nào ở vị trí $O$ ghi số $40$ thì sửa lại thành $140$.
