---
layout: thtt_article
title: "Thật và giả Ơclit"
slug: "01-that-va-gia-oclit"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 135
month: "1–2"
year: 1984
magazine_pages: "1–3"
lang: vi
permalink: /thtt/135/01-that-va-gia-oclit/
---

Tiếp theo câu chuyện bắt đầu ở báo *Toán học và Tuổi trẻ* số 130 (tháng 2/1983), tôi nhớ lại rằng, hồi học phổ thông, khi tôi nêu thắc mắc: «tại sao lại là $a^2 = b^2 + c^2$ (định lý Pitago) mà không là $a^2 = b^2 - c^2$?» thì có bạn cùng lớp đã cho tôi là «điên»: «Cậu điên hay sao đấy! Thì cạnh huyền $a$ lớn hơn từng cạnh góc vuông nên phải là $+$ chứ $-$ sao được». Hồi đó tôi không đủ lý lẽ để cãi lại bạn tôi nhưng vẫn mơ hồ cảm thấy rằng thắc mắc của mình không phải là hoàn toàn vô căn cứ. Nhưng trình độ phổ thông của tôi lúc đó không cho phép tôi đi xa hơn được chút nào theo hướng này, khác với điều đã xảy ra khi tôi thắc mắc tại sao lại là số mũ $2$ ở $a, b, c$. Mãi đến về sau, khi đã có trình độ khá cao, tôi mới vỡ lẽ ra rằng ở đời này vẫn có thứ hình học trong đó định lý Pitago được diễn tả bằng công thức $a^2 = b^2 - c^2$, trong đó $a$ là cạnh huyền. Và hôm nay, tôi muốn giới thiệu với các bạn thứ hình học đó chỉ với kiến thức phổ thông thôi.

Dùng một hệ tọa độ Đêcac vuông góc ta thiết lập được một song ánh (tức là một sự tương ứng một đối một) giữa tập hợp các điểm trong mặt phẳng và tập hợp các cặp số thực sắp thứ tự: ứng với mỗi điểm ta có cặp số thực duy nhất trong đó số đầu là hoành độ và số thứ hai là tung độ của điểm đã cho; ngược lại, ứng với mỗi cặp số thực sắp thứ tự $(a, b)$ thì có một điểm duy nhất có hoành độ bằng $a$ và tung độ bằng $b$.

Ta cũng thiết lập được một song ánh như vậy giữa tập hợp tất cả các vòng tròn định hướng có tâm trên một đường thẳng cho trước $D$ và tập hợp các cặp số thực sắp thứ tự: ứng với mỗi vòng tròn ta có cặp số thực sắp thứ tự trong đó số đầu là hoành độ tâm vòng tròn (sau khi đã biến đường thẳng $D$ thành một trục tọa độ) và số thứ hai là một số đại số có giá trị tuyệt đối bằng bán kính vòng tròn, có dấu là $+$ hay $-$ tùy theo vòng tròn đó được định hướng ngược hay thuận chiều kim đồng hồ; ngược lại, ứng với mỗi cặp số thực sắp xếp thứ tự $(a, b)$ ta có vòng tròn mà tâm ở trên $D$ có hoành độ $a$, bán kính bằng $|b|$ và được định hướng ngược hay thuận chiều kim đồng hồ tùy theo $b$ dương hay âm.

Điều đó gợi cho ta ý sau đây: gọi mỗi vòng tròn có định hướng nói trên là một «điểm», hoành độ tâm vòng tròn là «hoành độ» của «điểm» và bán kính đại số của vòng tròn là «tung độ» của «điểm».

Giữa hai điểm thông thường $A_1(a_1, b_1)$ và $A_2(a_2, b_2)$ có khoảng cách $d$ được diễn tả theo các tọa độ $a_1, b_1$ và $a_2, b_2$ như sau:

$$d^2 = (a_2 - a_1)^2 + (b_2 - b_1)^2 \qquad (1)$$

Ta có được công thức $(1)$ là nhờ định lý Pitago.

