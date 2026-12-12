---
layout: thtt_article
title: "Quá trình hình thành cơ sở của Giải tích toán học cổ điển"
slug: "qua-trinh-hinh-thanh-co-so-cua-giai-tich-toan-hoc-co-dien"
section: "Lịch sử toán học"
author: "Nguyễn Thùy Thanh (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 576
month: 6
year: 2025
magazine_pages: "29–34"
pages: "29–34"
lang: vi
permalink: /thtt/576/qua-trinh-hinh-thanh-co-so-cua-giai-tich-toan-hoc-co-dien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Giải tích toán học (GTTH) cổ điển là toàn bộ những phần toán học tương ứng với phần mà tổng hòa của nó có tên gọi lịch sử *"Giải tích các vô cùng bé"* liên kết các phép tính vi phân (PTVP) và phép tính tích phân (PTTP).

Giáo trình giải tích toán học thường được trình bày theo thứ tự: đầu tiên là PTVP và kế đó là PTTP. Nhưng sự phát triển lịch sử lại diễn ra theo trình tự ngược lại... Thuật ngữ GTTH theo nghĩa cổ điển được sử dụng chủ yếu trong chương trình và tài liệu giáo dục, đặc biệt ở những năm cuối của bậc Phổ thông và những năm đầu ở các trường kỹ thuật.

## I. CON ĐƯỜNG ĐẾN PHÉP TÍNH TÍCH PHÂN

Người ta cho rằng con đường đến với PTTP bắt nguồn từ bài toán tính diện tích của các hình.

### $1^\circ$. Định nghĩa hình học: Tích phân xem như diện tích

Tiền sử của PTTP bắt nguồn từ thời cổ điển xa xôi do nhu cầu tính toán các đại lượng hình học, cơ học, vật lý học, ... Nó được các nhà bác học cổ đại tiên đoán từ rất lâu trước khi nảy ra ý niệm về PTTP.

Người xưa hình thành ý niệm về tích phân thông qua định nghĩa hình học, trong đó *tích phân được xem như diện tích*. Xét cụ thể: Giả sử ta cần tính diện tích hình thang cong:

$$D = \{(x; y) : a \le x \le b, \ 0 \le y \le f(x)\},$$

trong đó $y = f(x)$ là hàm liên tục trên đoạn $[a; b]$. Người ta áp dụng phương pháp Archimedes xấp xỉ hình thang cong $D$ bởi các *hình bậc thang nội tiếp* và *ngoại tiếp* cấu thành từ các yếu tố sơ cấp mà kích thước xem như đã biết. Lấy tổng diện tích các yếu tố này người ta thu được diện tích tương ứng của hình bậc thang trong $S_*$ và ngoài $S^*$ thỏa mãn hệ thức $S_* < S(D) < S^*$. Tuy không nói rõ nhưng trong các trường hợp đã xét Archimedes đã xác lập được rằng $S^*$ đơn điệu giảm còn $S_*$ đơn điệu tăng và hiệu $S^* - S_*$ có thể làm cho bé tùy ý khi tăng số phần tử sơ cấp lên và giảm kích thước của chúng xuống. Từ đó ông thu được *Giới hạn chung* $S$ của $S^*$ và $S_*$. Giới hạn chung $S$ đó chính là diện tích $S(D)$ của hình thang cong $D$. Đó là cái mà sau này G. Leibniz gọi là *tích phân xác định từ $a$ đến $b$ của hàm $f(x)$*.

Trong tác phẩm *"Phỏng nón và phỏng cầu"* Archimedes thu được những kết quả tương đương với các hệ thức sau đây[^1]:

$$\int_0^a x\,dx = \frac{a^2}{2}, \qquad \int_0^a x^2\,dx = \frac{a^3}{3}, \qquad \int_0^a (x^2 + bx)\,dx = \int_0^a x^2\,dx + b\int_0^a x\,dx = \frac{a^3}{3} + \frac{ba^2}{2}.$$

Sau đây là ví dụ minh họa phương pháp Archimedes: *Tính tích phân $\displaystyle\int_{-1}^{4}(1 + x)\,dx$.*

Vai trò hình thang cong ở đây là tam giác vuông cân cạnh bằng $5$. Do đó diện tích của nó bằng $\dfrac{25}{2}$. Làm theo Archimedes, ta thực hiện phép phân hoạch đoạn $[-1; 4]$ thành $n$ đoạn con có chiều dài bằng nhau và bằng $\dfrac{5}{n}$:

$$\Delta x_j = [x_{j-1}; x_j] = \left[-1 + \frac{5(j-1)}{n}; -1 + \frac{5j}{n}\right], \qquad j = \overline{1, n}.$$

