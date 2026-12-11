---
layout: thtt_article
title: "Lời giải các bài toán thi chọn học sinh giỏi quốc gia THPT môn Toán năm 2004 — Bảng A (tiếp theo kì trước)"
slug: "06-loi-giai-thi-chon-hsg-quoc-gia-thpt-2004-bang-a"
section: "Thi học sinh giỏi Quốc gia"
author: "Nguyễn Khắc Minh (Cục Khảo thí và Kiểm định CLGD – Bộ GD&ĐT)"
issue: 331
month: "01"
year: 2005
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/331/06-loi-giai-thi-chon-hsg-quoc-gia-thpt-2004-bang-a/
---

## Bài 5

*Xét các số thực dương $x, y, z$ thỏa mãn điều kiện:*

$$(x + y + z)^3 = 32xyz$$

*Hãy tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức*

$$P = \frac{x^4 + y^4 + z^4}{(x + y + z)^4}$$

**Lời giải.** Nhận xét rằng với $\alpha$ là một số thực dương tùy ý, ta luôn có

$$P(x, y, z) = P(\alpha x, \alpha y, \alpha z)$$

và nếu $x, y, z$ thỏa mãn điều kiện của đề bài thì $\alpha x, \alpha y, \alpha z$ cũng thỏa mãn các điều kiện đó. Vì thế, không mất tổng quát, có thể giả sử $x + y + z = 4$. Khi đó, kết hợp với điều kiện của đề bài, ta được $xyz = 2$. Bài toán trở thành:

*"Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức*

$$P = \frac{1}{256}(x^4 + y^4 + z^4)$$

*khi các biến số dương $x, y, z$ thay đổi sao cho $x + y + z = 4$ và $xyz = 2$."*

Đặt $Q = x^4 + y^4 + z^4$ và $t = xy + yz + zx$, ta có:

$$Q = (x^2 + y^2 + z^2)^2 - 2(x^2y^2 + y^2z^2 + z^2x^2)$$
$$= (4^2 - 2t)^2 - 2[t^2 - 2xyz(x + y + z)]$$
$$= 2t^2 - 64t + 4^4 + 32 = 2(t^2 - 32t + 144) \qquad (1)$$

Từ các điều kiện đối với $x, y, z$ ta được:

$$y + z = 4 - x \quad \text{và} \quad yz = \frac{2}{x} \qquad (2)$$

Do đó:

$$t = x(4 - x) + \frac{2}{x} \qquad (3)$$

Áp dụng bất đẳng thức Cô-si cho $2$ số dương $y, z$, từ (2) ta được:

$$(4 - x)^2 \ge \frac{8}{x} \Leftrightarrow x^3 - 8x^2 + 16x - 8 \ge 0 \Leftrightarrow (x - 2)(x^2 - 6x + 4) \ge 0$$
$$\Leftrightarrow 3 - \sqrt{5} \le x \le 2 \qquad (\text{do } x \in (0; 4))$$

Xét hàm số $t$, được xác định ở (3), trên đoạn $[3 - \sqrt{5}; 2]$, ta có

$$t'(x) = \frac{-2(x - 1)(x^2 - x - 1)}{x^2}$$

Từ việc xét dấu của $t'(x)$ trên $[3 - \sqrt{5}; 2]$, ta được:

$$5 \le t \le \frac{5\sqrt{5} - 1}{2}$$

Vì hàm số $f(t) = t^2 - 32t + 144$ nghịch biến trên khoảng $(0; 16)$ và vì $\left[5; \dfrac{5\sqrt{5} - 1}{2}\right] \subset (0; 16)$, nên trên đoạn $\left[5; \dfrac{5\sqrt{5} - 1}{2}\right]$ ta có:

$$\min f(t) = f\!\left(\frac{5\sqrt{5} - 1}{2}\right) = \frac{383 - 165\sqrt{5}}{2}; \qquad \max f(t) = f(5) = 9$$

Kết hợp với (1), ta được:

$$\min Q = 383 - 165\sqrt{5} \quad \text{và} \quad \max Q = 18$$

Vì vậy:

- $\min P = \dfrac{383 - 165\sqrt{5}}{256}$, đạt được chẳng hạn khi $x = 3 - \sqrt{5}$, $y = z = \dfrac{1 + \sqrt{5}}{2}$.
- $\max P = \dfrac{9}{128}$, đạt được chẳng hạn khi $x = 2$, $y = z = 1$.

**Chú ý:**

1. Đối với bài làm theo phương pháp trên, yêu cầu thí sinh trình bày bảng biến thiên của hàm số $t(x)$.
2. Ngoài phương pháp giải tích được trình bày trong lời giải trên, còn có thể tìm ra đánh giá cho $t = xy + yz + zx$ bằng phương pháp đại số như sau:

"Từ đánh giá của $x$, do tính đối xứng đối với $x, y, z$ của các hệ thức $x + y + z = 4$ và $xyz = 2$, suy ra:

$$3 - \sqrt{5} \le y \le 2 \quad \text{và} \quad 3 - \sqrt{5} \le z \le 2$$

Do đó:

$$(x - 2)(y - 2)(z - 2) \le 0 \qquad (4)$$
$$\text{và } (x - (3 - \sqrt{5}))(y - (3 - \sqrt{5}))(z - (3 - \sqrt{5})) \ge 0 \qquad (5)$$

Ta có hệ (4) và (5) tương đương với:

$$\begin{cases} xyz - 2t + 4(x + y + z) - 8 \le 0 \\ xyz - (3 - \sqrt{5})t + (3 - \sqrt{5})^2(x + y + z) - (3 - \sqrt{5})^3 \ge 0 \end{cases}$$
$$\Leftrightarrow \begin{cases} 10 - 2t \le 0 \\ 8\sqrt{5} - 14 - (3 - \sqrt{5})t \ge 0 \end{cases} \Leftrightarrow 5 \le t \le \frac{5\sqrt{5} - 1}{2}\text{."}$$

## Bài 6

*Với mỗi số nguyên dương $n$, kí hiệu $S(n)$ là tổng tất cả các chữ số trong biểu diễn thập phân của $n$.*

*Xét các số nguyên dương $m$ là bội của $2003$. Hãy tìm giá trị nhỏ nhất của $S(m)$.*

**Lời giải.** Ta có các Nhận xét sau:

**Nhận xét 1:** $1001$ là số nguyên dương nhỏ nhất trong số các số nguyên dương $m$ mà $10^m \equiv 1 \pmod{2003}$.

*Chứng minh:* Ta có $1001 = 7 \times 11 \times 13$. Suy ra, tất cả các ước dương của $1001$ là: $1, 7, 11, 13, 77, 91, 143, 1001$.

Bằng cách kiểm tra trực tiếp, ta có:

$$10^1 \equiv 10 \pmod{2003}, \quad 10^7 \equiv 1024 \pmod{2003}, \quad 10^{11} \equiv 664 \pmod{2003}$$
$$10^{13} \equiv 301 \pmod{2003}, \quad 10^{77} \equiv 1916 \pmod{2003}, \quad 10^{91} \equiv 523 \pmod{2003}$$
$$10^{143} \equiv 485 \pmod{2003} \quad \text{và} \quad 10^{1001} \equiv 1 \pmod{2003}$$

Gọi $h$ là số nguyên dương nhỏ nhất mà $10^h \equiv 1 \pmod{2003}$.

Vì $10^{1001} \equiv 1 \pmod{2003}$ nên suy ra $h$ là một ước dương của $1001$. Kết hợp điều này với các kết quả kiểm tra ở trên, ta được $h = 1001$.

**Nhận xét 2:** Không tồn tại bội dương của $2003$ có dạng $10^k + 1$, $k \in \mathbb{N}^*$.

*Chứng minh:* Giả sử ngược lại, tồn tại $k \in \mathbb{N}^*$ mà $10^k + 1 \equiv 0 \pmod{2003}$. Khi đó, ta có $10^{2k} \equiv 1 \pmod{2003}$. Kết hợp với Nhận xét 1, suy ra $2k \;\vdots\; 1001$. Mà $(2, 1001) = 1$ nên $k \;\vdots\; 1001$. Dẫn đến $10^k \equiv 1 \pmod{2003}$, mâu thuẫn với giả thiết ở trên. Từ đó ta được điều cần chứng minh.

**Nhận xét 3:** Tồn tại bội dương của $2003$ có dạng $10^k + 10^h + 1$, $k, h \in \mathbb{N}^*$.

*Chứng minh:* Xét $2002$ số tự nhiên $a_1, a_2, \dots, a_{1001}, b_1, b_2, \dots, b_{1001}$, với $a_i$ và $b_i$, $i = 1, 2, \dots, 1001$, tương ứng là số dư trong phép chia $10^i$ và $-10^i - 1$ cho $2003$.

Ta có:

- $a_i \ne 0$ và $b_i \ne 2002$ $\forall i = 1, 2, \dots, 1001$;
- $a_i \ne 2002$ và $b_i \ne 0$ $\forall i = 1, 2, \dots, 1001$ (do Nhận xét 2).

Như thế $a_i, b_i \in [1; 2001]$ $\forall i = 1, 2, \dots, 1001$. Do đó, theo nguyên lí Dirichlet, trong $2002$ số $a_i, b_i$ phải có hai số bằng nhau.

Hơn nữa, lại có: $a_i \ne a_j$ và $b_i \ne b_j$ với mọi $1 \le i < j \le 1001$; vì nếu tồn tại $1 \le i < j \le 1001$ sao cho $a_i = a_j$ hoặc $b_i = b_j$ thì $1 \le j - i \le 1000$ và $10^j - 10^i \equiv 10^i(10^{j-i} - 1) \equiv 0 \pmod{2003}$, hay $10^{j-i} \equiv 1 \pmod{2003}$, trái với Nhận xét 1.

Từ các kết quả trên suy ra tồn tại các số nguyên $k, h \in [1; 1001]$ sao cho $a_k = b_h$, hay $10^k + 10^h + 1 \equiv 0 \pmod{2003}$. Nhận xét 3 được chứng minh.

- Xét một bội dương $m$ tùy ý của $2003$. Dễ thấy, $m$ không có dạng $10^k$ và $2 \cdot 10^k$, $k \in \mathbb{N}^*$. Kết hợp với Nhận xét 2 suy ra $S(m) \ge 3$.
- Với $k, h \in \mathbb{N}^*$, hiển nhiên có $S(10^k + 10^h + 1) = 3$. Vì thế, theo Nhận xét 3, tồn tại một bội dương $m_0$ của $2003$ mà $S(m_0) = 3$.

Vậy $\min S(m) = 3$.

**Chú ý:** Để chứng minh *Nhận xét 2*, không nhất thiết phải sử dụng *Nhận xét 1*. Chẳng hạn, có thể chứng minh *Nhận xét 2* như sau:

*"Giả sử ngược lại, tồn tại $k \in \mathbb{N}^*$ sao cho $10^k \equiv -1 \pmod{2003}$. Khi đó, do $2^{10} = 1024 \equiv 10^7 \pmod{2003}$ nên $2^{10k} \equiv -1 \pmod{2003}$. Suy ra $2^{10k \cdot 1001} \equiv -1 \pmod{2003}$ hay $(2^{2002})^{5k} \equiv -1 \pmod{2003}$.*

*Tuy nhiên, theo Định lí nhỏ Phec-ma ta có $2^{2002} \equiv 1 \pmod{2003}$. Suy ra $(2^{2002})^{5k} \equiv 1 \pmod{2003}$. Mâu thuẫn nhận được cho ta điều cần chứng minh."*
