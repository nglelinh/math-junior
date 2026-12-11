---
layout: thtt_article
title: "Một bài toán tô màu graph"
slug: "05-mot-bai-toan-to-mau-graph"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Văn Ngọc (Hà Nội)"
issue: 223
month: "01"
year: 1996
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/223/05-mot-bai-toan-to-mau-graph/
---

## I. Mở đầu

Tập hợp $V$ các điểm và tập hợp $E$ các đường liền nét nối các cặp điểm nào đó thuộc $V$ tạo nên một *graph*. Mỗi điểm thuộc $V$ được gọi là một *đỉnh*, còn mỗi đường liền nét thuộc $E$ được gọi là một *cạnh* của graph ấy.

Hai đỉnh của graph được gọi là *kề nhau* nếu chúng được nối với nhau bởi một cạnh.

Dãy các đỉnh đôi một khác nhau $v_1, v_2, \ldots, v_n$ ($n \ge 2$), mà $v_i, v_{i+1}$ kề nhau $\forall i = \overline{1, n-1}$, cùng các cạnh nối các cặp đỉnh $v_i, v_{i+1}$ ($i = \overline{1, n-1}$) được gọi là một *xích đơn*. $v_1$ và $v_n$ được gọi là hai đầu mút của xích đơn ấy.

Dãy các đỉnh đôi một khác nhau $v_1, v_2, \ldots, v_n$ ($n \ge 3$), mà $v_i, v_{i+1}$ kề nhau $\forall i = \overline{1, n}$ (quy ước $v_{n+1}$ là $v_1$), cùng các cạnh nối các cặp đỉnh $v_i, v_{i+1}$ ($i = \overline{1, n}$) được gọi là một *chu trình đơn*. Số cạnh của một chu trình đơn được gọi là *độ dài* của chu trình đơn ấy.

Một graph, mà hai đỉnh bất kì của nó là hai đầu mút của ít nhất một xích đơn, được gọi là *graph liên thông*.

Một graph liên thông, mà không có chu trình đơn, được gọi là một *cây*.

Ta nói *"graph $G$ tô được bằng $k$ màu"* nếu dùng $k$ màu có thể tô được tất cả các đỉnh của $G$ sao cho hai đỉnh kề nhau có màu khác nhau. Nếu graph $G$ tô được bằng $k$ màu nhưng không tô được bằng $k - 1$ màu thì số $k$ được gọi là *sắc số* của $G$ và kí hiệu bởi $\chi(G)$.

Graph có sắc số bằng $2$ còn được gọi là *graph chẵn*. Dễ thấy, một cây bất kì là một graph chẵn. Hơn thế, người ta còn chứng minh được: *"Graph $G$ là graph chẵn khi và chỉ khi $G$ không có chu trình đơn độ dài lẻ"*. Hay nói một cách khác: *"Tính chẵn và tính không có chu trình đơn độ dài lẻ của một graph là tương đương nhau"*. Đó là nội dung của **Định lí Köning**.

Như vậy, để có sắc số lớn hơn $2$ thì graph phải chứa chu trình đơn độ dài lẻ. Chu trình đơn độ dài lẻ có số đỉnh ít nhất ($3$ đỉnh) thường được gọi là *tam giác*. Có thể có graph có sắc số lớn mà không có tam giác không? Câu hỏi đó đã được nhà toán học Nga Zukov trả lời vào năm 1949. Ông đã chứng minh được Định lí sau: *"Tồn tại graph không chứa tam giác có sắc số lớn tùy ý"*.

*(Các bạn học sinh hãy thử tự tìm cách chứng minh các định lí nêu trên!).*

Điểm qua đôi nét về quá trình nghiên cứu vấn đề tô màu graph để chúng ta có thể cùng nhau đi đến nhận định: *"Vai trò của chu trình đơn độ dài lẻ là rất quan trọng đối với sắc số của graph"*. Việc tìm tòi các kết quả nhằm minh chứng cho nhận định này là một trong các hướng nghiên cứu vấn đề tô màu graph. Dưới đây tôi xin nêu ra cùng các bạn một trong những vấn đề rất cơ sở trong việc xây dựng nền móng cho hướng nghiên cứu này.

