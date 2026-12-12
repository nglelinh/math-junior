---
layout: thtt_article
title: "Tìm số hạng tổng quát của dãy số (dạng đa thức) khi biết một số số hạng đầu tiên"
slug: "07-tim-so-hang-tong-quat-day-so-dang-da-thuc"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Thị Tâm (GV THPT Hưng Đạo, Hải Dương)"
issue: 541
month: 7
year: 2022
magazine_pages: "32–36"
pages: "32–36"
lang: vi
permalink: /thtt/541/07-tim-so-hang-tong-quat-day-so-dang-da-thuc/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

## Lời nói đầu

> *Người yêu ơi, nếu em là dãy số*  
> *Anh xin làm giới hạn của đời em*  
> *Tình yêu ta truy hồi bao sóng gió*  
> *Khảo sát rồi lại hội tụ bên nhau!*

Đúng là như thế từ trước đến nay, dãy số là một chủ đề vô cùng thú vị trong toán học. Ngay từ thời Ấn Độ cổ, dãy số đã xuất hiện trong bài toán về số thóc trên bàn cờ. Dãy số còn tồn tại ở khắp nơi, trong tự nhiên, trong hội họa, kiến trúc, tài chính, khoa học... Hay như dãy số Fibonacci được tìm thấy trong cách tính điện trở mạch điện vật lý, trong kiến trúc cổ như Kim Tự Tháp – Ai Cập, điện Parthenon ở Hy Lạp hay trong các bức tượng cổ và các bức tranh thời kỳ Phục hưng. Nó biểu hiện quan niệm về cái đẹp và sự cân xứng, sự ưa nhìn. Không chỉ vậy, dãy số còn ứng dụng trong biểu đồ giá cả của một mã chứng khoán hay những chỉ số chứng khoán. Bài toán tìm số hạng tổng quát của một dãy số cho bởi công thức truy hồi là một bài toán khó đối với học sinh phổ thông. Khi nghiên cứu các bài toán về xác định công thức tổng quát của dãy số không ít học sinh thường thắc mắc *"Tại sao lại có được như vậy"* hay *"Sao lại có kết quả đó"*...; nhiều em không tìm được mối liên hệ giữa các bài toán, không tự xây dựng được một lớp các bài toán cùng dạng và quy trình để giải các bài toán đó.

Nhằm giúp học sinh có cái nhìn mới và dễ hiểu hơn trong quá trình giải các bài toán xác định công thức tổng quát của dãy số khi biết một số số hạng đầu tiên, bài viết này giới thiệu với bạn đọc phương pháp ứng dụng sai phân để xác định công thức tổng quát của dãy số.

## Cơ sở lí thuyết

**Định nghĩa 1.** Một hàm số $u$ xác định trên tập hợp các số nguyên dương $\mathbb{N}^*$ được gọi là một dãy số vô hạn (hay còn gọi tắt là dãy số).

Người ta thường viết dãy số dưới dạng khai triển $u_1, u_2, \dots, u_n, \dots$, trong đó $u_n = u(n)$ hoặc viết tắt là $(u_n)$. Số hạng $u_1$ được gọi là số hạng đầu, $u_n$ là số hạng tổng quát (số hạng thứ $n$) của dãy số.

*Kí hiệu:* Dãy số là hàm số với đối số là số tự nhiên $u: \mathbb{N}^* \to \mathbb{R}$, $n \mapsto u(n)$.

**Định nghĩa 2.** Cho dãy số $u: \mathbb{N}^* \to \mathbb{R}$. Sai phân cấp $1$ của $u$ là dãy số
$$\Delta u(n) = u(n + 1) - u(n).$$

**Định nghĩa 3.** Ta gọi sai phân cấp hai của dãy số $u(n)$ là sai phân của sai phân cấp $1$ của $u_n$ và nói chung sai phân cấp $k$ của dãy $u_n$ là sai phân của sai phân cấp $k - 1$ của nó. Từ đó ta có:

- Sai phân cấp hai của dãy $u(n)$ là:
$$\Delta^2 u_n = \Delta(\Delta u_n) = \Delta u_{n + 1} - \Delta u_n = (u_{n + 2} - u_{n + 1}) - (u_{n + 1} - u_n) = u_{n + 2} - 2u_{n + 1} + u_n.$$
- Sai phân cấp ba của dãy $u(n)$ là:
$$\Delta^3 u_n = \Delta(\Delta^2 u_n) = \Delta^2 u_{n + 1} - \Delta^2 u_n = (u_{n + 3} - 2u_{n + 2} + u_{n + 1}) - (u_{n + 2} - 2u_{n + 1} + u_n) = u_{n + 3} - 3u_{n + 2} + 3u_{n + 1} - u_n.$$
- Tổng quát sai phân cấp $k$ của dãy $u_n$ là:
$$\Delta^k u_n = \Delta(\Delta^{k - 1} u_n) = \Delta^{k - 1} u_{n + 1} - \Delta^{k - 1} u_n = \sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k - i}, \quad \text{với } C_k^i = \dfrac{k!}{i!(k - i)!}.$$

### Các tính chất của sai phân

**Tính chất 1.** Sai phân các cấp đều có thể biểu diễn qua các giá trị của dãy số theo công thức
$$\Delta^k u_n = \sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k - i}.$$

*Chứng minh.* Thật vậy với $k = 1$ thì $\Delta u_n = u_{n + 1} - u_n$. Giả sử công thức đúng với $k$, nghĩa là $\Delta^k u_n = \sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k - i}$. Ta cần chứng minh công thức đúng với $k + 1$:
$$\Delta^{k + 1} u_n = \Delta^k u_{n + 1} - \Delta^k u_n = \sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k + 1 - i} - \sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k - i}.$$

Ở tổng $\sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k - i}$ đổi chỉ số $i = j - 1$ ta có $\sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k - i} = \sum_{j = 1}^{k + 1} (-1)^{j - 1} C_k^{j - 1} u_{n + k - j + 1}$, sau đó lại thay biến $j = i$ ta được:
$$\Delta^{k + 1} u_n = \sum_{i = 0}^{k} (-1)^i C_k^i u_{n + k - i + 1} - \sum_{i = 1}^{k + 1} (-1)^{i - 1} C_k^{i - 1} u_{n + k - i + 1}$$
$$= (-1)^0 C_k^0 u_{n + k + 1} + (-1)^{k + 1} C_k^k u_n + \sum_{i = 1}^{k} (-1)^i (C_k^i + C_k^{i - 1}) u_{n + k - i + 1}$$
$$= (-1)^0 C_{k + 1}^0 u_{n + k + 1} + \sum_{i = 1}^{k} (-1)^i C_{k + 1}^i u_{n + k - i + 1} + (-1)^{k + 1} C_{k + 1}^{k + 1} u_n = \sum_{i = 0}^{k + 1} (-1)^i C_{k + 1}^i u_{n + k - i + 1}$$
(do $C_{k + 1}^i = C_k^i + C_k^{i - 1}$ và $C_k^k = C_{k + 1}^{k + 1}$). Do đó ta có điều chứng minh.

**Tính chất 2.** Sai phân mọi cấp của dãy số là một toán tử tuyến tính.

*Chứng minh.* Ta cần phải chứng minh $\Delta^k(ax_n + by_n) = a\Delta^k x_n + b\Delta^k y_n;\ \forall a, b \in \mathbb{R}$. Thật vậy, theo tính chất 1 ta có:
$$\Delta^k(ax_n + by_n) = \sum_{i = 0}^{k} C_k^i (-1)^i (ax_{n + k - i} + by_{n + k - i}) = a\sum_{i = 0}^{k} (-1)^i C_k^i x_{n + k - i} + b\sum_{i = 0}^{k} (-1)^i C_k^i y_{n + k - i} = a\Delta^k x_n + b\Delta^k y_n.$$

**Tính chất 3.** Sai phân cấp $k$ của đa thức bậc $m$ là:
1) Đa thức bậc $m - k$ nếu $k < m$.
2) Hằng số nếu $k = m$.
3) Bằng $0$ khi $k > m$.

