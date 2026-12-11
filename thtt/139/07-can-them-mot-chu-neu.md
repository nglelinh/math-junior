---
layout: thtt_article
title: "Cần thêm một chữ «nếu»"
slug: "07-can-them-mot-chu-neu"
section: "Trao đổi với bạn đọc"
author: "Đặng Viễn"
issue: 139
month: "9–10"
year: 1984
magazine_pages: "15–16"
lang: vi
permalink: /thtt/139/07-can-them-mot-chu-neu/
---

Trong báo THTT số 107 (tr. 1) có nêu bài toán (bài toán 1) cùng với lời giải sau đây:

## Bài toán 1

*Hãy tìm giá trị lớn nhất và giá trị bé nhất của biểu thức $x^2 + y^2$ với điều kiện:*

$$(x^2 - y^2 + 1)^2 + 4x^2 y^2 - x^2 - y^2 = 0. \tag{1}$$

**Lời giải.** Điều kiện $(1)$ biến đổi được về dạng:

$$(x^2 + y^2)^2 - 3(x^2 + y^2) + 1 + 4x^2 = 0 \tag{2}$$

hay

$$(x^2 + y^2)^2 - 3(x^2 + y^2) + 1 = -4x^2. \tag{3}$$

Đặt $u = x^2 + y^2$. Khi đó, từ $(3)$, ta có:

$$u^2 - 3u + 1 \le 0 \tag{4}$$

hay $(3 - \sqrt{5})/2 \le u \le (3 + \sqrt{5})/2$.

Giá trị lớn nhất của biểu thức $x^2 + y^2$ là $(3 + \sqrt{5})/2$. Giá trị bé nhất của biểu thức $x^2 + y^2$ là $(3 - \sqrt{5})/2$.

---

Thực ra, lời giải mới chỉ kết luận được rằng $\max(x^2 + y^2) = (3 + \sqrt{5})/2$ và $\min(x^2 + y^2) = (3 - \sqrt{5})/2$ **nếu** $x^2 + y^2$ đạt được các giá trị này. Dù là dễ dàng thấy rằng điều đó xảy ra khi $x = 0$, song không nêu điều đó ra vẫn là một thiếu sót.

