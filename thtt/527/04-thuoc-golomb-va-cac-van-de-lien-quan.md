---
layout: thtt_article
title: "Thước Golomb và các vấn đề liên quan"
slug: "04-thuoc-golomb-va-cac-van-de-lien-quan"
section: "Bạn có biết"
author: "Hoàng Đức Tân"
issue: 527
month: 5
year: 2021
magazine_pages: "11–15"
pages: "11–15"
lang: vi
permalink: /thtt/527/04-thuoc-golomb-va-cac-van-de-lien-quan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết">
</figure>

*HOÀNG ĐỨC TÂN (Hà Nội)*

## 1. Giới thiệu

Thước Golomb là tập hợp các số nguyên (vạch) với đặc tính là nếu một khoảng cách có thể được đo bằng các vạch này thì nó được thực hiện theo một cách duy nhất. Thước này mang tên của Giáo sư *Solomon Golomb*, người Mỹ là một trong những người đầu tiên nghiên cứu mối liên quan cấu trúc của chúng với lý thuyết tổ hợp, lý thuyết mã hóa và truyền thông.

**Định nghĩa 1.** *Tập hợp $G$ gồm các số nguyên $a_1 < a_2 < \dots < a_{p-1} < a_p$ được gọi là **thước Golomb** nếu với mỗi cặp số nguyên khác nhau, giả sử $a_i < a_j$ và $a_m < a_n$, thì ta luôn có $a_j - a_i \ne a_n - a_m$.*

Kích thước của $G$ được xác định là $p$ (số lượng vạch trong $G$). Độ dài của $G$ được xác định là $a_p - a_1$ (khoảng cách lớn nhất có thể được đo bằng cách sử dụng các vạch trong $G$). Lưu ý rằng khoảng cách giữa hai vạch bất kỳ trên thước là khác với khoảng cách giữa hai vạch khác của thước. Bất kỳ thước nào có đặc điểm này đều được gọi là *"Golomb"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/portrait-golomb.webp' | relative_url }}" alt="Chân dung Solomon Golomb (1932–2016)">
  <figcaption>Solomon Golomb (1932–2016)</figcaption>
</figure>

Rõ ràng là chúng ta có thể tịnh tiến các tập hợp này: nếu $G = \{a_1, a_2, \dots, a_p\}$ là một thước Golomb thì $\{a_1 + b, a_2 + b, \dots, a_p + b\}$ cũng là một thước Golomb. Điều đó cho thấy sự lựa chọn của $a_1$ không quan trọng, vì thế nó thường được coi là $0$. Ta dễ thấy rằng nếu $G = \{a_1, a_2, \dots, a_p\}$ là một thước Golomb, thì phép phản xạ của $G$ xung quanh trung điểm $(a_1 + a_p)/2$ cũng là một thước Golomb.

### Thước Golomb dùng để làm gì?

Thước Golomb được cho là đã được *W. Babcock* "khám phá" vào năm 1953 [1]. Thước Golomb có nhiều ứng dụng khác nhau, bao gồm thiên văn học vô tuyến và lý thuyết thông tin. Ứng dụng được biết đến nhiều nhất là một ứng dụng vô tuyến điện tử.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-04-1.svg' | relative_url }}" alt="Hình 1. Một thước Golomb có năm vạch (0, 2, 8, 11, 12)">
  <figcaption>Hình 1. Một thước Golomb có năm vạch</figcaption>
</figure>

Kính thiên văn vô tuyến (ăng-ten) được đặt trong một mảng tuyến tính. Đối với mỗi cặp ăng-ten này, các tín hiệu nhận được sẽ được trừ cho nhau và sau đó có thể đưa ra suy luận về vị trí của nguồn. Những suy luận này có thể được thực hiện chính xác hơn nhiều nếu tất cả các khoảng cách giữa các ăng-ten là bội số của cùng một độ dài chung và nhiều cặp với khoảng cách khác nhau có sẵn giữa chúng và có thể được sử dụng. Bài toán tối đa hóa số khoảng cách khác nhau giữa các cặp, đồng thời giảm thiểu số lượng ăng-ten và độ dài của mảng, đã được *Solomon W. Golomb* nghiên cứu đầu tiên [10].

