---
layout: thtt_article
title: "Một số vấn đề về nghiệm bội của phương trình"
slug: "07-mot-so-van-de-ve-nghiem-boi-cua-phuong-trinh"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phạm Ngọc Bội (ĐHSP Vinh)"
issue: 255
month: "09"
year: 1998
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/255/07-mot-so-van-de-ve-nghiem-boi-cua-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học phổ thông">
</figure>

Trong sách giáo khoa phổ thông, ta mới chỉ đề cập đến khái niệm nghiệm kép của một đa thức, tuy vậy các bài toán lại đòi hỏi các kiến thức liên quan đến khái niệm nghiệm bội (nói riêng: nghiệm kép) của một phương trình.

Ví dụ (Đề 143, 1.2): Chứng minh rằng đồ thị hàm số
$$y = \frac{-m(x + 1) + x + 2}{m(x + 1) - 1} \quad (m \ne 0)$$
luôn tiếp xúc với đường thẳng cố định.

Phần đầu lời giải là: Gọi $y = a(x + 1) + b$ là đường thẳng cần tìm thì phương trình:
$$\frac{-m(x + 1) + x + 2}{m(x + 1) - 1} = a(x + 1) + b \quad (1)$$
có nghiệm kép với mọi $m \ne 0$, hay phương trình bậc hai:
$$am(x + 1)^2 + [m(1 + b) - (1 + a)](x + 1) - (1 + b) = 0 \quad (2)$$
có nghiệm kép, $\forall m \ne 0$. Vì vậy cần phải hiểu thế nào là nghiệm kép của phương trình và các phép biến đổi nào giữ nguyên nghiệm kép của nó?

## Định nghĩa và các tính chất

**Định nghĩa:** $u$ được gọi là *nghiệm bội $n$* ($n$ là số tự nhiên, $n \ge 2$) của phương trình $f(x) = g(x)$ nếu các hàm số $f(x)$ và $g(x)$ có đạo hàm đến cấp $n - 1$ tại $u$ và $u$ là nghiệm của hệ phương trình:
$$\begin{cases} f(x) = g(x) \\ f'(x) = g'(x) \\ \dots\dots\dots\dots\dots \\ f^{(n-1)}(x) = g^{(n-1)}(x) \end{cases} \quad (3)$$
và đạo hàm cấp $n$ tại $u$ của $f(x), g(x)$ hoặc không xác định, hoặc xác định nhưng:
$$f^{(n)}(u) \ne g^{(n)}(u) \quad (4)$$

Khi $n = 2$ ta gọi là *nghiệm kép*. Từ định nghĩa ta thấy ngay: nếu $u$ thỏa mãn hệ (3) thì $u$ là nghiệm bội $k \ge n$ của phương trình $f(x) = g(x)$. Ta có một số tính chất sau:

**Tính chất 1.** Giả sử $y = f(x)$ và $y = g(x)$ là hai hàm số xác định trên $D$, khi đó đồ thị của chúng tiếp xúc với nhau tại điểm có hoành độ bằng $u \in D$ khi và chỉ khi $u$ là nghiệm bội $n$ của phương trình:
$$f(x) = g(x) \quad (5)$$

*Thật vậy,* nếu hai đồ thị tiếp xúc nhau tại $M(u, v)$ thì $u$ là nghiệm của hệ:
$$\begin{cases} f(x) = g(x) \\ f'(x) = g'(x) \end{cases} \quad (6)$$
Vậy $u$ là nghiệm bội $n$ của (5).

Ngược lại nếu $u$ là nghiệm bội $n$ của (5) thì $u$ là nghiệm của hệ (3), nhưng $n - 1 \ge 1$ nên hệ (3) có ít nhất 2 phương trình (6). Từ đó hai đồ thị phải tiếp xúc nhau tại điểm có hoành độ $u$.

Khi tìm nghiệm bội của phương trình bất kì ta thường quy về tìm nghiệm bội của đa thức vì vậy các tính chất sau có ích cho việc đó.

**Tính chất 2.** $u$ là nghiệm bội $n$ của đa thức $F(x)$ khi và chỉ khi $F(x) = (x - u)^n P(x)$ với $P(x)$ là đa thức khác $0$, không nhận $u$ là nghiệm. Vậy khi đó $u$ là nghiệm bội của đa thức $F(x)$ theo nghĩa đã biết (đa thức có đúng $n$ nghiệm bằng $u$).

