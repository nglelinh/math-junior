---
layout: thtt_article
title: "Hình thành hệ thống bài toán từ một đẳng thức"
slug: 06-hinh-thanh-he-thong-bai-toan-tu-mot-dang-thuc
section: "Diễn đàn dạy học Toán"
author: "Cao Tiến Trung (GV THPT Đô Lương 2, Nghệ An)"
issue: 494
month: "08"
year: 2018
magazine_pages: "12–17, 39"
pages: [14, 15, 16, 17, 18, 19, 43]
lang: vi
permalink: /thtt/494/06-hinh-thanh-he-thong-bai-toan-tu-mot-dang-thuc/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Mục Diễn đàn dạy học Toán">
</figure>

Đôi khi trong quá trình giải toán có những đẳng thức khá đẹp và nếu chịu khó suy luận thì ta có thể khai thác nó sâu hơn, qua đó có thể hình thành được nhiều bài toán mới hoặc vận dụng để giải được khá nhiều bài toán khác.

Chúng ta xuất phát từ một bài toán như sau:

**Bài toán 1.** *Chứng minh rằng với các số thực $a, b, c$ thỏa mãn $abc = 1$ ta luôn có đẳng thức sau:*

$$\frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1} = 1.$$

**Lời giải.** Ta có:

$$\frac{1}{b + bc + 1} = \frac{a}{ab + abc + a} = \frac{a}{a + ab + 1}$$

$$\frac{1}{c + ca + 1} = \frac{ab}{abc + abca + ab} = \frac{ab}{a + ab + 1}.$$

Vậy ta có:

$$\frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1} = \frac{1}{a + ab + 1} + \frac{a}{a + ab + 1} + \frac{ab}{a + ab + 1} = 1.$$

**Nhận xét.** Lần đầu tiên nhìn thấy bài toán này học sinh sẽ cảm thấy có nhiều điểm khá thú vị. Thứ nhất về mặt giả thiết của bài toán rất phổ biến trong phần bất đẳng thức đó là điều kiện $abc = 1$ tạm coi như tối giản trong các bài tập bất đẳng thức có điều kiện. Vẻ đẹp của bài toán thu hút đặc biệt ở đẳng thức có vế trái không quá gọn cũng không quá phức tạp và kết quả vế phải lại vô cùng đẹp đẽ và rất bất ngờ ... bằng $1$, nếu không đặt bút chắc chẳng mấy ai thấy ngay.

## Hình thành ý tưởng và định hướng triển khai

Một ý tưởng mới có thể vận dụng bài toán này cho một số bài tập liên quan đến giá trị lớn nhất và nhỏ nhất của bất đẳng thức có điều kiện. Vì điểm mấu chốt cuối cùng của bài toán cực trị là làm sao để từ biểu thức chứa biến đưa về so sánh được với một hằng số mà hằng số này lại bất ngờ xuất hiện sau một biểu thức ít ai nghĩ là có thể gọn đẹp được thế. Với lí do đó chúng ta sẽ xây dựng một số bài toán theo hai hướng. Trong hệ thống bài toán này phần đầu ta phát triển xây dựng theo hướng biến đổi, sáng tạo bài toán mới như hướng 1 còn phần sau là soi lại các kết quả phần trước vào giải một số bài toán thường gặp như hướng 2 đã nói ở trên.

*Hướng 1.* Đi tìm bài toán mới nhờ biến đổi bài toán gốc. Dựa vào điều kiện bài toán (giả thiết) và biểu thức trong kết luận để chế biến tạo bài toán mới.

*Hướng 2.* Mở rộng hệ thống bài toán thông qua khai thác ứng dụng bài toán gốc vào giải các bài toán tương tự. Sưu tầm các bài toán, các đề thi có giả thiết hoặc biểu thức cần biến đổi có dạng gần gũi với đẳng thức đó rồi biến đổi để quay về bài toán gốc hoặc sử dụng hướng giải mới như các bài toán của hệ thống đã đề cập trước đó.