Trong lý thuyết thông tin, thước Golomb thường được sử dụng để phát hiện và sửa lỗi. Các thước Golomb có cùng độ dài được sử dụng để tạo ra các mã tự trực giao, những mã không có sự khác biệt chung. Các mã như vậy cho phép kiểm tra lỗi dễ dàng hơn vì phần dư thừa giữa các mã sẽ hiển thị dưới dạng lỗi và sau đó có thể được gửi lại hoặc sửa chữa [11].

## 2. Thước Golomb hoàn hảo

Lưu ý rằng thước Golomb $\{0, 1, 4, 6\}$ có thêm một đặc tính là nó có thể đo được mọi khoảng cách nguyên từ $1$ đến $6$. Chúng ta gọi một thước như vậy là *hoàn hảo*.

**Định nghĩa 2.** *Một thước Golomb $G$ có độ dài $N$ được gọi là **thước Golomb hoàn hảo** nếu mọi số nguyên $d\ (1 \le d \le N)$ đều có thể được biểu diễn dưới dạng $d = a - a_0$, với $a, a_0$ nào đó $\in G$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-04-2.svg' | relative_url }}" alt="Hình 2. Một thước Golomb hoàn hảo đo được tất cả các khoảng cách từ 1 đến 6">
  <figcaption>Hình 2. Một thước Golomb hoàn hảo đo được tất cả các khoảng cách từ 1 đến 6</figcaption>
</figure>

Vì $G$ là thước Golomb, nên biểu diễn ở trên của mỗi $d$ là duy nhất. Thật không may, có rất ít thước Golomb hoàn hảo. Chính *Golomb* đã chứng minh được định lý sau.

**Định lý (Golomb).** *Cùng với các phép tịnh tiến và phép phản xạ của chúng xung quanh điểm giữa, các thước Golomb hoàn hảo duy nhất là $\{0\}, \{0, 1\}, \{0, 1, 3\}$ và $\{0, 1, 4, 6\}$.*

Nói cách khác, *không tồn tại thước Golomb hoàn hảo có nhiều hơn $4$ vạch*. Có lẽ do cách chứng minh của Golomb là không đơn giản, nên ông chưa bao giờ công bố định lý của mình. Sau đây là một chứng minh đơn giản của định lý được thực hiện bởi *Alperin R. C.*

**Chứng minh.** Nếu $G$ là một thước Golomb hoàn hảo có kích thước $p$ và chiều dài $N$, thì do có $N$ khoảng cách cần đo và số cặp điểm khác nhau của các điểm này là $\binom{p}{2}$, nên ta phải có $N = p(p - 1)/2$, vì vậy $N$ là một số tam giác. Các số tam giác nhỏ hơn $10$ là $0, 1, 3, 6$ tương ứng với các thước được ghi trong định lý.

Giả sử rằng $G$ là một thước Golomb hoàn hảo có độ dài $N > 9$ và ta sẽ tìm kiếm mâu thuẫn. Không mất tính tổng quát, chúng ta có thể giả định rằng $a_1$, số nhỏ nhất trong $G$, bằng $0$ và do đó số lớn nhất là $a_p = N$. Theo giả thuyết, mọi số $1 \le d \le N$ đều có thể *nhận ra được* duy nhất là hiệu của hai vạch trong $G$. Vì $N$ có thể nhận ra được, nên $0$ và $N$ phải thuộc $G$. Vì $N - 1$ có thể nhận ra được nên $1$ hoặc $N - 1$ thuộc $G$. Bằng cách phản xạ $G$ xung quanh $N/2$, chúng ta có thể giả sử rằng $1 \in G$. Tiếp theo, vì $N > 3$, $N - 2$ phải nhận ra được. Vì $N - 2 > 1$ nên $G$ phải chứa một điểm khác.

Các cặp có thể nhận ra được $N - 2$ là $\{2, N\}, \{1, N - 1\}, \{0, N - 2\}$. Hai phần đầu tiên tạo ra sự nhân đôi: $1 - 0 = 2 - 1$ và $1 - 0 = N - (N - 1)$. Khả năng thứ ba là khả năng duy nhất, vì vậy $G$ chứa $N - 2$ cũng như $0, 1, N$. Các khoảng cách nhận ra được là $1, 2, N - 3, N - 2, N - 1$ và $N$.

