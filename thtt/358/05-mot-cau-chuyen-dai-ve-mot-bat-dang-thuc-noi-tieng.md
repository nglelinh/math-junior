---
layout: thtt_article
title: "Một câu chuyện dài về một bất đẳng thức nổi tiếng"
slug: "05-mot-cau-chuyen-dai-ve-mot-bat-dang-thuc-noi-tieng"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Vũ Đình Hòa (GV ĐHSP Hà Nội) sưu tầm"
issue: 358
month: "04"
year: 2007
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/358/05-mot-cau-chuyen-dai-ve-mot-bat-dang-thuc-noi-tieng/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/photos/banner-toan-so-cap.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Trong các bất đẳng thức nổi tiếng, có một bất đẳng thức mà đã thu hút sự chú ý của rất nhiều nhà toán học lừng danh trên thế giới trong suốt một thời gian nửa thế kỉ. Đó là bất đẳng thức Shapiro (ông đã nêu bài toán này trên tạp chí toán nổi tiếng *American Mathematical Monthly* vào năm 1954) mà chúng ta thường hay gọi là bất đẳng thức Nesbit (Nasơbít) và được phát biểu như sau:

*Với mọi $x_i \ge 0$, $x_i + x_{i+1} > 0$ ($i = 1, \dots, n$), $x_{n+i} = x_i$ thì*

$$S_n(x_1, \dots, x_n) = \sum_{i=1}^n \frac{x_i}{x_{i+1} + x_{i+2}} \ge \frac{n}{2} \qquad (1)$$

*dấu bằng xảy ra nếu và chỉ nếu các mẫu số của các phân thức bằng nhau, tức là $x_1 = x_2 = \dots = x_n$.*

Nó nổi tiếng đến mức mà trong năm 1990, tại hội nghị toán học Oberwolfach về các bất đẳng thức, các nhà toán học đã phải nhắc lại toàn bộ lịch sử chứng minh lâu dài của nó mà đôi khi được xem là vô vọng. Bất đẳng thức Shapiro tuy với vẻ bề ngoài cực kì đơn giản nhưng để chứng minh nó là điều vô cùng khó, do chúng ta phải xét một số lượng rất lớn các trường hợp riêng biệt. Điều này không làm cho chúng ta ngạc nhiên, bởi vì *bất đẳng thức Shapiro không đúng với mọi số tự nhiên $n$*. Do khuôn khổ bài báo này, chúng tôi chỉ cố gắng trình bày tóm tắt lại các kết quả quan trọng của các nhà toán học liên quan đến bất đẳng thức này mà không đề cập chi tiết đến các chứng minh bởi vì trong một số trường hợp việc chứng minh đòi hỏi phải sử dụng đến các kiến thức của toán cao cấp vượt ra ngoài chương trình toán phổ thông.

Ngược dòng lịch sử có lẽ là nhà toán học Nesbit là người đầu tiên đã đề cập đến bất đẳng thức này cho trường hợp $n = 3$. Sau đây là một chứng minh rất đơn giản cho trường hợp này.

Đặt $y_1 = x_2 + x_3$, $y_2 = x_3 + x_1$, $y_3 = x_1 + x_2$. Từ bất đẳng thức Cauchy ta có

$$(y_1 + y_2 + y_3)\left(\frac{1}{y_1} + \frac{1}{y_2} + \frac{1}{y_3}\right) \ge 9 \quad \text{hay} \quad \frac{y_2 + y_3}{y_1} + \frac{y_3 + y_1}{y_2} + \frac{y_1 + y_2}{y_3} \ge 6$$

và vì vậy $\dfrac{x_1}{x_2 + x_3} + \dfrac{x_2}{x_3 + x_1} + \dfrac{x_3}{x_1 + x_2} \ge \dfrac{3}{2}$.

Một điều thú vị là khi $n = 3$, (1) sẽ có dạng tương đương như sau:

$$(x_1 + x_2 + x_3)(x_1^2 + x_2^2 + x_3^2) \le 3(x_1^3 + x_2^3 + x_3^3) \qquad (2).$$

Bất đẳng thức trên có thể chứng minh bằng cách sử dụng tính đơn điệu của $M_t = \left(\dfrac{1}{n}\displaystyle\sum_{i=1}^n x_i^t\right)^{1/t}$ theo $t$.

Tuy nhiên, khi $n > 3$ việc chứng minh sẽ không còn dễ dàng như trên. Mãi đến năm 1958, Mordell đã đưa ra một chứng minh (1) cho $n \le 6$, đơn giản nhưng lại rất sáng tạo như sau: Đặt $y_i = x_{i+1} + x_{i+2}$ với các chỉ số được lấy một cách tuần hoàn. Do

