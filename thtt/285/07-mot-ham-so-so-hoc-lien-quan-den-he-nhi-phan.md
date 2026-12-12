---
layout: thtt_article
title: "Một hàm số số học liên quan đến hệ nhị phân"
slug: "07-mot-ham-so-so-hoc-lien-quan-den-he-nhi-phan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Trọng Tuấn (GV THPT Hùng Vương, PlâyKu, Gia Lai)"
issue: 285
month: "03"
year: 2001
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/285/07-mot-ham-so-so-hoc-lien-quan-den-he-nhi-phan/
---

Giả sử có hai số tự nhiên $a, b$ viết trong hệ nhị phân là:
$$\begin{aligned}
a &= 10101 = 1\cdot 2^4 + 0\cdot 2^3 + 1\cdot 2^2 + 0\cdot 2 + 1, \\
b &= 1100 = 1\cdot 2^3 + 1\cdot 2^2 + 0\cdot 2 + 0.
\end{aligned}$$

Ta thực hiện phép lấy tổng digit (tổng các chữ số) của $a$ và $b$, kí hiệu $a \oplus b = c$ là cách lấy tổng digit của hai chữ số cùng hàng (hàng đơn vị, hàng chục, $\dots$) của $a$ và $b$ theo quy tắc:
$$1 \oplus 1 = 0 \oplus 0 = 0 \quad \text{và} \quad 1 \oplus 0 = 0 \oplus 1 = 1.$$
Chẳng hạn:
$$\begin{array}{r}
10101 \\
\oplus\quad 1100 \\
\hline
11001
\end{array}$$
ta được $a \oplus b = c = 11001$.

Phép lấy tổng digit có ứng dụng trong lí thuyết trò chơi. Ở đây ta xét số các chữ số khác nhau trong từng hàng của $a$ và $b$ viết trong hệ nhị phân, chẳng hạn $f(a, b) = f(10101, 1100) = 3$, đó chính là số các chữ số $1$ của $c = a \oplus b$.

## I. Định nghĩa

1. Gọi $\mathbb{N}$ là tập số nguyên không âm. Xét hàm số $f : \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ được xác định bởi:
   - (i) $f(0, 0) = 0$;
   - (ii)
   $$f(a, b) = \begin{cases} f([a/2], [b/2]) & \text{nếu } a + b \equiv 0 \pmod{2}, \\ 1 + f([a/2], [b/2]) & \text{nếu } a + b \equiv 1 \pmod{2}, \end{cases}$$
   trong đó kí hiệu $[x]$ là phần nguyên của số $x$.

   Dễ thấy rằng khi viết trong hệ nhị phân $a = \overline{a_n a_{n-1} \dots a_1 a_0} = \overline{a_n a_{n-1} \dots a_1}\cdot 2 + a_0$ thì $\left[\dfrac{a}{2}\right] = \overline{a_n a_{n-1} \dots a_1}$.

   Chẳng hạn:
   $$f(10101, 1100) = 1 + f(1010, 110) = 1 + f(101, 11) = 1 + f(10, 1) = 2 + f(1, 0) = 3 + f(0, 0) = 3.$$

2. Giả sử $A = \{a_1, a_2, \dots, a_n\}$ với $a_1, a_2, \dots, a_n$ là các số nguyên không âm không nhất thiết phân biệt nhau. Ta kí hiệu:
$$S(A) = \sum_{a_i, a_j \in A} f(a_i, a_j)$$
trong đó tổng gồm $C_n^2$ số hạng.

## II. Tính chất

Giả sử $a = \overline{a_n \dots a_1 a_0}$ và $b = \overline{b_n \dots b_1 b_0}$ viết trong hệ nhị phân. Từ định nghĩa dễ dàng suy ra:

1. $f(a, b) = f([a/2], [b/2]) \iff a_0 + b_0 \equiv 0 \pmod{2} \iff a_0 = b_0$ nghĩa là $a, b$ cùng chẵn hoặc cùng lẻ.
2. $f(a, b) = 1 + f([a/2], [b/2]) \iff a_0 + b_0 = 1$, nghĩa là $a, b$ khác tính chẵn lẻ.
3. - $f(a, b) = 0 \iff a = b$ nghĩa là $a_i = b_i$ ($i = 0, 1, 2, \dots, n$).
   - $S(A) = 0 \iff$ mọi phần tử của $A$ đều bằng nhau.
