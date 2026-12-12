---
layout: thtt_article
title: "Sự tiến hóa của hệ thống số trong toán học"
slug: "04-su-tien-hoa-cua-he-thong-so-trong-toan-hoc"
section: "Lịch sử Toán học"
author: "Nguyễn Thủy Thanh"
issue: 531
month: 9
year: 2021
magazine_pages: "11–15"
pages: "11–15"
lang: vi
permalink: /thtt/531/04-su-tien-hoa-cua-he-thong-so-trong-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

*NGUYỄN THỦY THANH (Trường ĐHKHTN, ĐHQG Hà Nội)*

Số là khái niệm toán học quan trọng nhất. Nhà toán học nổi tiếng người Đức *L. Kronecker* (1823–1891) từng nói rằng: *"Thượng đế đã tạo ra số tự nhiên, tất cả các hệ thống số còn lại đều là công trình sáng tạo của con người"*.

Từ tuyên ngôn nổi tiếng này, ta nghiệm ra rằng đối với toán học, người ta xem các số tự nhiên như là những số có trước cùng với hai phép toán cơ bản thực hiện được trên các số đó là *phép cộng* và *phép nhân*. Rồi trên đó người ta xây dựng các định luật của số học các số tự nhiên: *định luật giao hoán, kết hợp và phân phối* và các định luật này phải *bảo toàn trong mọi bước mở rộng tập hợp số*.

Từ tập hợp số tự nhiên $\mathbb{N}$ được xem là xuất hiện từ thời tiền sử ở Ai Cập cổ đại, khái niệm số càng ngày càng được mở rộng để đáp ứng nhu cầu khách quan và bản thân toán học. Sự mở rộng phạm vi số thường diễn ra bằng cách đưa thêm vào những số mới.

Sự mở rộng đó cần tuân thủ *Nguyên lý mở rộng hệ thống số*[^1] khẳng định rằng: *"Việc đưa thêm số mới vào cần được tiến hành sao cho các định luật [số học] của phạm vi số đã biết ban đầu vẫn phải bảo toàn trong phạm vi số đã mở rộng được"*.

Lịch sử tiến hóa của hệ thống số toán học đã trải qua con đường cơ bản là: Số tự nhiên $\mathbb{N} \to$ số nguyên $\mathbb{Z} \to$ số hữu tỷ $\mathbb{Q} \to$ số thực $\mathbb{R} \to$ số phức $\mathbb{C}$ và thu được bao hàm thức
$$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}.$$

## 1. Mở rộng tập hợp số tự nhiên đến tập hợp số nguyên

Trước hết ta hãy lưu ý đến "sự mở rộng tự nhiên" nhờ sự sáp nhập các phân số $\dfrac{p}{q},\ p, q \in \mathbb{N}$ (được xem là đã tồn tại từ thời tiền sử ở Ai Cập cổ đại) vào cùng với chính các số tự nhiên. Sự mở rộng tự nhiên này nhằm đáp ứng nhu cầu bản thân toán học và thực tiễn *quy vấn đề đo về vấn đề đếm*.

Bước quan trọng trong sự phát triển khái niệm số tự nhiên là nhận thức được *tính vô hạn của nó* và từ đó người ta mới phát triển được *Phép quy nạp toán học*. Nói nhận thức tính vô hạn của $\mathbb{N}$ là quan trọng bởi lẽ vô hạn là gì vẫn là vấn đề cần luận giải. Ta xem, hơn hai nghìn năm trước khi nói về sự vô hạn của tập hợp các số nguyên tố có lẽ chính *Euclid* cũng đã né tránh một cách khéo léo việc dùng thuật ngữ vô hạn khi ông khẳng định: *"Số các số nguyên tố tồn tại nhiều hơn bất cứ một số lượng nào định gán cho nó"*.

