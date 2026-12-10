---
layout: thtt_article
title: "Định lý về các tổng bình phương"
slug: "06-dinh-ly-ve-cac-tong-binh-phuong"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Ngô Duy Ninh"
issue: 124
month: "3–4"
year: 1982
magazine_pages: "13–15"
lang: vi
permalink: /thtt/124/06-dinh-ly-ve-cac-tong-binh-phuong/
---

Hurwitz đã chứng minh được: *Tổng của $n$ số bình phương nhân với tổng của $n$ số bình phương thì bằng tổng của $n$ số bình phương theo nghĩa:*

$$\left(x_1^2 + x_2^2 + \dots + x_n^2\right)\left(y_1^2 + y_2^2 + \dots + y_n^2\right) = z_1^2 + z_2^2 + \dots + z_n^2, \tag{1}$$

*với $z_i = \displaystyle \sum_{j=1}^n \sum_{k=1}^n a_{ijk} x_j y_k$, trong đó $a_{ijk}$ không phụ thuộc $x_j, y_k$, khi và chỉ khi $n = 1, 2, 4, 8$.*

Ở bài này chúng ta thiết lập các hằng đẳng thức về các tổng bình phương cho $n = 2, 4, 8$ và nếu không giả thiết các hệ số $a_{ijk}$ đều nguyên thì sẽ có lời giải khi $n$ lẻ.

Xét một số tính chất của các $z_i$ với giả thiết các $a_{ijk}$ đều nguyên.

