---
layout: thtt_article
title: "Bài toán con lạc đà"
slug: "07-bai-toan-con-lac-da"
section: "Bước đầu tìm hiểu toán học hiện đại"
author: "Nguyễn Tiến Dũng"
issue: 206
month: "8"
year: 1994
magazine_pages: "16, bìa 3"
pages: "16, bìa 3"
lang: vi
permalink: /thtt/206/07-bai-toan-con-lac-da/
---

Bạn hãy tưởng tượng một con lạc đà cần chui qua một cái lỗ kim khâu. Ở phía bên kia lỗ kim sẽ là thiên đường, với cỏ non và nước uống.

Điều đó chỉ xảy ra trong truyện cổ tích. Hoặc là trong toán học, nơi mà trí tưởng tượng không kém phần phong phú.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/photos/bai-toan-con-lac-da.webp' | relative_url }}" alt="Tranh minh họa Bài toán con lạc đà chui qua lỗ kim">
  <figcaption>Minh họa: Con lạc đà và lỗ kim (THTT Số 206)</figcaption>
</figure>

Nếu con lạc đà sống trong không gian Euclid thông thường của chúng ta, ắt hẳn nó không có cách gì chui qua lỗ kim được. Nhưng nếu trong không gian ba chiều, độ dài Euclid không còn được tôn trọng nữa, mà mọi vật có thể biến dạng liên tục tùy ý, thì con lạc đà đã có thể thu mình nhỏ lại bằng con vi trùng rồi bay qua lỗ kim một cách dễ dàng.

Không gian mà trong đó các vật có thể biến dạng liên tục được gọi là không gian *tôpô*. Hai vật được gọi là tương đương với nhau về mặt tôpô, nếu vật này có thể biến dạng liên tục thành vật kia và ngược lại. Chẳng hạn về mặt tôpô, hình vuông và hình tròn tương đương với nhau. Cái kim khâu và cái cốc một quai cũng tương đương với nhau, nhưng chúng không tương đương với con lạc đà (bạn thử nghĩ xem vì sao).

Ngày nay tôpô là một trong những khái niệm cơ bản nhất của toán học hiện đại. Bạn nào yêu toán ắt hẳn là sẽ phải tìm đọc những quyển sách về tôpô, như quyển *Tôpô đại cương* (*General Topology*) của Kelley, đã được dịch ra tiếng Việt, hoặc những sách cao cấp hơn về tôpô đại số, tôpô vi phân...

Có thể chúng ta sẽ đi sâu hơn về khái niệm tôpô trong một lần khác, còn bây giờ xin quay trở lại với con lạc đà. Như các bạn thấy, nếu không gian chỉ có cấu trúc tôpô thôi, thì bài toán con lạc đà giải được một cách dễ dàng. Nhưng ngoài cấu trúc tôpô, các không gian của chúng ta thường có thêm những cấu trúc khác, mà toán học gọi là cấu trúc *hình học*. Chẳng hạn cấu trúc mêtric (khoảng cách) Euclid là một cấu trúc hình học.

Từ thế kỉ 19, người ta đã biết là ngoài cấu trúc khoảng cách Euclid, còn có các cấu trúc khoảng cách khác, được gọi là khoảng cách *Riemann* hoặc *giả Riemann*, nơi mà tổng ba góc trong một tam giác thường khác $\pi$. Những không gian như vậy được gọi là không gian cong, vì chúng có độ cong khác không. Lí thuyết tương đối của (Einstein) Anhxtanh chính là dựa trên toán học của các không gian cong đó.

Cấu trúc thể tích cũng là một cấu trúc hình học. Nếu bạn biết độ dài ba cạnh của một hình khối chữ nhật, thì bạn có thể tính được thể tích của nó. Nhưng điều ngược lại không đúng. Nói cách khác, cấu trúc thể tích yếu hơn là cấu trúc khoảng cách, và một không gian có thể không có cấu trúc khoảng cách nhưng vẫn có cấu trúc thể tích. Ta thử giải bài toán con lạc đà trong không gian với cấu trúc thể tích: con lạc đà biến mình thành một con giun đường kính rất nhỏ nhưng rất dài, sao cho thể tích không bị mất đi, rồi trườn mình dần qua lỗ kim.

Trong toán học, bài toán con lạc đà chỉ thực sự nổi tiếng vì một cấu trúc hình học khác, gọi là cấu trúc *symplectic*. Trong khi bài toán con lạc đà với cấu trúc thể tích hoặc mêtric đều có đáp số dễ dàng, thì mãi đến năm 1985 một nhà hình học Pháp gốc Nga tên là Michael Gromov mới chứng minh được rằng trong trường hợp symplectic (và số chiều khác 2) con lạc đà không thể chui qua được lỗ kim.

### Cấu trúc symplectic là gì?