## Hướng 1. Đi tìm bài toán mới nhờ biến đổi bài toán gốc

*Phân tích ban đầu:* Có $3$ điểm mấu chốt trong đặc điểm bài toán để ta triển khai hướng 1:

- Giả thiết $abc = 1$.
- Đẳng thức $\dfrac{1}{a + ab + 1} + \dfrac{1}{b + bc + 1} + \dfrac{1}{c + ca + 1} = 1$.
- Cả giả thiết và kết luận đều là các đẳng thức không đồng bậc nên sẽ không phát triển được bằng phương pháp ngược của chuẩn hóa (là phương pháp đồng bậc hóa) để mở rộng dạng toán sang bất đẳng thức không có điều kiện. Vì thế tất cả các bài toán sau này hầu như chỉ áp dụng cho đẳng thức và bất đẳng thức có điều kiện.

Với giả thiết $abc = 1$ trên ta sửa thành bài toán sau:

**Bài toán 1.1.** *Cho $\alpha, \beta, \lambda$ là các số thực thỏa mãn $\alpha + \beta + \lambda = 0$ và số thực $x > 0$. Chứng minh rằng*

$$\frac{1}{x^\alpha + x^{\alpha+\beta} + 1} + \frac{1}{x^\beta + x^{\beta+\lambda} + 1} + \frac{1}{x^\lambda + x^{\lambda+\alpha} + 1} = 1.$$

Để giải bài toán này chỉ cần đặt $a = x^\alpha; b = x^\beta; c = x^\lambda$ là ta hoàn toàn đưa về được bài toán 1. Tiếp tục quan sát biểu thức $a + ab + 1$ sửa lại thành $a \cdot 1 + a \cdot b + 1 \cdot 1$ và vận dụng bất đẳng thức Bunyakovsky:

$$(a \cdot 1 + a \cdot b + 1 \cdot 1)^2 \le (a^2 + a^2 + 1^2)(1^2 + b^2 + 1^2) = (2a^2 + 1)(b^2 + 2)$$

thì ta có được bài toán sau:

**Bài toán 1.2.** *Chứng minh rằng với các số thực $a, b, c$ dương thỏa mãn $abc = 1$ ta luôn có bất đẳng thức sau:*

$$\frac{1}{\sqrt{(2a^2 + 1)(b^2 + 2)}} + \frac{1}{\sqrt{(2b^2 + 1)(c^2 + 2)}} + \frac{1}{\sqrt{(2c^2 + 1)(a^2 + 2)}} \le 1.$$

**Lời giải.** Áp dụng bất đẳng thức Bunyakovsky cho biểu thức dưới dấu căn ta có

$$\begin{aligned}
&\frac{1}{\sqrt{(2a^2 + 1)(b^2 + 2)}} + \frac{1}{\sqrt{(2b^2 + 1)(c^2 + 2)}} + \frac{1}{\sqrt{(2c^2 + 1)(a^2 + 2)}} \\
&\le \frac{1}{\sqrt{(a \cdot 1 + a \cdot b + 1 \cdot 1)^2}} + \frac{1}{\sqrt{(b \cdot 1 + b \cdot c + 1 \cdot 1)^2}} + \frac{1}{\sqrt{(c \cdot 1 + c \cdot a + 1 \cdot 1)^2}} \\
&= \frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1} = 1.
\end{aligned}$$

Dấu "$=$" xảy ra $\Leftrightarrow a = b = c = 1$.

Đến đây nếu ta khai thác thêm một tí giả thiết $abc = 1$ và thay số $1$ và số $2$ ở hệ số tự do ta có: $2a^2 + 1 = 2a^2 + abc$; $b^2 + 2 = b^2 + 2abc$, vậy là xuất hiện một bài toán khá đẹp sau:

