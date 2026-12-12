---
layout: thtt_article
title: "Từ số tự nhiên đến số siêu việt, loài người đã trải qua một chặng đường lịch sử dài hàng nghìn năm"
slug: "05-tu-so-tu-nhien-den-so-sieu-viet"
section: "Lịch sử toán học"
author: "Lê Quốc Hán (Viện SP Tự Nhiên, Đại học Vinh)"
issue: 525
month: 3
year: 2021
magazine_pages: "16–21"
pages: "16–21"
lang: vi
permalink: /thtt/525/05-tu-so-tu-nhien-den-so-sieu-viet/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-lich-su.webp' | relative_url }}" alt="Lịch sử Toán học">
</figure>

Từ lúc xuất hiện trên trái đất, loài người đã biết khái niệm số tự nhiên do nhu cầu đếm hoa quả hái được, các thú vật săn bắt được. Của cải ngày càng nhiều, việc phân chia chiến lợi phẩm ngày càng phức tạp, từ đó loài người phải biết đến khái niệm số hữu tỷ, nghĩa là loại số có thể biểu diễn dưới dạng thương của hai số tự nhiên. Khi việc buôn bán thông thương phát triển, vấn đề lời lãi đặt ra, và khái niệm số âm xuất hiện. Nhưng phải đến cách nay vài nghìn năm, do những cố gắng không mệt mỏi của Pythagore và các môn đệ ông, loài người mới thừa nhận sự tồn tại của số vô tỷ, mà thí dụ đơn giản nhất là $\sqrt{2}$ — số đo của đường chéo của hình vuông cạnh bằng đơn vị. Bài viết này cung cấp cho bạn đọc bức tranh về khái niệm và sự phát sinh và phát triển của lịch sử loài người từ số vô tỷ đến số siêu việt.

## 1. Số vô tỷ

Trong sách giáo khoa *Toán 7* hiện hành ghi rõ: Mọi số hữu tỉ đều biểu diễn được dưới dạng số thập phân hữu hạn hay vô hạn tuần hoàn, nghĩa là biểu diễn được dưới dạng thương của hai số nguyên với số chia khác không. Ngược lại, mỗi số thập phân hữu hạn hay vô hạn tuần hoàn đều biểu diễn một số hữu tỉ. Số vô tỉ là số viết được dưới dạng số thập phân vô hạn không tuần hoàn. Sách giáo khoa cũng trình bày cách chứng minh kết quả: *Không có số hữu tỉ nào bình phương bằng 2.* Nói cách khác, $\sqrt{2}$ là một số vô tỉ. Thật vậy, giả sử $\sqrt{2}$ là số hữu tỷ, khi đó tồn tại hai số nguyên dương $p, q$ sao cho $\sqrt{2} = \dfrac{p}{q}$ với $p, q$ nguyên tố cùng nhau. Thế thì $p^2 = 2q^2$ nên $p^2$ chia hết cho $2$. Vì $2$ là số nguyên tố nên $p$ chia hết cho $2$. Do đó tồn tại số nguyên dương $r$ sao cho $p = 2r$. Thay vào đẳng thức $p^2 = 2q^2$ ta có $4r^2 = 2q^2$ nên $q^2 = 2r^2$, do đó $q$ chia hết cho $2$. Nghĩa là $p, q$ đều chia hết cho $2$: mâu thuẫn với $p, q$ nguyên tố cùng nhau.

Chúng ta có một số kết quả về số hữu tỉ và số vô tỉ như sau:

"Cho $a$ là một số vô tỉ, $b$ là một số hữu tỉ. Thế thì:
i) $a + b,\ a - b$ là các số vô tỉ.
ii) Nếu $b \ne 0$ thì $ab,\ \dfrac{a}{b}$ và $\dfrac{b}{a}$ là các số vô tỉ".

Bây giờ, nếu có ai hỏi bạn $\sqrt{2} + \sqrt[3]{3}$ là số hữu tỉ hay số vô tỉ thì bạn có thể trả lời được ngay đó là số vô tỉ. Nhưng để chứng minh khẳng định trên thì không phải đơn giản. Xin nêu hai kết quả sau để giải bài toán trên.

