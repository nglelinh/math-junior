---
layout: thtt_article
title: "Định lí Trung Hoa về số dư"
slug: "02-dinh-li-trung-hoa-ve-so-du"
section: "Số học"
author: "Trần Xuân Đáng"
issue: 209
month: 11
year: 1994
magazine_pages: "2, 8"
lang: vi
permalink: /thtt/209/02-dinh-li-trung-hoa-ve-so-du/
---

**Định lí Trung Hoa về số dư** được phát biểu như sau: Nếu $m_1, m_2, \dots, m_n$ là $n$ số nguyên dương nguyên tố cùng nhau từng đôi một và $a_1, a_2, \dots, a_n$ là $n$ số nguyên bất kì thì hệ phương trình đồng dư

$$x \equiv a_1 \pmod{m_1}, \quad x \equiv a_2 \pmod{m_2}, \quad \dots, \quad x \equiv a_n \pmod{m_n}$$

có nghiệm. Ngoài ra nếu $x = c$ là một nghiệm của nó thì $x = x_0$ là một nghiệm của hệ khi và chỉ khi tồn tại $t \in \mathbb{Z}$ sao cho $x_0 = c + (m_1 m_2 \dots m_n)t$.

### Chứng minh

Với mỗi $i \in \{1, 2, \dots, n\}$, đặt

$$n_i = \frac{m_1 m_2 \dots m_n}{m_i}.$$

Khi đó $n_i \in \mathbb{N}^*$ và $(m_i, n_i) = 1$ (kí hiệu $(m_i, n_i)$ là ƯSCLN của $m_i$ và $n_i$). Vì vậy tồn tại $b_i \in \mathbb{Z}$ sao cho

$$b_i n_i \equiv 1 \pmod{m_i}.$$

Đặt $M = \sum_{j=1}^n a_j b_j n_j$. Với $j \ne i$ thì $a_j b_j n_j \vdots m_i$. Vì vậy

$$M \equiv a_i b_i n_i \equiv a_i \cdot 1 \equiv a_i \pmod{m_i} \quad \text{với mọi } i = \overline{1, n}.$$

Vậy $x = M$ là một nghiệm của hệ.

Giả sử $x = c$ là một nghiệm của hệ. Nếu $x = x_0$ là một nghiệm của hệ thì $x_0 - c \vdots m_i$ với mọi $i = \overline{1, n}$. Đặt $m = [m_1, m_2, \dots, m_n]$ ($m$ là bội số chung nhỏ nhất của $m_1, m_2, \dots, m_n$). Vì $m_1, m_2, \dots, m_n$ nguyên tố cùng nhau từng đôi một nên $m = m_1 m_2 \dots m_n$.

Vì $x_0 - c \vdots m_i$ ($\forall i = \overline{1, n}$) nên $x_0 - c \vdots m$. Vậy tồn tại $t \in \mathbb{Z}$ sao cho $x_0 - c = mt$. Suy ra $x_0 = c + mt$. Ngược lại nếu $x_0 \in \mathbb{Z}$ thỏa mãn $x_0 = c + mt$ thì rõ ràng $x = x_0$ là một nghiệm của hệ.

---

Áp dụng định lí Trung Hoa về số dư ta có thể giải được các bài toán sau:

### Bài toán 1

Chứng minh rằng với mỗi số tự nhiên $n$, tồn tại $n$ số tự nhiên liên tiếp mà mỗi số trong $n$ số đó đều là hợp số.

**Giải.** Giả sử $p_1, p_2, \dots, p_n$ là $n$ số nguyên tố khác nhau từng đôi một. Xét hệ phương trình đồng dư $x \equiv -k \pmod{p_k^2}$ ($k = \overline{1, n}$). Theo định lí Trung Hoa về số dư, tồn tại $x_0 \in \mathbb{N}^*$ sao cho $x_0 \equiv -k \pmod{p_k^2}$ với mọi $k = \overline{1, n}$. Khi đó các số $x_0 + 1, x_0 + 2, \dots, x_0 + n$ đều là hợp số (với $1 \le k \le n$ thì $x_0 + k \vdots p_k^2$).

### Bài toán 2

Chứng minh rằng với mọi số tự nhiên $n$, tồn tại $n$ số tự nhiên liên tiếp sao cho bất kì số nào trong các số đó cũng đều không phải là lũy thừa (với số mũ nguyên) của một số nguyên tố. *(Đề thi toán quốc tế năm 1989)*

**Giải.**

