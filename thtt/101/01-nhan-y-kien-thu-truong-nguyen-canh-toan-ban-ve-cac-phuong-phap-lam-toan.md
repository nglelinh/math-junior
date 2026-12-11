---
layout: thtt_article
title: "Nhân ý kiến của Thứ trưởng Bộ Giáo dục Nguyễn Cảnh Toàn, hãy bàn về các phương pháp làm toán"
slug: "01-nhan-y-kien-thu-truong-nguyen-canh-toan-ban-ve-cac-phuong-phap-lam-toan"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Thái Hòe"
issue: 101
month: "3–4"
year: 1978
magazine_pages: "1–3"
lang: vi
permalink: /thtt/101/01-nhan-y-kien-thu-truong-nguyen-canh-toan-ban-ve-cac-phuong-phap-lam-toan/
---

Trong bài báo «Học toán, làm toán một cách thông minh sáng tạo» của Thứ trưởng Bộ Giáo dục Nguyễn Cảnh Toàn đăng trên báo *Khoa học và Đời sống* (số 10, kỳ thứ 2, tháng 5 năm 1977), tác giả đã nhấn mạnh vai trò của việc phân tích giả thiết, phân tích kết luận, hoặc kết hợp phân tích cả hai phía nhằm phát hiện mối liên hệ logic giữa chúng. Đồng thời, người làm toán cần biết tổng hợp — luôn bao quát cả giả thiết lẫn kết luận để hướng quá trình phân tích từ hai phía đi tới chỗ gặp nhau.

Qua bài viết này, bằng các bài toán cụ thể, ta sẽ minh họa những ý kiến trên — thực chất là các phương pháp tìm tòi lời giải bài toán.

## Bài toán 1

**Đề bài.** Cho đa thức

$$P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n \qquad (n \ge 2)$$

có $n$ nghiệm phân biệt. Chứng minh rằng:

$$(n - 1)a_1^2 > 2n a_0 a_2.$$

### Lời giải 1

Trước hết ta hãy dựa vào giả thiết $P(x)$ có $n$ nghiệm phân biệt. Khi đó $P'(x)$ cũng là đa thức và có $n - 1$ nghiệm phân biệt (điều này có thể chứng minh được). Lập luận tiếp tục, ta có $P^{(n-2)}(x)$ là một tam thức bậc hai và có $2$ nghiệm phân biệt. Do đó biệt thức $\Delta$ của tam thức đó phải là một số dương.

Ta hy vọng rằng, trong biểu thức $\Delta > 0$ sẽ suy ra kết quả của bài toán đặt ra. Nếu vậy thì lời giải bài toán coi như được giải quyết.

Ta tiến hành cụ thể đường lối đó. Bằng cách đạo hàm liên tiếp đa thức $P(x)$ đã cho $n - 2$ lần, ta thu được:

$$P^{(n-2)}(x) = a_0 \cdot \frac{n!}{2} x^2 + a_1 \cdot (n - 1)! x + a_2 (n - 2)!$$

và

$$\begin{aligned}
\Delta &= a_1^2 \cdot [(n - 1)!]^2 - 2 \cdot a_0 \cdot a_2 \cdot n! (n - 2)! \\
&= (n - 2)! (n - 1)! \bigl[(n - 1)a_1^2 - 2 a_0 a_2 n\bigr].
\end{aligned}$$

Do $(n - 2)! (n - 1)! > 0$ với $n \ge 2$, cho nên từ $\Delta > 0$ ta suy ra:

$$(n - 1)a_1^2 > 2n a_0 a_2.$$

Bất đẳng thức cuối cùng thu được từ kết quả $\Delta > 0$ chính là yêu cầu đòi hỏi của bài toán.

Như vậy là nhờ khai thác đúng hướng giả thiết của bài toán mà từ kết quả của việc khai thác và sử dụng kết quả có được ta suy ra được kết luận của bài toán.

### Lời giải thứ 2

Ta hãy từ kết quả của bài toán đòi hỏi:

$$(n - 1)a_1^2 > 2n a_0 a_2. \tag{1}$$

Điều đòi hỏi đó tương đương với:

$$(n - 1)\left(\frac{a_1}{a_0}\right)^2 > 2n \left(\frac{a_2}{a_0}\right). \tag{*}$$

Cũng không phải ngẫu nhiên ta nghĩ đến việc suy ra bất đẳng thức $(*)$, mà chính là xuất phát từ suy nghĩ sau: Trong bất đẳng thức $(1)$ có mặt các hệ số $a_0, a_1, a_2$ — các hệ số đó có mặt trong định lý Viét đối với phương trình bậc $n$ có nghiệm phân biệt. Chính là ta đã nghĩ đến việc sử dụng định lý Viét.

Bây giờ ta lại dựa vào giả thiết $P(x)$ có $n$ nghiệm phân biệt, sử dụng định lý Viét ta có:

$$\begin{aligned}
\frac{a_1}{a_0} &= -(x_1 + x_2 + \dots + x_n), \\
\frac{a_2}{a_0} &= x_1 x_2 + x_1 x_3 + \dots + x_{n-1} x_n.
\end{aligned}$$

Khi đó, ta có dãy các biến đổi tương đương sau (đặt $B = x_1 x_2 + \dots + x_{n-1} x_n$):

