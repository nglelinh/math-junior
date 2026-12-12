---
layout: thtt_article
title: "Hàm Euler và ứng dụng"
slug: "09-ham-euler-va-ung-dung"
section: "Phương pháp giải toán"
author: "Nguyễn Cửu Huy (Trường THPT Thái Phiên, Đà Nẵng)"
issue: 528
month: 6
year: 2021
magazine_pages: "34–42"
pages: "34–42"
lang: vi
permalink: /thtt/528/09-ham-euler-va-ung-dung/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/528/photos/sec-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Một bài toán trong Kì thi học sinh giỏi Quốc gia trung học phổ thông môn Toán năm học 2020–2021 (Bài 4) đã đề cập đến hàm Euler, một trong những hàm số học quan trọng nhất và có nhiều ứng dụng trong số học. Nhân bài toán nêu trên, chúng tôi xin giới thiệu với bạn đọc làm quen một số tính chất của hàm Euler cùng các thí dụ minh họa.

## 1. ĐỊNH NGHĨA VÀ CÁC TÍNH CHẤT CỦA HÀM EULER

**Định nghĩa 1.1.** Hàm số học tức là hàm xác định trên tập hợp các số nguyên dương.

**Định nghĩa 1.2.** Một hàm số học $f$ được gọi là *nhân tính* nếu với mọi $m, n$ nguyên tố cùng nhau, ta có đẳng thức $f(mn) = f(m)f(n)$.

Trong trường hợp đẳng thức trên đúng với mọi $m, n$ (không nhất thiết nguyên tố cùng nhau), hàm $f$ được gọi là *nhân tính mạnh*.

Các thí dụ đơn giản nhất về hàm nhân tính (mạnh) là $f(n) = n$ và $f(n) = 1$.

Dễ dàng chứng minh tính chất sau đây: nếu $f$ là một hàm nhân tính, $n$ là số nguyên dương có khai triển thành thừa số nguyên tố dạng $n = p_1^{\alpha_1} p_2^{\alpha_2} \cdots p_k^{\alpha_k}$, thì $f(n)$ được tính theo công thức $f(n) = f(p_1^{\alpha_1})f(p_2^{\alpha_2})\cdots f(p_k^{\alpha_k})$.

**Định nghĩa 1.3.** *Hàm Euler* (còn gọi là Phi-hàm Euler) là hàm số học có giá trị tại $n$ bằng số các số không vượt quá $n$ và nguyên tố cùng nhau với $n$, được kí hiệu là $\varphi(n)$.

*Euler* là nhà toán học đầu tiên nghiên cứu về các tính chất của hàm số này vào năm 1760. Kí hiệu $\varphi(n)$ được đề xuất bởi *Gauss* vào năm 1801 do đó đôi khi hàm số này cũng được gọi là hàm số Gauss.

Từ định nghĩa ta có ngay:

$$\varphi(1) = 1,\; \varphi(2) = 1,\; \varphi(3) = 2,\; \varphi(4) = 2,\; \varphi(5) = 4,\; \varphi(6) = 2,\; \varphi(7) = 6,\; \varphi(8) = 4.$$

Nếu $n$ là số nguyên tố thì mọi số nguyên dương nhỏ hơn $n$ đều nguyên tố cùng nhau với $n$ do đó

$$\varphi(n) = n - 1 \quad (1).$$

Nếu số nguyên dương $n$ là hợp số, nghĩa là nó có ước số $d$ thỏa mãn $1 < d < n$, khi đó trong các số $1, 2, \dots, n$ có ít nhất hai số là $n$ và $d$ không nguyên tố cùng nhau với $n$ do đó $\varphi(n) \le n - 2$. Với $n = 1$ ta có $\varphi(n) = n > n - 1$. Vậy $(1)$ đúng khi và chỉ khi $n$ là số nguyên tố.

Từ đây suy ra tính chất: số nguyên dương $n > 1$ là số nguyên tố khi và chỉ khi với mọi số tự nhiên $a < n$ *(với $a \ge 1$)* thì $a^{n-1} \equiv 1 \pmod{n}$.

**Định lí 1.4.** Nếu $p$ là số nguyên tố và $k$ là số nguyên dương thì $\varphi(p^k) = p^{k-1}(p-1)$.

**Định lí 1.5.** Nếu $m$ và $n$ là các số nguyên dương nguyên tố cùng nhau thì $\varphi(mn) = \varphi(m)\varphi(n)$.

**Hệ quả 1.6.** Nếu $m_1, m_2, \dots, m_k$ là các số nguyên dương đôi một nguyên tố cùng nhau thì

$$\varphi(m_1m_2\cdots m_k) = \varphi(m_1)\varphi(m_2)\cdots\varphi(m_k).$$

**Định lí 1.7.** Với số nguyên dương $n > 1$ có phân tích thành thừa số nguyên tố là $n = q_1^{\alpha_1}q_2^{\alpha_2}\cdots q_k^{\alpha_k}$ thì

$$\varphi(n) = n\left(1 - \frac{1}{q_1}\right)\left(1 - \frac{1}{q_2}\right)\cdots\left(1 - \frac{1}{q_k}\right).$$

**Hệ quả 1.8.** Với bất kì các cặp số nguyên dương $n_1, n_2$ và $d = \text{ƯCLN}(n_1, n_2)$ ta có:

$$\varphi(n_1n_2) = \varphi(n_1)\varphi(n_2)\frac{d}{\varphi(d)}.$$

**Định lí 1.9.** Nếu $n$ là hợp số nguyên dương thì $\varphi(n) \le n - \sqrt{n}$.

**Định lí 1.10.** Với mọi số nguyên dương $s$ thì luôn tồn tại số nguyên dương $m$ mà phương trình $\varphi(n) = m$ có nhiều hơn $s$ nghiệm nguyên dương $n$ phân biệt.

Bây giờ với số nguyên dương cho trước $n$ ta sẽ tính số các số nguyên dương $\le n$ mà ước số chung lớn nhất của chúng với $n$ là bằng $d$ với $d \mid n$.

Ước số chung lớn nhất của $m \le n$ và $n$ là $d$ khi và chỉ khi $m = kd$ với $k$ là số nguyên dương $\le n/d$. Hệ quả là các số nguyên dương $m \le n$ thỏa mãn điều kiện $\text{ƯCLN}(m, n) = d$ là bằng với số các số nguyên dương $\le n/d$ mà nguyên tố cùng nhau với $n/d$, tức là bằng với $\varphi(n/d)$.

Vì vậy, ta thấy trong dãy $1, 2, \dots, n$ thì với mọi ước số nguyên dương $d$ của số nguyên dương $n$ luôn có đúng $\varphi(n/d)$ số nguyên dương $m$ mà $\text{ƯCLN}(m, n) = d$.

