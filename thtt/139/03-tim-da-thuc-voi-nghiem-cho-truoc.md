---
layout: thtt_article
title: "Tìm đa thức với nghiệm cho trước"
slug: "03-tim-da-thuc-voi-nghiem-cho-truoc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Ngô Việt Trung"
issue: 139
month: "9–10"
year: 1984
magazine_pages: "5–7"
lang: vi
permalink: /thtt/139/03-tim-da-thuc-voi-nghiem-cho-truoc/
---

Hãy xét bài toán: *Tìm một đa thức với hệ số nguyên có bậc nhỏ nhất nhận một số $\alpha$ cho trước làm nghiệm.* Đây là một bài toán cổ điển có liên quan chặt chẽ đến việc phát triển một số khái niệm cơ sở của toán học. Ngày nay người ta biết rõ phải giải quyết bài toán này như thế nào. Tuy nhiên với trình độ phổ thông đó vẫn là một bài toán khó.

Có thể minh họa điều này qua trường hợp $\alpha = \sqrt{2} + \sqrt[3]{3}$. Đây là một đề bài của kỳ thi học sinh giỏi toán lớp 12 toàn quốc vừa qua. Hầu hết thí sinh đều tìm thấy:

$$P(X) = X^6 - 6X^4 - 6X^3 + 12X^2 - 36X + 1$$

là một đa thức với hệ số nguyên nhận $\sqrt{2} + \sqrt[3]{3}$ làm nghiệm nhưng không ai chứng minh được đó là đa thức có bậc nhỏ nhất thỏa mãn điều kiện trên.

Việc tìm ra $P(X)$ hoàn toàn đơn giản và dựa vào nhận xét sau: Tích của một đa thức có nghiệm là $\alpha$ với một đa thức bất kỳ vẫn là một đa thức có nghiệm là $\alpha$. Đa thức có bậc nhỏ nhất (với hệ số thực) nhận $\sqrt{2} + \sqrt[3]{3}$ làm nghiệm là $X - \sqrt{2} - \sqrt[3]{3}$. Để loại căn bậc ba ta nhân nó với $(X - \sqrt{2})^2 + (X - \sqrt{2})\sqrt[3]{3} + \sqrt[3]{9}$ và nhận được đa thức

$$(X - \sqrt{2})^3 - 3 = X^3 - 3\sqrt{2}\,X^2 + 6X - 2\sqrt{2} - 3.$$

Để loại căn bậc hai ta lại nhân tiếp với $X^3 + 6X - 3 + \sqrt{2}\,(3X^2 + 2)$ và nhận được:

$$P(X) = (X^3 + 6X - 3)^2 - 2(3X^2 + 2)^2.$$

Sau khi tìm được $P(X)$ nhiều thí sinh nhận xét là: vì $2$ và $3$ nguyên tố cùng nhau nên $6 = 2 \cdot 3$ phải là bậc nhỏ nhất của các đa thức với hệ số nguyên nhận $\sqrt{2} + \sqrt[3]{3}$ làm nghiệm. Do đó $P(X)$ là đa thức cần tìm. Kết luận liều nhưng rất gần sự thật. Tại sao không tiếp tục một cách bình thường bằng việc giả sử có một đa thức $Q(X) = a_0 + a_1 X + \dots + a_5 X^5$ với hệ số nguyên nhận $\sqrt{2} + \sqrt[3]{3}$ làm nghiệm rồi chứng minh $a_0 = \dots = a_5 = 0$?

Điều kiện duy nhất ràng buộc các số nguyên $a_0, \dots, a_5$ với nhau là $Q(\sqrt{2} + \sqrt[3]{3}) = 0$. Vấn đề là phải loại được các căn bậc hai và ba. Để làm việc này ta hãy khai triển các lũy thừa của $\sqrt{2} + \sqrt[3]{3}$ trong $Q(\sqrt{2} + \sqrt[3]{3})$ rồi viết lại phương trình $Q(\sqrt{2} + \sqrt[3]{3}) = 0$ dưới dạng

