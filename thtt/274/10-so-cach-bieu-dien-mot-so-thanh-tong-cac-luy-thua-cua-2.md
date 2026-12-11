---
layout: thtt_article
title: "Số cách biểu diễn một số thành tổng các lũy thừa của 2"
slug: "10-so-cach-bieu-dien-mot-so-thanh-tong-cac-luy-thua-cua-2"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Trọng Tuấn (GV THPT Hùng Vương, Plâyku, Gia Lai)"
issue: 274
month: "04"
year: 2000
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/274/10-so-cach-bieu-dien-mot-so-thanh-tong-cac-luy-thua-cua-2/
---

Trong kì thi Olympic toán quốc tế lần thứ 38 (1997) có bài toán sau:

*Với mỗi số nguyên dương $n$, gọi $f(n)$ là số tất cả các cách biểu diễn $n$ thành tổng những lũy thừa của $2$ với số mũ nguyên không âm. Hai cách biểu diễn chỉ khác nhau bởi thứ tự các số hạng được xem là đồng nhất.*

*Ví dụ $f(4) = 4$ vì có $4$ cách biểu diễn:*
$$4 = 2 + 2 = 2 + 1 + 1 = 1 + 1 + 1 + 1.$$

*Chứng minh rằng: $2^{n^2/4} < f(2^n) < 2^{n^2/2}$ với mọi $n \ge 3$.*

Một cách chứng minh trực tiếp bài toán là biểu diễn $2^n$ trong hệ cơ số $2$.

Bài viết này xét vấn đề tổng quát hơn: trình bày một số tính chất của hàm $f(n)$ nêu trên với $n \in \mathbb{N}^*$.

**Mệnh đề 1.** *$f(n) \le f(n + 1)$, nghĩa là $f(n)$ là hàm không giảm.*

Thực vậy, nếu cộng $1$ vào mỗi cách biểu diễn của $n$ ta được một cách biểu diễn của $n + 1$, do đó $f(n) \le f(n + 1)$.

**Mệnh đề 2.** *$f(2n + 1) = f(2n) = f(2n - 1) + f(n) = f(2n - 2) + f(n)$ với mọi $n \ge 2$.*

- Xét một cách biểu diễn bất kì của số $2n + 1$. Vì $2n + 1$ lẻ nên trong cách biểu diễn này số hạng $1$ phải xuất hiện một số lẻ lần, nếu bỏ số hạng $1$ đi ta có cách biểu diễn của số $2n$. Từ đó $f(2n + 1) \le f(2n)$. Kết hợp với Mệnh đề (MĐ) 1 suy ra $f(2n + 1) = f(2n)$.

- Vì $f(2n - 1) = f(2n - 2)$ nên để chứng minh MĐ2 chỉ cần chứng tỏ $f(2n) = f(2n - 2) + f(n)$.

Gọi $A, B, C$ theo thứ tự là tập hợp các cách biểu diễn của số $2n$, của số $2n - 2$, của số $n$. Gọi $A_1$ và $A_2$ lần lượt là tập hợp các cách biểu diễn của số $2n$ có chứa số $1$ và không chứa số $1$. Gọi $d(A)$ là số phần tử của tập hợp $A$. Rõ ràng: $A = A_1 \cup A_2$, $A_1 \cap A_2 = \varnothing$ nên $d(A) = d(A_1) + d(A_2)$. Để ý rằng với mỗi cách biểu diễn $s$ của $2n$ ($s \in A_1$) thì số $1$ xuất hiện một số chẵn lần (vì $2n$ chẵn). Nếu trong cách biểu diễn $s$ đó ta bỏ đi hai số hạng $1$ thì được một cách biểu diễn $t$ của $2n - 2$ ($t \in B$). Ngược lại, với mỗi cách biểu diễn $t$ của $2n - 2$ nếu thêm vào $2$ số hạng $1$ thì được cách biểu diễn $s$ của $2n$. Vậy ta có song ánh từ $A_1$ tới $B$, do đó $d(A_1) = d(B)$.

Mặt khác gọi $u$ là một cách biểu diễn bất kì của $2n$ mà không chứa số hạng $1$ ($u \in A_2$) thì các số hạng trong $u$ đều là lũy thừa của $2$, chẳng hạn:
$$2n = 2^{a_1} + 2^{a_2} + \dots + 2^{a_m} \quad \text{với } a_1, a_2, \dots, a_m \ge 1,$$
lúc đó
$$n = 2^{a_1 - 1} + 2^{a_2 - 1} + \dots + 2^{a_m - 1},$$
đây chính là một cách biểu diễn $v$ của $n$ ($v \in C$). Ngược lại, với mỗi cách biểu diễn $v$ của $n$ nếu nhân mỗi số hạng với $2$ thì được cách biểu diễn $u$ của $2n$. Vậy ta có song ánh từ $A_2$ tới $C$ do đó $d(A_2) = d(C)$. Kết quả là $d(A) = d(A_1) + d(A_2) = d(B) + d(C)$ hay $f(2n) = f(2n - 2) + f(n)$. Đpcm.

