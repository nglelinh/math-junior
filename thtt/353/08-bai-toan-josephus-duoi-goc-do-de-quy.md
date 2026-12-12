---
layout: thtt_article
title: "Bài toán Josephus dưới góc độ đệ quy"
slug: "08-bai-toan-josephus-duoi-goc-do-de-quy"
section: "Tin học"
author: "Phạm Trà Ân (Viện Toán học)"
issue: 353
month: "11"
year: 2006
magazine_pages: "14–15, tiếp tr. 8"
pages: "14–15, 8"
lang: vi
permalink: /thtt/353/08-bai-toan-josephus-duoi-goc-do-de-quy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/photos/banner-tin-hoc.webp' | relative_url }}" alt="Chuyên mục Tin học">
</figure>

Trong các sách báo về Toán học và Tin học, có một bài toán cổ mang tên *Bài toán Josephus* như sau:

> *Truyền thuyết kể lại rằng trong cuộc chiến tranh Do Thái – La Mã, Josephus gia nhập đội quân Do Thái. Trong một trận chiến đấu ác liệt, 41 người lính trong đó có Josephus đã bị quân La Mã vây chặt trong một hang động. Với tinh thần bất khuất, thà tự sát còn hơn là bị bắt, họ quyết định đứng thành một vòng tròn, rồi theo chiều kim đồng hồ, cứ cách một người lại tự sát một người, hết vòng này đến vòng khác, cho đến khi còn một người thì dừng. Người này sẽ phải sống và tìm cách thoát ra khỏi hang động để kể lại cho mọi người tinh thần hi sinh anh dũng của những người lính. Hỏi cần đứng ở vị trí nào trên vòng tròn 41 người để sống sót?*

Kinh nghiệm chỉ ra rằng cách tiếp cận tốt nhất các bài toán kiểu trên là hãy mở rộng bài toán ra một chút: xét bài toán Josephus với $n$ người, $n \ge 1$.

Kí hiệu $J(n)$ là vị trí người sống sót trong bài toán Josephus với $n$ người. Với $n = 1$ ta coi là $J(1) = 1$. Với $n > 1$ ta xét hai trường hợp: $n$ chẵn và $n$ lẻ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/josephus-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán Josephus trường hợp n chẵn">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/josephus-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán Josephus trường hợp n lẻ">
  <figcaption>Hình 2</figcaption>
</figure>

**a) Trường hợp $n$ chẵn**, giả sử $n = 2k$ với $k \ge 1$. Sau vòng thứ nhất còn lại $k$ người mang số cũ $1, 3, 5, \dots, 2k - 1$ và được đánh số mới là $1, 2, \dots, k$ (h. 1). Tiếp tục như thế. Một cách tổng quát, ta có $J(2k) = 2J(k) - 1$ với mọi $k \ge 1$.

**b) Trường hợp $n$ lẻ**, giả sử $n = 2k + 1$. Sau vòng thứ nhất còn lại $k$ người mang số cũ là $3, 5, \dots, 2k + 1$ và được đánh số mới là $1, 2, \dots, k$ (h. 2). Tiếp tục như thế, tổng quát ta có $J(2k + 1) = 2J(k) + 1$ với mọi $k \ge 1$.

Vậy có hệ phương trình sau:

$$\begin{cases} J(1) = 1 \\ J(2k) = 2J(k) - 1 & \text{với } k \ge 1 \\ J(2k + 1) = 2J(k) + 1 & \text{với } k \ge 1. \end{cases} \qquad (1)$$

Hệ phương trình (1) diễn tả một quy luật, được gọi là *quy luật đệ quy*. Việc tính $J(n)$ với $n$ bằng $2k$ hay $2k + 1$, dẫn về tính $J(k)$, biết $J(1) = 1$. Vì vậy hệ phương trình (1) còn được gọi là *hệ thức đệ quy*. Bài toán có hệ thức đệ quy được gọi là *bài toán đệ quy*. Trong toán học và tin học, ta gặp nhiều bài toán đệ quy như bài toán tháp Hà Nội (THTT số 280/10.2000), bài toán cắt bánh chưng ngày Tết (THTT số 307/1.2003), bài toán Josephus (THTT số 193/7.1993, số 203/5.1994, số 306/12.2002).

Các nhà tin học thấy ở hệ thức đệ quy (1) một giải thuật để tính $J(2k)$ hoặc $J(2k + 1)$ thông qua tính $J(k)$ và tiếp tục như thế. Trong tin học ta tính theo thứ tự ngược lại, từ $J(1) = 1$ tính được $J(2)$, rồi tính được $J(5)$, v.v... Cách tính như vậy gọi là *giải thuật đệ quy*. Sau đây là một chương trình con, thường được gọi là một thủ tục đệ quy, để máy tính thực hiện quá trình tính toán trên, được viết bằng ngôn ngữ tựa – Pascal:

```pascal
FUNCTION J(n) : integer;
BEGIN
  IF n = 1 THEN J := 1
  ELSE
    IF n mod 2 = 0 THEN J := 2 * J(n div 2) - 1
    ELSE J := 2 * J((n - 1) div 2) + 1;
END.
```

Cách giải này có ưu điểm là thực hiện được bằng máy tính cho nhanh kết quả nhưng không biết các tính chất của hàm $J(n)$.

Các nhà toán học lại thích một lời giải khác có thể biết thêm các tính chất lí thú của hàm $J(n)$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $J(n)$ | 1 | 1 | 3 | 1 | 3 | 5 | 7 | 1 |

