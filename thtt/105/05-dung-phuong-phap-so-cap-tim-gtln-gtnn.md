---
layout: thtt_article
title: "Dùng phương pháp sơ cấp để tìm điều kiện cho hàm số có giá trị lớn nhất hay giá trị nhỏ nhất trên một đoạn"
slug: "05-dung-phuong-phap-so-cap-tim-gtln-gtnn"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Quốc Trinh"
issue: 105
month: "11–12"
year: 1978
magazine_pages: "10–13"
lang: vi
permalink: /thtt/105/05-dung-phuong-phap-so-cap-tim-gtln-gtnn/
---

Trong toán học thường chúng ta phải giải những bài toán tìm điều kiện để một hàm nào đó có giá trị nhỏ nhất hay giá trị lớn nhất trên một đoạn cũng như thực tiễn đời sống và sản xuất thường yêu cầu chúng ta, chẳng hạn, tìm điều kiện để dùng ít nguyên vật liệu nhất, để giá thành hàng hóa thấp nhất, để tốn ít công sức nhất, để đạt nhiều sản phẩm nhất với một số nguyên liệu nhất định... khi sản xuất...

Bài báo này nhằm trình bày điều kiện để hàm số có giá trị lớn nhất, có giá trị nhỏ nhất trên một đoạn, mà các bạn học sinh lớp tám có thể hiểu được, và vận dụng phương pháp sơ cấp đó giải một số bài toán thực tiễn.

## 1. Một vài định lý về điều kiện để tích các thừa số dương, biến thiên có giá trị lớn nhất khi tổng các thừa số không đổi

**Định lý 1.** *Trường hợp tích có hai thừa số dương mà tổng của chúng không đổi.*

Tích của hai thừa số dương và biến thiên mà tổng của chúng không đổi sẽ lớn nhất khi hai thừa số đó bằng nhau.

*Chứng minh.* Giả sử $x, y$ là hai số dương và biến thiên nhưng $x + y = a$ không đổi.

Ta có $4xy = (x + y)^2 - (x - y)^2 = a^2 - (x - y)^2$.

Vì $x$ và $y$ đều dương nên tích $xy$ sẽ có giá trị lớn nhất khi $(x - y)^2$ nhỏ nhất tức là khi $x - y = 0$ hay $x = y$.

**Bài toán 1.** Người ta có sẵn vật liệu đủ để rào $l$ mét vườn. Đám đất được dùng một phần làm vườn đã sẵn một phía có tường rào rồi. Hỏi khi tận dụng bức tường đó thì nên chọn kích thước của cái vườn hình chữ nhật như thế nào để, với vật liệu đã có, rào được mảnh vườn có diện tích lớn nhất.

*Lời giải.* Giả sử mảnh vườn cần rào là hình chữ nhật $ABCD$. Cạnh $AD$ đã có tường rào sẵn.

Đặt $AB = DC = y,\; BC = AD = x$ thì chiều dài phải rào là: $x + 2y = l$.

Diện tích mảnh vườn là: $S = xy = (l - 2y)y$.

$S$ lớn nhất khi tích $(l - 2y)y$ lớn nhất tức cũng là khi $2S = (l - 2y)2y$ lớn nhất, mà $l - 2y > 0,\; 2y > 0$ và $(l - 2y) + 2y = l$ không đổi, nên theo định lý 1 ta suy ra $2S$ lớn nhất và $S$ lớn nhất khi $2y = l - 2y$ hay $y = l/4$ và $x = l - 2y = l/2$ tức khi $x = 2y$, nghĩa là chiều dài của vườn phải gấp đôi chiều rộng của vườn.

Dựa vào định lý 1 ta chứng minh thêm được định lý sau đây:

**Định lý 2.** *Trường hợp tích có nhiều thừa số dương mà tổng của chúng không đổi.*

Tích của nhiều thừa số dương và biến thiên mà tổng của chúng không đổi sẽ lớn nhất khi các thừa số đó bằng nhau.

**Bài toán 2.** Với một miếng tôn hình chữ nhật có chiều rộng $l$ mét, người ta muốn làm một máng nước (hở ở trên và gập theo các đường thẳng không liền nét như ở hình 1) có thiết diện thẳng là hình thang cân (hình 2). Hỏi phải chọn kích thước của thiết diện thẳng đó như thế nào để thiết diện thẳng đó lớn nhất?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Miếng tôn hình chữ nhật chiều rộng l với hai đường gập nét đứt">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Thiết diện thẳng hình thang cân PRSQ của máng nước">
  <figcaption>Hình 2</figcaption>
</figure>

