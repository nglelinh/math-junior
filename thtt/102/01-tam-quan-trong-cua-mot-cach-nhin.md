---
layout: thtt_article
title: "Tầm quan trọng của một cách nhìn"
slug: "01-tam-quan-trong-cua-mot-cach-nhin"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 102
month: "5–6"
year: 1978
magazine_pages: "1–4"
lang: vi
permalink: /thtt/102/01-tam-quan-trong-cua-mot-cach-nhin/
---

Các bạn thân mến!

Chúng ta đã quen với các số thực (bao gồm tất cả các số hữu tỷ và các số vô tỷ) và thường nhìn chúng dưới góc độ «số». Bây giờ ta hãy có cách nhìn mới về các số đó. Các số như $2, 3, \sqrt{2}, \pi, \text{v.v...}$ đem đặt trước một cái gì đó đều có ý nghĩa như một lệnh phải thực hành trên cái đó. Ví dụ $2$ đem đặt trước $3$ có nghĩa là phải lấy $3 + 3$, đem đặt trước $x$ có nghĩa là phải lấy $x + x$, đem đặt trước $\vec{V}$ (ký hiệu một véctơ) có nghĩa là phải lấy một vectơ cùng phương, hướng với $\vec{V}$ và dài gấp hai lần $\vec{V}$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Vectơ V, 2V nằm trên trục Ox và vectơ U trong mặt phẳng Oxy">
  <figcaption>Hình 1</figcaption>
</figure>

Dưới góc độ «lệnh» này thì phép cộng và phép nhân nên hiểu như thế nào? Với hai số thực $a, b$ và với một véctơ $\vec{V}$, ta có:

$$(a + b)\vec{V} = a\vec{V} + b\vec{V}, \qquad (ab)\vec{V} = a(b\vec{V}) = b(a\vec{V}).$$

Vậy:

1. Muốn thực hành lệnh $a + b$ thì ta thi hành riêng rẽ từng lệnh $a$ và $b$ (theo một thứ tự nào cũng được) rồi cộng các kết quả lại.
2. Muốn thực hành lệnh $ab$ thì ta thực hành một trong hai lệnh $a, b$ trước rồi đem lệnh còn lại thi hành đối với kết quả đạt được sau khi đã thi hành xong lệnh thứ nhất.

Đến đây, chắc có bạn đã sốt ruột muốn hỏi: nhưng nhìn dưới góc độ «lệnh» này thì có lợi ích gì? Ta hãy nhìn hình 1. Rõ ràng là lấy bất cứ số thực nào làm lệnh ta cũng không thể thoát khỏi đường thẳng $D$, nghĩa là nếu ta xét mọi vectơ cùng gốc $O$ và xuất phát từ một vectơ $\vec{V}$ nằm trên một đường thẳng $D$ thì dù sao các vectơ $a\vec{V}$ luôn luôn buộc phải nằm trên đường thẳng $D$. Chẳng hạn với các số thực ta không thể nào tìm ra một cái lệnh để từ véctơ $\vec{V}$ thu được vectơ $\vec{U}$ trên hình 1.

Ta muốn thoát khỏi thế giới chật hẹp của đường thẳng $D$ để đi vào vùng vẫy trong thế giới rộng lớn của toàn mặt phẳng. Làm sao bây giờ? Một vectơ như $\vec{V}$ buộc phải nằm trên đường thẳng $D$ và một vectơ như $\vec{U}$ có thể có những vị trí tùy ý trong mặt phẳng thì khác nhau cơ bản ở chỗ nào? Nếu như ta định hướng đường thẳng $D$ thì ta có thể xác định $\vec{V}$ chỉ bằng một số thực thôi, đó là hoành độ $v$ của nó. Còn một véctơ như $\vec{U}$ thì không thể xác định chỉ bằng một số thực, mà phải bằng hai số thực, đó là hoành độ $u$ và tung độ $u'$ của nó (hình 1).

