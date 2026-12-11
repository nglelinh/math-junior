---
layout: thtt_article
title: "Suy nghĩ về quá trình tìm tòi lời giải của một bài toán"
slug: "01-suy-nghi-ve-qua-trinh-tim-toi-loi-giai-cua-mot-bai-toan"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Thái Hòe"
issue: 107
month: "3–4"
year: 1979
magazine_pages: "1–2"
lang: vi
permalink: /thtt/107/01-suy-nghi-ve-qua-trinh-tim-toi-loi-giai-cua-mot-bai-toan/
---

Ta xét bài toán sau đây:

*Hãy tìm giá trị lớn nhất và giá trị bé nhất của biểu thức $x^2 + y^2$ với điều kiện:*

$$(x^2 - y^2 + 1)^2 + 4x^2 y^2 - x^2 - y^2 = 0. \tag{1}$$

**Lời giải:**

Điều kiện (1) biến đổi được về dạng

$$(x^2 + y^2)^2 - 3(x^2 + y^2) + 1 + 4x^2 = 0 \tag{2}$$

hay:

$$(x^2 + y^2)^2 - 3(x^2 + y^2) + 1 = -4x^2. \tag{3}$$

Ta đặt:

$$u = x^2 + y^2.$$

Khi đó, từ (3) ta có:

$$u^2 - 3u + 1 \le 0. \tag{4}$$

Từ (4) ta suy ra:

$$\frac{3 - \sqrt{5}}{2} \le u \le \frac{3 + \sqrt{5}}{2}$$

và ta kết luận:

- Giá trị lớn nhất của biểu thức $x^2 + y^2$ là $\dfrac{3 + \sqrt{5}}{2}$.
- Giá trị bé nhất của biểu thức $x^2 + y^2$ là $\dfrac{3 - \sqrt{5}}{2}$.

Có lẽ chúng ta phải thừa nhận rằng, lời giải này hay vì nó đơn giản, chỉ sử dụng «công cụ thô sơ» (chỉ dùng đến kiến thức tam thức bậc hai mà thôi).

Xét về thể loại bài toán thì đây chính là bài toán cực trị có điều kiện của hàm hai biến số $u = x^2 + y^2$.

Với loại bài toán này, các phương pháp thông thường được sử dụng là:

1. Từ điều kiện liên hệ (1), rút biến này theo biến kia và khi đó bài toán cực trị có điều kiện của hàm hai biến chuyển thành bài toán cực trị tự do của hàm một biến.
2. Sử dụng phương pháp hệ số bất định La-gơ-răng.

Nhưng chúng ta có thể thấy rằng, cả hai phương pháp đó đối với bài toán này đều khó lòng thực hiện. Cái hay chủ yếu của bài toán chính là ở chỗ có thể dùng công cụ sơ cấp đơn giản để giải.

Chắc chúng ta còn nhiều băn khoăn khi nghiên cứu lời giải này. Có lẽ nào lời giải lại có được hình như là kết quả ngẫu nhiên của quá trình mò mẫm. Lời giải có thể mô tả bằng lược đồ đơn giản sau:

$$\begin{aligned}
(1) &\Leftrightarrow (2) \Leftrightarrow (3) \\
(3) &\Rightarrow (4).
\end{aligned}$$

Và từ (4) ta có ngay kết quả của bài toán. Ta đặt câu hỏi: bằng quá trình tìm tòi như thế nào mà tác giả lại đề xuất lời giải như vậy?

Chúng tôi xin phép được nêu lên dưới đây một vài phương pháp tìm tòi để dẫn tới lời giải bài toán đó.

Ta hãy trở lại với vấn đề đặt ra. Tìm giá trị lớn nhất và bé nhất của $u = x^2 + y^2$ với điều kiện (1).

Theo định nghĩa về giá trị lớn nhất và bé nhất của một hàm số thì bài toán sẽ được giải nếu ta tìm được hai số $a$ và $b$ sao cho:

$$a \le u \le b \tag{I}$$

với mọi $x, y$ thỏa mãn (1).