Sự mở rộng từ $\mathbb{N}$ đến $\mathbb{Z}$ chủ yếu nhằm đáp ứng nhu cầu nội tại của toán học là thực hiện được phép toán ngược của phép cộng là *phép trừ*. Sự mở rộng từ số dương sang số âm gặp rất nhiều khó khăn mặc dù số âm đã xuất hiện từ lâu. Theo nhà toán học và lịch sử khoa học *J. Struik* (1894–2000) thì lần đầu tiên trong lịch sử toán học số âm xuất hiện trong tác phẩm *"Cửu chương toán thuật"* từ thời Nhà Hán (thế kỷ II Tr.CN) ở Trung Quốc do nhà bác học Trung Quốc *Trần Sanh* (năm 152 Tr.CN) biên soạn. Tiếp nữa số âm cũng xuất hiện và được *Diophantus* sử dụng trong các tính toán trung gian của *"Số học"* của ông vào thế kỷ IV. Sau đó, trong các tác phẩm của các nhà toán học Ấn Độ số âm xuất hiện với tên gọi là *"món nợ"*... Tuy vậy, số âm được thừa nhận một cách triệt để chỉ sau khi công trình *"Nghệ thuật vĩ đại..."* (1545) của *H. Cardano* (1501–1576) ra đời.

Sự mở rộng tập hợp số tự nhiên gắn liền với sự sáp nhập các số nguyên âm và số zero vào với các số tự nhiên. Việc đưa số zero vào là để biểu thị cho hiệu $a - a$. Cùng với đó, các ký hiệu $-1, -2, -3, \dots$ được đưa vào kèm với định nghĩa $b - a = -(a - b)$ nếu $b < a$ là để phép trừ luôn luôn thực hiện được trong tập hợp số nguyên (số dương, số âm và số zero).

Cần lưu ý rằng khi đưa vào những ký hiệu mới (số mới) điều cốt lõi là cần định nghĩa các phép toán trên các số mới sao cho các định luật cơ bản của số học vẫn được bảo toàn. Chẳng hạn, quy tắc dấu $(-1)(-1) = +1$[^2] là cơ sở của phép nhân các số âm được hình thành do ta đòi hỏi luật phân phối $a(b + c) = ab + ac$ phải bảo toàn. Thật vậy, nếu $(-1)(-1) = -1$ thì với $a = -1,\ b = 1,\ c = -1$ thì luật phân phối sẽ không thỏa mãn. Quy tắc về dấu này của phép nhân số âm là *"Không thể chứng minh được"*.

Kết quả của sự mở rộng là thu được *hệ thống số nguyên gồm: các số nguyên dương, nguyên âm và số zero*. Tập hợp số nguyên được ký hiệu bởi chữ $\mathbb{Z}$ là chữ cái đầu của từ tiếng Đức là *Zahl* có nghĩa là số. Như vậy $\mathbb{N} \subset \mathbb{Z}$.

## 2. Mở rộng tiếp đến hệ thống số hữu tỷ

Sự sáng tạo ra các phân số (âm và dương) với tư cách là những ký hiệu mới về *số sánh ngang hàng với các số nguyên* cùng với việc định nghĩa các phép toán sao cho các Định luật cơ bản của số học được bảo toàn đã đảm bảo cho sự thực hiện không hạn định phép trừ và phép chia (cho số khác $0$). Cần lưu ý rằng nếu thừa nhận phép chia cho zero thì từ đẳng thức đúng $1 \cdot 0 = 2 \cdot 0$ sẽ đi đến một số điều vô nghĩa $1 = 2$.

Tập hợp mọi số nguyên, phân số (âm và dương) và số zero có tên gọi chung là số hữu tỷ và được ký hiệu là $\mathbb{Q}$, chữ cái đầu của từ *Quotient*, nghĩa là tỷ số. Từ đó mỗi số hữu tỷ hoặc là số nguyên hoặc được biểu diễn dưới dạng tỷ số của hai số nguyên, tức là dưới dạng $\dfrac{p}{q}$, trong đó $p, q \in \mathbb{Z},\ q \ne 0$.