*Lời giải.* Đặt các cạnh bên của thiết diện thẳng $PRSQ$ của máng là $x$ và đáy nhỏ của hình thang cân ấy là $y$, hiệu $PQ - RS = 2z$ (hình 2).

Theo giả thiết thì $2x + y = l$. Thiết diện thẳng có diện tích bằng:

$$S = \frac{[(y + 2z) + y]\sqrt{x^2 - z^2}}{2} = \sqrt{(y + z)^2(x^2 - z^2)}. \tag{1}$$

Bài toán quy về việc chọn $x, y, z$ (đều dương) sao cho $S$ có giá trị lớn nhất.

Từ (1) ta suy ra:

$$S^2 = (y + z)^2(x^2 - z^2) = (y + z)^2(x + z)(x - z).$$

$S$ có giá trị lớn nhất khi $S^2$ có giá trị lớn nhất hay khi $3S^2$ có giá trị lớn nhất, mà

$$3S^2 = (y + z)(y + z)(x + z)(3x - 3z).$$

Các thừa số của vế phải đều dương và có tổng là:

$$y + z + y + z + x + z + 3x - 3z = 2y + 4x = 2l,$$

mà $l$ không đổi nên $2l$ không đổi.

Vậy theo định lý 2 thì $3S^2$ lớn nhất (nên $S$ cũng lớn nhất) khi

$$\begin{aligned}
y + z &= x + z, \tag{a} \\
x + z &= 3x - 3z. \tag{b}
\end{aligned}$$

Từ (a) ta suy ra $y = x$, mà $2x + y = l$ theo giả thiết nên $y = x = l/3$.

Từ (b) ta suy ra $z = x/2 = l/6$.

Vậy $z$ bằng nửa cạnh huyền trong tam giác vuông $PMR$ nên $\widehat{PRM} = 30^\circ$.

Thiết diện thẳng của máng lớn nhất khi hai cạnh bên của thiết diện thẳng và cạnh đáy nhỏ của thiết diện thẳng bằng nhau và cạnh bên tạo thành với cạnh đáy nhỏ góc $120^\circ$.

**Định lý 3.** *Trường hợp tích gồm các thừa số là các lũy thừa mà tổng các cơ số (đều dương) của các lũy thừa không đổi.*

Nếu tổng của $n$ số dương $x_1, x_2, \dots, x_n$ bằng một giá trị dương $S$ không đổi thì tích

$$P = x_1^{m_1} x_2^{m_2} \dots x_n^{m_n}$$

có giá trị lớn nhất khi:

$$\frac{x_1}{m_1} = \frac{x_2}{m_2} = \dots = \frac{x_n}{m_n},$$

trong đó $m_1, m_2, \dots, m_n$ là những số hữu tỉ dương cho trước.

*Chứng minh.* Trước hết ta chứng minh định lý với trường hợp $m_1, m_2, \dots, m_n$ là những số tự nhiên.

Tích $P$ có giá trị lớn nhất khi tích $Q$ sau đây có giá trị lớn nhất:

$$Q = \left(\frac{x_1}{m_1}\right)^{m_1} \cdot \left(\frac{x_2}{m_2}\right)^{m_2} \cdots \left(\frac{x_n}{m_n}\right)^{m_n}.$$

Ta có tổng các thừa số của $Q$ bằng $S$ không đổi nên theo định lý 2 thì $Q$ lớn nhất khi

$$\frac{x_1}{m_1} = \frac{x_2}{m_2} = \dots = \frac{x_n}{m_n}.$$

Đó cũng là điều kiện cho $P$ lớn nhất khi $x_1 + x_2 + \dots + x_n = S$.

Bạn đọc chứng minh tiếp trường hợp $m_1, m_2, \dots, m_n$ là những phân số.

**Bài toán 3.** Với một miếng kẽm hình tròn người ta muốn làm một cái phễu mặt nón bằng cách cắt bớt một quạt tròn từ miếng kẽm tròn (hình 3 và 4). Hỏi cung của quạt tròn bị cắt đi phải là bao nhiêu độ để phễu có thể tích lớn nhất.

*Lời giải.* Đặt cung quạt tròn giữ lại để làm phễu là $x$, bán kính miếng kẽm là $R$, bán kính miệng phễu là $r$ và chiều cao của phễu là $h$ thì:

$$2\pi r = x \quad \text{nên} \quad r = \frac{x}{2\pi},$$