4. $f(a, b)$ là số các chữ số khác nhau trong mỗi hàng của $a$ và $b$, nghĩa là $f(a, b)$ là số các chữ số $1$ của $c = a \oplus b$. Điều này suy ra từ tính chất 1 và 2.
5. Giả sử $A = \{a_1, a_2, \dots, a_p\}$ và $A' = \{a'_1, a'_2, \dots, a'_p\}$ trong đó $a'_i = [a_i/2]$ ($i = 1, 2, \dots, p$).
   - Nếu $A$ gồm toàn số chẵn, hoặc toàn số lẻ thì theo tính chất 1 có:
   $$S(A) = \sum_{a_i, a_j \in A} f(a_i, a_j) = \sum_{a'_i, a'_j \in A'} f(a'_i, a'_j) = S(A').$$
   - Giả sử $A$ có $m$ số chẵn $a_1, a_2, \dots, a_m$ và $t$ số lẻ $a_{m+1}, a_{m+2}, \dots, a_{m+t}$ với $m + t = p$ thì theo tính chất 1 và 2, với kí hiệu $M = \{1, 2, \dots, m\}$, $T = \{m+1, m+2, \dots, m+t\}$ ta có:
   $$\begin{aligned}
   S(A) &= \sum_{a_i, a_j \in A} f(a_i, a_j) = \sum_{i, j \in M} f(a_i, a_j) + \sum_{i, j \in T} f(a_i, a_j) + \sum_{i \in M, j \in T} f(a_i, a_j) \\
   &= \sum_{i, j \in M} f(a'_i, a'_j) + \sum_{i, j \in T} f(a'_i, a'_j) + \left(\sum_{i \in M, j \in T} f(a'_i, a'_j) + mt\right) = S(A') + mt.
   \end{aligned}$$
   Vậy $S(A) = S(A') + mt$.

## III. Ứng dụng

Giả sử tập $A$ có $p$ ($p \ge 3$) phần tử $A = \{a_1, a_2, \dots, a_p\}$, mỗi phần tử $a_i$ ($i = 1, 2, \dots, p$) viết trong hệ nhị phân có độ dài chung lớn nhất là $n$, nghĩa là $0 \le a_i \le 2^n - 1$ ($i = 1, 2, \dots, p$).

Gọi $k = \max_{a_i, a_j \in A} (n - f(a_i, a_j))$ *(số chữ số giống nhau nhiều nhất)* và $h = \min_{a_i, a_j \in A} f(a_i, a_j)$ thì $k + h = n$.

**1) Mệnh đề 1.** *Với $p > 3$ và $p$ chẵn thì $\dfrac{h}{n} \le \dfrac{p}{2(p-1)}$ và $\dfrac{k}{n} \ge \dfrac{p-2}{2(p-1)}$.*

*Chứng minh.* Giả sử tập $A$ có $m$ số chẵn và $t$ số lẻ. Số $p$ chẵn và $p = m + t$ thì:
$$mt \le \left(\frac{m+t}{2}\right)^2 = \left(\frac{p}{2}\right)^2 = \frac{p^2}{4}.$$
Áp dụng tính chất 5 ta có:
$$S(A) = S(A') + mt \le \frac{p^2}{4} + S(A').$$
Tương tự nếu tập $A'$ có $m_1$ số chẵn và $t_1$ số lẻ thì $m_1t_1 \le \dfrac{p^2}{4}$ nên $S(A') \le \dfrac{p^2}{4} + S(A'')$. Tiếp tục làm như thế đến lần thứ $n$ thì được tập gồm toàn số $0$. Như thế:
$$S(A) \le n\cdot \frac{p^2}{4}. \qquad (1)$$
Mặt khác:
$$S(A) = \sum_{a_i, a_j \in A} f(a_i, a_j) \ge h\cdot C_p^2. \qquad (2)$$
Từ $(1)$ và $(2)$ có:
$$\frac{hp(p-1)}{2} \le n\frac{p^2}{4} \implies \frac{h}{n} \le \frac{p}{2(p-1)}.$$
Từ đó $k = n - h \ge n - \dfrac{np}{2(p-1)} \implies \dfrac{k}{n} \ge \dfrac{p-2}{2(p-1)}$.