**Kết quả 1.** *Nếu $r$ là một nghiệm hữu tỉ của phương trình với hệ số nguyên*
$$x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0 = 0 \quad (1) \quad (\text{với } n \in \mathbb{N}^*)$$
*thì $r$ phải là một số nguyên.*

*Chứng minh.* Vì $r$ là một số hữu tỉ nên $r = \dfrac{p}{q}$, với $p, q \in \mathbb{Z},\ q \ne 0$ và $(p; q) = 1$. Thay vào $(1)$ ta được:
$$p^n + a_{n-1}p^{n-1}q + \dots + a_1 pq^{n-1} + a_0 q^n = 0 \Leftrightarrow p^n = -q(a_{n-1}p^{n-1} + \dots + a_1 pq^{n-2} + a_0 q^{n-1}).$$
Do đó $p^n \mathrel{\vdots} q$. Mà $(p; q) = 1$ nên $q = 1$. Vậy $r = p$ hay $r$ là một số nguyên.

**Kết quả 2.** *Nếu $r$ là một nghiệm nguyên của phương trình $(1)$ thì $r$ là ước số của $a_0$.*

*Chứng minh.* Vì $r$ là nghiệm của $(1)$ nên
$$r^n + a_{n-1}r^{n-1} + \dots + a_1 r + a_0 = 0 \Leftrightarrow a_0 = -r(r^{n-1} + a_{n-1}r^{n-2} + \dots + a_2 r + a_1).$$
Suy ra $a_0 \mathrel{\vdots} r$.

*Nhận xét.* Áp dụng các kết quả trên, ta có thể chứng minh $\sqrt{2}, \sqrt[3]{3}, \sqrt[4]{2}, \dots$ là các số vô tỉ. Chẳng hạn vì $\sqrt{2}$ là nghiệm phương trình $x^2 - 2 = 0$, nhưng vì phương trình này không có các nghiệm nguyên là ước số của $2$ nên $\sqrt{2}$ là một số vô tỉ. Cách giải này ngắn hơn cách giải trên nhiều.

Tương tự, ta chứng minh được $r = \sqrt{2} + \sqrt[3]{3}$ là một số vô tỉ như sau: Ta có:
$$r - \sqrt{2} = \sqrt[3]{3} \Leftrightarrow (r - \sqrt{2})^3 = 3 \Leftrightarrow r^3 - 3\sqrt{2}r^2 + 6r - 2\sqrt{2} = 3 \Leftrightarrow \sqrt{2}(3r^2 + 2) = r^3 + 6r - 3$$
$$\Rightarrow 2(3r^2 + 2)^2 = (r^3 + 6r - 3)^2 \Leftrightarrow r^6 - 6r^4 - 6r^3 + 12r^2 - 36r + 1 = 0,$$
nghĩa là $r$ là nghiệm của phương trình $x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1 = 0$.

Giả sử $r$ là một số hữu tỉ. Theo Kết quả 1 thì $r$ là một số nguyên. Theo Kết quả 2 thì $r$ là một ước số của $1$. Nhưng phương trình trên không có các nghiệm là $\pm 1$: vô lí. Vậy $r$ là một số vô tỉ.

*Nhận xét.* Ta thấy rằng các số vô tỉ $\sqrt{2}, \sqrt[3]{3}, \sqrt[4]{2}, \dots$ có chung một tính chất đặc trưng: là nghiệm của một phương trình có dạng $f(x) = 0$, với $f(x)$ là một đa thức với hệ số nguyên. Người ta gọi những phương trình có dạng như trên là *phương trình đại số*. Các nhà toán học *Niels Henrik Abel*, người Na Uy và *Évariste Galois*, người Pháp đã chứng minh được rằng không có phương pháp đại số tổng quát nào để giải phương trình đại số có bậc lớn hơn bốn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/photos/portrait-abel.webp' | relative_url }}" alt="Chân dung nhà toán học N. H. Abel (1802–1829)">
  <figcaption>N. H. Abel (1802–1829)</figcaption>
</figure>