Do hàm $f(x) = 1 + x$ đơn điệu tăng nên giá trị bé nhất $m_j$ đạt được ở đầu mút bên trái $f(x_{j-1}) = \dfrac{5(j-1)}{n}$, còn giá trị lớn nhất $M_j$ đạt được ở đầu mút bên phải $f(x_j) = \dfrac{5j}{n}$ của đoạn $\Delta x_j$. Do đó:

$$S_*(n) = \sum_{j=1}^{n} m_j \Delta x_j = \sum_{j=1}^{n} f(x_{j-1})\frac{5}{n} = \frac{25}{n^2}\sum_{j=1}^{n}(j - 1); \qquad S^*(n) = \sum_{j=1}^{n} M_j \Delta x_j = \sum_{j=1}^{n} f(x_j)\frac{5}{n} = \frac{25}{n^2}\sum_{j=1}^{n} j.$$

Từ đó giới hạn chung của $S_*(n)$ và $S^*(n)$ là $\dfrac{25}{2}$ và

$$S^*(n) - S_*(n) = \frac{25}{n^2}\left(\sum_{j=1}^{n} j - \sum_{j=1}^{n}(j - 1)\right) = \frac{25}{n^2} \cdot n = \frac{25}{n}$$

có thể làm cho bé tùy ý. Như vậy $\displaystyle\int_{-1}^{4}(1 + x)\,dx = \dfrac{25}{2}$.

Tiếp theo, vào thế kỷ XI áp dụng phương pháp vét cạn nhà bác học đa tài Ả Rập tên châu Âu là *Alhazen* (965–1039) đã thu được kết quả mà theo ngôn ngữ ngày nay là tính được tích phân $\displaystyle\int_0^a x^4\,dx$ trong công trình của mình *"Về việc đo đạc vật thể dạng parabol"*. Sớm hơn một chút nhà toán học ở Bagdad là *Ibn-Korra* thu được kết quả về cầu phương chỏm parabol tương đương với tích phân $\displaystyle\int_0^a \sqrt{x}\,dx$. Đến thế kỷ XVII *P. Fermat* đã khái quát kết quả này với việc tính được tích phân $\displaystyle\int_0^a x^{\frac{m}{n}}\,dx$. Cũng ở thế kỷ XVII, trong một công trình của mình nhà toán học Italia *B. Cavalieri* (1598–1647) đã chứng minh được rằng $\displaystyle\int_0^a x^n\,dx = \dfrac{a^{n+1}}{n+1}$ với $n = 1, 2, \dots, 9$ (vào năm 1635 và 1647) bằng phương pháp hình học. Sau đó, P. Fermat đã chứng tỏ kết quả đó đúng với mọi số nguyên dương.

### $2^\circ$. Định nghĩa giải tích: Tích phân xem như giới hạn

Để phát biểu định nghĩa giải tích đối với tích phân xác định, người ta thực hiện phép phân hoạch đoạn $[a; b]$ thành các đoạn con bởi các điểm $x_j$, $j = 0, 1, 2, \dots, n$ sao cho $a = x_0 < x_1 < \dots < x_n = b$ và trong mỗi đoạn con $[x_{j-1}, x_j]$ chọn một điểm $\alpha_j$ tùy ý ($x_{j-1} \le \alpha_j \le x_j$) rồi lập tổng dạng

$$S_n = \sum_{j=1}^{n} f(\alpha_j)\Delta x_j, \qquad \Delta x_j = x_j - x_{j-1} \qquad (1).$$

Tổng dạng $(1)$ được gọi là *tổng tích phân* của hàm $f(x)$. Giả sử số $n \to \infty$ và số $\lambda = \max\lvert x_j - x_{j-1} \rvert$ dần đến $0$. Nếu khi đó tổng tích phân $S_n$ có giới hạn $S$ (tức là $\lim_{n \to \infty} S_n = S$) không phụ thuộc vào phép phân hoạch đoạn $[a; b]$ thành các đoạn con và không phụ thuộc vào cách chọn các điểm trung gian $\alpha_j$ thì số $S$ được gọi là *tích phân xác định* của hàm $f(x)$ từ $a$ đến $b$:

$$\int_a^b f(x)\,dx = \lim_{\substack{\lambda \to 0 \\ n \to \infty}} \sum_{j=1}^{n} f(\alpha_j)\Delta x_j \qquad (2).$$

Hàm $f(x)$ mà trên đoạn $[a; b]$ tồn tại tích phân xác định $(2)$ được gọi là *hàm khả tích* trên đoạn đó. Người ta đã chứng minh rằng: *Mọi hàm liên tục trên đoạn $[a; b]$ đều khả tích trên đoạn đó.*

