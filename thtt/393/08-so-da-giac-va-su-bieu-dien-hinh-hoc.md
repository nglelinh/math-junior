---
layout: thtt_article
title: "Số đa giác và sự biểu diễn hình học"
slug: "08-so-da-giac-va-su-bieu-dien-hinh-hoc"
section: "Từ kho tàng toán học"
author: "Trần Đình Viện (Hà Nội)"
issue: 393
month: "03"
year: 2010
magazine_pages: "14–15, 29"
pages: "14–15, 29"
lang: vi
permalink: /thtt/393/08-so-da-giac-va-su-bieu-dien-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/photos/header-kho-tang.webp' | relative_url }}" alt="Từ kho tàng toán học">
</figure>

Từ thời cổ Hy Lạp môn phái Pythagore đã biết biểu diễn hình học các số bằng cách sắp xếp các điểm theo các cạnh của các hình đa giác đều và đồng dạng với nhau sao cho các điểm trên mỗi cạnh đa giác cách đều nhau; số các điểm của một hình như thế gọi là **số đa giác**.

### I. Số đa giác và công thức của nó

#### 1.1. Số tam giác

Xét tam giác đều có hai cạnh chung đỉnh nằm trên góc $xOy$ mà có $n$ điểm trên mỗi cạnh (kể cả hai đầu mút). Coi $T_1 = 1$ và cho $n = 2, 3, 4, \dots$ rồi tính số các điểm đã có trên hình ta được dãy số tam giác (Hình 1):

$$T_1 = 1, \quad T_2 = 1 + 2 = 3, \quad T_3 = 1 + 2 + 3 = 6, \quad T_4 = 1 + 2 + 3 + 4 = 10, \dots$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Biểu diễn hình học số tam giác">
  <figcaption>Hình 1</figcaption>
</figure>

Công thức truy hồi (truy toán) của dãy số tam giác là $T_1 = 1$ và $T_n = T_{n-1} + n$ với $n = 2, 3, 4, \dots$

Bằng quy nạp ta chứng minh được

$$T_n = 1 + 2 + 3 + \dots + n = \frac{n(n+1)}{2} \quad \text{với } n = 1, 2, 3, \dots \qquad (1)$$

#### 1.2. Số đa giác

Xét đa giác đều $k$ cạnh có hai cạnh chung đỉnh nằm trên góc $xOy$ mà có $n$ điểm trên mỗi cạnh (kể cả hai đầu mút). Coi $G_k(1) = 1$ và cho $n = 2, 3, 4, \dots$ rồi tính số các điểm đã có trên hình ta được dãy số đa giác.

Công thức truy hồi của dãy số đa giác là $G_k(1) = 1$ và

$$G_k(n) = G_k(n-1) + (k-2)(n-1) + 1 \quad \text{với } n = 2, 3, 4, \dots \qquad (2)$$

Thực vậy $(k-2)(n-1) + 1$ chính là số các điểm trên $k-2$ cạnh của đa giác thứ $n$, không kể các điểm trên hai cạnh của đa giác thứ $n-1$ mà nằm trên $Ox, Oy$.

Trong công thức $(2)$ cho $n$ chạy từ $2$ đến $n$ ta được $n-1$ đẳng thức, cộng $n-1$ đẳng thức này rồi biến đổi, rút gọn ta được

$$G_k(n) = (k-2)(1 + 2 + 3 + \dots + (n-1)) + n = \frac{(k-2)n(n-1)}{2} + n$$

hay

$$G_k(n) = \frac{(k-2)n^2 - (k-4)n}{2} \qquad (3)$$

trong đó $k \ge 3$ và $n = 1, 2, 3, \dots$ Cũng có thể thu được $(3)$ bằng cách sử dụng $(2)$ và chứng minh bằng quy nạp.

Cho $k$ bằng $4, 5, 6, 8$ ta có các dãy số đa giác sau đây.

#### 1.3. Số hình vuông (số tứ giác)

Công thức truy hồi của dãy số hình vuông là $V_1 = 1$ và $V_n = V_{n-1} + 2n - 1$ với $n = 2, 3, 4, \dots$

Công thức tổng quát của dãy số hình vuông là

$$V_n = 1 + 3 + 5 + \dots + (2n-1) = n^2 \quad \text{với } n = 1, 2, 3, \dots$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Biểu diễn hình học số hình vuông">
  <figcaption>Hình 2</figcaption>
</figure>

#### 1.4. Số ngũ giác

Công thức truy hồi của dãy số ngũ giác là $N_1 = 1$ và $N_n = N_{n-1} + 3n - 2$ với $n = 2, 3, 4, \dots$

Công thức tổng quát của dãy số ngũ giác là $N_n = \dfrac{3n^2 - n}{2}$ với $n = 1, 2, 3, \dots$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Biểu diễn hình học số ngũ giác">
  <figcaption>Hình 3</figcaption>
</figure>

#### 1.5. Số lục giác

Công thức truy hồi của dãy số lục giác là $L_1 = 1$ và $L_n = L_{n-1} + 4n - 3$ với $n = 2, 3, 4, \dots$

Công thức tổng quát của dãy số lục giác là

$$L_n = 2n^2 - n \quad \text{với } n = 1, 2, 3, \dots \qquad (4)$$

#### 1.6. Số bát giác

Công thức truy hồi của dãy số bát giác là $B_1 = 1$ và $B_n = B_{n-1} + 6n - 5$ với $n = 2, 3, 4, \dots$