Người ta gọi những số hữu tỉ và số vô tỉ là nghiệm của phương trình đại số nào đó là *số đại số*, các số còn lại gọi là *số siêu việt*. Số hữu tỉ luôn là số đại số. Nếu một số đại số là nghiệm của một phương trình đại số bậc $n\ (n \in \mathbb{N}^*)$ mà không thỏa mãn bất cứ một phương trình đại số có bậc nhỏ hơn $n$ thì ta gọi số đó là *số đại số bậc $n$*. Chẳng hạn, $\sqrt{2}$ là số đại số bậc $2$, $\sqrt{2} + \sqrt[3]{3}$ là số đại số bậc $6$. Số đại số bậc $1$ là số hữu tỉ. Người ta đã chứng minh được rằng tổng, hiệu, tích, thương (nếu tồn tại) của hai số đại số là một số đại số. Hơn nữa, mọi nghiệm của một đa thức với hệ số là các số đại số cũng là số đại số. Tất cả các số có được bằng hữu hạn các phép toán cộng, trừ, nhân, chia, khai căn bậc $n\ (n \in \mathbb{N}^*)$ của các số nguyên dương đều là số đại số. Tuy nhiên, điều ngược lại không đúng: Có những số đại số không thể tính được theo cách này.

Nhân đây, chúng tôi xin được nói thêm về *Lý thuyết Galois*. Từ lâu, loài người đã tìm cách giải và tìm công thức nghiệm của tất cả các đa thức với bậc bất kỳ. Bắt đầu từ *Viète* với công thức nghiệm của phương trình bậc hai (SGK Đại số 9). Tiếp đó là *Cardano* với công thức nghiệm của phương trình bậc ba. Sau đó, người ta đã giải được các phương trình bậc bốn tổng quát bằng cách đặt ẩn phụ rồi giải một phương trình bậc ba trung gian (theo công thức Cardano). Tiếp sau đó là *Abel* và *Galois* đã chứng minh được rằng không có phương pháp đại số tổng quát nào để giải phương trình đại số có bậc lớn hơn bốn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/photos/portrait-galois.webp' | relative_url }}" alt="Chân dung nhà toán học É. Galois (1811–1832)">
  <figcaption>E. Galois (1811–1832)</figcaption>
</figure>

Trước đó, các nhà toán học đã chứng minh được rằng nếu bằng phương pháp đại số có thể giải được một phương trình đại số nào đó có bậc lớn hơn bốn thì nghiệm của phương trình này (là số đại số) có thể dựng được bằng thước kẻ và compa. Trải qua nhiều thế kỷ, họ đã bế tắc ở bài toán tổng quát nhất: *Có tiêu chuẩn nào để khẳng định một phương trình đại số có thể giải được hay không?* Chỉ bằng một công trình dày chưa đến 200 trang của Galois (mà sau này được gọi là *Lí thuyết Galois*) bài toán trên đã được giải quyết trọn vẹn. Các nghiên cứu của *Abel* và *Galois* về nghiệm của nhiều đa thức có bậc khác nhau đã đặt nền móng cho các phát triển sâu hơn về lí thuyết nhóm và các lĩnh vực liên quan của đại số trừu tượng sau này. Lần đầu tiên, các *giới hạn của toán học* đã được khám phá. Kết quả này giúp các nhà toán học thế kỷ XIX áp dụng để chứng minh hai bài toán Hy Lạp cổ đại nổi tiếng mà các nhà toán học trước đó đã tốn công vô ích mà không giải được. Đó là bài toán chia ba một góc và bài toán cầu phương hình tròn (*không thể chỉ dùng thước kẻ và compa: chia ba một góc hoặc dựng chiều dài một hình lập phương có thể tích gấp đôi một hình lập phương cho trước, hay dựng một hình vuông có diện tích bằng diện tích một hình tròn cho trước*).

