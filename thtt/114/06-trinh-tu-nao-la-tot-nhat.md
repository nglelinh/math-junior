---
layout: thtt_article
title: "Trình tự nào là tốt nhất"
slug: "06-trinh-tu-nao-la-tot-nhat"
section: "Toán học và đời sống"
author: "Vũ Quang"
issue: 114
month: "5–6"
year: 1980
magazine_pages: "13–15"
lang: vi
permalink: /thtt/114/06-trinh-tu-nao-la-tot-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/photos/banner-toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
</figure>

Trong cuộc sống hằng ngày chúng ta thường phải tính toán, sắp đặt công việc sao cho hợp lý, việc nào nên làm trước, việc nào nên làm sau. Trong thực tiễn sản xuất cũng vậy, trong một xưởng máy hay trong một đội sản xuất, thường có nhiều công việc phải làm, mỗi việc cần trải qua một số thao tác hay máy móc nhất định, thời gian làm mỗi việc trên mỗi máy lại rất khác nhau, vậy nên sắp xếp trình tự làm các công việc đó như thế nào để hoàn thành toàn bộ công việc trong thời hạn sớm nhất? Nếu biết sắp xếp, bố trí khéo thì chẳng những chúng ta có thể tiết kiệm được thời gian mà còn tận dụng được năng lực của máy móc thiết bị, làm tăng năng suất lao động, hạ giá thành sản phẩm. Sau đây là một loại bài toán như thế (tất nhiên các điều kiện đã được đơn giản hóa so với thực tế).

### Bài toán Giôn-xơn (Johnson)

Cần sản xuất (hoàn thành) $m$ chi tiết (công việc), mỗi chi tiết đều phải lần lượt được gia công trên các máy $1, 2, \dots, n$. Đã biết $t_{ij} > 0$ ($i = 1, 2, \dots, m;\; j = 1, 2, \dots, n$) là thời gian cần thiết để gia công chi tiết $i$ trên máy $j$. Hãy xác định trình tự gia công các chi tiết (trên mỗi máy gia công chi tiết nào trước, chi tiết nào sau) để toàn bộ thời gian sản xuất các chi tiết là nhỏ nhất, với các điều kiện sau đây:

- Đối với mỗi chi tiết thì việc gia công nó trên máy $j$ chỉ có thể được bắt đầu sau khi chi tiết đó đã được gia công xong trên máy $j - 1$;
- Trên mỗi máy cùng một lúc chỉ có thể gia công nhiều nhất là một chi tiết, khi máy đã gia công chi tiết nào thì phải làm xong chi tiết đó mới được chuyển sang gia công chi tiết khác.

Bài toán này thường gặp trong việc lập kế hoạch sản xuất ở các nhà máy, lập lịch chạy tàu, lập thời gian biểu học tập ở các trường học và trong nhiều vấn đề khác. Đó là loại bài toán tìm trình tự tối ưu, được nghiên cứu trong một môn toán học ứng dụng rất mới mẻ có tên gọi là *«lập kế hoạch lịch»*. Để dễ hình dung ta có thể xét bài toán cụ thể như sau: Một nhà in cần phải sản xuất $m$ cuốn sách bằng hai máy (như vậy ở đây $n = 2$), một máy in và một máy đóng sách. Cho biết $a_i$ là thời gian in cuốn sách thứ $i$ và $b_i$ là thời gian đóng cuốn sách đó. Tất nhiên là sách phải in xong mới đóng. Vậy trình tự in–đóng các cuốn sách nên như thế nào để toàn bộ $m$ cuốn sách đó được sản xuất ra trong thời hạn sớm nhất?

