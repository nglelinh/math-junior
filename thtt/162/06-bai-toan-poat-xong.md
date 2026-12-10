---
layout: thtt_article
title: "Bài toán Poát Xông"
slug: "06-bai-toan-poat-xong"
section: "Toán học và đời sống"
author: "Nguyễn Hanh"
issue: 162
month: "7–8"
year: 1988
magazine_pages: "13–15"
lang: vi
permalink: /thtt/162/06-bai-toan-poat-xong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
  <figcaption>Tiêu đề chuyên mục Toán học và đời sống (THTT Số 162, tr. 13)</figcaption>
</figure>

Poát Xông từ lúc thiếu thời đã tỏ ra là một người có năng khiếu về toán học. Một lần đi chơi, hai cha con Poát Xông rẽ vào một trại bên đường mua sữa. Hai người chỉ có một chiếc bình chứa được $8$ lít mà lại muốn mua $6$ lít. Trong khi đó, thì người chủ trại lại chỉ có một bình $12$ lít đựng đầy sữa và một bình không $5$ lít.

Làm thế nào chia đôi được số sữa $12$ lít với một bình $5$ lít và một bình $8$ lít kia?

Chú bé Poát Xông lúc đó mới lên $7$ tuổi, chợt nói:

— Khó gì việc đó, để con đong cho!

Và quả nhiên sau một số lần đong đi, chao lại, chú bé đã chia đôi được $12$ lít sữa.

Cách chia sữa của Poát Xông như sau:

| Lần đong \ Bình | $12$ | $8$ | $5$ |
| :---: | :---: | :---: | :---: |
| $0$ | $12$ | $0$ | $0$ |
| $1$ | $0$ | $8$ | $4$ |
| $2$ | $4$ | $8$ | $0$ |
| $3$ | $4$ | $3$ | $5$ |
| $4$ | $9$ | $3$ | $0$ |
| $5$ | $9$ | $0$ | $3$ |
| $6$ | $1$ | $8$ | $3$ |
| $7$ | $1$ | $6$ | $5$ |

Câu chuyện nói trên được trích trong cuốn «Cuộc sống và sự nghiệp» của Phạm Ngọc Toàn và Lê Nguyên Long, và thường được nhắc đến trong nhiều tài liệu khác dưới tiêu đề «Bài toán Poát Xông».

Đây là một giai thoại về tiểu sử các nhà bác học nhưng lại động chạm đến toán học. Vấn đề đặt ra ở đây là: Có cách chia nào hay hơn cách của Poát Xông không? Và các bài toán loại tương tự có thể giải một cách khoa học được không? Hay chỉ là do sự khôn khéo của từng người, do mò mẫm mà tìm ra?

Nếu mới xem qua ta có thể cho rằng đây chỉ đơn thuần là thủ thuật đong đo, ai vụng về sẽ phải đong nhiều lần, ai tinh ý sẽ đong được nhanh. Không có cách nào giải bằng toán học ở đây cả.

Thực ra không phải thế! Bài toán này nếu chịu khó đi sâu nghiên cứu sẽ thấy có một lý thuyết giải rất thú vị và kết quả bao giờ cũng tìm được một cách chắc chắn và hay nhất.

Trước khi đi vào cách giải ta hãy làm quen với một số khái niệm và ký hiệu cần thiết.

- *Bình $a$:* Ký hiệu là $(a)$, có nghĩa là bình có dung tích $a$ lít. Nếu trong bình $(a)$ chứa $m$ lít sữa, ta ký hiệu $(a) = m$. Điều kiện tất yếu: $m \leqslant a$.
- *Động tác rót:* Ký hiệu bằng một vectơ, hướng rót theo chiều chỉ của vectơ. Ví dụ: $(a) \to (b)$ có nghĩa là bưng bình $(a)$ đổ vào bình $(b)$. Trước lúc rót bình $(b)$ có thể có sữa hoặc không. Nếu lượng sữa trong bình $(a)$ lớn hơn khoảng trống trong bình $(b)$ thì sau lúc rót $(b) = b$. Nếu lượng sữa trong $(a)$ nhỏ hơn khoảng trống trong $(b)$ thì sau lúc rót $(a) = 0$. Trường hợp đặc biệt nếu lượng sữa bằng khoảng trống ta có $(a) = 0$ và $(b) = b$.

