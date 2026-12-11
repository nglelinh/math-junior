---
layout: thtt_article
title: "Vài suy diễn từ bất đẳng thức Côsi"
slug: "06-vai-suy-dien-tu-bat-dang-thuc-co-si"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Tạ Văn Tự"
issue: 135
month: "1–2"
year: 1984
magazine_pages: "13–15"
lang: vi
permalink: /thtt/135/06-vai-suy-dien-tu-bat-dang-thuc-co-si/
---

Với $n$ số thực không âm $a_1, a_2, \dots, a_n$, ta có bất đẳng thức sau:

$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \cdots a_n}. \qquad (1)$$

Bất đẳng thức $(1)$ quen thuộc được gọi là bất đẳng thức Côsi cho $n$ số không âm. Bây giờ ta gọi $P_k$ là tích tất cả các tổng $k$ số hạng từ $n$ số $a_1, \dots, a_n$. Khi đó ta có:

$$P_1 = a_1 a_2 \cdots a_n; \quad P_2 = (a_1 + a_2)\cdots(a_1 + a_n)(a_2 + a_3)\cdots(a_{n-1} + a_n); \quad \dots; \quad P_n = a_1 + a_2 + \dots + a_n.$$

Với các ký hiệu này, bất đẳng thức $(1)$ được viết dưới dạng: $P_n / n \ge \sqrt[n]{P_1}$, và biểu thị mối liên hệ giữa hai số $P_1$ với $P_n$. Từ đó, nảy ra vấn đề rộng hơn là nghiên cứu mối liên hệ giữa các số $P_i,\ i = 1, 2, \dots, n$, với nhau! Để giải quyết vấn đề này, trước tiên ta xét mối quan hệ giữa $P_k$ và $P_{k-1}$ với $k = 2, 3, \dots, n$ và mối quan hệ cần tìm được chỉ ra ở định lý dưới đây.

**Định lý.** *Với $n$ số không âm $a_1, a_2, \dots, a_n$, ta có bất đẳng thức:*

$$\left(\frac{k - 1}{k}\right)^{C_n^k} P_k \ge P_{k-1}^{\frac{n - k + 1}{k}} \qquad (2)$$

*trong đó $C_n^k$ là tổ hợp chập $k$ của $n$ $\left(C_n^k = \dfrac{n!}{k!(n - k)!}\right)$ và $2 \le k \le n$.*

*Chứng minh.* Theo định nghĩa về $P_k$ ta thấy $P_k$ có $C_n^k$ thừa số, mỗi thừa số là một tổng $k$ số hạng mà tập hợp $k$ số hạng này là một tập hợp con $k$ phần tử trong $n$ phần tử $a_1, a_2, \dots, a_n$. Với tập hợp con thứ $i$ là $\{a_{i_1}, \dots, a_{i_k}\}$ của tập hợp $\{a_1, \dots, a_n\}$ ta đặt

$$T_i = a_{i_1} + a_{i_2} + \dots + a_{i_k} \quad \text{và viết được} \quad P_k = T_1 T_2 \cdots T_N$$

với $N = C_n^k$. Gọi $H_j^i$ là tổng $k - 1$ số hạng thu được từ tổng $T_i$ bỏ đi số hạng $a_{i_j}$ với $j = 1, 2, \dots, k$. Ta dễ dàng có

$$H_1^i + H_2^i + \dots + H_k^i = (k - 1)(a_{i_1} + \dots + a_{i_k}) = (k - 1)T_i.$$

Nhưng theo bất đẳng thức Côsi:

$$H_1^i + H_2^i + \dots + H_k^i \ge k\sqrt[k]{H_1^i H_2^i \cdots H_k^i} \quad \text{nên} \quad T_i \ge \frac{k}{k - 1}\sqrt[k]{H_1^i H_2^i \cdots H_k^i}.$$

Vậy

$$P_k = T_1 T_2 \cdots T_N \ge \prod_{i=1}^{N}\left(\frac{k}{k - 1}\sqrt[k]{H_1^i H_2^i \cdots H_k^i}\right) = \left(\frac{k}{k - 1}\right)^N \prod_{i=1}^{N}\sqrt[k]{H_1^i H_2^i \cdots H_k^i},$$

tức là có

$$\left(\frac{k - 1}{k}\right)^{C_n^k} P_k \ge \prod_{i=1}^{N}\sqrt[k]{H_1^i H_2^i \cdots H_k^i}, \qquad (3)$$

trong đó ký hiệu $\prod_{i=1}^{m} x_i = x_1 x_2 \cdots x_m$. Trước khi chứng minh tiếp định lý ta chứng minh bổ đề sau:

**Bổ đề.**
1. *Thừa số bất kỳ của $P_{k-1}$ là phần tử của tập hợp các tổng $H_j^i$ với $i = 1, 2, \dots, N$ và $j = 1, 2, \dots, k$.*
2. *Thừa số bất kỳ của $P_{k-1}$ xuất hiện $(n - k + 1)$ lần trong tập hợp các tổng $H_j^i$ ở trên.*

*Chứng minh bổ đề.* Gọi $B = a_{i_1} + \dots + a_{i_{k-1}}$ là thừa số bất kỳ của $P_{k-1}$. Với số $a_{i_k}$ khác, ta lập tổng:

$$S = a_{i_1} + a_{i_2} + \dots + a_{i_{k-1}} + a_{i_k} = B + a_{i_k}.$$

Do các số $a_{i_1}, \dots, a_{i_k}$ là tập hợp gồm $k$ phần tử trong $n$ số $a_1, \dots, a_n$, nên tổng $S$ là một thừa số của $P_k$. Vậy, theo định nghĩa của $H_j^i$, hiển nhiên $B$ là một phần tử của tập hợp $\{H_j^i\},\ i = 1, \dots, N;\ j = 1, 2, \dots, k$ và phần 1 của bổ đề được chứng minh.

