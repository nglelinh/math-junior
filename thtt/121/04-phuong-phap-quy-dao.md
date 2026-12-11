---
layout: thtt_article
title: "Phương pháp quỹ đạo"
slug: "04-phuong-phap-quy-dao"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phan Đức Thành"
issue: 121
month: "9–10"
year: 1981
magazine_pages: "10–12"
lang: vi
permalink: /thtt/121/04-phuong-phap-quy-dao/
---

Bài này giới thiệu một trong những phương pháp có hiệu quả để giải các bài toán tổ hợp, đó là *phương pháp quỹ đạo*. Nội dung của phương pháp quỹ đạo trong các bài toán tổ hợp là chỉ ra cách giải thích hình học cho phép đưa bài toán về việc tính số đường đi (hay số quỹ đạo) có một tính chất xác định nào đó.

Ưu điểm của phương pháp quỹ đạo là tính trực quan trong cách chứng minh.

«Bài toán con ếch» (tức bài toán số 6 trong kỳ thi Toán Quốc tế lần thứ 21) có thể giải bằng phương pháp quỹ đạo (xem *Toán học và tuổi trẻ* số 2/1980).

Bài này giới thiệu một số bài toán điển hình có thể giải bằng phương pháp quỹ đạo.

## 1. Một số bài toán điển hình

**Bài toán 1.** Chứng minh rằng:

$$C_{2n}^n = (C_n^0)^2 + (C_n^1)^2 + \dots + (C_n^n)^2.$$

*Giải:* Ta hãy xét một mạng lưới kẻ ô vuông cỡ $n \times n$. Số đường đi ngắn nhất (theo mạng lưới) từ điểm $O = (0, 0)$ đến điểm $M = (n, n)$ bằng $C_{2n}^n$. Chú ý rằng mỗi đường đi ấy đi qua một và chỉ một điểm $A_k = (k, n - k)$ nằm trên đường chéo $BC$. Số đường đi từ $O$ đến $A_k$ bằng:

$$C_{k + (n - k)}^k = C_n^k.$$

Số đường đi từ $A_k$ đến $M$ bằng $C_{n - k + k}^k = C_n^k$. Do đó số đường đi từ $O$ đến $M$ đi qua $A_k$ bằng $C_n^k \cdot C_n^k = (C_n^k)^2$. Từ đó dễ dàng suy ra hệ thức phải chứng minh.

Hơn nữa ta có hệ thức tổng quát hơn:

$$C_n^0 C_m^k + C_n^1 C_m^{k-1} + \dots + C_n^k C_m^0 = C_{n+m}^k.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/figures/fig-04-h1.svg' | relative_url }}" alt="Mạng lưới ô vuông cỡ n × n với đường chéo BC">
  <figcaption>Mạng lưới ô vuông $n \times n$ với đường chéo $BC$</figcaption>
</figure>

**Bài toán 2.** Chứng minh rằng:

$$C_n^m = C_{n-1}^{m-1} + C_{n-2}^{m-1} + \dots + C_{m-1}^{m-1}.$$

*Giải:* Trên mạng lưới kẻ ô vuông ta hãy xét tất cả các đường gấp khúc ngắn nhất nối điểm $O = (0, 0)$ với điểm $M = (m, n - m)$. Tổng số các đường gấp khúc ấy là $C_n^m$. Gọi $B_k$ là lớp các đường gấp khúc cắt đường thẳng $x = 1/2$ tại điểm $(1/2, k)$ ($k = 0, 1, \dots, n - m$). Rõ ràng $B_k$ có $C_{n-k-1}^{m-1}$ đường gấp khúc. Từ đó suy ra:

$$C_n^m = \sum_{k=0}^{n-m} C_{n-k-1}^{m-1}.$$

**Bài toán 3.** Chứng minh rằng:

$$C_n^m C_k^0 + C_{n-1}^{m-1} C_{k+1}^1 + \dots + C_{n-m}^0 C_{k+m}^m = C_{n+k+1}^m.$$

*Giải:* Ta hãy xét tất cả các đường đi ngắn nhất từ điểm $O = (0, 0)$ đến điểm $M = (n - m + k + 1, m)$. Số các đường đó bằng $C_{n+k+1}^m$.

Gọi $B_i$ ($i = 0, 1, \dots, m$) là lớp những đường gấp khúc cắt đường thẳng $x = k + 1/2$ tại điểm $(k + 1/2, i)$. Ta nhận thấy rằng mỗi đường gấp khúc thuộc lớp $B_i$ gồm $3$ phần:

- Phần 1: Đường gấp khúc nối $(0, 0)$ với $(k, i)$,
- Phần 2: Đường nằm ngang nối $(k, i)$ với $(k + 1, i)$,
- Phần 3: Đường gấp khúc nối $(k + 1, i)$ với $(n - m + k + 1, m)$.

Từ đó ta thấy rằng tổng số các đường gấp khúc thuộc lớp $B_i$ là:

$$C_{k+i}^i \cdot C_{n-i}^{m-i}.$$

Từ đó suy ra hệ thức phải chứng minh.

**Bài toán 4.** Có $m + n$ người sắp hàng mua vé trong đó có $n$ người mang tiền loại $5$ hào, và $m$ người mang tiền loại $1$ đồng. Mỗi vé giá $5$ hào. Trước lúc bán, người bán vé không có tiền. Hỏi có bao nhiêu cách sắp xếp $m + n$ người mua vé để không có người nào phải chờ trả tiền thừa?

*Giải:* Giả sử các người mua vé đã được sắp hàng theo một cách nào đó. Ta đặt:

$$e_i = \begin{cases} 1 & \text{nếu người mua vé thứ } i \text{ có } 5 \text{ hào} \\ -1 & \text{nếu người mua vé thứ } i \text{ có } 1 \text{ đồng} \end{cases}$$

Khi ấy $S_k = e_1 + \dots + e_k$ là hiệu số giữa số lượng người có tiền $5$ hào và số lượng người có tiền $1$ đồng khi có $k$ người sắp hàng.

Trên mạng lưới kẻ ô vuông ta vẽ các điểm $A_k = (k, S_k)$ ($k = 1, 2, \dots, m + n$) và xét đường gấp khúc nối $O = (0, 0)$ với điểm $A_{m+n} = (m + n, n - m)$ đi qua các điểm $A_1, \dots, A_{m+n-1}$. Ta gọi đường gấp khúc như vậy là một *quỹ đạo*, tương ứng với cách sắp hàng của người mua vé. Tổng số các quỹ đạo bằng $C_{n+m}^n$.

a) Chú ý rằng các quỹ đạo tương ứng với cách sắp hàng của người mua vé để không ai phải chờ trả tiền thừa sẽ không cắt đường thẳng $y = -1$.

Thật vậy nếu đối với $k$ nào đấy $S_{k-1} = 0$, $S_k = -1$ thì điều đó có nghĩa là trong $k - 1$ người sắp hàng đầu tiên số lượng người có tiền $5$ hào và số lượng người có tiền $1$ đồng là như nhau, người thứ $k$ có $1$ đồng nên phải chờ trả tiền thừa.

b) Ta sẽ chứng minh rằng số quỹ đạo cắt đường thẳng $y = -1$ bằng $C_{m+n}^{n+1}$. Với mỗi quỹ đạo $Q$ cắt đường thẳng $y = -1$ hay có $1$ điểm chung với nó ta thiết lập tương ứng một quỹ đạo $Q'$ theo cách sau: đến giao điểm đầu tiên với đường thẳng $y = -1$ ta cho $Q' = Q$, phần còn lại của $Q'$ là ảnh đối xứng của $Q$ đối với đường thẳng $y = -1$. Toàn bộ quỹ đạo $Q'$ kết thúc ở điểm $A'_{m+n} = (m + n, m - n - 2)$ là ảnh của điểm $A_{m+n}$ đối với đường thẳng $y = -1$. Sự tương ứng đã thiết lập là một – một, do đó số quỹ đạo cắt đường thẳng $y = -1$ bằng số đường gấp khúc nối $O$ với $A'_{m+n}$. Nếu ở đường gấp khúc này có $y$ đoạn hướng xuống dưới và $x$ đoạn hướng lên trên thì:

$$\begin{cases} x + y = m + n \\ y - x = n + 2 - m \end{cases} \implies y = n + 1.$$

Vậy số quỹ đạo cắt đường thẳng $y = -1$ bằng $C_{m+n}^{n+1}$.

c) Từ kết quả ở b) suy ra rằng số quỹ đạo tương ứng với cách sắp hàng của người mua vé để không có người nào phải chờ trả tiền thừa bằng:

$$C_{m+n}^n - C_{m+n}^{n+1} = \frac{n + 1 - m}{n + 1} C_{m+n}^m.$$

Liên quan chặt chẽ đến bài toán 4 là bài toán về bỏ phiếu mà nhà toán học Béctơrăng (Bertrand) đã xét năm 1887.