Trong thế giới vòng tròn định hướng nói trên, ta cũng thử đưa vào một khái niệm về «khoảng cách» giữa hai «điểm»: ta sẽ gọi chiều dài của một tiếp tuyến chung là khoảng cách giữa hai vòng tròn, tiếp tuyến chung đó là tiếp tuyến chung ngoài hay tiếp tuyến chung trong tùy theo hai vòng tròn là cùng hướng hay ngược hướng (hình 1 và hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Hai vòng tròn định hướng cùng chiều và tiếp tuyến chung ngoài độ dài d">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Hai vòng tròn định hướng ngược chiều và tiếp tuyến chung trong độ dài d">
  <figcaption>Hình 2</figcaption>
</figure>

Như thế thì, trong mọi trường hợp, bạn đọc dễ thấy rằng «khoảng cách» $d$ giữa hai «điểm» theo thứ tự có tọa độ $(a_1, b_1)$ và $(a_2, b_2)$ (hình 1 và hình 2) sẽ được diễn tả bởi công thức:

$$d^2 = (a_2 - a_1)^2 - (b_2 - b_1)^2 \qquad (2)$$

Công thức này chỉ khác công thức $(1)$ ở một dấu tại vế thứ hai.

Trong thế giới vòng tròn định hướng này thì «đường thẳng» là cái gì?

Vì mỗi vòng tròn định hướng có tâm trên $D$ là một «điểm» nên «đường thẳng» phải là một tập hợp vòng tròn định hướng có tâm trên $D$. Cũng dễ cảm thấy rằng tập hợp vòng tròn đó phải có chung một tiếp tuyến định hướng $L$ sao cho hướng trên tiếp tuyến trùng với hướng trên mỗi vòng tròn tại tiếp điểm. Dĩ nhiên tập hợp đó còn có một tiếp tuyến chung thứ hai $L'$ đối xứng với tiếp tuyến $L$ qua $D$ nhưng hướng ngược lại với hướng đối xứng (hình 3 và hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3: Họ vòng tròn định hướng đôi một vị tự tâm O trên trục D với hai tiếp tuyến chung L và L'">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4: Họ vòng tròn định hướng tịnh tiến dọc theo trục D với hai tiếp tuyến chung song song L và L'">
  <figcaption>Hình 4</figcaption>
</figure>

Nhưng chưa phải là hết chuyện với các «đường thẳng» như ở hình 3 và hình 4. Thực tế phức tạp hơn nhiều vì với những cặp vòng tròn không có tiếp tuyến chung, chẳng hạn như một cặp hai vòng tròn đồng tâm thì chắc chắn rằng «đường thẳng» do chúng xác định sẽ không có dạng như ở hình 3 hay hình 4. Để bao quát được mọi tình huống, ta chú ý rằng ở hình 3, các vòng tròn định hướng xét từng đôi đều là vị tự của nhau (tâm vị tự là $O$) còn ở hình 4, các vòng tròn định hướng xét từng đôi là tịnh tiến của nhau dọc theo $D$. Bởi vậy, ta sẽ nói rằng một «đường thẳng» là một tập hợp những vòng tròn định hướng (tâm trên $D$) đôi một vị tự (hay tịnh tiến) của nhau trong những phép vị tự cùng tâm (tâm này ở trên $D$) hay những phép tịnh tiến dọc theo $D$.

Ta sẽ có ba loại «đường thẳng»:

- **Loại thứ nhất** gồm những «đường» mà bất cứ hai «điểm» nào trên một «đường» như vậy đều có khoảng cách thực ($d^2 > 0$ tính theo $(2)$) (hình 3 và hình 4 cho ta những «đường thẳng» như vậy).
- **Loại thứ hai** gồm những «đường» mà bất cứ hai «điểm» nào trên một «đường» như vậy đều có khoảng cách ảo ($d^2 < 0$ tính theo $(2)$) (ví dụ «đường thẳng» gồm tất cả những vòng tròn định hướng đồng tâm).
- **Loại thứ ba** gồm những «đường thẳng» mà trên mỗi «đường» như vậy bất cứ hai «điểm» nào cũng có khoảng cách bằng không ($d^2 = 0$ tính theo $(2)$); đó là những «đường thẳng» gồm những vòng tròn định hướng tiếp xúc với nhau tại một điểm trên $D$ (hai vòng cùng hướng thì tiếp trong với nhau, hai vòng khác hướng thì tiếp ngoài với nhau).

Hình học trong đó khoảng cách được tính bằng công thức $(1)$ là hình học thông thường hay hình học Ơclit. Hình học trong đó khoảng cách được tính bằng công thức $(2)$ gọi là *hình học giả – Ơclit*. Nó có ứng dụng rất quan trọng trong lý thuyết tương đối hẹp, một lý thuyết rất quan trọng của vật lý hiện đại. Có dịp tôi sẽ nói chuyện với các bạn về vấn đề này. Còn bây giờ, xin các bạn hãy làm một vài công trình nghiên cứu nho nhỏ sau đây:

1. Nghiên cứu xem trong hình học này tiên đề Ơclit có nghiệm hay không (từ đó giải thích tại sao người ta gọi hình học này là giả – Ơclit).
2. Nghiên cứu xem tất cả các đường thẳng cùng đi qua một điểm được chia cụ thể ra ba loại như thế nào? Hai đường thẳng song song có cùng một loại không?
3. Nghiên cứu xem trong hình học này, định lý về ba đường trung tuyến (của một tam giác) đồng quy có đúng hay không?