Đến đây ta thấy rõ vì sao ở thế kỷ XVII PTTP không phát triển nhanh được vì suy đến cùng *cơ sở thật sự của định nghĩa tích phân* là khái niệm giới hạn chứ không phải là cái gì khác... mà lúc bấy giờ lý thuyết đó còn chưa ra đời... Nó chỉ ra đời vào đầu thế kỷ XIX với các công trình của *A. Cauchy* và các nhà toán học khác, còn định nghĩa $(2)$ được *B. Riemann* phát biểu lần đầu tiên vào giữa thế kỷ XIX.

### $3^\circ$. Một số công trình đã công bố về PTTP của G. Leibniz

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/portrait-leibniz.webp' | relative_url }}" alt="Chân dung G. Leibniz (1646–1716)">
  <figcaption>G. Leibniz (1646–1716).</figcaption>
</figure>

Chỉ hai năm sau khi ấn phẩm thứ nhất về PTVP ra đời (năm 1684) thì Leibniz cho ra đời ấn phẩm thứ hai với nhan đề *"Về hình học sâu sắc..."* (1686) trên tạp chí *Acta Eruditorum* (A.E). Trong công trình này ông trình bày các quy tắc của PTTP và đưa vào cả ký hiệu $\int f(x)\,dx$ trong đó ông không quên căn dặn là không được bỏ qua thừa số $dx$ dưới dấu tích phân. Ở đây dấu "$\int$" được tạo ra từ chữ "S biến thể" là chữ cái đầu của từ Latinh *Summa* là tổng. Ký hiệu *tích phân có cận* "$\int_a^b$" được *J. Fourier* (1768–1830) đề xuất khoảng 1819–1822.

Công trình này là ấn phẩm đầu tiên về PTTP của Leibniz. Trong công trình này Ông viết rằng: *"Vì $d\dfrac{y^2}{2} = y\,dy$ nên $\int y\,dy = \dfrac{y^2}{2}$ vì rằng ở đây ta như có tổng và hiệu hay là "$\int$" và "$d$" cùng ngược nhau như lũy thừa và căn thức trong phép tính thông thường"*. Do đó, trong ấn phẩm 1686 này Leibniz đã xác lập được mối quan hệ ngược nhau giữa PTVP và PTTP. Điều này cũng được nhà toán học Vương quốc Anh là *I. Barrow* phát hiện năm 1670 bằng phương pháp hình học trong tập *"Các bài giảng về hình học, Bài giảng X"* (1670). Nhưng trong bài báo của Leibniz việc nói về tính ngược nhau đó có ý nghĩa rất lớn đối với LSTH vì sự trình bày của ông ở đây được duy trì hàng thế kỷ...

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/portrait-barrow.webp' | relative_url }}" alt="Chân dung Isaac Barrow (1630–1677)">
  <figcaption>Isaac Barrow (1630–1677).</figcaption>
</figure>

Trong một công trình công bố năm 1693 sau đó, Leibniz lý giải quá trình lấy tích phân như sau: *"Bài toán tổng quát của phép cầu phương chung quy lại là tìm đường cong có quy luật xác định về độ dốc"*[^2] và ông lý giải điều đó là: *để tìm tích phân của hàm $f(x)$ cho trước cần tìm hàm $F(x)$ sao cho độ dốc $F'(x)$ chính là $f(x)$.* Tiếp theo, trong công trình công bố năm 1694 ông còn đưa vào *hằng số cộng "$+b$"* và lý giải rằng đó là hằng số tùy ý và *"Ở đây tôi muốn nhắc nhở điều đó vì nó thể hiện tính tổng quát của lời giải"*. Đây chính là hằng số tích phân mà ta vẫn dùng ngày nay.

## II. CON ĐƯỜNG ĐẾN PHÉP TÍNH VI PHÂN

### $1^\circ$. Đạo hàm xem như độ dốc

Vấn đề tìm phương pháp chung để dựng tiếp tuyến tại điểm bất kỳ của đường cong đã đặt ra mối quan tâm rất lớn của các nhà toán học thế kỷ XV–XVII. Một số trường hợp riêng của bài toán này đã được giải quyết từ thời cổ đại. Chẳng hạn *Euclid* đã để lại phương pháp dựng tiếp tuyến với đường tròn, *Archimedes* đã để lại phương pháp dựng tiếp tuyến với đường xoắn ốc mang tên ông; *Apollonius* để lại phương pháp dựng tiếp tuyến với elip, hyperbol và parabol. Tuy nhiên các nhà bác học cổ đại đã chưa giải toán đến tận cùng, tức là chưa tìm được phương pháp tổng quát phù hợp cho việc dựng tiếp tuyến với đường cong phẳng bất kỳ tại điểm tùy ý của nó. Cần lưu ý rằng thời đó người ta xem tiếp tuyến là đường thẳng gặp đường cong nhưng không cắt nó. (Rõ ràng đây không phải là định nghĩa hiện đại về tiếp tuyến).

