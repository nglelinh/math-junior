---
layout: thtt_article
title: "Về những dãy số xác định bởi dãy các phương trình"
slug: "06-ve-nhung-day-so-xac-dinh-boi-day-cac-phuong-trinh"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Trần Nam Dũng (GV ĐHKHTN TP. Hồ Chí Minh)"
issue: 368
month: "02"
year: 2008
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/368/06-ve-nhung-day-so-xac-dinh-boi-day-cac-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/photos/banner-socap.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Trong toán học, có nhiều trường hợp không xác định được giá trị cụ thể đối tượng mà chúng ta đang xét (thí dụ số, hàm số) nhưng vẫn có thể thực hiện các phép toán trên các đối tượng đó. Thí dụ ta có thể không biết giá trị các nghiệm của một phương trình (PT), nhưng vẫn biết được tổng của chúng:

*"Tìm tổng các nghiệm của phương trình $\cos^5 x - 5\cos^3 x + 3\cos x - 1 = 0$ trên đoạn $[0;\, 2\pi]$,"*

hay là tính tích phân của một hàm mà ta không có biểu thức tường minh:

*"Chứng minh rằng với mọi $t \ge 0$, PT $x^3 + tx - 8 = 0$ luôn có một nghiệm dương duy nhất, kí hiệu là $x(t)$. Tính $\int_0^7 [x(t)]^2\,dt$."*

Trong bài viết này, chúng ta sẽ đề cập đến một tình huống căn bản khác, đó là khảo sát những dãy số xác định bởi dãy các PT:

Cho dãy các hàm số $f_n(x)$ xác định bởi công thức tường minh hoặc truy hồi thoả mãn điều kiện: các PT $f_n(x) = 0$ có nghiệm duy nhất $x_n \in D$. Cần khảo sát các tính chất của dãy $(x_n)$ như khảo sát sự hội tụ, tìm giới hạn...

Chúng ta bắt đầu từ một bài thi tuyển sinh vào khoa Toán trường Đại học Độc lập Matxcơva năm 2000.

### Bài toán 1

*Giả sử $x_n$ thuộc khoảng $(0;\, 1)$ là nghiệm của phương trình*

$$\frac{1}{x} + \frac{1}{x - 1} + \cdots + \frac{1}{x - n} = 0.$$

*Chứng minh dãy $(x_n)$ hội tụ. Tìm giới hạn đó.*

**Bình luận.** $x_n$ được xác định duy nhất, vì hàm số $f_n(x) = \dfrac{1}{x} + \dfrac{1}{x - 1} + \cdots + \dfrac{1}{x - n}$ liên tục và đơn điệu trên $(0;\, 1)$. Tuy nhiên, ta không thể xác định được giá trị cụ thể của $x_n$. Rất may mắn, để chứng minh tính hội tụ của $(x_n)$, ta không cần đến điều đó. Chỉ cần chứng minh tính đơn điệu và bị chặn là đủ. Về tính bị chặn, mọi thứ đều ổn vì $0 < x_n < 1$. Về tính đơn điệu, ta chú ý một chút đến mối liên hệ giữa $f_n(x)$ và $f_{n+1}(x)$:

$$f_{n+1}(x) = f_n(x) + \frac{1}{x - n - 1}.$$

Đây chính là chìa khoá để chứng minh tính đơn điệu của $x_n$.

**Lời giải.** Ta thấy $0 < x_n < 1$ nên

$$f_{n+1}(x_n) = f_n(x_n) + \frac{1}{x_n - n - 1} = \frac{1}{x_n - n - 1} < 0,$$

trong khi đó $f_{n+1}(0^+) > 0$. Theo tính chất của hàm liên tục, trên khoảng $(0;\, x_n)$ có ít nhất một nghiệm của $f_{n+1}(x)$. Nghiệm đó chính là $x_{n+1}$. Suy ra $x_{n+1} < x_n$. Tức là dãy số $(x_n)$ giảm. Do dãy này bị chặn dưới bởi $0$ nên dãy số có giới hạn.

Ta chứng minh giới hạn nói trên bằng $0$. Để chứng minh điều này, ta cần đến kết quả sau:

$$1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} > \ln n.$$