Đem lệnh $a$ thi hành đối với $\vec{V}$ thì điều đó cũng tương đương với việc đem lệnh đó thi hành đối với hoành độ của nó, tức là: đem số thực $a$ nhân với vectơ $\vec{V}$ thì hoành độ $v$ của $\vec{V}$ sẽ được nhân lên với $a$, và ngược lại đem hoành độ $v$ nhân với $a$ thì ta được hoành độ của vectơ $a\vec{V}$. Điều này gợi cho ta ý nghĩ tạo nên những lệnh mới đối với các vectơ trong mặt phẳng bằng cách dùng những lệnh cũ đối với hoành độ và tung độ của chúng. Để cho hướng suy nghĩ này được cụ thể, ta hãy xét thử một trường hợp đặc biệt: Ta muốn tạo nên một cái lệnh có tác dụng là khi đem thi hành đối với một vectơ $\vec{U}$ thì quay nó đi $60^\circ$ thành một vectơ khác $\vec{U}'$ (hình 2). Gọi tọa độ của $\vec{U}$ là $x, y$ và tọa độ của $\vec{U}'$ là $x', y'$. Nếu góc của trục $Ox$ với $\vec{U}$ là $\alpha$ thì:

$$\begin{aligned}
x &= OU \cos\alpha, \\
y &= OU \sin\alpha, \\
x' &= OU' \cos(\alpha + 60^\circ) = OU'\cos\alpha\cos 60^\circ - OU'\sin\alpha\sin 60^\circ, \\
y' &= OU' \sin(\alpha + 60^\circ) = OU'\sin\alpha\cos 60^\circ + OU'\cos\alpha\sin 60^\circ.
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Phép quay vectơ U đi góc 60 độ thành vectơ U'">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $OU' = OU$ (phép quay), nên cuối cùng ta có:

$$\begin{aligned}
x' &= \frac{1}{2}x - \frac{\sqrt{3}}{2}y, \\
y' &= \frac{\sqrt{3}}{2}x + \frac{1}{2}y.
\end{aligned}$$

Ví dụ cụ thể này gợi cho ta ý nghĩ tạo nên những lệnh mới bằng bốn lệnh cũ $a, b, c, d$ tác động lên hoành độ và tung độ của các vectơ:

$$\begin{aligned}
x' &= ax + by, \\
y' &= cx + dy
\end{aligned}$$

(trong ví dụ trên $a = 1/2,\; b = -\sqrt{3}/2,\; c = \sqrt{3}/2,\; d = 1/2$).

Ta sắp xếp bốn số thực $a, b, c, d$ thành một bảng

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix} \qquad \text{và viết} \qquad \vec{U}' = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \vec{U}$$

để chỉ rằng lệnh mới cho bởi bảng $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ biến vectơ $\vec{U}$ thành vectơ $\vec{U}'$.

Người ta gọi một bảng bốn số thực như vậy là một **ma trận**. Như vậy mỗi số thực cho ta một lệnh cũ còn một ma trận cho ta một lệnh mới. Các lệnh cũ giam hãm chúng ta lại trong thế giới chật hẹp của một đường thẳng còn các lệnh mới thì giải phóng cho chúng ta được vùng vẫy trong cả mặt phẳng rộng lớn. Khi nhìn một ma trận cho ta một lệnh mới như trên thì ta phải ghi nhớ rằng: Muốn có hoành độ của vectơ mới (vectơ $\vec{U}'$) thì dùng hai lệnh cũ ở dòng đầu của ma trận còn muốn có tung độ của vectơ mới thì dùng hai lệnh cũ ở dòng thứ hai của ma trận. Trong cả hai trường hợp, lệnh cũ ở bên trái là để thi hành đối với hoành độ của vectơ cũ (vectơ $\vec{U}$) còn lệnh cũ ở bên phải là để thi hành đối với tung độ của vectơ cũ.

Trong các ma trận như trên ta hãy chú ý đến các ma trận dạng $\begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix}$. Một ma trận có dạng này cho ta một lệnh mà khi thi hành đối với một vectơ $\vec{V}$ có tọa độ $(x, y)$ thì sẽ có một vectơ $\vec{V}'$ có tọa độ $(ax, ay)$, tức là vectơ $a\vec{V}$. Vậy lệnh mới cho bởi ma trận nói trên có tác dụng hoàn toàn giống y như tác dụng của lệnh cũ cho bởi số thực $a$. Như vậy các lệnh cũ chẳng qua chỉ là một trường hợp đặc biệt của các lệnh mới. Trên cơ sở đó đứng ở góc độ «lệnh» ta có thể viết:

$$\text{lệnh } \begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix} = \text{lệnh } a, \qquad \text{hay vắn tắt: } \begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix} = a.$$

Ta cũng sẽ xét tổng và tích các lệnh mới giống y như khi xét tổng và tích các lệnh cũ nói ở hai điểm 1) và 2) ở trên.

Giả sử ta có hai ma trận $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ và $\begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix}$.

Chúng cho ta hai lệnh mới mà ta đem thi hành riêng rẽ đối với một vectơ $\vec{V}$ có tọa độ $(x, y)$. Ta được kết quả là hai vectơ $\vec{V}_1(x_1, y_1)$ và $\vec{V}'_1(x'_1, y'_1)$ có tọa độ như sau:

$$\begin{cases} x_1 = ax + by, \\ y_1 = cx + dy, \end{cases} \qquad \begin{cases} x'_1 = a'x + b'y, \\ y'_1 = c'x + d'y. \end{cases}$$

Tổng $\vec{V}_1 + \vec{V}'_1$ của hai vectơ đó là một vectơ $\vec{V}'$ có tọa độ là:

$$\begin{aligned}
x' &= x_1 + x'_1 = (a + a')x + (b + b')y, \\
y' &= y_1 + y'_1 = (c + c')x + (d + d')y.
\end{aligned}$$

Vậy kết quả đạt được cũng giống y như khi ta thi hành đối với vectơ $\vec{V}$ chỉ một lệnh

$$\begin{pmatrix} a + a' & b + b' \\ c + c' & d + d' \end{pmatrix}.$$

Trên cơ sở đó, ta có thể viết:

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix} + \begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix} = \begin{pmatrix} a + a' & b + b' \\ c + c' & d + d' \end{pmatrix}$$

và gọi ma trận ở vế sau là tổng của hai ma trận ở vế đầu, và cũng gọi lệnh ở vế sau là tổng của hai lệnh ở vế đầu.

Nếu ta thi hành lệnh $\begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix}$ trước thì ta được vectơ $\vec{V}'_1$ ở trên và tiếp theo đó ta lại thi hành lệnh $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ đối với $\vec{V}'_1$ thì ta được vectơ $\vec{V}''$ có tọa độ là:

$$\begin{aligned}
x'' &= ax'_1 + by'_1 = a(a'x + b'y) + b(c'x + d'y) = (aa' + bc')x + (ab' + bd')y, \\
y'' &= cx'_1 + dy'_1 = c(a'x + b'y) + d(c'x + d'y) = (ca' + dc')x + (cb' + dd')y.
\end{aligned}$$

Vậy kết quả đạt được cũng giống y như khi ta thi hành đối với $\vec{V}$ chỉ một lệnh $\begin{pmatrix} aa' + bc' & ab' + bd' \\ ca' + dc' & cb' + dd' \end{pmatrix}$, tức là:

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix} \left( \begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix} \vec{V} \right) = \begin{pmatrix} aa' + bc' & ab' + bd' \\ ca' + dc' & cb' + dd' \end{pmatrix} \vec{V}.$$

Vì lẽ đó, ta có thể viết:

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix} = \begin{pmatrix} aa' + bc' & ab' + bd' \\ ca' + dc' & cb' + dd' \end{pmatrix} \tag{1}$$

và gọi ma trận (lệnh) ở vế sau là tích của hai ma trận (lệnh) ở vế trước, lấy theo thứ tự đó. Ở đây, khác với trường hợp các số thực, tích này nói chung không giao hoán. Bạn đọc cứ thử xem, nếu ta thi hành lệnh $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ trước thì ta sẽ đi đến kết quả:

$$\begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix} \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} a'a + b'c & a'b + b'd \\ c'a + d'c & c'b + d'd \end{pmatrix}. \tag{2}$$

Trong thế giới các lệnh mới này xuất hiện rất nhiều điều kỳ lạ không có trong thế giới các lệnh cũ. Sau đây là một vài hiện tượng kỳ lạ đó:

1. Ta gọi $i$ là lệnh $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Áp dụng công thức (1) hoặc (2) ở trên, ta sẽ có:

$$i^2 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} = -1.$$

