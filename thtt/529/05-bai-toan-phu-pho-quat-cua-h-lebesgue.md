---
layout: thtt_article
title: "Hơn một thế kỷ tìm kiếm lời giải bài toán phủ phổ quát của H. Lebesgue"
slug: "05-bai-toan-phu-pho-quat-cua-h-lebesgue"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 529
month: 7
year: 2021
magazine_pages: "15–18"
pages: "15–18"
lang: vi
permalink: /thtt/529/05-bai-toan-phu-pho-quat-cua-h-lebesgue/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

**Bài toán bao phủ phổ quát** lần đầu tiên được đặt ra bởi *Henri Lebesgue* (Pháp) trong một bức thư gửi cho nhà toán học đồng nghiệp *Julius Pál* (Hungary) vào năm 1914. Bài toán liên quan tới khái niệm về vùng có đường kính $1$ (đây là một tập hợp các điểm trong mặt phẳng mà không có hai điểm nào cách nhau quá $1$ đơn vị) và khái niệm phủ phổ quát.

Nếu một tập hợp các điểm có đường kính $1$ có thể nằm gọn bên trong một tập hợp khác qua các phép tịnh tiến, quay và phản xạ thì chúng ta nói tập hợp thứ hai *"phủ"* tập hợp đầu tiên (giống như một miếng vá che một lỗ thủng trên áo). *"Tấm phủ phổ quát"* là một vùng phẳng có thể bao phủ toàn bộ tập hợp các hình phẳng có đường kính $1$ và **bài toán phủ phổ quát của Lebesgue** yêu cầu tìm **tấm phủ phổ quát lồi nhỏ nhất** (trong đó *"lồi"* nghĩa là tấm phủ không có vết lõm và *"nhỏ nhất"* có nghĩa là phủ có diện tích tối thiểu). Điều đáng ngạc nhiên là một bài toán hình học có vẻ *đơn giản* như vậy vẫn chưa được giải quyết trọn vẹn trong hơn $100$ năm qua.

Trước đó năm 1910 *Heinrich Jung* đã chỉ ra rằng *"bất kỳ hình phẳng nào có đường kính $1$ đều có thể được bao phủ bởi một hình tròn bán kính $\dfrac{1}{\sqrt{3}}$"*. *Pál* đã nghiên cứu vấn đề sâu hơn và công bố một định lý vào năm 1920, xem [1].

**Định lý 1 (Pál).** *Bất kỳ hình phẳng nào có đường kính $1$ đều có thể được bao trong một hình lục giác đều với các cạnh $\dfrac{\sqrt{3}}{3}$ và trong một hình lục giác đều nhỏ hơn, nói chung, điều đó là không thể.*

Chúng ta nội tiếp một đường tròn ở trong lục giác đang xét, chọn hai đỉnh không kề nhau, mà cũng không đối nhau theo đường kính và cắt khỏi nó hai đỉnh kề với các đỉnh này của tam giác bằng các đường thẳng tiếp tuyến với đường tròn đang xét và vuông góc với đường kính của hình lục giác đi ra từ các đỉnh này. Hình bát giác kết quả cũng là một "tấm phủ phổ quát" của các hình phẳng có đường kính $1$.

Theo chỉ dẫn dưới đây bạn đọc có thể tự mình hoàn thiện việc chứng minh Định lý Pál.

**Chỉ dẫn chứng minh.** Chọn một đoạn thẳng $l$ tùy ý và kẹp hình này giữa các đường thẳng hỗ trợ song song với $l$. Vì chúng có một điểm thuộc hình nên chiều rộng của dải giữa các đoạn thẳng này không vượt quá $1$. Quay đường thẳng $l$ một góc $60^\circ$ theo chiều kim đồng hồ và lặp lại phép dựng đã chỉ ra ở trên, chúng ta sẽ có thêm một dải nữa bao phủ hình này. Xoay đường $l$ thêm một góc $60^\circ$ nữa, chúng ta sẽ có dải thứ ba. Giao điểm của $3$ dải này là một hình lục giác đều bao phủ hình phẳng này. Xét hai cạnh đối diện của nó, nằm trên các cạnh của dải thứ nhất. Nếu độ dài của chúng không bằng nhau, thì bạn có thể cân bằng chúng theo cách sau.

