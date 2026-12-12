---
layout: thtt_article
title: "Sử dụng tính bất biến để giải toán"
slug: 02-su-dung-tinh-bat-bien-de-giai-toan
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Khánh Nguyên (3/29, Phố Đà Nẵng, TP. Hải Phòng)"
issue: 466
month: "04"
year: 2016
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/466/02-su-dung-tinh-bat-bien-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong quá trình giải toán, chúng ta có gặp một lớp các bài toán mà để giải các bài toán đó ta phải phát hiện được quy luật của chúng. Các quy luật đó là nếu ta thực hiện một số thao tác trên các đối tượng thì đến một lúc nào đó sẽ xuất hiện *bất biến* như tính chẵn lẻ, tổng, tích ... của các biến không thay đổi. Chúng ta sẽ làm rõ hơn khái niệm *bất biến* thông qua hệ thống các bài tập sau.

### Bài toán 1
Có một tờ giấy, ta xé nó ra làm năm mảnh. Lại lấy một trong năm mảnh nhỏ xé làm năm mảnh khác, với mỗi mảnh có được ta lại xé làm năm mảnh nhỏ, ... Cứ tiếp tục kéo dài quá trình xé như vậy, hỏi có khi nào ta nhận được $2016$ mảnh giấy hay không? $2017$ mảnh giấy hay không?

**Lời giải.** Khi ta xé một mảnh giấy làm năm mảnh nhỏ thì số mảnh giấy sẽ tăng thêm $4$. Vì lúc đầu có một mảnh giấy nên tại bất cứ thời điểm nào, số mảnh giấy cũng có dạng $4k + 1$ ($k \in \mathbb{N}^*$), biểu thức này chính là *bất biến* trong quá trình xé giấy. Vì $2016$ không có dạng $4k + 1$, nên không thể xé được $2016$ mảnh. Vì $2017 = 504 \cdot 4 + 1$, nên ta sẽ xé được $2017$ mảnh sau lần xé thứ $504$.

### Bài toán 2
Trên bảng viết các số tự nhiên $1, 2, 3, \dots, 2002$. Ta tiến hành trò chơi như sau: Mỗi lần ta xóa hai số rồi thay vào đó một số mới bằng tổng hoặc hiệu của hai số bị xóa. Kéo dài quá trình đó nhiều lần cho đến khi nào trên bảng chỉ còn một số thì dừng lại. Hỏi số cuối cùng có thể là số $0$ hay không?

**Lời giải.** Ta thấy quá trình xóa các số như vậy sẽ cho ta các tình huống sau:

- Nếu xóa một số chẵn và một số lẻ thì sẽ thay bằng một số lẻ, như vậy số các số lẻ không thay đổi.
- Nếu xóa hai số chẵn thay bằng một số chẵn thì số các số lẻ cũng không thay đổi.
- Nếu xóa hai số lẻ sẽ thay bằng một số chẵn thì số các số lẻ giảm đi $2$ số.

Như vậy sau mỗi lần xóa thì số các số lẻ hoặc không đổi, hoặc giảm đi $2$ số. Nghĩa là tại mọi thời điểm thì số các số lẻ không thay đổi tính chẵn lẻ (đây chính là *bất biến* của bài toán). Do lúc đầu trên bảng có $1001$ số lẻ nên số còn lại cuối cùng phải là số lẻ, vậy số còn lại cuối cùng là số khác $0$.

*Qua hai bài toán trên các bạn đã hiểu thêm khái niệm thế nào là "bất biến" của một bài toán. Do đó việc phát hiện ra bất biến của một bài toán là quyết định cho việc giải được bài toán đó. Chúng ta hãy tiếp tục làm quen với các bài toán khác mà việc phát hiện ra bất biến của nó có khó hơn.*

### Bài toán 3
Trên bảng viết $2016$ số, mỗi số chỉ nhận một trong ba giá trị $0, 1$ và $2$. Mỗi lần ta xóa hai số khác nhau (có giá trị khác nhau) và thay vào đó số thứ ba (có giá trị thứ ba). Chứng minh rằng nếu kéo dài quá trình xóa như vậy cho đến khi trên bảng chỉ còn một số thì số còn lại đó không phụ thuộc vào quá trình xóa.