Vì $N - 4 \notin \{1, 2\}$ nên chúng ta cần một trong các cặp $\{0, N - 4\}, \{1, N - 3\}, \{2, N - 2\}, \{3, N - 1\}, \{4, N\}$ để nhận ra được $N - 4$. Tất cả trừ trường hợp cuối cùng tạo ra khoảng cách đã nhận ra được:
$$(N - 2) - (N - 4) = N - (N - 2),$$
$$1 - 0 = (N - 2) - (N - 3),\quad 2 - 0 = N - (N - 2),\quad 1 - 0 = N - (N - 1).$$

Trường hợp cuối cùng vượt qua kiểm tra, vì vậy $G$ chứa $0, 1, 4, N - 2$ và $N$. Các khoảng cách có thể nhận ra được của $G$ là: $1, 2, 3, 4, N - 6, N - 4, N - 3, N - 2, N - 1$ và $N$. Cuối cùng, hãy xét khoảng cách $N - 5$. Vì $N - 5 \notin \{1, 2, 3, 4\}$ và $N > 9$ nên khoảng cách này không thể nhận ra được. Các cặp có thể nhận ra được khoảng cách $N - 5$ là:
$$\{0, N - 5\}, \{1, N - 4\}, \{2, N - 3\}, \{3, N - 2\}, \{4, N - 1\}, \{5, N\}.$$
Người đọc có thể dễ dàng kiểm tra rằng mỗi trường hợp này đều dẫn đến sự trùng lặp. Sự mâu thuẫn này cho thấy rằng $N < 9$ và các cấu trúc trên của các thước Golomb hoàn hảo được khẳng định bởi định lý. Đpcm.

## 3. Những thước Golomb tối ưu và hàm $G(n)$

Do những thước Golomb hoàn hảo về cơ bản là không tồn tại, nên người ta tìm kiếm những thước *"gần như hoàn hảo"*. Nói một cách đơn giản, với độ dài $N$, người ta cố gắng đặt càng nhiều điểm trong khoảng $[0, N]$ càng tốt để tập kết quả tạo thành một thước Golomb. Ngoài ra, với kích thước $p$ của thước (số vạch), người ta cố gắng xây dựng một thước Golomb có độ dài ngắn nhất có thể (là $N$) với $p$ vạch. Những thước như vậy được gọi là **Thước Golomb tối ưu**.

**Định nghĩa 3.** *Với mọi số nguyên dương $p$, gọi $G(p)$ là độ dài ngắn nhất có thể của thước Golomb có $p$ vạch. Một thước Golomb có $p$ vạch được gọi là **thước Golomb tối ưu** nếu độ dài của nó là $G(p)$.*

Trong [4] *Dimitromanolakis* đã thảo luận rất chi tiết về những thước Golomb tối ưu. Danh sách sau đây chứa các ví dụ về tất cả các thước Golomb tối ưu đã biết từ $2$ đến $24$ vạch (và năm chúng được phát hiện đầu tiên):