Để xác định tiếp tuyến với đường cong cho trước $y = f(x)$ tại điểm $M_0 = (x_0, y_0)$, $y_0 = f(x_0)$ của nó người ta lấy thêm điểm $M = (x, y)$ của đường cong đó gần điểm $M_0$ rồi kẻ đường thẳng qua $M_0$ và $M$. Giả sử đường thẳng này lập với hướng dương của trục $Ox$ góc $\varphi$. Đó là một cát tuyến với độ dốc ($\equiv$ hệ số góc) bằng $\tan\varphi = \dfrac{\Delta y}{\Delta x}$ $(1)$, trong đó $\Delta x = x - x_0$, $\Delta y = y - y_0$. Giả sử $\Delta x \to 0$. Khi đó điểm $M_0$ đứng yên còn điểm $M$ chuyển động liên tục theo đường cong dần đến trùng với $M_0$. Đồng thời với đó, cát tuyến $M_0M$ quay xung quanh điểm $M_0$ và vị trí giới hạn (nếu có!) của các cát tuyến $M_0M$ được gọi là *tiếp tuyến* với đường cong tại điểm $M_0$.

Nếu $\alpha$ là góc lập bởi tiếp tuyến với hướng dương trục $Ox$ thì khi $M$ dần đến $M_0$ ta có góc $\varphi$ dần đến góc $\alpha$. Nếu tiếp tuyến không vuông góc với trục $Ox$ thì do tính liên tục của hàm $\tan\varphi$ khi điểm $M$ dần đến điểm $M_0$ ta có $\tan\varphi$ dần đến $\tan\alpha$, tức là độ dốc của cát tuyến dần đến giới hạn là độ dốc của tiếp tuyến. Nhưng $\tan\varphi = \dfrac{\Delta y}{\Delta x}$ nên từ đó ta thu được $\dfrac{\Delta y}{\Delta x}$ dần đến $\tan\alpha$ là độ dốc của tiếp tuyến.

Và vấn đề cơ bản đặt ra giờ đây là: *Tìm phương pháp tính độ dốc của tiếp tuyến?* Tiếp theo, nhà toán học hàng đầu của nước Anh là *I. Barrow* cũng đến với khái niệm đạo hàm thông qua con đường hình học, xem đạo hàm như độ dốc trong *"Các bài giảng về hình học, Bài giảng X"* (1670). Đáng tiếc là vào năm 1669 Barrow quyết định rời bỏ toán học, dành toàn bộ thời gian cho Thần học. Đồng thời với quyết định đó, ông rút khỏi Bộ môn toán. *"Ông đã trao lại cho Newton – học trò của ông – lãnh đạo Bộ môn toán và trao lại cho Newton toàn bộ các kết quả mà ông đã thu được trước đó"*[^3].

### $2^\circ$. Đạo hàm xem như giới hạn

Năm 1638 *P. Fermat* đã phát minh ra phương pháp tìm cực đại và cực tiểu mà bằng ngôn ngữ ngày nay có thể tóm tắt như sau: Giả sử ta cần tìm cực trị của hàm số $y = f(x)$. Để làm việc đó ông khai triển và biến đổi biểu thức $\dfrac{f(x + h) - f(x)}{h}$ thành dạng đa thức theo lũy thừa của $h$ và cắt bỏ mọi số hạng có chứa $h$ (tức là cho $h = 0$ mà ở đây ta ngầm hiểu điều đó tương đương với phép qua giới hạn khi $h \to 0$). Kết quả thu được sau đó cho triệt tiêu ($= 0$) và thu được một phương trình. Các nghiệm của phương trình này sẽ cho ta thông tin về cực trị[^4].

Ngày nay ta thấy rằng các tính toán của Fermat tương đương với tính giới hạn

$$\lim_{h \to 0} \frac{f(x + h) - f(x)}{h} \qquad (1)$$

và quy tắc tìm cực trị của ông đã để lại cho hậu thế. Định lý về điều kiện cần để hàm khả vi có cực trị gọi là *Định lý Fermat*.