$$\begin{aligned}
(1) \iff (*) &\iff (n - 1)(x_1 + \dots + x_n)^2 > 2n(x_1 x_2 + \dots + x_{n-1} x_n) \\
&\iff (n - 1)\bigl[(x_1^2 + x_2^2 + \dots + x_n^2) + 2B\bigr] > 2n B \\
&\iff (n - 1)(x_1^2 + x_2^2 + \dots + x_n^2) > 2B \\
&\iff n(x_1^2 + x_2^2 + \dots + x_n^2) > (x_1 + x_2 + \dots + x_n)^2. \tag{3}
\end{aligned}$$

Chỉ cần chứng minh sự đúng đắn của bất đẳng thức $(3)$ là bài toán được giải quyết. Bất đẳng thức $(3)$ có được từ quá trình kết hợp phân tích kết luận cùng với giả thiết của bài toán.

Nhưng sự đúng đắn của $(3)$ là hiển nhiên do việc ta áp dụng bất đẳng thức Bu-nhia-cốp-xki cho $2n$ số $1, 1, \dots, 1$ và $x_1, x_2, \dots, x_n$ (dấu đẳng thức không xảy ra vì $x_1, x_2, \dots, x_n$ phân biệt).

## Bài toán 2

**Đề bài.** Chứng minh rằng tam giác $ABC$ là cân nếu điều kiện sau đây thỏa mãn:

$$\frac{2\sin A \cdot \sin B}{\sin C} = \cot\frac{C}{2}. \tag{1}$$

### Lời giải

Có những bài toán mà lời giải có được bằng cách kết hợp phân tích cả giả thiết và kết luận của bài toán. Quá trình phân tích và lời giải dưới đây sẽ chỉ rõ nếu không kết hợp chặt chẽ sự phân tích đồng thời giả thiết và kết luận thì không khẳng định được tính đúng đắn của phương hướng và lời giải bài toán.

Yêu cầu đòi hỏi của bài toán là tam giác $ABC$ cân. Để chứng minh một tam giác là cân ta có thể sử dụng các tính chất của một tam giác cân chẳng hạn tam giác có hai cạnh bằng nhau hoặc hai góc bằng nhau…

Chọn hướng nào trong hai hướng đó? Ở đây tất nhiên ta sẽ chọn hướng thứ hai: Chứng minh tam giác có hai góc bằng nhau, vì giả thiết cho ta một hệ thức giữa các góc của tam giác đó thông qua các hàm số lượng giác của chúng.

Như vậy là ta sẽ chứng minh một trong các khả năng sau đây: $A = B;\; B = C;\; C = A$.

Ta sẽ chứng minh khả năng nào?

Lại phân tích dạng của biểu thức đã cho trong giả thiết. Ta nhận thấy rằng, biểu thức đó có tính đối xứng đối với $\sin A$ và $\sin B$ mà không xảy ra điều đó đối với $\sin A$ và $\sin C$ hoặc $\sin B$ và $\sin C$. Như vậy có thể khẳng định được phương hướng chứng minh là $A = B$.

Ta hãy tìm cách chứng minh $A = B$ hay cũng là $A - B = 0$.

Hiển nhiên ta phải chứng minh điều này thông qua các hàm số lượng giác. Để chứng minh $A - B = 0$, ta phải chọn một trong hai cách sau đây:

- Chứng minh $\sin(A - B) = 0$, hoặc
- Chứng minh $\cos(A - B) = 1$.

Ta chọn đường nào?

Lại phải bám vào giả thiết bài toán. Trong giả thiết của bài toán có chứa biểu thức $2\sin A \cdot \sin B$. Biểu thức đó cho ta $\cos(A - B)$ mà không cho ta suy ra $\sin(A - B)$. Cũng không thể biến đổi từ biểu thức giả thiết để làm xuất hiện $\sin(A - B)$ để mà chứng minh $\sin(A - B) = 0$ được. Như vậy là đường lối giải toán cuối cùng đã chọn được và ta có thể phát biểu như sau:

Để chứng minh tam giác $ABC$ cân (nếu có biểu thức giả thiết đã cho) ta hãy chứng minh $\cos(A - B) = 1$.

Lời giải bài toán ngắn gọn như sau:

$$\begin{aligned}
(1) &\iff \cos(A - B) - \cos(A + B) = \sin C \cdot \cot\frac{C}{2} \\
&\iff \cos(A - B) + \cos C = 2\cos^2\frac{C}{2} \qquad (\text{do } C + A + B = \pi) \\
&\iff \cos(A - B) + \cos C = 1 + \cos C \\
&\iff \cos(A - B) = 1 \quad (\text{đpcm}).
\end{aligned}$$

Có lẽ chúng ta không phải nói gì thêm về việc giải thích kết quả và cũng không băn khoăn gì nữa nếu như có ai lại hỏi ta về cách tìm tòi đường lối và lời giải bài toán.

Có nhiều bài toán khác mà việc tìm tòi lời giải của chúng cũng được áp dụng theo phương pháp đã chỉ ra ở trên. Những ví dụ trên nhằm phần nào minh họa các ý đó để giúp thêm cho các bạn học sinh trong quá trình rèn luyện năng lực tư duy và óc sáng tạo toán học.