Bây giờ, ta hãy thử xét khả năng áp dụng của cách giải đó nếu thay đổi đôi chút điều kiện $(1)$, chẳng hạn thay bằng điều kiện $(1')$ sau đây:

$$(x^2 - y^2 + 1)^2 + 4x^2 y^2 - 4x^2 - y^2 - 2 = 0. \tag{1'}$$

Bằng cách biến đổi tương tự như trên, ta sẽ có: $u^2 - 3u - 1 \le 0$.

Nếu tiếp tục giải như trên thì không thích hợp vì ta sẽ thu được một giá trị âm ứng với giá trị nhỏ nhất của $u$. Muốn cho tương ứng với mỗi giá trị của $u$ đều có một giá trị của $x^2 + y^2$ cần thỏa mãn điều kiện $u \ge x^2$. Vì vậy, bằng cách đặt $X = x^2$, ta có hệ mà các bạn có thể giải bằng kiến thức ở lớp $10$ ($8$ cũ) sau đây:

$$\begin{cases} X = -u^2 + 3u + 1, \\ 0 \le X \le u. \end{cases}$$

Để tránh suy luận nhầm rằng từ $u \ge X$ ta có $u$ đạt giá trị nhỏ nhất khi $u = X$, các bạn có thể xét thêm bài toán trên với sự thay thế điều kiện $(1)$ bằng điều kiện $(1'')$ sau đây:

$$(x^2 - y^2 + 1)^2 + 4x^2 y^2 - 6x^2 - y^2 + 2 = 0. \tag{1''}$$

## Bài toán 2

*Cho hình thang $ABCD$ với đáy $AB$ và $DC$. Chứng minh rằng:*

$$AC^2 + BD^2 = AD^2 + BC^2 + 2AB \cdot CD \qquad (9/82\ \text{THTT}).$$

Trong lời giải đó bài báo chỉ nêu trường hợp các hình chiếu $H$ và $H'$ của $A$ và $B$ xuống $CD$ đều ở trong đoạn $CD$. Trong khi đó, có cả thảy $6$ trường hợp khác nhau (các trường hợp $H$ hoặc $H'$ trùng vào $C$ hoặc $D$ đều được coi là nằm trong đoạn $CD$), nghĩa là lời giải chỉ đúng **nếu** xảy ra trường hợp tương ứng với hình đã vẽ. Bây giờ, làm thế nào để giải trọn vẹn bài toán cho cả $5$ trường hợp còn lại nữa? Chắc các bạn đều thấy ngại nếu phải vẽ thêm cho đủ $5$ trường hợp hình vẽ còn lại và tiến hành giải tiếp từng trường hợp một vì đấy quả là một công việc đáng chán. Nhưng, thế thì phải làm thế nào? Bạn đã từng gặp một hệ thức nào đó bao quát mọi trường hợp hình vẽ chưa? Bạn sắp nhớ ra rồi đấy... chính là hệ thức Sa-lơ. Bây giờ, bạn hãy chứng minh hệ thức tổng quát sau đây về bình phương cạnh $AB$ trong tam giác $ABC$ (không cứ ứng với góc $C$ nhọn, tù hay vuông):

$$\overline{AB}^2 = \overline{AC}^2 + \overline{BC}^2 + 2\overline{BC}\cdot\overline{CH}$$

(trong đó $H$ là hình chiếu của đỉnh $A$ xuống cạnh $BC$), rồi áp dụng nó vào việc giải bài toán này.

Ta có:

$$\begin{aligned}
\overline{AC}^2 &= \overline{AD}^2 + \overline{CD}^2 + 2\overline{CD}\cdot\overline{DH}, \\
\overline{BD}^2 &= \overline{BC}^2 + \overline{DC}^2 + 2\overline{DC}\cdot\overline{CH'}.
\end{aligned}$$

Suy ra:

$$\begin{aligned}
\overline{AC}^2 + \overline{BD}^2 &= \overline{AD}^2 + \overline{BC}^2 + 2\overline{DC}(\overline{DC} + \overline{HD} + \overline{CH'}) \\
&= \overline{AD}^2 + \overline{BC}^2 + 2\overline{DC}\cdot\overline{HH'} \qquad (\text{áp dụng hệ thức Sa-lơ vào biểu thức trong ngoặc đơn}) \\
&= \overline{AD}^2 + \overline{BC}^2 + 2\overline{DC}\cdot\overline{AB} \qquad (\text{vì } ABH'H \text{ là một hình chữ nhật}).
\end{aligned}$$

Suy ra $AC^2 + BD^2 = AD^2 + BC^2 + 2AB \cdot CD$ (vì $\overrightarrow{DC}$, $\overrightarrow{AB}$ là hai véctơ song song cùng chiều).

## Bài toán 3

*Có một miếng bìa hình chữ nhật cỡ $18\text{cm} \times 48\text{cm}$. Hỏi phải cắt đi ở $4$ góc $4$ hình vuông bằng nhau với cạnh bằng bao nhiêu để có thể làm thành một cái hộp (không nắp) với thể tích lớn nhất có thể được.*

**Lời giải 1.** Gọi $x$ là cạnh các hình vuông phải cắt đi, ta có thể tích $V$ của cái hộp là:

$$V = x(18 - 2x)(48 - 2x) \quad \text{với } 0 < x < 9, \quad \text{hay } V = \frac{8}{5}\cdot \frac{5x}{2} \cdot (18 - 2x)\left(12 - \frac{x}{2}\right).$$

Vì các thừa số biến đổi $\frac{5x}{2}$, $18 - 2x$ và $12 - \frac{x}{2}$ đều dương và có tổng bằng $30$ không đổi và chúng lại bằng nhau khi $x = 4$ nên $V$ đạt giá trị lớn nhất khi và chỉ khi $x = 4$ (cm) theo định lý 1 (hệ quả của định lý Cô-si) sau đây:

*Định lý 1.* Nếu $n$ số không âm $a_1, a_2, a_3, \dots, a_n$ mà có tổng không đổi thì tích của chúng đạt giá trị lớn nhất khi và chỉ khi chúng bằng nhau.

Chắc các bạn đều cho rằng đây là một lời giải hay vì nó ngắn, gọn. Thế mà vẫn thiếu chặt chẽ đấy! Để làm sáng tỏ điều đó, ta hãy lấy một lời giải khác làm phản ví dụ:

**Lời giải 2.** Ta có

$$V = x(18 - 2x)(48 - 2x) = \frac{1}{4}\cdot 4x(18 - 2x)(48 - 2x) \quad \text{với } 0 < x < 9.$$

Vì các thừa số biến đổi $4x$, $18 - 2x$ và $48 - 2x$ đều dương và có tổng bằng $66$ không đổi, hơn nữa, hai thừa số $18 - 2x$ và $48 - 2x$ luôn luôn không bằng nhau nên theo định lý 1 thì $V$ không bao giờ đạt giá trị lớn nhất (!).

Vì vậy, cần phải thêm một chữ **«nếu»** vào định lý 1 (thiếu chặt chẽ) thành định lý $1'$ sau đây:

*Định lý $1'$.* Nếu $n$ số không âm $a_1, a_2, a_3, \dots, a_n$ mà có tổng không đổi và **nếu có thể xảy ra trường hợp chúng bằng nhau** thì tích của chúng đạt giá trị lớn nhất khi và chỉ khi chúng bằng nhau.

## Bài toán 4

*Cho trước một đường tròn. Chứng minh rằng trong số các tam giác nội tiếp đường tròn đó, tam giác đều có diện tích lớn nhất.*

**Lời giải.** Xét các tam giác nội tiếp đường tròn đó. Vì các tam giác đều bằng nhau nên chúng có một diện tích xác định duy nhất. Do đó, muốn chứng minh «tam giác đều là tam giác có diện tích lớn nhất», ta chỉ việc chứng minh «tam giác có diện tích lớn nhất là tam giác đều». Ta sẽ chứng minh mệnh đề này bằng cách chứng minh mệnh đề phản đảo của nó (tức cũng đẳng giá với nó) sau đây: «mọi tam giác không đều đều không có diện tích lớn nhất». Quả vậy, xét tam giác $ABC$ không đều. Thế thì, nó có ít nhất một cặp cạnh không bằng nhau, chẳng hạn $AB > BC$. Dễ dàng chứng minh rằng diện tích $\triangle ABC$ bé hơn diện tích một trong hai tam giác cân có đáy là $AC$. Bài toán chứng minh xong.

Nhiều bạn rất thích lời giải này vì trong đó đã vận dụng liên tiếp hai cách chứng minh gián tiếp. Thế nhưng, nó vẫn không được chấp nhận vì chứng còn thiếu một chữ **nếu**. Bạn hãy thử nghĩ xem tại sao vậy?

Thường ta vẫn quen xét tập hợp hữu hạn số thực trong đó bao giờ cũng tồn tại ít nhất một số lớn nhất đồng thời ít nhất một số bé nhất. Nhưng điều đó không còn đúng nữa đối với tập hợp vô hạn số thực, chẳng hạn, tập hợp số thực trong nửa đoạn $(0; 3)$ không có số lớn nhất. Ở đây, tập hợp diện tích các tam giác nội tiếp hình tròn đã cho là một tập hợp vô hạn nên cũng chưa khẳng định được rằng nó có số lớn nhất hay không (dựa vào các định lý về tồn tại giới hạn ở lớp $11$, bạn dễ dàng chứng minh rằng có). Cho nên cần phải thêm một chữ **nếu** vào điều đã được chứng minh trong lời giải trên như sau: *«**Nếu** tồn tại ít nhất một tam giác nội tiếp đường tròn đó với diện tích lớn nhất thì tam giác đều chính là tam giác đó».*

Qua các ví dụ trên, các bạn có thể rút ra một vài điều đơn giản sau đây:

1. Cần luôn luôn có ý thức cảnh giác về tính tồn tại của khái niệm toán học mà ta đang sử dụng.
2. Thường các sai lầm về lôgic được xét theo các loại sau đây: sai về luận đề (lời giải bài toán 4), sai về luận cứ (lời giải 1), và sai về luận chứng (các lời giải bài toán 1 và bài toán 2).

Các bạn đi trước hầu như đều có một nhận xét thống nhất như sau: *«Ở phổ thông, điều cần thiết nhất là được rèn luyện cũng như tự rèn luyện về tư duy toán học».* Mong rằng các bạn nhận thấy ở đây một lời khuyên quý báu.