Nếu giới hạn $(1)$ tồn tại thì nói chung nó nhận những giá trị khác nhau tại những điểm khác nhau. Do đó nó là một hàm số và người ta ký hiệu là $f'(x)$ và gọi là *đạo hàm* của hàm $f(x)$. Thuật ngữ *"đạo hàm"* trong tiếng Pháp là *derivée* được dùng đầu tiên bởi nhà toán học Pháp là *L. Arbogast* (1759–1803) trong cuốn sách của ông *"Tính đạo hàm"* (1800). Thuật ngữ này sau đó được *Lagrange* dùng với ký hiệu $y'$ và $f'(x)$, còn *Cauchy* thì sử dụng chữ cái đầu để chỉ đạo hàm $Df(x)$.

### $3^\circ$. G. Leibniz với PTVP

Khái niệm cơ sở của nhà bác học thiên tài G. Leibniz không phải là đạo hàm mà là *vi phân*. Đầu tiên, số gia của hoành độ – tức là hiệu vô cùng bé $x - x_0$ được ông chỉ là $dx$, trong đó $d$ là chữ cái đầu của từ Latinh *differentia* có nghĩa là hiệu, số gia tương ứng $y - y_0$ được chỉ là $dy$. Do đó ký hiệu được dùng ngày nay là $\dfrac{dy}{dx}$ bắt nguồn từ Leibniz. Đến giữa thế kỷ XVIII *L. Euler* viết $\Delta x = x - x_0$, $\Delta y = y - y_0$ và ký hiệu đạo hàm lại có dạng $\dfrac{dy}{dx} = \lim_{\Delta x \to 0} \dfrac{\Delta y}{\Delta x}$.

Tháng 5 năm 1684 Leibniz cho công bố các kết quả mà ông thu được trong tác phẩm *"Phương pháp mới về cực đại và cực tiểu..."* trong tạp chí *Acta Eruditorum* (A.E) với bản thảo đã xuất hiện ở tòa soạn ngay từ năm 1682. Ấn phẩm chỉ vỏn vẹn sáu trang tạp chí này đã trình bày cô đọng – tinh tế về bản chất và nội dung của PTVP. Trong bài báo này Leibniz đã gọi *"Phương pháp mới..."* của mình là PTVP và đưa ra ký hiệu đặc biệt $d$ để biểu diễn các vi phân. Ông đã trình bày một cách rõ ràng mạch lạc (không chứng minh) các quy tắc và thuật toán tính đạo hàm của hàm số. Đồng thời ông cũng đưa ra chỉ dẫn áp dụng các vi phân để khảo sát cực trị hàm số. Về nghệ thuật ký hiệu, đến nay người ta vẫn cho rằng hệ thống ký hiệu của ông hoàn thiện đến mức gần như không thay đổi gì cho đến nay. Điều đặc biệt là chính ông và học trò *J. Bernoulli* đã thống nhất đặt ra hai thuật ngữ PTTP và PTVP. Nhiều nhà LSTH xem năm 1684 là năm sinh của Phép tính vi phân.

Phép tính tìm đạo hàm $f'(x)$ của hàm $f(x)$ cho trước được gọi là *phép tính đạo hàm* của hàm số đó. Sự nghiên cứu các quy tắc tính đạo hàm và các tính chất của đạo hàm được gọi là PTVP. Khái niệm vi phân hàm số bắt nguồn từ Leibniz đó là tích của đạo hàm nhân với số gia của đối số:

$$dy = y'\Delta x \Rightarrow dy = y'\,dx = f'(x)\,dx \quad (\text{do } dx = \Delta x).$$

Từ đó $\dfrac{dy}{dx} = f'(x)$ và do vậy mà Leibniz đã gọi *"đạo hàm là tỷ số của các vi phân"*. Từ định nghĩa đạo hàm và hệ thức $dy = f'(x)\,dx$ người ta lập được *Bảng các đạo hàm và vi phân các hàm sơ cấp cơ bản* và sau đó là thuật toán tìm đạo hàm. Ở đây hàm sơ cấp cơ bản được hiểu là: hàm hằng $y = c$; hàm lũy thừa $y = x^\alpha$; hàm mũ $y = a^x$ ($a > 0$); hàm lôgarit $y = \log_a x$ ($a > 0, a \ne 1$); các hàm lượng giác $y = \sin x, \dots, y = \cot x$ và các hàm lượng giác ngược $y = \arcsin x, \dots, y = \operatorname{arccot} x$. Mọi hàm thu được từ các hàm sơ cấp cơ bản nhờ áp dụng một số hữu hạn lần các phép tính số học và phép hợp hàm được gọi một cách đơn giản là *hàm sơ cấp*.

### $4^\circ$. Ví dụ

Ta xét hàm $y = \lvert x \rvert$.

