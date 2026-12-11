---
layout: thtt_article
title: "Vài bài toán vận trù"
slug: "05-vai-bai-toan-van-tru"
section: "Toán học và đời sống"
author: "Ngô Duy Ninh"
issue: 121
month: "9–10"
year: 1981
magazine_pages: "13–16"
lang: vi
permalink: /thtt/121/05-vai-bai-toan-van-tru/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và Đời sống">
</figure>

Bài này giới thiệu với các bạn vài bài toán ứng dụng trong đời sống.

## Bài toán 1

Với ý thức tiết kiệm vật liệu, anh hay chị hãy tính xem cần chừng bao nhiêu thanh sắt mỗi thanh dài $7{,}4\text{m}$ để cắt thành $1000$ đoạn, mỗi đoạn dài $0{,}7\text{m}$, và $2000$ đoạn mỗi đoạn dài $0{,}5\text{m}$. Anh hay chị có chứng tỏ được rằng cách tính của anh chị là tiết kiệm nhất không?

*(Thi vào đại học Phú Thọ, thành phố Hồ Chí Minh, 1976)*

**Lời giải.** Ta nhận thấy muốn tiết kiệm vật liệu thì cần phải cắt mỗi thanh $7{,}4\text{m}$ thành $a$ đoạn $0{,}7\text{m}$ và $b$ đoạn $0{,}5\text{m}$ mà không có dư.

Tức là cần giải phương trình nguyên: $0{,}7a + 0{,}5b = 7{,}4$ hay:

$$7a + 5b = 74 \quad \text{với } a, b \text{ nguyên không âm} \qquad (1)$$

Từ $(1) \implies 74 = 7a + 5b \ge 7a \implies 0 \le a \le 10$, và:

$$b = \frac{74 - 7a}{5} = 15 - a - \frac{1 + 2a}{5} \implies (1 + 2a) \mathrel{\vdots} 5.$$

Mà $1 \le 1 + 2a \le 21$ và $(1 + 2a)$ lẻ nên suy ra $1 + 2a = 5$ hoặc $1 + 2a = 15$.

Do đó hoặc $a = 2 \implies b = 12$, hoặc $a = 7 \implies b = 5$.

Vậy ta có hai cách cắt một thanh $7{,}4\text{m}$ lợi nhất:

1. Cắt thành $2$ đoạn $0{,}7\text{m}$ và $12$ đoạn $0{,}5\text{m}$.
2. Cắt thành $7$ đoạn $0{,}7\text{m}$ và $5$ đoạn $0{,}5\text{m}$.

Gọi $x$ thanh được cắt theo kiểu thứ nhất và $y$ thanh cắt theo kiểu thứ hai (ở đây thanh $7{,}4\text{m}$); như vậy số đoạn $0{,}7\text{m}$ được cắt là $2x + 7y$ và số đoạn $0{,}5\text{m}$ được cắt là $12x + 5y$; mà ta cần phải cắt $1000$ đoạn $0{,}7\text{m}$ và $2000$ đoạn $0{,}5\text{m}$ nên có hệ phương trình:

$$\begin{cases} 2x + 7y = 1000 \\ 12x + 5y = 2000 \end{cases} \qquad (2)$$

Nhưng hệ $(2)$ không có nghiệm nguyên nên ta chỉ cần lấy phần nguyên các nghiệm của hệ $(2)$ là đủ. Như vậy $x = 121$ và $y = 108$.

Vậy ta đã cắt được $2x + 7y = 998$ đoạn $0{,}7\text{m}$ và $12x + 5y = 1992$ đoạn $0{,}5\text{m}$ nên chỉ cần cắt thêm $2$ đoạn $0{,}7\text{m}$ và $8$ đoạn $0{,}5\text{m}$. Ta chỉ cần cắt thêm $1$ thanh $7{,}4\text{m}$ theo kiểu thứ nhất nữa.

Vậy đã dùng tất cả là $121 + 108 + 1 = 230$ thanh $7{,}4\text{m}$.

