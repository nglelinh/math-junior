---
layout: thtt_article
title: "Lời giải các bài toán thi chọn học sinh giỏi quốc gia môn Toán lớp 12 THPT năm học 1999–2000 (Bảng A)"
slug: "08-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-1999-2000-bang-a"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh (Vụ Trung học Phổ thông)"
issue: 284
month: "02"
year: 2001
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/284/08-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-1999-2000-bang-a/
---

**Bài 1.** *Cho $c$ là một số thực dương. Dãy số $\{x_n\}$, $n = 0, 1, 2, \dots$, được xây dựng theo cách sau:*
$$x_{n+1} = \sqrt{c - \sqrt{c + x_n}} \quad (n = 0, 1, 2, \dots)$$
*nếu các biểu thức dưới căn là không âm. Tìm tất cả các giá trị của $c$ để với mọi giá trị ban đầu $x_0 \in (0, c)$ dãy $\{x_n\}$ được xác định với mọi giá trị $n$ và tồn tại giới hạn hữu hạn $\lim x_n$ khi $n \to \infty$.*

**Lời giải.** Ta có:
$$\exists x_1\;\forall x_0 \in (0, c) \iff c \ge \sqrt{c + x_0}\;\forall x_0 \in (0, c) \iff c(c - 1) \ge x_0\;\forall x_0 \in (0, c) \implies c(c - 1) \ge c \iff c \ge 2 \quad (\text{do } c > 0).$$

Như vậy, dãy $\{x_n\}$ được xác định $\forall n \in \mathbb{N}$ và tồn tại giới hạn hữu hạn $\lim x_n$ chỉ khi $c \ge 2$. Ngược lại, như đã trình bày trong lời giải Bài 1 Bảng B (TH&TT số 283, tháng 1 năm 2001), ta chứng minh được rằng khi $c \ge 2$ thì dãy $\{x_n\}$ được xác định $\forall n \in \mathbb{N}$ và hội tụ. Vậy tất cả các giá trị $c$ cần tìm là $c \ge 2$.

*Chú ý:* Với giả thiết $c \ge 2$, có thể chứng minh trực tiếp bằng định nghĩa giới hạn. Gọi $a$ là nghiệm dương của phương trình $x^2 + x + 1 = c$, ta có:
$$|x_{n+1} - a| = \left|\sqrt{c - \sqrt{c + x_n}} - a\right| = \frac{\left|c - \sqrt{c + x_n} - a^2\right|}{\sqrt{c - \sqrt{c + x_n}} + a} \le \frac{\left|a + 1 - \sqrt{c + x_n}\right|}{a} = \frac{|(a + 1)^2 - c - x_n|}{a(a + 1 + \sqrt{c + x_n})} \le \frac{|x_n - a|}{a^2 + a + a\sqrt{c}} = \frac{|x_n - a|}{c - 1 + a\sqrt{c}}. \qquad (1)$$

Vì $c - 1 + a\sqrt{c} \ge 1 + a\sqrt{c} > 1$ nên từ (1) suy ra $\lim x_n = a$.

---

**Bài 2.** *Trên mặt phẳng cho trước hai đường tròn $(O_1, r_1)$ và $(O_2, r_2)$. Trên đường tròn $(O_1, r_1)$ lấy một điểm $M_1$ và trên đường tròn $(O_2, r_2)$ lấy một điểm $M_2$ sao cho đường thẳng $O_1 M_1$ cắt đường thẳng $O_2 M_2$ tại một điểm $Q$. Cho $M_1$ chuyển động trên đường tròn $(O_1, r_1)$, $M_2$ chuyển động trên đường tròn $(O_2, r_2)$, cùng theo chiều kim đồng hồ và với vận tốc góc như nhau.*
1) *Tìm quỹ tích trung điểm đoạn thẳng $M_1 M_2$.*
2) *Chứng minh rằng đường tròn ngoại tiếp tam giác $M_1 Q M_2$ luôn đi qua một điểm cố định.*

**Lời giải.** Xem lời giải Bài 2 Bảng B (TH&TT số 283, tháng 1 năm 2001).

---