(Có thể chứng minh bằng cách đánh giá $\ln\!\left(1 + \dfrac{1}{n}\right) < \dfrac{1}{n}$.)

Thật vậy, giả sử $\lim_{n \to +\infty} x_n = a > 0$. Khi đó, do dãy $(x_n)$ giảm nên ta có $x_n \ge a$ với mọi $n$.

Do $1 + \dfrac{1}{2} + \dfrac{1}{3} + \cdots + \dfrac{1}{n} \to +\infty$ khi $n \to +\infty$, nên tồn tại $N$ sao cho với mọi $n \ge N$ ta có

$$1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} > \frac{1}{a}.$$

Khi đó với $n \ge N$ thì

$$0 = \frac{1}{x_n} + \frac{1}{x_n - 1} + \cdots + \frac{1}{x_n - n} < \frac{1}{x_n} + \frac{1}{-1} + \frac{1}{-2} + \cdots + \frac{1}{-n} < \frac{1}{a} - \frac{1}{a} = 0.$$

Mâu thuẫn. Vậy phải có $\lim_{n \to +\infty} x_n = 0$. $\square$

### Bài toán 2

*Cho $n$ là một số nguyên dương ($n > 1$). Chứng minh rằng phương trình $x^n = x + 1$ có một nghiệm dương duy nhất, kí hiệu là $x_n$. Chứng tỏ rằng $x_n \to 1$ khi $n \to +\infty$ và tìm $\lim_{n \to +\infty} n(x_n - 1)$.*

**Lời giải.** Việc chứng minh PT $x^n = x + 1$ có một nghiệm dương duy nhất xin dành cho bạn đọc. Rõ ràng $x_n > 1$. Đặt $f_n(x) = x^n - x - 1$. Khi đó $f_{n+1}(1) = -1 < 0$ và

$$f_{n+1}(x_n) = x_n^{n+1} - x_n - 1 > x_n^n - x_n - 1 = f_n(x_n) = 0.$$

Từ đó $1 < x_{n+1} < x_n$. Suy ra dãy $(x_n)$ có giới hạn hữu hạn $a$. Ta chứng minh $a = 1$. Thật vậy, giả sử $a > 1$. Khi đó $x_n \ge a$ với mọi $n$ và ta tìm được $n$ đủ lớn sao cho $x_n^n \ge a^n > 3$ với $x_n + 1 < 3$, mâu thuẫn với $f_n(x_n) = 0$.

Để giải phần cuối, ta đặt $x_n = 1 + y_n$ với $\lim_{n \to +\infty} y_n = 0$. Thay vào phương trình $f_n(x_n) = 0$, ta được $(1 + y_n)^n = 2 + y_n$. Suy ra

$$n\ln(1 + y_n) = \ln(2 + y_n).$$

Từ đó $\lim_{n \to +\infty} n\ln(1 + y_n) = \ln 2$.

Nhưng $\lim_{n \to +\infty} \dfrac{\ln(1 + y_n)}{y_n} = 1$ nên $\lim_{n \to +\infty} n y_n = \ln 2$, tức là $\lim_{n \to +\infty} n(x_n - 1) = \ln 2$. $\square$

### Bài toán 3 (VMO 2007)

*Cho số thực $a > 2$ và $f_n(x) = a^{10} x^{n+10} + x^n + \cdots + x + 1$.*

a) *Chứng minh rằng với mỗi số nguyên dương $n$, phương trình $f_n(x) = a$ luôn có một nghiệm dương duy nhất.*

b) *Gọi nghiệm đó là $x_n$, chứng minh dãy $\{x_n\}$ có giới hạn hữu hạn khi $n \to +\infty$.*

**Lời giải.** Kết quả của câu a) là hiển nhiên vì hàm $f_n(x)$ tăng trên $(0;\, +\infty)$. Dễ nhận thấy $0 < x_n < 1$. Ta chứng minh dãy $(x_n)$ tăng, tức là $x_{n+1} > x_n$. Tương tự như những lời giải trên, xét

$$f_{n+1}(x_n) = a^{10} x_n^{n+11} + x_n^{n+1} + x_n^n + \cdots + x_n + 1 = x_n f_n(x_n) + 1 = a x_n + 1.$$