Ta tiếp tục nói về số siêu việt. Năm 1851, nhà toán học người Pháp *Joseph Liouville* (1809–1882) đã chứng minh sự tồn tại của số siêu việt. Tuy nhiên, chúng ta mới chỉ biết một số rất ít các số siêu việt và việc chứng minh một số là số siêu việt là bài toán khó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/photos/portrait-lindemann.webp' | relative_url }}" alt="Chân dung nhà toán học F. Lindemann (1852–1939)">
  <figcaption>F. Lindemann (1852–1939)</figcaption>
</figure>

Năm 1874, nhà toán học Đức *Georg Cantor* (1845–1918) đã chứng minh được rằng hầu hết các số đều là số siêu việt. Nghĩa là, về mặt hình thức, số lượng các số siêu việt nhiều hơn các số đại số. Năm 1882, nhà toán học người Đức *Ferdinand von Lindemann* đã chứng minh được rằng $\pi$ là số siêu việt. Từ kết quả này, ta có thể chứng minh $\dfrac{\pi}{2},\ \pi + 1,\ \sqrt{\pi}, \dots$ là các số siêu việt. Ngày nay người ta đã tìm được nhiều số siêu việt khác không liên quan đến số $\pi$. Chẳng hạn, năm 1934, hai nhà toán học đã độc lập chứng minh được kết quả (mà sau này được mang tên hai ông *Định lý Gelfond–Schneider*): Các số có dạng $a^b$, trong đó $a$ là một số đại số khác $0$ và $1$, $b$ là một số vô tỉ, đều là số siêu việt. Định lí này cho ta một lớp các số siêu việt.

## 2. Mối lương duyên giữa số $\pi$ và các tổng vô hạn

### a. Cách tính một số tổng hữu hạn

Tương truyền, nhà toán học vĩ đại Đức *C.F. Gauss* (1777–1855) — người được mệnh danh là "Ông Vua số học" — đã biết cách tính nhanh tổng các số tự nhiên từ $1$ đến $100$ từ lúc ông vừa $5$ tuổi. Ý tưởng của ông trong việc tính tổng đó có thể diễn tả về mặt toán học như sau: từ $S = 1 + 2 + 3 + \dots + 99 + 100$ và $S = 100 + 99 + 98 + \dots + 2 + 1$ ta có
$$2S = (1 + 100) + (2 + 99) + \dots + (100 + 1) = 101 \times 100, \quad \text{nên } S = 101 \times 50 = 5050.$$

Bằng phương pháp đó, ta tính được tổng của $n$ số nguyên dương đầu tiên:
$$S_n(k) = 1 + 2 + \dots + n = \frac{n(n + 1)}{2} \quad (1).$$

Ngày nay, một học sinh THCS khá toán có thể dùng phương pháp quy nạp toán học để tính được các tổng dạng:
$$S_n(k^2) = 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6} \quad (2),$$
$$S_n(k^3) = 1^3 + 2^3 + \dots + n^3 = \left[\frac{n(n + 1)}{2}\right]^2 = \left[S_n(k)\right]^2 \quad (3).$$

Các tổng này còn có thể tính được bằng cách sử dụng khai triển nhị thức Newton $(a + b)^n$ kết hợp với công thức tính các tổng với số mũ nhỏ hơn. Chẳng hạn, để tính tổng $S_n(k^3) = 1^3 + 2^3 + \dots + n^3$ ta dựa vào khai triển nhị thức:
$$(1 + k)^4 = 1 + 4k + 6k^2 + 4k^3 + k^4.$$
Cho $k = 0, 1, 2, \dots, n$ ta nhận được:
$$1^4 = 1,\quad 2^4 = 1 + 4\cdot 1 + 6\cdot 1^2 + 4\cdot 1^3 + 1^4,\quad 3^4 = 1 + 4\cdot 2 + 6\cdot 2^2 + 4\cdot 2^3 + 2^4,\ \dots,$$
$$(1 + n)^4 = 1 + 4\cdot n + 6\cdot n^2 + 4\cdot n^3 + n^4.$$
Cộng từng vế các đẳng thức trên, ta nhận được
$$(1 + n)^4 = 1 + n + 4S_n(k) + 6S_n(k^2) + 4S_n(k^3).$$
Thay các kết quả $(1)$ và $(2)$ vào đẳng thức trên, ta có:
$$(1 + n)^4 = n + 1 + 2n(n + 1) + n(n + 1)(2n + 1) + 4S_n(k^3).$$
Từ đó $S_n(k^3) = \left[\dfrac{n(n + 1)}{2}\right]^2$, nghĩa là có $(3)$.