Giả sử $d_1, d_2, \dots, d_s$ là tất cả các ước số nguyên dương của số nguyên dương $n$. Các số $1, 2, \dots, n$ có thể chia thành $s$ lớp theo nguyên tắc số $m$ thuộc lớp $i$ khi và chỉ khi $\text{ƯCLN}(n, m) = d_i$. Số các phần tử của lớp $i$ là $\varphi\left(\frac{n}{d_i}\right)$.

Hơn nữa vì số các số trong dãy $1, 2, \dots, n$ là bằng $n$ nên $\varphi\left(\frac{n}{d_1}\right) + \varphi\left(\frac{n}{d_2}\right) + \dots + \varphi\left(\frac{n}{d_s}\right) = n$. Nhưng nếu $d_i$ nhận mọi giá trị là ước số của $n$ thì $\frac{n}{d_i}$ cũng nhận mọi giá trị là ước số của $n$. Vì vậy $\varphi(d_1) + \varphi(d_2) + \dots + \varphi(d_s) = n$, nghĩa là

$$\sum_{d \mid n} \varphi(d) = n.$$

**Định lí 1.12.** Tổng các giá trị của hàm Euler ứng với mọi ước số của $n$ là bằng $n$.

**Định lí 1.13 (Định lí Euler).** Với mọi số nguyên $a$ nguyên tố cùng nhau với số nguyên dương $m$ thì $a^{\varphi(m)} \equiv 1 \pmod{m}$.

**Định lí 1.14 (Định lí Redei).** Với mọi số nguyên dương $m > 1$ và $a$ là số nguyên ta có

$$m \mid \left(a^m - a^{m - \varphi(m)}\right).$$

*Nhận xét.* Các tính chất của hàm Euler được sử dụng để tính đồng dư của những lũy thừa rất lớn. Chẳng hạn ta cần tính $a^n$ modulo $k$, trong đó $n$ là một số nguyên dương lớn. Giả sử ta có $k = p_1^{\alpha_1} p_2^{\alpha_2} \cdots p_s^{\alpha_s}$. Khi đó $a^{\varphi(p_i^{\alpha_i})} \equiv 1 \pmod{p_i^{\alpha_i}}$. Từ đây suy ra nếu $N$ là bội chung nhỏ nhất của các số $\varphi(p_i^{\alpha_i})$ thì $a^{N+1} \equiv a \pmod{k}$ *(hoặc $a^N \equiv 1 \pmod{k}$ khi $\text{ƯCLN}(a, k) = 1$)*. Do đó, viết $n = Nq + r$ với $r < N$, ta được $a^n \equiv a^r \pmod{k}$.

---

## 2. CÁC THÍ DỤ

**Thí dụ 2.1.** Cho $n$ là một số nguyên dương.
i) Tìm tổng của tất cả các số nguyên dương nhỏ hơn $n$ và nguyên tố cùng nhau với $n$.
ii) Tìm tổng của tất cả các số nguyên dương nhỏ hơn $2n$ và nguyên tố cùng nhau với $n$.

*Lời giải.* Ta đặt $S_1 = \sum_{d < n} d$, $S_2 = \sum_{d < 2n} d$ và $\text{ƯCLN}(d, n) = 1$.

Giả sử $d_1 < d_2 < \dots < d_{\varphi(n)}$ là các số nhỏ hơn $n$ và nguyên tố cùng nhau với $n$. Để ý rằng $\text{ƯCLN}(d, n) = 1$ khi và chỉ khi $\text{ƯCLN}(n - d, n) = 1$. Ta kết luận $d_1 + d_{\varphi(n)} = n$, $d_2 + d_{\varphi(n)-1} = n, \dots, d_{\varphi(n)} + d_1 = n$, suy ra $S_1 = \frac{n\varphi(n)}{2}$.

Mặt khác:

$$\sum_{n < d < 2n} d = \sum_{d < n} (n + d) = n\varphi(n) + \sum_{d < n} d = n\varphi(n) + \frac{n\varphi(n)}{2} = \frac{3n\varphi(n)}{2}.$$

Do đó $S_2 = \frac{n\varphi(n)}{2} + \frac{3n\varphi(n)}{2} = 2n\varphi(n)$.

---

**Thí dụ 2.2.** Tìm tất cả các cặp số nguyên dương $(m, n)$ sao cho $\varphi(\varphi(n^m)) = n$.

*Lời giải.* Ta sẽ chứng tỏ rằng chỉ có các cặp $(m, 1)$ với mọi số nguyên dương $m$, $(3, 2)$ và $(2, 4)$ thỏa mãn bài toán. Trước hết để ý rằng:
1. Hàm $\varphi(x)$ là lẻ khi và chỉ khi $x = 1$ hoặc $x = 2$, do đó $\varphi(\varphi(n^m)) = n$ với $n$ lẻ khi và chỉ khi $n = 1$ và với mọi số nguyên dương $m$.
2. Vì $\varphi(n) < n$ khi $n > 1$, nên nếu $m = 1$ thì $n = 1$. Vì vậy ta có thể giả sử $n = 2^k j$ với $k \ge 1$, $j \ge 1$ là lẻ và $m \ge 2$.

Ta xét trường hợp khi $j \ne 1$. Thế thì theo 1), $\varphi(j^m) = 2^s h$, với $s \ge 1$, $h \ge 1$ là lẻ và

$$\varphi(\varphi(n^m)) = \varphi(\varphi(2^{km}j^m)) = \varphi(2^{km-1} \cdot 2^s h) = 2^{km+s-2}\varphi(h) = n = 2^k j.$$

Khi đó $km + s - 2 \le k$, tức là $k(m-1) \le 2 - s \le 1$ suy ra $k = 1$, $m = 2$ và $s = 1$. Do đó $\varphi(h) = j$ và theo 1) ta có $h = j = 1$, điều này mâu thuẫn.

Cuối cùng giả sử $j = 1$. Khi đó $n = 2^k$ và $\varphi(\varphi(2^{km})) = 2^{km-2} = 2^k$, điều này kéo theo $k(m-1) = 2$, nghĩa là $(m, n) = (3, 2)$ hoặc $(m, n) = (2, 4)$.

---

**Thí dụ 2.3.** Tìm tất cả các cặp số nguyên dương $(m, n)$ thỏa mãn $2^n + (n - \varphi(n) - 1)! = n^m + 1$.