Ta còn phải chứng tỏ cách cắt trên là tiết kiệm nhất.

Thật vậy, ta thấy tổng số độ dài của $1000$ đoạn $0{,}7\text{m}$ và $2000$ đoạn $0{,}5\text{m}$ là $0{,}7 \cdot 1000 + 0{,}5 \cdot 2000 = 1700\text{m}$; vậy phải dùng ít nhất là $\lfloor 1700 / 7{,}4 \rfloor + 1$ thanh $7{,}4\text{m}$ hay $230$ thanh $7{,}4\text{m}$ (đpcm).

Tóm lại ta chỉ cần cắt $122$ thanh $7{,}4\text{m}$ theo kiểu thứ nhất và $108$ thanh $7{,}4\text{m}$ theo kiểu thứ hai là xong.

*Mời các bạn giải bài toán sau:*

## Bài toán 2

Cần cắt ít nhất bao nhiêu thanh sắt dài $3{,}5\text{m}$ thành $1000$ đoạn mỗi đoạn dài $0{,}4\text{m}$ và $3300$ đoạn mỗi đoạn dài $0{,}6\text{m}$.

## Bài toán 3 (Lập kế hoạch sản xuất)

Có một xí nghiệp sản xuất ra $2$ loại sản phẩm $A$ và $B$. Những sản phẩm này được chế tạo từ $3$ loại nguyên liệu I, II và III. Dự trữ từng loại nguyên liệu và số lượng từng loại nguyên liệu dùng để sản xuất ra một sản phẩm được ghi trong bảng sau. Biết một sản phẩm $A$ lãi $5$ đồng, $1$ sản phẩm $B$ lãi $7$ đồng. Nên sản xuất bao nhiêu sản phẩm mỗi loại để lãi nhiều nhất?

| Loại nguyên liệu | Dự trữ | Số lượng đơn vị nguyên liệu cho sản phẩm $A$ | Số lượng đơn vị nguyên liệu cho sản phẩm $B$ |
| :---: | :---: | :---: | :---: |
| I | 8 | 2 | 1 |
| II | 14 | 3 | 2 |
| III | 25 | 4 | 6 |

**Lời giải.** Gọi $x$ và $y$ là số sản phẩm loại $A$ và $B$ được sản xuất. Ta cần tìm $x, y$ để $z = 5x + 7y$ đạt giá trị lớn nhất, và $x, y$ không thể tăng tùy ý vì số lượng dự trữ nguyên liệu có hạn.

Nhìn vào bảng ta thấy số lượng nguyên liệu I để sản xuất $x$ sản phẩm $A$ và $y$ sản phẩm $B$ là $2x + y$, số lượng này không vượt quá số lượng dự trữ, tức là $2x + y \le 8$.

Tương tự dự trữ nguyên liệu II và III cho ta điều kiện:

$$3x + 2y \le 14, \qquad 4x + 6y \le 25.$$

Ngoài ra, còn có điều kiện tự nhiên nữa là $x, y$ đều nguyên không âm. Vậy cần tìm $\max(z = 5x + 7y)$ với điều kiện:

$$\begin{cases} 2x + y \le 8 & (1) \\ 3x + 2y \le 14 & (2) \\ 4x + 6y \le 25 & (3) \\ x, y \ge 0 \text{ nguyên.} \end{cases}$$

Từ $(1)$ và $y \ge 0 \implies x \le 4$. Từ $(3)$ và $x \ge 0 \implies y \le 4$.

Từ $(1)$ ta có: $6x + 3y \le 24 \implies 6x + 4y = 6x + 3y + y \le 24 + y \le 28 \implies 3x + 2y \le 14$. Tức là từ $(1) \implies (2)$.