Ta hãy xét các tổng tương tự, chẳng hạn:
$$S_n\left(\frac{1}{k}\right) = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}, \qquad S_n\left(\frac{1}{k^2}\right) = 1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{n^2}.$$

Việc tìm công thức tổng quát cho các tổng này, như sau đây ta sẽ thấy là không thể. Mặc dù một số tổng nhìn có vẻ phức tạp hơn lại có thể tìm được công thức tổng quát cho chúng. Ví dụ tổng $P_1 = \dfrac{1}{1\cdot 2} + \dfrac{1}{2\cdot 3} + \dots + \dfrac{1}{n(n + 1)}$ có thể tính dễ dàng dựa vào nhận xét $\dfrac{1}{k(k + 1)} = \dfrac{1}{k} - \dfrac{1}{k + 1}$. Từ đó
$$P_1 = \frac{1}{1} - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \dots + \frac{1}{n} - \frac{1}{n + 1} = 1 - \frac{1}{n + 1} = \frac{n}{n + 1}.$$

Đối với tổng $P_2 = \dfrac{1}{1\cdot 2\cdot 3} + \dfrac{1}{2\cdot 3\cdot 4} + \dots + \dfrac{1}{n(n + 1)(n + 2)}$ cách tính có phức tạp hơn chút ít. Dựa vào nhận xét $\dfrac{1}{k(k + 1)(k + 2)} = \dfrac{1}{2}\left[\dfrac{1}{k} - \dfrac{2}{k + 1} + \dfrac{1}{k + 2}\right]$, ta nhận được:
$$P_2 = \frac{1}{2}\left[\frac{1}{2} - \frac{1}{n + 1} + \frac{1}{n + 2}\right] \quad \text{hay} \quad P_2 = \frac{n(n + 3)}{4(n + 1)(n + 2)}.$$

### b. Mối liên quan giữa số $\pi$ và các tổng vô hạn

Vào những năm giữa thế kỷ XVII, cùng với sự ra đời của phép tính vi tích phân, các nhà toán học đã nghĩ đến việc tính một số tổng với vô hạn các số hạng. Họ dự đoán rằng mặc dù không tìm ra được công thức (đại số) cho các tổng dạng
$$S_n\left(\frac{1}{k}\right) = 1 - \frac{1}{2} + \dots + (-1)^{n+1}\frac{1}{n}, \qquad S_n\left(\frac{1}{k^2}\right) = 1 + \frac{1}{2^2} + \dots + \frac{1}{n^2}.$$

Tuy nhiên khi cho $n$ "lớn vô cùng tận", các tổng ấy sẽ xấp xỉ một số thực nào đó. Số này có thể không phải là số hữu tỉ, thậm chí cũng không phải là "số vô tỷ thông thường", và họ nghĩ ngay đến "số vô tỉ đặc biệt", đó là số $\pi$. Người đầu tiên nhận được một kết quả như vậy là nhà toán học người Scotland, *J. Gregory* (1638–1675). Bằng một phương pháp đặc biệt, ông đã tìm thấy một kết quả khá bất ngờ:
$$1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \dots = \frac{\pi}{4} \quad (!).$$

Muộn hơn một chút, nhà toán học thiên tài Thụy Sĩ *Leonhard Euler* đã tìm ra một kết quả bất ngờ khác:
$$1 + \frac{1}{2^2} + \dots + \frac{1}{n^2} + \dots = \frac{\pi^2}{6}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/photos/portrait-euler.webp' | relative_url }}" alt="Chân dung nhà toán học L. Euler (1707–1783)">
  <figcaption>L. Euler (1707–1783)</figcaption>
</figure>