Muốn giải ta đi ngược lại bài toán, từ kết quả đến giả thiết. Cứ mỗi bước lại phải suy luận. Ví dụ: Kết quả là bước $n$. Từ bước $n$ suy ra $n - 1$, từ $n - 1$ suy ra $n - 2$, v.v... đến lúc nào xuất hiện giả thiết thì thôi.

Trong lúc suy luận dùng $6$ quy tắc sau:

1. Mỗi bình đại diện cho một cột, mỗi lần rót là một bước. Nếu $(a) = 0$ hoặc $(a) = a$ thì cột đó là *cột chuẩn*.
2. Trong một bước phải có ít nhất một cột chuẩn. Nếu không có cột chuẩn nào thì bước đó là vô lý (không đúng luật).
3. Véctơ luôn luôn nối với cột chuẩn. Nếu cột chuẩn là $(a) = 0$ thì gốc vectơ nằm ở $(a)$. Nếu $(a) = a$ thì mũi vectơ nằm ở $(a)$.
4. Hai bước kề nhau không được lặp lại động tác rót giữa hai cột như nhau.
5. Lúc nào xuất hiện hai cột chuẩn trong cùng một bước thì đó là lúc bài toán đã được giải.
6. Nếu trong lúc giải ta thấy xuất hiện lại bước $n$ (lặp lại chu kỳ) thì bài toán xem như không giải được.

Bây giờ ta bắt đầu giải bài toán Poát Xông.

Các bình dùng để chứa được ký hiệu là $(12)$, $(8)$, $(5)$ đại diện cho $3$ cột dọc. Hai cha con mang đi bình $(8)$ vậy $6$ lít sữa phải nằm trong bình đó. Ta có:

$$(8) = 6.$$

Số sữa còn lại là: $12 - 6 = 6$.

Bước $n$ chỉ có thể có hai trạng thái:

$$\begin{array}{cccc}
 & (12) & (8) & (5) \\
(n) & 1 & 6 & 5
\end{array}
\qquad \text{và} \qquad
\begin{array}{cccc}
 & (12) & (8) & (5) \\
(n) & 6 & 6 & 0
\end{array}$$

Trạng thái đầu cho ta các bước sau đây:

- *Bước $n - 1$:* Có hai khả năng $(12) \to (5)$ và $(8) \to (5)$. Khả năng $(12) \to (5)$ cho ta trạng thái thứ hai (sẽ xét sau), vậy chỉ còn khả năng $(8) \to (5)$. Ta được:

$$\begin{array}{cccc}
 & (12) & (8) & (5) \\
(n - 1) & 1 & 8 & 3
\end{array}$$

Ở đây cột chuẩn là $(8) = 8$.

*Chú ý:* Ta không thể chọn $(8) = 7$; $(5) = 4$ vì không phù hợp quy tắc $2$.

- *Bước $n - 2$:* Theo quy tắc $3$ và $4$ chỉ có một đáp số duy nhất $(12) \to (8)$. Ta có:

$$\begin{array}{cccc}
 & (12) & (8) & (5) \\
(n - 2) & 9 & 0 & 3
\end{array}$$

Ở đây cột chuẩn là $(8) = 0$.

Cứ tiếp tục suy luận như vậy ta được kết quả như **Bảng 1** và bước $(n - 5)$ là $(12) = 4,\; (8) = 8,\; (5) = 0$.

### Bảng 1

| Bước | $(12)$ | $(8)$ | $(5)$ | $(12)$ |
| :---: | :---: | :---: | :---: | :---: |
| $(n)$ | $1$ | $6$ | $5$ | $1$ |
| $(n - 1)$ | $1$ | $8 \to$ | $3$ | $1$ |
| $(n - 2)$ | $9 \to$ | $0$ | $3$ | $9$ |
| $(n - 3)$ | $9$ | $3 \to$ | $0$ | $9$ |
| $(n - 4)$ | $4$ | $3$ | $5 \to$ | $4$ |
| $(n - 5)$ | $4$ | $8 \to$ | $0$ | $4$ |