Số hữu tỷ $\dfrac{p}{q}$ còn có thể biểu diễn dưới dạng *phân số thập phân hữu hạn* (PSTPHH) hoặc một *phân số thập phân vô hạn tuần hoàn* (PSTPVHTH) nhờ phương pháp chia "kéo dài" thông thường trong số học:
$$\frac{p}{q} = \alpha,a_1 a_2 \dots a_m \dots \quad (1).$$

Nhờ quy tắc dấu nên ở đây ta chỉ cần trình bày cho $\dfrac{p}{q},\ p > 0,\ q > 0$ là đủ.

Trong số học người ta đã chứng minh rằng kết quả của phép chia "kéo dài" (1) là khai triển thập phân một trong hai dạng sau đây. Hoặc đó là PSTPHH:
$$\frac{p}{q} = \alpha, a_1 a_2 \dots a_m = \alpha, a_1 a_2 \dots a_m 000\dots,\ a_m > 0 \quad (2)$$
hoặc đó là PSTPVHTH:
$$\frac{p}{q} = \alpha, a_1 a_2 \dots a_m b_1 b_2 \dots b_n b_1 b_2 \dots b_n \dots = \alpha, a_1 a_2 \dots a_m(b_1 b_2 \dots b_n),\ n < q \quad (3).$$
Ở đây, trường hợp (2) luôn luôn đưa được về trường hợp (3) nhờ biểu diễn:
$$\frac{p}{q} = \alpha, a_1 a_2 \dots a_{m-1}(a_m - 1)999\dots \quad (\text{tại sao?}) \quad (4).$$
Do đó dạng thập phân của mọi số hữu tỷ đều có tính chất tuần hoàn. Chẳng hạn, số
$$0,2365 = 0,2365000\dots = 0,2364999\dots$$
Ngược lại, có thể chứng minh rằng: *Mọi PSTPVHTH $\alpha, a_1 a_2 \dots a_m(b_1 b_2 \dots b_n)$ đều là số hữu tỷ xác định được theo công thức*
$$R = \alpha, a_1 a_2 \dots a_m + \frac{b_1 b_2 \dots b_n}{\underbrace{99\dots 9}_{n}} \cdot 10^{-m} \quad (5)$$
trong đó $b_1 b_2 \dots b_n$ và $\underbrace{99\dots 9}_{n}$ đều là những số nguyên với các chữ số tương ứng là $b_1, b_2, \dots, b_n$ và $\underbrace{9, 9, \dots, 9}_{n}$. Chẳng hạn, áp dụng (5) ta có:

1) $1,237(06) = 1,237 + 0,000(06) = 1,237 + \dfrac{06}{99} \cdot 10^{-3} = 1,237 + \dfrac{6}{99000}$.

2) $0,2(371) = \dfrac{2,(371)}{10} = \dfrac{2}{10} + \dfrac{371}{999} \cdot 10^{-1} = \dfrac{2}{10} + \dfrac{371}{9990}$.

## 3. Mở rộng tiếp đến hệ thống số thực

Hệ thống số hữu tỷ hoàn toàn không giải quyết được bài toán thực hành đo các đoạn thẳng bởi vì tồn tại những đoạn thẳng với độ dài không biểu thị được bằng số hữu tỷ. Chẳng hạn, đường chéo hình vuông cạnh bằng đơn vị là một đoạn thẳng như vậy.

Vì lý do này, bên cạnh các số hữu tỷ cần đưa thêm vào những số khác: đó là *số vô tỷ*. Tập hợp mọi số hữu tỷ và số vô tỷ được gọi là *tập hợp số thực* và được ký hiệu là $\mathbb{R}$ trong đó $\mathbb{R}$ là chữ cái đầu của từ *Realis* có nghĩa là thực.

Tồn tại những cách khác nhau để định nghĩa số thực. Ta sẽ sử dụng phương pháp biểu diễn số thực dưới dạng *phân số thập phân vô hạn*.

