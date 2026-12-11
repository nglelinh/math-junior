---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 202: T1/202 – T10/202 và L1/202 – L2/202)"
slug: "03-giai-bai-ky-truoc-202"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 206
month: "8"
year: 1994
magazine_pages: "4–9, 13"
pages: "4–9, 13"
lang: vi
permalink: /thtt/206/03-giai-bai-ky-truoc-202/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — Toán học và Tuổi trẻ Số 206">
</figure>

### Bài T1/202

**Đề bài:** Tìm các số nguyên tố dạng $2^{1994^n} + 17$ ($n \in \mathbb{N}$), biểu diễn được dưới dạng hiệu lập phương của hai số tự nhiên.

**Lời giải** *(theo Vũ Quang Hòa, 8T, PTCS chuyên thị xã Thái Bình)*:

Đặt $P = 2^{1994^n} + 17 > 17$ ($n \in \mathbb{N}$) $(1)$.

- Với $n \ge 1$: $1994^n$ có dạng $2k$ ($k \in \mathbb{N}^*$), suy ra $P = 2^{2k} + 17 = 4^k + 17$.
  Ta thấy $4^k = (3 + 1)^k \equiv 1 \pmod 3$ và $17 \equiv 2 \pmod 3$, nên $P \equiv 0 \pmod 3$. Theo $(1)$ thì $P$ là hợp số.
- Với $n = 0$: $P = 2^{1994^0} + 17 = 19$ là số nguyên tố và $19 = 3^3 - 2^3$.

Vậy số nguyên tố phải tìm là $19$ (với $n = 0$).

*Nhận xét:* Hầu hết các lời giải gửi về đều đúng; nhiều học sinh các trường chuyên và năng khiếu tại Hà Nội, Thanh Hóa, Nghệ An, Thái Bình, Hải Hưng, Hà Bắc, Quảng Ngãi, Bình Định, Hà Tây đã gửi lời giải tốt. — **Tố Nguyên**

### Bài T2/202

**Đề bài:** Chứng minh rằng điều kiện cần và đủ để các số $a, b, c$ cùng dấu là

$$ab + ac + bc > 0 \quad \text{và} \quad \frac{1}{ab} + \frac{1}{ac} + \frac{1}{bc} > 0.$$

**Lời giải:**

- *Điều kiện cần:* Hiển nhiên.
- *Điều kiện đủ:* Từ $\dfrac{1}{ab} + \dfrac{1}{ac} + \dfrac{1}{bc} > 0$ ta có $abc(a + b + c) > 0$.
  - Nếu $abc > 0 \Rightarrow a + b + c > 0$. Lại có $ab + ac + bc > 0$, ta sẽ suy ra $a, b, c$ cùng lớn hơn $0$. Thật vậy, giả sử trái lại, không làm mất tổng quát ta có $a < 0$, suy ra $bc < 0$. Nhưng $ab + ac + bc > 0$ nên $ab + ac > 0 \Rightarrow a(b + c) > 0$. Do đó $b + c < 0$, từ đó $a + b + c < 0$, mâu thuẫn. Ta có đ.p.c.m.
  - Nếu $abc < 0$ thì $a + b + c < 0$. Lại có $ab + ac + bc > 0$, ta sẽ suy ra $a, b, c$ cùng nhỏ hơn $0$. Thật vậy, giả sử trái lại, chẳng hạn $a > 0 \Rightarrow bc < 0$. Mà $ab + ac + bc > 0$ nên $ab + ac > 0$ hay $a(b + c) > 0$. Do đó $b + c > 0 \Rightarrow a + b + c > 0$, mâu thuẫn.

Vậy ta luôn có $a, b, c$ cùng dấu.

*Nhận xét:* Nhiều bạn làm được nhưng lí luận còn dài; nhiều lời giải tốt được gửi về từ học sinh các trường tại Hà Nội, Hà Tây, Hải Phòng, Vĩnh Phú, Hải Hưng, Hà Bắc, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Bình Định, Quảng Ngãi, TP. Hồ Chí Minh và Đồng Nai. — **Vũ Kim Thủy**

### Bài T3/202

**Đề bài:** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Đường phân giác trong của góc $A$ cắt đường tròn $(O)$ tại điểm thứ hai $D$. Một đường tròn thay đổi luôn luôn đi qua $A, D$ cắt các đường thẳng $AB, AC$ tại các điểm tương ứng $M, N$. Tìm tập hợp trung điểm $I$ của $MN$.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-06-t3-202.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T3/202">
  <figcaption>Hình minh họa Bài T3/202</figcaption>
</figure>

Do các tứ giác $AMDN$, $ABDC$ nội tiếp nên đặt $\alpha = \widehat{MDN}$, ta có $\alpha = 180^\circ - \widehat{MAC} = \widehat{BDC}$. Mặt khác, do $\widehat{A_1} = \widehat{A_2}$ nên $\wideparen{DB} = \wideparen{DC}$; $\wideparen{DM} = \wideparen{DN}$ hay $DB = DC$; $DM = DN$. Ta có phép quay thuận chiều kim đồng hồ:

$$R_D^{-\alpha} : M \to N; \quad B \to C.$$