**2) Mệnh đề 2.** *Với $p \ge 3$ và $p$ lẻ thì $\dfrac{h}{n} \le \dfrac{p+1}{2p}$ và $\dfrac{k}{n} \ge \dfrac{p-1}{2p}$.*

*Chứng minh.* Giả sử tập $A$ có $m$ số chẵn và $t$ số lẻ. Số $p$ lẻ và $p = m + t$ thì $4mt < (m+t)^2 \implies 4mt \le (m+t)^2 - 1$ hay $4mt \le p^2 - 1$.

Áp dụng tính chất 5 ta có $S(A) = S(A') + mt \le \dfrac{p^2 - 1}{4} + S(A')$.

Lập luận tương tự với tập $A'$ ta có $S(A') \le \dfrac{p^2 - 1}{4} + S(A'')$. Tiếp tục như thế đến lần thứ $n$ thì được tập gồm toàn số $0$. Như thế:
$$S(A) \le n\left(\frac{p^2 - 1}{4}\right). \qquad (3)$$
Từ $(2)$ và $(3)$ có:
$$\frac{hp(p-1)}{2} \le \frac{n(p^2 - 1)}{4} \implies \frac{h}{n} \le \frac{p+1}{2p}.$$
Từ đó $k = n - h \ge n - \dfrac{n(p+1)}{2p} \implies \dfrac{k}{n} \ge \dfrac{p-1}{2p}$.

## IV. Bài 3 thi Olympic toán quốc tế năm 1998 tại Đài Loan *(do Ấn Độ đề nghị)*

*Trong một cuộc thi có $n$ thí sinh và $p$ giám khảo, ở đó $p \ge 3$ và là một số lẻ. Mỗi giám khảo đánh giá từng thí sinh và cho kết luận, thí sinh đó đỗ hay trượt. Giả sử $k$ là số thỏa mãn điều kiện: Với hai giám khảo bất kì, số thí sinh mà họ cho kết luận giống nhau nhiều nhất là $k$. Chứng minh rằng $\dfrac{k}{n} \ge \dfrac{p-1}{2p}$.*

Nếu ta kí hiệu $1$ là *đỗ* và $0$ là *trượt* thì mỗi cách đánh giá của một giám khảo cho $n$ thí sinh biểu thị bởi một số nhị phân $x_i$ độ dài $n$. Gọi $A = \{x_1, x_2, \dots, x_p\}$ thì $0 \le x_i \le 2^n - 1$. Yêu cầu của bài toán chính là một kết quả của mệnh đề 2.

**Cách tiếp cận khác của bài toán trên:** Xét điểm của mỗi thí sinh nhận được từ $p$ giám khảo. Giả sử thí sinh thứ $i$ ($1 \le i \le n$) nhận được $x_i$ điểm $1$ (đỗ) và $y_i$ điểm $0$ (trượt) thì $x_i + y_i = p$. Số cặp giám khảo nhất trí đánh giá đối với thí sinh này là $C_{x_i}^2 + C_{y_i}^2$.

Ta có:
$$\begin{aligned}
2\left(C_{x_i}^2 + C_{y_i}^2\right) &= x_i(x_i - 1) + y_i(y_i - 1) = x_i^2 + y_i^2 - x_i - y_i \\
&\ge \frac{1}{2}(x_i + y_i)^2 - (x_i + y_i) \\
&\implies 4\left(C_{x_i}^2 + C_{y_i}^2\right) \ge (p - 1)^2 - 1.
\end{aligned}$$
Vì $p$ lẻ thì $4\left(C_{x_i}^2 + C_{y_i}^2\right) \ge (p - 1)^2$. $\qquad (4)$

Mặt khác có $C_p^2$ cặp giám khảo nên:
$$kC_p^2 \ge \sum_{i=1}^n \left(C_{x_i}^2 + C_{y_i}^2\right).$$
Từ đó và $(4)$ có:
$$4k\frac{p(p-1)}{2} \ge n(p-1)^2 \implies \frac{k}{n} \ge \frac{p-1}{2p} \quad (\text{đpcm}).$$

Cách giải này ngắn gọn hơn cách giải trước, tuy nhiên việc nghiên cứu một hàm số số học cùng với các tính chất của nó giúp ta có cách nhìn sâu sắc hơn bài toán này đồng thời sẽ có ích đối với nhiều bài toán khác.