*Chứng minh.* Do tính chất 2, sai phân mọi cấp của dãy số là một toán tử tuyến tính nên ta chỉ việc chứng minh cho đa thức $P_m(n) = n^m$ là đủ.
1) Ta có $\Delta n^m = (n + 1)^m - n^m = C_m^0 + C_m^1 n + \dots + C_m^{m - 1} n^{m - 1} = P_{m - 1}(n)$. Giả sử tính chất đúng với $k = s < n$. Ta chứng minh cho $k = s + 1 < n$: $\Delta^{s + 1} n^m = \Delta(\Delta^s n^m) = \Delta^s(n + 1)^m - \Delta^s n^m = \Delta P_{m - s}(n) = P_{m - s - 1}(n)$ nên tính chất đúng với $k = s + 1 < n$.
2) Nếu $k = m$ thì $\Delta^m n^m = P_{m - m}(n) = c$ (là hằng số).
3) Nếu $k > m$ ta có $\Delta^k n^m = \Delta^{k - m}(\Delta^m n^m) = \Delta^{k - m} c = \Delta^{k - m - 1}(\Delta c) = 0$.

**Tính chất 4.** $\sum_{n = a}^{N} \Delta^k u_n = \Delta^{k - 1} u_{N + 1} - \Delta^{k - 1} u_a$, với $k \in \mathbb{Z}^+$.

*Chứng minh.* Ta có $\sum_{n = a}^{N} \Delta^k u_n = \sum_{n = a}^{N} \Delta(\Delta^{k - 1} u_n) = \Delta^{k - 1} u_{a + 1} - \Delta^{k - 1} u_a + \Delta^{k - 1} u_{a + 2} - \Delta^{k - 1} u_{a + 1} + \dots + \Delta^{k - 1} u_{N + 1} - \Delta^{k - 1} u_N = \Delta^{k - 1} u_{N + 1} - \Delta^{k - 1} u_a$ (đpcm).

### Phương pháp giải (Sử dụng ứng dụng của sai phân)

Với bài toán *"Tìm số hạng tổng quát của dãy số (dạng đa thức) khi biết các số hạng đầu tiên"* để tìm ra quy luật biểu diễn là rất khó. Để giải bài toán bằng phương pháp sử dụng ứng dụng của sai phân ta làm như sau:

Đặt $\Delta u_k = u_{k + 1} - u_k$, $\Delta^2 u_k = \Delta u_{k + 1} - \Delta u_k$, $\Delta^3 u_k = \Delta^2 u_{k + 1} - \Delta^2 u_k$, ...

Ta lập bảng các giá trị $\Delta u_k, \Delta^2 u_k, \Delta^3 u_k, \dots$, nếu đến hàng nào có giá trị không đổi thì dừng lại, sau đó kết luận $u_n$ là đa thức bậc $1, 2, 3, \dots$ và ta đi tìm đa thức đó.

## Một số thí dụ

**Thí dụ 1.** Cho dãy số $(u_n)$ có dạng khai triển sau: $1; -1; -1; 1; 5; 11; 19; 29; 41; 55; \dots$ Hãy tìm công thức của số hạng tổng quát và tìm số tiếp theo?

**Lời giải.** Bảng giá trị ban đầu:

| $u_k$ | $1$ | $-1$ | $-1$ | $1$ | $5$ | $11$ | $19$ | $29$ | $41$ | $55$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\Delta u_k$ | $-2$ | $0$ | $2$ | $4$ | $6$ | $8$ | $10$ | $12$ | $14$ | |
| $\Delta^2 u_k$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | | |

Ta thấy hàng của $\Delta^2 u_k$ không đổi nên dãy số là dãy các giá trị của đa thức bậc hai giả sử $u_n = an^2 + bn + c\ (a \neq 0)$ (1) trong đó $n$ là số thứ tự của các số hạng trong dãy.

Tìm $a, b, c$ như sau: Cho $n = 1; 2; 3$ thay vào công thức (1) ta được hệ phương trình sau:
$$\begin{cases} a + b + c = 1 \\ 4a + 2b + c = -1 \\ 9a + 3b + c = -1 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = -5 \\ c = 5 \end{cases} \Rightarrow u_n = n^2 - 5n + 5.$$
Số hạng tiếp theo $u_{11} = 71$.

**Thí dụ 2.** Cho dãy số $(u_n)$ có dạng khai triển sau: $-5; -3; 11; 43; 99; 185; 307; 471; \dots$ Hãy tìm công thức của số hạng tổng quát và $2$ số hạng tiếp theo.

**Lời giải.** Bảng giá trị ban đầu:

| $u_k$ | $-5$ | $-3$ | $11$ | $43$ | $99$ | $185$ | $307$ | $471$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\Delta u_k$ | $2$ | $14$ | $32$ | $56$ | $86$ | $122$ | $164$ | |
| $\Delta^2 u_k$ | $12$ | $18$ | $24$ | $30$ | $36$ | $42$ | | |
| $\Delta^3 u_k$ | $6$ | $6$ | $6$ | $6$ | $6$ | | | |

Ta thấy hàng của $\Delta^3 u_k$ không đổi nên dãy số là dãy các giá trị của đa thức bậc ba giả sử $u_n = an^3 + bn^2 + cn + d\ (a \neq 0)$ (2) trong đó $n$ là số thứ tự của các số hạng trong dãy. Cho $n = 1; 2; 3; 4$ thay vào công thức (2) ta được hệ phương trình:
$$\begin{cases} a + b + c + d = -5 \\ 8a + 4b + 2c + d = -3 \\ 27a + 9b + 3c + d = 11 \\ 64a + 16b + 4c + d = 43 \end{cases} \Leftrightarrow \begin{cases} a + b + c + d = -5 \\ 7a + 3b + c = 2 \\ 26a + 8b + 2c = 16 \\ 63a + 15b + 3c = 48 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = 0 \\ c = -5 \\ d = -1 \end{cases} \Rightarrow u_n = n^3 - 5n - 1.$$

Hai số hạng tiếp theo là $u_9 = 683$; $u_{10} = 949$.

**Bài tập tương tự:** Với mỗi dãy số sau đây, hãy tìm công thức của số hạng tổng quát của dãy số:
1. $8; 14; 20; 26; 32; \dots$
2. $1; -2; -2; 1; 7; 16; 28; 43; 61; \dots$
3. $1; 6; 17; 34; 57; 86; 121; \dots$
4. $2; 3; 7; 14; 24; 37; \dots$
5. $3; 5; 10; 18; 29; \dots$
6. $2; 1; 5; 14; 28; 47; 71; 100; 134; 173; 217; \dots$
7. $2; 2; 8; 26; 62; 122; 212; 338; \dots$

Chúng ta tiếp tục xét bài toán đơn giản được trình bày ở nhiều sách bài tập như sau:

**Thí dụ 3.** Cho dãy số $(u_n)$ xác định như sau: $\begin{cases} u_1 = 1 \\ u_{n + 1} = u_n + 2 \end{cases}, \forall n \in \mathbb{N}^*$. Hãy xác định số hạng tổng quát của dãy?

*Nhận xét.* Việc giải quyết bài toán trên không có gì khó khăn. Học sinh có thể giải theo $3$ cách như sau:

*Cách 1.* Ta có $u_1 = 1, u_2 = u_1 + 2, u_3 = u_2 + 2, \dots, u_n = u_{n - 1} + 2$. Cộng vế với vế các hệ thức trên ta được:
$$u_1 + u_2 + u_3 + \dots + u_n = 1 + u_1 + u_2 + u_3 + \dots + u_{n - 1} + 2(n - 1) \Rightarrow u_n = 1 + 2(n - 1) \Rightarrow u_n = 2n - 1.$$

*Cách 2.* Dựa vào công thức truy hồi ta tính được dạng khai triển của dãy $(u_n)$ là $1; 3; 5; 7; 9; 11; 13; \dots$

| $u_k$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ | $13$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\Delta u_k$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | |

$\Rightarrow$ công thức tổng quát của dãy $(u_n)$ có dạng là hàm đa thức bậc nhất theo $n$, giả sử $u_n = an + b\ (a \neq 0)$ (3). Thay $n = 1$ và $n = 2$ vào (3) ta được:
$$\begin{cases} a + b = 1 \\ 2a + b = 3 \end{cases} \Leftrightarrow \begin{cases} a = 2 \\ b = -1 \end{cases} \Rightarrow u_n = 2n - 1.$$

*Cách 3.* (Tạm gọi là phương pháp đơn giản từng số hạng) Từ giả thiết ta có $u_{n + 1} - u_n = 2, \forall n \in \mathbb{N}^* \Rightarrow (u_n)$ là một cấp số cộng với số hạng đầu $u_1 = 1$ và công sai $d = 2 \Rightarrow u_n = u_1 + (n - 1)d = 1 + 2(n - 1) = 2n - 1$.