**Lời giải.** Sau mỗi lần xóa như vậy thì số lượng mỗi loại số sẽ giảm đi $1$, hoặc tăng thêm $1$. Nghĩa là sau mỗi lần xóa, số lượng các loại số thay đổi tính chẵn lẻ của chúng. Vì cuối cùng trên bảng chỉ còn lại một số, nghĩa là hai trong các số $0, 1, 2$ có số lượng bằng không, còn số thứ ba có số lượng bằng một. Nghĩa là lúc đầu trong ba số $0, 1, 2$ phải có hai số có số lượng cùng tính chẵn lẻ và khác tính chẵn lẻ với số còn lại (đây là *bất biến* của bài toán). Do đó nếu cuối cùng còn lại một số trên bảng thì đó là số mà lúc đầu có số lượng khác tính chẵn lẻ với hai loại số còn lại (không phụ thuộc vào thứ tự thực hiện cách xóa).

### Bài toán 4
Trên bảng ta viết ba số nguyên. Ta thực hiện thao tác sau: Xóa đi một số và viết vào đó tổng hai số còn lại trừ đi $1$. Lặp lại thao tác đó nhiều lần, cuối cùng ta nhận được ba số $19, 1945, 2015$. Hỏi với thao tác đó thì các số đầu tiên ta có thể bắt đầu từ các số $2, 2, 2$ được không?

**Lời giải.** Giả sử lúc đầu ta có ba số $2, 2, 2$ thì sau bước đầu tiên ta nhận được ba số $2, 2, 3$ gồm hai số chẵn và một số lẻ. Từ bước thứ hai trở đi ta luôn nhận được ba số mà trong đó luôn có hai số chẵn và một số lẻ, dù bắt đầu từ bất cứ số nào (vì tổng hai số chẵn trừ $1$ là một số lẻ, tổng của một số chẵn với một số lẻ trừ $1$ là số chẵn) và đây chính là *bất biến* của bài toán. Do kết quả cuối cùng là ba số lẻ nên ta không thể nhận được ba số $19, 1945, 2015$ bắt đầu từ ba số $2$.

### Bài toán 5
Có ba đống sỏi với số lượng viên tương ứng là $10, 15, 20$. Mỗi lần ta chọn hai đống bất kì rồi chuyển từ mỗi đống đó một viên sang đống thứ ba. Cứ làm như vậy một số lần, hỏi có thể nhận được ba đống sỏi có số viên bằng nhau không (mỗi đống có $15$ viên)?

**Lời giải.** Ta thấy khi đem chia số lượng sỏi lúc đầu trong ba đống cho $3$, ta được ba số dư $1, 0, 2$. Sau mỗi lần thực hiện theo yêu cầu đầu bài thì dễ thấy dư trong phép chia số viên của ba đống sỏi cho $3$ vẫn là các số $0, 1, 2$ (*bất biến*). Điều này chứng tỏ không thể thực hiện được yêu cầu đầu bài để được ba đống sỏi có số viên bằng nhau.

### Bài toán 6
Trên bảng ta viết $100$ dấu cộng và $115$ dấu trừ. Ta thực hiện thao tác sau: Mỗi lần xóa hai dấu và thay vào đó dấu cộng nếu hai dấu bị xóa giống nhau, còn thay vào dấu trừ nếu hai dấu bị xóa khác nhau. Hỏi dấu còn lại cuối cùng trên bảng là dấu gì?

**Lời giải.** Nếu ta coi thao tác "xóa" như là phép tính nhân các số âm, số dương thì ta có bảng sau: $(+)\cdot(+) = (+)$, $(-)\cdot(-) = (+)$, $(+)\cdot(-) = (-)$, $(-)\cdot(+) = (-)$. Như vậy sau mỗi lần xóa thì số dấu trừ không đổi hoặc giảm đi $2$, nghĩa là số dấu trừ không thay đổi tính chẵn lẻ của nó (*bất biến*). Vì lúc đầu số dấu trừ là lẻ nên cuối cùng phải còn lại dấu trừ.

### Bài toán 7
Trên một cây "thần" mọc $25$ quả chuối và $30$ quả cam. Mỗi ngày người chủ hái đi hai quả và sau đó cây lại mọc ra một quả mới theo quy luật: Nếu người chủ hái hai quả giống nhau thì quả mới là cam, còn nếu hai quả được hái khác nhau thì quả mới là chuối. Hỏi quả còn lại cuối cùng trên cây là quả gì?

**Lời giải.** Lý luận giống bài trên ta thấy số quả chuối trên cây luôn là số lẻ. Vậy quả cuối cùng trên cây là quả chuối.

### Bài toán 8
Cho ba số $2,\ 1 + \sqrt{2},\ 1 - \sqrt{2}$. Sau mỗi bước ta thay cả ba số, mỗi số bằng trung bình cộng của hai số kia. Hỏi có thể sau một số bước nào đó ta sẽ nhận được ba số $1,\ 2 + \sqrt{2},\ 2 - \sqrt{2}$ hay không?