Ông Atiyah, người đã từng được giải thưởng Fields về Toán học, gọi các cấu trúc metric, (complex) phức và symplectic là ba chị em. Nói thế có nghĩa là chúng mật thiết liên quan đến nhau, và "bù đắp" cho nhau. Để hiểu tại sao, chúng ta hãy xét một điểm, và các vectơ tại điểm đó. Cấu trúc metric được định nghĩa như là một tích vô hướng, khi cứ có hai vectơ $x, y$ thì cho ra một số $A(x, y)$ (và $A(x, x)$ được định nghĩa bằng bình phương độ dài của vectơ $x$). Để cho $A(x, y)$ định nghĩa được một cấu trúc metric, các tính chất sau cần được thỏa mãn:

1. *Tuyến tính:* $A(x + z, y) = A(x, y) + A(z, y)$, $A(x, y + z) = A(x, y) + A(x, z)$ và $A(cx, y) = cA(x, y)$ với mọi vectơ $x, y, z$ và số $c$.
2. *Không suy biến:* với mọi vectơ $x \ne 0$ tồn tại vectơ $y$ sao cho $A(x, y)$ khác $0$.
3. *Đối xứng:* $A(x, y) = A(y, x)$.
4. *Dương tính:* $A(x, x) > 0$ nếu $x$ khác $0$.

Nếu $A$ thỏa mãn hai tính chất đầu tiên, thì nó được gọi là một dạng song tuyến tính không suy biến. Nếu ba tính chất đầu tiên được thỏa mãn mà tính chất thứ tư không được thỏa mãn, thì $A$ được gọi là cấu trúc giả khoảng cách (pseudo-metric).

Bây giờ giả sử có một hàm số $B(x, y)$ thỏa mãn hai tính chất đầu tiên, nhưng tính chất thứ ba được thay bằng tính chất sau đây:

3'. *Phản đối xứng:* $B(x, y) = -B(y, x)$.

Khi đó $B$ được gọi là một cấu trúc *symplectic*. Bạn hãy chứng minh rằng nếu $B$ là một cấu trúc symplectic thì nó không thể thỏa mãn tính chất thứ tư. Để lấy ví dụ, xét mặt phẳng Euclid thông thường. Khi đó tích vô hướng của hai vectơ $x = (x_1, x_2)$ và $y = (y_1, y_2)$ là $A(x, y) = x_1 y_1 + x_2 y_2$, còn diện tích định hướng của hình bình hành tạo bởi hai vectơ đó là $B(x, y) = x_1 y_2 - x_2 y_1$. Bạn có thể kiểm tra rằng diện tích là một cấu trúc symplectic.

Như vậy trong trường hợp hai chiều, cấu trúc symplectic chẳng qua là cấu trúc diện tích. Một điều thú vị là cấu trúc symplectic chỉ tồn tại trong các không gian có số chiều chẵn (bạn hãy thử chứng minh rằng nó không tồn tại trong không gian ba chiều). Và tương tự như khoảng cách, từ một cấu trúc symplectic cũng sinh ra được một cấu trúc thể tích.

Định nghĩa của cấu trúc symplectic ở trên mới chỉ là tại một điểm. Để có một cấu trúc symplectic trong toàn không gian (hay nói chính xác hơn, trong một đa tạp), thì trước hết tại mỗi điểm cần một cấu trúc symplectic của điểm đó (tương tự như trường hợp mêtric). Nếu tại mỗi điểm ta có một cấu trúc symplectic, thì hợp lại ta có một cái mà toán học gọi là một *dạng vi phân bậc hai* không suy biến. Điều kiện để dạng vi phân này là một cấu trúc symplectic là nó là một dạng vi phân đóng, tức là đạo hàm ngoài của nó bằng $0$. Việc giải thích thế nào là đạo hàm của một dạng vi phân vượt quá khuôn khổ bài báo này, nhưng nó tương tự như đạo hàm của các hàm số, và bạn có thể tìm hiểu về nó qua các sách về hình học vi phân.

### Ý nghĩa của hình học symplectic

Thế người ta cần nghiên cứu hình học symplectic để làm gì? Câu trả lời xuất xứ từ những bài toán cơ học cổ điển. Nếu có một hàm số, gọi là hàm năng lượng (chính là tổng của động năng và thế năng mà các bạn vẫn được học), thì thông qua cấu trúc symplectic sẽ viết được một (hệ) phương trình vi phân, chính là phương trình chuyển động của bài toán cơ học đang xét. Phương trình vi phân viết ở dạng như vậy được gọi là phương trình Hamilton. Điều này được trình bày một cách sáng sủa trong những quyển sách về cơ học cổ điển từ quan điểm toán học, chẳng hạn quyển *Các phương pháp toán học trong cơ học cổ điển* của V. I. Arnold. Ngày nay không chỉ có các bài toán của cơ học cổ điển, mà nói chung mọi bài toán vật lí, đều viết được dưới dạng phương trình Hamilton.