**Bài 3.** *Cho đa thức $P(x) = x^3 + 153x^2 - 111x + 38$.*
1) *Chứng minh rằng trong đoạn $[1; 3^{2000}]$ tồn tại ít nhất $9$ số nguyên dương $a$ sao cho $P(a)$ chia hết cho $3^{2000}$.*
2) *Hỏi trong đoạn $[1; 3^{2000}]$ có tất cả bao nhiêu số nguyên dương $a$ mà $P(a)$ chia hết cho $3^{2000}$?*

**Lời giải.** Trước hết ta thiết lập hai bổ đề:

- **Bổ đề 1.** Với $a, n \in \mathbb{N}^*$, $n \ge 5$, $a \equiv 1 \pmod 9$ và $\alpha = a + 3^{n-2}b$ ($b \in \mathbb{Z}$) ta luôn có $P(\alpha) \equiv P(a) + 3^n bh \pmod{3^{n+1}}$ với $h \in \mathbb{Z}$ và $(h, 3) = 1$. *(Chứng minh tương tự Bài 3 Bảng B, THTT số 283.)*
- **Bổ đề 2.** $\forall n \ge 5,\; \exists a_n \equiv 1 \pmod 9$ sao cho $P(a_n) \equiv 0 \pmod{3^n}$. *(Với $n = 5$ có $a_5 = 19$, quy nạp tương tự Bài 3 Bảng B.)*

1) Theo Bổ đề 2, $\exists m \equiv 1 \pmod 9$ sao cho $P(m) \equiv 0 \pmod{3^{2000}}$. Xét $a_t = m + 3^{1998} t$. Theo Bổ đề 1, $P(a_t) \equiv P(m) + 3^{2000} ht \pmod{3^{2001}} \implies P(a_t) \equiv P(m) \equiv 0 \pmod{3^{2000}}$. Hơn nữa $a_t \equiv a_s \pmod{3^{2000}} \iff t \equiv s \pmod 9$, nên $a_0, a_1, \dots, a_8$ cho $9$ số nguyên dương phân biệt theo $\bmod 3^{2000}$ thuộc $[1; 3^{2000}]$ mà $P(a) \vdots 3^{2000}$.

2) Ta chứng minh thêm:

**Bổ đề 3.** Cho $n \in \mathbb{N}^*$, $n \ge 5$. Nếu $a$ và $a'$ là hai nghiệm của phương trình $P(x) \equiv 0 \pmod{3^n}$ thì $a \equiv a' \pmod{3^{n-2}}$.

*Chứng minh:* Với $n = 5$, các nghiệm của $P(x) \equiv 0 \pmod{3^5}$ là $19, 46, 73, 100, 127, 154, 187, 208, 235$ *(kiểm tra trực tiếp tất cả đều đồng dư với nhau theo $\bmod 3^3$)*. Giả sử đúng với $n = k \ge 5$. Xét $a, a'$ là hai nghiệm của $P(x) \equiv 0 \pmod{3^{k+1}}$, suy ra $a' = a + 3^{k-2} b$. Do $P(a) \equiv 0 \pmod{3^5}$ nên $a \equiv 1 \pmod 9$. Theo Bổ đề 1, $P(a') \equiv P(a) + 3^k bh \pmod{3^{k+1}}$ với $(h, 3) = 1$, kéo theo $bh \equiv 0 \pmod 3 \implies b \equiv 0 \pmod 3 \implies a' \equiv a \pmod{3^{k-1}}$. Theo quy nạp, Bổ đề 3 đúng.

Trở lại bài toán: nếu $x_0$ là nghiệm của $P(x) \equiv 0 \pmod{3^{2000}}$ thì theo Bổ đề 3, $x_0 = m + 3^{1998} k$ ($k \in \mathbb{Z}$). Chọn $t \in \{0, 1, \dots, 8\}$ sao cho $t \equiv k \pmod 9$ thì $x_0 \equiv a_t \pmod{3^{2000}}$. Vậy trong đoạn $[1; 3^{2000}]$ có **tất cả $9$ số nguyên dương $a$** thỏa mãn $P(a) \equiv 0 \pmod{3^{2000}}$.

---

**Bài 4.** *Cho trước góc $\alpha$ với $0 < \alpha < \pi$.*
1) *Chứng minh rằng tồn tại duy nhất một tam thức bậc hai dạng $f(x) = x^2 + ax + b$ ($a, b$ thực) sao cho với mọi $n > 2$, đa thức $P_n(x) = x^n \sin\alpha - x\sin(n\alpha) + \sin(n - 1)\alpha$ chia hết cho $f(x)$.*
2) *Chứng minh rằng không tồn tại nhị thức bậc nhất dạng $g(x) = x + c$ ($c$ thực) sao cho với mọi $n > 2$, đa thức $P_n(x)$ chia hết cho $g(x)$.*

