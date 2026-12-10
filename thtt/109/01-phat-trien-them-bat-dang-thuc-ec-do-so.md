---
layout: thtt_article
title: "Phát triển thêm bất đẳng thức Éc-đô-sơ"
slug: "01-phat-trien-them-bat-dang-thuc-ec-do-so"
section: "Nói chuyện với các bạn trẻ yêu toán"
category: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Công Quỳ"
issue: 109
month: 4
year: 1979
magazine_pages: "1–3"
pages: "Tr. 1–3"
lang: vi
permalink: /thtt/109/01-phat-trien-them-bat-dang-thuc-ec-do-so/
prev_url: /thtt/109/
next_url: /thtt/109/02-nhung-bai-tap-ve-mat-cau/
---

Bất đẳng thức Éc-đô-sơ đã được giới thiệu trong báo *Toán học và Tuổi trẻ* số 9–10 năm 1974. Có thể tóm tắt nội dung bài báo đó như sau. Năm 1935 nhà toán học Hung-ga-ri P. Éc-đô-sơ, trong khi nghiên cứu các tính chất của các hình phẳng đã đề xuất một bất đẳng thức (sau này mang tên ông) như sau:

$$R_a + R_b + R_c \ge 2(d_a + d_b + d_c) \tag{1}$$

trong đó $R_a, R_b, R_c$ là khoảng cách từ một điểm $M$ nằm trong mặt phẳng của một tam giác $ABC$ đến các đỉnh của tam giác; $d_a, d_b, d_c$ là khoảng cách từ điểm $M$ đến các cạnh của tam giác đó. Ít năm sau người ta đã chứng minh được bất đẳng thức này. (Trong bài báo có cho một chứng minh sơ cấp của bất đẳng thức). Về sau người ta còn chứng minh được những bất đẳng thức có liên quan đến bất đẳng thức (1); đó là

$$R_a R_b R_c \ge 8\, d_a d_b d_c, \tag{2}$$

$$\sqrt{R_a} + \sqrt{R_b} + \sqrt{R_c} \ge \sqrt{2}\,(\sqrt{d_a} + \sqrt{d_b} + \sqrt{d_c}), \tag{3}$$

$$\frac{1}{R_a} + \frac{1}{R_b} + \frac{1}{R_c} \le \frac{1}{2}\left(\frac{1}{d_a} + \frac{1}{d_b} + \frac{1}{d_c}\right). \tag{4}$$

Các đẳng thức ở (1), (2), (3) và (4) xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều và $M$ là tâm của tam giác đó.

Để thấy mối quan hệ giữa các bất đẳng thức trên, ta cần biết thế nào là giá trị trung bình của các số dương. Người ta gọi giá trị trung bình bậc $k$ ($k$ là một số thực) của các số dương $x_1, x_2, \dots, x_n$ là số

$$M_k(x_1, x_2, \dots, x_n) = \sqrt[k]{\frac{x_1^k + x_2^k + \dots + x_n^k}{n}}.$$

Với định nghĩa đó ta thấy ngay bất đẳng thức (1) có thể viết dưới dạng

$$M_1(R_a, R_b, R_c) \ge 2\,M_1(d_a, d_b, d_c). \tag{1}$$

Còn các bất đẳng thức (2), (3), (4) cũng dễ dàng đưa được về dạng

$$M_k(R_a, R_b, R_c) \ge 2\,M_k(d_a, d_b, d_c) \tag{5}$$

trong đó $k$ lần lượt nhận các giá trị $0, 1/2$ và $-1$.

Như vậy, một giả thiết được đặt ra là: bất đẳng thức (5) có đúng với mọi số thực $k$ hay không?

Trải qua những sự tìm tòi nghiên cứu, nhà toán học Áo Flôrian năm 1958 đã chứng minh rằng bất đẳng thức (5) đúng và chỉ đúng với những giá trị của $k \in [-1, 1]$, và đồng thời cũng chứng minh được rằng với những số thực $k$ không thuộc $[-1, 1]$ thì ta luôn luôn có bất đẳng thức:

$$M_k(R_a, R_b, R_c) > \sqrt[|k|]{2}\, M_k(d_a, d_b, d_c). \tag{6}$$

Tiếp sau đó bất đẳng thức (1) đã được mở rộng vào đa giác lồi và trong không gian, mà ở đó ta đã tìm được những kết quả thú vị.

Nối tiếp những suy nghĩ trên, sau đây sẽ nêu lên một phương hướng phát triển khác của những bất đẳng thức đã tìm được.

