---
layout: thtt_article
title: "Tiếp tục câu chuyện hình học giả Ơ-clít"
slug: "01-tiep-tuc-cau-chuyen-hinh-hoc-gia-o-clit"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 136
month: "3–4"
year: 1984
magazine_pages: "1–2"
lang: vi
permalink: /thtt/136/01-tiep-tuc-cau-chuyen-hinh-hoc-gia-o-clit/
---

Trong báo *Toán học và tuổi trẻ* tôi đã có dịp sơ bộ giới thiệu với bạn đọc hình học giả Ơ-clít dưới dạng hình học các vòng tròn định hướng có tâm trên một đường thẳng $D$ cho trước. Mỗi vòng tròn định hướng được coi là một «điểm» có hoành độ bằng hoành độ tâm ở trên $D$ (sau khi đã biến $D$ thành một trục tọa độ), có tung độ bằng bán kính đại số của vòng tròn (bán kính là dương nếu vòng tròn được định hướng ngược chiều kim đồng hồ và là âm trong trường hợp ngược lại). Khoảng cách $d$ giữa hai «điểm» có tọa độ $(a_1, b_1)$ và $(a_2, b_2)$ được diễn tả bởi công thức:

$$d^2 = (a_2 - a_1)^2 - (b_2 - b_1)^2; \tag{1}$$

trong trường hợp hai vòng tròn («điểm») có tiếp tuyến chung thì $d$ chính là chiều dài của tiếp tuyến chung trong hay tiếp tuyến chung ngoài tùy theo hai vòng tròn ngược hướng hay cùng hướng. Ta cũng đã thấy rằng nếu «điểm» là «vòng tròn định hướng có tâm trên $D$» thì «đường thẳng» là một tập hợp tất cả các vòng tròn định hướng vị tự với một vòng tròn định hướng (có tâm trên $D$) đã cho trong tất cả các phép vị tự có cùng một tâm vị tự cho trước (tâm này cũng nằm trên $D$) với quy ước rằng hai vòng tròn vị tự nghịch với nhau thì khác hướng.

Cuối bài báo đó tôi có đề nghị bạn đọc hãy thử làm một vài nghiên cứu nho nhỏ. Sau đây tôi không đả động gì đến các đề tài nghiên cứu đó mà đề cập đến một đề tài nghiên cứu nho nhỏ khác để gợi ý bạn đọc cách tự mình tìm «đề tài» và nghiên cứu «đề tài».

**Đề tài nghiên cứu:** *Hãy thử nghiên cứu xem ba vòng tròn định hướng $A, B, C$ như thế nào thì tạo nên một tam giác $ABC$ vuông góc ở $A$?*

**Nghiên cứu.**

*Vượt khó khăn về góc:* Trong bài trước, ta chưa nghiên cứu xem độ lớn góc ở đây tính như thế nào. Cho nên trước hết có lẽ phải nghiên cứu về góc đã. Nhưng ở đây chưa đụng đến «góc nói chung» mà chỉ mới đụng đến góc vuông. Nên ta có thể tạm thời tránh vấn đề «góc» có thể là gai góc bằng cách xoay chuyển vấn đề như sau: Căn cứ vào $(1)$, ta có thể nghĩ rằng trong hình học này, đặc trưng cho tam giác vuông là tính chất: bình phương cạnh huyền bằng hiệu bình phương hai cạnh góc vuông, hay nói một cách khác: bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông, trong đó một cạnh có bình phương âm; như vậy ta thấy thoát được «góc» và vấn đề trở thành: nghiên cứu đặc trưng của ba vòng tròn định hướng $A, B, C$ (trong đó hoặc $A$ và $B$ hoặc $A$ và $C$ không có tiếp tuyến chung thích hợp với hướng trên các vòng tròn), sao cho

$$d_{BC}^2 = d_{AB}^2 + d_{AC}^2$$

(trong đó hoặc $d_{AB}^2$ hoặc $d_{AC}^2$ âm).

Giả sử $(a_1, a_2),\; (b_1, b_2),\; (c_1, c_2)$ là tọa độ của ba «điểm» $A, B, C$. Theo $(1)$, ta có:

$$\begin{aligned}
d_{BC}^2 &= (c_1 - b_1)^2 - (c_2 - b_2)^2, \\
d_{AB}^2 &= (b_1 - a_1)^2 - (b_2 - a_2)^2, \\
d_{AC}^2 &= (c_1 - a_1)^2 - (c_2 - a_2)^2.
\end{aligned}$$