Do đó $MB \to NC$, suy ra $NC = MB$. Kẻ hình bình hành $MBCM'$, gọi $H, K$ lần lượt là trung điểm của $BC, NM'$, ta có $MM' \parallel BC$, $IK \parallel \dfrac{MM'}{2}$ nên $IK \parallel HC$ và $IK = HC = \dfrac{BC}{2}$. Vậy $HCKI$ là hình bình hành, và $HI \parallel CK$ $(1)$.

Trong tam giác cân $CNM'$ ($CN = BM = CM'$), trung tuyến $CK$ đồng thời là phân giác góc $ACM'$. Hơn nữa, từ hình bình hành $MBCM'$, ta có $AM \parallel CM'$ hay $\widehat{MAC} + \widehat{CAM'} = 180^\circ$ (cụ thể $CM'$ song song $AM$ nên $\widehat{ACM'} = \widehat{MAC}$...); từ đó $\widehat{A_2} + \widehat{ACK} = \dfrac{\widehat{MAC} + \widehat{ACM'}}{2}$ hay $CK \perp AD$ $(2)$.

Kết hợp $(2)$ với $(1)$, ta có $HI \perp AD$, tức là $I$ nằm trên *đường thẳng $Hx$ vuông góc với $AD$ kẻ qua trung điểm $H$ của $BC$* $(3)$.

*Phần đảo:* Lấy $I_1 \in Hx$, và $A_1$ đối xứng với $A$ qua $I_1$; kẻ $A_1 M_1 \parallel AC$, $A_1 N_1 \parallel AB$ ($M_1, N_1$ thuộc các đường thẳng tương ứng $AB, AC$), ta có hình bình hành $AM_1 A_1 N_1$ và $I_1$ là trung điểm của $M_1 N_1$. Kẻ đường tròn qua $A, N_1, D$ cắt $AB$ tại điểm thứ hai $M_2$. Theo phần thuận, ta có trung điểm $I_2$ của $M_2 N_1$ thuộc $Hx$. Giả sử $I_2 \ne I_1$, ta có $I_1 I_2 \parallel M_1 M_2$ (đường trung bình của $\triangle N_1 M_1 M_2$), suy ra $AB \perp AD$ (vì $AB \parallel Hx$, $AD \perp Hx$), hay $\widehat{BAC} = 2\widehat{BAD} = 180^\circ$, mâu thuẫn. Vậy $I_2 \equiv I_1$, $M_2 \equiv M_1$, và phần đảo đã được chứng minh.

Vậy tập hợp trung điểm $I$ là đường thẳng $Hx$ nêu ở $(3)$.

*Nhận xét:* Có 68 bài giải, giải đúng phần thuận; còn phần đảo thì giải hoặc thiếu chặt chẽ hoặc dài dòng. Lời giải tốt thuộc về Lê Viết Hải (9CT Lam Sơn, Thanh Hóa), Trần Thanh Quang (9CT Quốc Học Huế), Bùi Thị Phương Uyên (8 Toán Chuyên Lê Khiết, Quảng Ngãi). — **Đặng Viễn**

### Bài T4/202

**Đề bài:** Cho ba số nguyên $a, b, c$; $a > 0$, $ac - b^2 = p = p_1 p_2 \dots p_m$ trong đó $p_1, \dots, p_m$ là các số nguyên tố khác nhau. Gọi $M(n)$ là số các cặp số nguyên $(x, y)$ thỏa mãn

$$ax^2 + 2bxy + cy^2 = n \tag{1}$$

Chứng minh rằng $M(n)$ là hữu hạn và $M(n) = M(p^k n)$ với mọi $k \ge 0$.

**Lời giải** *(của các bạn Phạm Huy Tùng, 8A Bế Văn Đàn, Hà Nội; Trần Trung Thành, 8CT Nghĩa Đô, Từ Liêm; Nguyễn Xuân Thắng, 10CT Quảng Trị)*:

Ta có $ax^2 + 2bxy + cy^2 = n$, suy ra:

$$(ax + by)^2 + py^2 = na, \qquad (bx + cy)^2 + px^2 = nc.$$

Từ đó $y^2 \le \dfrac{na}{p}$ và $x^2 \le \dfrac{nc}{p}$. Vậy $M(n)$ hữu hạn.

Để chứng minh $M(n) = M(p^k n)$ $\forall k \ge 0$, ta chỉ cần chứng minh $M(n) = M(pn)$.

Ta hãy lập một phép tương ứng giữa tập $A$ các cặp số nguyên $(x, y)$ thỏa mãn $(1)$ và tập $B$ các cặp số nguyên $(\xi, \eta)$ thỏa mãn

$$a\xi^2 + 2b\xi\eta + c\eta^2 = pn \tag{2}$$

Xét phép tương ứng:

$$\xi = -bx - cy, \qquad \eta = ax + by \tag{3}$$

Rõ ràng từ đẳng thức $ax^2 + 2bxy + cy^2 = n \Rightarrow a(cy + bx)^2 - 2b(cy + bx)(ax + by) + c(ax + by)^2 = pn$, suy ra nếu $(x, y) \in A$ thì $(\xi, \eta) \in B$. Phép tương ứng trên rõ ràng là một–một. Thật vậy, từ $(3)$ suy ra:

$$a\xi + b\eta = -py, \qquad b\xi + c\eta = px \tag{4}$$

Cuối cùng ta cần chứng minh với mọi cặp $(\xi, \eta) \in B$ tồn tại cặp $(x, y) \in A$ sao cho chúng liên hệ với nhau bởi $(3)$ (hoặc bởi $(4)$). Ta có $(\xi, \eta) \in B$ suy ra

$$(a\xi + b\eta)^2 + p\eta^2 = apn,$$

suy ra $(a\xi + b\eta)^2 \,\vdots\, p$. Vì $p$ là tích các số nguyên tố phân biệt nên $a\xi + b\eta \,\vdots\, p \Rightarrow a\xi + b\eta = -py$ với $y \in \mathbb{Z}$.

Tương tự $(b\xi + c\eta)^2 + p\xi^2 = cpn \Rightarrow b\xi + c\eta \,\vdots\, p \Rightarrow b\xi + c\eta = px$ với $x \in \mathbb{Z}$, trong đó $(x, y)$ liên hệ với $(\xi, \eta)$ bởi $(3)$.

Ta có:

$$(a\xi + b\eta)^2 + p\eta^2 = apn \iff (py)^2 + p(ax + by)^2 = apn \iff (ax + by)^2 + py^2 = an \iff (x, y) \in A.$$

(Đ.p.c.m.) — **Đặng Hùng Thắng**

### Bài T5/202

**Đề bài:** Giải hệ phương trình

$$\begin{cases}
x_1 = \dfrac{\sqrt{3}}{9}\cos\pi x_2 \\
x_2 = \dfrac{\sqrt{3}}{9}\cos\pi x_3 \\
x_3 = \dfrac{\sqrt{3}}{9}\cos\pi x_4 \\
x_4 = \dfrac{\sqrt{3}}{9}\cos\pi x_1
\end{cases}$$

**Lời giải** *(của các bạn Trần Quang Huy, Võ Hoàng Trung, Phạm Đình Trường, Lê Anh Dũng, Tô Đông Vũ)*:

Ta có $|x_i| \le \dfrac{\sqrt{3}}{9} < \dfrac{1}{2}$ $\forall i = \overline{1, 4} \Rightarrow \cos\pi x_i > 0 \Rightarrow 0 < x_i < \dfrac{1}{2}$.

Nếu $x_1 \ge x_3 \Rightarrow \cos\pi x_2 \ge \cos\pi x_4$. Do $\pi x_2, \pi x_4 \in \left(0, \dfrac{\pi}{2}\right)$ nên $\pi x_2 \le \pi x_4 \Rightarrow x_2 \le x_4 \Rightarrow \cos\pi x_1 \ge \cos\pi x_3$. Do $\pi x_1, \pi x_3 \in \left(0, \dfrac{\pi}{2}\right)$ nên $\pi x_1 \le \pi x_3 \Rightarrow x_1 \le x_3$.

Vậy $x_1 = x_3 \Rightarrow x_2 = x_4$. Khi đó $x_1 = \dfrac{\sqrt{3}}{9}\cos\pi x_2$ và $x_2 = \dfrac{\sqrt{3}}{9}\cos\pi x_1$. Xét hàm $f(x) = x + \dfrac{\sqrt{3}}{9}\cos\pi x$:

$$f'(x) = 1 - \frac{\sqrt{3}}{9}\pi\sin\pi x > 1 - \frac{\sqrt{3}}{9}\pi > 0 \implies f \text{ đồng biến.}$$

Vậy từ $f(x_1) = f(x_2)$ suy ra $x_1 = x_2$. Vậy $x_1 = x_2 = x_3 = x_4$. Ta quy về giải phương trình $3\sqrt{3}\,x = \cos\pi x$ với $0 < x < \dfrac{1}{2}$. Vế trái là hàm đồng biến, vế phải là hàm nghịch biến nên phương trình chỉ có nghiệm duy nhất $x = \dfrac{1}{6}$.

**Đáp số:** $x_1 = x_2 = x_3 = x_4 = \dfrac{1}{6}$.

*Nhận xét:* Khá nhiều bạn mắc sai lầm khi cho rằng không giảm tổng quát có thể giả thiết $x_1 \ge x_2 \ge x_3 \ge x_4$ (chú ý rằng hệ không đối xứng). — **Đặng Hùng Thắng**

### Bài T6/202

**Đề bài:** Giải phương trình

$$\arcsin(\cos x) + \arccos(\sin x) = \frac{1}{8}x \tag{1}$$

**Lời giải** *(theo Nguyễn Tuấn Ngọc, Phạm Minh Phương, Nguyễn Trần Hoài Nhân, Trần Quang Huy, Phạm Đình Trường, Tô Đức Thắng, Phạm Mạnh Quang, Nguyễn Minh Thọ)*:

Nhận xét rằng $-\dfrac{\pi}{2} \le \arcsin u \le \dfrac{\pi}{2}$ và $0 \le \arccos v \le \pi$ nên

$$-\frac{\pi}{2} \le \arcsin u + \arccos v \le \frac{3\pi}{2} \quad \forall u, v \in [-1, 1].$$

Vậy:

a) Nếu $\dfrac{1}{8}x > \dfrac{3\pi}{2}$ hoặc $\dfrac{1}{8}x < -\dfrac{\pi}{2}$ thì phương trình vô nghiệm.

b) Xét $-\dfrac{\pi}{2} \le \dfrac{1}{8}x \le \dfrac{3\pi}{2} \iff -4\pi \le x \le 12\pi$ $(*)$.