Hình lục giác xây dựng được xác định duy nhất dọc theo hướng của đường thẳng $l$. Chúng ta bắt đầu quay liên tục đường thẳng $l$ theo chiều kim đồng hồ. Đối với mỗi vị trí mới của nó $l(\varphi)$ (được xác định bởi góc quay $\varphi$), xét một lục giác đều có góc bằng nhau được dựng dọc theo đường thẳng $l(\varphi)$ và ký hiệu độ dài các cạnh của nó được xác định ở trên qua $a(\varphi)$ và $b(\varphi)$. Có thể kiểm tra rằng $a(\varphi)$ và $b(\varphi)$ là các hàm tuần hoàn liên tục với chu kỳ $2\pi$, và hiển nhiên rằng $a(\varphi + \pi) = b(\varphi),\ b(\varphi + \pi) = a(\varphi)$. Vì hàm liên tục $f(\varphi) = a(\varphi) - b(\varphi)$ ở hai đầu đoạn $[0, \pi]$ nhận các giá trị có các dấu khác nhau
$$f(0) = a(0) - b(0) = b(\pi) - a(\pi) = -f(\pi),$$
nên tại một điểm nào đó của đoạn này $f(\varphi)$ bằng $0$, tức là tồn tại một số $\varphi_0$ để $b(\varphi_0) = a(\varphi_0)$, vì vậy khi chọn $l = l(\varphi_0)$, các cạnh đối diện của $a$ và $b$ bằng nhau trong lục giác đã dựng. Nếu khoảng cách giữa chúng nhỏ hơn $1$ thì ta có thể tăng lên $1$ để hình lục giác đều mở rộng ra nhưng hai cạnh đối diện vẫn bằng nhau. Xét một cặp cạnh đối diện khác (không nhất thiết phải bằng nhau) và tăng (nếu cần) khoảng cách giữa chúng để cạnh $a$ và $b$ vẫn bằng nhau như trước. Lặp lại phép biến đổi này (nếu cần), ta sẽ nhận được một hình lục giác bao gồm các cạnh $a$ và $b$ bằng nhau, trong đó khoảng cách giữa tất cả các cặp cạnh đối diện bằng $1$. Hình lục giác này dọc theo độ dài của cạnh $a$ được xác định duy nhất nếu nó tồn tại. Nếu độ dài của $a$ bằng $\dfrac{1}{\sqrt{3}}$, thì nó sẽ chính xác. Nếu độ dài $a$ nhỏ hơn $\dfrac{1}{\sqrt{3}}$ và khoảng cách giữa tất cả các cặp cạnh đối diện vẫn bằng $1$, thì cạnh $b$ sẽ lớn hơn $\dfrac{1}{\sqrt{3}}$, có nghĩa là trường hợp này là không thể có. Tương tự, trường hợp $a > \dfrac{1}{\sqrt{3}}$ là không thể có. Do đó, phủ được xây dựng là một hình lục giác đều với các cạnh $\dfrac{1}{\sqrt{3}}$ và chiều rộng $1$.

Chúng ta nội tiếp một hình tròn trong hình lục giác đang xét và cắt khỏi nó sáu hình tam giác kề với các đỉnh của nó bằng các đường thẳng tiếp tuyến với hình tròn này tại giao điểm của nó bởi các đường chéo của nó. Vì khoảng cách giữa các tam giác đối diện không nhỏ hơn $1$ nên sẽ không có một điểm bên trong nào của chúng bị che bởi tấm phủ. Sẽ có ít nhất ba hình tam giác trống như vậy, và hai trong số chúng chắc chắn sẽ không liền nhau, nhưng cũng không đối diện. Cắt chúng ra, chúng ta sẽ có một tấm phủ cho hình này.