*Cách 1:* Với mỗi số tự nhiên $n$, xét $n$ số nguyên tố khác nhau từng đôi một $p_1, p_2, \dots, p_n$. Theo định lí Trung Hoa về số dư tồn tại $a \in \mathbb{N}^*$ sao cho $a \equiv (p_k - k) \pmod{p_k^2}$ ($\forall k = \overline{1, n}$). Khi đó, dễ dàng thấy rằng các số $a + 1, a + 2, \dots, a + n$ đều không phải là lũy thừa (với số mũ nguyên) của một số nguyên tố.

*Cách 2:* Giả sử $n$ là một số tự nhiên bất kì và $p_1, p_2, \dots, p_n; q_1, q_2, \dots, q_n$ là các số nguyên tố khác nhau từng đôi một. Theo định lí Trung Hoa về số dư, hệ phương trình đồng dư

$$x \equiv -1 \pmod{p_1 q_1}, \quad x \equiv -2 \pmod{p_2 q_2}, \quad \dots, \quad x \equiv -n \pmod{p_n q_n}$$

có nghiệm (chú ý rằng các số $p_1 q_1, p_2 q_2, \dots, p_n q_n$ nguyên tố cùng nhau từng đôi một). Hiển nhiên rằng có thể chọn $x = c$ là một nghiệm của hệ này sao cho $c \in \mathbb{N}^*$. Khi đó các số $c + 1, c + 2, \dots, c + n$ là $n$ số tự nhiên liên tiếp và bất kì số nào trong các số đó cũng chia hết cho ít nhất $2$ số nguyên tố khác nhau ($c + 1 \vdots p_1 q_1$, $c + 2 \vdots p_2 q_2$, $\dots$, $c + n \vdots p_n q_n$). Vì vậy không có số nào trong các số đó là lũy thừa (với số mũ nguyên) của một số nguyên tố.

### Bài toán 3

Chứng minh rằng với mỗi số tự nhiên $n$, tồn tại một cấp số cộng gồm $n$ số hạng sao cho mọi số hạng của nó đều là lũy thừa của một số tự nhiên với số mũ nguyên lớn hơn $1$.

**Giải.** Giả sử $p_i$ là số nguyên tố thứ $i$ ($i = \overline{1, n}$) và đặt $p = p_1 p_2 \dots p_n$. Kí hiệu $q_i = \dfrac{p}{p_i}$. Khi đó $(p_i, q_i) = 1$ ($1 \le i \le n$). Với mỗi $i \in \{1, 2, \dots, n\}$, hệ phương trình đồng dư $x \equiv 0 \pmod{q_i}$, $x \equiv -1 \pmod{p_i}$ có nghiệm $x = a_i \in \mathbb{N}^*$. Xét cấp số cộng gồm $n$ số hạng với công sai $d = 1^{a_1} \cdot 2^{a_2} \cdots n^{a_n}$ và số hạng đầu cũng bằng $d$. Nếu $1 \le k \le n$ thì

$$kd = 1^{a_1} \cdot 2^{a_2} \cdots k^{a_k + 1} \cdots n^{a_n}.$$

Khi đó

$$kd = \left(1^{\frac{a_1}{p_k}} \cdot 2^{\frac{a_2}{p_k}} \cdots k^{\frac{a_k + 1}{p_k}} \cdots n^{\frac{a_n}{p_k}}\right)^{p_k}.$$

Số $1^{\frac{a_1}{p_k}} \cdot 2^{\frac{a_2}{p_k}} \cdots k^{\frac{a_k + 1}{p_k}} \cdots n^{\frac{a_n}{p_k}} \in \mathbb{N}^*$ vì $a_i \vdots p_k$ với $i \ne k$ và $a_k + 1 \vdots p_k$.

Vậy mọi số hạng của cấp số cộng trên đều là lũy thừa của một số tự nhiên với số mũ nguyên lớn hơn $1$.

### Bài toán 4

Chứng minh rằng có vô số tự nhiên $k$ sao cho các số $k \cdot 2^n + 1$ ($n \in \mathbb{N}^*$) đều là hợp số.

**Giải.** Với mỗi số tự nhiên $m$, đặt $F_m = 2^{2^m} + 1$ thì với $m = 0, 1, 2, 3, 4$ ta có $F_m$ là số nguyên tố, còn $F_5 = 2^{2^5} + 1 = 2^{32} + 1 = 641p$ với $p$ là số nguyên tố, $p > 2^{16} + 1 = F_4$. Do $(p, 2^{32} - 1) = 1$ nên theo định lí Trung Hoa về số dư có vô số số tự nhiên $k$ thỏa mãn