Để nhận được kết quả này, Euler đã có một sự tương tự táo bạo. Dựa vào định lý Viète phát biểu về mối liên hệ giữa các nghiệm của một phương trình đại số bậc $n$: *"Nếu $x_1, x_2, \dots, x_n$ là các nghiệm của phương trình $a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n = 0$ (với $a_0 \ne 0$) thì:*
$$x_1 + x_2 + \dots + x_n = -\frac{a_1}{a_0},\qquad x_1x_2 + x_1x_3 + \dots + x_{n-1}x_n = \frac{a_2}{a_0},\qquad \dots,\qquad x_1x_2\cdots x_n = (-1)^n\frac{a_n}{a_0}\text{"}.$$

Euler đã áp dụng kết quả này cho một phương trình "kiểu đại số bậc vô hạn" và nhận được kết quả trên. Về sau, chính Euler cũng không tin lắm vào các lập luận mà ông đã sử dụng. Và cùng với sự phát triển của môn *Giải tích toán học* trong thời gian sau đó, Euler đã chứng minh được kết quả trên một cách chặt chẽ vào những năm cuối đời mình. Ngoài ra, ông còn nhận được một số kết quả khác, chẳng hạn:
$$1 + \frac{1}{3} + \frac{1\cdot 2}{3\cdot 5} + \frac{1\cdot 2\cdot 3}{3\cdot 5\cdot 7} + \dots = \frac{\pi}{2}.$$

Ngoài Gregory và Euler, nhiều nhà toán học khác như *J. Bernoulli I* (1655–1705), *G.W. Leibniz* (1646–1716)... cũng nhận được các kết quả liên quan giữa số $\pi$ và các tổng vô hạn khác rất thú vị. Đặc biệt, nhà toán học Anh *J. Wallis* (1616–1703) đã nhận được kết quả sau đây từ rất sớm:
$$\frac{2\cdot 4\cdot 4\cdot 6\cdot 6\cdot 8\cdot 8\cdot 10\cdot 10\cdots}{3\cdot 3\cdot 5\cdot 5\cdot 7\cdot 7\cdot 9\cdot 9\cdot 11\cdot 11\cdots} = \frac{\pi}{4}.$$

## 3. Số siêu việt $e$ và các bất đẳng thức cổ điển

### a. Các bất đẳng thức cổ điển

- **Bất đẳng thức Cauchy** (mang tên nhà toán học Pháp *Augustin Louis Cauchy*):
$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n} \quad \text{với } a_i \ge 0,\ i = 1, 2, \dots, n$$
thật ra đã được biết từ thời thượng cổ. Trong các kim tự tháp ở Ai Cập (năm 2900–1167 trước công nguyên) người ta tìm thấy các hình vẽ được khắc trên đá liên quan đến bất đẳng thức với $n = 2$. Tuy nhiên, *A.L. Cauchy* được xem là người chứng minh bất đẳng thức đó trong trường hợp tổng quát một cách chặt chẽ và đã sử dụng nó một cách có hiệu quả trong các công trình nghiên cứu toán học của mình. Ngày nay đã có hàng chục cách chứng minh bất đẳng thức Cauchy, dựa trên các phương pháp chính: như biến đổi đồng nhất, quy nạp toán học, sử dụng tính chất hàm lồi, phản chứng,...

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/photos/portrait-cauchy.webp' | relative_url }}" alt="Chân dung nhà toán học A.L. Cauchy (1789–1857)">
  <figcaption>A.L. Cauchy (1789–1857)</figcaption>
</figure>

- Sau bất đẳng thức Cauchy, **bất đẳng thức Cauchy–Schwarz**:
$$(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) \ge (a_1b_1 + a_2b_2 + \dots + a_nb_n)^2$$
cũng có nhiều ứng dụng trong toán học. Để chứng minh bất đẳng thức này, có thể dùng đồng nhất thức Cauchy–Lagrange nổi tiếng:
$$\sum_{i=1}^n a_i^2 \cdot \sum_{i=1}^n b_i^2 = \left(\sum_{i=1}^n a_i b_i\right)^2 + \sum_{i > j} (a_i b_j - a_j b_i)^2$$
hoặc sử dụng nhận xét: Nếu tam thức $f(t) = At^2 + 2Bt + C\ (A \ne 0)$ không âm với mọi $t$ thì $\Delta' \le 0$ hay $B^2 \le AC$, trong đó $A = \sum_{i=1}^n a_i^2,\ B = \sum_{i=1}^n a_i b_i$ và $C = \sum_{i=1}^n b_i^2$. Bất đẳng thức Cauchy–Schwarz còn được gọi là *bất đẳng thức Bunyakovsky*.