Xin nói thêm rằng, các kết quả đã thu được theo hướng nghiên cứu nói trên hiện còn rất ít ỏi; tuy vậy, chúng cũng đã góp phần giải quyết một số vấn đề được đặt ra theo một hướng nghiên cứu khác, của nhà toán học nổi tiếng Hungari P. Erdős, xung quanh vấn đề tô màu graph.

## II. Bài toán

Với suy nghĩ rằng các chu trình đơn độ dài lẻ ảnh hưởng tới sắc số của graph bởi hai yếu tố — độ dài và cách sắp xếp của các chu trình đó trong graph — chúng ta có thể đặt vấn đề cố định yếu tố độ dài để nghiên cứu cách sắp xếp tối ưu của chúng trong các graph có cùng sắc số. Có nhiều tiêu chuẩn để xét tính tối ưu, bài toán sau đây đề cập tới một tiêu chuẩn đơn giản nhất.

**Bài toán.** *Hãy tìm graph có ít đỉnh nhất trong tất cả các graph có sắc số bằng $k$ và không có chu trình đơn với độ dài lẻ bé hơn $2l + 1$.*

- Với $l = 1$ và $k$ bất kì, graph cần tìm là graph có $k$ đỉnh và bất kì hai đỉnh nào của nó cũng kề nhau.
- Với $l$ bất kì và $k = 3$, graph cần tìm là graph có $2l + 1$ đỉnh và có đúng một chu trình đơn — chu trình đơn độ dài $2l + 1$.
- Xét $l$ bất kì và $k = 4$. Trong trường hợp này, theo tôi, graph cần tìm là graph được xây dựng như sau:
  - Lấy các đỉnh $v_{1,1}, v_{1,2}, \ldots, v_{1,(2l+1)}$. Nối mỗi đỉnh $v_{1,i}$, $i = \overline{1, 2l+1}$, với đỉnh $v_{1,(i+1)}$ (quy ước $v_{1,(2l+2)}$ là $v_{1,1}$).
  - Tiếp theo, lấy các đỉnh:
  $$v_{2,1}, v_{2,2}, \ldots, v_{2,(2l+1)}; \ldots; v_{l,1}, v_{l,2}, \ldots, v_{l,(2l+1)}.$$
  Nối mỗi đỉnh $v_{j,i}$, $j = \overline{2, l}, i = \overline{1, 2l+1}$, với hai đỉnh $v_{(j-1), i_1}$ và $v_{(j-1), i_2}$, ở đây $1 \le i_1, i_2 \le 2l + 1$ và $i_1 \equiv (i - 1) \pmod{2l+1}$, $i_2 \equiv (i + 1) \pmod{2l+1}$.
  - Cuối cùng, lấy đỉnh $v$ và nối $v$ với từng đỉnh $v_{l,1}, v_{l,2}, \ldots, v_{l,(2l+1)}$.

Ta được một graph có $(2l + 1)l + 1$ đỉnh và kí hiệu là $G_{4,l}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-12-graph-g4.svg' | relative_url }}" alt="Đồ thị G_{4,1} và G_{4,2} (đồ thị Grötzsch)">
  <figcaption>Các đồ thị $G_{4,1}$ và $G_{4,2}$</figcaption>
</figure>

Để chứng minh $G_{4,l}$ thỏa mãn các yêu cầu đặt ra, trước hết hãy chứng minh $\chi(G_{4,l}) = 4$. Tiếp theo, cần chứng minh $G_{4,l}$ không chứa các chu trình đơn với độ dài lẻ bé hơn $2l + 1$. Và cuối cùng, phải chứng minh $G_{4,l}$ có ít đỉnh nhất trong số các graph có sắc số bằng $4$ và không có chu trình đơn với độ dài lẻ bé hơn $2l + 1$.

Có thể chứng minh những điều vừa nêu như thế nào? Còn hay không những lời giải khác cho trường hợp đang xét ($l$ bất kì và $k = 4$)? Các trường hợp chưa được xét đến ở đây của bài toán sẽ được giải quyết ra sao? Có thể tiếp tục đặt ra những vấn đề gì xung quanh bài toán đã nêu? Đó là những câu hỏi mà tác giả bài viết này trông đợi sự giải đáp của bạn đọc. Rất mong được các bạn hưởng ứng. Xin cảm ơn các bạn.