Các PSTPVHTH không vét hết tập hợp mọi PSTPVH có thể có. Điều đó có nghĩa là tồn tại các PSTPVH không tuần hoàn. Chẳng hạn, xét PSTPVH $a = 0,123\dots 101112\dots$ được thành lập theo quy tắc: sau dấu phẩy ta viết liên tiếp mọi số tự nhiên $1, 2, \dots, n, n + 1, \dots$ Dựa vào cấu trúc của số $a$ và bằng phương pháp phản chứng có thể chứng minh ngay rằng đó là phân số thập phân vô hạn không tuần hoàn. Những phân số thập phân vô hạn không tuần hoàn được gọi là số vô tỷ. Tập hợp các số vô tỷ được ký hiệu bằng chữ "i" in hai nét $\mathbb{I}$. Như vậy $\mathbb{R} = \mathbb{Q} \cup \mathbb{I},\ \mathbb{Q} \subset \mathbb{R}$, trong đó cả $\mathbb{Q}$ và $\mathbb{I}$ đều *trù mật khắp nơi trong $\mathbb{R}$*.

Một nét đặc trưng của tập hợp số thực $\mathbb{R}$ là tính liên tục của nó (*continuum số*). Nhờ đó mà ngoài bốn phép tính thông thường thỏa mãn các định luật của số học người ta còn đưa vào được phép toán cơ bản của giải tích là *phép qua giới hạn*.

Từ đó, dựa vào điều khẳng định: *"Mọi dãy tăng và bị chặn các số hữu tỷ đều có giới hạn"* nhà toán học Xô Viết, Viện sĩ *A. Y. Khinchin* (1894–1959) đã đưa ra *Quy ước phát hiện số vô tỷ*[^3] được phát biểu dưới dạng: *"Nếu có một dãy tăng và bị chặn các số hữu tỷ không có giới hạn hữu tỷ thì nó được gán cho một số mới nào đó (gọi là số vô tỷ) để làm giới hạn"*. Và ông khẳng định: *"Quy ước này cũng chính là Nguyên lý tổng quát để phát hiện ra các số vô tỷ"*[^4].

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/khinchin.webp' | relative_url }}" alt="Chân dung Viện sĩ A. Y. Khinchin (1894–1959)">
  <figcaption>A. Y. Khinchin (1894–1959)</figcaption>
</figure>

Số mới nói trên có vai trò như là *giới hạn ngoài hữu tỷ* của dãy các số hữu tỷ tăng và bị chặn. Chẳng hạn: dãy $a_1 = 1;\ a_2 = 1,4;\ a_3 = 1,41,\dots$ các giá trị gần đúng của phép khai căn bậc hai của $2$ là dãy tăng và bị chặn ($0 < a_n < 2$) các số hữu tỷ có giới hạn ngoài hữu tỷ là $\sqrt{2}$. Do đó người ta đưa vào số mới ký hiệu $\sqrt{2}$ để làm giới hạn cho nó và $\lim a_n = \sqrt{2}$. Tương tự, các căn bậc hai của số không chính phương đều là giới hạn của dãy các số hữu tỷ được chọn một cách thích hợp ("các căn gần đúng").

Viện sĩ A. Y. Khinchin viết: *"Nhờ nguyên lý này người ta đã phát hiện được toàn thể các số vô tỷ. Toàn thể các số vô tỷ xác định như vậy thực tế là đã hết và về sau ta sẽ không còn đưa vào được số mới nào khác các số xác định theo Quy ước của chúng ta."* (Sách đã dẫn, tr. 65).

## 4. Mở rộng tiếp đến hệ thống số phức