Nhận thấy phương trình $4x + 6y = 25$ không có nghiệm nguyên (vì vế trái là số chẵn còn vế phải là số lẻ). Nên $(3) \iff 4x + 6y \le 24$ hay $2x + 3y \le 12 \implies 6x + 3y = 2x + 3y + 4x \le 12 + 4x \le 24$ nếu $x < 4$, tức là nếu $x < 4$ thì $(3) \implies (1)$; còn nếu $x = 4$ thì phải có $y = 0$.

Vậy hệ trên tương đương với hệ:

$$\begin{cases} 2x + 3y \le 12 \\ x \le 3,\; y \le 4 \\ \text{nếu } x = 4 \text{ thì } y = 0 \\ x, y \ge 0 \text{ nguyên.} \end{cases}$$

Lần lượt xét các giá trị của $x$:

- Khi $x = 4 \implies y = 0 \implies z = 20$.
- Khi $x = 3 \implies y \le 2 \implies z \le 15 + 14 = 29$.
- Khi $x = 2 \implies y \le 2 \implies z \le 10 + 14 = 24$.
- Khi $x = 1 \implies y \le 3 \implies z \le 5 + 21 = 26$.
- Khi $x = 0 \implies y \le 4 \implies z \le 28$.

Vậy ta suy ra $\max(z = 5x + 7y) = 29$ khi $x = 3$ và $y = 2$.

Do đó phải sản xuất $3$ sản phẩm loại $A$ và $2$ sản phẩm loại $B$, khi ấy tiền lãi sẽ nhiều nhất là $29$ đồng.

## Bài toán 4

Tại một kho có chứa $n$ loại hàng có trọng lượng mỗi loại là $a_1, a_2, \dots, a_n$. Cần chuyên chở các loại hàng này đến $n$ địa điểm, biết rằng mỗi địa điểm chỉ nhận một loại hàng và cước phí chuyên chở một đơn vị hàng đến địa điểm thứ $i$ là $b_i$. Hãy tìm cách chuyên chở như thế nào để tổng các cước phí là nhỏ nhất.

**Lời giải.** Không mất tính tổng quát ta có thể giả thiết:

$$b_1 \le b_2 \le \dots \le b_n; \qquad a_1 \ge a_2 \ge \dots \ge a_n.$$

Ta thấy loại hàng thứ $i$ được chở đến địa điểm thứ $j$ sẽ có cước phí là $a_i b_j$. Do đó tổng số cước phí chuyên chở $n$ loại hàng đến $n$ địa điểm là $\sum a_i b_j$, trong đó tổng $\sum a_i b_j$ gồm $n$ số hạng và các chỉ số của $a_i$ đều khác nhau, các chỉ số của $b_j$ đều khác nhau.

Gọi $\{c_i\}$ ($i = 1, \dots, n$) là một hoán vị của dãy $\{a_i\}$ ($i = 1, 2, \dots, n$) theo một thứ tự nào đó. Như vậy vấn đề đặt ra là tìm các $\{c_i\}$ sao cho:

$$\sum_{i=1}^{n} b_i c_i \qquad (1)$$

đạt giá trị nhỏ nhất.

Nhận xét rằng, nếu $i > j$ và $c_i \ge c_j$ thì (vì $b_i \ge b_j$) $(c_i - c_j)(b_i - b_j) \ge 0$, hay $c_i b_i + c_j b_j \ge c_i b_j + c_j b_i$.

Vì vậy ứng với hoán vị $c_1, c_2, \dots, c_n$ có $c_i \ge c_j$ với $i > j$ ta có hoán vị $c'_1, c'_2, \dots, c'_n$ trong đó $c'_i = c_j$, $c'_j = c_i$, $c'_k = c_k$ với $k \ne i, k \ne j$ thì:

$$\sum_{i=1}^{n} b_i c_i \ge \sum_{i=1}^{n} b_i c'_i.$$

Điều này chứng tỏ tổng $(1)$ đạt giá trị nhỏ nhất khi $c_1 \ge c_2 \ge \dots \ge c_n$, tức là $c_i = a_i$ với mọi $i = 1, 2, \dots, n$.