Mặt khác, với $u \in [-1, 1]$ thì $\arcsin u + \arccos u = \dfrac{\pi}{2}$ và $\arcsin(-u) = -\arcsin u$, $\arccos(-u) = \pi - \arccos u$. Suy ra với $0 \le x \le \dfrac{\pi}{2}$:

$$\arccos(\sin x) = \frac{\pi}{2} - x, \qquad \arcsin(\cos x) = \frac{\pi}{2} - x.$$

1. Với $2k\pi - 4\pi \le x \le \dfrac{\pi}{2} + 2k\pi - 4\pi$ (để có $(*)$ cần lấy $k \in \{0, 1, \dots, 8\}$), khi đó $0 \le x + 4\pi - 2k\pi \le \dfrac{\pi}{2}$ nên $\arcsin(\cos x) + \arccos(\sin x) = \pi - 2(x + 4\pi - 2k\pi)$.
   Vậy $(1) \iff \pi - 2(x + 4\pi - 2k\pi) = \dfrac{1}{8}x \iff x = -\dfrac{56\pi}{17} + \dfrac{32}{17}k\pi$ với $k \in \{2, 3, \dots, 6\}$.
2. Với $2k\pi - 4\pi + \dfrac{\pi}{2} \le x \le 2k\pi - 4\pi + \pi$, thì $(1) \iff \pi - 2(\pi - x - 4\pi + 2k\pi) = \dfrac{1}{8}x \iff x = \dfrac{-56\pi}{15} + \dfrac{32}{15}k\pi$ với $k \in \{2, 3, 4, 5\}$.
3. Với $2k\pi - 4\pi + \pi \le x \le 2k\pi - 4\pi + \dfrac{3\pi}{2} \iff 0 \le x + 3\pi - 2k\pi \le \dfrac{\pi}{2}$, thì $(1) \iff \pi - 2(x + 3\pi - 2k\pi) = \dfrac{1}{8}x \iff x = \dfrac{-40\pi + 32k\pi}{17}$ với $k \in \{2, 3, 4, 5\}$.
4. Với $-4\pi + 2k\pi + \dfrac{3\pi}{2} \le x \le -4\pi + 2k\pi + 2\pi \iff 0 \le x + 4\pi - \dfrac{3\pi}{2} - 2k\pi \le \dfrac{\pi}{2}$, thì $(1) \iff \pi - 2\left(x + 4\pi - \dfrac{3\pi}{2} - 2k\pi\right) = \dfrac{1}{8}x \iff x = \dfrac{-32\pi + 32k\pi}{17}$ với $k \in \{0, 1, \dots, 5\}$.

