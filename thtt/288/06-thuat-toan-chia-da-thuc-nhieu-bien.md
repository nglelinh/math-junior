---
layout: thtt_article
title: "Thuật toán chia đa thức nhiều biến"
slug: "06-thuat-toan-chia-da-thuc-nhieu-bien"
section: "Giới thiệu về Toán học cao cấp"
author: "Ngô Việt Trung (Viện Toán học)"
issue: 288
month: "06"
year: 2001
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/288/06-thuat-toan-chia-da-thuc-nhieu-bien/
---

Chúng ta ai cũng biết tầm quan trọng của thuật toán Euclid trong môn đại số. Thuật toán chia đa thức là thuật toán mở rộng thuật toán Euclid sang trường hợp nhiều biến. Nó ra đời trong những năm 70 nhằm giải quyết bài toán thử phần tử. Sau hơn 20 năm thuật toán này đã có những ứng dụng to lớn trong nhiều chuyên ngành toán học khác nhau. Bài báo này giới thiệu khái niệm thuật toán chia đa thức và ý nghĩa của nó đối với việc lập trình để giải quyết các bài toán có nhiều biến.

Trong toán học ta thường phải xét tập nghiệm của một hệ phương trình với $g_1, \dots, g_m$ đều là đa thức:
$$\begin{cases} g_1(x_1, \dots, x_n) = 0, \\ \dots\dots \\ g_m(x_1, \dots, x_n) = 0. \end{cases}$$

Nếu ta thêm vào hệ này một phương trình mới với $f$ là đa thức $f(x_1, \dots, x_n) = 0$ thì sẽ nảy sinh một vấn đề là liệu hệ phương trình mới có tương đương với hệ phương trình ban đầu không. Biến đổi hệ phương trình đầu ta có thể quy vấn đề này thành bài toán sau đây.

## Bài toán thử phần tử

Cho $f$ và $g_1, \dots, g_m$ là những đa thức nhiều biến. Khi nào ta có thể tìm được các đa thức $h_1, \dots, h_m$ sao cho
$$f = h_1 g_1 + \dots + h_m g_m.$$
Lúc đó ta gọi $f$ là một *tổ hợp tuyến tính đa thức* của $g_1, \dots, g_m$. Tất nhiên là nghiệm của một đa thức $f$ như vậy phải nằm trong tập nghiệm của hệ phương trình trên.

Trong *trường hợp một biến* có thể dễ dàng quy bài toán trên về trường hợp $m = 1$. Khi đó bài toán phát biểu lại dưới dạng: khi nào thì một đa thức $f(x)$ chia hết cho một đa thức $g(x)$ cho trước. Bài toán này được giải quyết bởi thuật toán Euclid. Thuật toán này cho phép ta xác định (sau một số hữu hạn phép tính chia đa thức) một đa thức $r(x)$ có bậc nhỏ hơn bậc của $g(x)$ sao cho $f(x)$ có thể viết dưới dạng $f(x) = h(x)g(x) + r(x)$. Ta có thể coi $r(x)$ như là phần dư của phép chia $f(x)$ cho $g(x)$. Do bậc của $r(x)$ nhỏ hơn bậc của $g(x)$ nên $f(x)$ chia hết cho $g(x)$ khi và chỉ khi $r(x) = 0$.

Tiếc rằng thuật toán Euclid không thể áp dụng trong trường hợp nhiều biến. Để thấy điều này ta hãy nhớ lại xem thuật toán Euclid làm việc như thế nào.

**Thuật toán Euclid:** Giả sử
$$f = a_0 x^s + a_1 x^{s-1} + \dots + a_s,\qquad g = b_0 x^t + b_1 x^{t-1} + \dots + b_t$$
với $s$ là bậc của $f$ và $t$ là bậc của $g$, tức là $a_0 \ne 0$ và $b_0 \ne 0$.
(1) Nếu $s < t$ thì ta đặt $r = f$.
(2) Nếu $s \ge t$ thì ta có thể viết $f = (a_0 / b_0) x^{s-t} g + f_1$ với bậc của $f_1$ nhỏ hơn bậc của $f$. Khi đó ta thay $f$ bằng $f_1$ và quay lại các bước (1), (2) như trên.
(3) Thuật toán phải dừng sau một số hữu hạn bước vì bậc của $f$ giảm dần.