Giả sử đã cho tam giác $ABC$ và một điểm $M$ nằm trong mặt phẳng của tam giác đó (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/109/figures/fig-01-h1.svg' | relative_url }}" alt="Tam giác ABC, điểm M và ảnh A'B'C' qua phép nghịch đảo cực M">
  <figcaption>Hình vẽ: Phép nghịch đảo cực $M$ phương tích $1$ biến tam giác $ABC$ thành $A'B'C'$.</figcaption>
</figure>

Thực hiện phép nghịch đảo cực $M$ phương tích $1$, ta thu được tam giác $A'B'C'$, trong đó $A', B', C'$ theo thứ tự là ảnh của $A, B$ và $C$ trong phép nghịch đảo. Từ $MB \cdot MB' = MC \cdot MC'$ ta suy ra $MB/MC' = MC/MB'$. Tỷ lệ thức này chứng tỏ rằng hai tam giác $MBC$ và $MC'B'$ (có chung góc ở đỉnh $M$) là đồng dạng với nhau. Tỷ số của phép đồng dạng biến tam giác thứ nhất thành tam giác thứ hai là:

$$\frac{MB'}{MC} = \frac{MB \cdot MB'}{MB \cdot MC} = \frac{1}{MB \cdot MC} = \frac{1}{R_b R_c}.$$

Nếu đặt $MA' = R'_a$, $MB' = R'_b$, $MC' = R'_c$ và gọi $d'_a, d'_b, d'_c$ theo thứ tự là khoảng cách từ điểm $M$ đến các cạnh của tam giác $A'B'C'$ thì tỷ số đồng dạng nói trên sẽ là $d'_a / d_a$, tức là ta có

$$\frac{d'_a}{d_a} = \frac{1}{R_b R_c}$$

từ đó $d'_a = d_a / (R_b R_c)$, hay:

$$\left.\begin{aligned}
d'_a &= \frac{d_a R_a}{R_a R_b R_c} \\
\text{Tương tự}\quad d'_b &= \frac{d_b R_b}{R_a R_b R_c} \\
d'_c &= \frac{d_c R_c}{R_a R_b R_c}
\end{aligned}\right\} \tag{7}$$

Mặt khác ta có $MA \cdot MA' = 1$ hay $R_a R'_a = 1$, từ đó có $R'_a = 1/R_a$, hay:

$$\left.\begin{aligned}
R'_a &= \frac{R_b R_c}{R_a R_b R_c} \\
\text{Tương tự}\quad R'_b &= \frac{R_c R_a}{R_a R_b R_c} \\
R'_c &= \frac{R_a R_b}{R_a R_b R_c}
\end{aligned}\right\} \tag{8}$$

Bây giờ giả sử trong tam giác $ABC$ ta đã tìm ra được một quan hệ nào đó biểu thị bằng một bất đẳng thức giữa $R_a, R_b, R_c, d_a, d_b, d_c$, giả sử là $\alpha \ge \beta$ (9). Vì $ABC$ là một tam giác bất kỳ nên bất đẳng thức đã tìm ra cũng đúng cho tam giác $A'B'C'$. Bằng cách thay các giá trị của $d'_a, d'_b, d'_c$ và $R'_a, R'_b, R'_c$ ở (7) và (8) vào bất đẳng thức (9) ta sẽ thu được một bất đẳng thức mới. Để đơn giản các phép tính ta nhận xét rằng hai vế $\alpha$ và $\beta$ của bất đẳng thức (9) bao giờ cũng đẳng cấp và cùng bậc đối với các độ dài $R_a, R_b, R_c, d_a, d_b, d_c$. Do đó ta có thể giản ước mẫu số chung $R_a R_b R_c$ ở các công thức (7) và (8). Kết quả là ta đi đến nguyên tắc sau đây:

> Giả sử trong một tam giác ta có một quan hệ nào đó biểu thị bằng một bất đẳng thức (hay đẳng thức) giữa các độ dài $R_a, R_b, R_c, d_a, d_b, d_c$. Nếu thực hiện trên bất đẳng thức (hay đẳng thức) đó phép biến đổi $f$:
>
> $$R_a \to R_b R_c, \quad R_b \to R_c R_a, \quad R_c \to R_a R_b,$$
> $$d_a \to d_a R_a, \quad d_b \to d_b R_b, \quad d_c \to d_c R_c,$$
>
> thì ta sẽ thu được một bất đẳng thức (hay đẳng thức) biểu thị một quan hệ mới cũng đúng trong tam giác.

Để minh họa nguyên tắc trên ta hãy thực hiện phép biến đổi $f$ trên bất đẳng thức (1). Tức khắc ta thu được bất đẳng thức

$$R_b R_c + R_c R_a + R_a R_b \ge 2(d_a R_a + d_b R_b + d_c R_c). \tag{10}$$

Tương tự, thực hiện phép biến đổi $f$ trên các bất đẳng thức (3) và (4) ta lần lượt thu được:

$$\sqrt{R_b R_c} + \sqrt{R_c R_a} + \sqrt{R_a R_b} \ge \sqrt{2}\left(\sqrt{d_a R_a} + \sqrt{d_b R_b} + \sqrt{d_c R_c}\right), \tag{11}$$