*Nhận xét:* Hầu hết các lời giải gửi đến đều giải sai, không chú ý đến tính chất của hàm số $f(t) = \arcsin t$, $g(t) = \arccos t$ có tập xác định $[-1, 1]$ và tập giá trị lần lượt là $[-\pi/2, \pi/2]$ và $[0, \pi]$. — **Nguyễn Văn Mậu**

### Bài T7/202

**Đề bài:** Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ với các hệ số dương và $a + b + c = 1$. Chứng minh rằng với mọi số nguyên dương $k$ thì:

$$f(x) \ge \left[f\big(\sqrt[2^k]{x}\big)\right]^{2^k} \quad \forall x \ge 0.$$

*Lời Tòa soạn:* Hầu hết các bạn gửi lời giải cho bài toán đều nhận xét đúng rằng "bất đẳng thức đã nêu trong bài ra chỉ đúng với $x \ge 0$". Xin cáo lỗi cùng bạn đọc về thiếu sót mà các bạn đã chỉ ra, và nay xin bổ sung điều kiện $x \ge 0$ vào đề bài để bài toán được hoàn chỉnh.

**Lời giải:**

*Cách 1:* Với $x \ge 0$, xét dãy $u_n = \left[f\big(\sqrt[2^n]{x}\big)\right]^{2^n}$, $n = 0, 1, 2, \dots$ Với mọi $n \in \mathbb{N}$, theo bất đẳng thức Bunhiacôpxki ta có:

$$\begin{aligned}
u_{n+1} &= \left(a\sqrt[2^{n+1}]{x^2} + b\sqrt[2^{n+1}]{x} + c\right)^{2^{n+1}} \\
&= \left[\left(\sqrt{a}\cdot\sqrt{a}\sqrt[2^{n+1}]{x^2} + \sqrt{b}\cdot\sqrt{b}\sqrt[2^{n+1}]{x} + \sqrt{c}\cdot\sqrt{c}\right)^2\right]^{2^n} \\
&\le (a + b + c)^{2^n}\left(a\sqrt[2^n]{x^2} + b\sqrt[2^n]{x} + c\right)^{2^n} = u_n.
\end{aligned}$$