(i) Hàm $y = \lvert x \rvert$ liên tục với $\forall x$ vì rằng $\lvert \Delta y \rvert = \bigl\lvert \lvert x + \Delta x \rvert - \lvert x \rvert \bigr\rvert \le \lvert x + \Delta x - x \rvert = \lvert \Delta x \rvert \to 0$ khi $\Delta x \to 0$.

(ii) Đối với hàm đã cho ta có $\dfrac{\Delta y}{\Delta x} = \dfrac{\lvert x + \Delta x \rvert - \lvert x \rvert}{\Delta x}$.
- Nếu $x > 0$ thì $x + \Delta x > 0$ với $\Delta x$ đủ bé và do đó $\dfrac{\Delta y}{\Delta x} = \dfrac{x + \Delta x - x}{\Delta x} = \dfrac{\Delta x}{\Delta x} = 1$.
- Nếu $x < 0$ thì $x + \Delta x < 0$ với $\Delta x$ đủ bé và $\dfrac{\Delta y}{\Delta x} = \dfrac{-(x + \Delta x) - (-x)}{\Delta x} = -\dfrac{\Delta x}{\Delta x} = -1$.

Như vậy $y' = \lvert x \rvert' = \lim_{\Delta x \to 0}\dfrac{\Delta y}{\Delta x} = \begin{cases} 1 & \text{khi } x > 0 \\ -1 & \text{khi } x < 0. \end{cases}$

Bây giờ ta xét điểm $x = 0$. Tại đây ta có $\dfrac{\Delta y}{\Delta x} = \dfrac{\lvert \Delta x \rvert}{\Delta x}$. Nếu $\Delta x > 0$ thì $\lvert \Delta x \rvert = \Delta x$, do đó $\lim_{\Delta x \to 0^+}\dfrac{\Delta y}{\Delta x} = 1$. Nếu $\Delta x < 0$ thì $\lvert \Delta x \rvert = -\Delta x$, do đó $\lim_{\Delta x \to 0^-}\dfrac{\Delta y}{\Delta x} = -1$. Như vậy tại điểm $x = 0$ hàm $y = \lvert x \rvert$ có đạo hàm bên phải bằng $1$ và có đạo hàm bên trái bằng $-1$. Điều đó chứng tỏ rằng tại điểm $x = 0$ hàm $y = \lvert x \rvert$ không có đạo hàm.

Ví dụ này chứng tỏ rằng tồn tại hàm liên tục khắp nơi nhưng không có đạo hàm tại một điểm nào đó. Năm 1875 nhà toán học Đức *K. Weierstrass* đã xây dựng ví dụ hàm liên tục khắp nơi nhưng không có đạo hàm tại bất cứ điểm nào. Ví dụ này đã đặt ra cho các nhà toán học vấn đề có tính nguyên tắc về mức độ tin cậy vào biểu tượng cảm tính của chúng ta, về vấn đề trực giác trong toán học, về tính chính xác của các chứng minh... Chính sự kiện này đã làm cho nhà toán học vĩ đại Pháp *H. Poincaré* phải thốt lên: *"Không hiểu trực giác có thể đánh lừa chúng ta đến độ nào!"*.

## III. TÍNH TÍCH PHÂN THEO NGUYÊN HÀM. ĐỊNH LÝ CƠ BẢN CỦA GIẢI TÍCH

### $1^\circ$. Khái quát về nguyên hàm

Trong công trình *"Về hình học sâu sắc..."* (1686) của mình, xuất phát từ khái niệm tích phân xác định Leibniz đã đi đến khái niệm hàm $F(x)$ là *nguyên hàm* đối với hàm $f(x)$[^5]. Theo định nghĩa, *hàm $F(x)$ được gọi là nguyên hàm đối với hàm $f(x)$ trong một khoảng (hay đoạn) cho trước nếu khắp nơi trong khoảng hay đoạn ấy $f(x)$ là đạo hàm của $F(x)$, tức là $F'(x) = f(x)$ hay là $dF(x) = f(x)\,dx$.*

Theo định nghĩa nguyên hàm, lời giải của bài toán tìm nguyên hàm là không duy nhất. Chẳng hạn, nguyên hàm của hàm $f(x) = 2x$ là $F(x) = x^2$ vì $(x^2)' = 2x$. Nhưng $x^2 + 2$, $x^2 - 3$, ... cũng là nguyên hàm của nó, và nói chung $x^2 + C$ cũng là nguyên hàm của nó, trong đó $C$ là hằng số tùy ý.