$$2\left(\frac{1}{R_b R_c} + \frac{1}{R_c R_a} + \frac{1}{R_a R_b}\right) \le \frac{1}{d_a R_a} + \frac{1}{d_b R_b} + \frac{1}{d_c R_c}. \tag{12}$$

Các bất đẳng thức (10), (11) và (12) chỉ là những trường hợp đặc biệt của một bất đẳng thức tổng quát sau đây thu được từ bất đẳng thức (5) của Florian bằng cách thực hiện trên đó phép biến đổi $f$:

$$M_k(R_b R_c,\, R_c R_a,\, R_a R_b) \ge 2\,M_k(d_a R_a,\, d_b R_b,\, d_c R_c), \quad -1 \le k \le 1. \tag{13}$$

Đối với những số thực $k > 1$ hoặc $k < -1$, thực hiện phép biến đổi $f$ trên bất đẳng thức (6) của Florian ta có:

$$M_k(R_b R_c,\, R_c R_a,\, R_a R_b) > \sqrt[|k|]{2}\, M_k(d_a R_a,\, d_b R_b,\, d_c R_c). \tag{14}$$

Chẳng hạn với $k = 2$ và $k = -2$ ta lần lượt có:

$$R_b^2 R_c^2 + R_c^2 R_a^2 + R_a^2 R_b^2 > 2\left(d_a^2 R_a^2 + d_b^2 R_b^2 + d_c^2 R_c^2\right), \tag{15}$$

$$2\left(\frac{1}{R_b^2 R_c^2} + \frac{1}{R_c^2 R_a^2} + \frac{1}{R_a^2 R_b^2}\right) < \frac{1}{d_a^2 R_a^2} + \frac{1}{d_b^2 R_b^2} + \frac{1}{d_c^2 R_c^2}. \tag{16}$$

Bất đẳng thức (14) cũng như các trường hợp đặc biệt của nó là các bất đẳng thức (15), (16) không thể «tăng cường» hơn được nữa; nói cách khác, đối với bất đẳng thức (14), tỷ số

$$\frac{M_k(R_b R_c,\, R_c R_a,\, R_a R_b)}{M_k(d_a R_a,\, d_b R_b,\, d_c R_c)}$$

có thể tiến dần tới $\sqrt[|k|]{2}$ bao nhiêu cũng được, nhưng không bao giờ bằng được giá trị đó.

Các bạn thân mến! Trên đây chúng ta đã nêu lên một phương hướng phát triển thêm bất đẳng thức Éc-đô-sơ. Mong rằng chúng ta tiếp sức nhau suy nghĩ, nêu lên được những phương hướng khác của việc nghiên cứu và thu được những kết quả phong phú hơn nữa. Hoặc có thể tìm thêm những quan hệ trong tam giác và thực hiện nguyên tắc đã nêu trên để phát hiện thêm những quan hệ mới. Chẳng hạn có thể nêu lên bất đẳng thức sau đây:

$$d_a R_a + d_b R_b + d_c R_c \ge 2(d_b d_c + d_c d_a + d_a d_b).$$

Các bạn hãy chứng minh bất đẳng thức trên sau đó áp dụng nguyên tắc đã nêu để tìm ra một bất đẳng thức mới.

Một câu hỏi được đặt ra: Nếu ta thực hiện phép biến đổi $f$ trên một bất đẳng thức nào đó liên tiếp hai hoặc nhiều lần thì liệu chúng ta có thu được kết quả gì mới nữa không? Câu trả lời là: không. Thực hiện phép biến đổi $f$ liên tiếp hai lần thì ta sẽ trở về bất đẳng thức ban đầu. Nguyên nhân của điều đó được tìm thấy ở tính chất đối hợp của phép nghịch đảo; nói rõ hơn là: nếu ta thực hiện liên tiếp hai lần một phép nghịch đảo nào đó trên một hình thì ta lại trở về hình đó.

Cuối cùng xin nêu một gợi ý khác. Cũng thực hiện phép nghịch đảo cực $M$, phương tích $1$. Giả sử qua phép nghịch đảo đó các hình chiếu $A_1, B_1, C_1$ của điểm $M$ trên các cạnh $BC, CA, AB$ theo thứ tự biến thành các điểm $A'_1, B'_1, C'_1$. Bây giờ lại xét tam giác $A'_1 B'_1 C'_1$ cùng với điểm $M$. Ta hãy tìm quan hệ giữa các khoảng cách từ $M$ đến các đỉnh và các cạnh trong hai tam giác $ABC$ và $A'_1 B'_1 C'_1$. Ta đi đến một phép biến đổi mới và cho «tác động» vào các bất đẳng thức đã biết. Việc thực hiện cụ thể xin dành cho bạn đọc.