- $p = 2$: `0, 1` *(Babcock 1952)*
- $p = 3$: `0, 1, 3` *(Babcock 1952)*
- $p = 4$: `0, 1, 4, 6` *(Babcock 1952)*
- $p = 5$: `0, 1, 4, 9, 11` *(Babcock 1952)*
- $p = 6$: `0, 1, 4, 10, 12, 17` *(Babcock 1952)*
- $p = 7$: `0, 1, 4, 10, 18, 23, 25` *(Babcock 1952)*
- $p = 8$: `0, 1, 4, 9, 15, 22, 32, 34` *(Babcock 1952)*
- $p = 9$: `0, 3, 9, 17, 19, 32, 39, 43, 44` *(Mixon 1972)*
- $p = 10$: `0, 1, 6, 10, 23, 26, 34, 41, 53, 55` *(Robinson, Bernstein 1967)*
- $p = 11$: `0, 1, 4, 13, 28, 33, 47, 54, 64, 70, 72` *(Robinson, Bernstein 1967)*
- $p = 12$: `0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85` *(Robinson 1983)*
- $p = 13$: `0, 7, 8, 17, 21, 36, 47, 63, 69, 81, 101, 104, 106` *(Robinson & Bernstein 1967)*
- $p = 14$: `0, 5, 28, 38, 41, 49, 50, 68, 75, 92, 107, 121, 123, 127` *(Shearer 1990)*
- $p = 15$: `0, 6, 7, 15, 28, 40, 51, 75, 89, 92, 94, 121, 131, 147, 151` *(Shearer 1990)*
- $p = 16$: `0, 1, 4, 11, 26, 32, 56, 68, 76, 115, 117, 134, 150, 163, 168, 177` *(Shearer 1990)*
- $p = 17$: `0, 5, 7, 17, 52, 56, 67, 80, 81, 100, 122, 138, 159, 165, 168, 191, 199` *(Silbert 1993)*
- $p = 18$: `0, 2, 10, 22, 53, 56, 82, 83, 89, 98, 130, 148, 153, 167, 188, 192, 205, 216` *(Silbert 1993)*
- $p = 19$: `0, 4, 13, 15, 42, 56, 59, 77, 93, 116, 126, 138, 146, 174, 214, 221, 240, 245, 246` *(Rankin 1995)*
- $p = 20$: `0, 24, 30, 43, 55, 71, 75, 89, 104, 125, 127, 162, 167, 189, 206, 215, 272, 275, 282, 283` *(G&V 1997)*
- $p = 21$: `0, 4, 23, 37, 40, 48, 68, 78, 138, 147, 154, 189, 204, 238, 250, 251, 256, 277, 309, 331, 333` *(G&V 1998)*
- $p = 22$: `0, 1, 9, 14, 43, 70, 106, 122, 124, 128, 159, 179, 204, 223, 253, 263, 270, 291, 330, 341, 353, 356` *(distributed.net 1999)*
- $p = 23$: `0, 6, 22, 24, 43, 56, 95, 126, 137, 146, 172, 173, 201, 213, 258, 273, 281, 306, 311, 355, 365, 369, 372`
- $p = 24$: `0, 9, 33, 37, 38, 97, 122, 129, 140, 142, 152, 191, 205, 208, 252, 278, 286, 326, 332, 353, 368, 384, 403, 425`
- $p = 25$: `0, 12, 29, 39, 72, 91, 146, 157, 160, 161, 166, 191, 207, 214, 258, 290, 316, 354, 372, 394, 396, 431, 459, 467, 480`

*Lưu ý:* Các thước có từ $20$ đến $22$ vạch được tìm thấy bằng máy tính do nỗ lực của *Mark Garry* và *David Vanderschel*. Đối với những thước có $23, 24$ và $25$ vạch, được tìm thấy trên mạng máy tính *distributed.net*. Kỷ lục hiện tại là $G(26) = 492$ và thước Golomb tối ưu tương ứng có các vạch là:
`0, 1, 33, 83, 104, 110, 124, 163, 185, 200, 203, 249, 251, 258, 314, 318, 343, 356, 386, 430, 440, 456, 464, 475, 487, 492`.

Việc tìm kiếm thước Golomb $G(26)$ này đã kéo dài vài năm và thậm chí cho tới nay người ta vẫn chưa biết thước Golomb này có phải là duy nhất hay không [13, 14].

### Một số giới hạn của $G(n)$

Điều thú vị là chúng ta chưa biết nhiều về hàm $G(n)$. Thực tế, hầu hết các nghiên cứu gần đây về tập thước Golomb đều nhằm xác định giới hạn của hàm $G(n)$, mở rộng các giá trị đã biết của nó, cũng như tìm ra các tập thước mới, gần tối ưu đối với các $n$ lớn.

1. $G(n) \ge \dfrac{n(n - 1)}{2}$. Điều này là dễ thấy trong phân tích ở trên về thước Golomb hoàn hảo.
2. $G(n) > G(n - 1)$. Nói cách khác, $G(n)$ là một hàm đơn điệu ngặt. Điều này được thấy bằng cách xóa vạch cao nhất khỏi thước tương ứng với $G(n)$. Thước kết quả sẽ ngắn hơn và nó vẫn là Golomb vì chúng ta không thêm khoảng cách mới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-04-3.svg' | relative_url }}" alt="Hình 3. Các giá trị nhỏ nhất đã biết của G(n) chia cho n^2">
  <figcaption>Hình 3. Các giá trị nhỏ nhất đã biết của $G(n)$ chia cho $n^2$</figcaption>
</figure>

Bằng thực nghiệm, người ta thấy rằng: $G(n) < n^2$ và họ phỏng đoán rằng bất đẳng thức này luôn đúng. Tất cả các giá trị nhỏ nhất đã biết của $G(n)$ đều nhỏ hơn $n^2$ và Hình 3 chỉ ra hàm có xu hướng tiến tới $n^2$ khi $n$ càng lớn [4]. Phỏng đoán này cho tới nay vẫn chưa được chứng minh.