**Tính chất 1:** *Đối với một cặp chỉ số $(j, k)$ xác định chỉ tồn tại một chỉ số duy nhất $i$ để cho $|a_{ijk}| = 1$ và còn lại $a_{i'jk} = 0$ với mọi $i' \ne i$.*

*Chứng minh:* Đối với một cặp chỉ số $(j, k)$ xác định ta lấy $x_j = 1$ và $x_{j'} = 0$, $\forall j' \ne j$; $y_k = 1$ và $y_{k'} = 0$, $\forall k' \ne k$; $j, j', k, k' \in \{1, \dots, n\}$.

Khi đó $(1)$ trở thành:

$$1 = \sum_{i=1}^n a_{ijk}^2 \qquad (\text{do } z_i = a_{ijk}).$$

Vì $a_{ijk}$ đều nguyên nên từ đẳng thức trên suy ra chỉ tồn tại duy nhất một $i$ sao cho $|a_{ijk}| = 1$ và còn lại $a_{i'jk} = 0$, $\forall i' \ne i$.

Ta gọi $Z_i$ là tập hợp các số $x_j y_k$ có mặt trong tổng $z_i$.

Từ tính chất 1 suy ra:

**Tính chất 1':** $Z_i \cap Z_j = \varnothing$ ($i \ne j$), tức là hai tập hợp khác nhau bất kỳ đều không có phần tử chung.

**Tính chất 2:** *Trong tập $Z_i$ không thể chứa đồng thời hai số $x_j y_k$ và $x_j y_{k'}$, hoặc $x_k y_j$ và $x_{k'} y_j$ với $k \ne k'$.*

*Chứng minh:* Ta chỉ cần chứng minh $\{x_j y_k, x_j y_{k'}\}$ không nằm trong $Z_i$ là đủ.

Giả sử ngược lại có $\{x_j y_k, x_j y_{k'}\} \subset Z_i$ với $k \ne k'$. Không mất tính tổng quát có thể giả thiết $\{x_1 y_1, x_1 y_2\} \subset Z_1$.

Ta lấy $x_i = y_i = 0$, $\forall i = 3, 4, \dots, n$ thì $(1)$ trở thành:

$$\left(x_1^2 + x_2^2\right)\left(y_1^2 + y_2^2\right) = z_1^2 + z_2^2 + \dots + z_n^2. \tag{2}$$

Từ đây suy ra

$$Z_1 \cup Z_2 \cup \dots \cup Z_n = \{x_1 y_1, x_1 y_2, x_2 y_1, x_2 y_2\}.$$

Theo tính chất 1': $Z_i \cap Z_j = \varnothing$ ($i \ne j$) và $\{x_1 y_1, x_1 y_2\} \subset Z_1$, nên từ $(2)$ ta có các trường hợp:

1) $\{x_2 y_1, x_2 y_2\} \subset Z_i$ với một $i$ nào đó:
   - Nếu $i = 1$ thì:
     $$\left(x_1^2 + x_2^2\right)\left(y_1^2 + y_2^2\right) = (a_{111} x_1 y_1 + a_{112} x_1 y_2 + a_{121} x_2 y_1 + a_{122} x_2 y_2)^2.$$
     Lấy $x_1 = 1$, $x_2 = 0$, $y_1 = a_{111}$, $y_2 = a_{112}$ thì được:
     $$2 = (a_{111}^2 + a_{112}^2)^2 = 2^2 = 4. \qquad \text{Vô lý!}$$
   - Nếu $i \ne 1$ thì:
     $$\left(x_1^2 + x_2^2\right)\left(y_1^2 + y_2^2\right) = (a_{111} x_1 y_1 + a_{112} x_1 y_2)^2 + (a_{i21} x_2 y_1 + a_{i22} x_2 y_2)^2.$$
     Lấy $x_1 = 1$, $x_2 = 0$, $y_1 = a_{111}$, $y_2 = a_{112}$ thì:
     $$2 = (a_{111}^2 + a_{112}^2)^2 = 4. \qquad \text{Vô lý!}$$

2) $x_2 y_1 \in Z_i$, $x_2 y_2 \notin Z_i$ với một $i$ nào đó:
   - Nếu $i = 1$ thì ta có:
     $$\left(x_1^2 + x_2^2\right)\left(y_1^2 + y_2^2\right) = (a_{111} x_1 y_1 + a_{112} x_1 y_2 + a_{121} x_2 y_1)^2 + (a_{j22} x_2 y_2)^2.$$
     Cũng lấy $x_i, y_i$ như trên sẽ dẫn đến mâu thuẫn.
   - Nếu $x_2 y_1 \in Z_i$, $x_2 y_2 \in Z_j$, $i \ne 1 \ne j$ thì $(2)$ trở thành:
     $$\left(x_1^2 + x_2^2\right)\left(y_1^2 + y_2^2\right) = (a_{111} x_1 y_1 + a_{112} x_1 y_2)^2 + a_{i21}^2 x_2^2 y_1^2 + a_{j22}^2 x_2^2 y_2^2.$$
     Từ đẳng thức này cũng dẫn đến mâu thuẫn như trên.

Mọi trường hợp đều dẫn đến mâu thuẫn. Do đó phải có $\{x_1 y_2, x_1 y_1\}$ không thuộc $Z_1$ (đpcm).

**Tính chất 3:** *Mỗi tập $Z_i$ chứa đúng $n$ phần tử ($i = 1, 2, \dots, n$).*

*Chứng minh:* Dễ thấy tập $Z = Z_1 \cup Z_2 \cup \dots \cup Z_n$ chứa đúng $n^2$ phần tử, và theo tính chất 2 suy ra $Z_i$ ($i = 1, \dots, n$) có không quá $n$ phần tử. Từ hai điều này dẫn đến $Z_i$ chứa đúng $n$ phần tử $\forall i = 1, 2, \dots, n$.

**Tính chất 4:** *Ta luôn luôn có thể giả thiết $x_1 y_i \in Z_i$ ($i = 1, \dots, n$) và $x_i y_i \in Z_1$, $\forall i = 1, \dots, n$; hơn nữa*

$$z_1 = \sum_{i=1}^n x_i y_i.$$

*Chứng minh:* Dễ thấy luôn giả thiết được $x_1 y_i \in Z_i$, $i = 1, \dots, n$.

Ta có $x_1 y_1 \in Z_1$, nếu $x_2 y_2 \notin Z_1$ thì $x_2 y_i \in Z_1$ với $i \ne 2$ (do đó $i \ne 1$). Bằng phép biến đổi $y_i$ bởi $y_2$ và $y_2$ bởi $y_i$ thì ở vế trái của $(1)$ không thay đổi. Do đó ta sẽ được $x_2 y_2 \in Z_1$. Bằng phép biến đổi như vậy ta có $x_i y_i \in Z_1$, $i = 1, 2, \dots, n$ (chú ý mỗi lần biến đổi như vậy thì các số hạng $x_l y_l$ có mặt trong $Z_1$ rồi sẽ không ảnh hưởng gì cả), và vì $x^2 = (-x)^2$ nên suy ra có thể giả thiết $z_1 = \displaystyle \sum_{i=1}^n x_i y_i$.

**Tính chất 5:** *Nếu $x_j y_k \in Z_i$ thì $x_k y_j \in Z_i$. Do đó suy ra $x_i y_1 \in Z_i$; $i = 1, \dots, n$.*

*Chứng minh:* Giả sử ngược lại $x_j y_k \in Z_i$ mà $x_k y_j$ không thuộc $Z_i$.

Ta lấy $x_l = y_l = 0$, $\forall l \ne j$ và $l \ne k$, $l = 1, \dots, n$. Thì sẽ có:

$$\left(x_j^2 + x_k^2\right)\left(y_j^2 + y_k^2\right) = (x_j y_j + x_k y_k)^2 + x_j^2 y_k^2 + x_k^2 y_j^2 \Leftrightarrow 2 x_j x_k y_j y_k = 0.$$

Đẳng thức này không xảy ra với mọi $x_l, y_l$. Vậy phải có $x_k y_j \in Z_i$.

Và vì $x_1 y_i \in Z_i$ nên suy ra $x_i y_1 \in Z_i$, $i = 1, 2, \dots, n$.

**Tính chất 6:** *Nếu $x_j y_k \in Z_i$ thì $x_i y_k \in Z_j$.*

*Chứng minh:* Nếu có $i$ hoặc $j$ bằng $1$ thì tính chất đúng. Ta chứng minh khi $i \ne 1 \ne j$. Giả sử ngược lại là $x_j y_k \in Z_i$ nhưng $x_i y_k$ không thuộc $Z_j$ ($i \ne j$) và $x_i y_k \in Z_{k'}$ ($k' \ne j$).

Lấy $x_p = 0$ với $p \ne i, p \ne j$, $p = 1, \dots, n$; $y_q = 0$ với $q \ne k, q \ne 1$, $q = 1, \dots, n$.

Khi đó các số có dạng $x_p y_q$ khác không là $x_i y_k, x_i y_1, x_j y_k, x_j y_1$. Mà $x_j y_k \in Z_i$, $x_i y_1 \in Z_i$ (tính chất 4–5), $x_j y_1 \in Z_j$, $x_i y_k \in Z_{k'}$ với $i \ne k' \ne j$. Do đó $(1)$ suy ra hằng đẳng thức:

$$\left(x_i^2 + x_j^2\right)\left(y_1^2 + y_k^2\right) = (x_j y_k \pm x_i y_1)^2 + (x_j y_1)^2 + (x_i y_k)^2.$$

Dễ thấy với mọi $x_l, y_l$ không thể có hằng đẳng thức trên, mâu thuẫn này chứng minh tính chất 6.

Từ tính chất 5 suy ra $Z_i$ ($i > 1$) phải chứa các cặp phần tử $x_j y_k$ và $x_k y_j$ ($j \ne k$), do đó số phần tử của $Z_i$ phải chẵn, kết hợp với tính chất 3 suy ra:

**Định lý:** *Ta không có đẳng thức $(1)$ khi $n$ lẻ (với $n > 1$).*

Tuy nhiên cũng có một chứng minh khác cho định lý như sau:

Lấy $x_i = y_i = 1$, $i = 1, 2, \dots, n$. Khi đó $z_1 = n$,

$$\left(\sum_{i=1}^n x_i^2\right)\left(\sum_{i=1}^n y_i^2\right) = n^2.$$

Nên $(1) \Leftrightarrow n^2 = n^2 + z_2^2 + \dots + z_n^2 \Leftrightarrow z_2 = \dots = z_n = 0$.

Vì các $z_i$ ($i > 1$) là tổng của các số $1$ và $-1$ nên suy ra số các số $1$ bằng số các số $-1$. Vậy $n$ phải chẵn (đpcm).

Ta hãy viết các số $z_i$ với các tổng của nó được xếp theo thứ tự tăng dần của chỉ số $x$ và đặt các $z_i$ thành một cột theo thứ tự tăng dần của chỉ số từ $1$ đến $n$, thì sẽ được một bảng vuông. Từ các tính chất 1'–6 ta suy ra một số tính chất của bảng:

$$\begin{matrix}
x_1 y_1 & x_2 y_2 & \dots & x_n y_n \\
x_1 y_2 & x_2 y_{f_2(2)} & \dots & x_n y_{f_2(n)} \\
\vdots & \vdots & \ddots & \vdots \\
x_1 y_n & x_2 y_{f_n(2)} & \dots & x_n y_{f_n(n)}
\end{matrix} \tag{*}$$

a) Các chỉ số $f_i(1), f_i(2), \dots, f_i(n)$ là một hoán vị của dãy $1, 2, \dots, n$ với mọi $i = 1, 2, \dots, n$.

b) $f_1(i), f_2(i), \dots, f_n(i)$ ($i = 1, \dots, n$) là hoán vị của dãy $1, 2, \dots, n$.

c) Nếu trong một hàng có $x_j y_k$ thì nhất thiết hàng đó cũng có $x_k y_j$.

d) $f_i(j) = f_j(i)$, tức là chỉ số của $y$ đối xứng qua đường chéo chính của bảng.

Bạn sẽ dễ dàng chứng minh được khi $n = 6$ ta không thể lập được bảng với tính chất đã nêu ở trên, do đó tương ứng $(1)$ cũng không xảy ra khi $n = 6$.

Bài toán lúc này qui về tìm các $f_i(j)$ của bảng đồng thời việc phân bố dấu cộng, dấu trừ vào các số của bảng $(*)$ sao cho tích của hai số bất kỳ trong cùng một hàng sẽ triệt tiêu với tích của hai số trong cùng một hàng khác, và dấu của các số thuộc hàng đầu và cột đầu của bảng $(*)$ là dương.

Khi $n = 2$ dễ thấy bảng lập được có dạng duy nhất:

$$\begin{aligned}
&+ x_1 y_1 + x_2 y_2 \\
&+ x_1 y_2 - x_2 y_1
\end{aligned}$$

Vì vậy tương ứng với bảng sẽ có hằng đẳng thức dạng $(1)$ khi $n = 2$:

$$\left(x_1^2 + x_2^2\right)\left(y_1^2 + y_2^2\right) = (x_1 y_1 + x_2 y_2)^2 + (x_1 y_2 - x_2 y_1)^2. \tag{3}$$

Ta xây dựng một bảng $(*)$ (không kể đến dấu) thỏa mãn a)–d) bằng qui nạp theo $k$ với $n = 2^k$.

Đã lập được bảng như vậy khi $k = 1$ ($n = 2$).

Giả sử đã xây dựng được một bảng $(*)$ khi $n = 2^k$ gọi là bảng $(2^k)$, lúc này ta đặt về bên phải của bảng $(2^k)$ một bảng $(2^k)'$, giống y hệt như bảng $(2^k)$ nhưng $x_i y_l$ lúc này là $x_{i+2^k} y_{l+2^k}$; đặt về phía dưới bảng $(2^k)$ một bảng $(2^k)''$ giống như bảng $(2^k)$ nhưng $x_i y_l$ bây giờ là $x_i y_{l+2^k}$; đặt kề với bảng $(2^k)''$ là bảng $(2^k)'''$ về bên phải giống như bảng $(2^k)$ nhưng các số $x_i y_l$ thay bởi $x_{i+2^k} y_l$.

Bốn bảng $(2^k)$, $(2^k)'$, $(2^k)''$, $(2^k)'''$ lập thành một bảng mới $(2^{k+1})$ có các tính chất a)–d), vì bảng $(2^k)$ có tính chất đó.