Hình lục giác đều của Pál (nội tiếp trong hình tròn Jung) có diện tích $0{,}86602540\dots$ và tấm phủ có diện tích nhỏ hơn được ông tìm thấy (bằng cách cắt bỏ đi $2$ hình tam giác nhỏ màu đỏ khỏi lục giác đều này) có diện tích $0{,}84529946\dots$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-05-1.svg' | relative_url }}" alt="Hình 1: Lục giác đều của Pál và 2 tam giác nhỏ cắt bỏ">
  <figcaption>Hình 1: Lục giác đều của Pál và hai hình tam giác cắt bỏ tạo thành hình bát giác phủ phổ quát</figcaption>
</figure>

Năm 1936, *Roland Sprague* [2] chỉ ra rằng một khu vực của Pál bao phủ gần một góc được giới hạn bởi hai vòng cung có thể bị loại bỏ thêm tạo ra một tấm phủ phổ quát có diện tích là $0{,}844137708435\dots$ Đến năm 1992, *Hansen* [3] đã giảm bớt diện tích này hơn nữa bằng cách loại bỏ thêm hai mảnh bé xíu từ hình lục giác của Pál, ông tuyên bố rằng diện tích của những vùng này là $4 \times 10^{-11}$ và $6 \times 10^{-18}$. Hóa ra ông đã tính toán sai. Thực ra diện tích của hai vùng đó là $3{,}7507 \times 10^{-11}$ và $8{,}4460 \times 10^{-21}$. Khi đó tấm phủ phổ quát của *Hansen* có diện tích là $0{,}844137708416\dots$ Cải tiến này là quá nhỏ so với sự giảm diện tích tấm phủ của *Sprague*. Hình 2 dưới đây tổng kết các sự cắt giảm (màu đỏ) để có tấm phủ phổ quát có diện tích nhỏ hơn (hình của *Philip Gibbs*).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-05-2.svg' | relative_url }}" alt="Hình 2: Phủ phổ quát lồi tối thiểu từ các kết quả đến năm 1992">
  <figcaption>Hình 2: Phủ phổ quát lồi tối thiểu từ các kết quả đến năm 1992 (Jung, Pál, Sprague, Hansen)</figcaption>
</figure>

Vào năm 2014, *Philip Gibbs* (nhà toán học nghiệp dư) đã chạy mô phỏng máy tính trên $200$ hình phẳng có đường kính $1$ được tạo ngẫu nhiên. Những mô phỏng đó cho thấy ông có thể cắt bớt một số khu vực xung quanh góc trên cùng của tấm phủ phổ quát nhỏ nhất trước đó. Ông đã biến các mô phỏng đó thành một chứng minh [4]. Cùng các cộng sự ông đã hoàn thiện chứng minh đó (khá phức tạp) để có được kết quả xuất sắc (xem [5]).

**Định lý 2.** *Tồn tại một phủ phổ quát (của các tập có đường kính $1$) có diện tích nhỏ hơn hoặc bằng $0{,}8441153$.*

Trong chứng minh đó *Gibbs* đã tìm ra cách loại bỏ bớt đi một diện tích lớn hơn khoảng một triệu lần so với diện tích bị loại bỏ của Hansen: một con số khổng lồ $2{,}233 \times 10^{-5}$. Nhờ đó ông đã tạo ra một tấm phủ phổ quát có diện tích là $0{,}844115376859\dots$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/art05-philip-gibbs.webp' | relative_url }}" alt="Nhà toán học Philip Gibbs">
  <figcaption>Nhà toán học Philip Gibbs đã giảm kích thước của tấm phủ phổ quát nhỏ nhất được biết đến bằng cách sử dụng các kỹ thuật lấy cảm hứng từ com pa và thước thẳng</figcaption>
</figure>