**Bài toán 1.3.** *Chứng minh rằng với các số thực $a, b, c$ dương thỏa mãn $abc = 1$ ta luôn có bất đẳng thức sau:*

$$\sqrt{\frac{a}{(2b + ac)(c + 2ab)}} + \sqrt{\frac{b}{(2c + ab)(a + 2bc)}} + \sqrt{\frac{c}{(2a + bc)(b + 2ac)}} \le 1.$$

**Lời giải.** Biến đổi vế trái ta có:

$$\begin{aligned}
&\sqrt{\frac{a}{(2b + ac)(c + 2ab)}} + \sqrt{\frac{b}{(2c + ab)(a + 2bc)}} + \sqrt{\frac{c}{(2a + bc)(b + 2ac)}} \\
&= \sqrt{\frac{abc}{(2b^2 + abc)(c^2 + 2abc)}} + \sqrt{\frac{abc}{(2c^2 + abc)(a^2 + 2abc)}} + \sqrt{\frac{abc}{(2a^2 + abc)(b^2 + 2abc)}} \\
&= \frac{1}{\sqrt{(2b^2 + 1)(c^2 + 2)}} + \frac{1}{\sqrt{(2c^2 + 1)(a^2 + 2)}} + \frac{1}{\sqrt{(2a^2 + 1)(b^2 + 2)}}.
\end{aligned}$$

Đến đây việc chứng minh là của bài toán 1.2.

Quay lại bài toán 1.2 với biểu thức $\sqrt{(2a^2 + 1)(b^2 + 2)}$ nếu quan sát dấu "$=$" xảy ra khi $a = b = 1$ thì đây chính là điểm rơi của BĐT Cauchy: $\sqrt{(2a^2 + 1)(b^2 + 2)} \le \dfrac{b^2 + 2a^2 + 3}{2}$.

Tương tự như vậy cho các biểu thức còn lại, ta có bài toán:

**Bài toán 1.4.** *Chứng minh rằng với các số thực $a, b, c$ dương thỏa mãn $abc = 1$ ta luôn có bất đẳng thức sau:*

$$\frac{1}{a^2 + 2b^2 + 3} + \frac{1}{b^2 + 2c^2 + 3} + \frac{1}{c^2 + 2a^2 + 3} \le \frac{1}{2}.$$

**Lời giải 1** *(Dựa theo hướng suy luận trên)*. Áp dụng bất đẳng thức Cauchy ta có:

$$\begin{aligned}
\frac{1}{a^2 + 2b^2 + 3} + \frac{1}{b^2 + 2c^2 + 3} + \frac{1}{c^2 + 2a^2 + 3} &\le \frac{1}{2\sqrt{(2b^2 + 1)(a^2 + 2)}} + \frac{1}{2\sqrt{(2c^2 + 1)(b^2 + 2)}} \\
&\quad + \frac{1}{2\sqrt{(2a^2 + 1)(c^2 + 2)}}.
\end{aligned}$$

Phần còn lại là của bài toán 1.2.

**Lời giải 2** *(Áp dụng BĐT Cauchy làm xuất hiện đẳng thức trong bài toán 1)*. Áp dụng BĐT Cauchy ta có

$$\begin{aligned}
a^2 + 2b^2 + 3 &= a^2 + b^2 + b^2 + 1 + 2 \ge 2ab + 2b + 2 = 2(b + ab + 1); \\
b^2 + 2c^2 + 3 &= b^2 + c^2 + c^2 + 1 + 2 \ge 2bc + 2c + 2 = 2(c + bc + 1); \\
c^2 + 2a^2 + 3 &= c^2 + a^2 + a^2 + 1 + 2 \ge 2ca + 2a + 2 = 2(a + ca + 1).
\end{aligned}$$

Như vậy, ta có:

$$\frac{1}{a^2 + 2b^2 + 3} + \frac{1}{b^2 + 2c^2 + 3} + \frac{1}{c^2 + 2a^2 + 3} \le \frac{1}{2}\left(\frac{1}{b + ab + 1} + \frac{1}{c + cb + 1} + \frac{1}{a + ac + 1}\right) = \frac{1}{2}.$$