*Chứng minh:* Bằng quy nạp ta có thể chứng minh công thức sau (dành cho bạn đọc):

Nếu $Q(x)$ và $R(x)$ là các hàm số của $x$ thì:
$$[Q(x)R(x)]^{(k)} = Q^{(k)}(x)R(x) + C_k^1 Q^{(k-1)}(x)R'(x) + C_k^2 Q^{(k-2)}(x)R''(x) + \dots + Q(x)R^{(k)}(x). \quad (7)$$

a) Nếu $F(x) = (x - u)^n P(x)$, dùng công thức (7) ta có:
$$[F(x)]^{(k)} = n(n - 1)\dots(n - k + 1)(x - u)^{n - k} P(x) + k n(n - 1)\dots(n - k + 2)(x - u)^{n - k + 1} P'(x) + \dots + (x - u)^n P^{(k)}(x).$$
Nên $F^{(k)}(u) = 0 \; \forall k \le n - 1$, $F^{(n)}(u) = n! P(u) \ne 0$.

b) Ngược lại nếu $u$ là nghiệm bội $n$ thì $F(x) = (x - u)^n P(x)$ với $P(x)$ là đa thức khác $0$ và $P(u) \ne 0$. Thật vậy, giả sử $F(x) = (x - u)^m P(x)$, $m \in \mathbb{N}$, $P(x)$ là đa thức khác $0$, không nhận $u$ là nghiệm.
- Nếu $m < n$ áp dụng công thức (7) ta có $F^{(m)}(u) \ne 0$, nhưng $m \le n - 1$ tức là $u$ không thỏa mãn phương trình thứ $m + 1$ trong hệ (3).
- Nếu $m > n$ áp dụng (7) ta có $F^{(k)}(u) = 0, \; \forall k \le m - 1$ (trong đó có $k = n$), tức là $F^{(n)}(u) = 0$, nên điều kiện (4) không thỏa mãn.

Vậy $m = n$.

Sử dụng tính chất 2 ta có:

**Tính chất 3.** Giả sử $b$ là số thực tùy ý, thì $u$ là nghiệm bội $n$ của đa thức
$$a_m x^m + a_{m-1} x^{m-1} + \dots + a_1 x + a_0$$
khi và chỉ khi $u - b$ là nghiệm bội $n$ của đa thức
$$a_m (x + b)^m + a_{m-1}(x + b)^{m-1} + \dots + a_1(x + b) + a_0.$$

**Tính chất 4.** Giả sử $f(x), g(x), h(x), r(x)$ là các đa thức thì $u$ là nghiệm bội $n$ của phương trình
$$\frac{f(x)}{g(x)} = \frac{h(x)}{r(x)} \quad (8)$$
khi và chỉ khi $u$ là nghiệm bội $n$ của phương trình
$$f(x)r(x) = g(x)h(x) \quad (9)$$
thỏa mãn: $g(u) \ne 0, r(u) \ne 0$.

*Cách chứng minh:* Giả sử $u$ là nghiệm bội $n$ của (9) thì $f(x)r(x) - g(x)h(x) = (x - u)^n P(x)$, trong đó $P(x)$ là đa thức khác $0$, không nhận $u$ là nghiệm; do đó nếu đặt:
$$q(x) = \frac{f(x)}{g(x)} - \frac{h(x)}{r(x)} = \frac{f(x)r(x) - g(x)h(x)}{g(x)r(x)} = (x - u)^n \frac{P(x)}{g(x)r(x)}.$$
Áp dụng (7) cho $Q(x) = (x - u)^n$, $R(x) = \dfrac{P(x)}{g(x)r(x)}$ ta có:
$$q^{(k)}(x) = n(n - 1)\dots(n - k + 1)(x - u)^{n - k} \frac{P(x)}{g(x)r(x)} + k n(n - 1)\dots(n - k + 2)(x - u)^{n - k + 1} \left(\frac{P(x)}{g(x)r(x)}\right)' + \dots + (x - u)^n \left(\frac{P(x)}{g(x)r(x)}\right)^{(k)}.$$
Vì vậy dễ dàng tính được $q^{(k)}(u) = 0 \; \forall k < n$ và $q^{(n)}(u) = n! \dfrac{P(u)}{g(u)r(u)} \ne 0$. Tức là $u$ là nghiệm bội $n$ của (8).