| $n$ | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|
| $J(n)$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 1 |

Từ bảng này, ta có nhận xét:
- Có thể phân bảng thành từng nhóm theo $n$ trong khoảng $2^m \le n < 2^{m+1}$ với $m = 0, 1, 2, \dots$
- Trong mỗi nhóm, $J(n) = 2r + 1$ với $r = 0, 1, 2, \dots$, chừng nào $J(n)$ chưa vượt $n$ của nhóm kế tiếp theo. Nếu viết $n$ ở dạng $n = 2^m + r$ với $0 \le r < 2^m$, từ bảng trên ta thấy:
  - Với $n = 4 = 2^2 + 0$ thì $J(4) = 2r + 1 = 1$;
  - Với $n = 13 = 2^3 + 5$ thì $J(13) = 2r + 1 = 11$.

Phải chăng $J(n) = J(2^m + r) = 2r + 1$? Sau đây ta sẽ chứng minh dự đoán của ta là đúng, bằng quy nạp theo $m$.

Với $n = 1 = 2^0 + 0$ ($m = 0$ và $r = 0$) thì $J(1) = 1$ đúng. Giả sử dự đoán là đúng cho $m - 1$, ta sẽ chứng minh mệnh đề đúng cho $m$.

- **a) Trường hợp $n$ chẵn:** Giả sử $n = 2^m + r = 2k$, suy ra $r$ cũng là chẵn và $\dfrac{r}{2}$ là nguyên. Áp dụng hệ thức đệ quy (1) và giả thiết quy nạp, ta có:
  $$J(n) = J(2^m + r) = 2J\left(2^{m-1} + \frac{r}{2}\right) - 1 = 2\left(2 \cdot \frac{r}{2} + 1\right) - 1 = 2r + 1.$$
- **b) Trường hợp $n$ lẻ:** Chứng minh tương tự.

Vậy với mọi $n = 2^m + r$ mà $0 \le r < 2^m$ thì:

$$J(n) = J(2^m + r) = 2r + 1. \qquad (2)$$

Công thức (2) cho ta tính được kết quả của bài toán Josephus. Chẳng hạn:
- $J(41) = J(2^5 + 9) = 2 \cdot 9 + 1 = 19$;
- $J(100) = J(2^6 + 36) = 2 \cdot 36 + 1 = 73$.

Trong quá trình tìm nghiệm $J(n)$, ta thấy dạng lũy thừa cơ số 2 có một vai trò quan trọng. Giả sử số $n$ biểu diễn trong hệ nhị phân có dạng:

$$n = (1 b_{m-1} \dots b_1 b_0)_2$$

tức là $n = 1 \cdot 2^m + b_{m-1} 2^{m-1} + \dots + b_1 2^1 + b_0 2^0$, với $b_i$ hoặc bằng $1$, hoặc bằng $0$ ($i = 0, 1, \dots, m - 1$), thì $r = (0 b_{m-1} b_{m-2} \dots b_1 b_0)_2$ và $2r + 1 = (b_{m-1} b_{m-2} \dots b_1 b_0 1)_2$.

Từ hệ thức (2), ta có:

$$J((1 b_{m-1} b_{m-2} \dots b_1 b_0)_2) = (b_{m-1} b_{m-2} \dots b_1 b_0 1)_2 \qquad (3)$$

tức là nếu cả $n$ và $J(n)$ đều ở dạng nhị phân, thì $J(n)$ nhận được từ $n$ bằng cách chuyển số $1$ ở tận cùng bên trái về tận cùng bên phải. Thật là đơn giản và tiện lợi biết bao! Chẳng hạn:

$$J(100) = J((1100100)_2) = (1001001)_2 = 64 + 8 + 1 = 73.$$

Với $n = 2^m + r$, ta thử tính $J^{(m+1)}(n) = \underbrace{J(J(\dots J(n) \dots))}_{m+1 \text{ lần } J}$ với một vài $n$ tương đối nhỏ.

*Thí dụ:*
- $J(13) = J((1101)_2) = (1011)_2 = 11$;
- $J(11) = J((1011)_2) = (0111)_2 = 7$;
- $J(7) = J((111)_2) = (111)_2 = 7$.

Quá trình lặp lại nhiều lần khi tính hàm $J(n)$, trong đó có những lần số $0$ đứng đầu bị xóa, sẽ sinh ra một dãy các số $J(n) = n_1,\; J(n_1) = n_2, \dots$ giảm dần, cùng với số các số $0$ trong dãy $n_1, n_2, \dots$ cũng giảm dần, cuối cùng đến một $n_i$ nào đó gồm toàn số $1$. Khi đó, theo (3), ta có $J(n_i) = n_i$. Điểm $n_i$ có tính chất $J(n_i) = n_i$ được gọi là "điểm bất động" của hàm $J$, và hàm $J$ có tính chất $J(n_k) = n_{k+1}$ mà $n_{k+1} < n_k$ được gọi là có tính chất "co rút". Như vậy $J(n)$ là một hàm co rút về điểm bất động. Chẳng hạn với $n_i = 7 = (111)_2$ thì $J(7) = 7$ nên $7$ là điểm bất động và hàm $J$ đã co rút từ $13$ về $11$ và cuối cùng về $7$.

Ánh xạ có tính chất "co rút về điểm bất động" có nhiều ứng dụng trong toán học và trong tin học hiện đại. Trong toán học nó làm cơ sở cho phương pháp giải xấp xỉ các phương trình hàm. Trong tin học nó được dùng để nén tin.