Dấu "$=$" xảy ra khi và chỉ khi $a = b = c = 1$.

**Nhận xét.** Từ bài toán 1.2 sang 1.4 ta đã tạo nên bài toán mới nhờ một tính chất bắc cầu đơn giản $A \le B \le C$ với $A, B, C$ là các biểu thức và khi ta có bài toán $A \le B$ rõ ràng ta có thể thay $C$ vào $B$ sẽ có bài toán mới $A \le C$ và chỉ việc chứng minh bài toán trung gian $C \ge B$ là xong. Chẳng hạn người ta xoay quanh các mối quan hệ thứ tự

$$3\sqrt[3]{(abc)^2} \le ab + bc + ca \le \frac{(a + b + c)^2}{3} \le a^2 + b^2 + c^2$$

nên khi có giả thiết liên quan biểu thức nhỏ như $abc = k$ thì chỉ cần thay $ab + bc + ca$ hoặc $a + b + c$, $a^2 + b^2 + c^2$ vào vế lớn hơn là tạo ra bài toán khác. Đây là một kĩ thuật mà nhiều người đã ứng dụng để sáng tạo nên những bài toán mới.

Bây giờ ta có thể khai thác giả thiết để chuyển dạng biểu thức ở kết luận bằng cách: Với $a, b, c > 0$ và $abc = 1$ ta có thể thay bằng các bộ số $\sqrt{a}; \sqrt{b}; \sqrt{c}$ hay $\dfrac{1}{\sqrt{a}}; \dfrac{1}{\sqrt{b}}; \dfrac{1}{\sqrt{c}}$ hoặc $\dfrac{x}{y}; \dfrac{y}{z}; \dfrac{z}{x}$ hay các bộ số có tích bằng $1$. Chẳng hạn khi chọn bộ $\dfrac{1}{\sqrt{a}}; \dfrac{1}{\sqrt{b}}; \dfrac{1}{\sqrt{c}}$ thay vào bài toán 1.4 ta có bài toán khá hay sau (đủ để nhiều bạn phải đau đầu nhưng cũng hứng thú giải vì hình thức khá hấp dẫn):

**Bài toán 1.5.** *Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{ab}{2a + b + 3ab} + \frac{bc}{2b + c + 3bc} + \frac{ca}{2c + a + 3ca}.$$

**Lời giải.** Ở mỗi phân số ta chia cả tử và mẫu cho tử thức sẽ có:

$$P = \frac{1}{\dfrac{2}{b} + \dfrac{1}{a} + 3} + \frac{1}{\dfrac{2}{c} + \dfrac{1}{b} + 3} + \frac{1}{\dfrac{2}{a} + \dfrac{1}{c} + 3}.$$

Đặt $x = \dfrac{1}{\sqrt{a}}; y = \dfrac{1}{\sqrt{b}}; z = \dfrac{1}{\sqrt{c}}$ thì ta có $x, y, z > 0$ và $xyz = 1$. Khi đó

$$P = \frac{1}{x^2 + 2y^2 + 3} + \frac{1}{y^2 + 2z^2 + 3} + \frac{1}{z^2 + 2x^2 + 3}.$$

Rõ ràng việc còn lại thì ta sẽ giải quyết đơn giản theo bài toán 1.4.

Cũng chỉ cần một thao tác nhân thêm ta sẽ có bài toán tương tự:

**Bài toán 1.6.** *Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{1}{2ab + ac + 3} + \frac{1}{2ac + bc + 3} + \frac{1}{2bc + ab + 3}.$$

**Lời giải.** Chỉ cần chia cả tử và mẫu cho $abc$ sẽ có

$$P = \frac{1}{\dfrac{2}{c} + \dfrac{1}{b} + 3} + \frac{1}{\dfrac{2}{b} + \dfrac{1}{a} + 3} + \frac{1}{\dfrac{2}{a} + \dfrac{1}{c} + 3}.$$

