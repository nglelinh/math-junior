---
layout: thtt_article
title: "Số hữu tỉ và số vô tỉ"
slug: "03-so-huu-ti-va-so-vo-ti"
section: "Lịch sử toán học"
author: "Phùng Hồ Hải (Viện Toán học Việt Nam)"
issue: 374
month: "08"
year: 2008
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/374/03-so-huu-ti-va-so-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/banner-lich-su-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

Các số $1, 2, 3, \dots$ được dùng để đếm cũng như để chỉ số lượng, chẳng hạn: "Người thứ 41" hay "Alibaba và 40 tên cướp". Các số này xuất hiện một cách tự nhiên nên được gọi là *số tự nhiên* (Số $0$ không xuất hiện *một cách tự nhiên*, ta không nói "Tôi có 0 quả cam" mà nói "Tôi không có cam"!). Chú ý rằng trong thực tế, các số luôn đi cùng với một đại lượng nào đó (5 người, 6 quả cam...). Bản thân các số không tồn tại trong thực tế mà chỉ có trong suy nghĩ của chúng ta.

Trong các phép đo đạc, các số tự nhiên không đáp ứng được đủ yêu cầu. Để thực hiện phép đo độ dài người ta phải lấy một độ dài nào đó làm chuẩn (1 mét là độ dài của một cây thước kim loại hiện vẫn còn được lưu giữ trong một Viện Bảo tàng ở Paris, Pháp). Không mấy khi một độ dài ta đo lại dài gấp một số nguyên lần độ dài đơn vị. Vì vậy để đo chính xác người ta chia (đều) độ dài đơn vị ra các phần nhỏ và so sánh xem độ dài cần phải đo dài gấp mấy lần độ dài của một phần nhỏ. Độ dài đơn vị được chia càng nhỏ thì việc đo đạc càng chính xác. Giả sử một độ dài nào đó được tính chính xác bằng phương pháp này, khi đó ta có thể dùng một *phân số* để biểu diễn độ dài đó. Thí dụ, nếu ta chia đơn vị ra $m$ phần nhỏ (bằng nhau) còn độ dài của đoạn $AB$ gấp $n$ lần độ dài của một phần nhỏ thì $AB$ sẽ có độ dài $\dfrac{n}{m}$. Từ đó xuất hiện tên gọi *số hữu tỉ*.

### 1. Hệ thập phân

Phát minh ra số $0$ thuộc về người Ấn Độ (đến tận thế kỉ XIII người Châu Âu mới biết đến nó). Với phát minh này tất cả các số tự nhiên đều có thể biểu diễn được qua 10 chữ số $0, 1, 2, \dots, 9$. Tuy nhiên cách biểu diễn này không thật sự hiệu quả đối với số hữu tỉ (chẳng hạn ta không biểu diễn chính xác được đoạn thẳng có độ dài $\dfrac{1}{3}$). Tuy nhiên, như đã nói ở trên, nếu ta chia càng nhỏ thì việc tính toán của ta càng chính xác, chẳng hạn số $\dfrac{1}{3}$ có thể biểu diễn trong hệ thập phân bằng các số $0{,}333\dots 3$ với độ chính xác tùy ý.

Giả thiết rằng ta xây dựng được một dãy vô hạn các chữ số $a_1, a_2, \dots, a_n, \dots$ sao cho với mọi $n > 1$, số $0{,}\overline{a_1a_2\dots a_n}$ xấp xỉ phân số $\dfrac{m}{n}$ với sai số không quá $10^{-n}$, khi đó ta nói: *số thập phân vô hạn* $0{,}a_1a_2\dots a_n\dots$ biểu diễn số hữu tỉ $\dfrac{m}{n}$. Chẳng hạn trong thí dụ trên ta có $\dfrac{1}{3} = 0{,}3333\dots$

Câu hỏi đặt ra là liệu có thể biết biểu diễn thập phân chính xác của một số hữu tỉ bất kì không? Câu trả lời là có. Thực ra, như ta thấy trong thí dụ trên, các chữ số xuất hiện trong biểu diễn thập phân vô hạn của một số hữu tỉ bất kì không xuất hiện một cách tùy ý mà chúng xuất hiện một cách tuần hoàn (bắt đầu từ một lúc nào đó trở đi).