Vì $f_{n+1}(1) = a^{10} + n + 1 > a$ nên chỉ cần chứng minh $a x_n + 1 < a$ sẽ suy ra $x_n < x_{n+1} < 1$.

Hay cần chứng minh $x_n < \dfrac{a - 1}{a}$.

Thật vậy, nếu $x_n \ge \dfrac{a - 1}{a}$ thì

$$f_n(x_n) \ge a^{10}\left(\frac{a - 1}{a}\right)^{n+10} + \frac{1 - \left(\dfrac{a - 1}{a}\right)^{n+1}}{1 - \dfrac{a - 1}{a}} = (a - 1)^{10}\left(\frac{a - 1}{a}\right)^n + a - (a - 1)\left(\frac{a - 1}{a}\right)^n > a$$

(do $a - 1 > 1$). Vậy dãy $(x_n)$ tăng và bị chặn trên bởi $1$ nên hội tụ.

**Nhận xét.** Một lần nữa mối liên hệ $f_{n+1}(x) = x f_n(x) + 1$ lại giúp chúng ta tìm được mối quan hệ giữa $x_n$ và $x_{n+1}$. Từ lời giải trên, ta có thể chứng minh $\lim_{n \to +\infty} x_n = \dfrac{a - 1}{a}$. Thật vậy, đặt $c = \dfrac{a - 1}{a} < 1$, theo tính toán ở trên

$$f_n(c) - f_n(x_n) = k c^n \quad (\text{với } k = (a - 1)((a - 1)^9 - 1) > 0).$$

Theo định lí Lagrange thì $f_n(c) - f_n(x_n) = f_n'(\xi)(c - x_n)$ với $\xi$ thuộc $(x_n;\, c)$.

Nhưng $f_n'(\xi) = (n + 10) a^{10} \xi^{n+9} + n \xi^{n-1} + \cdots + 1 > 1$ nên $k c^n > c - x_n$.

Từ đó $c - k c^n < x_n < c \Rightarrow \lim_{n \to +\infty} x_n = c$. $\square$

### Bài toán 4 (VMO 2002)

*Cho $n$ là một số nguyên dương. Chứng minh phương trình*

$$\frac{1}{x - 1} + \frac{1}{4x - 1} + \cdots + \frac{1}{n^2 x - 1} = \frac{1}{2}$$

*có một nghiệm duy nhất $x_n$ lớn hơn $1$ và khi $n \to +\infty$ thì $x_n$ dần đến $4$.*

**Bình luận.** Việc chứng minh PT có nghiệm duy nhất $x_n$ ($x_n > 1$) là hiển nhiên. Mối liên hệ $f_{n+1}(x) = f_n(x) + \dfrac{1}{(n + 1)^2 x - 1}$ cho thấy $(x_n)$ là dãy số tăng $\left(f_n(x) = \dfrac{1}{x - 1} + \dfrac{1}{4x - 1} + \cdots + \dfrac{1}{n^2 x - 1} - \dfrac{1}{2}\right)$.

Đề bài gợi ý giới hạn của $(x_n)$ là $4$ đã làm cho bài toán trở nên dễ hơn. Ta sẽ dùng định lí Lagrange để đánh giá khoảng cách giữa $x_n$ và $4$. Để làm điều này, cần tính $f_n(4)$. Rất may mắn, bài tính $f_n(4)$ này liên quan đến một dạng tổng quen thuộc.

**Lời giải.** Gọi $x_n > 1$ là nghiệm duy nhất của PT $f_n(x) = 0$.

Ta có

$$f_n(4) = \frac{1}{4 - 1} + \frac{1}{16 - 1} + \cdots + \frac{1}{4n^2 - 1} - \frac{1}{2} = \frac{1}{1 \cdot 3} + \frac{1}{3 \cdot 5} + \cdots + \frac{1}{(2n - 1)(2n + 1)} - \frac{1}{2} = -\frac{1}{4n}.$$

Từ định lí Lagrange, ta có

$$\frac{1}{4n} = |f_n(x_n) - f_n(4)| = |f_n'(c)|\,|x_n - 4|$$

với $c$ thuộc $(x_n;\, 4)$. Nhưng

$$|f_n'(c)| = \frac{1}{(c - 1)^2} + \frac{4}{(4c - 1)^2} + \cdots + \frac{n^2}{(n^2 c - 1)^2} > \frac{1}{9}.$$