- **Bất đẳng thức Bernoulli**, mang tên nhà toán học Thụy Sĩ *Jacob Bernoulli I*: "Nếu $a > -1$ và $n$ là một số nguyên dương thì $(1 + a)^n \ge 1 + na$" tuy đơn giản nhưng có nhiều ứng dụng trong toán học. Để chứng minh bất đẳng thức này, có thể dùng phương pháp quy nạp theo $n$ hoặc sử dụng công thức khai triển nhị thức Newton $(a + b)^n$.

- **Bất đẳng thức Hölder**, mang tên nhà toán học Đức *O. Hölder* (1859–1937):
$$\left|\sum_{i=1}^n a_i b_i\right| \le \left(\sum_{i=1}^n |a_i|^p\right)^{\frac{1}{p}} \left(\sum_{i=1}^n |b_i|^q\right)^{\frac{1}{q}},$$
trong đó $p$ và $q$ là hai số dương thỏa mãn $\dfrac{1}{p} + \dfrac{1}{q} = 1$. Bất đẳng thức Bunyakovsky là trường hợp riêng của bất đẳng thức Hölder khi $p = q = 2$.

- **Bất đẳng thức Minkowski**, mang tên nhà toán học Đức *H. Minkowski* (1864–1909):
$$\left[\sum_{i=1}^n (a_i + b_i)^p\right]^{\frac{1}{p}} \le \left(\sum_{i=1}^n a_i^p\right)^{\frac{1}{p}} + \left(\sum_{i=1}^n b_i^p\right)^{\frac{1}{p}},$$
trong đó $a_i, b_i$ là những số dương và $p \ge 1$.

- **Bất đẳng thức Chebyshev**, mang tên nhà toán học Nga *P.L. Chebyshev* (1821–1894): Nếu $a_1 \ge a_2 \ge \dots \ge a_n,\ b_1 \ge b_2 \ge \dots \ge b_n$ hoặc $a_1 \le a_2 \le \dots \le a_n,\ b_1 \le b_2 \le \dots \le b_n$ thì
$$\frac{a_1 + a_2 + \dots + a_n}{n} \times \frac{b_1 + b_2 + \dots + b_n}{n} \le \frac{a_1b_1 + a_2b_2 + \dots + a_nb_n}{n}.$$

### b. Số $e$ và phép tính lôgarit

Vào giữa thế kỷ XVII, các nhà toán học quan tâm đến dãy số $u_n = \left(1 + \dfrac{1}{n}\right)^n$ với $n$ là số nguyên dương. Dùng bất đẳng thức Bernoulli, thấy ngay $u_n > 2$. Sử dụng bất đẳng thức Cauchy, có thể chứng minh được $u_n < 3$. Như vậy $2 < u_n < 3$. Hơn nữa, $u_{n+1} > u_n$. Như vậy, khi $n$ "lớn vô cùng tận", $u_n$ sẽ tiến gần tới một số nào đó. Số này không phải là số hữu tỉ hay "số vô tỉ quen thuộc" (các số chứa căn thức), mà là một số "vô tỉ không quen thuộc": số vô tỉ siêu việt (!). Các nhà toán học gọi số đó là *số $e$* và nói rằng dãy $u_n$ hội tụ về $e$. Điều bất ngờ nhất là họ đã chứng minh được rằng
$$e = 1 + \frac{1}{1!} + \frac{1}{2!} + \dots + \frac{1}{n!} + \dots \quad \text{trong đó } n! = 1 \cdot 2 \cdots n.$$

Các bạn đã biết phép trừ là phép toán ngược của phép cộng, phép chia là phép toán ngược của phép nhân. Một câu hỏi đặt ra hết sức tự nhiên: Vậy phép toán ngược của phép nâng lên lũy thừa là phép toán nào? Ngoài phép khai căn còn có phép toán lấy lôgarit.