### 2. Định lí nhỏ Fermat và số thập phân vô hạn tuần hoàn

Nhà toán học Pháp P. Fermat (1601 – 1665) khẳng định rằng *(Định lí nhỏ Fermat)*: $p$ là ước của $(n^p - n)$ với $p$ là số nguyên tố và $n$ là số nguyên dương bất kì. Nếu $p$ không là ước của $n$ thì $p$ là ước của $n^{p-1} - 1$.

Nhà toán học Thụy Sĩ L. Euler (1707 – 1783) đã mở rộng định lí của Fermat như sau: *Cho $n$ là một số tự nhiên lớn hơn $1$. Gọi $\varphi(n)$ là số các số nguyên dương nhỏ hơn $n$ và nguyên tố cùng nhau với $n$. Khi đó với mọi số nguyên $a$ nguyên tố cùng nhau với $n$ ta có $n$ là ước của $a^{\varphi(n)} - 1$.*

Bằng cách nhân phân số $\dfrac{m}{n}$ với một lũy thừa của $10$ và rút gọn ta có thể giả thiết $n$ và $10$ nguyên tố cùng nhau. Theo định lí nhỏ Fermat (mở rộng Euler), $n$ là ước của $10^{\varphi(n)} - 1$. Từ đó ta có $\dfrac{m}{n} = \dfrac{p}{999\dots 9}$.

Dễ thấy biểu diễn thập phân của phân số $\dfrac{p}{999\dots 9}$, với $p < 999\dots 9$ có chu kì là chính $p$ (bổ sung thêm một số số $0$ cần thiết để chu kì có độ dài là $\varphi(n)$). Chẳng hạn

$$\frac{2004}{99999} = 0{,}(02004) = 0{,}0200402004\dots$$

**Chú ý.** $\varphi(n)$ có thể không là độ dài của chu kì ngắn nhất của phân số $\dfrac{m}{n}$. Có thể chứng minh tính tuần hoàn của một số hữu tỉ bằng nguyên lí Dirichlet, tuy nhiên phép chứng minh này không cho ta thông tin về chu kì của biểu diễn.

Chính nhờ tính tuần hoàn trong biểu diễn thập phân của một số hữu tỉ mà ta biết được chính xác biểu diễn thập phân của nó. Ngược lại, dễ thấy rằng một số thập phân vô hạn tuần hoàn xác định một số hữu tỉ.

### 3. Định lí Pythagore và sự tồn tại của số vô tỉ

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/portrait-pythagore.webp' | relative_url }}" alt="Chân dung Pythagore">
  <figcaption>Pythagore</figcaption>
</figure>

Định lí Pythagore là một trong những định lí quan trọng nhất của toán học cổ đại. Nhờ định lí này người ta biết được số $\sqrt{2}$ (hằng số Pythagore) là một số vô tỉ.

Từ mục 2 suy ra biểu diễn thập phân của $\sqrt{2}$ là vô hạn không tuần hoàn, vì vậy không thể biết được toàn bộ biểu diễn thập phân của nó. Ý tưởng chứng minh $\sqrt{2}$ là số vô tỉ (phản chứng) có thể được dùng trong chứng minh nhiều số khác là số vô tỉ, đặc biệt là trong chứng minh mệnh đề sau:

*Giả sử phương trình $x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n = 0$ với các hệ số nguyên nhận một số không nguyên $\alpha$ là nghiệm. Khi đó $\alpha$ là số vô tỉ.*

**Nhận xét.** Bài toán *"Dựng một đoạn thẳng có độ dài là nghiệm của phương trình $x^3 - ax + b = 0$"* tương đương với bài toán nổi tiếng *"Chia ba một góc cho trước"*, mà ta biết rằng không giải được bằng thước và compa. Thậm chí sự tồn tại của đoạn thẳng có độ dài $\sqrt[3]{2}$ cũng không giải được bằng thước kẻ và compa.

### 4. Số thực