Có lẽ ý niệm đầu tiên về số phức xuất hiện vào thế kỷ XVI bởi *H. Cardano* (1501–1576), *R. Bombelli* (1526–1572) và một số nhà toán học Italia khác. Ý niệm đó gắn liền với phát minh ra lời giải đại số các phương trình bậc ba. Cùng với phát minh đó người ta đã phát hiện ra một trường hợp kỳ lạ. Đó là trường hợp khi cả ba nghiệm của phương trình bậc ba (với hệ số thực) đều là nghiệm thực thì *bất luận thế nào trong lời giải đại số của phương trình bậc ba đó phép khai căn bậc ba của số phức là không tránh khỏi*. Và, chính Cardano đã gọi trường hợp này là *bất khả quy*.

Tên gọi số phức như ngày nay là do nhà toán học Pháp *L. Carnot* (1753–1823) đặt ra từ năm 1803. Trước đó, nói chung các biểu thức dạng $a + b\sqrt{-1},\ b \ne 0$ xuất hiện khi giải phương trình bậc hai và bậc ba đều được Cardano gọi là *"phần tử ngụy biện"*, còn *R. Descartes* (1596–1650) thì gọi là *"số ảo"* hay *"đại lượng ảo"*. Thậm chí *G. Leibniz* (1646–1716) đã gọi đại lượng ảo là *"loài lưỡng cư sống giữa thực và ảo"*, *I. Newton* thì *không xem đại lượng ảo thuộc khái niệm số*. Có lẽ những tên gọi này ít nhiều đều bắt nguồn từ sự hiện diện của biểu thức "đầy phi lý" trong trường số thực $\mathbb{R}$ mà họ gặp là $\sqrt{-1}$ (?).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/bombelli.webp' | relative_url }}" alt="Chân dung nhà toán học Italia Rafael Bombelli (1526–1572)">
  <figcaption>Rafael Bombelli (1526–1572)</figcaption>
</figure>

Năm 1572, *R. Bombelli* đã cho ra đời cuốn sách *"Đại số"* (1572) trong đó lần đầu tiên ông xác lập các quy tắc số học trên các số phức cho đến phép khai căn bậc ba. Do đó ông đã có công khắc phục trường hợp bất khả quy.

Ông xem các số thực và ký hiệu trừu tượng $\sqrt{-1} \stackrel{\text{def}}{=} i$ (ký hiệu Euler, 1777) là sánh ngang hàng với nhau rồi thực hiện các phép toán cộng và nhân chúng với nhau như đối với số bình thường. Kết quả thu được là các phép toán đó thỏa mãn các định luật của số học trong $\mathbb{R}$ là giao hoán, kết hợp và phân phối. Điều còn đặc biệt hơn là kết quả tính toán không dẫn đến bất cứ mâu thuẫn nào.

Trong tác phẩm *"Lịch sử toán học từ cổ đại đến đầu thế kỷ XIX"* (Nauka – Moscow, 1970) có đoạn viết: *"Chính R. Bombelli đã đưa ra tám quy tắc nhân các đại lượng ảo với các số thực và do đó ông là người đầu tiên đặt nền móng vững chắc cho lý thuyết số phức"*. Sử dụng ký hiệu của Euler, tám quy tắc đó có dạng:
$$(\pm 1)i = \pm i; \quad (+i)(+i) = -1; \quad (-i)(+i) = +1;$$
$$(\pm 1)(-i) = \mp i; \quad (+i)(-i) = 1; \quad (-i)(-i) = -1.$$

Nhờ những quy tắc này ông đã chứng tỏ được rằng mọi biểu thức chứa những *"phần tử ngụy biện"* của Cardano đều biểu diễn được dưới dạng $A + Bi;\ A, B \in \mathbb{R}$. *Trong trường hợp bất khả quy, nghiệm thực có thể coi là tổng của hai đại lượng ảo $a + bi$ và $a - bi;\ a, b \in \mathbb{R}$*.

Từ những luận giải đó đã dẫn người ta đến ý niệm mở rộng tập hợp số thực $\mathbb{R}$ bằng cách ghép thêm cho nó một phần tử là chính ký hiệu $i$ để thu được $\mathbb{R} \cup \{i\} = \mathbb{C}$ trong đó $\mathbb{C}$ là chữ cái đầu của từ *Complex*.