$a_1, b_1, c_1, a_2, b_2, c_2$ phải quan hệ với nhau sao cho

$$(c_1 - b_1)^2 - (c_2 - b_2)^2 = \bigl[(b_1 - a_1)^2 - (b_2 - a_2)^2\bigr] + \bigl[(c_1 - a_1)^2 - (c_2 - a_2)^2\bigr] \tag{2}$$

hay:

$$\begin{aligned}
c_1^2 + b_1^2 - 2b_1 c_1 - c_2^2 - b_2^2 + 2b_2 c_2 \\
- b_1^2 - a_1^2 + 2a_1 b_1 + b_2^2 + a_2^2 - 2a_2 b_2 \\
- c_1^2 - a_1^2 + 2a_1 c_1 + c_2^2 + a_2^2 - 2a_2 c_2 &= 0
\end{aligned}$$

hay:

$$-2\bigl(a_1^2 - a_2^2 + b_1 c_1 - b_2 c_2 - a_1 b_1 + a_2 b_2 - a_1 c_1 + a_2 c_2\bigr) = 0$$

hay:

$$(a_1^2 - a_1 c_1 - a_1 b_1 + b_1 c_1) - (a_2^2 - a_2 c_2 - a_2 b_2 + b_2 c_2) = 0$$

hay:

$$(a_1 - c_1)(a_1 - b_1) = (a_2 - c_2)(a_2 - b_2)$$

hay:

$$\frac{a_2 - c_2}{a_1 - c_1} = \frac{a_1 - b_1}{a_2 - b_2}. \tag{3}$$

Nếu ta có $(3)$, đi ngược trở lên ta sẽ có $(2)$. Vậy $(3)$ là đặc trưng cho tam giác $ABC$ vuông góc ở $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Ba vòng tròn định hướng A, B, C có tâm trên đường thẳng D và các điểm biểu diễn A', B', C'">
  <figcaption>Hình 1</figcaption>
</figure>

Trên hình 1, ta có:

$$\frac{a_2 - c_2}{a_1 - c_1} = \operatorname{tg}\beta, \qquad \frac{a_1 - b_1}{a_2 - b_2} = \operatorname{ctg}\alpha.$$

Vậy đặc trưng về mặt hình học là hai góc $\alpha, \beta$ phụ nhau:

$$\alpha + \beta = \pi / 2.$$

Như vậy, nếu ta biểu diễn ba vòng tròn $A, B, C$ theo thứ tự bởi các điểm $A', B', C'$, theo thứ tự có tọa độ Đêcác thông thường là $(a_1, a_2),\; (b_1, b_2),\; (c_1, c_2)$ như ở hình 1, thì hai đường thẳng $A'B'$ và $A'C'$ tạo nên một góc có một phân giác song song với phân giác thứ nhất.

Kết quả trên đây làm nảy sinh ra ý mới: Ta biểu diễn mỗi vòng tròn định hướng có tâm trên $D$ có tọa độ $(x, y)$ bằng điểm có tọa độ $(x, y)$ trong một hệ tọa độ Đêcác vuông góc mà $D$ là trục $x$: như vậy mỗi vòng tròn định hướng được biểu diễn bởi điểm cao nhất hay thấp nhất (giả thiết $D$ nằm ngang) của nó tùy theo hướng của nó là ngược hay thuận chiều kim đồng hồ. Lúc đó thì mỗi «đường thẳng» (một tập hợp vòng tròn định hướng) sẽ được biểu diễn bởi một đường thẳng thông thường vì các điểm biểu diễn các vòng tròn đều vị tự với nhau trong những phép vị tự cùng tâm. Hai «đường thẳng» vuông góc sẽ được biểu diễn bởi hai đường thẳng thông thường tạo nên một góc có một phân giác song song với phân giác thứ nhất. Như vậy các đường thẳng thông thường song song với phân giác thứ nhất hay phân giác thứ hai sẽ biểu diễn những «đường thẳng» vuông góc với bản thân mình. Các đường thẳng vuông góc với bản thân mình gọi là các đường thẳng đẳng hướng. Khoảng cách giữa bất cứ hai điểm nào trên một đường thẳng đẳng hướng cũng bằng không.