$$b_0 + b_1\sqrt{2} + b_2\sqrt[3]{3} + b_3\sqrt[3]{9} + b_4\sqrt{2}\sqrt[3]{3} + b_5\sqrt{2}\sqrt[3]{9} = 0.$$

Bạn đọc có thể dễ dàng thử lại để thấy:

$$\begin{aligned}
b_0 &= a_0 + 2a_2 + 3a_3 + 4a_4 + 60a_5, \\
b_1 &= a_1 + 2a_3 + 12a_4 + 4a_5, \\
b_2 &= a_1 + 6a_3 + 3a_4 + 20a_5, \\
b_3 &= 3a_2 + 12a_4 + 3a_5, \\
b_4 &= 2a_2 + 8a_4 + 15a_5, \\
b_5 &= 3a_3 + 20a_5.
\end{aligned}$$

*(Chú thích biên tập: Trong bản in gốc ở mục $b_0$ có lỗi sắp chữ in là $50a_5$ thay vì $60a_5 = \binom{5}{2}(\sqrt{2})^2(\sqrt[3]{3})^3$; phép biến đổi tiếp theo và hệ nghiệm $a_0 = \dots = a_5 = 0$ không thay đổi.)*

Loại căn bậc hai ta nhận được phương trình

$$(b_0 + b_2\sqrt[3]{3} + b_3\sqrt[3]{9})^2 - 2(b_1 + b_4\sqrt[3]{3} + b_5\sqrt[3]{9})^2 = 0$$

tức là:

$$(b_0^2 + 6b_2 b_3 - 2b_1^2 - 12b_4 b_5) + (2b_0 b_2 + 3b_3^2 - 4b_1 b_4 - 6b_5^2)\sqrt[3]{3} + (2b_0 b_3 + b_2^2 - 4b_1 b_5 - 2b_4^2)\sqrt[3]{9} = 0.$$

Tinh ý sẽ thấy phương trình trên cho ta một đa thức bậc hai $AX^2 + BX + C$ với hệ số nguyên nhận $\sqrt[3]{3}$ làm nghiệm. Điều này dẫn đến liên tưởng $3$ là bậc nhỏ nhất của các đa thức nhận $\sqrt[3]{3}$ làm nghiệm và do đó $A, B, C$ phải bằng không. Chứng minh điều này không khó. Từ giả thiết $A\sqrt[3]{9} + B\sqrt[3]{3} + C = 0$ ta có:

$$(A\sqrt[3]{9} + B\sqrt[3]{3} + C)(A\sqrt[3]{3} - B) = 3A^2 - BC - (B^2 - AC)\sqrt[3]{3} = 0.$$

Khử căn bậc ba sẽ nhận được

$$(3A^2 - BC)^3 - 3(B^2 - AC)^3 = 0.$$

Đặt $m = 3A^2 - BC$ và $n = B^2 - AC$. Ta có thể thấy ngay là $m, n$ phải chia hết cho $3$, nghĩa là $m = 3m_1$, $n = 3n_1$ với $m_1, n_1$ là những số nguyên. Ta lại có $m_1^3 - 3n_1^3 = 0$, từ đây lại suy ra $m_1, n_1$ phải chia hết cho $3$, v.v... Như vậy $m, n$ sẽ chia hết cho mọi lũy thừa của $3$. Điều này chỉ xảy ra khi $m = n = 0$. Từ điều kiện $3A^2 - BC = 0$, $B^2 - AC = 0$ ta lại có $3A^3 - B^3 = 0$ và do đó $A, B$ phải bằng không như ở trên. Quay lại với giả thiết $A\sqrt[3]{9} + B\sqrt[3]{3} + C = 0$ ta có thể kết luận là $A = B = C = 0$.

Với chứng minh trên thì