Đến đây ta có thể làm như bài 1.5.

**Nhận xét.** Một điều đáng tiếc như đã phân tích đầu tiên là ở chỗ đẳng thức

$$\frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1} = 1$$

có mẫu số của các phân thức ở vế trái là các đa thức có thể hoán vị vòng quanh nhưng không đẳng cấp vì, chẳng hạn không thể biến đổi $a$; $ab$ và số $1$ về đồng bậc được cho dù có vận dụng giả thiết $abc = 1$ bằng mọi cách. Nên các bài toán đó không vận dụng được cho những bài toán dạng gần giống biểu thức trên với $a, b, c$ tùy ý (không có điều kiện) vì khi đó không thể ứng dụng kiểu chuẩn hóa $abc = 1$ để đưa về những bài toán của chúng ta. Chính điều đó đã hạn chế đi một phần phát triển của bài toán 1.

Vậy làm sao khắc phục hạn chế đó? ta có thể không đưa được về bài toán không có điều kiện thì ta có thể phát triển sang dạng $abc = k$ nào đó khác số $1$, thậm chí tìm cách chuyển đổi ẩn mà vẫn là các biểu thức ba biến không đối xứng. Sau đây là một biến đổi đầy sáng tạo:

**Bài toán 1.7.** *Cho các số thực $a, b, c$ dương thỏa mãn $abc = 8$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{1}{2a + b + 6} + \frac{1}{2b + c + 6} + \frac{1}{2c + a + 6}.$$

*Phân tích.*
- Giả thiết và hình thức thật gần gũi với những bài toán trên.
- Giả thiết $abc = 8$ có liên quan gì đến $abc = 1$ và nếu các bài toán trên dấu "$=$" xảy ra là $a = b = c = 1$ thì đây là $a = b = c = 2$, vậy ta chọn cách đặt ẩn nào đây?
- Liệu đặt $a = 2x, b = 2y, c = 2z$ có được không? Nếu đặt như thế biểu thức dưới mẫu vẫn là bậc nhất các biến $x, y, z$, làm sao xuất hiện $x + xy + 1$ được?
- Quan sát mẫu thức có dạng của bài toán 1.4 nhưng khác nhau về bậc, vậy ta có thể đặt $a = 2x^2; b = 2y^2, c = 2z^2$.

**Lời giải.** Đặt $a = 2x^2; b = 2y^2, c = 2z^2$ với $x, y, z > 0$ thì $xyz = 1$. Ta có:

$$P = \frac{1}{4x^2 + 2y^2 + 6} + \frac{1}{4y^2 + 2z^2 + 6} + \frac{1}{4z^2 + 2x^2 + 6} = \frac{1}{2}\left(\frac{1}{2x^2 + y^2 + 3} + \frac{1}{2y^2 + z^2 + 3} + \frac{1}{2z^2 + x^2 + 3}\right) \le \frac{1}{4}$$

(theo bài toán 1.4). Dấu "$=$" xảy ra $\Leftrightarrow x = y = z = 1$. Vậy $P$ đạt giá trị lớn nhất khi $a = b = c = 2$.

Bây giờ ta sẽ tiếp tục với một bài toán có sự đột phá mà giả thiết và biểu thức khác xa về mặt hình thức với các bài toán trên.

**Bài toán 1.8.** *Cho các số thực $a, b, c$ dương thỏa mãn $c = 8ab$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{1}{4a + 2b + 3} + \frac{c}{4bc + 3c + 2} + \frac{c}{2ac + 3c + 4}.$$

*Phân tích.* Quả đúng là một bài toán nhìn rất hóc búa nhưng thật gọn đẹp. Với bài toán này một số bạn có thể suy nghĩ đến các phương pháp dồn biến rồi xét hàm hoặc những con đường phức tạp khác. Tuy nhiên trên cơ sở bài toán 1 và những bài toán áp dụng trên ta có thể giải quyết bài toán này khá nhanh gọn.