Nên $|x_n - 4| < \dfrac{9}{4n}$, suy ra $\lim_{n \to +\infty} x_n = 4$. $\square$

### Bài toán 5

*Cho $n$ là một số nguyên dương lớn hơn $1$. Chứng minh rằng PT $x^n = x^2 + x + 1$ có một nghiệm dương duy nhất, kí hiệu là $x_n$. Hãy tìm số thực $a$ sao cho giới hạn $\lim_{n \to +\infty} n^a(x_n - x_{n+1})$ tồn tại, hữu hạn và khác $0$.*

**Bình luận.** Dễ thấy giá trị $a$, nếu tồn tại, là duy nhất. Tương tự như ở bài toán 2, có thể chứng minh được $x_n \sim 1 + \dfrac{\ln 3}{n}$. Từ đó có dự đoán là $a = 2$. Định lí Lagrange sẽ giúp chúng ta đánh giá hiệu $x_n - x_{n+1}$ và chứng minh dự đoán này.

**Lời giải.** Đặt $P_n(x) = x^n - x^2 - x - 1$.

Ta có $P_{n+1}(x) = x^{n+1} - x^2 - x - 1 = x^{n+1} - x^n + P_n(x) = x^n(x - 1) + P_n(x)$.

Từ đó $P_{n+1}(x_n) = x_n^n(x_n - 1) + P_n(x_n) = (x_n^2 + x_n + 1)(x_n - 1) = x_n^3 - 1$.

Theo định lí Lagrange thì

$$(x_n^2 + x_n + 1)(x_n - 1) = P_{n+1}(x_n) - P_{n+1}(x_{n+1}) = (x_n - x_{n+1}) P_{n+1}'(c)$$

với $c$ thuộc $(x_{n+1};\, x_n)$, $P_{n+1}'(x) = (n + 1)x^n - 2x - 1$.

Từ đó

$$(n + 1)\left(x_{n+1} + 1 + \frac{1}{x_{n+1}}\right) - 2x_{n+1} - 1 = P_{n+1}'(x_{n+1}) < P_{n+1}'(c) < P_{n+1}'(x_n) = (n + 1)(x_n^2 + x_n + 1) - 2x_n - 1.$$

Từ đây, lưu ý $\lim_{n \to +\infty} x_n = 1$, suy ra

$$\lim_{n \to +\infty} \frac{P_{n+1}'(c)}{n} = 3.$$

Sử dụng $\lim_{n \to +\infty} n(x_n - 1) = \ln 3$, ta thấy

$$\lim_{n \to +\infty} n P_{n+1}'(c)(x_n - x_{n+1}) = \lim_{n \to +\infty} n(x_n^2 + x_n + 1)(x_n - 1) = 3\ln 3$$

$$\Leftrightarrow \lim_{n \to +\infty} n^2(x_n - x_{n+1}) \cdot \frac{P_{n+1}'(c)}{n} = 3\ln 3$$

$$\Leftrightarrow \lim_{n \to +\infty} n^2(x_n - x_{n+1}) \lim_{n \to +\infty} \frac{P_{n+1}'(c)}{n} = 3\ln 3$$

$$\Leftrightarrow \lim_{n \to +\infty} n^2(x_n - x_{n+1}) = \ln 3.$$

Vậy với $a = 2$ thì giới hạn đã cho tồn tại, hữu hạn và khác $0$. Dễ thấy với $a > 2$ thì giới hạn đã cho bằng vô cùng và với $a < 2$ thì giới hạn đã cho bằng $0$. Vậy $a = 2$ là đáp số của bài toán. $\square$

Qua các bài toán trên, chúng ta thấy công cụ cơ bản để khảo sát các dãy số cho bởi dãy các PT là các định lí cơ bản của giải tích (về hàm liên tục, hàm đơn điệu, định lí về sự hội tụ của dãy số đơn điệu và bị chặn, định lí Lagrange) và mối liên hệ mang tính truy hồi giữa các PT. Hi vọng rằng việc phân tích các tình huống ở năm bài toán trên đây sẽ giúp chúng ta có một cách nhìn tổng quát cho các bài toán ở dạng này.