*Lời giải.*
- Nếu $n = 1$ thì ta có $1 = 2$ (vô lí). Do đó $n > 1$.
- Nếu $n$ là một số nguyên tố, thì $\varphi(n) = n - 1$ và $2^n = n^m$. Do đó $m = n = 2$.
- Nếu $n = p^2$, trong đó $p$ là số nguyên tố, thì $\varphi(n) = p^2 - p$ và ta nhận được $2^{p^2} + (p-1)! = p^{2m} + 1$. Với $p = 2$ ta có $m = 2$. Với $p > 2$ ta có $(p-1)! \equiv 2 \pmod{4}$ nên nhận được $p = 3$. Nhưng $2^9 + 2 = 514 = 3^{2m} + 1$ không phải là nghiệm.
- Trong các trường hợp còn lại ta giả sử $p$ là nhân tử nguyên tố nhỏ nhất của $n$. Vì $1 < p < 2p < \dots < p^2 < n$, nên ta có $n - 1 - \varphi(n) \ge p$ và do đó $p$ chia hết $(n - \varphi(n) - 1)!$. Như vậy $p$ chia hết $2^n - 1$ và $p$ là số lẻ. Theo định lí Fermat nhỏ thì $p$ cũng chia hết $2^{p-1} - 1$. Vì $n$ và $p - 1$ là nguyên tố cùng nhau, với các số nguyên nào đó $a$ và $b$ ta có $an - b(p-1) = 1$. Khi đó

$$1 \equiv 2^n \equiv 2^{an} \equiv 2^{1 + b(p-1)} \equiv 2 \cdot 2^{b(p-1)} \equiv 2 \pmod{p}.$$

Điều này mâu thuẫn, chứng tỏ rằng không có bất kì nghiệm nào khác. Vậy $(m, n) = (2, 2), (2, 4)$.

---

**Thí dụ 2.4.** Cho $m, n$ là các số nguyên dương sao cho $\varphi(5^m - 1) = 5^n - 1$. Chứng minh rằng $\text{ƯCLN}(m, n) > 1$.

*Lời giải.* Ta chứng minh bằng phản chứng. Giả sử ngược lại, $\text{ƯCLN}(m, n) = 1$. Trước hết ta chứng tỏ rằng $m$ là số lẻ. Để ý rằng $5^x$ là đồng dư $1$ (tương ứng $5$) modulo $8$ nếu $x$ là số chẵn (tương ứng số lẻ). Nếu $m$ là số chẵn thì $5^m - 1$ chia hết cho $8$. Bởi vì $5^m - 1$ không bằng $8$, $5^n - 1 = \varphi(5^m - 1)$ hoặc chia hết cho $\varphi(16) = 8$ hoặc $\varphi(8)\varphi(p^\alpha) = 8\varphi(p^\alpha) \equiv 0 \pmod{8}$ với lũy thừa nguyên tố lẻ nào đó $p^\alpha > 1$. Do đó, $n$ phải là số chẵn, ngược lại giả sử $\text{ƯCLN}(m, n) = 1$.

Tiếp theo giả sử ngược lại rằng $p^2 \mid (5^m - 1)$ với số nguyên tố lẻ $p$ nào đó. Rõ ràng $p$ không chia hết $5$, vì vậy $5$ có bậc modulo $p$ nào đó mà ta kí hiệu là $d$. Bởi vì $p \mid (5^m - 1)$, nên ta có $d \mid m$. Cũng vậy, $p$ chia hết $\varphi(p^2)$ và khi đó $\varphi(5^m - 1) = 5^n - 1$, kéo theo $d \mid n$. Do $d > 1$ bởi vì $5 \not\equiv 1 \pmod{p}$ *(khi $p$ lẻ)*, suy ra $\text{ƯCLN}(m, n) \ne 1$, mâu thuẫn.

Do đó, $5^m - 1 = 4\prod_{p \in S} p$ với tập $S$ các số nguyên tố lẻ nào đó. Giả sử $p$ là phần tử bất kì của $S$. Bởi vì $1 = \left(\frac{1}{p}\right) = \left(\frac{5^m}{p}\right) = \left(\frac{5}{p}\right)^m$ và $m$ là số lẻ, $\left(\frac{5}{p}\right) = 1$. Cũng vậy, theo luật thuận nghịch bậc hai, $\left(\frac{5}{p}\right)\left(\frac{p}{5}\right) = (-1)^{\frac{(5-1)(p-1)}{4}} = 1$, suy ra $\left(\frac{p}{5}\right) = 1$. Khi đó, $p$ là đồng dư $1$ hoặc $4$ modulo $5$. Mặt khác, ta không thể có $p \equiv 1 \pmod{5}$, bởi vì khi đó $5$ sẽ chia hết $p - 1 = \varphi(p)$ và do đó $\varphi(5^m - 1) = 5^n - 1$, điều này không thể. Vậy $p \equiv 4 \pmod{5}$.

Từ đây suy ra rằng

$$-1 \equiv 5^m - 1 = 4\prod_{p \in S} p \equiv 4 \cdot 4^{\lvert S \rvert} \pmod{5}$$

và

$$-1 \equiv 5^n - 1 = \varphi(4)\prod_{p \in S} \varphi(p) = 2\prod_{p \in S} (p - 1) \equiv 2 \cdot 3^{\lvert S \rvert} \pmod{5}.$$

Từ phương trình thứ nhất ta có $\lvert S \rvert$ phải là chẵn, nhưng từ phương trình thứ hai ta có $\lvert S \rvert \equiv 3 \pmod{4}$, mâu thuẫn. Do đó, điều giả sử ban đầu của chúng ta là sai và $\text{ƯCLN}(m, n) > 1$.

---

**Thí dụ 2.5.** Cho $n$ là số nguyên dương và $d(n)$ là số các ước dương của $n$. Tìm tất cả các số nguyên không âm $c$ sao cho tồn tại số nguyên dương $n$ thỏa mãn $d(n) + \varphi(n) = n + c$. Với số $c$ như vậy, hãy tìm tất cả số $n$ thỏa mãn phương trình trên.

*Lời giải.* Ta kí hiệu tập các ước dương của $n$ bởi $A$ và tập các số nguyên trong khoảng đóng $[1, n]$ mà là nguyên tố cùng nhau với $n$ bởi $B$. Vì có duy nhất một số $1 \in A \cap B$ trong số $1, 2, \dots, n$, ta nhận được $d(n) + \varphi(n) \le n + 1$. Như vậy $c = 0$ hoặc $c = 1$.