Như vậy, dãy $\{u_n\}$ là dãy không tăng. Suy ra $u_0 \ge u_k$ $\forall k \in \mathbb{N}^* \iff f(x) \ge \left[f\big(\sqrt[2^k]{x}\big)\right]^{2^k}$ $\forall k \in \mathbb{N}^*$, $\forall x \ge 0$.

*Cách 2:* Với mọi $x \ge 0$, theo bất đẳng thức Bunhiacôpxki suy rộng (Hölder), ta có:

$$\begin{aligned}
\left[f\big(\sqrt[2^k]{x}\big)\right]^{2^k} &= \left(\underbrace{\sqrt[2^k]{a}\cdots\sqrt[2^k]{a}}_{2^k - 1}\cdot\sqrt[2^k]{ax^2} + \underbrace{\sqrt[2^k]{b}\cdots\sqrt[2^k]{b}}_{2^k - 1}\cdot\sqrt[2^k]{bx} + \underbrace{\sqrt[2^k]{c}\cdots\sqrt[2^k]{c}}_{2^k - 1}\cdot\sqrt[2^k]{c}\right)^{2^k} \\
&\le (a + b + c)^{2^k - 1}(ax^2 + bx + c) = f(x).
\end{aligned}$$

*Cách 3:* Vì hàm $g(x) = x^{2^k}$ là hàm lõm (lồi xuống) trên $[0, +\infty)$ và do $a, b, c > 0$, $a + b + c = 1$ nên theo bất đẳng thức Jensen ta có:

$$a\,g\big(\sqrt[2^k]{x^2}\big) + b\,g\big(\sqrt[2^k]{x}\big) + c\,g(1) \ge g\big(a\sqrt[2^k]{x^2} + b\sqrt[2^k]{x} + c\big) \quad \forall x \ge 0,$$

suy ra $f(x) \ge \left[f\big(\sqrt[2^k]{x}\big)\right]^{2^k}$ $\forall x \ge 0$.

*Nhận xét:*
1. Đa số các bạn giải theo Cách 1 hoặc Cách 2. Duy nhất bạn Nguyễn Việt Kiên (11A PTTH Nga Sơn II, Thanh Hóa) giải theo cả 3 cách.
2. Bằng phương pháp của Cách 2, một số bạn (Nguyễn Quang Hải, Nguyễn Việt Linh, Nguyễn Tuấn Hải, Vũ Đức Sơn, Nguyễn Việt Kiên, Nguyễn Xuân Sơn, Nguyễn Quang Tuyên) đã chứng minh khẳng định tổng quát: *"Cho đa thức bậc $n$ ($n \in \mathbb{N}^*$) $f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n$ với hệ số dương. Khi đó $\forall m \in \mathbb{N}^*$, $m \ge 2$, ta có $a^{m-1} f(x) \ge \left[f(\sqrt[m]{x})\right]^m$ $\forall x \ge 0$ (với $a = a_0 + a_1 + \dots + a_n$)."*
3. Bạn Nguyễn Vũ Hưng (10C Chuyên ngữ ĐHSP NN Hà Nội) chứng minh được: *"Nếu $f(x)$ là đa thức với hệ số dương và $f(1) = 1$ thì $\forall \alpha \in (0, 1]$ ta có $f(x) \ge [f(x^\alpha)]^{1/\alpha}$ $\forall x > 0$."*
4. Đông đảo học sinh từ nhiều tỉnh, thành trên cả nước đã gửi lời giải tốt cho bài toán này. — **Nguyễn Khắc Minh**

### Bài T8/202

**Đề bài:** Kí hiệu $\mathbb{N}^*$ là tập các số nguyên dương. Tìm tất cả các hàm $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn đồng thời các điều kiện sau:

1. $f(n + 1) > f(n) \quad \forall n \in \mathbb{N}^*$;
2. $f(f(n)) = n + 1994 \quad \forall n \in \mathbb{N}^*$.

**Lời giải** *(của Nguyễn Hải Minh, ĐHSP HN I)*:

Vì $f(n) \in \mathbb{N}^*$ $\forall n \in \mathbb{N}^*$ nên từ giả thiết $1)$ suy ra $f(n + 1) \ge f(n) + 1$ $\forall n \in \mathbb{N}^*$. Từ đó, kết hợp với giả thiết $2)$, ta có:

$$n + 1995 = f(f(n + 1)) \ge f(f(n) + 1) \ge f(f(n)) + 1 = n + 1995 \quad \forall n \in \mathbb{N}^*.$$

Suy ra $f(n + 1) = f(n) + 1$ $\forall n \in \mathbb{N}^* \Rightarrow f(n) = f(1) + n - 1$ $\forall n \in \mathbb{N}^*$ $(i)$, hay $f(n) - n = f(1) - 1$ $\forall n \in \mathbb{N}^*$.

Thay $n$ bởi $f(1)$: $f(f(1)) - f(1) = f(1) - 1 \iff 1995 - f(1) = f(1) - 1 \iff f(1) = 998$ $(ii)$.