Cho $a$ là một số dương khác $1$, $b$ là một số dương và $n$ là số thỏa mãn $a^n = b$. Khi đó phép toán tìm $n$ khi biết $a$ và $b$ được gọi là *phép toán lấy lôgarit* (cơ số $a$ của $b$), ký hiệu $n = \log_a b$. Hai trường hợp được các nhà toán học quan tâm là khi $a = 10$ thì ta nói rằng $n$ là *lôgarit thập phân* của $b$ và viết $n = \lg b$, còn khi $a = e$ thì ta nói $n$ là *lôgarit tự nhiên* hay *lôgarit Neper* của $b$ và viết $n = \ln b$. Cách gọi thứ hai này để tưởng nhớ nhà toán học Anh *J. Napier* (1550–1617), người đã phát minh ra phép toán lôgarit. Thật đáng ngạc nhiên khi các nhà toán học đầu tiên tìm thấy kết quả
$$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots + (-1)^{n+1}\frac{1}{n} + \dots = \ln 2 \quad (!).$$

Các số siêu việt $\pi$ và $e$ được liên hệ với nhau bởi hệ thức $e^{i\pi} = -1$ (*Công thức Euler*), trong đó $i^2 = -1$. Hệ thức này nhận được từ *công thức Moivre*, mang tên nhà toán học Pháp *Abraham de Moivre* (1667–1754):
$$(\cos\varphi + i\sin\varphi)^n = \cos(n\varphi) + i\sin(n\varphi) \quad \text{hay} \quad (e^{i\varphi})^n = e^{ni\varphi}.$$

Để kết thúc, mời các bạn giải các bài toán sau.

### Bài tập

**1.** a) Chứng minh rằng $\sqrt{3} + \sqrt[3]{2}$ là một số vô tỉ.

b) Chứng minh rằng $\sqrt{\pi}$ là một số siêu việt.

**2.** Giả sử $f(x)$ là một đa thức đại số thỏa mãn $f(0)$ và $f(1)$ là những số lẻ. Chứng minh rằng phương trình $f(x) = 0$ không có nghiệm nguyên.

**3.** Tính các tổng:

a) $1^4 + 2^4 + 3^4 + \dots + n^4$;

b) $\dfrac{1}{1\cdot 2\cdot 3\cdot 4} + \dfrac{1}{2\cdot 3\cdot 4\cdot 5} + \dots + \dfrac{1}{n(n + 1)(n + 2)(n + 3)}$;

c) $1\cdot 2\cdot 3\cdot 4\cdot 5 + 2\cdot 3\cdot 4\cdot 5\cdot 6 + \dots + n(n + 1)(n + 2)(n + 3)(n + 4)$.

**4.** Chứng minh $1^5 + 2^5 + 3^5 + \dots + n^5$ chia hết cho $1 + 2 + 3 + \dots + n$. Tổng quát hóa.

**5.** Giả sử $S_n = 1 + \dfrac{1}{2^k} + \dfrac{1}{3^k} + \dots + \dfrac{1}{n^k}$ trong đó $k$ là số tự nhiên, $k \ge 2$. Chứng minh:

a) $1 < S_n < 2$ với mọi $n$ là số nguyên dương;

b) $S_m > S_n$ nếu $m > n$.

**6.** Chứng minh các bất đẳng thức Cauchy, Bunyakovsky, Bernoulli.

**7.** Giả sử $a_1, a_2, \dots, a_n$ là các số dương. Chứng minh
$$\frac{n}{\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n}} \le \sqrt[n]{a_1 a_2 \dots a_n} \le \frac{a_1 + a_2 + \dots + a_n}{n} \le \sqrt{\frac{a_1^2 + a_2^2 + \dots + a_n^2}{n}}.$$

**8.** Giả sử $u_n = \left(1 + \dfrac{1}{n}\right)^n$ trong đó $n$ là số nguyên dương. Chứng minh rằng:

a) $2 < u_n < 3$;

b) $u_{n+1} > u_n$.