- Nếu $c = 0$ thì $d(n) + \varphi(n) = n$ nên suy ra tồn tại duy nhất một số trong số $1, 2, \dots, n$ mà không chứa trong $A \cup B$. Nếu $n$ là số chẵn và $n > 8$, thì tất cả các số $n - 2$ và $n - 4$ không chứa trong $A \cup B$. Trong trường hợp này, $n$ không thỏa mãn phương trình đã cho. Nếu $n$ là số lẻ, thì khi $n$ là số nguyên tố hoặc $1$, $d(n) + \varphi(n) = n + 1$. Khi $n$ là hợp số, ta có thể viết $n = pq$, trong đó $p$ và $q$ là các số lẻ và $1 < p \le q$. Nếu $q \ge 5$, thì $2p$ và $4p$ không chứa trong $A \cup B$, vì vậy $n$ không thỏa mãn phương trình. Từ lập luận ở trên, ta tìm được $d(n) + \varphi(n) = n$ trong đó hoặc $n \le 8$ và $n$ là số chẵn, hoặc $n \le 9$ và $n$ là một hợp số lẻ. Như vậy, tất cả các nghiệm của phương trình trên chỉ có thể là $n = 6, 8$ và $9$.
- Nếu $c = 1$ thì $d(n) + \varphi(n) = n + 1$ nên suy ra trong số $1, 2, \dots, n$ mọi số đều thuộc $A \cup B$. Dễ dàng tìm được rằng lúc này $n = 1$ và các số nguyên tố thỏa mãn điều kiện bài toán. Với trường hợp khi $n$ là số chẵn (không là nguyên tố), bằng lí luận giống như trên ta có $n \le 4$ (xét $n - 2$). Nếu $n$ là một hợp số lẻ, ta viết $n = pq$, trong đó $p$ và $q$ là các số lẻ và $3 \le p \le q$, thì $2p \notin A \cup B$, mâu thuẫn. Bằng cách tính trực tiếp ta tìm được $n = 4$ thỏa mãn điều kiện. Do đó, các nghiệm của phương trình $d(n) + \varphi(n) = n + 1$ là $n = 1, 4$ và các số nguyên tố.

---

**Thí dụ 2.6.** Cho $n$ là số nguyên dương, gọi $\psi(n)$ là số các nhân tử nguyên tố của $n$. Chứng minh rằng nếu $\varphi(n)$ chia hết $n - 1$ và $\psi(n) \le 3$, thì $n$ là số nguyên tố.

*Lời giải.* Để ý rằng với số nguyên tố $p$, nếu $p^2 \mid n$ thì $p \mid \varphi(n)$ nhưng $p$ không chia hết $n - 1$, mâu thuẫn. Vì vậy ta chỉ cần chứng tỏ rằng $n \ne pq$, $n \ne pqr$ với các số nguyên tố $p < q < r$.

Trước hết ta giả sử $n = pq$, nên $(p-1)(q-1) \mid (pq - 1)$. Để ý rằng $q \ge 3$ suy ra vế trái là số chẵn, nên vế phải cũng là số chẵn và $p, q$ là số lẻ. Nhưng nếu $p = 3, q = 5$ thì $\frac{pq-1}{(p-1)(q-1)} < 2$, vế trái là giảm theo mỗi biến và nó luôn luôn lớn hơn $1$, vì vậy nó không thể là số nguyên, mâu thuẫn.

Bây giờ giả sử $n = pqr$. Như trên, $p, q, r$ là số lẻ; nếu $p = 3, q = 7$ và $r = 11$ thì

$$\frac{pqr - 1}{(p-1)(q-1)(r-1)} < 2$$

và lại một lần nữa vế trái là giảm và lớn hơn $1$; loại trừ tất cả các trường hợp này trừ khi $p = 3, q = 5$. Khi đó với $r = 7$ ta có $\frac{pqr - 1}{(p-1)(q-1)(r-1)} < 3$, nên chỉ có giá trị nguyên có thể có là $2$. Để ý rằng $\frac{15r - 1}{8(r-1)} = 2$ chỉ khi $r = 15$, mà đây không phải là số nguyên tố, và vì vậy ta đã loại trừ được tất cả các trường hợp.

---

**Thí dụ 2.7.** Cho $m$ là số nguyên dương. Chứng minh rằng nếu $2^{m+1} + 1$ chia hết $3^{2^m} + 1$ thì $2^{m+1} + 1$ là một số nguyên tố.

*Lời giải.* Giả sử $q = 2^{m+1} + 1$. Thế thì $q \mid 3^{2^m} + 1$ nên $3^{2^m} \equiv -1 \pmod{q}$ $(1)$. Khi đó $(3, q) = 1$. Lấy bình phương cả hai vế của $(1)$: $3^{2^{m+1}} \equiv 1 \pmod{q}$.

Giả sử $k = \text{ord}_q 3$, thì $k$ là một nhân tử của $2^{m+1} = q - 1$. Khi đó $k$ có dạng $2^r$, trong đó $r$ là một số nguyên dương với $r \le m + 1$. Nếu $r \le m$ thì $3^{2^m} \equiv 1 \pmod{q}$, điều này mâu thuẫn với $(1)$. Như vậy, $r = m + 1$. Mặt khác, theo định lí Euler, thì $k$ là một nhân tử của $\varphi(q)$, nên $2^{m+1} = q - 1$ chia hết $\varphi(q)$, nghĩa là $q - 1 \le \varphi(q)$. Vì $\varphi(q) \le q - 1$ nên $\varphi(q) = q - 1$, tức là $q$ là số nguyên tố.

---

**Thí dụ 2.8.** Chứng minh rằng có tồn tại một số nguyên dương $n$ sao cho các chữ số cuối cùng của $n^3$ là $\dots 201320132013$.

*Lời giải.* Để ý rằng $a = 201320132013$ và $10^{12}$ là nguyên tố cùng nhau. Theo định lí Euler ta có:

$$a^{\varphi(10^{12})} \equiv 1 \pmod{10^{12}}.$$

Đặt $b = a^{\varphi(10^{12})-1}$. Ta có $ab \equiv 1 \pmod{10^{12}}$. Bởi vì $b$ và $10^{12}$ là nguyên tố cùng nhau, nên cũng theo định lí Euler ta lại có:

$$a \equiv ab^{\varphi(10^{12})} \equiv b^{\varphi(10^{12})-1} \pmod{10^{12}}.$$

Nhưng $\varphi(10^{12}) - 1 = 2^{13} \cdot 5^{11} - 1 \equiv (-1)^{13} \cdot (-1)^{11} - 1 \equiv 0 \pmod{3}$.

Do đó, có tồn tại một số nguyên dương $m$ sao cho $\varphi(10^{12}) - 1 = 3m$. Đặt $n = b^m$. Ta có:

$$n^3 = b^{\varphi(10^{12})-1} \equiv 201320132013 \pmod{10^{12}}.$$

---

**Thí dụ 2.9.** Tìm số tự nhiên nhỏ nhất mà là bội của $2009$ và tổng các chữ số (thập phân) của nó là bằng $2009$.

*Lời giải.* Vì $2009 = 223 \cdot 9 + 2$, nên số cần tìm có ít nhất $224$ chữ số. Ta sẽ xét các số có thể có $224$ chữ số $x = \overline{c_{223}c_{222}\cdots c_1c_0}$. Rõ ràng $c_{223} \ge 2$. Cũng vậy, nếu $c_{223} = 2$ thì $c_{222} = \dots = c_0 = 9$, vì vậy $x = 3 \cdot 10^{223} - 1 \equiv 3 \cdot 10 - 1 \equiv 1 \pmod{7}$ là không chia hết cho $2009 = 7^2 \cdot 41$.

Giả sử $c_{223} = 3$. Khi đó có đúng một chữ số $c_i$, $i = 0, \dots, 222$ là bằng $8$, trong khi các số khác là bằng $9$, vì vậy