## 4. Một cải tiến cho giới hạn dưới

Thật ra thước Golomb đã được các nhà toán học nghiên cứu rộng rãi trong nhiều thập kỷ trước Babcock dưới cái tên *tập Sidon*. Bài toán tập Sidon lần đầu tiên được đề xuất bởi *Simon Sidon* vào năm 1932. Sau đó *Paul Erdos* đã tiếp thu vấn đề và công bố các bài báo về chủ đề này vào năm 1934. Kể từ đó có nhiều kết quả đã được chứng minh.

**Định nghĩa 4.** *Tập hợp Sidon là tập hợp con $A = \{a_1, a_2, \dots, a_N\}$ của các số tự nhiên trong đó $i < j \Rightarrow a_i < a_j$ với thuộc tính là tổng của hai phần tử nào đó trong tập hợp $A$ là khác với tổng của hai phần tử khác trong tập $A$.*

$F_2(n)$ là một hàm cho ta số lượng lớn nhất các số nguyên có thể được chọn từ $n$ số đầu tiên để tạo thành một tập hợp Sidon.

Từ định nghĩa của tập Sidon và $F_2(n)$, ta thấy rằng phải có một mối quan hệ nào đó giữa chúng với nhau. Thật vậy, *Apostolos Dimitromanolakis* đã chứng minh sự tương đương của cả hai bài toán này vào năm 2002.

**Định lý.** *$A$ là một tập Sidon khi và chỉ khi $A$ là một thước Golomb.*

**Chứng minh.**
- *Tập Sidon $\Rightarrow$ thước Golomb:* Giả sử rằng $A$ là tập Sidon nhưng không phải là thước Golomb thì khi đó tồn tại $i < j < k < m$ trong đó $a_j - a_i = a_m - a_k \Rightarrow a_j + a_k = a_m + a_i$ suy ra $A$ không phải là tập Sidon. Mâu thuẫn với giả thiết $A$ là tập Sidon. Đpcm.
- *Thước Golomb $\Rightarrow$ tập Sidon:* Giả sử rằng $A$ là thước Golomb nhưng không phải là tập Sidon thì khi đó tồn tại $i < j < k < m$ trong đó $a_j + a_k = a_m + a_i \Rightarrow a_j - a_i = a_m - a_k$ suy ra $A$ không phải thước Golomb. Mâu thuẫn. Đpcm.

Bằng cách sử dụng các mối quan hệ khác giữa $F_2(n)$ và $G(n)$, *Dimitromanolakis* [4] đã dùng định lý này để nhận được ước lượng cận dưới tốt hơn của $G(n)$ là: $G(n) > n^2 - 2n\sqrt{n} + \sqrt{n} - 2$.

## 5. Tìm kiếm Thước Golomb tối ưu và gần tối ưu

Sự phức tạp của việc tìm kiếm một thước Golomb tối ưu vẫn chưa được biết. Tuy nhiên, nó được cho là NP-khó (là một tập hợp các bài toán trong lý thuyết độ đo phức tạp tính toán "ít nhất là khó ngang bất kỳ bài toán nào trong NP") và trên thực tế, bằng cách sử dụng các phương pháp tốt nhất, việc tìm ra một chiếc thước tối ưu có kích thước $n + 1$ sẽ mất khoảng mười lần thời gian cần thiết để tìm một chiếc thước có kích thước $n$. Do khoảng thời gian khổng lồ này mà việc tạo ra $G(n)$ mới chỉ được biết đến với $n \le 26$. Điều này khiến các nhà toán học phải tìm kiếm các cách xây dựng mới để tìm ra những thước Golomb gần như tối ưu.

Sử dụng kết quả từ lý thuyết số, các nhà toán học có thể tạo ra các thước gần tối ưu trong thời gian đa thức cho các thước có số vạch là một số nguyên tố. *Paul Erdos* [5] xây dựng thước gần tối ưu sau đây vào năm 1944 khi ông phát hiện chúng có liên quan đến tập Sidon.

**Một cách xây dựng đơn giản cho thước Golomb có độ dài $n^2$:** Với mọi số nguyên tố $p$ lẻ, dãy số sau tạo thành thước Golomb:
$$2pk + (k^2 \bmod p),\quad k \in [0, p - 1].$$
Sử dụng cách xây dựng hiệu quả này đối với các số nguyên tố, *Dimitromanolakis* và cộng sự đã tạo ra các thước gần tối ưu đối với $n$ không phải là số nguyên tố.

