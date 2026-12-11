---
layout: thtt_article
title: "Khai thác bài toán như thế nào"
slug: "01-khai-thac-bai-toan-nhu-the-nao"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Hữu Bằng (Trường Bến Thủy, Vinh, Nghệ An)"
issue: 246
month: "12"
year: 1997
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/246/01-khai-thac-bai-toan-nhu-the-nao/
---

Khi học toán, làm toán, nhiều bạn thường khai thác từ một bài toán để có được những bài toán mới (không nhất thiết là mới đối với mọi người). Đó là một cách học toán thông minh sáng tạo. Tuy nhiên chúng ta cần suy nghĩ thêm về việc khai thác một bài toán như thế nào để tính sáng tạo được nâng cao. Trong bài này tôi xin trao đổi với các bạn về vấn đề đó thông qua một số bài toán, chúng ta bắt đầu từ bài toán quen thuộc sau:

**Bài toán 1:** Cho số nguyên dương $m$ nguyên tố cùng nhau với $10$. Chứng minh rằng tồn tại một số tự nhiên có dạng $\underbrace{11\dots 1}_{n}$ chia hết cho $m$, ($n \in \mathbb{N}^*$).

Nhiều bạn đã biết cách giải dựa theo nguyên tắc Đirichlê, tóm tắt như sau:

Trong $m + 1$ số: $1,\, 11,\, \dots,\, \underbrace{11\dots 1}_{m+1}$ tồn tại hai số khác nhau khi chia cho $m$ có cùng số dư, suy ra hiệu của hai số này chia hết cho $m$, mà hiệu đó có dạng:
$$\underbrace{11\dots 1}_{n} \cdot 10^k \quad (n, k \in \mathbb{N}^*).$$

Do $(10, m) = 1 \Rightarrow \underbrace{11\dots 1}_{n} \;\vdots\; m \Rightarrow \text{(đpcm)}$.

Rõ ràng ta có thể khái quát hóa bài toán 1 để có bài toán:

> Cho số nguyên dương $m$ nguyên tố cùng nhau với $10$. Chứng minh rằng tồn tại một số tự nhiên có dạng $\overline{a_n \dots a_1 a_0\, a_n \dots a_1 a_0 \dots a_n \dots a_1 a_0}$ chia hết cho $m$ ($a_n, \dots, a_1, a_0$ là các chữ số, $a_n \ne 0$).

Nhưng phương pháp giải bài toán này cũng tương tự như phương pháp giải bài toán 1. Do đó sự khai thác này là một sự mở rộng đơn giản.

Vậy ta có thể khai thác bài toán 1 theo hướng khác như thế nào? Có nhiều cách khai thác, chẳng hạn là ta nhận thấy bài toán 1 chỉ đơn thuần nói lên sự tồn tại của số tự nhiên $n \ne 0$ để
$$U_n = \underbrace{11\dots 1}_{n} \;\vdots\; m. \tag{1}$$

Vậy ta đặt vấn đề xét xem có thể chỉ rõ được một số $n$ cụ thể phụ thuộc $m$ và thỏa mãn (1) hay không? *(vấn đề 1)*.

Hoặc là để ý rằng $U_n \;\vdots\; m \Leftrightarrow U_n \equiv 0 \pmod{m}$, ta đặt vấn đề phải chăng với mỗi số tự nhiên $r < m$ đều tồn tại số tự nhiên $n$ để
$$U_n \equiv r \pmod{m} \quad \text{(vấn đề 2)}, \quad \text{v.v...}$$

Ta sẽ thấy rằng cách giải quyết hai vấn đề này không chỉ đơn giản dựa vào cách giải quyết bài toán 1. Ta nên xét với trường hợp đặc biệt khi $m = p$ là số nguyên tố lớn hơn $5$.

Đối với vấn đề 1, bằng cách thử trực tiếp ta có bảng 1, các số $n(p)$ sao cho $U_{n(p)} = \underbrace{11\dots 1}_{n(p)} \;\vdots\; p$ với $p = 7, 11, 13, 17$:

| $p$ | $n(p)$ |
| :---: | :--- |
| $7$ | $6, 12, 18, \dots$ |
| $11$ | $2, 4, 6, 8, 10, \dots$ |
| $13$ | $6, 12, 18, \dots$ |
| $17$ | $16, 32, 48, \dots$ |

Như vậy có $U_6 \;\vdots\; 7$, $U_{10} \;\vdots\; 11$, $U_{12} \;\vdots\; 13$, $U_{16} \;\vdots\; 17$, ta dự đoán rằng nếu $p$ là số nguyên tố, $p > 5$ thì:
$$U_{p-1} = \underbrace{11\dots 1}_{p-1} \;\vdots\; p \quad \text{hay} \quad \frac{10^{p-1} - 1}{9} \;\vdots\; p,$$
hay chỉ cần chứng minh $10^{p-1} - 1 \;\vdots\; p$ và như vậy ta đề xuất được bài toán mới (thay số $10$ bởi số nguyên dương $a$ bất kì nguyên tố cùng nhau với số nguyên tố $p$):

**Bài toán 2:** Nếu $p$ là số nguyên tố và $a \in \mathbb{N}$, $(a, p) = 1$ thì $a^{p-1} - 1 \;\vdots\; p$.

Đây chính là định lí nhỏ Fecma, các bạn có thể tự giải bài toán này hoặc xem cách giải trong một số sách, báo về số học và có thể mở rộng xét bài toán này cho trường hợp $p = m$ là hợp số, từ đó giải quyết vấn đề 1:

Đặt $m = 3^\alpha k$ với $k, \alpha \in \mathbb{N}$, $(k, 30) = 1$. Số nguyên dương $n$ sao cho $U_n \;\vdots\; m$ có thể chọn là $n = 3^\alpha \varphi(k)$, trong đó $\varphi(k)$ là số các số nguyên dương không quá $k$ và nguyên tố cùng nhau với $k$.

Đối với vấn đề 2, ta cũng có thể lập bảng các số dư của phép chia $U_n$ cho $p$ với $p = 7, 11, 13$ để dự đoán kết quả, tức là dùng phương pháp quy nạp, hoặc có thể suy diễn như sau:

Theo bài toán 1 và bài toán 2 thì ta có thể giả sử $q$ là số nguyên dương nhỏ nhất sao cho $U_q \;\vdots\; p$ ($p$ là số nguyên tố, $p > 5$) $\Rightarrow q \le p - 1$ *(bản in gốc ghi nhầm là $p \le p - 1$)*.

Giả sử $r_i$ ($i = \overline{1, q}$) là số dư của phép chia $U_i$ cho $p$, dễ thấy rằng chúng đôi một khác nhau và nếu $n \equiv i \pmod{q}$ thì $U_n \equiv U_i \pmod{p}$ *(bản in gốc ghi nhầm là $\pmod{q}$)*.

Suy ra mỗi số dư của phép chia $U_n$ cho $p$ chỉ nhận một trong $q$ giá trị thuộc tập hợp $\{r_1, r_2, \dots, r_q\} \subset \{0, 1, \dots, p - 1\} = A$. Suy ra trong tập hợp $A$ có $p - q \ge 1$ số $x$ thỏa mãn $U_n \not\equiv x \pmod{p}$ $\forall n \in \mathbb{N}$. Nói cách khác, không tồn tại $n \in \mathbb{N}$ để
$$U_n \equiv x \pmod{p}.$$

Dễ thấy $x \ne 0$ và $1$. Vậy ta có kết quả:

**Bài toán 3:** Nếu cho trước số nguyên tố $p > 5$ thì có ít nhất một số nguyên dương $x = r(p)$ không đổi, với $2 \le r(p) \le p - 1$ sao cho không tồn tại số nguyên dương $n$ nào thỏa mãn
$$\underbrace{11\dots 1}_{n} \equiv r(p) \pmod{p}.$$