Bài toán Giôn-xơn nêu trên tuy có vẻ đơn giản, nhưng cách giải không phải dễ. Khó khăn ở đây chỉ là về mặt tính toán. Thật vậy, dễ thấy rằng với mỗi máy có tất cả $m!$ cách sắp xếp trình tự gia công các chi tiết và trên các máy khác nhau có thể có trình tự gia công khác nhau nên với $n$ máy có tất cả $(m!)^n$ cách sắp xếp trình tự. Đó là một con số hữu hạn, vì thế để giải bài toán này có một cách «đơn giản» nhất là dùng phương pháp «duyệt toàn bộ», tức là kiểm tra lần lượt từng cách sắp xếp rồi chọn ra cách sắp xếp tốt nhất (ứng với thời hạn hoàn thành toàn bộ công việc là sớm nhất). Nhưng tiếc thay, với $m$ và $n$ hơi lớn một chút thì $(m!)^n$ đã là một con số khổng lồ, cho dù có dùng máy tính điện tử cực nhanh, bằng phương pháp trên cũng không thể giải nổi bài toán. Người ta đã cố gắng tìm những phương pháp giải khác có hiệu quả hơn, nhưng cho đến nay vẫn chưa có một phương pháp hiệu quả nào để giải bài toán trong trường hợp tổng quát, trừ ra một số trường hợp riêng như ta sẽ xét dưới đây.

### Bài toán gia công $m$ chi tiết trên $2$ máy

Bài toán Giôn-xơn trong trường hợp $n = 2$ (còn $m$ nguyên dương tùy ý) có thể phát biểu lại dưới dạng cụ thể như sau: Cần gia công $m$ chi tiết trên hai máy $A$ và $B$ (lần lượt qua $A$ trước, $B$ sau). Đã biết $a_i$ là thời gian cần để gia công chi tiết $i$ trên máy $A$; $b_i$ là thời gian cần để gia công chi tiết $i$ trên máy $B$. Hãy tìm trình tự gia công các chi tiết trên mỗi máy sao cho toàn bộ thời gian kể từ khi máy $A$ bắt đầu gia công chi tiết đầu tiên cho đến khi máy $B$ hoàn thành gia công chi tiết cuối cùng (gọi tắt là *thời hạn hoàn thành*) là ngắn nhất.

Các nhà toán học Giôn-xơn (Johnson S.M.) và Ben-man (Bellman R.) là những người đầu tiên nghiên cứu bài toán này (cách đây khoảng 25 năm) và đã đề ra một phương pháp giải rất đơn giản như sau. Trước hết nhận xét rằng không làm mất tính tổng quát có thể giả thiết trình tự gia công các chi tiết là như nhau trên cả hai máy, nghĩa là chi tiết nào làm xong trước trên máy $A$ thì được gia công trước trên máy $B$ (khi máy $B$ rỗi). Làm như vậy không có ảnh hưởng gì đến thời hạn hoàn thành toàn bộ. Như vậy mỗi trình tự gia công sẽ tương ứng một hoán vị của các số tự nhiên $1, 2, \dots, m$. Xét một trình tự $S = (i_1, i_2, \dots, i_m)$, tức là đầu tiên gia công chi tiết $i_1$, rồi đến chi tiết $i_2$, ..., và cuối cùng là chi tiết $i_m$. Gọi $x_k$ là thời gian «chết» của máy $B$ từ khi hoàn thành việc gia công chi tiết $i_{k-1}$ đến khi bắt đầu gia công chi tiết $i_k$. Gọi $T_m(S)$ là thời hạn hoàn thành ứng với trình tự gia công $S$. Để đơn giản ký hiệu và không làm mất tính tổng quát, ta xem rằng $S = (1, 2, \dots, m)$. Dễ dàng thấy rằng thời hạn hoàn thành tương ứng là:

$$
T_m(S) = \sum_{i=1}^m b_i + \sum_{i=1}^m x_i.
$$

Vì $\displaystyle \sum_{i=1}^m b_i$ là một hằng số nên bài toán tìm cực tiểu $T_m(S)$ qui về bài toán tìm cực tiểu $\displaystyle \sum_{i=1}^m x_i$ là tổng thời gian «chết» của máy $B$.