**Bài toán 5 (Bài toán về bỏ phiếu).** Trong một lần bầu cử, ứng cử viên $A$ được $a$ phiếu bầu, ứng cử viên $B$ được $b$ phiếu bầu ($a > b$). Cử tri bỏ phiếu liên tiếp. Hỏi có bao nhiêu cách bỏ phiếu để ứng cử viên $A$ luôn luôn dẫn đầu về số phiếu bầu cho mình?

*Giải:* Ta đặt:

$$e_i = \begin{cases} +1 & \text{nếu phiếu thứ } i \text{ bầu cho } A \\ -1 & \text{nếu phiếu thứ } i \text{ bầu cho } B \end{cases}$$

Đặt $S_k = e_1 + \dots + e_k$. Ta xét quỹ đạo với các điểm $O; (1, S_1); \dots; (k, S_k); \dots; (a + b, S_{a+b})$. Ở đây $S_{a+b} = a - b$.

Rõ ràng mỗi cách bỏ phiếu tương ứng với một quỹ đạo xác định. Mỗi quỹ đạo gồm $a + b$ đoạn thẳng trong đó có $a$ đoạn hướng lên trên. Tổng số các quỹ đạo bằng $C_{a+b}^a$. Ứng cử viên $A$ luôn dẫn đầu nếu quỹ đạo tương ứng đi qua điểm $(1, 1)$ và không cắt trục hoành. Số quỹ đạo như vậy bằng:

$$\frac{n + 1 - m}{n + 1} C_{m+n}^m$$

trong đó $n = a - 1$, $m = b$. Do đó số cách bỏ phiếu phải tìm là:

$$\frac{a - 1 + 1 - b}{a - 1 + 1} C_{a+b-1}^{a-1} = \frac{a - b}{a + b} C_{a+b}^a.$$

**Bài toán 6.** Cùng câu hỏi như bài toán 4 nhưng với giả thiết là trước khi bán vé ở người bán vé có $c$ tiền loại $5$ hào.

Trong trường hợp này bài toán đưa về việc tính số quỹ đạo từ điểm $O$ đến điểm $M = (m + n, n - m)$ không cắt đường thẳng $y = -(c + 1)$. Rõ ràng số quỹ đạo cắt đường thẳng đó bằng số quỹ đạo từ điểm $(0, -2(c + 1))$ đến điểm $M = (n + m, n - m)$, tức là bằng:

$$C_{m+n}^{c+n+1} = C_{m+n}^{m-c-1}.$$

Số quỹ đạo cần tìm của bài toán là:

$$C_{m+n}^m - C_{m+n}^{m-c-1}.$$

## 2. Một số tính chất liên quan đến cách tính số quỹ đạo

Giả sử $x > 0$ và $y$ là các số nguyên. Ta gọi là *quỹ đạo* từ gốc tọa độ đến điểm $(x, y)$ đường gấp khúc nối các điểm $O, (1, S_1), \dots, (k, S_k), \dots, (x, S_x)$ trong đó:

$$S_i - S_{i-1} = e_i = \begin{cases} +1 \\ -1 \end{cases}, \qquad S_x = y.$$

Gọi $N(x, y)$ là số tất cả các quỹ đạo nối điểm $(0, 0)$ với điểm $(x, y)$. Ta có:

**Mệnh đề 1.**

$$N(x, y) = \begin{cases} C_x^{\frac{x+y}{2}} & \text{nếu } x \text{ và } y \text{ cùng chẵn hoặc cùng lẻ} \\ 0 & \text{trong trường hợp còn lại} \end{cases}$$

*Chứng minh:* Giả sử quỹ đạo gồm $p$ đoạn hướng lên trên và $q$ đoạn hướng xuống dưới. Khi ấy ta có $x = p + q$, $y = p - q$. Suy ra $p = \frac{x + y}{2}$, $q = \frac{x - y}{2}$.

Vì $p, q$ nguyên nên $x$ và $y$ phải cùng chẵn hoặc cùng lẻ. Do quỹ đạo hoàn toàn được xác định nếu chỉ ra được những đoạn nào hướng lên trên, vậy số quỹ đạo từ điểm $O$ đến điểm $(x, y)$ bằng $C_x^{(x+y)/2}$.

Dễ dàng chứng minh được:

**Mệnh đề 2.** Giả sử $A$ và $B$ là $2$ điểm có tọa độ nguyên nằm trong phần tư thứ nhất, $A'$ là điểm đối xứng của $A$ đối với trục hoành. Khi đó số quỹ đạo từ $A$ đến $B$ cắt hay tiếp xúc với trục hoành bằng số quỹ đạo từ $A'$ đến $B$.

**Mệnh đề 3.** Giả sử $x > 0, y > 0$. Khi đó số quỹ đạo từ $O$ đến $(x, y)$ không có đỉnh trên trục hoành (trừ điểm $O$) bằng $\frac{y}{x} N(x, y)$.

*Chứng minh:* Ta chú ý rằng tất cả các quỹ đạo nối $O$ với $B(x, y)$ và không cắt trục hoành phải đi qua điểm $A = (1, 1)$. Số quỹ đạo đi từ $A$ đến $B$ bằng $N(x - 1, y - 1)$. Số quỹ đạo đi từ $A$ đến $B$ và cắt trục hoành bằng số quỹ đạo đi từ $A'$ đến $B$, tức là bằng $N(x - 1, y + 1)$. Do đó số quỹ đạo cần tìm bằng:

$$N(x - 1, y - 1) - N(x - 1, y + 1) = \frac{y}{x} N(x, y).$$

## 3. Tính chất của quỹ đạo nối $O$ với $T = (2n, 0)$ trên trục hoành

Ta đặt:

$$B_{2n} = \frac{1}{n + 1} C_{2n}^n.$$

**Mệnh đề 4.** Trong $C_{2n}^n$ quỹ đạo nối điểm $O$ với điểm $T = (2n, 0)$ có:

a) đúng $B_{2n-2}$ quỹ đạo nằm trên trục hoành và không có điểm chung với trục hoành (trừ các điểm $O$ và $T$).

b) đúng $B_{2n}$ quỹ đạo không có đỉnh nằm dưới trục hoành.

*Chứng minh:*

a) Chú ý rằng tất cả các quỹ đạo nối $O$ với $T$ nằm trên trục hoành và không có các điểm chung khác với trục hoành nhất thiết phải đi qua điểm $T_1 = (2n - 1, 1)$. Theo mệnh đề 3 số quỹ đạo nối $O$ với $T_1$ và không cắt trục hoành bằng:

$$\frac{1}{2n - 1} N(2n - 1, 1) = \frac{1}{2n - 1} C_{2n-1}^n = \frac{1}{n} C_{2n-2}^{n-1} = B_{2n-2}.$$

b) Ta xét quỹ đạo nối $O$ với $T$ và không có đỉnh nằm dưới trục hoành. Trong hệ tọa độ mới $X_1 O_1 Y_1$ với $O_1 = (-1, -1)$ điểm $T$ có tọa độ $(2n + 1, 1)$, điểm $O$ có tọa độ $(1, 1)$. Số quỹ đạo nối $O$ với $T$ và không có đỉnh nằm dưới trục hoành bằng số quỹ đạo nối $O_1$ với $T$ và nằm trên trục $O_1 X_1$. Số này bằng:

$$\frac{1}{2n + 1} N(2n + 1, 1) = \frac{1}{2n + 1} C_{2n+1}^n = \frac{1}{n + 1} C_{2n}^n = B_{2n}.$$

**Mệnh đề 5.** Gọi $B_{2k, 2n}$ là số quỹ đạo nối $O$ với $T = (2n, 0)$ có $2k$ cạnh nằm trên trục hoành, $2n - 2k$ cạnh còn lại nằm dưới trục hoành ($k = 0, 1, \dots, n$). Khi ấy:

$$B_{2k, 2n} = B_{2n} \quad \text{không phụ thuộc vào } k.$$

Chứng minh bằng quy nạp theo $n$. Hơn nữa chứng minh được rằng:

$$B_{2k, 2n} = \sum_{i=1}^{n} B_{2i-2} B_{2n-2i}.$$

Đối với các quỹ đạo không có đỉnh nằm dưới trục hoành đã được xét trong mệnh đề 4 (điểm b), theo mệnh đề 5 ta có $B_{2n, 2n} = B_{2n}$. Do tính đối xứng ta có $B_{0, 2n} = B_{2n}$. Tổng số các quỹ đạo nối $O$ với $T$ bằng $(n + 1)B_{2n}$, từ đó suy ra ngay rằng $B_{2k, 2n} = B_{2n}$ ($k = 0, 1, \dots, n$).

Như vậy ta nhận được hệ thức:

$$B_{2n} = \sum_{i=1}^{n} B_{2i-2} B_{2n-2i}.$$
