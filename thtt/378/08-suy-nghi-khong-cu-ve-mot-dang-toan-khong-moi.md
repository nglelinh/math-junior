---
layout: thtt_article
title: "Suy nghĩ không cũ về một dạng toán không mới"
slug: "08-suy-nghi-khong-cu-ve-mot-dang-toan-khong-moi"
section: "Diễn đàn dạy học toán"
author: "Hà Văn Thắng (GV THPT Yên Dũng số 1, Bắc Giang)"
issue: 378
month: "12"
year: 2008
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/378/08-suy-nghi-khong-cu-ve-mot-dang-toan-khong-moi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/photos/banner-dddh.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Sử dụng phương pháp tích phân hoặc đạo hàm đối với các bài toán về nhị thức Newton không còn xa lạ đối với giáo viên và học sinh. Trong các đề tuyển sinh vào các trường Đại học và Cao đẳng, dạng bài tập này cũng thường xuất hiện. Tuy nhiên, trong sách giáo khoa mới hiện nay phần Nhị thức Newton nằm ở lớp 11 (trước phần Đạo hàm và Tích phân). Vì vậy, có ý kiến cho rằng không thể giảng cho học sinh lớp 11 các bài tập thuộc dạng này. Trong bài viết này, tác giả xin trình bày cách giải các bài toán thuộc dạng trên bằng cách sử dụng các công thức về tổ hợp thuần túy. Trước hết, chúng ta bắt đầu với thí dụ sau đây.

### Thí dụ 1

*Tính tổng $S = 1 C_n^1 + 2 C_n^2 + 3 C_n^3 + \dots + (n - 1)C_n^{n-1} + n C_n^n$ ($n \in \mathbb{N}^*$).*

**Lời giải.**

- **Cách 1.** Sử dụng công thức $C_n^k = C_n^{n-k}$ với $k = 0, 1, \dots, n$, ta viết lại tổng đã cho như sau:
$$S = n C_n^0 + (n - 1)C_n^1 + (n - 2)C_n^2 + \dots + 1 C_n^{n-1}.$$
Cộng theo vế hai đẳng thức trên ta được
$$2S = n C_n^0 + n C_n^1 + n C_n^2 + \dots + n C_n^{n-1} + n C_n^n \Rightarrow 2S = n 2^n.$$
Vậy $S = n 2^{n-1}$.

- **Cách 2.** Ta có **Bổ đề:** *Với mọi $n, k \in \mathbb{N}^*$ và $n \ge k \ge 1$ thì $k C_n^k = n C_{n-1}^{k-1}$.*

*Thật vậy,* với $n, k \in \mathbb{N}^* : n \ge k \ge 1$ thì
$$k C_n^k = k \cdot \frac{n!}{(n - k)!k!} = \frac{k \cdot n \cdot (n - 1)!}{(n - k)! k \cdot (k - 1)!} = n \cdot \frac{(n - 1)!}{(n - k)!(k - 1)!} = n C_{n-1}^{k-1} \quad (\text{đpcm}).$$

Áp dụng bổ đề ta có
$$S = n\left(C_{n-1}^0 + C_{n-1}^1 + C_{n-1}^2 + \dots + C_{n-1}^{n-1}\right) = n 2^{n-1}.$$
Vậy $S = n 2^{n-1}$. $\square$

### Thí dụ 2

*Tính tổng $S = \dfrac{1}{1}C_n^0 + \dfrac{1}{2}C_n^1 + \dfrac{1}{3}C_n^2 + \dots + \dfrac{1}{n + 1}C_n^n$ ($n \in \mathbb{N}^*$).*

**Lời giải.** Theo bổ đề đã chứng minh ở phần trên suy ra với các số tự nhiên $n$ và $k$ thỏa mãn $n \ge k$ ta có $\dfrac{1}{k + 1}C_n^k = \dfrac{1}{n + 1}C_{n+1}^{k+1}$. Vì vậy
$$S = \frac{C_{n+1}^1 + C_{n+1}^2 + \dots + C_{n+1}^{n+1}}{n + 1} = \frac{1}{n + 1}(2^{n+1} - 1). \quad \square$$

**Nhận xét.** Các lời giải trên có ưu điểm là ngắn gọn, dễ trình bày và có hướng giải "tự nhiên". Quan trọng hơn cả là giáo viên có thể hướng dẫn học sinh giải ngay cả khi chưa học đạo hàm và tích phân.

### Thí dụ 3

*Tính tổng $S = 1 \cdot 2 \cdot C_n^2 + 2 \cdot 3 \cdot C_n^3 + 3 \cdot 4 \cdot C_n^4 + \dots + (n - 1)n \cdot C_n^n$, với $n \in \mathbb{N}$ và $n > 2$.*

**Lời giải.** Với $n \in \mathbb{N}$, $n > 2$ và $k = 2, 3, \dots, n$, áp dụng bổ đề ở phần trên hai lần ta có
$$(k - 1)k C_n^k = (k - 1)n C_{n-1}^{k-1} = n(k - 1)C_{n-1}^{k-1} = n(n - 1)C_{n-2}^{k-2}.$$
Như vậy ta được
$$S = (n - 1)n\left(C_{n-2}^0 + C_{n-2}^1 + C_{n-2}^2 + \dots + C_{n-2}^{n-2}\right) = (n - 1)n \cdot 2^{n-2}. \quad \square$$