Từ hằng đẳng thức $(3)$ ta suy ra một số tính chất về phân bố dấu của bảng $(*)$:

e) $a_{ijk} = -a_{ikj}$, tức là các số $x_j y_k$ và $x_k y_j$ có dấu đối nhau.

f) $a_{ii1} = -1$ với $i > 1$, tức là các số $x_i y_1$ với $i > 1$ có dấu trừ.

g) $a_{ijk} = -a_{jik}$ với $i, j > 1$ ($i \ne j$), tức là $4$ số là $4$ đỉnh của một hình vuông có hai đỉnh nằm trên đường chéo chính (và khác với $x_1 y_1$) thì hai số còn lại sẽ có dấu đối nhau.

Từ cách lập bảng $(*)$ bằng qui nạp và sự phân bố dấu đã nêu ta sẽ lập được bảng thỏa mãn đề bài khi $n = 4$ và $n = 8$. Tương ứng với bảng lập được sẽ có hai hằng đẳng thức dạng $(1)$ khi $n = 4$ và $n = 8$:

- Với $n = 4$:

$$\begin{aligned}
z_1 &= + x_1 y_1 + x_2 y_2 + x_3 y_3 + x_4 y_4, \\
z_2 &= + x_1 y_2 - x_2 y_1 + x_3 y_4 - x_4 y_3, \\
z_3 &= + x_1 y_3 - x_2 y_4 - x_3 y_1 + x_4 y_2, \\
z_4 &= + x_1 y_4 + x_2 y_3 - x_3 y_2 - x_4 y_1.
\end{aligned}$$