Vậy tổng $(1)$ đạt giá trị nhỏ nhất là $\sum_{i=1}^{n} a_i b_i$.

Từ đây suy ra thuật toán để lập kế hoạch chuyên chở:

Ta lập bảng có $2$ hàng và $n$ cột; ghi vào hàng đầu tất cả các giá trị của cước phí theo giá trị tăng dần từ trái sang phải, hàng thứ hai xếp các loại hàng có trọng lượng giảm dần từ trái sang phải, thì tương ứng loại hàng ở cột chứa $b_i$ sẽ được chở đến địa điểm thứ $i$.

*Thí dụ:* Có $4$ loại hàng khối lượng mỗi loại $a_1 = 5, a_2 = 20, a_3 = 7, a_4 = 18$ và cước phí vận chuyển mỗi đơn vị hàng đến địa điểm thứ $i$ là $b_1 = 25, b_2 = 30, b_3 = 5, b_4 = 9$.

Ta lập bảng:

| $i$ | 3 | 4 | 1 | 2 |
| :---: | :---: | :---: | :---: | :---: |
| $b_i$ | 5 | 9 | 25 | 30 |
| $a_j$ | 20 | 18 | 7 | 5 |
| $j$ | 2 | 4 | 3 | 1 |

Vậy phải chuyển loại hàng thứ nhất đến địa điểm thứ $2$, loại hàng thứ $2$ đến địa điểm $3$, loại hàng thứ $3$ đến địa điểm $1$ và loại hàng thứ $4$ đến địa điểm thứ $4$.

*Bạn hãy giải bài toán sau:*

## Bài toán 5

Có $n$ kiện hàng cùng loại có khối lượng $a_1, a_2, \dots, a_n$, cần bán cho $n$ địa điểm, biết rằng ở mỗi địa điểm chỉ mua $1$ kiện hàng và ở địa điểm thứ $i$ người ta chịu mua với giá $b_i$ đồng mỗi đơn vị hàng; vậy phải bán như thế nào để lãi nhiều nhất? *(Cước phí chuyên chở mỗi đơn vị hàng đến các địa điểm như nhau.)*

## Bài toán 6

Một máy bay có tải trọng $M$. Có $n$ loại hàng để xếp lên máy bay đó. Trọng lượng loại hàng $i$ là $\alpha_i$ và giá $\beta_i$ đồng, cần xếp mỗi loại hàng bao nhiêu đơn vị để trọng lượng tổng cộng không vượt quá $M$ và có tổng giá trị lớn nhất?

**Lời giải.** Gọi $x_i$ là trọng lượng loại hàng thứ $i$ được xếp lên máy bay. Theo đề bài ta có:

$$0 \le x_i \le \alpha_i, \qquad x_1 + x_2 + \dots + x_n \le M.$$

Giá mỗi đơn vị hàng loại $i$ là $\beta_i / \alpha_i$ đồng, nên tổng giá trị hàng chất lên máy bay sẽ là $\sum_{i=1}^{n} (\beta_i / \alpha_i) x_i$.

Vậy vấn đề đặt ra là tìm $\max\left(z = \sum_{i=1}^{n} (\beta_i / \alpha_i) x_i\right)$ sao cho:

$$\begin{cases} 0 \le x_i \le \alpha_i & (i = 1, \dots, n) \\ \displaystyle\sum_{i=1}^{n} x_i \le M. \end{cases}$$

Đặt $\gamma_i = \beta_i / \alpha_i$ thì đưa về tìm $\max\left(z = \sum_{i=1}^{n} \gamma_i x_i\right)$ với điều kiện:

$$\begin{cases} 0 \le x_i \le \alpha_i & (i = 1, \dots, n) \\ \displaystyle\sum_{i=1}^{n} x_i \le M. \end{cases}$$

Nếu $M \ge \alpha_1 + \alpha_2 + \dots + \alpha_n$ ta chỉ cần chất tất cả các loại hàng lên máy bay là xong, nên từ đây để giải bài toán ta chỉ giả thiết $M < \alpha_1 + \alpha_2 + \dots + \alpha_n$.