### Thí dụ 4

*Tính tổng $S = 1^2 C_n^1 + 2^2 C_n^2 + \dots + n^2 C_n^n$, với $n \in \mathbb{N}, n > 2$.*

**Lời giải.** Số hạng tổng quát của tổng $S$ là $k^2 C_n^k$, với $k = 2, 3, \dots, n$, ta có
$$k^2 C_n^k = (k - 1)k C_n^k + k C_n^k = n(n - 1)C_{n-2}^{k-2} + n C_{n-1}^{k-1} \quad (\text{theo Thí dụ 3 và Thí dụ 1}).$$
Mặt khác $1^2 C_n^1 = n C_{n-1}^0$. Như vậy ta được
$$S = n(n - 1)\left(C_{n-2}^0 + C_{n-2}^1 + \dots + C_{n-2}^{n-2}\right) + n\left(C_{n-1}^0 + C_{n-1}^1 + \dots + C_{n-1}^{n-1}\right)$$
$$= n(n - 1)2^{n-2} + n 2^{n-1} = n(n + 1)2^{n-2}. \quad \square$$

### Thí dụ 5

*Chứng minh rằng*
$$\frac{1}{2}C_{2n}^1 + \frac{1}{4}C_{2n}^3 + \dots + \frac{1}{2n}C_{2n}^{2n-1} = \frac{2^{2n} - 1}{2n + 1}, \qquad (*)$$
*với $n \in \mathbb{N}^*$.*

**Lời giải.** Theo Thí dụ 2 ta có $\dfrac{1}{k + 1}C_{2n}^k = \dfrac{1}{2n + 1}C_{2n+1}^{k+1}$. Áp dụng vào bài toán ta được
$$\frac{1}{2}C_{2n}^1 + \frac{1}{4}C_{2n}^3 + \dots + \frac{1}{2n}C_{2n}^{2n-1} = \frac{1}{2n + 1}\left(C_{2n+1}^2 + C_{2n+1}^4 + \dots + C_{2n+1}^{2n}\right)$$
$$= \frac{1}{2n + 1}\left(\left(C_{2n+1}^0 + C_{2n+1}^2 + C_{2n+1}^4 + \dots + C_{2n+1}^{2n}\right) - 1\right) = \frac{1}{2n + 1}(2^{2n} - 1).$$
Ta có điều phải chứng minh. $\square$

**Nhận xét.** Bài toán trên nằm trong đề thi tuyển sinh Đại học, Cao đẳng năm 2007. Trong đáp án trình bày theo cách giải tích phân khá phức tạp. Lời giải trên đây ngắn gọn hơn và tiếp cận tự nhiên hơn.

## Bài tập dành cho bạn đọc

Tính các tổng sau đây:
1. $S_1 = 1 C_n^1 - 2 C_n^2 + 3 C_n^3 - 4 C_n^4 + \dots + (-1)^{n-1} n C_n^n$ với $n \in \mathbb{N}^*, n > 1$.
2. $S_2 = 1 C_n^0 + 2 C_n^1 + 3 C_n^2 + \dots + (n + 1)C_n^n$.
3. $S_3 = 1 C_n^2 + 2 C_n^3 + 3 C_n^4 + 4 C_n^5 + \dots + (n - 1)C_n^n$ với $n \in \mathbb{N}^*, n > 2$.
4. $S_4 = 1 C_n^2 - 2 C_n^3 + 3 C_n^4 - 4 C_n^5 + \dots + (-1)^n (n - 1)C_n^n$ với $n \in \mathbb{N}^*, n > 2$.
5. $S_5 = \dfrac{1}{2}C_n^1 - \dfrac{1}{3}C_n^2 + \dfrac{1}{4}C_n^3 - \dfrac{1}{5}C_n^4 + \dots + \dfrac{(-1)^{n+1}}{n + 1}C_n^n$ với $n \in \mathbb{N}^*$.
6. $S_6 = \dfrac{1}{2}C_n^0 + \dfrac{1}{3}C_n^1 + \dfrac{1}{4}C_n^2 + \dfrac{1}{5}C_n^3 + \dots + \dfrac{1}{n + 2}C_n^n$ với $n \in \mathbb{N}^*$.
7. $S_7 = \dfrac{2^2}{2}C_n^1 - \dfrac{2^3}{3}C_n^2 + \dfrac{2^4}{4}C_n^3 - \dfrac{2^5}{5}C_n^4 + \dots + \dfrac{(-1)^{n+1} 2^{n+1}}{n + 1}C_n^n$ với $n \in \mathbb{N}^*$.
8. $S_8 = \dfrac{1}{1!(2n - 1)!} + \dfrac{1}{3!(2n - 3)!} + \dfrac{1}{5!(2n - 5)!} + \dots + \dfrac{1}{(2n - 1)!1!}$ với $n \in \mathbb{N}^*$.