Từ $(i)$ và $(ii)$, ta được $f(n) = n + 997$ $\forall n \in \mathbb{N}^*$. Dễ thấy hàm $f(n) = n + 997$ thỏa mãn các điều kiện $1)$ và $2)$. Vậy có duy nhất hàm cần tìm là $f(n) = n + 997$.

*Nhận xét:*
1. Đa số các bạn chứng minh $f(n + 1) = f(n) + 1$ từ dãy bất đẳng thức $f(n) + 1994 = f(f(f(n))) = f(n + 1994) \ge f(n + 1993) + 1 \ge \dots \ge f(n) + 1994$.
2. Một vài bạn mắc sai lầm do quan niệm rằng $f(n)$ là hàm đa thức.
3. Sử dụng ý tưởng lời giải trên, bạn Võ Hoàng Trung (11A PTTH Chuyên Trà Vinh) đã giải đúng bài toán khái quát: *"Cho các số $a, b, k \in \mathbb{N}^*$ thỏa mãn $b \,\vdots\, k$ và $b \,\vdots\, \dfrac{a^k - 1}{a - 1}$ (nếu $a > 1$). Tìm tất cả các hàm $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(n+1) > f(n) + a - 1$ và $f_k(n) = a^k n + b$ $\forall n \in \mathbb{N}^*$ (với $f_k$ là hợp $k$ lần của $f$). Đáp số: $f(n) = n + \dfrac{b}{k}$ nếu $a = 1$; $f(n) = an + \dfrac{b(a - 1)}{a^k - 1}$ nếu $a > 1$."*
4. Nhiều học sinh có lời giải tốt từ Hải Phòng, Quảng Ninh, Hà Nội, Thái Bình, Ninh Bình, Thanh Hóa, Nghệ An và Trà Vinh. — **Nguyễn Khắc Minh**

### Bài T9/202

**Đề bài:** Quay hình vuông $ABCD$ quanh tâm $O$ của nó một góc $\varphi$, $0^\circ < \varphi < 90^\circ$, được hình vuông $A'B'C'D'$. Ta gọi giao điểm của $AB$ và $A'B'$ là $M$; $BC$ và $B'C'$ là $N$; $CD$ và $C'D'$ là $P$; $DA$ và $D'A'$ là $Q$.

a) Tính diện tích tứ giác $MNPQ$ theo $a = AB$ và $\varphi$.

b) Với góc $\varphi$ nào thì chu vi phần chung hai hình vuông bé nhất?

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-07-t9-202.svg' | relative_url }}" alt="Hình minh họa Bài T9/202 — Hai hình vuông đồng tâm lệch nhau góc phi">
  <figcaption>Hình minh họa Bài T9/202</figcaption>
</figure>

a) Gọi $K$ là điểm chính giữa cung nhỏ $AB'$, ta có $A, A'$ lần lượt đối xứng với $B', B$ qua trục $OK$. Đặt $\alpha = \widehat{AOK}$, ta có $2\alpha = \widehat{AOK} + \widehat{KOB'} = \widehat{AOB} + \widehat{BOB'} = 90^\circ + \varphi$ hay $\alpha = 45^\circ + \dfrac{\varphi}{2}$.

Trong $\triangle AOM$, ta có:

$$\frac{OM}{OA} = \frac{\sin 45^\circ}{\sin(180^\circ - 45^\circ - \alpha)} = \frac{\sqrt{2}}{2\sin\left(90^\circ - \dfrac{\varphi}{2}\right)} = \frac{\sqrt{2}}{2\cos\dfrac{\varphi}{2}} \; (= k).$$

Từ đó, ta có phép đồng dạng $H_O^k \cdot R_O^{-\alpha} : A \to M; B \to N; C \to P; D \to Q$. Suy ra $MNPQ$ là hình vuông và $MN = k\,AB = \dfrac{a\sqrt{2}}{2\cos\frac{\varphi}{2}}$. Vậy:

$$S_{MNPQ} = \frac{a^2}{2\cos^2\dfrac{\varphi}{2}}.$$

b) Gọi $E, F, G, H$ lần lượt là giao điểm của các cặp đoạn thẳng $A'B'$ với $BC$, $B'C'$ với $CD$, $C'D'$ với $DA$, $D'A'$ với $AB$. Tương tự như trên, hình tạo bởi hai hình vuông $ABCD$, $A'B'C'D'$ còn có các trục đối xứng $EG, NQ, FH$. Suy ra các cạnh của bát giác $MENFPGQH$ bằng nhau. Đặt $z = HM$, ta cần tìm điều kiện để $z$ đạt min.

Đặt tiếp $x = A'H$, $y = A'M$. Từ $\triangle A'HM$ vuông tại $A'$, ta có $x^2 + y^2 = z^2$. Mặt khác, $x + y + z = A'H + HM + A'M = AH + HM + MB = AB = a$. Do đó:

$$z^2 = x^2 + y^2 \ge \frac{(x + y)^2}{2} = \frac{(a - z)^2}{2} \iff z^2 + 2az - a^2 \ge 0,$$