Chúng ta cảm nhận rõ ràng sự tồn tại của số $\sqrt[3]{2}$, tuy nhiên các công cụ toán học mà chúng ta có không cho chúng ta chứng minh điều này (khác với số $\sqrt{2}$ khi mà chúng ta có thể xây dựng được chính xác số này). Rõ ràng ta có thể xây dựng được các số thập phân: $1$; $1{,}2$; $1{,}25$; $1{,}259$; $1{,}2599\dots$ mà lập phương của chúng sai khác $2$ ngày càng ít. Từ đó, chúng ta mặc nhiên công nhận sự tồn tại của số $\sqrt[3]{2}$ cùng với biểu diễn thập phân vô hạn không tuần hoàn của nó, tức là ta có một *Tiên đề mới, Tiên đề về tính đầy đủ của tập số thực*: Số thập phân cho bởi một dãy vô hạn các chữ số $a_1, a_2, \dots, a_n, \dots$ xác định một số thực (nằm trong đoạn $[0; 1]$).

**Chú ý.** Số $0{,}99\dots 9\dots$ xác định số $1$.

Một cách trực quan, trên một đường thẳng ta cố định một điểm $0$ và một điểm khác là điểm $1$, độ dài đoạn $[0; 1]$ là độ dài đơn vị. Như vậy với mỗi điểm $A$ trên đường thẳng, độ dài của $[0; A]$ theo đơn vị này cho ta một số thực, hữu tỉ hoặc vô tỉ. Số thực này biểu diễn trong hệ thập phân bằng một số thập phân vô hạn hoặc hữu hạn. Tiên đề trên khẳng định điều ngược lại, mỗi số thập phân xác định một số thực, và như vậy một điểm trên đường thẳng. Do vậy, tiên đề trên còn được gọi là *Tiên đề về tính liên tục của tập số thực* (hay *đường thẳng thực*).

### 5. Xấp xỉ số vô tỉ bằng số hữu tỉ

Tiên đề về tính liên tục của tập số thực cho ta một cách xác định số thực về mặt nguyên tắc chứ không cho phép ta miêu tả cụ thể về nó (vì ta không biết được tất cả các chữ số trong khai triển thập phân của một số vô tỉ). Đối với những số vô tỉ là nghiệm của một đa thức với hệ số nguyên tính chất của chúng có thể được khai thác qua các đa thức đó. Câu hỏi đặt ra là: *Liệu một số vô tỉ bất kì có là nghiệm của một đa thức với hệ số nguyên nào đó không?*

Câu trả lời là "Không"! Một số vô tỉ được gọi là *số đại số* nếu nó là nghiệm của một đa thức với hệ số nguyên. Số vô tỉ mà không là *số đại số* được gọi là *số siêu việt*. Có hai phương pháp chứng minh sự tồn tại của *số siêu việt*. Phương pháp thứ nhất dựa vào việc xấp xỉ các số vô tỉ bằng số hữu tỉ mà ta sẽ xét ở mục này.

Ta coi phép xấp xỉ của số vô tỉ $\alpha$ bằng một phân số tối giản $\dfrac{p}{q}$ là tốt khi đại lượng $|q\alpha - p|$ là nhỏ. Nói chung, độ chính xác của xấp xỉ bằng khai triển thỏa mãn bất đẳng thức $|q\alpha - p| < 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/portrait-dirichlet.webp' | relative_url }}" alt="Chân dung L. Dirichlet">
  <figcaption>L. Dirichlet (1805 – 1859)</figcaption>
</figure>

Định lí xấp xỉ của nhà toán học Đức L. Dirichlet (1805 – 1859) khẳng định rằng với mọi số vô tỉ $\alpha$ tồn tại phân số $\dfrac{p}{q}$ sao cho

$$|q\alpha - p| < \frac{1}{q}.$$

Thật vậy, cố định một số tự nhiên $n > 1$ và xét tập hợp các giá trị $k\alpha - [k\alpha]$, $k = 1, 2, \dots, n$. Theo nguyên lí Dirichlet tồn tại hai giá trị $k \ne l$ sao cho

$$\bigl|(k\alpha - [k\alpha]) - (l\alpha - [l\alpha])\bigr| \le \frac{1}{n}$$

hay nói cách khác, tồn tại số nguyên $p$ sao cho

$$|(k - l)\alpha - p| \le \frac{1}{n} < \frac{1}{|k - l|}.$$