- Với $n = 8$:

$$\begin{aligned}
z_1 &= + x_1 y_1 + x_2 y_2 + x_3 y_3 + x_4 y_4 + x_5 y_5 + x_6 y_6 + x_7 y_7 + x_8 y_8, \\
z_2 &= + x_1 y_2 - x_2 y_1 + x_3 y_4 - x_4 y_3 - x_5 y_6 + x_6 y_5 - x_7 y_8 + x_8 y_7, \\
z_3 &= + x_1 y_3 - x_2 y_4 - x_3 y_1 + x_4 y_2 - x_5 y_7 + x_6 y_8 + x_7 y_5 - x_8 y_6, \\
z_4 &= + x_1 y_4 + x_2 y_3 - x_3 y_2 - x_4 y_1 - x_5 y_8 - x_6 y_7 + x_7 y_6 + x_8 y_5, \\
z_5 &= + x_1 y_5 + x_2 y_6 + x_3 y_7 + x_4 y_8 - x_5 y_1 - x_6 y_2 - x_7 y_3 - x_8 y_4, \\
z_6 &= + x_1 y_6 - x_2 y_5 - x_3 y_8 + x_4 y_7 + x_5 y_2 - x_6 y_1 - x_7 y_4 + x_8 y_3, \\
z_7 &= + x_1 y_7 + x_2 y_8 - x_3 y_5 - x_4 y_6 + x_5 y_3 + x_6 y_4 - x_7 y_1 - x_8 y_2, \\
z_8 &= + x_1 y_8 - x_2 y_7 + x_3 y_6 - x_4 y_5 + x_5 y_4 - x_6 y_3 + x_7 y_2 - x_8 y_1.
\end{aligned}$$

*NGÔ DUY NINH (Quy Nhơn)*