**Lời giải.** Đặt $x^2 = 2a; y^2 = 2b; z^2 = \dfrac{2}{c}$ với $x, y, z > 0$. Khi đó ta có $x^2y^2z^2 = \dfrac{8ab}{c} = 1$ hay $xyz = 1$. Ta có

$$\begin{aligned}
P &= \frac{1}{4a + 2b + 3} + \frac{c}{4bc + 3c + 2} + \frac{c}{2ac + 3c + 4} \\
&= \frac{1}{4a + 2b + 3} + \frac{1}{4b + 3 + \dfrac{2}{c}} + \frac{1}{2a + 3 + \dfrac{4}{c}} \\
&= \frac{1}{2x^2 + y^2 + 3} + \frac{1}{2y^2 + z^2 + 3} + \frac{1}{2z^2 + x^2 + 3} \le \frac{1}{2}
\end{aligned}$$

(theo bài toán 1.4). Vậy $\max P = \dfrac{1}{2}$ khi $a = b = \dfrac{1}{2}, c = 2$.

Như vậy với sự sáng tạo trong cách biến đổi và cách giải ta hoàn toàn có thể phát triển những bài toán rất cơ bản sang những bài toán khó mà vẫn hay và không mất phần thú vị.

## Hướng 2. Mở rộng hệ thống bài toán thông qua khai thác ứng dụng bài toán gốc vào giải các bài toán tương tự

Nhiều lúc quá trình tự sáng tạo của chúng ta không thể tổng quát hết và khai thác hết được những nét đa dạng của vấn đề đang phát triển. Vai trò của việc sưu tầm các bài toán cùng dạng hoặc nếu có thể: cố gắng đưa các bài toán đã gặp về hệ thống những bài toán có cách giải tương tự sẽ giúp ta bổ sung thêm nhiều bài toán trong hệ thống bài tập của mình. Chính điều này đã phát huy hết những ứng dụng của các kết quả ta vừa tìm, thông qua đó hình thành tư duy "quy lạ về quen" và hình thành quan điểm "sáng tạo để ứng dụng". Với bài toán trên dựa vào đặc điểm giả thiết và dạng các biểu thức ở kết luận ta đi tìm các bài tập liên quan, sau đây là một bài toán cùng dạng:

**Bài toán 1.9.** *Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{1}{(a + 1)^2 + b^2 + 1} + \frac{1}{(b + 1)^2 + c^2 + 1} + \frac{1}{(c + 1)^2 + a^2 + 1}.$$

**Lời giải.** Ta có $(a + 1)^2 + b^2 + 1 = a^2 + b^2 + 2a + 2 \ge 2ab + 2a + 2 = 2(a + ab + 1)$.

Tương tự cho các biểu thức còn lại ta có

$$P = \frac{1}{(a + 1)^2 + b^2 + 1} + \frac{1}{(b + 1)^2 + c^2 + 1} + \frac{1}{(c + 1)^2 + a^2 + 1} \le \frac{1}{2}\left(\frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1}\right) = \frac{1}{2}.$$

Dấu "$=$" xảy ra $\Leftrightarrow a = b = c = 1$.

**Bài toán 1.10.** *Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Chứng minh:*

$$\frac{1}{\sqrt{a^5 - a^2 + 3ab + 6}} + \frac{1}{\sqrt{b^5 - b^2 + 3bc + 6}} + \frac{1}{\sqrt{c^5 - c^2 + 3ca + 6}} \le 1.$$