### Thước Golomb Mô-đun

Thước Golomb mô-đun, đôi khi còn được gọi là *Thước Golomb tròn*, là một trường hợp cụ thể của Thước Golomb có cấu trúc gần như tối ưu.

**Định nghĩa 5.** *Tập hợp $k$ phần dư $a_1, a_2, \dots, a_k$ sao cho các hiệu $a_i - a_j\ (i \ne j)$ đều là $\bmod k$ khác nhau được gọi là Thước Golomb Mô-đun.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-04-4.svg' | relative_url }}" alt="Hình 4. Thước Golomb mô-đun đo được các khoảng cách 1, 2, 3, 4, 6, 7">
  <figcaption>Hình 4. Thước Golomb mô-đun đo được các khoảng cách 1, 2, 3, 4, 6, 7</figcaption>
</figure>

Lưu ý rằng thước này chỉ có $3$ vạch. Một cách tương đương để xem xét điều này là như một vòng tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-04-5.svg' | relative_url }}" alt="Hình 5. Cùng một thước đo mô-đun được xem như một hình tròn">
  <figcaption>Hình 5. Cùng một thước đo mô-đun được xem như một hình tròn</figcaption>
</figure>

Thước Golomb mô-đun tương đương với một cấu trúc toán học khác được gọi là *"tập các khoảng cách hoàn hảo"*. Có rất nhiều cấu trúc tốt cho các tập hợp khoảng cách hoàn hảo đối với một số nguyên tố.

### Một số cấu trúc
- Của *Singer*: $p + 1$ vạch có độ dài $p^2 + (p + 1)$ [9]
- Của *Bose*: $p$ vạch có độ dài $p^2 - 1$ [2]
- Của *Ruzsa*: $p$ vạch có độ dài $p^2 - p$ [8].

Bằng một lập luận đơn giản chúng ta dễ thấy rằng thước có $n$ vạch phải có $n^2 - (n + 1)$ khoảng cách khác nhau, điều dẫn đến là cấu trúc của *Ruzsa* gần như tối ưu. Thực tế, cấu trúc xây dựng của ông được sử dụng cho những thước Golomb thông thường trong nỗ lực tìm kiếm những thước gần như tối ưu.

## Tài liệu tham khảo

- [1] W.C. Babcock, *Intermodulation interference in radio systems*, Bell Systems Technical Journal (1953), 63–73.
- [2] R. C. Bose, *An affine analogue of Singer's Theorem*, J. Ind. Math. Society, 6(1942), p. 1–15.
- [3] E.J. Blum, F. Biraud, and J.C. Ribes, *On optimal synthetic linear arrays with applications to radioastronomy*, IEEE Transactions on Antennas and Propagation 22 (1974), 108–109.
- [4] A. Dimitromanolakis, *Analysis of the Golomb Ruler and the Sidon Set Problems, and Determination of Large, Near-Optimal Golomb Rulers*, Technical University of Crete, Department of Electronic and Computer Engineering, 2002.
- [5] P. Erdos and A. Renyi, *Additive properties of random sequences of positive integers*, Acta Arithmetica 6 (1960), 83–100.
- [6] William T. Rankin, *Optimal Golomb rulers: An exhaustive parallel search implementation*, Master's thesis, Duke University, Department of Electrical Engineering, 1993.
- [7] J. Robinson and A. Bernstein, *A class of binary recurrent codes with limited error propagation*, IEEE Transactions on Information Theory (1967), 106–113.
- [8] I. Z. Ruzsa, *Solving a linear equation in a set of integers I*, Acta Arithmetica, 65(1993), p. 259–282.
- [9] J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Transactions American Mathematical Society, 43(1938), p. 377–385.
- [10] A. K. Dewdney, *The Armchair Universe*, W. H. Freeman, New York, 1988.
- [11] Martin Gardner, *Wheels of Life*, W. H. Freeman, New York, 1988.
- [12] Joseph A. Gallian, *A Dynamic Survey of Graph Labeling*, The Electronic Journal of Combinatorics (2019).
- [13] James B. Shearer, *Golomb rulers webpage*, `http://www.research.ibm.com/people/s/shearer/grule.html`.
- [14] Eric W. Weisstein, *Golomb Ruler*, MathWorld: A Wolfram Web Resource, `http://mathworld.wolfram.com/GolombRuler.html`.
