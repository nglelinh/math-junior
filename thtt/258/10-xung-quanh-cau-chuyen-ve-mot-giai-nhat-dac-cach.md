---
layout: thtt_article
title: "Xung quanh câu chuyện về một giải nhất đặc cách"
slug: "10-xung-quanh-cau-chuyen-ve-mot-giai-nhat-dac-cach"
section: "Chuyên đề toán học"
author: "Đặng Hùng Thắng (ĐHKHTN – ĐHQG Hà Nội)"
issue: 258
month: "12"
year: 1998
magazine_pages: "21–22"
pages: "21–22"
lang: vi
permalink: /thtt/258/10-xung-quanh-cau-chuyen-ve-mot-giai-nhat-dac-cach/
---

Trong bài báo *"Vài mẩu chuyện về thi vô địch toán"* (THTT số 30) có kể câu chuyện sau đây:

> Trong kì thi Olympic Toán lần thứ 9 ở Matxcơva (1946) có bài toán:
> *"Cho dãy Fibonaci $(u_n)_{n=0}^\infty$ với $u_0 = 0, u_1 = 1, u_{n+2} = u_{n+1} + u_n\ (n \ge 0)$. Hỏi rằng trong $10^8 + 1$ số hạng đầu tiên của dãy: $u_0, u_1, \dots, u_{10^8}$ có số nào tận cùng bằng $4$ chữ số $0$ không?"*
>
> Thí sinh E. Balatsơ đã đề ra và tìm cách giải bài toán tổng quát và khó hơn nhiều:
> *"Tìm tất cả các số hạng của dãy có tận cùng bằng $4$ chữ số $0$."*

Để giải bài toán này E. Balatsơ đã phải làm một bài toán nghiên cứu nhỏ về số học nhưng chưa đi đến kết quả cuối cùng. Balatsơ đã tìm ra rằng số hạng đầu tiên của dãy có tận cùng bằng $4$ chữ số $0$ là $u_{7500}$ và chỉ ra quy luật tìm các số hạng có tận cùng bằng $4$ chữ số $0$ tiếp theo. Trong suốt buổi thi Balatsơ chỉ giải có bài toán trên đây mà chưa giải xong và không còn thì giờ để giải $4$ bài toán còn lại. Mặc dầu vậy Hội đồng giám khảo do giáo sư tiến sĩ S.A. Ganperi làm chủ tịch đã đánh giá rất cao năng lực sáng tạo của Balatsơ và quyết định đặc cách trao cho em giải nhất.

Đọc xong câu chuyện này, nếu là người có óc tò mò toán học hẳn bạn sẽ đặt ra hai câu hỏi sau:

1. Nếu số hạng đầu tiên của dãy có tận cùng $4$ chữ số $0$ là $u_{7500}$ thì tại sao trong đề bài lại hỏi: *"Trong số $10^8 + 1$ số hạng đầu tiên của dãy…"* mà không hỏi: *"Trong số $10^5 + 1$ hay $7502$ số hạng đầu tiên của dãy…"*? Con số $10^8 + 1$ ở đây có vai trò gì trong bài toán?
2. Balatsơ đã tìm ra số hạng đầu tiên của dãy có tận cùng bằng $4$ chữ số $0$ bằng cách nào?

## Về câu hỏi thứ nhất

Dụng ý của người ra đề chỉ muốn kiểm tra khả năng vận dụng sáng tạo nguyên lí Đirichlê.