Vì các chi tiết phải gia công lần lượt trên máy $A$ rồi máy $B$ nên thời gian máy $B$ chờ gia công chi tiết $1$ đúng bằng thời gian gia công chi tiết $1$ trên máy $A$, tức là $x_1 = a_1$.

Khi gia công chi tiết thứ hai, máy $B$ sẽ phải chờ đợi nếu máy $B$ tuy đã gia công xong chi tiết $1$, nhưng máy $A$ chưa gia công xong chi tiết $2$. Nói khác, máy $B$ sẽ phải chờ đợi nếu $a_1 + a_2 > x_1 + b_1$ và thời gian chờ đợi bằng

$$
x_2 = a_1 + a_2 - b_1 - x_1.
$$

Còn nếu trái lại $a_1 + a_2 \le x_1 + b_1$ thì chi tiết $2$ có thể gia công ngay trên máy $B$, tức là $x_2 = 0$. Qui tụ cả hai trường hợp, ta có:

$$
x_2 = \max(a_1 + a_2 - b_1 - x_1;\; 0) = \max\!\left(\sum_{i=1}^2 a_i - \sum_{i=1}^1 b_i - x_1;\; 0\right).
$$

Do đó

$$
x_1 + x_2 = \max\!\left(\sum_{i=1}^2 a_i - \sum_{i=1}^1 b_i;\; a_1\right).
$$

Bằng lập luận tương tự, ta có:

$$
x_3 = \max\!\left(\sum_{i=1}^3 a_i - \sum_{i=1}^2 b_i - \sum_{i=1}^2 x_i;\; 0\right),
$$

do đó

$$
\begin{aligned}
\sum_{i=1}^3 x_i &= \max\!\left(\sum_{i=1}^3 a_i - \sum_{i=1}^2 b_i;\; \sum_{i=1}^2 x_i\right) \\
&= \max\!\left(\sum_{i=1}^3 a_i - \sum_{i=1}^2 b_i;\; \sum_{i=1}^2 a_i - \sum_{i=1}^1 b_i;\; a_1\right).
\end{aligned}
$$

Tổng quát ta có:

$$
\sum_{i=1}^m x_i = \max\!\left(\sum_{i=1}^m a_i - \sum_{i=1}^{m-1} b_i;\; \sum_{i=1}^{m-1} a_i - \sum_{i=1}^{m-2} b_i;\; \dots;\; a_1\right) = \max_{1 \le k \le m}\left(\sum_{i=1}^k a_i - \sum_{i=1}^{k-1} b_i\right).
$$

Bây giờ ta sẽ chứng minh qui tắc xác định trình tự gia công tối ưu.

Xét hai trình tự gia công:

$$
\begin{aligned}
S' &= (1, 2, \dots, j - 1, j, j + 1, \dots, m) \\
S'' &= (1, 2, \dots, j - 1, j + 1, j, \dots, m)
\end{aligned}
$$