$$x = \underbrace{399\dots 9}_{222-i}8\underbrace{99\dots 9}_{i} = 4 \cdot 10^{223} - 10^i - 1.$$

Bậc của $10$ modulo $41$ chia hết $40$, nên dễ dàng kiểm tra được rằng $10^5 \equiv 1 \pmod{41}$, vì vậy $10^i$ luôn luôn đồng dư với một trong số các số $1, 10^1, 10^2, 10^3, 10^4$, tức là với $1, 10, 18, 16, 37 \pmod{41}$. Do đó $x \equiv 4 \cdot 10^3 - 10^i - 1 \equiv 22 - 10^i \pmod{41}$ hoàn toàn không chia hết cho $41$.

Bây giờ ta giả sử $c_{223} = 4$. Trong số các số $c_{222}, \dots, c_0$, hoặc có hai số bằng $8$ hoặc một số bằng $7$, trong khi các số khác là $9$. Như vậy $x = 5 \cdot 10^{223} - 10^i - 10^j - 1 \equiv 38 - (10^i + 10^j) \pmod{41}$, trong đó $i$ và $j$ có thể bằng nhau. Dễ dàng nhận thấy từ kết quả ở trên thì $10^i + 10^j \equiv 38 \pmod{41}$ nếu và chỉ nếu một trong số $(i, j) \equiv (0, 4)$ hoặc $(4, 0) \pmod{5}$. Đặc biệt, $i \ne j$ và $i, j \le 220$.

Tiếp theo ta giả sử $j = 220$ và $i \equiv 4 \pmod{5}$. Lúc này ta chỉ cần chọn $i$, nếu có thể, để $7^2 \mid x$. Theo định lí Euler, $1 \equiv 10^{\varphi(49)} = 10^{42} \pmod{49}$, và vì $10^k \equiv 10, 2, 20, 8, 31, 30, 48$ với $k = 1, 2, 3, 6, 7, 14, 21$ tương ứng, ta kết luận rằng bậc của $10$ modulo $49$ bằng $42$. Ta có:

$$x = 5 \cdot 10^{223} - 10^{220} - 10^i - 1 \equiv 5 \cdot 10^{13} - 10^{10} - 10^i - 1 \equiv 31 - 10^i \pmod{49},$$

vì vậy $49 \mid x$ nếu và chỉ nếu $10^i \equiv 31 \equiv 10^7 \pmod{49}$, tức là $i \equiv 7 \pmod{42}$. Điều kiện cuối cùng này cùng với $i \equiv 4 \pmod{5}$ nhận được $i \equiv 49 \pmod{210}$, nên chỉ có khả năng xảy ra là $i = 49$. Từ đây suy ra số cần tìm là

$$4998\underbrace{9\dots 9}_{170}8\underbrace{99\dots 9}_{49}.$$

---

**Thí dụ 2.10.** Có hay không tồn tại các số nguyên dương $a$ và $b$ sao cho $a$ không chia hết $b^n - n$ với vô hạn số nguyên dương $n$?

*Lời giải.* **Bổ đề.** Cho các số nguyên dương $a$ và $b$, với $n$ đủ lớn, ta có: $b^{n+\varphi(a)} \equiv b^n \pmod{a}$, trong đó $\varphi$ là hàm Euler.

*Chứng minh.* Giả sử $a = p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_k^{\alpha_k}$, với $p_1, \dots, p_k$ là các số nguyên tố phân biệt. Ta biết rằng $\varphi$ là hàm nhân tính, tức là

$$\varphi(a) = \varphi(p_1^{\alpha_1})\varphi(p_2^{\alpha_2})\cdots\varphi(p_k^{\alpha_k}) = (p_1^{\alpha_1} - p_1^{\alpha_1-1})\cdots(p_k^{\alpha_k} - p_k^{\alpha_k-1}) = a\left(1 - \frac{1}{p_1}\right)\cdots\left(1 - \frac{1}{p_k}\right).$$

Đặc biệt, $\varphi(p_i^{\alpha_i}) \mid \varphi(a)$ với mỗi $1 \le i \le k$ và $\varphi(a) < a$. Với mỗi $p_i$, nếu $p_i$ chia hết $b$, thì $b^n \equiv 0 \pmod{p_i^{\alpha_i}}$ với $n \ge \alpha_i + 1$. Khi đó $b^{n+\varphi(a)} \equiv b^n b^{\varphi(a)} \equiv b^n \equiv 0 \pmod{p_i^{\alpha_i}}$ với $n \ge \alpha_i + 1$; nếu $p_i$ không chia hết $b$, thì $\text{ƯCLN}(p_i^{\alpha_i}, b) = 1$. Theo định lí Euler, ta có $b^{\varphi(p_i^{\alpha_i})} \equiv 1 \pmod{p_i^{\alpha_i}}$. Vì $\varphi(p_i^{\alpha_i}) \mid \varphi(a)$, nên ta có $b^{n+\varphi(a)} \equiv b^n \pmod{p_i^{\alpha_i}}$. Do đó, với mỗi $p_i$, ta có số $n_i$ nào đó sao cho với mọi $n > n_i$, $b^{n+\varphi(a)} \equiv b^n \pmod{p_i^{\alpha_i}}$. Như vậy, lấy $N = \max\{n_i\}$ và để ý rằng với mọi $n > N$, ta có $b^{n+\varphi(a)} \equiv b^n \pmod{p_i^{\alpha_i}}$ với mọi $1 \le i \le k$. Vì $p_i$ là phân biệt, nên $b^{n+\varphi(a)} \equiv b^n \pmod{a}$, bổ đề được chứng minh.

Dựa vào bổ đề ta giải bài toán đã cho. Với bất kì các số nguyên dương $a$ và $b$, ta khẳng định rằng tồn tại vô hạn các số $n$ sao cho $a$ chia hết $b^n - n$. Khẳng định trên được chỉ ra bởi quy nạp mạnh theo $a$. Với $a = 1$ hiển nhiên đúng. Bây giờ giả sử khẳng định đúng với mọi số nguyên dương nhỏ hơn $a$. Vì $\varphi(a) < a$, theo giả thiết quy nạp và theo bổ đề trên, có vô hạn số $n$ sao cho

$$\varphi(a) \mid (b^n - n) \quad \text{và} \quad b^{n+\varphi(a)} \equiv b^n \pmod{a}.$$

Với mỗi một số $n$ như vậy, đặt $t = \frac{b^n - n}{\varphi(a)}$ và $n_1 = b^n = n + t\varphi(a)$. Từ đây suy ra:

$$b^{n_1} - n_1 \equiv b^{n + t\varphi(a)} - (n + t\varphi(a)) \equiv b^n - n - t\varphi(a) \equiv 0 \pmod{a}.$$