Giả sử $u_n \equiv r_n \pmod{10^4}$ ở đó $0 \le r_n < 10^4$. Xét dãy $(r_0, r_1), (r_1, r_2), \dots, (r_{10^8}, r_{10^8 + 1})$ gồm $10^8 + 1$ cặp số $(r_i, r_{i+1})$. Vì chỉ có $10^8$ cặp số $(a, b)$ khác nhau với $0 \le a < 10^4$, $0 \le b < 10^4$ nên theo nguyên lí Đirichlê phải tồn tại hai cặp $(r_i, r_{i+1})$ và $(r_j, r_{j+1})$ ($0 \le i < j \le 10^8$) trùng nhau, nghĩa là $r_i = r_j$, $r_{i+1} = r_{j+1}$. Suy ra $r_{i-1} = r_{j-1}\dots$ cứ tiếp tục như vậy sẽ có $r_0 = r_{j-i}$ hay $u_{j-i} \equiv 0 \pmod{10^4}$. Ta có $0 < j - i \le 10^8$. Vậy trong dãy $(u_0, u_1, \dots, u_{10^8})$ có tồn tại số tận cùng bằng $4$ chữ số $0$.

## Về câu hỏi thứ hai

Không rõ Balatsơ đã chứng minh số $u_{7500}$ là số hạng đầu tiên của dãy có tận cùng bằng $4$ chữ số $0$ như thế nào. Trong bài báo này tôi muốn trình bày với các bạn lời giải bài toán tổng quát hơn bài toán của Balatsơ.

**Bài toán.** *"Cho trước số nguyên dương $k$. Hãy tìm tất cả $n \in \mathbb{N}^*$ để $u_n$ có tận cùng $k$ chữ số $0$."*

**Đáp số của bài toán này là:**
- Với $k = 1 \Leftrightarrow n$ chia hết cho $15$.
- Với $k = 2 \Leftrightarrow n$ chia hết cho $150$.
- Với $k \ge 3 \Leftrightarrow n$ chia hết cho $\dfrac{3 \cdot 10^k}{4}$.
  *(Với $k = 4 \Leftrightarrow n \mathrel{\vdots} \dfrac{3 \cdot 10^4}{4} = 7500$.)*

### Lời giải

**Bước 1.** Ta chứng minh $u_n \mathrel{\vdots} 5^k$ khi và chỉ khi $n \mathrel{\vdots} 5^k$.

*Chứng minh.* Ta biết rằng công thức tổng quát của $u_n$ là:
$$u_n = \frac{x_1^n - x_2^n}{\sqrt{5}}, \qquad \text{ở đó } x_1 = \frac{1 + \sqrt{5}}{2},\quad x_2 = \frac{1 - \sqrt{5}}{2}.$$

Ta hãy chứng minh:
$$u_{5n} = 5 u_n q_n \quad \text{ở đó } q_n \text{ không chia hết cho } 5. \quad (1)$$

Thật vậy, $\sqrt{5}\,u_{5n} = x_1^{5n} - x_2^{5n}$. Đặt $a = x_1^n$, $b = x_2^n$, ta có:
$$\sqrt{5}\,u_{5n} = (a - b)\big(a^4 + ab(a^2 + b^2) + a^2 b^2 + b^4\big). \quad (2)$$

Chú ý rằng $ab = (-1)^n$, nên:
$$a^2 + b^2 = (a - b)^2 + 2ab = 5u_n^2 + 2(-1)^n,$$
$$a^4 + b^4 = (a^2 + b^2)^2 - 2a^2 b^2 = \left[5u_n^2 + 2(-1)^n\right]^2 - 2 = 25u_n^4 + 20(-1)^n u_n^2 + 2. \quad (3)$$

Thay $(3)$ vào $(2)$ ta được:
$$u_{5n} = 5u_n\left[5u_n^4 + 5u_n^2(-1)^n + 1\right] = 5u_n q_n \quad \text{với } q_n \not\vdots\ 5.$$

Bây giờ giả sử $n = 5^s t$ với $(t, 5) = 1$. Khi đó từ $(1)$ suy ra:
$$u_n = 5^s u_t A_n \quad \text{ở đó } A_n \not\vdots\ 5.$$
Dễ thấy nếu $t \not\vdots\ 5$ thì $u_t \not\vdots\ 5$. Vậy $u_n \mathrel{\vdots} 5^k \Leftrightarrow s \ge k \Leftrightarrow n \mathrel{\vdots} 5^k$.