Để xem có thể làm chặt thêm điều kiện của $x = r(p)$ hay không, ta xét bảng 2, các số $r(p)$ trong bài toán 3 với $p = 7, 11, 13, 17, 19$:

| $p$ | $r(p)$ |
| :---: | :--- |
| $7$ | $3$ |
| $11$ | $2, 3, 4, 5, 6, 7, 8, 9, 10$ |
| $13$ | $2, 3, 4, 5, 8, 10, 12$ |
| $17$ | $15$ |
| $19$ | $2$ |

Vậy phải chăng ta có:

**Bài toán 4:** Nếu cho trước số nguyên tố $p > 5$ thì có một số nguyên dương $r$ không đổi với $2 \le r \le p - 2$ sao cho không tồn tại số nguyên dương $n$ nào thỏa mãn
$$\underbrace{11\dots 1}_{n} \equiv r \pmod{p}.$$

Điều đáng lưu ý là ta không sử dụng được cách giải bài toán 3 cho bài toán 4 mặc dù chúng hơi giống nhau. Kết luận trong bài toán 4 yêu cầu ta chứng minh có $2 \le r \le p - 2$ để $\underbrace{11\dots 1}_{n} - r \not\vdots\; p$ $\forall n \in \mathbb{N}$.

Ta có:
$$\underbrace{11\dots 1}_{n} - r = \frac{10^n - (1 + 9r)}{9},$$
nên ta chỉ cần chứng minh $10^n - (9r + 1) \not\vdots\; p$ $\forall n \in \mathbb{N}$.

Nhưng $10^n \not\vdots\; p$ $\forall n \in \mathbb{N}$ nên nếu chứng minh được rằng có $r \in \mathbb{N}$, $2 \le r \le p - 2$ sao cho $9r + 1 \;\vdots\; p$ thì bài toán 4 được chứng minh.

Thật vậy, xét $p$ số $9k$ ($k = 0, 1, \dots, p - 1$), khi chia chúng cho $p$ ta được $p$ số dư khác nhau từng đôi một vì $(9, p) = 1$.

Suy ra có số tự nhiên $r \le p - 1$ sao cho $9r \equiv -1 \pmod{p}$ hay $9r + 1 \;\vdots\; p$, mà $p$ là số nguyên tố, $p > 5$ nên $r \ne 0$, $1$ và $p - 1$. Từ đó suy ra đpcm.

Dễ thấy rằng bài toán 4 tương đương với bài toán sau:

> Chứng minh rằng nếu cho trước số nguyên tố $p$ với $p > 5$ thì có một số tự nhiên $r$ không đổi với $2 \le r \le p - 2$ sao cho trong tập hợp các số hạng $\underbrace{11\dots 1}_{n} + r$ ($n = 1, 2, \dots$) không có số nào chia hết cho $p$.

*(Đây là bài T2/223 trên THVTT số 223, một bài toán rất có ít bạn giải được!).*

Các bạn có thể xét bài toán 4 cho trường hợp $p$ là hợp số để giải quyết phần nào vấn đề 2. Còn có nhiều vấn đề đặt ra từ những điều nêu trên, mong các bạn tìm tòi thêm và mời các bạn giải vài bài toán sau:

1. Cho $p$ là số nguyên tố, $p \ge 7$ và $r \equiv 80(p - 7)! \pmod{p}$. Chứng minh rằng $\underbrace{11\dots 1}_{n} - r \not\vdots\; p$ $\forall n \in \mathbb{N}$.
2. Chứng minh rằng nếu số nguyên tố $p > 5$ thỏa mãn $\underbrace{11\dots 1}_{d} \not\vdots\; p$ với mọi $d$ là ước khác $p - 1$ của $p - 1$ thì có duy nhất $r \in \{2, 3, \dots, p - 2\}$ sao cho $\underbrace{11\dots 1}_{n} - r \not\vdots\; p$ $\forall n \in \mathbb{N}$ (2).
3. Tìm tất cả các số nguyên $a$ sao cho $\underbrace{11\dots 1}_{n} - a \not\vdots\; 59$ $\forall n \in \mathbb{N}$.