Bây giờ, trong bất đẳng thức (I) ta quan niệm $a, b$ là hai nghiệm của một tam thức bậc hai nào đó. Rõ ràng tam thức đó có dạng:

$$f(u) = u^2 - (a + b)u + ab. \tag{II}$$

Khi đó, để có (I) thì:

$$f(u) \le 0. \tag{III}$$

Dựa vào đường lối đó, ta có thể chỉ ra các bước giải bài toán đã cho:

- Hãy từ điều kiện (1) biến đổi và tạo thành một tam thức bậc hai $f(u)$ với $u = x^2 + y^2$ và thỏa mãn điều kiện $f(u) \le 0$.
- Từ đó ta suy ra các đại lượng $a$ và $b$ phải tìm.

Thực hiện theo đường lối này, ta có thể thấy:

Với mục đích tạo ra một tam thức bậc hai $f(u)$ có dạng (II) cho nên lời giải mới bắt đầu từ việc biến đổi và nhóm các số hạng của (1) để đưa về dạng (2).

Với mục đích đạt được (III), ta mới chuyển số hạng $4x^2$ từ vế trái sang vế phải để có (3). Từ đó suy ra (4).

Chúng ta cũng có thể bằng một quá trình tìm tòi khác để dẫn tới lời giải bài toán trên.

Coi $x, y$ là hai tọa độ của điểm $M$ trong mặt phẳng tọa độ: $M(x, y)$. Dưới dạng tọa độ cực thì

$$\begin{cases} x = R \cos\varphi \\ y = R \sin\varphi \end{cases} \Rightarrow x^2 + y^2 = R^2.$$

Điều kiện (1) đưa về dạng:

$$R^4 - (1 - 2\cos 2\varphi)R^2 + 1 = 0 \tag{1*}$$

và bài toán đã cho được phát biểu lại là:

*Hãy tìm giá trị lớn nhất và giá trị bé nhất của đại lượng $R^2$ ($R$ là bán kính cực của điểm $M$) với điều kiện (1\*) đối với các tọa độ $R$ và $\varphi$.*

Đưa bài toán về dạng này, lời giải chỉ còn bao gồm các bước sau:

- Tìm $R^2$ từ (1\*).
- Từ biểu thức $R^2$ suy ra kết quả của bài toán.

Từ (1\*) ta có:

$$R^2 = \frac{1 - 2\cos 2\varphi \pm \sqrt{(1 - 2\cos 2\varphi)^2 - 4}}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/107/figures/fig-01-h1.svg' | relative_url }}" alt="Biểu diễn điểm M(x, y) trong hệ tọa độ cực với bán kính R và góc cực φ">
  <figcaption>Biểu diễn điểm $M(x, y)$ trong tọa độ cực</figcaption>
</figure>

Suy ra giá trị lớn nhất của $R^2$ đạt được khi $\varphi = \pi/2$ và trước căn lấy dấu cộng. Giá trị bé nhất của $R^2$ đạt được khi $\varphi = \pi/2$ và trước căn lấy dấu trừ.

Ta có:

$$\frac{3 - \sqrt{5}}{2} \le R^2 = x^2 + y^2 \le \frac{3 + \sqrt{5}}{2}.$$

Để kết thúc bài báo này, chúng ta có thể rút ra một bài học: Bất cứ một bài toán nào, từ việc sáng tạo bài toán cũng như đề ra lời giải của bài toán đó, phải được hình thành và tạo nên trên cơ sở của một nền tảng lý thuyết và của những phương pháp suy luận. Nhiệm vụ học tập của chúng ta khi giải các bài toán có lẽ không chỉ ở chỗ tìm ra lời giải bài toán mà còn phải suy nghĩ, giải thích về quá trình tìm tòi lời giải bài toán đó và nhiều khi còn hơn thế nữa, tìm cho được quá trình hình thành bài toán đó.

Bài báo này mới đề ra yêu cầu thứ nhất, còn yêu cầu thứ hai tìm ra quá trình hình thành bài toán, xin nhường lại cho các bạn trẻ yêu toán.