$$\begin{aligned}
b_0^2 + 6b_2 b_3 - 2b_1^2 - 12b_4 b_5 &= 0, \\
2b_0 b_2 + 3b_3^2 - 4b_1 b_4 - 6b_5^2 &= 0, \\
2b_0 b_3 + b_2^2 - 4b_1 b_5 - 2b_4^2 &= 0.
\end{aligned}$$

Các phương trình này cho thấy $b_0, \dots, b_5$ phải là các số chẵn. Đặt $b_0 = 2b_0', \dots, b_5 = 2b_5'$ rồi thay vào hệ phương trình trên và giản ước số chung $4$ đi ta lại được một hệ phương trình tương tự với ẩn là $b_0', \dots, b_5'$. Từ đây lại suy ra $b_0', \dots, b_5'$ phải là các số chẵn, v.v... Tóm lại $b_0, \dots, b_5$ chia hết cho mọi lũy thừa của $2$. Điều này chỉ xảy ra khi $b_0 = \dots = b_5 = 0$.

Như vậy là từ điều kiện $Q(\sqrt{2} + \sqrt[3]{3}) = 0$ ta đã suy ra được $6$ phương trình sau:

$$\begin{aligned}
a_0 + 2a_2 + 3a_3 + 4a_4 + 60a_5 &= 0, \\
a_1 + 2a_3 + 12a_4 + 4a_5 &= 0, \\
a_1 + 6a_3 + 3a_4 + 20a_5 &= 0, \\
3a_2 + 12a_4 + 3a_5 &= 0, \\
2a_2 + 8a_4 + 15a_5 &= 0, \\
3a_3 + 20a_5 &= 0.
\end{aligned}$$

Bạn đọc có thể dễ dàng giải hệ phương trình này và nhận được kết quả $a_0 = \dots = a_5 = 0$. Bây giờ ta có thể kết luận $6$ là bậc nhỏ nhất của các đa thức với hệ số nguyên nhận $\sqrt{2} + \sqrt[3]{3}$ làm nghiệm.

Trong trường hợp tổng quát không phải với số $\alpha$ nào ta cũng tìm được một đa thức với hệ số nguyên nhận $\alpha$ làm nghiệm. Ví dụ như các số $\pi, e$ không thể là nghiệm của bất kỳ một đa thức với hệ số nguyên nào, vì vậy người ta gọi chúng là các *số siêu việt*. Ngược lại người ta gọi $\alpha$ là một *số đại số* nếu có một đa thức với hệ số nguyên nhận $\alpha$ làm nghiệm. Số ảo $i$ cũng là một số đại số vì nó là nghiệm của phương trình $X^2 + 1 = 0$.

Các số đại số thường có thể biểu diễn qua các căn bậc tự nhiên của các số nguyên với các phép tính thông thường. Không phải việc xác định các đa thức với hệ số nguyên bậc nhỏ nhất nhận chúng làm nghiệm lúc nào cũng dễ dàng như trường hợp $\alpha = \sqrt{2} + \sqrt[3]{3}$. Sau đây là một cách xác định các đa thức này dựa theo các kết quả của toán học cao cấp.

Giả sử $P(X)$ là một đa thức với hệ số nguyên bậc nhỏ nhất nhận một số $\alpha$ làm nghiệm. Nếu bậc của $P(X)$ là $n$ thì người ta có thể tìm thấy $n$ số $\alpha_1, \dots, \alpha_n$ khác nhau sao cho:

$$P(X) = a(X - \alpha_1)\cdots(X - \alpha_n),$$

ở đây $a$ là hệ số của $X^n$ trong $P(X)$. Tất nhiên $\alpha$ nằm trong các số $\alpha_1, \dots, \alpha_n$ và $\alpha_1, \dots, \alpha_n$ có thể là các số phức. Bạn đọc chưa quen với số phức có thể hiểu chúng là các số có dạng $a + ib$ với $a, b$ là những số thực mà phép nhân hai số phức thực hiện được nhờ tính chất $i^2 = -1$. Các số $\alpha_1, \dots, \alpha_n$ được gọi là các *số liên hợp* của $\alpha$. Việc tìm $P(X)$ có thể quy về việc tìm các số liên hợp của $\alpha$.