Không mất tính tổng quát ta có thể giả thiết $\gamma_1 \ge \gamma_2 \ge \dots \ge \gamma_n$.

Dễ thấy rằng để $z$ đạt $\max$ thì phải có $\sum_{i=1}^{n} x_i = M$. Vì vậy bài toán đưa về tìm $\max\left(z = \sum_{i=1}^{n} \gamma_i x_i\right)$ với điều kiện:

$$\begin{cases} 0 \le x_i \le \alpha_i & (i = 1, 2, \dots, n) \\ \displaystyle\sum_{i=1}^{n} x_i = M \\ \gamma_1 \ge \gamma_2 \ge \dots \ge \gamma_n \ge 0. \end{cases}$$

Ta chứng minh nghiệm $x_i$ của bài toán sau cùng này thỏa mãn:

$$\sum_{i=1}^{j} x_i = \min\left(M,\; \sum_{i=1}^{j} \alpha_i\right) \quad \text{với mọi } j = 1, 2, \dots, n.$$

Ta chứng minh điều kiện bằng quy nạp theo số ẩn số $n$.

Rõ ràng khi $n = 1$ bài toán đúng. Ta giả thiết kết luận của bài toán trên cũng đúng với $(n - 1)$ ẩn số.

Xét bài toán trên khi có $n$ ẩn số. Ta có:

$$\begin{aligned}
z = \sum_{i=1}^{n} \gamma_i x_i &= \gamma_n\left(\frac{\gamma_1}{\gamma_n} x_1 + \dots + \frac{\gamma_{n-1}}{\gamma_n} x_{n-1} + x_n\right) \\
&= \gamma_n\left[\sum_{i=1}^{n} x_i + \sum_{i=1}^{n-1}\left(\frac{\gamma_i}{\gamma_n} - 1\right) x_i\right] \\
&= \gamma_n M + \sum_{i=1}^{n-1} (\gamma_i - \gamma_n) x_i.
\end{aligned}$$

Nên bài toán đưa về tìm $\max\left(z - \gamma_n M = \sum_{i=1}^{n-1} (\gamma_i - \gamma_n) x_i\right)$ với điều kiện:

$$\begin{cases} 0 \le x_i \le \alpha_i & (i = 1, \dots, n) \\ \displaystyle\sum_{i=1}^{n-1} x_i = M - x_n \\ \gamma_1 \ge \gamma_2 \ge \dots \ge \gamma_n \ge 0. \end{cases}$$

Nhận thấy vì biểu thức $z - \gamma_n M$ không chứa ẩn $x_n$ nên để $z - \gamma_n M$ đạt $\max$ thì $M - x_n$ phải đạt $\max$, tức là:

$$M - x_n = \sum_{i=1}^{n-1} x_i = \min\left(M,\; \sum_{i=1}^{n-1} \alpha_i\right).$$

Đặt $z - \gamma_n M = z'$, $\gamma_i - \gamma_n = \gamma'_i$ ($i = 1, 2, \dots, n - 1$), $M - x_n = M'$ thì bài toán tương đương với tìm $\max\left(z' = \sum_{i=1}^{n-1} \gamma'_i x_i\right)$ với điều kiện:

$$\begin{cases} 0 \le x_i \le \alpha_i & (i = 1, 2, \dots, n - 1) \\ x_1 + \dots + x_{n-1} = M' \\ \gamma'_1 \ge \gamma'_2 \ge \dots \ge \gamma'_{n-1} \ge 0. \end{cases}$$

Đây chính là bài toán với $(n - 1)$ ẩn số. Vậy theo giả thiết quy nạp thì:

$$\sum_{i=1}^{j} x_i = \min\left(M',\; \sum_{i=1}^{j} \alpha_i\right) \quad \text{với mọi } j = 1, 2, \dots, n - 1.$$

Nhưng $\sum_{i=1}^{n-1} \alpha_i \ge \sum_{i=1}^{j} \alpha_i$ ($\forall j = 1, \dots, n - 1$) nên:

$$\min\left(\min\left(M, \sum_{i=1}^{n-1} \alpha_i\right), \sum_{i=1}^{j} \alpha_i\right) = \min\left(M, \sum_{i=1}^{j} \alpha_i\right) \quad \forall j = 1, \dots, n - 1.$$

Tức là:

$$\min\left(M', \sum_{i=1}^{j} \alpha_i\right) = \min\left(M, \sum_{i=1}^{j} \alpha_i\right) \quad \forall j = 1, \dots, n - 1.$$

Do đó ta có $\sum_{i=1}^{j} x_i = \min\left(M, \sum_{i=1}^{j} \alpha_i\right)$ ($\forall j = 1, \dots, n - 1$). Kết hợp với $\sum_{i=1}^{n} x_i = M = \min\left(M, \sum_{i=1}^{n} \alpha_i\right)$, ta được:

$$\sum_{i=1}^{j} x_i = \min\left(M, \sum_{i=1}^{j} \alpha_i\right) \quad \forall j = 1, \dots, n \quad (\text{đpcm}).$$

Từ đây ta suy ra thuật toán để chất hàng như sau:

Lập bảng gồm $2$ hàng và $n$ cột. Hàng đầu ghi giá tiền của mỗi đơn vị của từng loại hàng tức là tỉ số $\beta_i / \alpha_i$ sao cho nó giảm từ trái sang phải. Hàng thứ hai ghi trọng lượng của loại hàng tương ứng với giá tiền đó.

Gọi $i$ là cột nhỏ nhất có tính chất: tổng số các trọng lượng hàng ở cột $1, 2, \dots, i - 1$ bé hơn $M$ còn tổng số các trọng lượng hàng ở cột $1, 2, \dots, i$ không bé hơn $M$. Khi ấy tất cả các lượng hàng ở các cột $1, 2, \dots, i - 1$ được chất hết lên máy bay, và chỉ chất thêm loại hàng ở cột $i$ một lượng bằng hiệu số giữa $M$ và tổng các lượng hàng ở các cột $1, 2, \dots, i - 1$. Còn nếu không có cột $i$ nào thỏa mãn tính chất trên thì ta chất tất cả các loại hàng lên máy bay.

*Thí dụ:* Cho $\alpha_1 = 5, \alpha_2 = 7, \alpha_3 = 2, \alpha_4 = 10$; $\beta_1 = 7, \beta_2 = 4, \beta_3 = 8, \beta_4 = 20$ và $M = 22$.

Lập bảng:

| Cột | 1 | 2 | 3 | 4 |
| :---: | :---: | :---: | :---: | :---: |
| $i$ | 3 | 4 | 1 | 2 |
| $\beta_i / \alpha_i$ | $8/2 = 4$ | $20/10 = 2$ | $7/5$ | $4/7$ |
| $\alpha_i$ | 2 | 10 | 5 | 7 |

Ta có: $\alpha_3 < M$, $\alpha_3 + \alpha_4 < M$, $\alpha_3 + \alpha_4 + \alpha_1 < M$ và $\alpha_3 + \alpha_4 + \alpha_1 + \alpha_2 > M$.

Vậy chất tất cả các loại hàng thứ $1, 3, 4$ có được và thêm $22 - 17 = 5$ trọng lượng hàng loại thứ $2$ lên máy bay.

Khi đó tổng số giá trị sẽ lớn nhất là:

$$\left(\frac{8}{2}\right) \cdot 2 + \left(\frac{20}{10}\right) \cdot 10 + \left(\frac{7}{5}\right) \cdot 5 + \left(\frac{4}{7}\right) \cdot 5 = 37\frac{6}{7} \text{ đồng}.$$

*(Lưu ý: bản in gốc viết nhầm thừa số cuối thành $(4/7) \cdot 2$ nên ghi kết quả $36\frac{1}{7}$ đồng.)*