*Phân tích.* Nhìn giả thiết và biểu thức $3$ biến khiến ta liên tưởng đến bài toán trên. Dự đoán dấu "$=$" xảy ra khi $a = b = c = 1$. Làm sao xuất hiện $a + ab + 1$? làm sao để khử $a^5$ và $-a^2$? Ở đây $a^5$ nằm ở mẫu thì có thể đánh giá theo chiều $\ge$ từ $a^5$ đưa được về $a$ nhưng vẫn còn $-a^2$ ngược chiều với chiều $\ge$, vậy ta tìm cách biến đổi đưa $a^5$ về $a^2$ để khử $-a^2$. Ta có:

$$a^5 + 1 + a \ge 3a^2 \quad \text{và} \quad a^2 + 1 \ge 2a.$$

Dấu "$=$" xảy ra khi $a = 1$.

**Lời giải.** Ta có

$$\begin{aligned}
a^5 - a^2 + 3ab + 6 &= a^5 + a + 1 - a^2 - a + 3ab + 5 \\
&\ge 3a^2 - a^2 - a + 3ab + 5 \\
&= 2(a^2 + 1) - a + 3ab + 3 \ge 3a + 3ab + 3 = 3(a + ab + 1).
\end{aligned}$$

Làm tương tự cho các biểu thức còn lại, ta có:

$$\begin{aligned}
&\frac{1}{\sqrt{a^5 - a^2 + 3ab + 6}} + \frac{1}{\sqrt{b^5 - b^2 + 3bc + 6}} + \frac{1}{\sqrt{c^5 - c^2 + 3ca + 6}} \\
&\le \frac{1}{\sqrt{3}}\left(\frac{1}{\sqrt{a + ab + 1}} + \frac{1}{\sqrt{b + bc + 1}} + \frac{1}{\sqrt{c + ca + 1}}\right) \\
&\le \frac{1}{\sqrt{3}}\sqrt{3\left(\frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1}\right)} = 1.
\end{aligned}$$

Dấu bằng xảy ra khi và chỉ khi $a = b = c = 1$.

Cùng một ý tưởng này ta có thể áp dụng cách giải trên cho một số đề thi trong thời gian qua.

**Bài toán 1.11** *(Đề thi GV giỏi THPT Diễn Châu, 3.2010)*. *Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{1}{\sqrt{a^5 + b^2 + ab + 6}} + \frac{1}{\sqrt{b^5 + c^2 + bc + 6}} + \frac{1}{\sqrt{c^5 + a^2 + ca + 6}}.$$

Không rõ ý tưởng và lời giải của đáp án bài toán này như thế nào nhưng cách đây mấy năm có một đồng nghiệp đã hỏi tôi và khi đó ban đầu việc tìm ra lời giải vẫn khó khăn, đến khi xây dựng hệ thống bài toán này tôi đã tìm ra lời giải tương tự bài toán 1.10 vẫn là phân tích dựa vào dự đoán dấu bằng xảy ra và đưa về bài toán 1 như sau.

**Lời giải.** Ta có:

$$\begin{aligned}
a^5 + b^2 + ab + 6 &= a^5 + a + 1 - a + b^2 + ab + 5 \\
&\ge 3a^2 + b^2 + ab - a + 5 \\
&= a^2 + b^2 + 2a^2 + 2 + ab - a + 3 \\
&\ge 2ab + 4a + ab - a + 3 = 3(a + ab + 1).
\end{aligned}$$

Tương tự cho các biểu thức còn lại ta có:

$$\begin{aligned}
P &= \frac{1}{\sqrt{a^5 + b^2 + ab + 6}} + \frac{1}{\sqrt{b^5 + c^2 + bc + 6}} + \frac{1}{\sqrt{c^5 + a^2 + ca + 6}} \\
&\le \frac{1}{\sqrt{3}}\left(\frac{1}{\sqrt{a + ab + 1}} + \frac{1}{\sqrt{b + bc + 1}} + \frac{1}{\sqrt{c + ca + 1}}\right) \\
&\le \frac{1}{\sqrt{3}}\sqrt{3\left(\frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1}\right)} = 1.
\end{aligned}$$