$$k \equiv 1 \pmod{(2^{32} - 1) \cdot 641} \qquad \text{và} \qquad k \equiv -1 \pmod{p}.$$

Ta sẽ chứng minh với $k > p$ thì $k \cdot 2^n + 1$ ($n = 1, 2, \dots$) đều là hợp số. Thật vậy, số $n$ viết được dưới dạng $n = 2^m(2t + 1)$ với $m, t \ge 0$.

- Nếu $m = 0, 1, 2, 3, 4$ thì vì $k \cdot 2^n + 1 \equiv 2^{2^m(2t + 1)} + 1 \pmod{2^{32} - 1}$, $2^{32} - 1 \vdots F_m$ và $2^{2^m(2t + 1)} + 1 \vdots F_m$ nên $k \cdot 2^n + 1 \vdots F_m$. Vì $k \cdot 2^n + 1 > p > F_4$ (do $k > p$) nên $k \cdot 2^n + 1$ là hợp số.
- Với $m = 5$ thì $k \cdot 2^n + 1 \equiv 2^n + 1 \pmod{641}$. Mặt khác $2^n + 1 \vdots F_5 \Rightarrow k \cdot 2^n + 1 \vdots 641$, mà $k \cdot 2^n + 1 > F_5 > 641 \Rightarrow k \cdot 2^n + 1$ là hợp số.
- Với $m \ge 6$ thì $n = 2^6 h$ với $h$ là một số tự nhiên. Từ đây ta có $k \cdot 2^n + 1 \equiv -2^{2^6 h} + 1 \pmod{p}$ hay $k \cdot 2^n + 1 \vdots p$ vì $2^{2^6 h} - 1 \vdots 2^{2^6} - 1 \vdots F_5 \vdots p$. Vậy $k \cdot 2^n + 1$ là hợp số ($k \cdot 2^n + 1 > k > p$).

Tóm lại có vô số tự nhiên $k$ để $k \cdot 2^n + 1$ là hợp số.

### Dạng tổng quát của định lí Trung Hoa về số dư

Cho $n$ số nguyên dương nguyên tố cùng nhau từng đôi một $m_1, m_2, \dots, m_n$ và các số nguyên $a_1, a_2, \dots, a_n, b_1, b_2, \dots, b_n$ sao cho $(a_1, m_1) = (a_2, m_2) = \dots = (a_n, m_n) = 1$. Khi đó hệ phương trình đồng dư

$$a_1 x \equiv b_1 \pmod{m_1}, \quad \dots, \quad a_n x \equiv b_n \pmod{m_n}$$

có nghiệm. Ngoài ra nếu $x = c$ là một nghiệm của hệ thì $x = x_0$ là một nghiệm của hệ khi và chỉ khi tồn tại $t \in \mathbb{Z}$ sao cho $x_0 = c + (m_1 m_2 \dots m_n)t$.

**Chứng minh.** Xét các phương trình đồng dư $a_i y \equiv 1 \pmod{m_i}$ ($1 \le i \le n$). Vì $(a_i, m_i) = 1$ thì hệ này có nghiệm $y_i$. Khi đó $(y_i, m_i) = 1$. Vì vậy phương trình đồng dư $a_i x \equiv b_i \pmod{m_i}$ tương đương với phương trình $y_i a_i x \equiv y_i b_i \pmod{m_i}$. Nhưng phương trình này lại tương đương với phương trình $x \equiv y_i b_i \pmod{m_i}$. Như vậy ta được hệ phương trình đồng dư $x \equiv y_1 b_1 \pmod{m_1}$, $\dots$, $x \equiv y_n b_n \pmod{m_n}$. Áp dụng định lí Trung Hoa về thặng dư ta có điều phải chứng minh.

### Bài tập dành cho bạn đọc

- **Bài 1.** Xét một cấp số cộng tăng có các số hạng là các số tự nhiên. Chứng minh rằng có thể chọn từ cấp số cộng này một số tùy ý các số hạng liên tiếp nhau sao cho tất cả đều là hợp số.
- **Bài 2.** Giả sử $f(x)$ là một đa thức với các hệ số nguyên và $m$ là một số tự nhiên. Biết rằng số dư của phép chia cho $m$ ($m \ge 2$) của các số $f(1), f(2), \dots$ bằng $0$ hoặc bằng $1$. Chứng minh rằng $m$ là lũy thừa của một số nguyên tố.

*Trần Xuân Đáng*