hay $z \ge a(\sqrt{2} - 1)$... *(chú ý: nghiệm dương của $z^2 + 2az - a^2 = 0$ là $z = a(\sqrt{2} - 1)$, đạt được khi $x = y$ hay $\varphi = 45^\circ$; bản in tạp chí ghi nhầm $a(\sqrt{5}-1)$, giá trị chính xác là $z_{\min} = a(\sqrt{2}-1)$)* và đạt giá trị nhỏ nhất khi $x = y$, tức là $\varphi = 45^\circ$.

**Đáp số:** $\varphi = 45^\circ$.

*Nhận xét:* Có 48 bạn giải bài này và tất cả đều giải đúng. Các bạn có lời giải tốt: Nguyễn Cao Sơn (Ninh Bình), Lê Thái Phong (Hà Tĩnh), Nguyễn Hoàng Công (Quảng Ngãi), Đặng Thanh Hà (CT ĐHSP HN I). — **Đặng Viễn**

### Bài T10/202

**Đề bài:** Cho tứ diện đều $ABCD$. Tìm quỹ tích những điểm $M$ sao cho tổng bình phương các khoảng cách từ đó đến các mặt của tứ diện bằng $k^2$ cho trước.

**Lời giải:**

Có thể giải bài toán này bằng hai phương pháp: phương pháp véctơ và phương pháp tọa độ. Sau đây là lời giải của Tô Đông Vũ (11 chuyên Toán, ĐHTH Hà Nội) bằng phương pháp tọa độ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-08-t10-202.svg' | relative_url }}" alt="Hình minh họa Bài T10/202 — Tứ diện đều ABCD nội tiếp hình lập phương trong hệ trục D'xyz">
  <figcaption>Hình minh họa Bài T10/202</figcaption>
</figure>

Dựng hình lập phương $AB'CD' \cdot C'DA'B$ ngoại tiếp tứ diện đều $ABCD$ đã cho. Chọn đỉnh $D'$, đối xứng với đỉnh $D$ qua tâm $O$ của hình lập phương làm gốc tọa độ và các tia $[D'A, [D'B, [D'C$ làm các tia dương của trục hoành, trục tung và trục cao. Gọi $a$ là độ dài cạnh của tứ diện đều đã cho, $b$ là độ dài cạnh của hình lập phương ($b = \dfrac{a}{\sqrt{2}}$), thế thì các đỉnh $A, B, C, D$ và tâm $O$ có tọa độ:

$$A(b, 0, 0), \quad B(0, b, 0), \quad C(0, 0, b), \quad D(b, b, b), \quad O\left(\frac{b}{2}, \frac{b}{2}, \frac{b}{2}\right).$$

Trong hệ tọa độ này, các mặt phẳng chứa các mặt của tứ diện đều $ABCD$ có phương trình lần lượt là:

$$\begin{aligned}
\operatorname{mp}(ABC) &: x + y + z - b = 0, \\
\operatorname{mp}(DBC) &: -x + y + z - b = 0, \\
\operatorname{mp}(DCA) &: x - y + z - b = 0, \\
\operatorname{mp}(DAB) &: x + y - z - b = 0.
\end{aligned}$$

Gọi $(x_0, y_0, z_0)$ là tọa độ của điểm $M$, ta được:

$$d_4^2(M, ABC) = \frac{1}{3}(x_0 + y_0 + z_0 - b)^2 \tag{1}$$
$$d_1^2(M, DBC) = \frac{1}{3}(-x_0 + y_0 + z_0 - b)^2 \tag{2}$$
$$d_2^2(M, DCA) = \frac{1}{3}(x_0 - y_0 + z_0 - b)^2 \tag{3}$$
$$d_3^2(M, DAB) = \frac{1}{3}(x_0 + y_0 - z_0 - b)^2 \tag{4}$$

Cộng vế với vế $(1), (2), (3)$ và $(4)$, ta được:

$$\sum_{i=1}^4 d_i^2 = \frac{4}{3}\left[x_0^2 + y_0^2 + z_0^2 - b(x_0 + y_0 + z_0) + b^2\right] = \frac{4}{3}\left[\left(x_0 - \frac{b}{2}\right)^2 + \left(y_0 - \frac{b}{2}\right)^2 + \left(z_0 - \frac{b}{2}\right)^2 + \frac{1}{4}b^2\right] \tag{5}$$

Điểm $M(x_0, y_0, z_0)$ thỏa mãn điều kiện bài toán khi và chỉ khi $\sum_{i=1}^4 d_i^2 = k^2$, tức là:

$$\frac{4}{3}OM^2 + \frac{1}{3}b^2 = k^2 \iff \frac{4}{3}OM^2 = k^2 - \frac{a^2}{6} \iff OM^2 = \frac{3}{4}\left(k^2 - \frac{a^2}{6}\right).$$

Ta đi đến kết luận:

a) Nếu $k > \dfrac{a\sqrt{6}}{6}$ thì quỹ tích của $M$ là mặt cầu $(S)$ tâm $O$, bán kính $\rho = \dfrac{\sqrt{3}}{2}\sqrt{k^2 - \dfrac{a^2}{6}}$.

b) Nếu $k = \dfrac{a\sqrt{6}}{6}$ thì $\{M\} = \{O\}$.