Đối với lịch sử, một nguyên hàm của hàm $f(x)$ thường được gọi là *tích phân* của $f(x)$ và phép tìm nguyên hàm của một hàm cho trước được gọi là *phép tích phân*. Ký hiệu chuẩn của tích phân là $\int f(x)\,dx$ và được đọc là *"tích phân của hàm $f(x)\,dx$"*. Ký hiệu này được Leibniz đưa vào năm 1686.

Theo định nghĩa, đẳng thức $\int f(x)\,dx = F(x)$ là tương đương với đẳng thức $\dfrac{d}{dx}F(x) = f(x)$. Do đó kết quả của phép tính tích phân $\int$ là nguyên hàm. Từ đó suy ra kết luận rằng PTVP và PTTP là hai phép toán ngược nhau tương tự như phép cộng và phép trừ, phép nhân và phép chia, phép nâng lên lũy thừa và phép khai căn.

Các tính chất cơ bản của nguyên hàm:

i) $\dfrac{d}{dx}\Bigl[\int f(x)\,dx\Bigr] = f(x)$ hay $d\int f(x)\,dx = f(x)\,dx$.

ii) $\int F'(x)\,dx = F(x) + C$ hay $\int dF(x) = F(x) + C$.

Thông thường người ta viết $\int f(x)\,dx = F(x) + C$, trong đó $C$ là *hằng số tích phân* ($\equiv$ hằng số tùy ý) còn $f(x)\,dx$ là *biểu thức dưới dấu tích phân*, $f(x)$ là *hàm dưới dấu tích phân*. Áp dụng tính ngược nhau của hai phép toán vi phân và tích phân cũng như hệ thức $dF(x) = f(x)\,dx$ ta có thể lập *Bảng tích phân các hàm sơ cấp cơ bản*. Chẳng hạn:

$$d(x^3) = 3x^2\,dx \Rightarrow \int 3x^2\,dx = x^3 + C;$$

$$d(\tan x) = \frac{dx}{\cos^2 x} \Rightarrow \int \frac{dx}{\cos^2 x} = \tan x + C;$$

$$d\left(\frac{a^x}{\ln a}\right) = a^x\,dx \Rightarrow \int a^x\,dx = \frac{a^x}{\ln a} + C \quad (a > 0, a \ne 1).$$

Để kết thúc phần đại cương về nguyên hàm, ta lưu ý rằng: sự nghiên cứu về phép tích phân các hàm và về tính chất của các nguyên hàm của chúng được gọi là *Phép tính tích phân*. Cùng với PTVP nó tạo nên cơ sở quan trọng nhất của Giải tích toán học cổ điển.

### $2^\circ$. Định lý cơ bản của Giải tích

Đến đây ta có thể đưa ra hai điều kết luận sau đây:
i) Tích phân xác định từ $a$ đến $b$ của hàm $f(x)\,dx$ là một số.
ii) Tích phân $\int f(x)\,dx$ là nguyên hàm của hàm dưới dấu tích phân, tức là nó xác định một họ hàm $F(x) + C$.

Bây giờ giả sử $f(x)$ là hàm liên tục trên đoạn $[a; b]$ và giả sử ta xét tích phân $\int_a^b f(x)\,dx$. Vì tích phân này tồn tại trên đoạn $[a; b]$ nên nó cũng tồn tại trên đoạn con $[a; x] \subset [a; b]$, $a \le x \le b$. Từ đó người ta có thể xét tích phân từ $a$ đến $x$ của hàm $f(t)\,dt$ và gọi đó là *tích phân với cận trên biến thiên*. Nếu ta xem cận dưới $a$ cố định còn cận trên $x$ biến thiên từ $a$ đến $b$ thì tích phân đó sẽ xác định một hàm của đối số $x$. Ta ký hiệu hàm đó là $F(x) = \displaystyle\int_a^x f(t)\,dt$ $(1)$.

Hàm $F(x)$ biểu diễn diện tích của hình thang cong nằm dưới đường cong $y = f(t)$ với đáy từ điểm $t = a$ đến điểm $t = x$, $a < x \le b$ và diện tích đó biến thiên khi $x$ biến thiên. Do đó khi $x = a$ thì $F(a) = \displaystyle\int_a^a f(t)\,dt = 0$.

Hàm $(1)$ có đặc trưng đặc biệt sau đây được xem là *Định lý cơ bản của Giải tích*: *Đạo hàm của tích phân $(1)$ theo cận trên biến thiên $x$ của nó là bằng hàm dưới dấu tích phân tại điểm $t = x$, tức là*

$$\frac{d}{dx}\left(\int_a^x f(t)\,dt\right) = f(x) \qquad (2).$$