*Câu hỏi: Liệu có thể thay $q$ bằng một lũy thừa lớn hơn $1$ của nó trong bất đẳng thức trên hay không?* từng là một câu hỏi lớn của Số học. Năm 1955, nhà toán học người Anh K. Roth đã chứng minh câu trả lời là phủ định. Công trình này đã mang lại cho ông giải thưởng Fields năm 1958.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/portrait-roth.webp' | relative_url }}" alt="Chân dung K. Roth">
  <figcaption>K. Roth</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/portrait-liouville.webp' | relative_url }}" alt="Chân dung L. Liouville">
  <figcaption>L. Liouville (1809 – 1882)</figcaption>
</figure>

Đối với các *số đại số*, năm 1844, nhà toán học Pháp L. Liouville (1809 – 1882) đã đưa ra một câu trả lời phủ định khác mà hệ quả của nó là sự tồn tại của các *số siêu việt*. Giả sử $\alpha$ là một nghiệm vô tỉ của một phương trình đa thức với hệ số nguyên

$$x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n = 0, \quad a_i \in \mathbb{Z}.$$

Khi đó tồn tại một số thực dương $c$ sao cho với mọi phân số $\dfrac{p}{q}$, $q > 0$ ta có bất đẳng thức sau:

$$|q\alpha - p| > \frac{c}{q^{n-1}}.$$

Giả sử $P(x)$ là đa thức có bậc nhỏ nhất nhận $\alpha$ làm nghiệm và do đó $P(x)$ không có nghiệm hữu tỉ. Chọn $c > 0$ sao cho với mọi $t \in [\alpha - 1; \alpha + 1]$, $|P'(t)| < \dfrac{1}{c}$.

Theo định lí Rolle (giá trị trung bình Lagrange), với mọi $\dfrac{p}{q} \in [\alpha - 1; \alpha + 1]$ tồn tại $t$ nằm giữa $\alpha$ và $\dfrac{p}{q}$ sao cho

$$P\left(\frac{p}{q}\right) = P\left(\frac{p}{q}\right) - P(\alpha) = \left(\frac{p}{q} - \alpha\right)P'(t).$$

Từ đó

$$\left|\frac{p}{q} - \alpha\right| = \frac{\left|P\left(\dfrac{p}{q}\right)\right|}{|P'(t)|} > c\left|P\left(\frac{p}{q}\right)\right|.$$

Mặt khác, vì $P(x)$ là đa thức với hệ số nguyên và $\dfrac{p}{q}$ không là nghiệm của $P(x)$, ta có

$$\left|P\left(\frac{p}{q}\right)\right| = \left|q^{-n}\left(a_0 p^n + a_1 p^{n-1}q + \dots + a_n q^n\right)\right| \ge \frac{1}{q^n}.$$

Theo định lí Liouville, nếu $\alpha$ là một số vô tỉ sao cho với mỗi số tự nhiên $n$ tồn tại phân số $\dfrac{p}{q}$ để $\left|\alpha - \dfrac{p}{q}\right| < \dfrac{1}{q^n}$, thì $\alpha$ là một số siêu việt. Một số siêu việt như vậy gọi là *số siêu việt Liouville*.

**Bài tập.** *Hãy chỉ ra một số siêu việt Liouville.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/portrait-cantor.webp' | relative_url }}" alt="Chân dung G. Cantor">
  <figcaption>G. Cantor (1845 – 1918)</figcaption>
</figure>

Dựa vào bất đẳng thức của Liouville, chúng ta có thể chỉ ra được vô số số siêu việt. Nhà toán học Đức G. Cantor (1845 – 1918) còn đưa ra một phương pháp khác cho phép chứng minh rằng hầu hết các số thực đều là số siêu việt. Ông khẳng định rằng chúng ta có thể để liệt kê hết tất cả các số hữu tỉ và vô tỉ đại số nhưng các số thực còn lại (tức là các số siêu việt) thì vẫn còn nhiều đến mức không thể liệt kê ra được. Tuy nhiên cả hai phương pháp đều không giúp chúng ta trả lời câu hỏi liệu $e$ và $\pi$ là số siêu việt hay số đại số, hay khó hơn nữa là các số $e^\pi$ và $\pi^e$.

Có thể nói việc hiểu hết về các số thực đã, đang và sẽ mãi mãi là thách thức lớn đối với Toán học.