Do tất cả các phần tử của $\mathbb{R} \cup \{i\}$ có thể cộng, nhân với nhau một cách bình đẳng và vô hạn định trên cơ sở các quy tắc trên nên trong $\mathbb{R} \cup \{i\}$ phải chứa mọi đa thức hệ số thực có thể có với "đối số là $i$", trong đó đơn giản nhất là những đa thức bậc nhất đối với $i$ dạng $z = a + bi = a + ib$ với $a, b$ là những số thực tùy ý. Vào thế kỷ XVI – XVII người ta gọi chúng là *"những đại lượng ảo"*. Các phép toán trên các biểu thức này phải tuân thủ định nghĩa các phép toán trên các đa thức, trong đó theo quy tắc Bombelli thì $i^2 = -1$.

Từ những luận cứ và lý giải ở trên người ta đi đến định luật số học đã đúng trong tập hợp số phức:

**Định nghĩa.** Tập hợp các biểu thức dạng
$$z = a + bi,\ t = c + di,\ \dots \quad (a, b, c, d \in \mathbb{R})$$
được gọi là *tập hợp số phức* (ký hiệu là $\mathbb{C}$) và mỗi biểu thức đó được gọi là *một số phức* nếu trên $\mathbb{C}$ quan hệ bằng nhau, phép cộng và phép nhân được đưa vào theo các điều kiện sau đây:
1. *Quan hệ bằng nhau:* $a + bi = c + di \Leftrightarrow \begin{cases} a = c \\ b = d. \end{cases}$
2. *Phép cộng:* $(a + bi) + (c + di) = (a + c) + (b + d)i$.
3. *Phép nhân:* $(a + bi)(c + di) = (ac - bd) + (ad + bc)i$.

Các phép toán 2) và 3) bảo toàn các luật cơ bản của số học. Đối với các phép toán này còn tồn tại phép toán ngược là phép trừ và phép chia (cho số khác $0$). Đặc biệt phép khai căn thực hiện được vô hạn định và căn bậc $n$ của số phức là có $n$ giá trị.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/wessel.webp' | relative_url }}" alt="Chân dung nhà toán học Na Uy Caspar Wessel (1745–1818)">
  <figcaption>Caspar Wessel (1745–1818)</figcaption>
</figure>

Đến đây, nếu còn chút gì nghi ngờ đối với số ảo (số phức) thì có lẽ nó đã hoàn toàn tiêu tan khi nhà toán học Na Uy *C. Wessel* đưa ra minh họa hình học đầy đủ về số phức và các phép tính trên chúng trong công trình công bố năm 1799. *Đối với toán học ngày nay số ảo đã không ảo hơn chút nào so với chính các số thực...*

Điều đặc biệt cần lưu ý là *đối với các số phức người ta không định nghĩa được các khái niệm "lớn hơn" và "bé hơn". Do đó giữa các số phức với nhau không bao giờ được nối liền bởi dấu lớn hơn hoặc dấu bé hơn.*

Trở lên là con đường tiến hóa diệu kỳ của hệ thống số trong toán học. Về sau, *C. Weierstrass* (1815–1897) *đã xác lập rằng tập hợp số phức $\mathbb{C}$ không thể mở rộng thành tập hợp rộng hơn bằng cách ghép thêm số mới để trong tập hợp số rộng hơn thu được vẫn bảo toàn mọi phép toán và mọi định luật số học đã đúng trong tập hợp số phức.*

---

[^1]: R. Courant, H. Robbins, *Toán học là gì?*, Hà Nội – 1984.
[^2]: R. Courant, H. Robbins, *Sách đã dẫn*.
[^3]: A. Khinchin, *Giáo trình giản yếu giải tích toán học*, Hà Nội – 1961.
[^4]: A. Khinchin, *Sách đã dẫn*.