*Trường hợp nhiều biến* có một khó khăn cơ bản là ta không thể quy về trường hợp $m = 1$ được. Ngay cả khi $m = 1$ thì ta cũng không thể áp dụng thuật toán Euclid vì nếu coi $f(x_1, \dots, x_n)$ và $g(x_1, \dots, x_n)$ là những đa thức một biến theo $x = x_n$ thì $a_0 / b_0$ không còn là một đa thức nữa và ta không thể tiếp tục các bước đi tiếp theo của thuật toán. Tuy thuật toán Euclid không giải quyết được bài toán thử phần tử nhưng nó đã chứa đựng mầm mống lời giải cho trường hợp nhiều biến. Đó là việc xét các hạng tử có bậc cao nhất và việc hạ bậc sau từng bước. Điểm mấu chốt ở đây là khái niệm bậc cho ta một quy tắc xác định thứ tự các hạng tử trong các đa thức một biến. Trong trường hợp nhiều biến thì khái niệm bậc thông thường không còn phù hợp nữa vì có thể có nhiều hạng tử có cùng bậc. Vì vậy người ta phải sắp xếp thứ tự các hạng tử theo một quy tắc nào đó và tìm cách giảm thứ tự sau mỗi bước.

## Thứ tự đơn thức và cơ sở Groebner

Do mỗi hạng tử ứng với một đơn thức $x_1^{a_1} \dots x_n^{a_n}$ nên người ta phải đưa ra một sự sắp xếp theo thứ tự thích hợp cho các đơn thức. Thứ tự hay được dùng đến nhất là *thứ tự từ điển*. Thứ tự này coi $x_1, \dots, x_n$ như là một bộ chữ cái và đơn thức $x_1^{a_1} \dots x_n^{a_n}$ như một từ có $a_1$ chữ $x_1$ ở đầu, ..., $a_n$ chữ $x_n$ ở đuôi:
$$x_1^a > x_1^{a-1} x_2 > \dots > x_1^{a-1} x_n > x_1^{a-2} x_2^2 > \dots$$

Tiếp theo ta sẽ thay hệ đa thức $g_1, \dots, g_m$ cho trước bởi một hệ các tổ hợp tuyến tính đa thức $e_1, \dots, e_p$ của $g_1, \dots, g_m$ sao cho nếu $f$ là một tổ hợp tuyến tính đa thức khác không của $g_1, \dots, g_m$ thì hạng tử cao nhất của $f$ sẽ chia hết cho hạng tử lớn nhất của một trong các đa thức $e_1, \dots, e_p$. Một hệ đa thức như vậy được gọi là một *cơ sở Groebner* của hệ $g_1, \dots, g_m$. Cơ sở Groebner luôn tồn tại.

**Ví dụ.** Xét hệ hai đa thức $g_1 = x_1^2 + 3x_1 x_2$, $g_2 = 2x_1^2 + x_2^2$. Nếu ta sắp xếp các đơn thức theo thứ tự từ điển thì $x_1^2 > x_1 x_2 > x_2^2$. Đơn thức lớn nhất của hai đa thức trên đều là $x_1^2$. Tuy nhiên chúng có một cơ sở Groebner là hệ các đa thức:
$$e_1 = x_1^2 + 3x_1 x_2 = g_1,$$
$$e_2 = x_1 x_2 - \frac{1}{6}x_2^2 = \frac{1}{6}(2g_1 - g_2),$$
$$e_3 = x_2^3 = \frac{1}{19}\left[(6x_1 + 19x_2)g_2 - (12x_1 + 2x_2)g_1\right]$$
*(lưu ý: $2g_1 - g_2 = 6x_1 x_2 - x_2^2$, chia cho $6$ cho $e_2$; bản in gốc in nhầm $1/16$)* với các hạng tử lớn nhất là $x_1^2, x_1 x_2, x_2^3$.

Thật vậy có thể thấy ngay hạng tử lớn nhất của bất kì một tổ hợp tuyến tính đa thức bậc $2$ của $g_1, g_2$ chỉ có thể là $x_1^2, x_1 x_2$. Còn hạng tử lớn nhất của bất kì một tổ hợp tuyến tính đa thức bậc $> 2$ của $g_1, g_2$ phải chia hết cho một trong các đơn thức $x_1^2, x_1 x_2, x_2^3$ vì mọi đơn thức bậc $> 2$ đều chia hết cho một trong các đơn thức này.

Một khi ta đã có một cơ sở Groebner thì ta cũng có một thuật toán chia tương tự như thuật toán Euclid. Thuật toán này xác định cho mỗi đa thức $f$ một đa thức $r$ có hạng tử lớn nhất không chia hết cho mọi hạng tử lớn nhất của $e_1, \dots, e_p$ sao cho $f$ có thể viết dưới dạng
$$f = h_1 e_1 + \dots + h_p e_p + r.$$
Do $e_1, \dots, e_p$ là những tổ hợp tuyến tính đa thức của $g_1, \dots, g_m$ nên $f$ là một tổ hợp tuyến tính của $g_1, \dots, g_m$ khi và chỉ khi $r$ là một tổ hợp tuyến tính đa thức của $g_1, \dots, g_m$. Theo định nghĩa của cơ sở Groebner thì điều này xảy ra khi và chỉ khi $r = 0$.

