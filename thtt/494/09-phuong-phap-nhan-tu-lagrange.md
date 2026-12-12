---
layout: thtt_article
title: "Phương pháp nhân tử Lagrange"
slug: 09-phuong-phap-nhan-tu-lagrange
section: "Phương pháp giải toán"
author: "M. Gorelov (CHLB Nga) – Hoàng Ngự Huấn (GV Đại học Mỏ Địa Chất, Hà Nội) biên dịch từ KBAHT, số 5–6, 2015"
issue: 494
month: "08"
year: 2018
magazine_pages: "30–39"
pages: [34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
lang: vi
permalink: /thtt/494/09-phuong-phap-nhan-tu-lagrange/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Ý tưởng lần đầu tiên được *Lagrange* sử dụng trong *"cơ học giải tích"* (năm 1788) thì vào thời điểm hiện tại là một trong những ý tưởng trọng tâm của lĩnh vực lý thuyết lớn bao trùm các ngành quy hoạch toán học, lý thuyết các quá trình tối ưu, toán kinh tế, một vài lĩnh vực của hình học, giải tích và vật lý. Lý thuyết này rất là khó, nhưng bản thân ý tưởng ban đầu của *Lagrange* lại hoàn toàn sơ cấp và rất hữu ích khi giải nhiều bài toán Olympic. Đây chính là nội dung của bài báo này.

## Ý TƯỞNG CƠ BẢN

Chúng ta sẽ bắt đầu từ ví dụ.

**Bài toán 1** *(M1067)*. *Chứng minh rằng, với các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 = 1$, ta có bất đẳng thức sau:*

$$\frac{a}{1 - a^2} + \frac{b}{1 - b^2} + \frac{c}{1 - c^2} \ge \frac{3\sqrt{3}}{2}.$$

**Lời giải.** Dễ thấy:

$$\frac{a}{1 - a^2} - \frac{3\sqrt{3}}{2}\left(a^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2} = \frac{\sqrt{3}}{18}\frac{(3a + 2\sqrt{3})(3a - \sqrt{3})^2}{1 - a^2} \ge 0$$

với $0 \le a \le 1$. Cộng BĐT này với hai BĐT tương tự:

$$\frac{b}{1 - b^2} - \frac{3\sqrt{3}}{2}\left(b^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2} \ge 0 \quad \text{và} \quad \frac{c}{1 - c^2} - \frac{3\sqrt{3}}{2}\left(c^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2} \ge 0.$$

Khi đó ta thu được BĐT

$$\frac{a}{1 - a^2} + \frac{b}{1 - b^2} + \frac{c}{1 - c^2} - \frac{3\sqrt{3}}{2}(a^2 + b^2 + c^2 - 1) - \frac{3\sqrt{3}}{2} \ge 0$$

đúng với mọi $a, b, c$ thuộc $[0; 1)$. Do $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 = 1$, nên ta thu được bất đẳng thức cần chứng minh.

Bài toán được giải. Độc giả có thể thấy lời giải nêu trên không khó hơn lời giải của tác giả. Ngoài ra nó hoàn toàn sơ cấp. Cụm từ *"dễ thấy"* được sử dụng phía trên cũng như ở mọi nơi trong các tài liệu toán học có nghĩa là *"tự kiểm tra"*. Kiểm tra đẳng thức tương ứng trên thực tế là không khó: chỉ cần nhân nó với nhân tử chung và phá ngoặc. Thực sự thì chỉ còn một điều kiện không hiểu là từ đâu ra biểu thức lạ lùng như sau

$$\frac{a}{1 - a^2} - \frac{3\sqrt{3}}{2}\left(a^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2}?$$

Thông thường những thủ thuật kiểu như thế này người ta cho là không cần thiết phải giải thích cho học sinh. Còn bây giờ chúng tôi sẽ trình bày phương pháp cho phép tìm những lời giải tương tự.

Xin được bắt đầu với bài toán vừa giải xong. Nó sẽ được giải nếu chúng ta tìm được giá trị cực tiểu của hàm số

$$f(a, b, c) = \frac{a}{1 - a^2} + \frac{b}{1 - b^2} + \frac{c}{1 - c^2} - \frac{3\sqrt{3}}{2}$$

với điều kiện $a, b, c$ không âm và thỏa mãn đẳng thức $g(a, b, c) = a^2 + b^2 + c^2 - 1 = 0$. Để tránh nhầm lẫn, chúng ta sẽ gọi giá trị cực tiểu của hàm số $f$ trên tập những giá trị $a, b, c$ không âm là cực tiểu, còn giá trị cực tiểu của $f$ với điều kiện bổ sung $g = 0$ là cực tiểu có điều kiện. Nếu không có điều kiện $g = 0$ thì giá trị cực tiểu của $f$ có thể được tìm thấy bằng các phương pháp quen thuộc. Và như vậy đẳng thức $g = 0$ chính là một trở ngại. Phương pháp sau cho phép vượt qua nó.

Lấy một giá trị $\lambda$ nào đó và xét hàm số $L(a, b, c; \lambda) = f(a, b, c) + \lambda g(a, b, c)$. Cụ thể là lấy giá trị $\lambda$ nào thì cần phải xác định. Chú ý là với mọi giá trị $a, b, c$ thỏa mãn điều kiện $g(a, b, c) = 0$, giá trị của hàm số $L(a, b, c; \lambda)$ trùng với giá trị của hàm số $f(a, b, c)$. Chúng ta thử tìm giá trị cực tiểu của hàm số $L(a, b, c; \lambda)$ thay vì tìm cực tiểu có điều kiện của hàm số $f(a, b, c)$. Nếu ta có thể chọn được tham số $\lambda$ sao cho tại điểm cực tiểu $(a_0, b_0, c_0)$ của hàm số $L(a, b, c; \lambda)$ đẳng thức $g(a_0, b_0, c_0) = 0$ đúng, khi đó đương nhiên chúng ta tìm được giá trị cực tiểu có điều kiện của $f$.

Trên thực tế, trong lời giải nêu trên của bài toán 1, giá trị $\lambda = -\dfrac{3\sqrt{3}}{2}$ được sử dụng mà không giải thích tại sao nó được tìm ra. Chúng ta sẽ giải thích làm thế nào được tìm giá trị $\lambda$ này. Đối với các hàm $f$ và $g$ đang xét, thì hàm $L$ có thể viết dưới dạng tổng của ba số hạng.

$$\begin{aligned}
L(a, b, c; \lambda) &= \left[\frac{a}{1 - a^2} + \lambda\left(a^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2}\right] + \left[\frac{b}{1 - b^2} + \lambda\left(b^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2}\right] \\
&\quad + \left[\frac{c}{1 - c^2} + \lambda\left(c^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2}\right].
\end{aligned}$$

Mỗi một số hạng là một hàm số của một trong các biến $a, b, c$, vì thế tại điểm cực tiểu của hàm số $L(a, b, c; \lambda)$ mỗi số hạng cũng phải là cực tiểu. Tức là đạo hàm của hàm số

$$l(a; \lambda) = \frac{a}{1 - a^2} + \lambda\left(a^2 - \frac{1}{3}\right) - \frac{\sqrt{3}}{2}$$

tại điểm $a$ tương ứng phải bằng $0$, tức là phải thỏa mãn điều kiện $l'(a; \lambda) = \dfrac{1 + a^2}{(1 - a^2)^2} + 2\lambda a = 0$.

Tương tự, hai đẳng thức $\dfrac{1 + b^2}{(1 - b^2)^2} + 2\lambda b = 0$ và $\dfrac{1 + c^2}{(1 - c^2)^2} + 2\lambda c = 0$ cũng phải thỏa mãn. Về nguyên tắc, ba phương trình này cùng với phương trình $a^2 + b^2 + c^2 = 1$ là đủ để tìm bốn ẩn $a, b, c$ và $\lambda$. Sự thực là hệ phương trình thu được là rất khó. Nhưng may mắn là ta chỉ cần tìm một giá trị của $\lambda$. Vì vậy nên chọn một nghiệm "tốt" của hệ. Mà nghiệm tốt chính là nghiệm tương ứng với điểm cực tiểu của hàm số $L(a, b, c; \lambda)$. Lại có điểm cực tiểu đạo hàm đổi dấu từ "$-$" sang "$+$".

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-12-lagrange-do-thi.svg' | relative_url }}" alt="Đồ thị hàm số y = (1+a^2)/(1-a^2)^2 và đường thẳng y = -2*lambda*a">
<figcaption>Đồ thị hàm số $y = \dfrac{1+a^2}{(1-a^2)^2}$ và đường thẳng $y = -2\lambda a$.</figcaption>
</figure>

Đồ thị hàm số $y = \dfrac{1 + a^2}{(1 - a^2)^2}$ ở hình bên (đồ thị này là "chính xác", nhưng để dễ nhìn thì tỷ lệ trên trục hoành và trục tung được chọn khác nhau). Dễ thấy, nó cắt đường thẳng $y = -2\lambda a$ nhiều nhất tại hai điểm, ngoài ra nếu số điểm cắt là hai, thì nghiệm "tốt" nằm ở bên phải. Vì thế tại nghiệm "tốt" có $a = b = c$. Nếu kể tới đẳng thức $a^2 + b^2 + c^2 = 1$, chúng ta thu được $a = b = c = \dfrac{\sqrt{3}}{3}$.

Thế giá trị thu được của $a$ vào phương trình $\dfrac{1 + a^2}{(1 - a^2)^2} + 2\lambda a = 0$, tìm được $\lambda = -\dfrac{3\sqrt{3}}{2}$. Còn lại là giá trị cực tiểu của hàm $L\left(a, b, c; -\dfrac{3\sqrt{3}}{2}\right)$ một cách trung thực. Bản chất đại số của bài toán đã được sử dụng trong quá trình thực hiện trên. Tuy thế vẫn có thể làm theo phương pháp thông thường với sự giúp đỡ của đạo hàm.

**Bài tập 1.** Hãy thực hiện điều đó.

Sơ đồ lập luận trên mang tên *phương pháp nhân tử Lagrange*. Hàm số $L(a, b, c; \lambda)$ được gọi là *hàm Lagrange* của bài toán cực tiểu có điều kiện đang khảo sát, còn tham số $\lambda$ được gọi là *nhân tử Lagrange*.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-lagrange.webp' | relative_url }}" alt="Chân dung Joseph Louis Lagrange (1736 - 1813)">
<figcaption>Joseph Louis Lagrange (1736 – 1813): Nhà toán học, cơ học và thiên văn học người Pháp gốc Italia. Ông là một trong những nhà toán học vĩ đại nhất thế kỷ thứ 18 có những đóng góp quan trọng vào sự phát triển của toán giải tích, lý thuyết số và lý thuyết xác suất thống kê.</figcaption>
</figure>

Chú ý là công thức của bài toán 1 chứa đựng lời gợi ý cho lời giải của nó. Thực tế thì bài toán rất đối xứng, nên hoàn toàn lôgic khi giả sử là cực trị có điều kiện của hàm $f(a, b, c)$ đạt được tại $a = b = c = \dfrac{\sqrt{3}}{3}$. Bằng cách thế trực tiếp vào bất đẳng thức cần chứng minh có thể nhận thấy sự đúng đắn này. Khi đó lời giải "tốt" của hệ phương trình có thể tìm được mà không cần dùng tới hình vẽ. Những lời gợi ý như thế này là cần thiết và nên sử dụng.

Xin lưu ý là trong lời giải của bài toán đã cho chúng ta đã sử dụng điều kiện đủ của giá trị cực tiểu (nếu tìm được giá trị $\lambda$ thích hợp, thì bài toán được giải). Có thể chỉ ra một lớp rộng các bài toán mà điều kiện đủ kiểu như trên không hiệu quả với nó. Vấn đề này lại vượt ra ngoài khuôn khổ của bài báo. Chúng ta chỉ giới hạn ở việc trình bày những điều kiện đó làm việc như thế nào qua các ví dụ. Tất cả những lời giải được trình bày dưới đây sẽ gồm ba phần:

- (1) lập bài toán tối ưu;
- (2) phân tích;
- (3) chứng minh.

Phần thứ hai có thể không cần viết vào "giấy trắng", giống như đã làm ở trên. Vì thế ở bước này có thể tự do làm những việc sau: chỉ tìm kiếm một vài nghiệm, đoán mò ra các nghiệm này, suy luận thông minh ... Trong phần thứ nhất, những suy nghĩ, định hướng tốt đóng vai trò rất rõ rệt. Thế nhưng trong phần thứ ba tất cả phải tuyệt đối chặt chẽ. Để tránh việc hiểu nhầm, đầu mỗi phần sẽ được đánh số đặt trong ngoặc tròn.

## BẤT ĐẲNG THỨC JENSEN

Bất đẳng thức này được *Otto Holder* tìm ra vào năm 1889 nhưng mang tên *Jensen*. Bất đẳng thức đúng đối với hàm lồi bất kỳ. Trong bài toán dưới đây chúng ta sẽ chứng minh nó đối với lớp hàm hẹp hơn một chút.

**Bài toán 2.** *Giả sử hàm $f(x)$ có đạo hàm trong một khoảng mở (hữu hạn hoặc vô hạn) và đạo hàm của nó không tăng. Chứng minh rằng, khi đó với mọi số $x_1, x_2, \ldots, x_k$ thuộc khoảng này có bất đẳng thức:*

$$\frac{f(x_1) + f(x_2) + \ldots + f(x_k)}{k} \le f\left(\frac{x_1 + x_2 + \ldots + x_k}{k}\right).$$

**Lời giải.**

(1) Trong bài toán này không có những ràng buộc phức tạp. Nhưng đôi khi cần phải chủ động tạo ra chúng, sau đó loại chúng đi bằng phương pháp nhân tử Lagrange. Trò chơi này là hữu ích, nếu bài toán thu được trở nên dễ hơn, ví dụ như nó có thể chia nhỏ ra dẫn đến việc khảo sát các hàm số một biến số. Cố định một số bất kỳ $s$ từ khoảng khảo sát và xét bài toán cực đại hóa đại lượng $f(x_1) + f(x_2) + \ldots + f(x_k)$ với điều kiện ràng buộc $x_1 + x_2 + \ldots + x_k - ks = 0$. Nếu giá trị cực đại cần tìm đạt được tại $x_1 = x_2 = \ldots = x_k = s$, thì bất đẳng thức được chứng minh với mọi giá trị $x_1, x_2, \ldots, x_k$ thỏa mãn điều kiện $x_1 + x_2 + \ldots + x_k = ks$. Và bởi vì $s$ là tùy ý nên từ đây suy ra tính đúng đắn của bất đẳng thức đã cho với mọi $x_1, x_2, \ldots, x_k$.

(2) Hàm Lagrange của bài toán tối ưu hóa đã cho có dạng

$$\begin{aligned}
L(x_1, x_2, \ldots, x_k; \lambda) &= f(x_1) + f(x_2) + \ldots + f(x_k) + \lambda(x_1 + x_2 + \ldots + x_k - ks) \\
&= [f(x_1) + \lambda(x_1 - s)] + [f(x_2) + \lambda(x_2 - s)] + \ldots + [f(x_k) + \lambda(x_k - s)].
\end{aligned}$$

Chúng ta quan tâm tới giá trị của nhân tử Lagrange $\lambda$ mà tương ứng với nó giá trị cực đại của hàm số $L(x_1, x_2, \ldots, x_k; \lambda)$ đạt được tại $x_1 = x_2 = \ldots = x_k = s$, hay cũng chính là giá trị cực đại của hàm số $l(x; \lambda) = f(x) + \lambda(x - s)$ đạt được tại $x = s$. Để có được điều này thì điều kiện cần là đạo hàm của hàm số đã cho tại $x = s$ bằng không, tức là $f'(s) + \lambda = 0$. Từ đây suy ra $\lambda = -f'(s)$.

(3) Xét hàm số $g(x) = f(x) - f'(s)(x - s)$. Từ tính đơn điệu của đạo hàm của hàm số $f(x)$, suy ra đạo hàm $g'(x) = f'(x) - f'(s)$ của hàm $g(x)$ không âm với $x \le s$ và không dương với $x \ge s$. Và đây chính là điều kiện đủ để tại điểm $x = s$ hàm $g(x)$ có cực đại. Vì thế giá trị cực đại của hàm số $g(x)$ bằng $g(s)$, tức là với mọi giá trị $x$ bất đẳng thức $g(x) \le g(s)$ được thỏa mãn. Cụ thể là $g(x_i) \le g(s)$ với $i = 1, 2, \ldots, k$. Cộng các bất đẳng thức này lại chúng ta thu được bất đẳng thức

$$f(x_1) + f(x_2) + \ldots + f(x_k) - f'(s)(x_1 + x_2 + \ldots + x_k - ks) \le kf(s).$$

Đúng với tất cả các giá trị của biến thuộc khoảng đang xét. Thế có nghĩa là với $x_1 + x_2 + \ldots + x_k = ks$ bất đẳng thức sau là đúng:

$$f(x_1) + f(x_2) + \ldots + f(x_k) \le kf(s).$$

Và vì $s$ là tùy ý nên suy ra bất đẳng thức Jensen đúng với mọi giá trị của biến mà chúng ta đang quan tâm. Bất đẳng thức Jensen có rất nhiều trường hợp riêng quan trọng. Tuy nhiên giải chúng bằng phương pháp nhân tử Lagrange không quá dài hơn so với việc đưa chúng về bất đẳng thức Jensen.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-jensen.webp' | relative_url }}" alt="Chân dung Johan Ludwig William Valdemar Jensen (1859 - 1925)">
<figcaption>Johan Ludwig William Valdemar Jensen (1859 – 1925): Kỹ sư, nhà toán học người Đan Mạch. Jensen là người đầu tiên bắt đầu nghiên cứu một cách hệ thống các hàm số lồi; bất đẳng thức nổi tiếng của ông được công bố vào năm 1906.</figcaption>
</figure>

### BÀI TẬP

**2.** Giả sử hàm $f(x)$ có đạo hàm trên một khoảng mở (hữu hạn hoặc vô hạn), đạo hàm của nó không giảm. Chứng minh rằng khi đó với mỗi số $x_1, x_2, \ldots, x_k$ có bất đẳng thức sau:

$$\frac{f(x_1) + f(x_2) + \ldots + f(x_k)}{k} \ge f\left(\frac{x_1 + x_2 + \ldots + x_k}{k}\right).$$

**3.** Giả sử hàm $f(x)$ có đạo hàm trên một khoảng mở (hữu hạn hoặc vô hạn), đạo hàm của nó không tăng. Chứng minh rằng khi đó với mỗi số $x_1, x_2, \ldots, x_k$ và mọi số dương tùy ý $p_1, p_2, \ldots, p_k$ có bất đẳng thức sau:

$$p_1f(x_1) + p_2f(x_2) + \ldots + p_kf(x_k) \le (p_1 + p_2 + \ldots + p_k)f\left(\frac{p_1x_1 + p_2x_2 + \ldots + p_kx_k}{p_1 + p_2 + \ldots + p_k}\right).$$

**4.** *(Olympic Saint – Peterburg, 1980).* Tổng của bốn số dương $a, b, c, d$ bằng $1$. Chứng minh rằng $\sqrt{4a + 1} + \sqrt{4b + 1} + \sqrt{4c + 1} + \sqrt{4d + 1} < 6$.

**5.** *(BĐT Cauchy).* Chứng minh rằng với mọi số không âm $a_1, a_2, \ldots, a_k$, bất đẳng thức sau đúng:

$$\sqrt[k]{a_1a_2\ldots a_k} \le \frac{a_1 + a_2 + \ldots + a_k}{k}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-cauchy.webp' | relative_url }}" alt="Chân dung Augustin-Louis Cauchy (1789 - 1857)">
<figcaption>Augustin-Louis Cauchy (1789 – 1857): Nhà toán học người Pháp. Năm 1821 ông xuất bản cuốn "Giáo trình giải tích của Trường bách khoa hoàng gia", trong đó công bố chứng minh bất đẳng thức giữa trung bình cộng và trung bình nhân.</figcaption>
</figure>

**6.** *(Ky Phan).* Chứng minh rằng với mọi số không âm $a_1, a_2, \ldots, a_k$ thuộc đoạn $\left[0; \dfrac{1}{2}\right]$, bất đẳng thức sau là đúng:

$$\frac{\sqrt[k]{a_1a_2\ldots a_k}}{\sqrt[k]{(1 - a_1)(1 - a_2)\ldots(1 - a_k)}} \le \frac{\dfrac{a_1 + a_2 + \ldots + a_k}{k}}{\dfrac{(1 - a_1) + (1 - a_2) + \ldots + (1 - a_k)}{k}}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-ky-phan.webp' | relative_url }}" alt="Chân dung Ky Phan (1914 - 2010)">
<figcaption>Ky Phan (1914 – 2010): Nhà toán học sinh ra ở Trung Quốc, làm việc ở Pháp, Mỹ và Đài Loan, đạt nhiều kết quả quan trọng trong cả toán lý thuyết lẫn ứng dụng.</figcaption>
</figure>

**7.** Chứng minh rằng với các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 = 1$, bất đẳng thức sau thỏa mãn:

$$\frac{a}{1 + a^2} + \frac{b}{1 + b^2} + \frac{c}{1 + c^2} \le \frac{3\sqrt{3}}{4}.$$

**8.** Giả sử $\alpha, \beta, \gamma$ là các góc của tam giác nhọn. Chứng minh rằng

$$\sin 2\alpha + \sin 2\beta + \sin 2\gamma \le \sin\alpha + \sin\beta + \sin\gamma.$$

**9.** *(Olympic của trường phổ thông 239 thuộc Saint – Peterburg, 2001).* Cho các số dương $a_1, a_2, \ldots, a_k$, chứng minh bất đẳng thức

$$\left(1 + \frac{1}{a_1(1 + a_1)}\right)\left(1 + \frac{1}{a_2(1 + a_2)}\right)\ldots\left(1 + \frac{1}{a_k(1 + a_k)}\right) \ge \left(1 + \frac{1}{p(1 + p)}\right)^k, \quad \text{với } \sqrt[k]{a_1a_2\ldots a_k} = p.$$

**10.** *(Ban giám khảo Olympic Quốc tế, 1998).* Giả sử $a_1, a_2, \ldots, a_k$ là các số thực lớn hơn $1$. Chứng minh rằng

$$\frac{1}{1 + a_1} + \frac{1}{1 + a_2} + \ldots + \frac{1}{1 + a_k} \ge \frac{k}{1 + \sqrt[k]{a_1a_2\ldots a_k}}.$$

**11.** *(Olympic Saint – Peterburg, 2012).* Cho trước các số dương $a, b, c, d$. Biết rằng

$$\frac{2}{a^3 + 1} + \frac{2}{b^3 + 1} + \frac{2}{c^3 + 1} + \frac{2}{d^3 + 1} = 2,$$

chứng minh bất đẳng thức

$$\frac{1 - a}{a^2 - a + 1} + \frac{1 - b}{b^2 - b + 1} + \frac{1 - c}{c^2 - c + 1} + \frac{1 - d}{d^2 - d + 1} \ge 0.$$

**12.** Giả sử $a_1, a_2, \ldots, a_k$ là các số thực dương thỏa mãn điều kiện $a_1 + a_2 + \ldots + a_k = 1$. Chứng minh bất đẳng thức

$$\left(a_1 + \frac{1}{a_1}\right)^2 + \left(a_2 + \frac{1}{a_2}\right)^2 + \ldots + \left(a_k + \frac{1}{a_k}\right)^2 \ge \frac{(k^2 + 1)^2}{k}.$$

## BẤT ĐẲNG THỨC HOLDER

Trong nửa đầu của thế kỷ trước giải tích toán học ở một mức độ rất cao đã chuyển sang ngôn ngữ của hình học. Trong bối cảnh đó bất đẳng thức Holder và bất đẳng thức Minkowski được chứng minh và đóng vai trò rất quan trọng. Kết quả của Holder (năm 1889) có thể được phát biểu như sau.

**Bài toán 3.** *Giả sử các số $p$ và $q$ dương và thỏa mãn điều kiện $\dfrac{1}{p} + \dfrac{1}{q} = 1$. Chứng minh rằng khi đó với mọi số không âm $a_1, a_2, \ldots, a_k, b_1, b_2, \ldots, b_k$ có bất đẳng thức đúng sau:*

$$a_1b_1 + a_2b_2 + \ldots + a_kb_k \le (a_1^p + a_2^p + \ldots + a_k^p)^{\frac{1}{p}}(b_1^q + b_2^q + \ldots + b_k^q)^{\frac{1}{q}}.$$

**Lời giải.**

(1) Bất đẳng thức cần chứng minh không có gì thay đổi, nếu nhân tất cả các số $b_1, b_2, \ldots, b_k$ với cùng một số dương. Vì thế có thể coi$^{1}$ là $b_1^q + b_2^q + \ldots + b_k^q = 1$. Chúng ta sẽ coi $b_1, b_2, \ldots, b_k$ là các tham số (tùy ý, nhưng không cố định). Cũng cùng những lý do đó$^{2}$ có $a_1^p + a_2^p + \ldots + a_k^p = 1$. Bài toán được giải nếu chúng ta chứng minh được với những điều kiện đã nêu thì $a_1b_1 + a_2b_2 + \ldots + a_kb_k \le 1$. Để làm được điều này thì chỉ cần tìm giá trị cực đại của hàm số $f(a_1, a_2, \ldots, a_k) = a_1b_1 + a_2b_2 + \ldots + a_kb_k$ với điều kiện ràng buộc $a_1^p + a_2^p + \ldots + a_k^p - 1 = 0$.

> $^{1}$ Trường hợp tất cả các biến bằng không cần phải nói riêng, nhưng nó là dễ thấy. Ràng buộc này, về nguyên tắc, không cần đưa vào, nhưng nó có ưu điểm là làm đơn giản các công thức.
>
> $^{2}$ Ràng buộc này là bắt buộc, ngược lại thì cực đại là không tồn tại. Lưu ý là trong trường hợp này hạn chế này được đưa vào hơi khác một chút so với khi chứng minh bất đẳng thức Jensen.

(2) Hàm Lagrange của bài toán này có dạng

$$\begin{aligned}
L(a_1, a_2, \ldots, a_k; \lambda) &= a_1b_1 + a_2b_2 + \ldots + a_kb_k + \lambda(a_1^p + a_2^p + \ldots + a_k^p - 1) \\
&= (a_1b_1 + \lambda a_1^p) + (a_2b_2 + \lambda a_2^p) + \ldots + (a_kb_k + \lambda a_k^p) - \lambda.
\end{aligned}$$

Giá trị cực đại của hàm số này đạt được, khi giá trị của các hàm số $l_i(a_i; \lambda) = a_ib_i + \lambda a_i^p$ với $(i = 1, 2, \ldots, k)$ là cực đại. Đạo hàm của hàm $l_i(a_i; \lambda)$ bằng $b_i + \lambda p a_i^{p-1}$ và bằng không tại một điểm duy nhất $a_i = \left(-\dfrac{1}{\lambda p}\right)^{\frac{1}{p-1}} b_i^{\frac{1}{p-1}}$. Thay các giá trị này vào điều kiện ràng buộc của bài toán tối ưu, ta thu được

$$\left(-\frac{1}{\lambda p}\right)^{\frac{p}{p-1}}\left(b_1^{\frac{p}{p-1}} + b_2^{\frac{p}{p-1}} + \ldots + b_k^{\frac{p}{p-1}}\right) = 1.$$

Từ đẳng thức $\dfrac{1}{p} + \dfrac{1}{q} = 1$, có $\dfrac{p}{p-1} = q$, vì vậy phương trình tìm được sẽ có dạng

$$\left(-\frac{1}{\lambda p}\right)^q(b_1^q + b_2^q + \ldots + b_k^q) = 1,$$

và nếu tính tới giả thiết vừa tạo nên thì $\left(-\dfrac{1}{\lambda p}\right)^q = 1$. Từ đó có $\lambda = -\dfrac{1}{p}$ và $a_i = b_i^{\frac{1}{p-1}} = b_i^{\frac{q}{p}}$.

(3) Xét hàm số $g_i(a_i) = a_ib_i - \dfrac{1}{p}a_i^p$. Đạo hàm của nó là $b_i - a_i^{p-1}$ bằng không tại duy nhất một điểm $a_i = b_i^{\frac{1}{p-1}}$. Từ điều kiện $\dfrac{1}{p} + \dfrac{1}{q} = 1$ có $p > 1$, vì vậy đạo hàm là giảm và tại điểm này nó đổi dấu từ dương sang âm. Điều này là đủ để khẳng định tại điểm đã chỉ ra hàm số có giá trị cực đại. Suy ra, tại điểm cực đại, điều kiện $a_1^p + a_2^p + \ldots + a_k^p - 1 = 0$ được thỏa mãn, và giá trị lớn nhất cần tìm của biểu thức $a_1b_1 + a_2b_2 + \ldots + a_kb_k$ bằng

$$b_1^{\frac{1}{p-1}}b_1 + b_2^{\frac{1}{p-1}}b_2 + \ldots + b_k^{\frac{1}{p-1}}b_k = b_1^{\frac{p}{p-1}} + b_2^{\frac{p}{p-1}} + \ldots + b_k^{\frac{p}{p-1}} = b_1^q + b_2^q + \ldots + b_k^q = 1.$$

Đây là điều phải chứng minh.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-holder.webp' | relative_url }}" alt="Chân dung Otto Ludwig Holder (1859 - 1937)">
<figcaption>Otto Ludwig Holder (1859 – 1937): Nhà toán học Đức, chuyên gia trong lĩnh vực đại số và giải tích.</figcaption>
</figure>

### BÀI TẬP

**13.** Hãy tìm chính kết quả đã cho bằng cách cực tiểu hóa giá trị của $a_1^p + a_2^p + \ldots + a_k^p$ với điều kiện ràng buộc $a_1b_1 + a_2b_2 + \ldots + a_kb_k = 1$.

**14.** Giả sử một trong hai số $p$ và $q$ là âm và thỏa mãn điều kiện $\dfrac{1}{p} + \dfrac{1}{q} = 1$. Chứng minh rằng khi đó với các số không âm tùy ý $a_1, a_2, \ldots, a_k, b_1, b_2, \ldots, b_k$, bất đẳng thức sau là đúng:

$$a_1b_1 + a_2b_2 + \ldots + a_kb_k \ge (a_1^p + a_2^p + \ldots + a_k^p)^{\frac{1}{p}}(b_1^q + b_2^q + \ldots + b_k^q)^{\frac{1}{q}}.$$

**15.** *(Bất đẳng thức Cauchy – Bunyakovsky, 1821).* Chứng minh rằng với các số thực bất kỳ $a_1, a_2, \ldots, a_k, b_1, b_2, \ldots, b_k$ bất đẳng thức sau đúng:

$$a_1b_1 + a_2b_2 + \ldots + a_kb_k \le \sqrt{a_1^2 + a_2^2 + \ldots + a_k^2} \times \sqrt{b_1^2 + b_2^2 + \ldots + b_k^2}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-bunyakovsky.webp' | relative_url }}" alt="Chân dung Viktor Yakovlevich Bunyakovsky (1804 - 1889)">
<figcaption>Viktor Yakovlevich Bunyakovsky (1804 – 1889): Nhà toán học Nga gốc Ukraina, từng là phó chủ tịch Viện Hàn lâm Nga. Năm 1859 ông chứng minh bất đẳng thức dạng tích phân $\left(\int_a^b f(x)g(x)\,dx\right)^2 \le \int_a^b (f(x))^2\,dx \int_a^b (g(x))^2\,dx$.</figcaption>
</figure>

**16.** *(Bất đẳng thức Minkowski, 1896).* Giả sử $p > 1$. Chứng minh rằng với các số $a_1, a_2, \ldots, a_k, b_1, b_2, \ldots, b_k$ không âm, bất kỳ, bất đẳng thức sau là đúng:

$$\bigl[(a_1 + b_1)^p + (a_2 + b_2)^p + \ldots + (a_k + b_k)^p\bigr]^{\frac{1}{p}} \le (a_1^p + a_2^p + \ldots + a_k^p)^{\frac{1}{p}} + (b_1^p + b_2^p + \ldots + b_k^p)^{\frac{1}{p}}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-minkowski.webp' | relative_url }}" alt="Chân dung Hermann Minkowski (1864 - 1909)">
<figcaption>Hermann Minkowski (1864 – 1909): Nhà toán học Đức đã thành công trong việc thống nhất hình học với lý thuyết số và vật lý; một trong những người thầy của Einstein.</figcaption>
</figure>

**17.** Chứng minh rằng với các số $a_1, a_2, \ldots, a_k, b_1, b_2, \ldots, b_k$ không âm tùy ý, bất đẳng thức sau là đúng:

$$\bigl[(a_1 + b_1)(a_2 + b_2)\ldots(a_k + b_k)\bigr]^{\frac{1}{k}} \ge (a_1a_2\ldots a_k)^{\frac{1}{k}} + (b_1b_2\ldots b_k)^{\frac{1}{k}}.$$

**18.** *(Olympic Saint – Peterburg, 1993).* Chứng minh rằng với các số $a_1, a_2, \ldots, a_k, b_1, b_2, \ldots, b_k$ dương bất kỳ, bất đẳng thức sau là đúng:

$$\frac{a_1b_1}{a_1 + b_1} + \frac{a_2b_2}{a_2 + b_2} + \ldots + \frac{a_kb_k}{a_k + b_k} \le \frac{AB}{A + B},$$

ở đó $A = a_1 + a_2 + \ldots + a_k$, $B = b_1 + b_2 + \ldots + b_k$.

**19.** Các số dương $a_1, a_2, \ldots, a_k, b_1, b_2, \ldots, b_k$ thỏa mãn điều kiện

$$(a_1^2 + a_2^2 + \ldots + a_k^2)^3 = b_1^2 + b_2^2 + \ldots + b_k^2.$$

Chứng minh bất đẳng thức $\dfrac{a_1^3}{b_1} + \dfrac{a_2^3}{b_2} + \ldots + \dfrac{a_k^3}{b_k} \ge 1$.

**20.** *(M1193).* Chứng minh bất đẳng thức

$$ax + by + cz + \sqrt{(a^2 + b^2 + c^2)(x^2 + y^2 + z^2)} \ge \frac{2}{3}(a + b + c)(x + y + z),$$

với các số $a, b, c, x, y, z$ bất kỳ.

## CÁC BÀI TOÁN HÌNH HỌC

Nhiều ví dụ trong đó việc sử dụng phương pháp nhân tử Lagrange đưa các bài toán hình học tới các bài toán cực tiểu, cực đại. Sau đây là một trong những ví dụ như vậy.

**Bài toán 4.** *Tứ giác ngoại tiếp đường tròn bán kính $1$ có diện tích $S_1$. Nối các điểm tiếp xúc của nó với đường tròn ta thu được tứ giác có diện tích là $S_2$. Giá trị nhỏ nhất có thể của tổng $S_1 + S_2$ là giá trị nào?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-13-lagrange-tu-giac.svg' | relative_url }}" alt="Tứ giác ABCD ngoại tiếp đường tròn tâm O với các tiếp điểm E, F, G, H">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.**

(1) Giả sử $ABCD$ là tứ giác lớn, còn $EFGH$ là tứ giác nhỏ, $O$ là tâm của đường tròn. Ký hiệu

$$\widehat{AOE} = \widehat{AOH} = \alpha, \quad \widehat{BOF} = \widehat{BOE} = \beta, \quad \widehat{COG} = \widehat{COF} = \gamma, \quad \widehat{DOH} = \widehat{DOG} = \delta.$$

Khi đó $S_1 = \tan\alpha + \tan\beta + \tan\gamma + \tan\delta$ và $S_2 = \dfrac{1}{2}(\sin 2\alpha + \sin 2\beta + \sin 2\gamma + \sin 2\delta)$.

Như vậy bài toán dẫn tới tìm giá trị cực tiểu của hàm số

$$f(\alpha, \beta, \gamma, \delta) = 2\tan\alpha + 2\tan\beta + 2\tan\gamma + 2\tan\delta + \sin 2\alpha + \sin 2\beta + \sin 2\gamma + \sin 2\delta.$$

Các góc $\alpha, \beta, \gamma, \delta$ có mối liên hệ $\alpha + \beta + \gamma + \delta = \pi$ và vì đường tròn nội tiếp với tứ giác $ABCD$ chứ không phải là ngoại tiếp nên tất cả các góc đều thuộc khoảng $\left(0; \dfrac{\pi}{2}\right)$.

(2) Hàm Lagrange của bài toán tối ưu đã cho là

$$\begin{aligned}
L(\alpha, \beta, \gamma, \delta) &= 2\tan\alpha + 2\tan\beta + 2\tan\gamma + 2\tan\delta + \sin 2\alpha + \sin 2\beta + \sin 2\gamma + \sin 2\delta \\
&\quad + \lambda(\alpha + \beta + \gamma + \delta - \pi) \\
&= (2\tan\alpha + \sin 2\alpha + \lambda\alpha) + (2\tan\beta + \sin 2\beta + \lambda\beta) \\
&\quad + (2\tan\gamma + \sin 2\gamma + \lambda\gamma) + (2\tan\delta + \sin 2\delta + \lambda\delta) - \lambda\pi.
\end{aligned}$$

Giả sử $l(\alpha; \lambda) = 2\tan\alpha + \sin 2\alpha + \lambda\alpha$, khi đó

$$l'(\alpha; \lambda) = \frac{2}{\cos^2\alpha} + 2\cos 2\alpha + \lambda = 2\left(\frac{1}{\cos^2\alpha} + 2\cos^2\alpha\right) + \lambda - 2.$$

Phương trình $\dfrac{1}{t} + 2t = 2 - \lambda$ tùy thuộc vào $\lambda$ trên khoảng $(0; 1)$ có thể có hoặc là một nghiệm hoặc là hai nghiệm. Tương ứng với nó, phương trình $l'(\alpha; \lambda) = 0$ trên khoảng $\left(0; \dfrac{\pi}{2}\right)$ có một hoặc hai nghiệm. Trường hợp thứ nhất thì nghiệm cho điểm cực tiểu của hàm số $l(\alpha; \lambda)$. Trong trường hợp thứ hai thì nghiệm lớn hơn tương ứng với điểm cực tiểu địa phương, còn nghiệm nhỏ hơn tương ứng với điểm cực đại của hàm số $l(\alpha; \lambda)$. Với trường hợp này thì giá trị nhỏ nhất có thể đạt được hoặc tại điểm tới hạn đầu tiên hoặc là ở bên trái của đoạn $\left[0; \dfrac{\pi}{2}\right]$. Nhưng dù sao đi nữa, để hàm $L(\alpha, \beta, \gamma, \delta)$ có giá trị cực tiểu thì điều kiện cần là $\alpha = \beta = \gamma = \delta$. Nếu tính tới điều kiện đã cho ta thu được $\alpha = \beta = \gamma = \delta = \dfrac{\pi}{4}$. Tức là $\lambda = -4$.

(3) Xét hàm số $g(x) = 2\tan x + \sin 2x - 4x + \pi$. Đạo hàm $g'(x) = 2\left(\dfrac{1}{\cos^2 x} + 2\cos^2 x\right) - 6$ trên khoảng $\left(0; \dfrac{\pi}{2}\right)$ có nghiệm duy nhất $x = \dfrac{\pi}{4}$, và tại điểm này nó chuyển dấu từ trừ sang cộng. Đó là điều kiện đủ để tại điểm $x = \dfrac{\pi}{4}$ hàm này có cực tiểu. Vì vậy

$$g(x) = 2\tan x + \sin 2x - 4x + \pi \ge 3 = g\left(\frac{\pi}{4}\right).$$

Thay $x$ trong bất đẳng thức bằng $\alpha, \beta, \gamma, \delta$ và cộng lại, chúng ta sẽ thu được $f(\alpha, \beta, \gamma, \delta) \ge 12$, tức là $S_1 + S_2 \ge 6$. Kết quả trên là một trường hợp của bài toán được đưa ra bởi *I. F. Sharygin*.

**Bài toán 5.** *Đa giác ngoại tiếp đường tròn bán kính $1$ có diện tích là $S_1$. Nối các điểm tiếp xúc của cạnh đa giác với đường tròn lại thu được đa giác có diện tích là $S_2$. Giá trị nhỏ nhất có thể của tổng $S_1 + S_2$ là bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/portrait-sharygin.webp' | relative_url }}" alt="Chân dung Igor Fedorovich Sharygin (1937 - 2004)">
<figcaption>Igor Fedorovich Sharygin (1937 – 2004): Nhà toán học, nhà sư phạm và nhà phổ cập khoa học Nga.</figcaption>
</figure>

Còn bây giờ thì tôi không nhịn được khi trích dẫn bài báo *"Những kiệt tác hình học của Sharygin"* (Báo Kvant số 1 năm 2016) của *V. Protasov* và *V. Tikhomirov*, trong đó có bài toán đã cho với đoạn trích: *"thật đáng tiếc chúng tôi không biết tác giả cũng như cách giải khác của bài toán này"*. Bây giờ thì công cụ để giải bài toán này đã có! Chúng tôi nhường lại cho độc giả đi tìm kiếm *"sự ngọt ngào"* của bài toán này.

**Bài toán 6.** *Giả sử $a, b, c, S$ tương ứng là các cạnh và diện tích của một tam giác nhọn nào đó, còn $\alpha, \beta$ và $\gamma$ là các góc của một tam giác nhọn khác. Chứng minh rằng*

$$a^2\cot\alpha + b^2\cot\beta + c^2\cot\gamma \ge 4S,$$

*và đẳng thức chỉ xảy ra trong trường hợp hai tam giác là đồng dạng.*

**Lời giải.**

(1) Coi $a, b, c$ là cho trước, còn các góc $\alpha, \beta, \gamma$ là biến số và sẽ tìm giá trị cực tiểu của hàm số $a^2\cot\alpha + b^2\cot\beta + c^2\cot\gamma$. Từ giả thiết, ta có đẳng thức $\alpha + \beta + \gamma = \pi$.

(2) Hàm Lagrange của bài toán đã cho có dạng

$$\begin{aligned}
L(\alpha, \beta, \gamma; \lambda) &= a^2\cot\alpha + b^2\cot\beta + c^2\cot\gamma + \lambda(\alpha + \beta + \gamma - \pi) \\
&= (a^2\cot\alpha + \lambda\alpha) + (b^2\cot\beta + \lambda\beta) + (c^2\cot\gamma + \lambda\gamma) - \lambda\pi.
\end{aligned}$$

Xét hàm số $l_1(\alpha; \lambda) = a^2\cot\alpha + \lambda\alpha$. Tại điểm cực tiểu của nó đạo hàm $l_1'(\alpha; \lambda) = -\dfrac{a^2}{\sin^2\alpha} + \lambda$ phải bằng không. Tương tự ta có các đẳng thức $-\dfrac{b^2}{\sin^2\beta} + \lambda = 0$ và $-\dfrac{c^2}{\sin^2\gamma} + \lambda = 0$. Cùng với điều kiện ràng buộc của bài toán các phương trình này tạo thành hệ phương trình rất phức tạp đối với việc tìm bốn ẩn $\alpha, \beta, \gamma$ và $\lambda$. Nhưng chúng ta đã có một gợi ý: chúng ta muốn có $\alpha, \beta, \gamma$ bằng các góc của tam giác có cạnh $a, b, c$. Và khi đó $\lambda = 4R^2$, với $R$ là bán kính đường tròn ngoại tiếp tam giác có các cạnh $a, b, c$.

(3) Xét hàm số $g_1(\alpha) = a^2\cot\alpha + 4R^2\alpha$. Đạo hàm của nó $g_1'(\alpha) = -\dfrac{a^2}{\sin^2\alpha} + 4R^2$ bằng không tại các điểm $\alpha_0 + 2\pi k$ và $\pi - \alpha_0 + 2\pi k$, với $\alpha_0 = \arcsin\dfrac{a}{2R}$ là góc đối diện với cạnh $a$ của tam giác có các cạnh $a, b, c$, còn $k$ là số nguyên. Trong số đó chỉ có $\alpha = \alpha_0$ là rơi vào khoảng $\left(0; \dfrac{\pi}{2}\right)$ và tại nó đạo hàm đổi dấu từ âm sang dương. Điều này là đủ để kết luận tại điểm này giá trị cực tiểu đạt được. Tương tự có thể xác lập được rằng, giá trị cực tiểu của các hàm số $g_2(\beta) = b^2\cot\beta + 4R^2\beta$, $g_3(\gamma) = c^2\cot\gamma + 4R^2\gamma$, lần lượt đạt được tại $\beta = \beta_0$ và $\gamma = \gamma_0$, ở đó $\beta_0$ và $\gamma_0$ là hai góc còn lại của tam giác có các cạnh $a, b$ và $c$. Như vậy là giá trị nhỏ nhất của hàm $L(\alpha, \beta, \gamma; 4R^2)$ trên toàn miền xác định đạt được tại một điểm duy nhất $\alpha = \alpha_0, \beta = \beta_0, \gamma = \gamma_0$ và điểm này thỏa mãn điều kiện ràng buộc của bài toán. Tức là nó trùng với giá trị cực tiểu có điều kiện và bằng

$$a^2\cot\alpha_0 + b^2\cot\beta_0 + c^2\cot\gamma_0 + \lambda(\alpha_0 + \beta_0 + \gamma_0 - \pi) = a^2\cot\alpha_0 + b^2\cot\beta_0 + c^2\cot\gamma_0.$$

Khi thỏa mãn điều kiện giới hạn của bài toán thì giá trị của các hàm số $a^2\cot\alpha_0 + b^2\cot\beta_0 + c^2\cot\gamma_0$ và $L(\alpha, \beta, \gamma; 4R^2)$ trùng nhau, thế có nghĩa là giá trị cực tiểu có điều kiện của chúng cũng trùng nhau. Cuối cùng thì để ý rằng $a^2\cot\alpha_0$ chính là bốn lần diện tích của một trong những tam giác được tạo ra khi chia nhỏ tam giác có các cạnh $a, b, c$ bằng các đoạn thẳng nối đỉnh của tam giác này với tâm đường tròn ngoại tiếp của nó.

Kết quả trên cũng đúng với trường hợp khi không có giả thiết là các tam giác phải nhọn. Hơn nữa nó cũng có thể thu được bằng phương pháp nhân tử Lagrange. Duy chỉ có các điều kiện đủ ở trường hợp tổng quát là không hiệu quả (nghĩ xem vì sao?), lúc này cần phải có điều kiện cần và chứng minh sự tồn tại của giá trị cực tiểu. Vấn đề này đòi hỏi phải có một chủ đề thảo luận riêng.

### BÀI TẬP

**21.** *(M 716).* Từ điểm $P$ nằm trong tam giác cho trước $ABC$ hạ các đường vuông góc $PA_1, PB_1, PC_1$ xuống các đường thẳng $BC, AC$ và $AB$. Với những điểm $P$ nào nằm trong tam giác $ABC$ thì đại lượng $\dfrac{BC}{PA_1} + \dfrac{CA}{PB_1} + \dfrac{AB}{PC_1}$ nhận giá trị nhỏ nhất.

**22.** Chứng minh rằng, trong đa số tất cả các đa giác ngoại tiếp đường tròn cho trước thì đa giác đều có diện tích nhỏ nhất.

**23.** Chứng minh rằng, trong đa số tất cả các đa giác nội tiếp đường tròn cho trước, đa giác đều có chu vi lớn nhất.

**24.** Giả sử $a, b, c$ là các cạnh của tam giác nhọn, $\alpha, \beta, \gamma$ tương ứng là các góc của tam giác đã cho. Chứng minh rằng

$$bc\cos\alpha + ca\cos\beta + ab\cos\gamma \le \frac{a^2 + b^2 + c^2}{2}.$$

**25.** Chứng minh rằng, trong số tất cả các tứ giác với các cạnh cho trước, tứ giác nội tiếp có diện tích lớn nhất.

**26.** *(M1439).* Độ dài các cạnh của tam giác bằng $a, b$ và $c$, độ dài các trung tuyến hạ xuống chúng tương ứng là $m_a, m_b$ và $m_c$. Chứng minh các bất đẳng thức:

a) $\dfrac{m_a}{a} + \dfrac{m_b}{b} + \dfrac{m_c}{c} \ge \dfrac{3\sqrt{3}}{2}$;

b) $\dfrac{a}{m_a} + \dfrac{b}{m_b} + \dfrac{c}{m_c} \ge 2\sqrt{3}$.

*Gợi ý.* Coi các số hạng ở vế trái của bất đẳng thức cần chứng minh là biến và tìm mối liên hệ giữa chúng.