*P. Gibbs* tự tin rằng mình có thể làm tốt hơn thế. Trong một thông báo được đăng trực tuyến gần đây, ông cho biết đã xây dựng được một tấm phủ phổ quát có diện tích chỉ là $0{,}84409359$. Chiến lược của ông là di chuyển tất cả các hình phẳng có đường kính $1$ vào một góc của tấm phủ phổ quát mà ông đã tìm thấy vài năm trước đó, sau đó loại bỏ bất kỳ khu vực nào còn lại ở góc đối diện. Tuy nhiên, việc đo lường chính xác việc cắt giảm diện tích đã được chứng minh là chính xác. Các kỹ thuật *Gibbs* sử dụng đều chỉ là hình học sơ cấp, nhưng ông phải thực hiện với độ chính xác có thể khiến mọi người phải khâm phục.

Tại sao họ chỉ có thể cắt bỏ được ít thế? Do năm 2005, *Peter Brass* và *Mehrbod Sharifi* đã chứng minh rằng *"không có tấm phủ phổ quát nào (của các tập có đường kính $1$) có thể nhỏ hơn $0{,}832$"* bằng cách kết hợp hình tròn và hình tam giác với một ngũ giác đều [6], do vậy ta thấy rằng không thể cắt bỏ quá nhiều diện tích so với kỷ lục hiện tại.

*Bạn đọc thân mến!* Vậy là con đường đi tìm lời giải của bài toán vẫn còn đang được tiếp tục, các nhà toán học hy vọng sẽ sớm có lời giải của bài toán này. Hy vọng có sự tiếp sức của các bạn trẻ yêu toán Việt Nam.

Trong không gian ba chiều, các định lý phủ phổ quát sau đây đã được biết đến. Công trình đầu tiên thuộc về nhà toán học người Mỹ *Gale*.

**Định lý 3 (Gale).** *Mỗi vật thể không gian có đường kính $1$ có thể được bao phủ bởi một tứ diện đều với cạnh $\sqrt{6}$ và một hình bát diện đều có cạnh $\dfrac{\sqrt{6}}{2}$.*

Công trình thứ hai đã được chứng minh một cách độc lập bởi nhà toán học Israel *Grünbaum* và nhà toán học Hungary *Heppes*.

**Định lý 4 (Grünbaum–Heppes).** *Chúng ta cắt khỏi một hình bát diện đều có cạnh $\dfrac{\sqrt{6}}{2}$ ba hình chóp kề với ba đỉnh của nó bởi những mặt phẳng song song với các mặt phẳng chéo của hình bát diện và tiếp xúc với hình cầu nội tiếp hình bát diện. Ta nhận được khối đa diện $11$-mặt là một phủ phổ quát cho các vật thể có đường kính đơn vị.*

Bạn đọc có thể xem chứng minh của các định lý này trong [7].

Vào năm 1997, *V.V. Makeev* đã chỉ ra rằng phủ phổ quát của bất kỳ tập hợp đường kính $1$ nào cũng là một khối hình thoi — một khối đa diện được giới hạn bởi $12$ mặt thoi giống nhau, có khoảng cách giữa các mặt song song là $1$. Hơn nữa, ông đã chỉ ra rằng có thêm ba mặt nữa là một mặt phẳng như trong trường hợp của một khối bát diện.

## Tư liệu tham khảo

- [1] Julius (Gyula) Pál, *"Über ein elementares Variationsproblem"*, Danske Mat.-Fys. Meddelelser III. 2. (1920).
- [2] Roland P. Sprague, *"Über ein elementares Variationsproblem"*, Matematiska Tidsskrift Ser. B: 96–99, (1936).
- [3] H.C. Hansen, *"Small Universal covers for sets of unit diameter"*, Geometriae Dedicata 42 (1992) 205–213.
- [4] Philip E. Gibbs, *"A New Slant on Lebesgue's Universal Covering Problem"*, arXiv:1401.8217, (2014).
- [5] John C. Baez, Karine Bagdasaryan, Philip E. Gibbs, *"The Lebesgue Universal Covering Problem"*, Journal of Computational Geometry 6(1), 288–299, (2015).
- [6] P. Brass, M. Sharifi, *"A lower bound for Lebesgue's universal cover problem"*, International Journal on Computational Geometry & Applications 15 (2005) 537–544.
- [7] Болтянский В. Г., Гохберг И. Ц. *Теоремы и задачи комбинаторной геометрии*. — М.: «Наука», 1965.
