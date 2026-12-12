---
layout: thtt_article
title: "Cần bao nhiêu điểm chia trong trên thước kẻ"
slug: 11-can-bao-nhieu-diem-chia-trong-tren-thuoc-ke
section: "Bạn có biết"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 474
month: "12"
year: 2016
magazine_pages: "28–29"
pages: [30, 31]
lang: vi
permalink: /thtt/474/11-can-bao-nhieu-diem-chia-trong-tren-thuoc-ke/
---

Hẳn là các bạn đã từng gặp bài toán sau đây khi còn là học sinh tiểu học: *“Một chiếc thước kẻ dài $13\text{ cm}$ không có vạch khắc (điểm chia) trên thước. Ta phải phân bố $4$ điểm chia vào bên trong chiếc thước đó như thế nào để với chiếc thước có vạch chia đó ta có thể đo được các đoạn thẳng có chiều dài lần lượt là $1\text{ cm}, 2\text{ cm}, 3\text{ cm}, 4\text{ cm}, 5\text{ cm}, 6\text{ cm}, 7\text{ cm}, 8\text{ cm}, 9\text{ cm}, 10\text{ cm}, 11\text{ cm}, 12\text{ cm}, 13\text{ cm}$?”*.

Từ nay về sau ta sẽ gọi các điểm chia như vậy là *các điểm chia trong*. Lời giải của bài toán được minh họa qua hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-15-thuoc-ke-13cm.svg' | relative_url }}" alt="Hình 1 — Thước kẻ dài 13 cm với 4 điểm chia trong tại 1, 2, 6, 10">
  <figcaption>Hình 1</figcaption>
</figure>

Bài toán đã được giải xong, nhưng một câu hỏi được đặt ra *“Liệu $4$ đã phải là số điểm chia ít nhất chưa?”*. Câu trả lời là đúng.

Thật vậy giả sử $3$ là số điểm chia trong của chiếc thước dài $13\text{ cm}$, hiển nhiên hai đầu mút của chiếc thước cũng là các điểm chia. Cùng với $3$ điểm chia trong và $2$ đầu mút của thước ta có $5$ điểm chia. Với $2$ điểm chia bất kỳ ta xác định được $1$ đoạn thẳng có độ dài là số tự nhiên $\le 13\text{ cm}$. Tổng số các đoạn thẳng xác định bởi $5$ điểm chia sẽ là: $\dfrac{(5 - 1)\cdot 5}{2} = 10$ đoạn thẳng. Như vậy nếu bên trong chiếc thước dài $13\text{ cm}$ chỉ có $3$ điểm chia thì với chiếc thước ấy ta chỉ đo được tối đa $10$ độ dài khác nhau, nhưng số đoạn cần đo lại là $13$ đoạn. Bởi thế với $3$ điểm chia trong chiếc thước dài $13\text{ cm}$ là không thỏa mãn điều kiện của bài toán. Và $4$ đúng là số chia trong ít nhất.

Xét bài toán tổng quát: *“Số điểm chia trong ít nhất đối với chiếc thước kẻ có độ dài $n\text{ cm}$ là bao nhiêu để với chiếc thước có các điểm chia trong ấy ta có thể đo được tất cả các đoạn thẳng có độ dài từ $1\text{ cm}$ đến $n\text{ cm}$?”*

Bài toán tổng quát này được *A. Savin* đề xuất trên Tạp chí *Kvant* của nước Nga từ năm 1976, và trong suốt 40 năm qua vẫn chưa có lời giải.

Ta xét lời giải bài toán đối với một số giá trị $n$ nhỏ ($\le 13$). Đối với chiếc thước có độ dài $1\text{ cm}$ thì không cần có điểm chia trong nào cả. Đối với chiếc thước có độ dài $2\text{ cm}$ và $3\text{ cm}$ thì chỉ cần có $1$ điểm chia trong là đủ. Với chiếc thước có độ dài $4, 5, 6\text{ cm}$ thì chỉ cần có $2$ điểm chia trong là đủ; với độ dài $7, 8, 9\text{ cm}$ cần $3$ điểm chia trong. Với chiếc thước có độ dài $10, 11, 12, 13\text{ cm}$ thì cần phải có ít nhất $4$ điểm chia trong. Toàn bộ các kết quả này được minh họa qua hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-16-thuoc-ke-1-den-13.svg' | relative_url }}" alt="Hình 2 — Cách phân bố điểm chia trong tối ưu cho n từ 1 đến 13">
  <figcaption>Hình 2</figcaption>
</figure>

Với những giá trị $n$ càng lớn thì bài toán càng trở nên khó khăn hơn. Để giải chúng rõ ràng là cần phải có một phương pháp tổng quát nào đó? Sau đây chúng ta sẽ tìm cách đánh giá số điểm chia trong (xác định cận trên và cận dưới).

Giả sử trên chiếc thước có độ dài $n\text{ cm}$ ta đặt $k$ điểm chia trong. Tính cả $2$ đầu mút trái và phải của chiếc thước ta có $(k + 2)$ điểm chia. Số đoạn thẳng được tạo thành bởi $(k + 2)$ điểm chia đó sẽ bằng $\dfrac{(k + 1)(k + 2)}{2}$. Bởi vì theo điều kiện của bài toán thì ta cần phải nhận được $n$ đoạn có độ dài khác nhau, nhưng trong $\dfrac{(k + 1)(k + 2)}{2}$ đoạn đó có thể có một số đoạn có độ dài bằng nhau, vì thế ta cần phải có bất đẳng thức:

$$n \le \frac{(k + 1)(k + 2)}{2} \Leftrightarrow \left(k + \frac{3 + \sqrt{8n + 1}}{2}\right)\left(k - \frac{-3 + \sqrt{8n + 1}}{2}\right) \ge 0.$$

Từ đó suy ra:

$$k \ge \frac{\sqrt{8n + 1} - 3}{2} \qquad (1)$$

Như vậy trên chiếc thước có chiều dài $n\text{ (cm)}$ ta cần phải có ít nhất là $\dfrac{\sqrt{8n + 1} - 3}{2}$ điểm chia trong để thỏa mãn điều kiện của bài toán (nếu số trong biểu thức là không nguyên thì ta phải lấy số nguyên lớn hơn và gần nhất với nó, ví dụ giá trị của biểu thức là $6{,}25$ chẳng hạn thì ta lấy $7$).

Tiếp theo ta sẽ phân bố $k$ điểm chia trong trên thước như sau: Đầu tiên bắt đầu từ đầu mút bên trái của thước ta đặt liên tiếp từ trái sang phải $m$ đoạn thẳng bằng nhau mà mỗi đoạn có chiều dài $1\text{ cm}$ ($m \le k$), tiếp theo từ điểm chia trong thứ $m$ trên thước ta đặt liên tiếp từ trái sang phải $(k - m)$ đoạn thẳng bằng nhau trong đó mỗi đoạn thẳng ấy có chiều dài $(m + 1)\text{ cm}$. Bây giờ ta xét chiếc thước kẻ có $k$ điểm chia trong như trên và đoạn thẳng cuối (có một đầu mút trùng với đầu mút bên phải của thước và đầu mút còn lại chính là điểm chia trong thứ $k$ mà ta vừa thực hiện) cũng có chiều dài $(m + 1)\text{ cm}$. Tính chiều dài $L$ của chiếc thước đó theo $m$ và $k$, ta có:

$$L = m + (k - m)(m + 1) + (m + 1) = -m^2 + m(k + 1) + (k + 1).$$

Dễ dàng kiểm tra được rằng trên chiếc thước có độ dài $L\text{ (cm)}$ với $k$ điểm chia trong được phân bố như trên thì điều kiện của bài toán luôn được thỏa mãn.

Bây giờ ta viết $L$ dưới dạng:

$$L = \frac{(k + 1)(k + 5)}{4} - \left(m - \frac{k + 1}{2}\right)^2.$$

Ta thấy rằng $L$ sẽ lớn nhất khi biểu thức $\left(m - \dfrac{k + 1}{2}\right)^2$ bé nhất. Và biểu thức ấy sẽ bé nhất khi $m = \dfrac{k + 1}{2}$ nếu $k$ là số lẻ hoặc khi $m = \dfrac{k + 2}{2}$ nếu $k$ là số chẵn. Từ đó suy ra:

$$L \ge \frac{(k + 1)(k + 5)}{4} - \frac{1}{4} = \frac{k^2 + 6k + 4}{4}.$$

Đặt $L = n$, ta có $n \ge \dfrac{k^2 + 6k + 4}{4}$ hay là:

$$k^2 + 6k + 4 - 4n \le 0 \Leftrightarrow (k + \sqrt{4n + 5} + 3)(k - \sqrt{4n + 5} + 3) \le 0.$$

Ta nhận được:

$$k \le \sqrt{4n + 5} - 3 \qquad (2)$$

Nếu giá trị biểu thức vế phải của $(2)$ là không nguyên thì ta phải lấy số nguyên lớn hơn và gần nhất với nó, ví dụ giá trị của biểu thức là $6{,}05$ chẳng hạn thì ta lấy số $7$.

Ký hiệu $k(n)$ là số điểm chia trong bé nhất trên thước có chiều dài $n\text{ (cm)}$ thỏa mãn điều kiện của bài toán, thì từ $(1)$ và $(2)$ ta luôn có bất đẳng thức sau:

$$\frac{\sqrt{8n + 1} - 3}{2} \le k(n) \le \sqrt{4n + 5} - 3 \qquad (3)$$

Một số kết quả với $n$ nhỏ được liệt kê ở dưới đây:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
|---|---|---|---|---|---|---|---|---|---|
| $k \ge$ | $0$ | $1$ | $1$ | $2$ | $2$ | $2$ | $3$ | $3$ | $3$ |
| $k$ | $0$ | $1$ | $1$ | $2$ | $2$ | $2$ | $3$ | $3$ | $3$ |
| $k \le$ | $0$ | $1$ | $1$ | $2$ | $2$ | $3$ | $3$ | $3$ | $4$ |

| $n$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ |
|---|---|---|---|---|---|---|
| $k \ge$ | $3$ | $4$ | $4$ | $4$ | $4$ | $4$ |
| $k$ | $4$ | $4$ | $4$ | $4$ | $5$ | $5$ |
| $k \le$ | $4$ | $4$ | $5$ | $5$ | $5$ | $5$ |

Việc tính giá trị đúng của $k(n)$ đến nay vẫn chưa có. Liệu ta có thể làm “chặt hơn” các bất đẳng thức trong $(3)$ hay không? Rất mong được các bạn trẻ yêu toán tiếp sức.