Khi đó, ta thấy rằng $n_1$ thỏa mãn tính chất đã cho. Theo giả thiết quy nạp, rõ ràng có vô hạn $n_1 = b^n$ thỏa mãn các điều kiện của khẳng định đối với $a$, quy nạp được chứng minh. Vậy không có số nguyên dương $a, b$ nào thỏa mãn yêu cầu của bài toán.

---

**Thí dụ 2.11.** Cho $n \ge 3$ là một số nguyên dương. Chứng minh rằng $n^{n^{n^n} } - n^{n^n}$ chia hết cho $1989$.

*Lời giải.* Để ý rằng $1989 = 3^2 \times 13 \times 17$. Do đó, ta xét các trường hợp sau:

- Thứ nhất, ta chứng minh $n^{n^{n^n} } \equiv n^{n^n} \pmod{9}$ với mọi $n$. Nếu $3 \mid n$ thì hiển nhiên. Ngược lại, vì $\varphi(9) = 6$, bài toán đưa về việc chứng minh $n^{n^n} \equiv n^n \pmod{6}$. Rõ ràng $n^{n^n} \equiv n^n \pmod{2}$ và do $n$ không chia hết cho $3$ nên việc chứng minh đồng dư modulo $3$ tương đương với việc chứng minh rằng $n^n \equiv n \pmod{\varphi(3)}$, điều này luôn đúng vì $n$ và $n^n$ có cùng tính chẵn lẻ.
- Thứ hai, ta chứng minh $n^{n^{n^n} } \equiv n^{n^n} \pmod{13}$. Nếu $13 \mid n$ thì hiển nhiên. Ngược lại, bài toán tương đương với việc chứng tỏ rằng $n^{n^n} \equiv n^n \pmod{12}$. Ta đã chỉ ra rằng hai biểu thức này là đồng dư modulo $3$ và do đó chỉ cần chứng minh $n^n \equiv n \pmod{\varphi(4)}$, vì $\varphi(4) = 2$ nên chúng đồng dư modulo $12$.
- Cuối cùng ta chứng minh $n^{n^{n^n} } \equiv n^{n^n} \pmod{17}$. Nếu $17 \mid n$ thì hiển nhiên. Ngược lại, bài toán đưa về việc chứng minh rằng $n^{n^n} \equiv n^n \pmod{16}$. Trong trường hợp nếu $2 \mid n$ thì bài toán được giải; ngược lại chỉ cần chứng minh $n^n \equiv n \pmod{8}$. Để ý rằng vì $n$ là số lẻ, nên $n^2 \equiv 1 \pmod{8}$. Do đó, $n^{n-1} \equiv 1 \pmod{8}$ và $n^n \equiv n \pmod{8}$. Thông qua điều này, ta đã xét tất cả các khả năng có thể xảy ra, và vì vậy ta đã chứng minh được trường hợp thứ ba.

Như vậy, ta đã chứng tỏ được rằng bài toán tương đương với modulo $9, 13, 17$, nên theo định lí Trung Hoa về phần dư chúng phải tương đương với modulo $9 \times 13 \times 17$ (đpcm).

---

**Thí dụ 2.12.** Tìm tất cả các số nguyên dương $n$ sao cho $\sigma(n) - \varphi(n) \le 4\sqrt{n}$, trong đó $\sigma(n)$ là tổng các ước dương của $n$.

*Lời giải.* Ta sẽ chứng minh rằng bất đẳng thức đúng khi và chỉ khi $n \in \{1, 8, p, p^2\}$, trong đó $p$ là số nguyên tố. Thật vậy, với $n = 1$ hiển nhiên đúng. Nếu $n = p$ thì

$$\sigma(p) - \varphi(p) = 1 + p - (p - 1) = 2 \le 4\sqrt{p}$$

luôn đúng với mọi số nguyên tố $p$. Nếu $n = p^2$ thì

$$\sigma(p^2) - \varphi(p^2) = 1 + p + p^2 - (p^2 - p) = 1 + 2p \le 4\sqrt{p^2} = 4p$$

cũng đúng với bất kì số nguyên tố $p$. Tiếp theo ta nhận thấy rằng

$$\sigma(n) - \varphi(n) = n\left(\sum_{d \mid n} \frac{1}{d} - \sum_{d \mid n} \frac{\mu(d)}{d}\right) \ge 2n\sum_{p \mid n} \frac{1}{p},$$

trong đó $\mu(d)$ là hàm Mobius.

Nếu $n = p^k$ với $k \ge 3$, thì theo bất đẳng thức ở trên ta có $4p^{k/2} \ge \sigma(p^k) - \varphi(p^k) \ge 2p^{k-1}$, nghĩa là $4 \ge p^{k-2}$, điều này đúng khi và chỉ khi $n \in \{2^3, 2^4, 3^3\}$. Dễ dàng kiểm tra được rằng bất đẳng thức là đúng chỉ khi $n = 8$.

Cuối cùng, nếu $n$ chia hết cho $r \ge 2$ các số nguyên tố phân biệt thì theo bất đẳng thức Cauchy, ta có:

$$\sigma(n) - \varphi(n) \ge 2n\sum_{p \mid n} \frac{1}{p} > \frac{2nr}{\left(\prod_{p \mid n} p\right)^{1/r} } \ge 2rn^{1 - \frac{1}{r} } \ge 4n^{1 - \frac{1}{2} } = 4\sqrt{n},$$

điều này không đúng.

---

**Thí dụ 2.13.** Chứng minh rằng với bất kì số nguyên cố định $n \ge 1$, dãy số

$$2,\; 2^2,\; 2^{2^2},\; 2^{2^{2^2} }, \dots \pmod{n}$$

có hằng số cuối cùng *(tức là dừng hằng từ một chỉ số nào đó trở đi)*.

*Lời giải.* Trước hết, ta định nghĩa dãy đệ quy $\{a_k\}$ sao cho $a_1 = 2$ và $a_{i+1} = 2^{a_i}$ với mỗi $i \ge 1$. Rõ ràng là dãy các ánh xạ của $a_i$ đến dãy các số nguyên được mô tả trong bài toán đã cho.

Hơn nữa, với mỗi số nguyên dương $n$, xét một dãy đệ quy $\{b_k\}$ sao cho $b_1$ là số nguyên lẻ lớn nhất mà chia hết $n$ và với mỗi $i \ge 1$, $b_{i+1}$ là số nguyên lẻ lớn nhất mà chia hết $\varphi(b_i)$. Chẳng hạn, khi $n = 62$, $b_1 = 31$, $b_2 = 15$ và $b_3 = 1$. Để ý rằng tại số nguyên dương $i$ nào đó ta có $b_i = 1$, vì dãy $b_i$ là đơn điệu giảm.

Tiếp theo ta xét một số hạng của dãy các tháp của $2$ với đầy đủ số của $2$, ta nói là $a_m$. Ta muốn có với mọi $m$ đủ lớn: $a_{m+1} \equiv a_m \pmod{n}$.