$$\left(\sum_{i=1}^n \frac{x_i}{y_i}\right)\left(\sum_{i=1}^n x_i y_i\right) = \left(\sum_{i=1}^n x_i\right)^2 + \sum_{i=1}^n x_i y_i \sum_{\substack{j=1 \\ j \neq i}}^n \frac{x_j}{y_j}$$

nên bất đẳng thức sau đúng thì bất đẳng thức (1) cũng đúng:

$$\left(\sum_{i=1}^n x_i\right)^2 \ge \frac{n}{2}\sum_{i=1}^n x_i y_i \qquad (3).$$

- Nếu $n = 4$ thì (3) sẽ trở thành $\left(\displaystyle\sum_{i=1}^4 x_i\right)^2 \ge 2[x_1(x_2+x_3) + x_2(x_3+x_4) + x_3(x_4+x_1) + x_4(x_1+x_2)]$. Qua một vài tính toán đơn giản ta có $(x_1 - x_3)^2 + (x_2 - x_4)^2 \ge 0$. Vì vậy (3) đúng cho $n = 4$.
- Trường hợp $n = 5$ được rút ra từ bất đẳng thức:

$$(n - 1)\left(\sum_{i=1}^n x_i\right)^2 \ge 2n \sum_{i < j} x_i x_j \qquad (4)$$

và bất đẳng thức này đúng cho mọi $n$ và mọi $x_i$ thực. Khi $n = 5$, ta có $\displaystyle\sum_{i < j} x_i x_j = \sum_{i=1}^n x_i y_i$ và $\dfrac{2n}{n-1} = \dfrac{n}{2}$. Vì vậy (4) tương đương với (3).
- Sau cùng khi $n = 6$ thì (3) được rút ra từ bất đẳng thức đã biết

$$\sum_{i=1}^m x_i^2 \ge \frac{1}{m}\left(\sum_{i=1}^m x_i\right)^2 \qquad (5).$$

Đặt $S_n = \displaystyle\sum_{i=1}^n x_i$, ta xét

$$3[x_1(x_2+x_3) + \dots + x_6(x_1+x_2)] = 3\left(\sum_{i < j} x_i x_j - x_1 x_4 - x_2 x_5 - x_3 x_6\right) = \frac{3}{2}\left(S_6^2 - \sum_{i=1}^6 x_i^2 - 2x_1 x_4 - 2x_2 x_5 - 2x_3 x_6\right)$$

$$= \frac{3}{2}\bigl\{S_6^2 - [(x_1+x_4)^2 + (x_2+x_5)^2 + (x_3+x_6)^2]\bigr\}.$$

Vì vậy (3) tương đương với $(x_1+x_4)^2 + (x_2+x_5)^2 + (x_3+x_6)^2 \ge \dfrac{1}{3}[(x_1+x_4)+(x_2+x_5)+(x_3+x_6)]^2$. Kết quả này đúng theo bất đẳng thức (5) với $m = 3$.

Đây là một chứng minh rất đẹp cho trường hợp $n \le 6$. Tuy nhiên, chúng ta không thể áp dụng cách chứng minh của Mordell như thế cho trường hợp $n > 6$ bởi vì bất đẳng thức (3) không còn đúng nữa. Mordell cũng đã chứng minh cho trường hợp $n \ge 7$:

$$\left(\sum_{i=1}^n x_i\right)^2 \ge 3\sum_{i=1}^n x_i y_i.$$

Hằng số $3$ là ước lượng tốt nhất. Mordell đã giả định rằng bất đẳng thức Shapiro sẽ không đúng với mọi $n \ge 7$. Năm 1956, Lighthill lần đầu tiên đã tìm ra một phản ví dụ cho bất đẳng thức này với $n = 20$. Hai năm sau, ngoài Mordell, Zulauf và Rankine cũng tìm ra một phản ví dụ cho $n = 14$. Zulauf cũng đã tìm ra kết quả sau:

$$S_{n+2}(x_1, \dots, x_n, x_{n-1}, x_n) = S_n(x_1, \dots, x_n) + 1 \qquad (6).$$

Từ đây ông nhận xét rằng nếu tìm được một phản ví dụ cho (1) với $n$ nào đó, thì cũng sẽ có các phản ví dụ khác cho $n + 2, n + 4, \dots$

Năm 1959, Zulauf lại cho thêm một phản ví dụ khác với $n = 53$. Năm 1963, Diananda tìm được kết quả khác:

$$S_{n+1}(x_1, \dots, x_n, x_n) = S_n(x_1, \dots, x_n) + \frac{1}{2} - \frac{(x_n - x_{n-1})(x_n - x_1)}{2x_n(x_n + x_1)}.$$