**Bước 2.** $u_n \mathrel{\vdots} 2^k$ khi và chỉ khi:
- với $k = 1 \Leftrightarrow n \mathrel{\vdots} 3$;
- với $k = 2 \Leftrightarrow n \mathrel{\vdots} 6$;
- với $k \ge 3 \Leftrightarrow n \mathrel{\vdots} 3 \cdot 2^{k-2}$.

*Chứng minh.* Trường hợp $k = 1, k = 2$ dễ dàng kiểm tra. Xét $k \ge 3$. Ta có:
$$u_{2n} = \left(\frac{x_1^n - x_2^n}{\sqrt{5}}\right)(x_1^n + x_2^n) = u_n l_n, \quad (4)$$
ở đó $l_n = x_1^n + x_2^n$.

Dãy $(l_n)$ thỏa mãn hệ thức truy hồi $l_0 = 2, l_1 = 1, l_{n+2} = l_{n+1} + l_n$.

Dễ thấy:
$$\begin{cases}
l_n \text{ lẻ} \Leftrightarrow n \not\vdots\ 3, \\
l_n \equiv 2 \pmod{4} \Leftrightarrow n \mathrel{\vdots} 6.
\end{cases} \quad (5)$$

Giả sử $u_n \mathrel{\vdots} 2^k$, $n = 2^s t$ ($t$ lẻ). Vì $k \ge 3$ suy ra $u_n \mathrel{\vdots} 8$. Dãy các số dư của $u_n$ khi chia cho $8$ là:
$$0, 1, 1, 2, 3, 5, 0, 5, 5, 2, 7, 1, 0, 1, \dots$$
Đó là dãy tuần hoàn chu kì $12$. Quan sát dãy đó ta suy ra:
$$u_n \mathrel{\vdots} 8 \Leftrightarrow n \mathrel{\vdots} 6 \Rightarrow t \mathrel{\vdots} 3,\ s \ge 1.$$

Từ $(4)$ ta có:
$$u_n = u_{2t} l_{2t} l_{4t} l_{8t} \cdots l_{2^{s-1}t}.$$
Vì $t \mathrel{\vdots} 3$ nên từ $(5)$ suy ra $l_{2t}, l_{4t}, \dots, l_{2^{s-1}t}$ chỉ chia hết cho $2$ mà không chia hết cho $4$. Do đó:
$$u_n = u_{2t} \cdot 2^{s-1} A_n, \quad A_n \text{ lẻ.} \quad (6)$$

Tiếp theo ta cần khảo sát $u_{2t}$. Quan sát dãy các số dư của $u_n$ khi chia cho $16$ là:
$$0, 1, 1, 2, 3, 5, 8, 13, 5, 2, 7, 9, 0, 9, 9, 2, 11, 13, 8, 5, 13, 2, 15, 1, 0, 1, \dots$$
ta thấy đó là dãy tuần hoàn chu kì $24$. Từ đó ta thấy với $t$ lẻ, $t \mathrel{\vdots} 3$ thì $u_{2t} \equiv 8 \pmod{16}$.

Vậy từ $(6)$ ta suy ra:
$$u_n = 2^{s+2} B_n, \quad B_n \text{ lẻ.} \quad (7)$$

Vì $u_n \mathrel{\vdots} 2^k \Leftrightarrow s + 2 \ge k \Rightarrow s \ge k - 2$. Mà $t \mathrel{\vdots} 3 \Rightarrow n \mathrel{\vdots} 3 \cdot 2^{k-2}$.

Đảo lại, nếu $n \mathrel{\vdots} 3 \cdot 2^{k-2}$ thì $n = 2^s t$ với $s \ge k - 2$, $t$ lẻ, $t \mathrel{\vdots} 3$. Do đó ta có $(7)$. Vậy $u_n \mathrel{\vdots} 2^k$.

Kết hợp Bước 1 và Bước 2 ta có đáp số của bài toán.