Dấu "$=$" xảy ra $\Leftrightarrow a = b = c = 1$. Vậy $P$ đạt giá trị lớn nhất bằng $1$ khi $a = b = c = 1$. Cùng dạng nhưng biến đổi "xa" hơn một chút ta có bài toán sau:

**Bài toán 1.12.** *Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{1}{\sqrt{a^2 + ab - a + 5}} + \frac{1}{\sqrt{b^2 + bc - b + 5}} + \frac{1}{\sqrt{c^2 + ca - c + 5}}.$$

**Lời giải.** Ta có:

$$a^2 + ab - a + 5 = (a - 1)^2 + ab + a + 4 \ge ab + a + 4,$$

dấu "$=$" xảy ra khi $a = 1$. Suy ra:

$$\frac{1}{a^2 + ab - a + 5} \le \frac{1}{a + ab + 4} = \frac{1}{(a + ab + 1) + 3} \le \frac{1}{4}\left(\frac{1}{a + ab + 1} + \frac{1}{3}\right);$$

dấu "$=$" xảy ra khi $\begin{cases} a = 1 \\ a + ab + 1 = 3 \end{cases} \Leftrightarrow a = b = 1$.

Tương tự cho các biểu thức còn lại:

$$\frac{1}{b^2 + bc - b + 5} \le \frac{1}{4}\left(\frac{1}{b + bc + 1} + \frac{1}{3}\right)$$

và

$$\frac{1}{c^2 + ca - c + 5} \le \frac{1}{4}\left(\frac{1}{c + ca + 1} + \frac{1}{3}\right).$$

Từ đó ta có:

$$\begin{aligned}
P^2 &= \left(\frac{1}{\sqrt{a^2 + ab - a + 5}} + \frac{1}{\sqrt{b^2 + bc - b + 5}} + \frac{1}{\sqrt{c^2 + ca - c + 5}}\right)^2 \\
&\le 3\left(\frac{1}{a^2 + ab - a + 5} + \frac{1}{b^2 + bc - b + 5} + \frac{1}{c^2 + ca - c + 5}\right) \\
&\le \frac{3}{4}\left(\frac{1}{a + ab + 1} + \frac{1}{b + bc + 1} + \frac{1}{c + ca + 1} + 1\right) = \frac{3}{2}.
\end{aligned}$$

Suy ra $P \le \sqrt{\dfrac{3}{2}}$. Dấu "$=$" xảy ra khi $a = b = c = 1$. Vậy $P$ nhận giá trị lớn nhất bằng $\sqrt{\dfrac{3}{2}}$ khi $a = b = c = 1$.

## Bài tập tự luyện

1. Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Tìm giá trị lớn nhất của biểu thức:

$$\frac{1}{\sqrt{a^7 - 2a^3 + ab + 3}} + \frac{1}{\sqrt{b^7 - 2b^3 + bc + 3}} + \frac{1}{\sqrt{c^7 - 2c^3 + ca + 3}}.$$

*Hướng dẫn.* $a^7 - 2a^3 + ab + 3 = (a^7 + a + a) - 2a^3 + ab - 2a + 3 \ge 3a^3 - 2a^3 + ab - 2a + 3 = (a^3 + 1 + 1) + ab - 2a + 1 \ge a + ab + 1$.

2. *(Olympic Bà Rịa – Vũng Tàu 30.4.2015)* Cho các số thực $a, b, c$ dương thỏa mãn $abc = 1$. Chứng minh rằng:

$$\frac{1}{\sqrt{a + 2b + 6}} + \frac{1}{\sqrt{b + 2c + 6}} + \frac{1}{\sqrt{c + 2a + 6}} \le 1.$$

Cũng có thể từ những bài toán của chúng ta các bạn lại khai thác thêm nhiều điều ở bài toán dạng gần giống như sau:

3. Cho ba số dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng:

$$\frac{1}{a + b + 1} + \frac{1}{b + c + 1} + \frac{1}{c + a + 1} \le 1.$$