Để ý rằng ta có thể viết $n$ dưới dạng $2^{k_1}b_1$, trong đó $k_1$ là một số nguyên không âm. Theo định lí Trung Hoa về phần dư, ta đủ để kiểm tra

$$\begin{cases}
a_{m+1} \equiv a_m \pmod{2^{k_1} } \\
a_{m+1} \equiv a_m \pmod{b_1}.
\end{cases}$$

Vì $m$ là đủ lớn, $a_{m+1} \equiv a_m \equiv 0 \pmod{2^{k_1} }$. Tất cả phần còn lại là kiểm tra nếu $a_{m+1} \equiv a_m \pmod{b_1}$. Theo định lí Euler, do $\text{ƯCLN}(2, b_1) = 1$ nên ta có $2^{\varphi(b_1)} \equiv 1 \pmod{b_1}$, vì vậy

$$a_m = 2^{a_{m-1} } \equiv 2^{a_{m-1} \pmod{\varphi(b_1)} } \pmod{b_1}.$$

Do đó, ta cần chỉ ra $a_m \equiv a_{m-1} \pmod{\varphi(b_1)}$. Vì $\varphi(b_1) = 2^{k_2}b_2$ nên ta phải kiểm tra

$$\begin{cases}
a_m \equiv a_{m-1} \pmod{2^{k_2} } \\
a_m \equiv a_{m-1} \pmod{b_2}.
\end{cases}$$

Bởi vì $m$ là đủ lớn $a_m \equiv a_{m-1} \equiv 0 \pmod{2^{k_2} }$ và do đó ta đủ để kiểm tra nếu $a_m \equiv a_{m-1} \pmod{b_2}$. Ta có thể tiếp tục phương pháp này cho đến số nguyên $i$ sao cho $b_i = 1$, tại điểm mà phương trình $a_m \equiv a_{m-1} \equiv 0 \pmod{b_i}$ luôn đúng và vì vậy ta đi đến khẳng định đã nêu là đúng. Do đó $a_{m+1} \equiv a_m \pmod{n}$ với số $m$ đủ lớn (đpcm).

---

**Thí dụ 2.14.** Tìm tất cả các số nguyên dương $n$ sao cho $n$ có một bội số mà các chữ số của nó khác không.

*Lời giải.* Ta khẳng định rằng một số nguyên $n$ thỏa mãn điều kiện của bài toán khi và chỉ khi $n$ không là một bội dương của $10$. Ta gọi một số là *tốt* nếu nó thỏa mãn điều kiện của bài toán. Rõ ràng, bội của $10$ là không tốt vì các bội của nó luôn luôn kết thúc ở chữ số $0$. Ta sẽ chứng tỏ rằng tất cả các số nguyên dương khác là tốt. Giả sử $n$ là một số nguyên không chia hết cho $10$. Xét các trường hợp sau:

- **TH1:** Giả sử $n = 5^k$ hoặc $n = 2^k$ với số nguyên dương $k$ nào đó. Khi đó, tồn tại các bội $k$-chữ số của $n$ mà các chữ số của nó là khác không, suy ra $n$ là tốt.
- **TH2:** Giả sử $n$ là nguyên tố cùng nhau với $10$. Ta khẳng định $n$ có một bội mà các chữ số của nó tất cả bằng $1$. Ta lấy $\underbrace{11\dots 1}_{\varphi(9n)} = \frac{10^{\varphi(9n)} - 1}{9}$, mà chia hết cho $n$ theo định lí Euler.
- **TH3:** Giả sử $n = a^s \cdot m$, trong đó $a = 2$ hoặc $5$ và $m$ là nguyên tố cùng nhau với $10$. Như đã lí luận trong trường hợp 1, có một bội $s$-chữ số của $a^s$ mà các chữ số của nó là khác không. Giả sử $t = \overline{a_{s-1}a_{s-2}\dots a_0}$ là số đó. Xét dãy

$$\overline{a_{s-1}a_{s-2}\dots a_0},\; \overline{a_{s-1}a_{s-2}\dots a_0a_{s-1}a_{s-2}\dots a_0},\; \dots;$$

nghĩa là, số hạng thứ $k$ trong dãy là ghép của $k$ khối $t$ (số nhận được bằng cách viết chúng sau lẫn nhau). Như đã chỉ ra trong trường hợp 2, có hai số hạng, mà ta nói là các số hạng thứ $i$ và thứ $j$ ($i < j$) trong dãy, là đồng dư với nhau modulo $m$. Từ đây suy ra rằng

$$\underbrace{\overline{a_{s-1}a_{s-2}\dots a_0\dots a_{s-1}a_{s-2}\dots a_0} }_{j-i \text{ khối } \overline{a_{s-1}\dots a_0} }\underbrace{00\dots 0}_{(j-i)s\text{ chữ số } 0} \equiv 0 \pmod{m}.$$

Vì $\text{ƯCLN}(m, 10) = \text{ƯCLN}(m, a^s) = 1$ và $a^s$ chia hết $t = \overline{a_{s-1}a_{s-2}\dots a_0}$, nên suy ra $\underbrace{\overline{a_{s-1}a_{s-2}\dots a_0\dots a_{s-1}a_{s-2}\dots a_0} }_{j-i \text{ khối}}$ là một bội của $n = a^s \cdot m$ mà các chữ số của nó là khác không.

---

**Thí dụ 2.15.** Một số *"lung lay"* là một số nguyên dương mà các chữ số của nó là số khác không và số không xen kẽ lẫn nhau với chữ số đơn vị là khác không. Tìm tất cả các số nguyên dương mà không chia hết bất kì các số lung lay nào.

*Lời giải.* Nếu $n$ là bội của $10$, thì chữ số cuối của bất kì các bội của nó là $0$, và vì vậy $n$ không chia hết bất kì các số lung lay. Nếu $n$ là bội của $25$, thì hai chữ số cuối của bất kì bội của nó là $25$, hoặc $50$, hoặc $75$, hoặc $00$, và vì vậy $n$ không chia hết bất kì các số lung lay. Bây giờ, ta chứng minh rằng đó là duy nhất các số không chia hết bất kì các số lung lay.

Trước hết, ta xét các số lẻ $m$ không chia hết cho $5$. Khi đó $\text{ƯCLN}(m, 10) = 1$ và $\text{ƯCLN}((10^k - 1)m, 10) = 1$ với mọi số nguyên dương $k$. Theo định lí Euler, tồn tại một số nguyên $l$ sao cho:

$$10^l \equiv 1 \pmod{(10^k - 1)m} \implies 10^{kl} \equiv 1 \pmod{(10^k - 1)m}.$$

Vì $10^{kl} - 1 = (10^k - 1)(10^{k(l-1)} + 10^{k(l-2)} + \dots + 10^k + 1)$, ta kết luận rằng

