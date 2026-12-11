---
layout: thtt_article
title: "Một phương pháp để chứng minh và sáng tạo bất đẳng thức"
slug: "02-mot-phuong-phap-de-chung-minh-va-sang-tao-bat-dang-thuc"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Ngọc Khuê"
issue: 117
month: "1–2"
year: 1981
magazine_pages: "5–7"
lang: vi
permalink: /thtt/117/02-mot-phuong-phap-de-chung-minh-va-sang-tao-bat-dang-thuc/
---

Các bạn thân mến!

Sự phát triển đi lên của toán học là một quá trình khái quát. Những hiểu biết lẻ tẻ dần dần được thống nhất lại trong những lý thuyết tổng quát. Mỗi lần đạt được một sự khái quát hóa như vậy, không những chúng ta có một công cụ lợi hại hơn để chứng minh những hiểu biết cũ dưới một cách nhìn thống nhất mà còn là một công cụ để sáng tạo cái mới. Lâu nay, các bạn hay gặp trong báo *Toán học và tuổi trẻ* hay trong các kỳ thi giỏi toán những bài chứng minh một bất đẳng thức; mỗi lần phải chứng minh như vậy lại phải đau đầu nghĩ ra một cách riêng. Và chắc có bạn cũng băn khoăn không biết người đầu tiên tìm ra bất đẳng thức đó họ tìm ra bằng cách nào. Trong bài này tôi cố gắng cung cấp cho các bạn một phương pháp để chứng minh và sáng tạo bất đẳng thức. Bạn sẽ gặp lại ở đây một số bất đẳng thức đã từng gặp trong báo *Toán học và tuổi trẻ* nhưng lần này được chứng minh bằng một phương pháp chung. Và bạn hãy thử dùng phương pháp này để tự tìm ra những bất đẳng thức mới. Phương pháp tôi sắp trình bày là phương pháp dùng tính chất lồi, lõm của hàm số; nó rất đơn giản vì phát hiện ra một hàm số là lồi hay lõm là một việc rất đơn giản, chỉ việc dựa vào dấu của đạo hàm cấp hai (cụ thể là trong khoảng nào mà $y'' > 0$ thì hàm số lồi trong khoảng đó, $y'' \le 0$ thì hàm số lõm, và ngược lại).

## I — Định nghĩa hàm số lồi

1) Hàm số $y = f(x)$ xác định và liên tục trong khoảng $X$ gọi là lồi trong khoảng đó nếu đối với mọi $x_1, x_2 \in X$ và với mọi số dương $q_1, q_2 > 0$ ($q_1 + q_2 = 1$) ta có:

$$f(q_1 x_1 + q_2 x_2) \le q_1 f(x_1) + q_2 f(x_2). \tag{1}$$

2) Về mặt hình học điều đó có nghĩa là mọi điểm của bất cứ cung $A_1 A_2$ nào của đồ thị đều nằm dưới cát tuyến $A_1 A_2$ hoặc cùng lắm là nằm ngay trên cát tuyến $A_1 A_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/117/figures/fig-02-h1.svg' | relative_url }}" alt="Đồ thị hàm số lồi trên đoạn [x1, x2] với cung A1AA2 nằm dưới cát tuyến A1BA2">
  <figcaption>Hình minh họa định nghĩa hàm số lồi</figcaption>
</figure>

Thực vậy, biểu thức $x = q_1 x_1 + q_2 x_2$ (2) (với $x_1 < x_2$) với sự lựa chọn $q_1, q_2$ như trên sẽ thỏa mãn $x_1 < x < x_2$ (tức là nằm trong khoảng $x_1$ đến $x_2$):

vì $x = q_1 x_1 + q_2 x_2 > q_1 x_1 + q_2 x_1 = (q_1 + q_2)x_1 = x_1$,
$x = q_1 x_1 + q_2 x_2 < q_1 x_2 + q_2 x_2 = (q_1 + q_2)x_2 = x_2$.

Ngược lại bất cứ điểm $x$ nào trong $[x_1, x_2]$ đều biểu diễn được ở dạng (2) với

$$q_1 = \frac{x_2 - x}{x_2 - x_1}, \qquad q_2 = \frac{x - x_1}{x_2 - x_1}.$$

Phương trình cát tuyến $A_1 A_2$ là

$$y(x) = y_2 + \frac{y_2 - y_1}{x_2 - x_1}(x - x_2),$$

do đó

$$y(B) = y(q_1 x_1 + q_2 x_2) = q_1 y_1 + q_2 y_2 = q_1 f(x_1) + q_2 f(x_2) = \text{vế phải ở (1)}.$$

Về mặt hình học $f(A) \le y(B)$ chính là (1).

3) Có thể chứng minh bằng quy nạp rằng bất đẳng thức (1) là trường hợp $n = 2$ của bất đẳng thức sau đây:

$$f\left(\sum_{i=1}^n q_i x_i\right) \le \sum_{i=1}^n q_i f(x_i) \qquad \left(\text{với mọi } q_i > 0 \text{ và } \sum_{i=1}^n q_i = 1\right). \tag{3}$$

Bất đẳng thức (3) gọi là **bất đẳng thức Jensen**; có thể dùng nó để định nghĩa cho hàm số lồi. (3) được mở rộng cho các số $q_i > 0$ bất kỳ không nhất thiết có tổng bằng đơn vị, cụ thể là:

$$f\left(\frac{\sum q_i x_i}{\sum q_i}\right) \le \frac{\sum q_i f(x_i)}{\sum q_i}. \tag{4}$$

## II — Các ví dụ áp dụng

### Ví dụ 1

*Chứng minh rằng với mọi số $a_i, b_i > 0$, ta có:*

$$\sum_{i=1}^n a_i^k b_i^{1-k} \ge \left(\sum_{i=1}^n a_i\right)^k \left(\sum_{i=1}^n b_i\right)^{1-k} \quad \text{với } k \ge 1 \text{ và } k < 0,$$

$$\sum_{i=1}^n a_i^k b_i^{1-k} \le \left(\sum_{i=1}^n a_i\right)^k \left(\sum_{i=1}^n b_i\right)^{1-k} \quad \text{với } 0 < k < 1.$$

*(Mở rộng bất đẳng thức thứ hai của bạn Lê Quốc Hán đăng trong báo THvTT số 95, tháng 2 năm 1977).*

**Giải.** Rõ ràng khi $k = 1$ thì ta có đẳng thức. Xét hàm số $y = x^k$ với $x > 0$: rõ ràng $y'' = k(k-1)x^{k-2} \Rightarrow y'' > 0$ với $k > 1$ và $k < 0$, còn $y'' < 0$ với $0 < k < 1$ nên hàm số $y = x^k$ là hàm số lồi trong khoảng $(0, \infty)$ với $k > 1$ và $k < 0$ và hàm số $z = -x^k$ là hàm số lồi trong khoảng $(0, \infty)$ với $0 < k < 1$. Áp dụng (3) với $q_i = b_i / \sum_i b_i$, $x_i = a_i / b_i$ cho hàm số $y$ và $z$ ta có:

1) Với $k > 1$ và $k < 0$:

$$\frac{\sum_i \dfrac{a_i^k}{b_i^{k-1}}}{\sum_i b_i} \ge \left(\frac{\sum_i a_i}{\sum_i b_i}\right)^k \iff \sum_i a_i^k b_i^{1-k} \ge \left(\sum_i a_i\right)^k \left(\sum_i b_i\right)^{1-k}.$$

2) Với $0 < k < 1$:

$$\sum_i \left(-a_i^k b_i^{-k}\right)\left[b_i\left(\sum_i b_i\right)^{-1}\right] \ge -\left[\sum_i \left(a_i / \sum_i b_i\right)\right]^k.$$

Đổi dấu hai vế và để ý đơn giản cả hai vế cho $B = \sum_i b_i$ ta có:

$$\sum_i a_i^k b_i^{1-k} \le \left(\sum_i a_i\right)^k \left(\sum_i b_i\right)^{1-k} \quad \text{với } 0 < k < 1.$$

### Ví dụ 2

*(Bài thi đại số học sinh giỏi lớp 10 toàn miền Bắc năm học 1964–1965, đăng trong báo THvTT số 14, tháng 11 năm 1965).*

1) *Cho $n$ số không âm $x_i$ có tổng bằng $a$ không đổi. Chứng minh rằng tổng $\sum_{i=1}^n x_i^m$ bé nhất khi $x_1 = x_2 = \dots = x_n$ ($m \ge 1$).*
2) *Người ta muốn chứa $1\,\text{m}^3$ bột hóa chất vào 8 thùng gỗ hình lập phương mà mỗi mặt là một tấm gỗ có bề dày không đáng kể. Giá tiền mỗi tấm như thế tỷ lệ với bình phương diện tích của nó. Hỏi phải chọn các cạnh $x_1, x_2, \dots, x_8$ của tám thùng gỗ ấy là bao nhiêu để tốn ít tiền nhất?*

**Bài giải:**

1) Hàm $y = x^m$ ($m \ge 1$) là lồi vì $y'' \ge 0$ nên áp dụng bất đẳng thức Jensen ta có (với $p_1 = p_2 = \dots = 1$):

$$\sum_{i=1}^n x_i^m \ge n\left(\frac{\sum x_i}{n}\right)^m = \frac{a^m}{n^{m-1}}$$

và chỉ có dấu bằng khi $m = 1$ hoặc $m > 1$ và $x_1 = x_2 = \dots = x_n = a/n$.