Lại xét với thừa số bất kỳ $B = a_{i_1} + \dots + a_{i_{k-1}}$ của $P_{k-1}$. Rõ ràng thừa số $B$ xuất hiện đúng $1$ lần và chỉ xuất hiện trong các tổng $H_j^i$ được xây dựng từ các tổng $S$ được xác định như trên. Nhưng do có $n - (k - 1) = n - k + 1$ số $a_{i_k}$ khác các số $a_{i_1}, a_{i_2}, \dots, a_{i_{k-1}}$ trong $n$ số $a_1, a_2, \dots, a_n$ nên có thể có $(n - k + 1)$ tổng $S$ có dạng trên. Vì thế thừa số $B$ được xuất hiện đúng $(n - k + 1)$ lần trong các tổng $H_j^i,\ i = 1, 2, \dots, N$ và $j = 1, \dots, k$. Bổ đề đã được chứng minh xong.

Trở lại việc chứng minh định lý. Theo bổ đề và với chú ý số thừa số của $P_{k-1}$ là $C_n^{k-1}$ và có hệ thức $k C_n^k = (n - k + 1)C_n^{k-1}$, do đó tập hợp $\{H_j^i\}$ nói trên chỉ chứa các thừa số của $P_{k-1}$, nên ta có:

$$\prod_{i=1}^{N}\left(H_1^i H_2^i \cdots H_k^i\right) = P_{k-1}^{n - k + 1}$$

và theo $(3)$ ta có

$$\left(\frac{k - 1}{k}\right)^{C_n^k} P_k \ge P_{k-1}^{\frac{n - k + 1}{k}}$$

và định lý cũng được chứng minh xong.

---

Từ định lý ta suy ra được mối quan hệ giữa các $P_k,\ k = 1, \dots, n$ với nhau. Chẳng hạn cần so sánh $P_k$ và $P_{k-2}$. Từ $(2)$ suy ra:

$$P_k \ge \left(\frac{k}{k - 1}\right)^{C_n^k} P_{k-1}^{\frac{n - k + 1}{k}} \quad \text{và tương tự ta có:} \quad P_{k-1} \ge \left(\frac{k - 1}{k - 2}\right)^{C_n^{k-1}} P_{k-2}^{\frac{n - k + 2}{k - 1}}.$$

Vậy

$$P_k \ge \left(\frac{k}{k - 1}\right)^{C_n^k} \left(\frac{k - 1}{k - 2}\right)^{\frac{n - k + 1}{k} C_n^{k-1}} P_{k-2}^{\frac{(n - k + 1)(n - k + 2)}{k(k - 1)}}.$$

Do $\dfrac{n - k + 1}{k} C_n^{k-1} = C_n^k$ nên

$$P_k \ge \left(\frac{k}{k - 2}\right)^{C_n^k} P_{k-2}^{\frac{(n - k + 1)(n - k + 2)}{k(k - 1)}}.$$

Tương tự, giữa $P_k$ và $P_{k-3}$ ta có

$$P_k \ge \left(\frac{k}{k - 3}\right)^{C_n^k} P_{k-3}^{\frac{(n - k + 1)(n - k + 2)(n - k + 3)}{k(k - 1)(k - 2)}},$$

... giữa $P_k$ và $P_1$ ta có:

$$P_k \ge k^{C_n^k} P_1^{C_n^k / n}. \qquad (4)$$

Lại so sánh $P_k$ với $P_{k+1}$. Từ $(2)$ thay $k$ bởi $(k + 1)$ và chú ý $\dfrac{k + 1}{n - k} C_n^{k+1} = C_n^k$, ta có

$$\left(\frac{k}{k + 1}\right)^{C_n^k} P_{k+1}^{\frac{k + 1}{n - k}} \ge P_k.$$

Kéo dài quá trình tương tự này, giữa $P_k$ và $P_n$ ta có:

$$\left(\frac{k}{n}\right)^{C_n^k} P_n^{C_n^k} \ge P_k. \qquad (5)$$

Kết hợp $(4)$ với $(5)$ ta thu được kết quả sau:

$$\left(\frac{k}{n}\right)^{C_n^k} P_n^{C_n^k} \ge P_k \ge k^{C_n^k} P_1^{C_n^k / n}.$$

Từ đó ta đi đến:

$$\frac{1}{n} P_n \ge \frac{1}{k} P_k^{1 / C_n^k} \ge P_1^{1/n}$$

hay rõ hơn:

$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \frac{1}{k} P_k^{1 / C_n^k} \ge \sqrt[n]{a_1 a_2 \cdots a_n}. \qquad (6)$$

Do bất đẳng thức Côsi được ứng dụng hiệu quả cho nhiều bài toán nên có vấn đề đặt ra là cần tìm các bất đẳng thức biểu thị mối quan hệ chặt chẽ hơn bất đẳng thức Côsi với hy vọng các bất đẳng thức mới này cho ứng dụng hiệu quả hơn, mạnh hơn so với bất đẳng thức Côsi. Một điều rất thú vị là, từ $(6)$ rõ ràng ta có ngay hai bất đẳng thức:

$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \frac{1}{k} P_k^{1 / C_n^k} \qquad \text{và} \qquad \frac{1}{k} P_k^{1 / C_n^k} \ge \sqrt[n]{a_1 a_2 \cdots a_n}$$

với mọi $k = 1, 2, \dots, n$, biểu thị mối quan hệ chặt chẽ hơn bất đẳng thức Côsi cho $n$ số không âm.