**Lời giải.** Dễ thấy với thao tác đã cho trong đề bài thì sau mỗi bước tổng của ba số luôn không đổi (bằng $4$), mà tổng ba số cuối bằng $5$, nên câu trả lời là không thể.

### Bài toán 9
Có ba con châu chấu ở tại ba đỉnh của một hình vuông. Mỗi con đều có thể nhảy qua một trong hai con còn lại đến vị trí mới đối xứng với vị trí ban đầu của nó qua vị trí của con bị nhảy qua. Hỏi có con nào sau một số lần nhảy sẽ đến vị trí đỉnh thứ tư của hình vuông hay không?

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-02-bai9-chau-chau.svg' | relative_url }}" alt="Hệ tọa độ hình vuông ABCD trong Bài toán 9">
</figure>

Giả sử ba con châu chấu lúc đầu ở tại ba đỉnh $A, B, C$ của hình vuông $ABCD$. Ta đưa vào một hệ tọa độ $Oxy$ với các tọa độ như hình vẽ. Với mỗi cú nhảy theo quy ước của đề bài thì mỗi tọa độ (gồm hoành độ và tung độ) của châu chấu sẽ được tăng lên hoặc giảm đi $2$ đơn vị. Như vậy tính chẵn lẻ của mỗi tọa độ luôn được bảo toàn (*bất biến*). Do đó không thể có con châu chấu nào nhảy được vào đỉnh $D(1; 1)$ (có hoành độ và tung độ đều lẻ).

### Bài toán 10
Cho $2n + 1$ số tự nhiên thỏa mãn: Từ $2n$ số bất kì trong các số đó luôn có thể chia được thành hai nhóm (mỗi nhóm có $n$ số) có tổng bằng nhau. Chứng minh rằng tất cả $2n + 1$ số đó bằng nhau.

**Lời giải.** Giả sử $2n + 1$ số đó là

$$a_1 \le a_2 \le a_3 \le \dots \le a_{2n+1} \qquad (1).$$

- Từ đề bài suy ra tổng của $2n$ số bất kì luôn chẵn, nên cả $2n + 1$ số đó có cùng tính chẵn lẻ.
- Vì dãy $(1)$ thỏa mãn đầu bài nên dãy sau cũng thỏa mãn đầu bài:

$$0 = a_1 - a_1 \le a_2 - a_1 \le a_3 - a_1 \le \dots \le a_{2n+1} - a_1 \qquad (2).$$

Suy ra các số của dãy $(2)$ cũng cùng tính chẵn lẻ, mà trong dãy này có số $0$ nên tất cả các số của dãy $(2)$ đều chẵn.

- Đem chia tất cả các số của dãy $(2)$ cho $2$, ta được dãy mới:

$$0 = b_1 \le b_2 \le b_3 \le \dots \le b_{2n+1} \qquad (3)$$

cũng thỏa mãn đầu bài.

Do đó lí luận như trên ta cũng có tất cả các số của dãy $(3)$ đều là số chẵn (đây chính là bất biến của bài toán).

- Lại đem các số của dãy $(3)$ chia cho $2$ ta được dãy mới:

$$0 = c_1 \le c_2 \le c_3 \le \dots \le c_{2n+1} \qquad (4)$$

cũng thỏa mãn đầu bài và cũng gồm toàn số chẵn. Lại đem các số của dãy $(4)$ chia cho $2$, ...

Rõ ràng quá trình này kéo dài vô hạn, nghĩa là các số của dãy $(2)$ luôn chia hết cho $2^n$ với mọi số tự nhiên $n$. Điều này chỉ xảy ra với tất cả các số của dãy $(2)$ đều bằng $0$. Từ đó suy ra điều phải chứng minh.

### Bài toán 11
Trong một bảng ô vuông kích thước $100 \times 100$ ta điền vào mỗi ô một dấu $(+)$. Ta tiến hành biến đổi như sau: Mỗi lần ta đổi dấu tất cả các ô trong cùng một hàng hoặc trong cùng một cột (dấu $(+)$ thành $(-)$, và dấu $(-)$ thì thành $(+)$). Hỏi sau một số hữu hạn bước biến đổi như trên, liệu trên bảng có đúng $2016$ dấu trừ hay không?

**Lời giải.** Giả sử sau một số bước biến đổi, trên bảng có đúng $2016$ dấu trừ. Giả sử ở hàng thứ $i$ ta đã đổi dấu $x_i$ lần, còn ở cột thứ $j$ ta đã đổi dấu $y_j$ lần. Như vậy dấu ở ô $(i; j)$ đã thay đổi $x_i + y_j$ lần. Suy ra tại ô này có dấu $(-)$ khi và chỉ khi $x_i + y_j$ là số lẻ. Gọi $p$ là số các số lẻ giữa các số $x_i$, $q$ là số các số lẻ giữa các số $y_j$. Khi đó tổng số dấu $(-)$ trong bảng sẽ là