**Lời giải.**
1) Ta có $P_3(x) = x^3 \sin\alpha - x\sin 3\alpha + \sin 2\alpha = (x + 2\cos\alpha)(x^2 - 2x\cos\alpha + 1)\sin\alpha$ (2). Vì tam thức $f(x) = x^2 - 2x\cos\alpha + 1$ không có nghiệm thực nên $f(x)$ là tam thức bậc hai dạng $x^2 + ax + b$ duy nhất mà $P_3(x) \vdots f(x)$ (3). Tương tự lời giải Bài 4 Bảng B (THTT số 283), ta chứng minh $P_n(x) \vdots f(x)$ với mọi $n > 2$. Kết hợp với (3) suy ra tính duy nhất.

2) Giả sử phản chứng tồn tại $g(x) = x + c$ sao cho $P_n(x) \vdots g(x)$ với mọi $n > 2$. Khi đó $\exists x_0 \in \mathbb{R}$ để $P_n(x_0) = 0\;\forall n > 2$. Từ hệ thức
$$P_{n+1}(x) - xP_n(x) = f(x)\sin(n\alpha) \quad \forall x \in \mathbb{R},\; \forall n > 2$$
suy ra $\sin(n\alpha) = 0\;\forall n > 2$, dẫn tới $\sin 4\alpha = \sin 3\alpha = 0$ (4). Mà $\sin 4\alpha = \sin 3\alpha \cos\alpha + \cos 3\alpha \sin\alpha$, nên từ (4) suy ra $\sin\alpha = 0$, trái với $0 < \alpha < \pi$ (đpcm).

---

**Bài 5.** *Tìm tất cả các số tự nhiên $n > 3$ sao cho tồn tại $n$ điểm trong không gian thỏa mãn đồng thời:*
*a) Không có ba điểm nào thẳng hàng;*
*b) Không có bốn điểm nào cùng nằm trên một đường tròn;*
*c) Tất cả các đường tròn đi qua ba điểm trong chúng đều có bán kính bằng nhau.*

**Lời giải.** Kí hiệu $(XYZ)$ là đường tròn đi qua $X, Y, Z$. Bốn đỉnh của tứ diện đều thỏa mãn đề bài nên $n = 4$ thỏa mãn.

Xét $n = 5$, giả sử tồn tại $5$ điểm $A, B, C, D, E$ thỏa mãn:
- *Trường hợp 1:* $A, B, C, D, E$ đồng phẳng. Vì trong mặt phẳng chỉ có đúng hai đường tròn cùng bán kính đi qua $A$ và $B$, theo nguyên lí Điriclê có ít nhất hai trong ba đường tròn $(ABC), (ABD), (ABE)$ trùng nhau, suy ra có $4$ điểm cùng thuộc một đường tròn (trái giả thiết b).
- *Trường hợp 2:* $A, B, C, D, E$ không đồng phẳng. Tồn tại $2$ điểm nằm cùng phía đối với mặt phẳng qua $3$ điểm còn lại; giả sử $D, E$ cùng phía đối với $(ABC)$. Theo kết quả Bài 5 Bảng B (THTT số 283, tr. 11), các tứ diện $ABCD$ và $ABCE$ đều là tứ diện gần đều. Kết hợp với việc $D, E$ cùng phía đối với $(ABC)$ suy ra $D \equiv E$, vô lí.

Vậy $n = 5$ (và do đó mọi $n > 5$) không thỏa mãn. Giá trị duy nhất cần tìm là $n = 4$.

---