Nếu $\alpha$ là một căn bậc $m$ của một số nguyên $a$ không có dạng $a = b^t c$ với $t$ là một ước số của $m$ thì các số liên hợp của $\alpha$ là:

$$\left(\cos\frac{2k\pi}{m} + i\sin\frac{2k\pi}{m}\right)\sqrt[m]{a}, \qquad k = 1, \dots, m,$$

và ta có $P(X) = X^m - a$ là một đa thức cần tìm.

Nếu $\alpha$ có thể biểu diễn dưới dạng $F(\beta, \gamma, \dots)$ với $F$ là một đa thức nhiều biến với hệ số nguyên và $\beta, \gamma, \dots$ là các số có dạng $\sqrt[m]{a}$ như trên sao cho nếu $\beta = \sqrt[m]{b}$ và $\gamma = \sqrt[m]{c}$ thì $b$ và $c$ phải nguyên tố cùng nhau, thì các số liên hợp của $\alpha$ sẽ có dạng $F(\beta', \gamma', \dots)$ với $\beta', \gamma', \dots$ là một cặp các số liên hợp tương ứng của $\beta, \gamma, \dots$. Giả sử $\alpha_1, \dots, \alpha_n$ là các số khác nhau có dạng $F(\beta', \gamma', \dots)$. Đa thức $(X - \alpha_1)\cdots(X - \alpha_n)$ sẽ có hệ số là các số hữu tỷ. Quy đồng và loại bỏ mẫu số ở các hệ số của đa thức này ta sẽ có đa thức $P(X)$ cần tìm.

Ví dụ như trường hợp $\alpha = \sqrt{2} + \sqrt[3]{3}$, các số liên hợp của $\sqrt{2}$ là $\pm\sqrt{2}$ và của $\sqrt[3]{3}$ là $\sqrt[3]{3}$, $\left(-\frac{1}{2} \pm i\frac{\sqrt{3}}{2}\right)\sqrt[3]{3}$. Bạn đọc có thể thử lại để thấy:

$$\begin{aligned}
&(X - \sqrt{2} - \sqrt[3]{3})(X + \sqrt{2} - \sqrt[3]{3}) \\
&\times \left(X - \sqrt{2} + \frac{\sqrt[3]{3}}{2} + i\frac{\sqrt{3}\sqrt[3]{3}}{2}\right)\left(X - \sqrt{2} + \frac{\sqrt[3]{3}}{2} - i\frac{\sqrt{3}\sqrt[3]{3}}{2}\right) \\
&\times \left(X + \sqrt{2} + \frac{\sqrt[3]{3}}{2} + i\frac{\sqrt{3}\sqrt[3]{3}}{2}\right)\left(X + \sqrt{2} + \frac{\sqrt[3]{3}}{2} - i\frac{\sqrt{3}\sqrt[3]{3}}{2}\right) \\
&= X^6 - 6X^4 - 6X^3 + 12X^2 - 36X + 1.
\end{aligned}$$

Cần phải nhấn mạnh rằng phương pháp trên chỉ giúp ta xác định $P(X)$ trước và ta vẫn phải chứng minh bằng các kiến thức sơ cấp rằng đa thức $P(X)$ tìm được theo cách này chính là đa thức với hệ số nguyên bậc nhỏ nhất nhận $\alpha$ làm nghiệm.

Bạn đọc nào quan tâm đến các kiến thức toán học cao cấp dẫn đến phương pháp trên có thể tìm đọc quyển «Đại số» của Serge Lang (Phần II, chương VII và VIII) do Nhà xuất bản Đại học và Trung học chuyên nghiệp xuất bản năm 1974.