$$h = \sqrt{R^2 - r^2} = \sqrt{R^2 - \frac{x^2}{4\pi^2}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Miếng kẽm hình tròn bán kính R cắt bỏ một quạt tròn">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4: Cái phễu hình nón bán kính miệng r, chiều cao h, đường sinh R">
  <figcaption>Hình 4</figcaption>
</figure>

Thể tích của phễu là:

$$V = \frac{\pi}{3}r^2 h = \frac{\pi}{3}\left(\frac{x}{2\pi}\right)^2 \sqrt{R^2 - \frac{x^2}{4\pi^2}}.$$

Giá trị $V$ sẽ lớn nhất khi $(x/2\pi)^2\sqrt{R^2 - x^2/(4\pi^2)}$ lớn nhất cũng như khi

$$T = \left(\frac{x}{2\pi}\right)^4 \left(R^2 - \frac{x^2}{4\pi^2}\right)$$

lớn nhất. Hai thừa số ở vế phải trên đều dương và

$$\left(\frac{x}{2\pi}\right)^2 + \left[R^2 - \left(\frac{x}{2\pi}\right)^2\right] = R^2 \text{ không đổi.}$$

Nên theo định lý 3 thì $T$ lớn nhất (nên $V$ cũng lớn nhất) khi:

$$\left(\frac{x}{2\pi}\right)^2 : \left[R^2 - \left(\frac{x}{2\pi}\right)^2\right] = 2 : 1.$$

Từ đó:

$$\left(\frac{x}{2\pi}\right)^2 = 2R^2 - 2\left(\frac{x}{2\pi}\right)^2 \quad \text{hay} \quad 3\left(\frac{x}{2\pi}\right)^2 = 2R^2,$$

tức $x \approx 5{,}13\,R$ *(ghi chú: $\dfrac{2\pi\sqrt{6}}{3} \approx 5{,}13$, bản in cũ ghi nhầm $3{,}15R$ nhưng góc tính ra ở dòng dưới là chính xác)*.

Tính ra thì góc ở tâm ứng với quạt tròn giữ lại làm phễu xấp xỉ $295^\circ$ nên góc ở tâm của quạt tròn cắt đi xấp xỉ $65^\circ$ thì phễu có thể tích lớn nhất.

## 2. Một vài định lý về điều kiện để tổng các số hạng biến thiên và dương có giá trị nhỏ nhất khi tích của chúng không đổi

Đề nghị bạn đọc tự chứng minh các định lý sau đây, và dựa vào đó giải các bài toán đề ra:

**Định lý 4.** *Trường hợp tổng có hai số hạng dương mà tích của chúng không đổi.*

Tổng của hai số hạng biến thiên và dương mà tích của chúng không đổi sẽ nhỏ nhất khi hai số hạng đó bằng nhau.

**Bài toán 4.** Một nhà gạch bị đổ còn lại một bức tường mà chiều dài là $12$ mét. Người ta muốn xây lại nhà mới với diện tích nền bên trong nhà $112\text{ m}^2$ và tận dụng bức tường cũ còn lại nhưng bức tường cũ cũng phải được sửa (phần thì bị phá để lấy vật liệu xây dựng lại, phần thì được sửa sang thêm).

1. Tiền sửa sang thêm bức tường cũ tính theo mỗi mét dài bằng $25\%$ tiền xây một mét dài tường mới với vật liệu mới.
2. Tiền phá bức tường cũ cộng với tiền xây tường mới với vật liệu của tường cũ tính theo mét dài bằng $50\%$ tiền xây dựng một mét dài tường mới với vật liệu mới.

Trong các điều kiện đó, phải sử dụng bức tường cũ như thế nào để việc xây hoàn thành cả bốn bức tường của nhà là rẻ nhất?

**Định lý 5.** *Trường hợp tổng gồm nhiều số hạng dương mà tích các số hạng không đổi.*

Tổng của nhiều số hạng dương mà tích của chúng không đổi sẽ nhỏ nhất khi các số hạng ấy bằng nhau.

**Định lý 6.** *Trường hợp tổng gồm nhiều số hạng dương mà tích các lũy thừa có các cơ số là các số hạng đó không đổi.*

Nếu có $n$ số dương $x_1, x_2, \dots, x_n$ và tích các lũy thừa $x_1^{m_1} x_2^{m_2} \dots x_n^{m_n}$ không đổi, trong đó $m_1, m_2, \dots, m_n$ là những số hữu tỉ dương cho trước, thì tổng $x_1 + x_2 + \dots + x_n$ có giá trị nhỏ nhất khi $x_1/m_1 = x_2/m_2 = \dots = x_n/m_n$.

**Bài toán 5.** Người ta muốn sản xuất vung có mặt nón đậy được thể tích $\pi a^3 / 3$. Với điều kiện nào của mặt nón thì việc sản xuất loại vung ấy tốn ít nguyên liệu nhất?