Ở đây xuất hiện hai cột chuẩn là $(8) = 8$ và $(5) = 0$.

Vậy bài toán đã được giải, dễ dàng thấy bước $(n - 6)$ là $(12) = 12,\; (8) = 0,\; (5) = 0$.

Kết quả được viết lại ở **Bảng 2a** (theo thứ tự ngược). Đối với trạng thái $2$ ta cũng thu được cách đong như **Bảng 2b**.

| Bảng 2a: $(12)$ | $(8)$ | $(5)$ | &nbsp;&nbsp;&nbsp;&nbsp; | Bảng 2b: $(12)$ | $(8)$ | $(5)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $12$ | $0$ | $0$ | | $12$ | $0$ | $0$ |
| $4$ | $8$ | $0$ | | $0$ | $8$ | $4$ |
| $4$ | $3$ | $5$ | | $8$ | $0$ | $4$ |
| $9$ | $3$ | $0$ | | $8$ | $4$ | $0$ |
| $9$ | $0$ | $3$ | | $3$ | $4$ | $5$ |
| $1$ | $8$ | $3$ | | $3$ | $8$ | $1$ |
| $1$ | $6$ | $5$ | | $11$ | $0$ | $1$ |
| | | | | $11$ | $1$ | $0$ |
| | | | | $6$ | $1$ | $5$ |
| | | | | $6$ | $6$ | $0$ |

Vậy bài toán này có hai lời giải, trong đó lời giải $1$ là hay nhất. So sánh với cách đong của Poát Xông ta thấy chú bé vẫn chưa tìm ra giải pháp tối ưu vì phải đong tới $7$ lần. Nhìn qua cách đong cũng thấy ngay điểm vô lý ấy: sau khi đã đổ bình $12$ vào $8$ thì trong bình đó còn lại đúng $4$ lít, việc gì phải đổ vào bình $5$ để rồi lại đổ vào bình $12$?

Vậy nếu bài toán Poát Xông sao chép chính xác hoặc nếu không phải do người đời sau soạn ra thì cách giải của ta hay hơn.

Nước ta cũng lưu truyền một bài toán tương tự, đó là bài **«Hũ ba, hũ bảy, hũ mười»**. Đại khái như sau:

> Có người mang một cái hũ $7$ lít đi mua rượu. Ông ta muốn mua $5$ lít trong lúc đó chủ quán có một hũ đựng $10$ lít rượu đầy và một hũ không $3$ lít. Làm thế nào lấy được $5$ lít rượu?

Bài toán này còn hay hơn bài toán Poát Xông vì khó giải hơn. Áp dụng thuật toán vừa nêu ta tìm được hai cách đong, trong đó cách đong $1$ là hay nhất (xem bảng bên dưới).

| Cách đong 1: $(10)$ | $(7)$ | $(3)$ | &nbsp;&nbsp;&nbsp;&nbsp; | Cách đong 2: $(10)$ | $(7)$ | $(3)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $10$ | $0$ | $0$ | | $10$ | $0$ | $0$ |
| $3$ | $7$ | $0$ | | $7$ | $0$ | $3$ |
| $3$ | $4$ | $3$ | | $7$ | $3$ | $0$ |
| $6$ | $4$ | $0$ | | $4$ | $3$ | $3$ |
| $6$ | $1$ | $3$ | | $4$ | $6$ | $0$ |
| $9$ | $1$ | $0$ | | $1$ | $6$ | $3$ |
| $9$ | $0$ | $1$ | | $1$ | $7$ | $2$ |
| $2$ | $7$ | $1$ | | $8$ | $0$ | $2$ |
| $2$ | $5$ | $3$ | | $8$ | $2$ | $0$ |
| | | | | $5$ | $2$ | $3$ |
| | | | | $5$ | $5$ | $0$ |

*Nhận xét.* Ở bài toán Poát Xông trong hai cách giải ta đều thấy xuất hiện một quy luật đong nhất định ($1 - 2$; $2 - 3$; $3 - 1$...) đó là quy luật chữ $Z$, nhưng sang bài toán này thì trở thành quy luật chữ $M$. Vậy ứng với các dữ kiện khác nhau ta sẽ thu được các quy luật đong đo khác nhau.