Do đó, nếu với một bộ giá trị $(x_1, \dots, x_n)$ nào đó ta có $S_n(x_1, \dots, x_n) \le \dfrac{n}{2}$ và có một giá trị $r$ nào đó, $1 \le r \le n$, để mà $x_{r-1}, x_r, x_{r+1}$ (chỉ số tuần hoàn) đơn điệu (có thể giả sử $r = n$), thì sẽ dẫn đến $S_{n+1}(x_1, \dots, x_n, x_n) \le \dfrac{n+1}{2}$. Với $n$ lẻ luôn có một giá trị $r$ như thế. Diananda rút ra định lí sau:

**Định lí.** *Nếu (1) sai với $n = n_0$ lẻ nào đó, thì nó sẽ sai cho mọi $n \ge n_0$. Nếu (1) đúng cho $n = n_0$ chẵn nào đó thì nó cũng sẽ đúng cho mọi $n \le n_0$.*

Cùng với định lí này ông đã đưa ra một phản ví dụ cho (1) với $n = 27$. Điều này có nghĩa là (1) sai với mọi $n$ lẻ $\ge 27$. Với $n$ chẵn, dấu bằng của (1) xảy ra ở mọi điểm $x^\alpha = \dfrac{1}{2}(1+\alpha, 1-\alpha, \dots, 1+\alpha, 1-\alpha)$ ($0 \le \alpha \le 1$), trong khi với $n$ lẻ nó chỉ xảy ra với $x^0 = (1, \dots, 1)$.

Cùng lúc này Djokovic đã chứng minh rằng (1) đúng cho $n = 8$ và Bajsanski chứng minh (1) đúng cho $n = 7$. Năm 1968, Nowosad chứng minh (1) đúng cho $n = 10$ và do đó đúng cho $n = 9$. Năm 1971, Daykin và Malcolm chứng minh (1) sai với $n = 25$ và Kristiansen chứng minh (1) đúng cho $n = 12$ (và do đó đúng cho $n = 11$). Vào năm này Drinfeld đã đưa ra một chứng minh rất ngắn gọn, sơ cấp mà lại sáng tạo, đồng thời chỉ ra bất đẳng thức Shapiro đúng với mọi $n$:

$$\sum_{i=1}^n \frac{x_i}{x_{i+1} + x_{i+2}} \ge \frac{n}{2}\cdot 0{,}989133\dots$$

Việc chứng minh dựa theo một định lí nổi tiếng và một bất đẳng thức hoán vị sau đây:

- **Định lí.** *Nếu đặt $g(x)$ là một bao lồi dưới của hai hàm lồi giảm $f(x) = 2\bigl(e^x + e^{\frac{x}{2}}\bigr)^{-1}$ và $h(x) = e^{-x}$ thì $\inf \dfrac{2}{n} S_n(x_1, \dots, x_n) \ge g(0)$ đúng với mọi $n$.* Giá trị thực của $g(0)$ rất gần với $1$: $g(0) = 0{,}989133\dots$ và nó không phải là một số đại số.
- **Bất đẳng thức hoán vị.** *Nếu $a_1 \le \dots \le a_n$ và $b_1 \ge \dots \ge b_n$ thì đối với bất kì hoán vị $\{k_1, \dots, k_n\}$ nào của các chỉ số, ta có $\displaystyle\sum_{i=1}^n a_i b_{k_i} \ge \sum_{i=1}^n a_i b_i$.*

Năm 1976, Godunova và Levin đã chứng minh (1) đúng cho $n = 12$; Bushell đưa ra phản ví dụ khác cho $n = 25$ và chứng minh sơ cấp mới cho $n = 7$. Bushell cùng với Craven chứng minh (1) đúng với mọi $n$ lẻ $\le 23$. Năm 1979, Troesch và Searcy chứng minh (1) không đúng với mọi $n$ chẵn $\ge 14$. Năm 1985, Troesch chứng minh (1) đúng cho $n = 13$ và đến năm 1989 ông chứng minh được cho $n = 23$ (và qua đó cho $15, 17, 19, 21$).

Gần 40 năm sau khi Shapiro đề xuất bài toán, chính Troesch đã kết thúc giai đoạn lịch sử kéo dài này với kết quả nổi tiếng:

**Bất đẳng thức (1) đúng với mọi $n$ chẵn $\le 12$ và $n$ lẻ $\le 23$. Với mọi giá trị khác của $n$ thì (1) sai.**

Năm 1992, Achim Clausing đã đề nghị bài toán mở rộng sau:

$$\sum_{i=1}^n \frac{x_i}{x_{i+2} + x_{i+3}} \ge \left[\frac{n}{3}\right]$$

với $[a]$ là phần nguyên của $a$. Có lẽ đây lại là một thách thức lớn nữa cho các nhà toán học trẻ trong thế kỉ XXI này.

*(Theo tạp chí toán International Series of Numerical Mathematics, 1992)*