## Thuật toán chia

Giả sử $e_1, \dots, e_p$ là một cơ sở Groebner của hệ $g_1, \dots, g_m$.
(1) Nếu hạng tử lớn nhất của $f$ không chia hết cho hạng tử lớn nhất của mọi đa thức $e_1, \dots, e_p$ thì ta đặt $r = f$.
(2) Nếu hạng tử lớn nhất của $f$ chia hết cho hạng tử lớn nhất của một đa thức $e_i$, thì ta có thể viết
$$f = h e_i + f_1$$
với $h$ là thương của các hạng tử lớn nhất của $f$ và $e_i$, còn $f_1$ là một đa thức có hạng tử lớn nhất $<$ hạng tử lớn nhất của $f$ (điều này phụ thuộc vào sự lựa chọn thứ tự các đơn thức). Khi đó ta thay $f$ bằng $f_1$ và lại tiến hành các bước (1), (2) như trên.
(3) Thuật toán phải dừng sau một số hữu hạn bước vì hạng tử lớn nhất của $f$ có thứ tự giảm dần.

Sử dụng thuật toán chia ta có thể dễ dàng giải bài toán thử phần tử với mọi đa thức $f, g_1, \dots, g_m$ cho trước.

**Ví dụ.** Giả sử $f = x_1^3$ và $e_1, e_2, e_3$ là cơ sở Groebner trong ví dụ trên. Ta có:
$$x_1^3 = x_1 e_1 - 3x_1^2 x_2,\qquad 3x_1^2 x_2 = 3x_1 e_2 + \frac{1}{2}x_1 x_2^2,$$
$$\frac{1}{2}x_1 x_2^2 = \frac{1}{2}x_2 e_2 + \frac{1}{12}x_2^3,\qquad \frac{1}{12}x_2^3 = \frac{1}{12}e_3.$$
Vì vậy $x_1^3$ là một tổ hợp tuyến tính đa thức của hai đa thức $g_1 = x_1^2 + 3x_1 x_2$, $g_2 = 2x_1^2 + x_2^2$. Từ các bước trên ta cũng nhận được:
$$\begin{aligned}
x_1^3 &= x_1 e_1 - 3x_1 e_2 - \frac{1}{2}x_2 e_2 - \frac{1}{12}e_3 \\
&= x_1 g_1 - \frac{1}{12}(6x_1 + x_2)(2g_1 - g_2) - \frac{1}{228}\left[(6x_1 + 19x_2)g_2 - (12x_1 + 2x_2)g_1\right].
\end{aligned}$$

## Lịch sử và ứng dụng trên máy tính

Việc sử dụng các hệ đa thức giống như cơ sở Groebner đã xuất hiện từ đầu thế kỉ này trong các công trình của Gordan, Macaulay, Hilbert. Người đầu tiên thấy được tầm quan trọng thực tiễn của thuật toán chia là nhà toán học người Áo Groebner. Ông đã đặt vấn đề tính cơ sở Groebner làm đề tài luận án phó tiến sĩ cho học trò của ông là Buchberger. Năm 1970 Buchberger tìm thấy một thuật toán hữu hiệu để tính cơ sở Groebner. Sau này Buchberger mới phát hiện ra rằng Groebner đã biết những nét cơ bản của thuật toán này từ những năm 50.

Cơ sở Groebner được nghiên cứu đúng thời kì máy tính cá nhân ra đời và bắt đầu trở nên phổ cập. Ngay lập tức người ta thấy rằng có thể lập trình thuật toán chia để giải quyết các bài toán có nhiều biến mà ngày nay được gọi là *tính toán hình thức*. Thuật toán này đã chứa đựng những thuận lợi cơ bản cho việc lập trình như:
- Việc sắp xếp thứ tự các hạng tử của một đa thức cho phép ta biểu diễn một đa thức như một vectơ các hệ số và do đó ta có thể đưa dữ liệu về các đa thức vào trong máy tính một cách dễ dàng.
- Việc xét hạng tử lớn nhất của các đa thức cho phép máy tính chỉ cần thử tọa độ đầu tiên của các vectơ tương ứng.

Hiện nay các chương trình máy tính toán học lớn như MATHEMATICA, MAPLE, v.v... đều có cài đặt các thuật toán làm việc với cơ sở Groebner. Ngoài ra còn có những chương trình máy tính chuyên dụng khác được xây dựng chủ yếu dựa vào khái niệm cơ sở Groebner nhằm giải quyết các tính toán hình thức trong các chuyên ngành toán học khác nhau.