Như vậy, phép toán tích phân từ hàm $f(x)$ đến hàm $F(x)$ bị triệt tiêu bởi phép toán vi phân ngược với nó tác dụng lên $F(x)$. Theo định nghĩa nguyên hàm, từ $(2)$ người ta đi đến kết luận rằng tích phân $\displaystyle\int_a^x f(t)\,dt$ là một nguyên hàm của hàm $f(x)$. Từ đó người ta đi đến điều khẳng định về sự tồn tại nguyên hàm: *Mọi hàm liên tục đều có nguyên hàm và tích phân $\displaystyle\int_a^x f(t)\,dt$ là một trong các nguyên hàm của nó.*

### $3^\circ$. Công thức cơ bản của PTTP

Như vậy nếu biết tìm tích phân của hàm $f(x)$ đã cho trong đoạn $[a; x]$ bất kỳ thì người ta cũng biết tìm một trong những nguyên hàm của $f(x)$ và do đó biết được mọi nguyên hàm của hàm đó. Kết quả này cho phép người ta giải bài toán ngược: *biết một trong những nguyên hàm của hàm liên tục $f(x)$ trong đoạn $[a; b]$, hãy tìm tích phân từ $a$ đến $b$ của $f(x)\,dx$.*

Thật vậy, giả sử $G(x)$ là một nguyên hàm bất kỳ của $f(x)$. Theo định lý cơ bản thì $F(x) = \displaystyle\int_a^x f(t)\,dt$ cũng là nguyên hàm của $f(x)$. Từ đó $F(x) = G(x) + C$ trong đó $C$ là hằng số cộng tùy ý. Ta xác định hằng số $C$ từ điều kiện $F(a) = \displaystyle\int_a^a f(t)\,dt = 0$. Do đó $F(a) = 0 = G(a) + C \Rightarrow C = -G(a)$. Vì vậy tích phân xác định từ $a$ đến $x$ thỏa mãn hệ thức $F(x) = \displaystyle\int_a^x f(t)\,dt = G(x) - G(a)$ và sau khi thay $x = b$ ta thu được

$$F(b) = \int_a^b f(t)\,dt = G(b) - G(a) \qquad (3).$$

Đó là *công thức Newton–Leibniz*, công thức cơ bản của PTTP. Nó hoàn toàn không phụ thuộc vào nguyên hàm. Thật vậy, vì mọi nguyên hàm $H(x)$ chỉ khác $G(x)$ một hằng số cộng nên $H(x) = G(x) + C$ và $H(b) - H(a) = (G(b) + C) - (G(a) + C) = G(b) - G(a)$. Để thể hiện sự liên hệ giữa tích phân và nguyên hàm về mặt hình thức người ta viết công thức $(3)$ dưới dạng

$$\int_a^b f(x)\,dx = \left.\int f(x)\,dx\right\rvert_a^b,$$

trong đó $\int f(x)\,dx$ là một trong các nguyên hàm của hàm $f(x)$.

**Ví dụ.**
1) $\displaystyle\int_2^4 x^2\,dx = \left.\frac{x^3}{3}\right\rvert_2^4 = \frac{64}{3} - \frac{8}{3} = 18\frac{2}{3}$.
2) $\displaystyle\int_1^2 2^x\,dx = \left.\frac{2^x}{\ln 2}\right\rvert_1^2 = \frac{2}{\ln 2}$.

Newton và Leibniz đã tạo ra bước ngoặt vĩ đại trong toán học. Bước ngoặt đó đã tạo điều kiện cho sự phát triển của toán học như một trong những biểu tượng của giai đoạn văn minh sau Archimedes. Thời điểm lịch sử khi người ta biết tính tích phân theo nguyên hàm bỏ qua phép tính lấy tổng và chuyển qua giới hạn là một bước ngoặt trong sự phát triển của tính tích phân. Chỉ sau thời kỳ đó PTTP mới phát triển được một cách rực rỡ... và giải tích toán học cổ điển mới thật sự ra đời...

---

[^1]: G. I. Gleizer, *LSTH trong nhà trường*, M-1983, tr. 105 (tiếng Nga).
[^2]: L. S. Freimann, *Những nhà phát minh toán cao cấp*, M-1968, tr. 110–111.
[^3]: L. S. Freimann, *Sách đã dẫn*, tr. 10, 72.
[^4]: *Bách khoa toàn thư toán học*, Mos.-1988, tr. 200 (tiếng Nga).
[^5]: Nguyên hàm có tên Latinh là *primitivus* $\equiv$ nguyên thủy $\equiv$ nguyên sơ. Thuật ngữ "nguyên hàm" được Lagrange đưa vào năm 1797.