là hai trình tự chỉ khác nhau ở các vị trí gia công hai chi tiết $j$ và $j + 1$. Vì thế trong các biểu thức xác định thời hạn hoàn thành $T_m(S')$ và $T_m(S'')$, chúng chỉ khác nhau ở hai đại lượng:

$$
K(S') = \max\!\left(\sum_{i=1}^{j} a_i - \sum_{i=1}^{j-1} b_i;\; \sum_{i=1}^{j+1} a_i - \sum_{i=1}^{j} b_i\right),
$$

và

$$
K(S'') = \max\!\left(\sum_{i=1}^{j-1} a_i + a_{j+1} - \sum_{i=1}^{j-1} b_i;\; \sum_{i=1}^{j+1} a_i - \sum_{i=1}^{j-1} b_i - b_{j+1}\right).
$$

Có thể kiểm tra lại rằng nếu

$$
\min(a_j, b_{j+1}) < \min(a_{j+1}, b_j)
$$

thì $K(S') < K(S'')$, do đó $T_m(S') \le T_m(S'')$. Còn nếu $\min(a_j, b_{j+1}) = \min(a_{j+1}, b_j)$ thì $T_m(S') = T_m(S'')$. Vì thế, chi tiết $j$ sẽ được gia công trước chi tiết $j + 1$ nếu

$$
\min(a_j, b_{j+1}) \le \min(a_{j+1}, b_j).
$$

Quan hệ này có tính chất bắc cầu, nên cuối cùng ta có kết luận:

**Định lý.** *Trong một trình tự tốt nhất bất kỳ, chi tiết $i$ được gia công trước chi tiết $k$ khi và chỉ khi*

$$
\min(a_i, b_k) \le \min(a_k, b_i). \tag{*}
$$

Theo kết quả này, để tìm trình tự tốt nhất ta làm như sau:

### Qui tắc Giôn-xơn

1. Ghi các giá trị $a_i$ và $b_i$ tương ứng vào hai dòng nằm ngang (xem bảng):

| $i$ | $1$ | $2$ | $\dots$ | $m$ |
| :-: | :-: | :-: | :-: | :-: |
| $a_i$ | $a_1$ | $a_2$ | $\dots$ | $a_m$ |
| $b_i$ | $b_1$ | $b_2$ | $\dots$ | $b_m$ |

2. Tìm trong các giá trị $a_i$ và $b_i$ của bảng một số nhỏ nhất (nếu có nhiều số nhỏ nhất thì có thể chọn một số tùy ý trong số đó).
3. Nếu số đã chọn là $a_{i_0}$ thì bất đẳng thức $(*)$ sẽ được thỏa mãn với $i = i_0$ và mọi $k \ne i_0$, nên chi tiết $i_0$ tương ứng được xếp làm đầu tiên. Còn nếu số đã chọn là $b_{j_0}$ thì $(*)$ được thỏa mãn với $k = j_0$ và mọi $i \ne j_0$, nên khi đó chi tiết $j_0$ được xếp làm sau cùng.
4. Loại khỏi bảng (không xét tới nữa) cả hai giá trị $a_{i_0}$ và $b_{i_0}$ tương ứng với chi tiết $i_0$ vừa được xếp thứ tự.
5. Trong bảng các $a_i$ và $b_i$ còn lại ta tiếp tục quá trình trên cho đến khi mọi chi tiết đều được sắp xếp thứ tự.

**Ví dụ:** Giải bài toán với các số liệu cho trong bảng sau đây:

| $i$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| :-: | :-: | :-: | :-: | :-: | :-: |
| $a_i$ | $4$ | $4$ | $5$ | $6$ | $2$ |
| $b_i$ | $5$ | $1$ | $4$ | $5$ | $3$ |

Ta thấy số nhỏ nhất trong bảng là $b_2 = 1$, nên chi tiết $2$ được xếp làm sau cùng. Tiếp đó, số nhỏ nhất trong bảng còn lại (sau khi đã loại $a_2 = 4$, và $b_2 = 1$) là $a_5 = 2$, chi tiết $5$ được xếp làm đầu tiên. Cứ như vậy cuối cùng ta được trình tự tốt nhất là $S = (5, 1, 4, 3, 2)$. Thời hạn hoàn thành toàn bộ là $T_5(S) = 22$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/figures/fig-06-h1.svg' | relative_url }}" alt="Biểu đồ lịch gia công trên Máy A và Máy B theo trình tự tối ưu S = (5, 1, 4, 3, 2) với thời hạn hoàn thành 22">
  <figcaption>Lịch gia công tối ưu $S = (5, 1, 4, 3, 2)$ với $T_5(S) = 22$</figcaption>
</figure>

Trên đây ta đã xét bài toán Giôn-xơn và nêu cách giải trong trường hợp $n = 2$. Một số trường hợp khác sẽ được xét tiếp ở bài sau.

*(Ghi chú cuối trang 15: **Các bạn có bài đã đăng chú ý:** Bạn nào có địa chỉ đã thay đổi xin báo cho Tòa soạn biết để tiện cho việc liên lạc.)*