$$w_k = \underbrace{\overline{101010\dots 1} }_{2l-1 \text{ chữ số (với } k=2\text{)}} = 10^{2(l-1)} + 10^{2(l-2)} + \dots + 10^2 + 1$$

chia hết cho $m$. Đặc biệt, $w_2$ là một số lung lay (với các chữ số $0$ và $1$) chia hết cho $m$.

Thứ hai, ta xét các số lẻ $m'$ mà chia hết cho $5$. Vì số không là bội của $25$, nên ta có thể viết $m' = 5m$. Khi đó $5w_2$ là một số lung lay (với các chữ số $0$ và $5$) chia hết cho $m'$.

Tiếp theo, ta xét các lũy thừa hoàn chỉnh của $2$. Ta chỉ cần chứng tỏ $2^{2t+1}$ (với mọi số nguyên không âm $t$) chia hết $(2t-1)$-chữ số lung lay *(hoặc $(2t+1)$-chữ số)*. Ta chứng minh bằng quy nạp theo $t$. Trường hợp $t = 1$ hiển nhiên bằng cách xét số lung lay $v_1 = a_1 = 8$. Với $t = 2$, ta xét các số dạng $v_2 = \overline{a_2 08} = 100a_2 + 8 = 4(25a_2 + 2)$. Ta cần tìm một chữ số khác không $a_2$ sao cho $25a_2 + 2 \equiv 0 \pmod{8}$. Dễ dàng kiểm tra được rằng $a_2 = 6$ thỏa mãn điều kiện, và vì vậy $608$ là một bội lung lay của $2^5$. Một cách tổng quát, giả sử rằng $2^{2t+1}$ chia hết số lung lay $v_t = \overline{a_t 0 a_{t-1}\dots 0 a_1}$. Ta viết $v_t = 2^{2t+1} u_t$. Xét các số dạng

$$\overline{a_{t+1} 0 a_t 0 a_{t-1}\dots 0 a_1} = a_{t+1} \cdot 10^{2t} + 2^{2t+1} u_t = 2^{2t}(5^{2t}a_{t+1} + 2u_t).$$

Ta cần tìm một chữ số $a_{t+1}$ sao cho $5^{2t}a_{t+1} + 2u_t \equiv 0 \pmod{8}$. Vì tập $S = \{1, 2, 3, 4, 5, 6, 7, 8\}$ tạo thành một hệ đầy đủ các lớp thặng dư modulo $8$, nên có một phần tử $a_{t+1}$ thuộc $S$ sao cho $5^{2t}a_{t+1} + 2u_t \equiv 0 \pmod{8}$, và với $a_{t+1}$ này, $(2t+1)$-chữ số lung lay $v_{t+1} = \overline{a_{t+1} 0 a_t 0 a_{t-1}\dots 0 a_1}$ chia hết cho $2^{2t+3}$ (quy nạp được chứng minh).

Cuối cùng, ta xét số có dạng $2^t m$, trong đó $t \ge 1$ và $\text{ƯCLN}(m, 10) = 1$, và chỉ cần chứng tỏ $2^{2t+1}m$ chia hết một số lung lay. Ta khẳng định rằng phép ghép $l - 1$ khối $\overline{v_t 0} = v_t \cdot 10$ và một $v_t$ sẽ kết thúc bài toán. Thật vậy $\underbrace{\overline{v_t 0 v_t 0 \dots v_t} }_{l \text{ khối } v_t} = v_t \cdot w_{2t}$, bởi vì $2^{2t+1}$ chia hết $v_t$ và $m$ chia hết $w_{2t}$.

---

## 3. CÁC BÀI TOÁN TỰ LUYỆN

**Bài 1.** Tìm tất cả các cặp $(p, n)$ của số nguyên tố $p$ và số nguyên dương $n$ sao cho $\frac{n^p + 1}{p^n + 1}$ là một số nguyên.

**Bài 2.** Cho $a > 1$ là số nguyên dương lẻ. Tìm số nguyên dương $n$ nhỏ nhất sao cho $2^{2000}$ là một ước của $a^n - 1$.

**Bài 3.** Cho $f(x) = x^{x^{x^x} }$. Tìm $2$ chữ số cuối của $f(17) + f(18) + f(19) + f(20)$.

**Bài 4.** Cho $p$ là số nguyên tố. Chứng minh rằng có một số nguyên dương $n$ sao cho phép biểu diễn thập phân của $p^n$ có một khối gồm $2002$ các số không liên tiếp.

**Bài 5.** Cho $X$ là tập các số nguyên có dạng $a_{2k}10^{2k} + a_{2k-2}10^{2k-2} + \dots + a_2 10^2 + a_0$, trong đó $k$ là một số nguyên không âm và $a_{2i} \in \{1, 2, \dots, 9\}$ với $i = 0, 1, \dots, k$. Chứng minh rằng mọi số nguyên dạng $2^p 3^q$ với $p$ và $q$ là các số nguyên không âm, chia hết phần tử nào đó của $X$.

**Bài 6.** Cho $m$ và $n$ là các số nguyên lớn hơn $1$ sao cho $\text{ƯCLN}(m, n - 1) = \text{ƯCLN}(m, n) = 1$. Chứng minh rằng $n - 1$ các số hạng đầu tiên của dãy $n_1, n_2, \dots$, trong đó $n_1 = mn + 1$ và $n_{k+1} = n \cdot n_k + 1$, $k \ge 1$, không thể tất cả là các số nguyên tố.

**Bài 7.** Cho $n > 4$ là một số nguyên dương sao cho $n$ là hợp số (không là nguyên tố) và chia hết $\varphi(n)\sigma(n) + 1$, trong đó $\sigma(n)$ là tổng các ước dương của $n$. Chứng minh rằng $n$ có ít nhất ba nhân tử nguyên tố phân biệt.

**Bài 8.** Cho $s(n)$ là tổng của tất cả các số nguyên nhỏ hơn $n$ và nguyên tố cùng nhau với $n$. Tìm tất cả các số nguyên $n$ sao cho tồn tại các số nguyên $k$ và $l$ để $s(n^k) = n^l$.

**Bài 9.** Cho $k$ là số nguyên dương, gọi $s(k)$ là tổng của các lũy thừa bậc $k$ của căn nguyên thủy $73$. Với bao nhiêu số nguyên dương $k < 2015$ mà $s(k)$ chia hết cho $73$?

---

### TÀI LIỆU THAM KHẢO

1. Nguyễn Cửu Huy, *Lí thuyết chia hết và đồng dư: Chuyên đề bồi dưỡng học sinh giỏi toán Trung học phổ thông*, Nhà xuất bản Giáo dục Việt Nam, 2015.
2. Titu Andreescu, Dorin Andrica, *Number Theory: Structures, Examples, and Problems*, Birkhauser Boston, 2009.
3. Titu Andreescu, Dorin Andrica, Zuming Feng, *104 Number Theory*, Birkhauser Boston, 2006.