$$p(100 - q) + (100 - p)q = 100p + 100q - 2pq,$$

do đó ta nhận được đẳng thức

$$100p + 100q - 2pq = 2016 \Leftrightarrow (p - 50)(q - 50) = 1492 = 12 \cdot 131. \qquad (*)$$

Vì $131$ là số nguyên tố nên một trong hai số $p - 50$ hoặc $q - 50$ phải chia hết cho $131$.

Giả sử $p - 50 \vdots 131$, nhưng $-50 \le p - 50 \le 50$, nên suy ra $p - 50 = 0$, điều này trái với $(*)$. Vậy không thể thực hiện được theo yêu cầu đầu bài.

## Bài tập

1. Trên bảng viết một số dấu $(+)$ và một số dấu $(-)$. Mỗi lần ta xóa đi hai dấu bất kì và thay vào đó dấu $(+)$ nếu hai dấu bị xóa cùng loại, còn dấu $(-)$ nếu hai dấu bị xóa khác loại. Chứng minh rằng nếu cuối cùng còn lại một dấu thì dấu đó không phụ thuộc vào quá trình xóa.
2. Trên bảng viết các số $1, 2, 3, \dots, 2016$. Mỗi lần xóa hai số bất kì và thay vào đó số dư trong phép chia tổng hai số đó cho $13$. Cứ làm như vậy đến khi nào trên bảng chỉ còn một số. Hỏi số còn lại có thể là những số nào?
3. Trên bảng viết $1975$ chữ $a$, $2001$ chữ $b$, $2015$ chữ $c$. Mỗi lần xóa đi hai chữ khác nhau rồi thay vào đó hai chữ của loại thứ ba (ví dụ nếu xóa hai chữ $a$ và $b$ thì thay bằng hai chữ $c$ và $c$). Hỏi cứ xóa như vậy thì cuối cùng trên bảng có thể chỉ còn lại một loại chữ được không? *(Gợi ý: Giải giống bài toán 5)*
4. Cho ba số $2,\ 1 + \sqrt{2},\ 1 - \sqrt{2}$. Sau mỗi bước ta thay hai số $a$ và $b$ (là hai số trong ba số đang có) bằng $\dfrac{a+b}{\sqrt{2}}$ và $\dfrac{|a-b|}{\sqrt{2}}$. Hỏi sau một số bước thay thế ta có thể nhận được ba số $1,\ \sqrt{2},\ \dfrac{1}{\sqrt{2}}$ hay không? *(Gợi ý: Xét tổng các bình phương của ba số)*
5. Trong một cái hộp có $15$ quả cầu xanh, trong một hộp khác có $12$ quả cầu đỏ. Có hai người chơi, mỗi lượt đi họ phải lấy đi $3$ quả cầu xanh hoặc $2$ quả cầu đỏ. Người thắng cuộc là người lấy được những quả cầu cuối cùng. Hỏi người thứ nhất phải chơi như thế nào để luôn giành phần thắng?
6. Trên một hàng ngang có viết $2016$ dấu $(+)$. Hai người chơi lần lượt thay một dấu $(+)$ bằng một trong các số $1, 2, 3, 4, 5, 6$. Người chơi thứ hai sẽ thắng nếu số nhận được cuối cùng (gồm $2016$ chữ số) chia hết cho $9$. Chứng minh rằng người chơi thứ hai luôn thắng. *(Gợi ý: Nếu người thứ nhất viết số $a$ thì người thứ hai viết số $7 - a$).*
7. Cho bảng ô vuông kích thước $5 \times m$ được lát kín bằng những quân bài kích thước $1 \times 2$, trên mỗi quân bài được viết hai số $1, -1$. Biết rằng tích các số trong một hàng hoặc một cột của bảng đều dương. Chứng minh rằng $m \vdots 4$.
8. Cho bảng số

$$\begin{array}{cccc}
1, & 2, & 3, & \dots,\ 10 \\
11, & 12, & 13, & \dots,\ 20 \\
21, & 22, & 23, & \dots,\ 30 \\
\multicolumn{4}{c}{\dots\dots\dots\dots\dots\dots\dots\dots} \\
91, & 92, & 93, & \dots,\ 100
\end{array}$$

Trong mỗi hàng và mỗi cột ta viết dấu trừ $(-)$ vào đúng $5$ số bất kì. Chứng minh rằng ở bảng mới nhận được có tổng các số bằng $0$.