**Thí dụ 4.** Tìm công thức của số hạng tổng quát của dãy $(u_n)$ biết $\begin{cases} u_1 = -1 \\ u_{n + 1} = u_n + 3,\ n \ge 1 \end{cases}$.

**Lời giải.**

*Cách 1.* Vì $u_{n + 1} = u_n + 3, n \ge 1 \Rightarrow (u_n)$ là một cấp số cộng với số hạng đầu $u_1 = -1$ và công sai $d = 3 \Rightarrow u_n = u_1 + (n - 1)d = -1 + 3(n - 1) = 3n - 4$.

*Cách 2.* Ta có $u_1 = -1, u_2 = u_1 + 3, u_3 = u_2 + 3, \dots, u_n = u_{n - 1} + 3$. Cộng vế với vế ta được $u_n = -1 + 3(n - 1) \Rightarrow u_n = 3n - 4$.

*Cách 3.* Dựa vào công thức truy hồi ta tính được dạng khai triển của dãy $(u_n)$ là $-1; 2; 5; 8; 11; 14; 17; \dots$

| $u_k$ | $-1$ | $2$ | $5$ | $8$ | $11$ | $14$ | $17$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\Delta u_k$ | $3$ | $3$ | $3$ | $3$ | $3$ | $3$ | |

$\Rightarrow u_n = an + b\ (a \neq 0)$ (1). Thay $n = 1$ và $n = 2$ vào (1) ta được $\begin{cases} a + b = -1 \\ 2a + b = 2 \end{cases} \Leftrightarrow \begin{cases} a = 3 \\ b = -4 \end{cases} \Rightarrow u_n = 3n - 4$.

**Thí dụ 5.** Tìm công thức của số hạng tổng quát của dãy $(u_n)$ biết $\begin{cases} u_1 = 5 \\ u_{n + 1} = u_n + 3n - 2,\ n \ge 1 \end{cases}$.

**Lời giải.**

*Cách 1.* Ta có $u_1 = 5, u_2 = u_1 + 3 \cdot 1 - 2, u_3 = u_2 + 3 \cdot 2 - 2, u_4 = u_3 + 3 \cdot 3 - 2, u_5 = u_4 + 3 \cdot 4 - 2, \dots, u_n = u_{n - 1} + 3(n - 1) - 2$. Cộng vế với vế ta được:
$$u_n = 5 + 3 \cdot 1 + 3 \cdot 2 + 3 \cdot 3 + \dots + 3(n - 1) - 2(n - 1) = 5 + \dfrac{3(n - 1)n}{2} - 2(n - 1) = \dfrac{3n^2 - 7n + 14}{2}.$$

*Cách 2.* Ta có dạng khai triển của dãy số $(u_n)$ là $5; 6; 10; 17; 27; 40; 56; 75; \dots$

| $u_k$ | $5$ | $6$ | $10$ | $17$ | $27$ | $40$ | $56$ | $75$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\Delta u_k$ | $1$ | $4$ | $7$ | $10$ | $13$ | $16$ | $19$ | |
| $\Delta^2 u_k$ | $3$ | $3$ | $3$ | $3$ | $3$ | $3$ | | |

$\Rightarrow u_n = an^2 + bn + c\ (*)$. Thay $n = 1, n = 2, n = 3$ vào $(*)$ ta được:
$$\begin{cases} a + b + c = 5 \\ 4a + 2b + c = 6 \\ 9a + 3b + c = 10 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{3}{2} \\ b = -\dfrac{7}{2} \\ c = 7 \end{cases} \Rightarrow u_n = \dfrac{3}{2}n^2 - \dfrac{7}{2}n + 7 = \dfrac{3n^2 - 7n + 14}{2}.$$

**Bài tập tương tự:** Tìm công thức của số hạng tổng quát của các dãy $(u_n)$ biết:
1. $\begin{cases} u_1 = 1 \\ u_{n + 1} = u_n + 7,\ n \ge 1 \end{cases}$
2. $\begin{cases} u_1 = 99 \\ u_{n + 1} = u_n - 2n - 1,\ n \ge 1 \end{cases}$
3. $\begin{cases} u_1 = 1 \\ u_{n + 1} = u_n + n^3,\ n \ge 1 \end{cases}$
4. $\begin{cases} u_1 = 1 \\ u_{n + 1} = u_n + 2n^2,\ n \ge 1 \end{cases}$