2) Theo đầu bài $x_1^3 + x_2^3 + \dots + x_8^3 = 1$.

Mỗi thùng thứ $i$ cần 6 tấm gỗ diện tích $x_i^2$, giá tiền mỗi tấm tỉ lệ với bình phương diện tích cho nên giá tiền ít nhất nếu $\sum_{i=1}^8 x_i^4$ bé nhất.

Đặt $y_i = x_i^3 \ge 0$, vấn đề là tìm cực tiểu của

$$T = \sum_{i=1}^8 y_i^{4/3} \quad \text{với } y_i \ge 0 \text{ và } y_1 + y_2 + \dots + y_8 = 1.$$

Theo phần trên ta có $y_1 = y_2 = \dots = y_8 = 1/8$, tức là $x_1 = x_2 = \dots = x_8 = 1/2$.

### Ví dụ 3

*Chứng minh rằng nếu $x_i > 0$, $n > 1$ và $x_1^\alpha + x_2^\alpha + \dots + x_n^\alpha = x^\alpha$ thì:*

1) $\displaystyle \sum_i x_i^k < x^k \le n^{\frac{k-\alpha}{\alpha}} \sum_i x_i^k$ với $k > \alpha > 0$ và $k < \alpha < 0$,
2) $\displaystyle \sum_i \frac{x_i^k}{n^{\frac{\alpha-k}{\alpha}}} \le x^k < \sum_i x_i^k$ với $0 < k < \alpha$ và $\alpha < k < 0$.

*(Hoàn chỉnh, mở rộng bất đẳng thức trong mục «Bạn đọc tìm tòi» trong số báo 32 tháng 5-1967).*

**Bài giải:** Xét hàm $f(y) = y^r$; hàm này lồi với $r > 1$ và lõm với $0 < r < 1$. Đặt $k = \alpha r$ ta có $k > \alpha > 0$ và $k < \alpha < 0$ nếu $r > 1$, và $0 < k < \alpha$, $\alpha < k < 0$ nếu $0 < r < 1$. Đặt $y_i = x_i^\alpha$, $y = x^\alpha$, ta có theo đầu bài $\sum_i y_i = y$. Áp dụng bất đẳng thức Jensen (4) ta có:

$$\left(\frac{\sum_i y_i}{n}\right)^r \le \frac{\sum_i y_i^r}{n} \quad \text{với } r > 1$$

và

$$\left(\frac{\sum_i y_i}{n}\right)^r \ge \frac{\sum_i y_i^r}{n} \quad \text{với } 0 < r < 1,$$

tức là $y^r \le n^{r-1}\sum_i y_i^r$ với $r > 1$; $y^r \ge n^{r-1}\sum_i y_i^r$ với $0 < r < 1$, hay là

$$x^k \le n^{\frac{k-\alpha}{\alpha}}\sum_i x_i^k \quad \text{với } r > 1,$$

$$x^k \ge \sum_i \frac{x_i^k}{n^{\frac{\alpha-k}{\alpha}}} \quad \text{với } 0 < r < 1.$$

Kết hợp với kết quả trước của bài báo ta có điều phải chứng minh.

### Ví dụ 4

*Chứng minh bất đẳng thức Cauchy–Hölder:*

$$\sum_{i=1}^n a_i b_i \le \left(\sum_i a_i^p\right)^{1/p} \left(\sum_i b_i^q\right)^{1/q}$$

*với $a_i, b_i > 0$; $p, q > 1$ và $1/p + 1/q = 1$.*

**Bài giải:** Hàm $y = x^k$ với $x > 0, k > 1$ là hàm lồi nên áp dụng (4) ta có $\left(\sum_i p_i x_i\right)^k \le \left(\sum_i p_i\right)^{k-1}\sum_i p_i x_i^k$. Đặt $k = p$, $p_i = b_i^{p/(p-1)} = b_i^q$ và $x_i = a_i b_i^{1/(1-p)}$ ta có ngay bất đẳng thức phải tìm.

---

Tóm lại qua các ví dụ trên ta thấy tác dụng to lớn của phương pháp hàm số lồi mà chủ yếu là bất đẳng thức Jensen. Nếu bạn biết lấy đạo hàm của $\log x$ (nó tỉ lệ với $1/x$) hoặc có một cách khác để chứng minh rằng $-\log x$ ($x > 0$) lồi thì bạn còn mở rộng khả năng ứng dụng (3) hoặc (4); ví dụ để chứng minh rằng nếu $x_1, x_2, \dots, x_n > 0$ thì

$$(x_1 x_2 \cdots x_n)^{(x_1 + x_2 + \dots + x_n)/n} \le x_1^{x_1} x_2^{x_2} \cdots x_n^{x_n}$$

(bài số 5/85 của báo *Toán học và tuổi trẻ*). Và bạn hãy thử sáng tạo cái mới.