c) Nếu $k < \dfrac{a\sqrt{6}}{6}$ thì $\{M\} = \varnothing$.

*Cách 2 (Phương pháp véctơ):* Gọi $A', B', C'$ và $D'$ lần lượt là hình chiếu của điểm $M$ trên các mặt phẳng $(BCD), (CDA), (DAB)$ và $(ABC)$, bài toán đưa về hệ thức: Nếu $ABCD$ là một tứ diện đều tâm $O$ thì

$$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} + \overrightarrow{MD'} = \frac{4}{3}\overrightarrow{MO}.$$

*Nhận xét:* Bạn Tô Đông Vũ đã đưa ra 2 cách giải. Các bạn có lời giải tốt: Nguyễn Thanh Hải (Quảng Bình), Phạm Đình Trường (Hải Phòng), Vũ Thị Bích Hà (Thái Bình). — **Nguyễn Đăng Phát**

### Bài L1/202

**Đề bài:** Ánh sáng Mặt Trời chiếu song song với một bức tường thẳng đứng và tạo với phương thẳng đứng góc nhọn $\alpha$. Đứng trước tường, dùng một gương phẳng, một em bé chiếu ánh sáng vuông góc với mặt tường. Khi đó mặt phẳng của gương tạo với mặt đất một góc bằng bao nhiêu?

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-09-l1-202.svg' | relative_url }}" alt="Hình minh họa Bài L1/202 — Tia tới SI, tia phản xạ IR và pháp tuyến IN của gương">
  <figcaption>Hình minh họa Bài L1/202</figcaption>
</figure>

Ở hình vẽ trên, $SI$ là tia tới, $IR$ là tia phản xạ, $IN$ là pháp tuyến với mặt gương, $IZ$ là phương thẳng đứng. Mặt gương tạo với mặt đất một góc bằng góc $x$ giữa $IN$ và $IZ$.

$IR$ vuông góc với tường nên nằm ngang và cũng vuông góc với $IS$ vì tia tới song song với tường. Vậy $IR \perp \operatorname{mp}(SIZ)$ và góc $\widehat{SIN} = 45^\circ$. Muốn chiếu một điểm $N$ lên $IZ$, ta chiếu nó lên $\operatorname{mp}(SIZ)$ được điểm $M$ (nằm trên $IS$), rồi chiếu $M$ lên $IZ$ được điểm $H$; khi đó $H$ là hình chiếu của $N$ lên $IZ$.

Vậy:

$$\cos x = \frac{IH}{IN} = \frac{IH}{IM} \cdot \frac{IM}{IN} = \cos\alpha \cdot \frac{1}{\sqrt{2}},$$

hay

$$x = \arccos\left(\frac{\cos\alpha}{\sqrt{2}}\right).$$

*Nhận xét:* Có 5 em có lời giải đúng; đặc biệt có 2 em có lời giải tốt: Vũ Thị Bích Hà (11C PTTH chuyên Thái Bình) và Ngô Thành Trung (11A PTTH Lí Tự Trọng, Cần Thơ). — **OK**

### Bài L2/202

**Đề bài:** Có một ampe kế có nhiều thang đo, có độ chính xác cao, có những sơn riêng biệt cho từng thang đo. Dùng ampe kế này để đo cường độ dòng điện trong một đoạn mạch. Nếu sử dụng thang đo $10\,\text{mA}$ thì ampe kế chỉ $I_1 = 2{,}95\,\text{mA}$. Sau khi chuyển sang thang đo $3\,\text{mA}$, nó chỉ $I_2 = 2{,}90\,\text{mA}$. Hỏi cường độ dòng điện lúc trước khi mắc ampe kế là bao nhiêu?

**Lời giải:**

Gọi $U_0, R_0$ là hiệu điện thế và điện trở trước khi mắc ampe kế của đoạn mạch; $R_1, R_2$ là điện trở của ampe kế ứng với khi sử dụng thang đo $10\,\text{mA}$ và $3\,\text{mA}$. Với mọi thang đo nếu giả sử cường độ dòng điện qua ampe kế có giá trị bằng giới hạn đo thì khi đó hiệu điện thế giữa hai đầu ampe kế là cực đại và không đổi với mỗi thang đo khác nhau, do đó:

$$U_{\max} = 10 R_1 = 3 R_2 \tag{1}$$

Ta lại có:

$$I_1(R_0 + R_1) = U_0 \tag{2}$$
$$I_2(R_0 + R_2) = U_0 \tag{3}$$

Từ $(1), (2)$ và $(3)$ suy ra:

$$I_0 = \frac{U_0}{R_0} = \frac{R_2 - R_1}{I_2 R_2 - I_1 R_1} \cdot I_1 I_2 = \frac{7 I_1 I_2}{10 I_2 - 3 I_1} \approx 2{,}97\,\text{mA}.$$

*Nhận xét:* Có 15 bài giải đúng; bài giải ở trên dựa vào bài của em Ngô Thành Trung (11A1 PTTH Lí Tự Trọng, Cần Thơ), cùng các bài giải tốt từ Thái Bình, Nghệ An, Bình Định. — **MT**