**Bài 6.** *Với mỗi đa thức hệ số thực $P(x)$, kí hiệu $A_P$ là tập hợp các số thực $x$ sao cho $P(x) = 0$. Tìm số phần tử nhiều nhất có thể có của $A_P$ khi $P(x)$ thuộc tập hợp các đa thức hệ số thực với bậc ít nhất là $1$ và thỏa mãn:*
$$P(x^2 - 1) = P(x) \cdot P(-x) \quad \forall x \in \mathbb{R}. \qquad (5)$$

**Lời giải.** Kí hiệu $T$ là tập các đa thức bậc $\ge 1$ thỏa mãn (5), và $\varphi_1 < \varphi_2$ là hai nghiệm của phương trình $t^2 - t - 1 = 0$.

- *Nhận xét 1:* Các đa thức $(\varphi_1 - x)$, $(\varphi_2 - x)$ và $x(x + 1)$ thuộc $T$ (dễ kiểm tra trực tiếp).
- *Nhận xét 2:* Nếu $P(x) = Q(x)G(x)$ với $P, Q \in T$ và $\deg G \ge 1$ thì $G \in T$. Thật vậy, $Q(x)Q(-x)G(x^2 - 1) = P(x^2 - 1) = P(x)P(-x) = Q(x)Q(-x)G(x)G(-x) \implies G(x^2 - 1) = G(x)G(-x)$.

Đặt $T^* = \{P \in T \mid A_P \ne \varnothing\}$.

- *Nhận xét 3:* Nếu $P \in T^*$ thì $A_P \subseteq \{0, -1, \varphi_1, \varphi_2\}$.

*Chứng minh bằng quy nạp theo $\deg P$:* Với $\deg P = 1$, dễ thấy $P(x) \in \{\varphi_1 - x,\; \varphi_2 - x\}$, đúng. Giả sử đúng với mọi $P \in T^*$ có $\deg P < k$ ($k \ge 2$). Xét $P \in T^*$ có $\deg P = k$.

Trước hết ta chứng minh $\exists a_0 \in A_P \cap \{0, -1, \varphi_1, \varphi_2\}$. Giả sử phản chứng $A_P \cap \{0, -1, \varphi_1, \varphi_2\} = \varnothing$. Khi đó $\forall a \in A_P$ đều có $a^2 - 1 \in A_P$ và $a^2 - 1 > -1$. Gọi $x_0 = \min\bigl(A_P \cap (-1; +\infty)\bigr)$:
- Nếu $x_0 > \varphi_2$ thì $x_0^2 - x_0 - 1 > 0$, xây dựng dãy tăng $x_{n+1} = x_n^2 - 1 \in A_P$, mâu thuẫn tính hữu hạn của $A_P$.
- Nếu $\varphi_2 > x_0 > \varphi_1$ thì $x_0^2 - x_0 - 1 < 0 \implies -1 < x_1 = x_0^2 - 1 < x_0$ và $x_1 \in A_P$, trái định nghĩa $x_0$.
- Nếu $x_0 < \varphi_1$ thì $x_2 = (x_0^2 - 1)^2 - 1 = x_0^4 - 2x_0^2 > -1$ và $x_2 \in A_P$, nên $x_2 \ge x_0 \iff x_0(x_0 + 1)(x_0^2 - x_0 - 1) \ge 0$, vô lí vì $-1 < x_0 < \varphi_1 < 0$ và $x_0^2 - x_0 - 1 > 0$.

Vậy $\exists a_0 \in A_P \cap \{0, -1, \varphi_1, \varphi_2\}$.
- Nếu $a_0 \in \{0, -1\}$ thì $\{0, -1\} \subseteq A_P$, nên $P(x) = x(x + 1)Q(x)$. Nếu $A_P \ne \{0, -1\}$ thì $Q \in T^*$ với $1 \le \deg Q < k$; theo giả thiết quy nạp $A_Q \subseteq \{0, -1, \varphi_1, \varphi_2\}$.
- Nếu $a_0 \in \{\varphi_1, \varphi_2\}$, viết $P(x) = (a_0 - x)Q(x)$ và lập luận tương tự theo Nhận xét 1, 2 và giả thiết quy nạp.

Từ Nhận xét 3 suy ra $|A_P| \le 4\;\forall P \in T$. Với $P(x) = x(x + 1)(x^2 - x - 1) \in T$ ta có $|A_P| = 4$. Vậy giá trị lớn nhất của $|A_P|$ là **$4$**.