Công thức tổng quát của dãy số bát giác là

$$B_n = 3n^2 - 2n \quad \text{với } n = 1, 2, 3, \dots \qquad (5)$$

### II. Số đa giác có nhiều hình biểu diễn

Ta thử xét xem một số đa giác có thể có nhiều hình biểu diễn khác nhau không? Nói cách khác phương trình $G_k(n) = G_h(r)$ có các nghiệm nguyên dương $k, h, n, r$ với $k \ne h$ và $n > 1$ không?

Sử dụng $(3)$ thì phương trình trên tương đương với

$$(k-2)n^2 - (k-4)n = (h-2)r^2 - (h-4)r \qquad (6)$$

trong đó $k, h, n, r$ là các số nguyên dương và $k \ne h, n \ne 1$.

Phương trình $(6)$ rất tổng quát, ta chỉ xét một số trường hợp riêng của $(6)$ khi cho trước các số $k, h$.

#### 2.1. Phương trình $G_3(n) = G_6(r)$ hay $T_n = L_r \quad (7)$

Thay các công thức $(1)$ $T_n = G_3(n) = \dfrac{n(n+1)}{2}$ và $(4)$ $L_r = G_6(r) = 2r^2 - r$ vào $(7)$ được

$$n(n+1) = 4r^2 - 2r, \quad \text{hay} \quad n(n+1) = (2r-1)\cdot 2r \qquad (8)$$

Có thể thay $k = 3, h = 6$ vào $(6)$ cũng có $(8)$.

Vì hai vế của phương trình $(8)$ đều là tích của hai số nguyên dương liên tiếp nên phương trình $(8)$ chỉ có nghiệm là $n = 2r - 1$, nghĩa là $G_3(2r-1) = G_6(r)$ với số nguyên dương $r$ tùy ý, hay là $T_{2r-1} = L_r$, như vậy mỗi số lục giác thứ $r$ là số tam giác thứ $2r - 1$.

#### 2.2. Phương trình $G_3(n) = G_8(r)$ hay $T_n = B_r \quad (9)$

Thay các công thức $(1)$ và $B_r = 3r^2 - 2r$ vào $(9)$ được

$$n^2 + n = 6r^2 - 4r \qquad (10)$$

Có thể thay $k = 3, h = 8$ vào $(6)$ cũng có $(10)$. Biến đổi $(10)$ thành dạng các bình phương:

$$\left(n + \frac{1}{2}\right)^2 = 6\left(r - \frac{1}{3}\right)^2 - \frac{15}{36} \quad \text{hay} \quad 9(2n+1)^2 = 6 \cdot 4(3r-1)^2 - 15.$$

Đặt $x = 3(2n+1)$ và $y = 2(3r-1) \quad (11)$ thì phương trình $(10)$ trở thành

$$x^2 - 6y^2 = -15 \qquad (12)$$

Phương trình $(12)$ là phương trình Pell. Người ta đã tìm được tất cả các nghiệm $(x_m; y_m)$, $m = 1, 2, 3, \dots$ của phương trình vô định này. Ta xét một số nghiệm có giá trị nhỏ nhất của $(12)$ và tương ứng của $(10), (9)$:

- Với $(x_1; y_1) = (3; 2)$ thì $n = r = 0$ (loại).
- Với $(x_2; y_2) = (9; 4)$ thì $n = r = 1$ nên có $T_1 = B_1 = 1$.
- Với $(x_3; y_3) = (39; 16)$ thì $n = 6, r = 3$ nên có $T_6 = B_3 = 21$.
- Với $(x_4; y_4) = (93; 38)$ thì $r$ không nguyên.
- Với $(x_5; y_5) = (387; 158)$ thì $r$ không nguyên.
- Với $(x_6; y_6) = (921; 376)$ thì $n = 153, r = 63$ nên có $T_{153} = B_{63} = 11781$.
- Với $(x_7; y_7) = (3831; 1564)$ thì $n = 638, r = 261$ nên có $T_{638} = B_{261} = 203841$.
- Với $(x_{10}; y_{10}) = (90249; 36844)$ thì $n = 15041, r = 6141$ nên có $T_{15041} = B_{6141} = 113123361$.

Như thế các số đa giác $21, 11781, 203841, 113123361$ có ít nhất hai hình biểu diễn.

Nghiệm tổng quát $(x_m; y_m)$ của phương trình $(12)$ có dạng truy hồi như sau: các số $(x_1; y_1) = (3; 2)$, $(x_2; y_2) = (9; 4)$, $(x_3; y_3) = (39; 16)$, $(x_4; y_4) = (93; 38)$ và

$$\begin{cases} x_{m+4} = 10x_{m+2} - x_m \\ y_{m+4} = 10y_{m+2} - y_m \end{cases} \quad \text{với } m = 1, 2, 3, \dots$$

Kết hợp nghiệm của các phương trình $(7)$ và $(9)$ ta có

$$T_{153} = L_{77} = B_{63} = 11781, \qquad T_{15041} = L_{7521} = B_{6141} = 113123361.$$

Như vậy hai số đa giác trên có ít nhất ba hình biểu diễn. Các bạn có thể tiếp tục tìm thêm các nghiệm của phương trình $(9)$ hoặc tiếp tục giải với các cặp số $k, h$ khác.

*(Theo Bulletin của APMEP số 479 tháng 7/2008)*