Đẳng thức $i^2 = -1$ có vẻ bí hiểm này thực ra lại rất dễ hiểu. Bạn đọc dễ nhận thấy rằng lệnh $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ chẳng qua là lệnh «quay $90^\circ$ ngược chiều kim đồng hồ», và đẳng thức $i^2 = -1$ có nghĩa là: quay $90^\circ$ ngược chiều kim đồng hồ liên tiếp hai lần thì tức là quay $180^\circ$. Và bây giờ một phương trình bậc hai không có nghiệm, ví dụ $x^2 + x + 1 = 0$, trở nên có nghiệm:

$$x = \frac{-1 \pm \sqrt{3}\,i}{2}$$

và ý nghĩa các nghiệm đó cũng rất dễ hiểu:

$$-\frac{1}{2} + \frac{\sqrt{3}}{2}i = \begin{pmatrix} -1/2 & 0 \\ 0 & -1/2 \end{pmatrix} + \begin{pmatrix} 0 & -\sqrt{3}/2 \\ \sqrt{3}/2 & 0 \end{pmatrix} = \begin{pmatrix} -1/2 & -\sqrt{3}/2 \\ \sqrt{3}/2 & -1/2 \end{pmatrix}$$

và

$$-\frac{1}{2} - \frac{\sqrt{3}}{2}i = \begin{pmatrix} -1/2 & 0 \\ 0 & -1/2 \end{pmatrix} + \begin{pmatrix} 0 & \sqrt{3}/2 \\ -\sqrt{3}/2 & 0 \end{pmatrix} = \begin{pmatrix} -1/2 & \sqrt{3}/2 \\ -\sqrt{3}/2 & -1/2 \end{pmatrix}.$$

Nếu ta viết phương trình dưới dạng $x^2 + x = -1$ thì ta thấy ngay rằng hai nghiệm trên chính là hai lệnh có tính chất sau đây: đem mỗi lệnh đó thi hành liên tiếp hai lần ($x^2$) đối với bất cứ véctơ nào rồi lấy kết quả cộng với vectơ có được khi chỉ thi hành lệnh đó có một lần thôi ($x$) thì kết quả cuối cùng là được vectơ đối của vectơ lúc đầu.

2. Ta gọi $e$ là lệnh $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Ta có:

$$e^2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = 1.$$

Như vậy, ta thấy rằng trong thế giới này $1$ không phải chỉ có hai căn bậc hai là $+1$ và $-1$ mà còn có những căn bậc hai khác, ví dụ $+e$ và $-e$.

3. Ta gọi $\alpha$ là lệnh $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$. Ta có:

$$\alpha^2 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} = \alpha.$$

Do đó, mọi lũy thừa của $\alpha$ đều bằng $\alpha$. Người ta nói rằng $\alpha$ có tính chất «lũy đẳng».

4. Ta gọi $\varepsilon$ là lệnh $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. Ta có:

$$\varepsilon^2 = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} = 0.$$

Như vậy ta thấy rằng $0$ có những căn bậc hai khác không, ví dụ $\varepsilon$ và $-\varepsilon$. Người ta nói rằng $\varepsilon$ có tính chất «lũy linh».

Những điều trên cũng có vẻ bí hiểm nhưng cũng rất dễ hiểu. Bạn đọc tự mình có thể thấy ngay rằng: $e$ là lệnh sau đây «biến đổi vectơ đã cho bằng phép đối xứng qua phân giác thứ nhất»; $\alpha$ là lệnh sau đây «chiếu vuông góc vectơ đã cho xuống trục $Ox$»; còn $\varepsilon$ là lệnh gì thì xin giữ bí mật để bạn đọc tự tìm lấy. Rõ ràng là một chân trời mới đã mở ra trước mắt các bạn.

Bài học ta cần rút ra ở đây là: nên cố gắng tìm những cách nhìn mới đối với cái cũ. Từ cách nhìn mới hy vọng sẽ có cái mới ra đời. Giữa cái cũ và cái mới này có một mâu thuẫn (đứng ở góc độ cũ mà nhìn: ví dụ số thực và ma trận là khác nhau) và có mặt thống nhất (đứng ở góc mới mà nhìn: lệnh cho bởi một số thực cũng là lệnh cho bởi một ma trận).

*(còn nữa)*