Ngược lại giả sử $u$ là nghiệm bội $n$ của (8), hoàn toàn tương tự chứng minh phần b của tính chất 2 ta có $u$ cũng là nghiệm bội $n$ của (9).

Do có các tính chất đã nêu ta yên tâm khi thực hiện một số phép biến đổi tương đương mà không làm thay đổi nghiệm bội của phương trình.

## Các ví dụ áp dụng

### Ví dụ 1
Ta lấy lại ví dụ (Đề 143) đã nêu trên. Ở đây ta sử dụng lời giải của đáp án bộ đề thi mà các bạn sẵn có trong tay, mặc dù có nhiều cách giải khác. Ta bổ sung một vài chỗ để lời giải chính xác, nếu không muốn nói đây là sự minh họa cho cách giải này bởi cơ sở lí thuyết đã nêu trên.

Giả sử đường thẳng $y = a(x + 1) + b$ tiếp xúc với đồ thị hàm số nói trên với mọi $m \ne 0$, khi đó hoành độ $u$ của tiếp điểm là nghiệm bội $n$ của phương trình (1), $\forall m \ne 0$.

Tức là $u$ là nghiệm bội $n$ ($u \ne \dfrac{1}{m} - 1$) của phương trình:
$$am(x + 1)^2 + [m(1 + b) - (1 + a)](x + 1) - (1 + b) = 0 \quad (2), \quad \forall m \ne 0.$$

Do tính chất 3, (2) có nghiệm bội $n$ khi và chỉ khi
$$amx^2 + [m(1 + b) - (1 + a)]x - (1 + b) = 0 \quad (10)$$
có nghiệm bội $n$. Vì (10) là phương trình bậc hai nên nghiệm bội là nghiệm kép, sau đó ta giải hệ điều kiện tương ứng. Cũng cần lưu ý rằng khi giải ra $a = b = -1$ ta phải thử lại để chứng tỏ, $\forall m \ne 0$ nghiệm kép $u$ của (2) thỏa mãn điều kiện $u \ne \dfrac{1}{m} - 1$ (tương ứng với $g(u) \ne 0$ trong tính chất 4 nói trên).

### Ví dụ 2
Với giá trị nào của $m$ thì đồ thị của các hàm số:
$$y = \frac{x^3 + (2m - 1)x^2 - (3m - 1)x - (m^2 + 3m)}{x - m}$$
và $y = x + m + 1$ tiếp xúc nhau?

**Lời giải.** Đồ thị của hai hàm số nói trên tiếp xúc nhau tại điểm có hoành độ $u$ là nghiệm bội $n$ của phương trình:
$$\frac{x^3 + (2m - 1)x^2 - (3m - 1)x - (m^2 + 3m)}{x - m} = x + m + 1.$$
Hay $u$ là nghiệm bội $n$ của phương trình:
$$x^3 + 2(m - 1)x^2 - 3mx - 2m = 0 \quad (11) \quad \text{và } u \ne m.$$

Vì $x^3 + 2(m - 1)x^2 - 3mx - 2m = (x - 2)(x^2 + 2mx + m)$, suy ra $u$ là nghiệm bội của (11) khi:

a) Nếu $u = 2$ là nghiệm bội của (11) thì $2$ phải là nghiệm của $x^2 + 2mx + m = 0$ (12) nên $m = -\dfrac{4}{5}$, khi đó $u = 2 \ne m$ nên giá trị này của $m$ được lấy.

b) Nếu $u$ là nghiệm bội của (12) thì đó là nghiệm kép, nên $m = 0$ hoặc $m = 1$. Với $m = 0$ thì $u = 0 = m$ nên giá trị này của $m$ không lấy được; với $m = 1$, $u = -1 \ne m$ nên giá trị này được lấy.

Vậy $m = 1$ hoặc $m = -\dfrac{4}{5}$ là các giá trị cần tìm. *(Chú ý: dòng kết luận cuối bản in ghi nhầm $m = 0$, đúng theo phần b là $m = 1$.)*