Dựa vào các MĐ trên có thể dễ dàng tính được dãy $f(n)$ như sau: $f(1) = 1$, $f(3) = f(2) = 2$, $f(5) = f(4) = f(2) + f(2) = 4$, $f(7) = f(6) = f(4) + f(3) = 6$, $f(9) = f(8) = f(6) + f(4) = 10, \dots$

**Mệnh đề 3.** *$f(2n) = 2 + f(2) + f(3) + \dots + f(n)$ với mọi $n \ge 2$.*

Thực vậy, theo MĐ 2 có $f(2n) = f(n) + f(2(n - 1)) = f(n) + f(n - 1) + f(2(n - 2)) = \dots = f(n) + f(n - 1) + \dots + f(3) + f(2) + 2$.

**Mệnh đề 4.** *$f(2n) \le n f(n)$ với mọi $n \ge 2$.*

Chứng minh dựa vào MĐ3 và MĐ1. Đẳng thức chỉ xảy ra với $n = 2, 3$.

**Mệnh đề 5.** *$f(2^n) < 2^{n^2/2}$ với mọi $n \ge 3$.*

Chứng minh bằng phương pháp quy nạp và sử dụng MĐ4.

**Mệnh đề 6.** *$f(4n) > 2n f(n)$ với mọi $n \ge 2$.*

*Chứng minh:* Với $n = 2$ thử thấy đúng. Xét $n \ge 3$. Trước hết ta chứng tỏ rằng:
$$f(n - k) + f(n + k + 1) \le f(n - k - 1) + f(n + k + 2) \quad \text{với } 0 \le k \le n - 2. \qquad (*)$$
Ta xét $2$ trường hợp sau:

a) $n - k = 2a + 1$ với $a \ge 1$. Từ MĐ2 có:
$$f(n - k) = f(2a + 1) = f(2a) = f(n - k - 1),$$
$$f(n + k + 1) = f(2a + 2k + 2) = f(2a + 2k + 3) = f(n + k + 2)$$
nên $(*)$ đúng.

b) $n - k = 2a$ với $a \ge 1$. Từ MĐ2 có:
$$\begin{aligned}
f(n + k + 2) - f(n + k + 1) &= f(2a + 2k + 2) - f(2a + 2k + 1) \\
&= f(2a + 2k + 2) - f(2a + 2k) = f(a + k + 1). \qquad (1)
\end{aligned}$$
$$f(n - k) - f(n - k - 1) = f(2a) - f(2a - 1).$$
Vế phải đẳng thức này bằng $f(2a) - f(2a - 2) = f(a)$ với $a \ge 2$, và bằng $f(2) - f(1) = f(1) = f(a)$ với $a = 1$. Do đó
$$f(n - k) - f(n - k - 1) = f(a) \quad \text{với mọi } a \ge 1. \qquad (2)$$

Theo MĐ1 thì $f(a + k + 1) \ge f(a)$ nên từ $(1), (2)$ có
$$f(n + k + 2) - f(n + k + 1) \ge f(n - k) - f(n - k - 1) \iff (*).$$

Cho $k$ thay đổi từ $0$ đến $n - 2$ ta được:
$$2f(n) \le f(n) + f(n + 1) \le f(n - 1) + f(n + 2) \le \dots \le f(2) + f(2n - 1).$$

Suy ra
$$f(4n) = 2 + f(2n) + \sum_{k=0}^{n-2} \big(f(n - k) + f(n + k + 1)\big) \ge 2n f(n).$$

*(Chú ý: do $f(2n) > f(n)$ và $2 > 0$, bất đẳng thức trên thực chất là chặt: $f(4n) > 2n f(n)$.)*

**Mệnh đề 7.** *$f(2^n) > 2^{n^2/4}$ với mọi $n \ge 3$.*

Chứng minh bằng quy nạp và sử dụng MĐ6.

Các bạn cũng có thể đánh giá $f(2^n)$ chặt chẽ hơn, chẳng hạn:
$$f(2^n) \ge 2^{(n+3)^2/4} \quad \text{hoặc} \quad f(2^n) \ge 2^{(n-2)^2/3} \quad \text{và} \quad f(2^n) \le n + 2^{n(n-1)/2}.$$
