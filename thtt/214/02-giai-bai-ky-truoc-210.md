---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/210 – T10/210 và L1/210 – L2/210)"
slug: "02-giai-bai-ky-truoc-210"
section: "Giải bài kì trước"
author: "Tố Nguyên, Đặng Hùng Thắng, Vũ Kim Thủy, Nguyễn Đăng Phát, Nguyễn Văn Mậu, Nguyễn Khắc Minh, Đặng Viễn, MT"
issue: 214
month: "4"
year: 1995
magazine_pages: "2–8"
pages: "2–8"
lang: vi
permalink: /thtt/214/02-giai-bai-ky-truoc-210/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

## Bài T1/210

**Đề bài:** Tìm $x, y \in \mathbb{Z}$ sao cho $8x^3 = 3^y + 997$.

**Lời giải — Cách 1** *(của Đặng Thị Hồng Minh, 9T, Năng Khiếu, Hà Tĩnh)*:
$$8x^3 = 3^y + 997 \tag{1}$$

Từ $y \in \mathbb{Z} \implies 3^y + 997 > 0$. Từ (1) $\implies 8x^3 > 0 \implies x \in \mathbb{N}^*$.

Từ đó suy ra $y \in \mathbb{N}$.

- Nếu $y \ge 2 \implies 3^y \equiv 0 \pmod{9}$; $997 \equiv 7 \pmod{9}$.
  $$(1) \implies 8x^3 = (2x)^3 \equiv 7 \pmod{9}.$$
  Điều này mâu thuẫn vì với $n \in \mathbb{N}$ thì $n^3 \equiv 0, 1, 8 \pmod{9}$.
- Nếu $y = 1 \implies 8x^3 = 1000 \implies x = 5$ (thỏa mãn).
- Nếu $y = 0 \implies 8x^3 = 998 \implies x \notin \mathbb{N}$ (loại).

Vậy có duy nhất một bộ $(x, y)$ thỏa mãn (1) là $(x, y) = (5, 1)$.

**Cách 2** *(của Mai Thanh Bình, 8M, Mari Quyri, Hà Nội)*:

Ta có $8x^3 = 3^y + 997 \equiv 0 \pmod{8} \implies 3^y \equiv 3 \pmod{8} \implies y$ lẻ.

Đặt $y = 2k + 1 \implies 8x^3 = 3^{2k+1} + 997$
$$\iff 8x^3 = 3(9^k - 1) + 1000 \iff (2x)^3 - 10^3 = 3(9^k - 1). \tag{1}$$

- Xét $k > 0$:
  $$(1) \implies (2x)^3 - 10^3 \equiv 0 \pmod{3} \implies 2x \equiv 10 \pmod{3}$$
  $$\implies 4x^2 - 40x + 100 = (2x - 10)^2 \equiv 0 \pmod{3}$$
  $$\implies 4x^2 + 20x + 100 \equiv 0 \pmod{3}$$
  $$\implies (2x)^3 - 10^3 \equiv 0 \pmod{9}.$$
  Nhưng $(9^k - 1) \not\vdots 3$. Mâu thuẫn.
- Xét $k = 0$: từ (1) $\implies 2x = 10 \implies x = 5$.

Vậy ta có cặp nghiệm $(x, y) = (5, 1)$.

*Nhận xét:* Rất nhiều bạn học sinh THCS trên cả nước (Hà Bắc, Hà Tây, Hà Nội, Hải Hưng, Nam Hà, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Ngãi...) đã gửi lời giải đúng và tốt cho bài này. *— Tố Nguyên*

## Bài T2/210

**Đề bài:** Ba số thực $x, y, z$ đôi một khác nhau thỏa mãn điều kiện
$$(y - z)\sqrt[3]{1 - x^3} + (z - x)\sqrt[3]{1 - y^3} + (x - y)\sqrt[3]{1 - z^3} = 0.$$
Chứng minh rằng $(1 - x^3)(1 - y^3)(1 - z^3) = (1 - xyz)^3$.

**Lời giải** *(của các bạn Đào Trọng Thế 9T PTNK Hà Tĩnh, Nguyễn Ngọc Linh PTCS Đồng Mĩ Đồng Hới, Lê Huy Bình 9T Hà Tĩnh, Phùng Thanh Tùng 9CT Thái Bình, Đặng Ngọc Minh lớp 9 Toán Hải Hưng)*:

Ta dễ dàng chứng minh được: Nếu $a + b + c = 0$ thì $a^3 + b^3 + c^3 = 3abc$.

Đặt $a = (y - z)\sqrt[3]{1 - x^3}$, $b = (z - x)\sqrt[3]{1 - y^3}$ và $c = (x - y)\sqrt[3]{1 - z^3}$ ta có:
$$(y - z)^3(1 - x^3) + (z - x)^3(1 - y^3) + (x - y)^3(1 - z^3) = 3(x - y)(y - z)(z - x)\sqrt[3]{(1 - x^3)(1 - y^3)(1 - z^3)}.$$

Biến đổi vế trái ta được vế trái bằng:
$$3(1 - xyz)(x - y)(y - z)(z - x).$$

Vì $x, y, z$ là ba số khác nhau nên từ đó suy ra
$$1 - xyz = \sqrt[3]{(1 - x^3)(1 - y^3)(1 - z^3)}$$
hay $(1 - xyz)^3 = (1 - x^3)(1 - y^3)(1 - z^3)$.

*Nhận xét:* Tất cả các bạn tham gia giải bài này đều làm đúng và theo cách như trên. *— Đặng Hùng Thắng*

## Bài T3/210

**Đề bài:** $a, b, c$ là ba số tùy ý thuộc đoạn $[0, 1]$. Chứng minh rằng:
1) $a^2 + b^2 + c^2 \le 1 + a^2b + b^2c + c^2a$
2) $2(a^3 + b^3 + c^3) - (a^2b + b^2c + c^2a) \le 3$
3) $\dfrac{a}{bc + 1} + \dfrac{b}{ca + 1} + \dfrac{c}{ab + 1} \le 2$.

**Lời giải:**

**1)** Ta có:
$$a(1 - b) \ge a^2(1 - b), \qquad b(1 - c) \ge b^2(1 - c), \qquad c^2(1 - a) \ge c(1 - a) \text{ (hay } c(1 - a) \ge c^2(1 - a)\text{)}.$$
Suy ra:
$$(a^2 + b^2 + c^2) - (a^2b + b^2c + c^2a) \le a(1 - b) + b(1 - c) + c(1 - a) = (a + b + c) - (ab + bc + ca). \tag{1}$$
Mặt khác vì $(1 - a)(1 - b)(1 - c) + abc \ge 0 \implies$
$$1 \ge (a + b + c) - (ab + bc + ca). \tag{2}$$
So sánh (1) và (2) ta có đpcm.

Dấu bằng xảy ra khi và chỉ khi ở (1) và (2) đồng thời có dấu bằng. Dấu bằng ở (2) $\iff$ một số bằng $0$, một số bằng $1$.
- Nếu $a = 0, b = 1$ thì để (1) xảy ra dấu bằng ta có $c = 1$ hoặc $c = 0$.
- Nếu $a = 0, c = 1$ thì dấu bằng ở (1) luôn xảy ra với mọi $b$.

Vậy dấu bằng xảy ra khi và chỉ khi $a = 0, c = 1, b$ tùy ý; hoặc hoán vị vòng quanh: $b = 0, a = 1, c$ tùy ý; hoặc $c = 0, b = 1, a$ tùy ý.

**2)** Ta có:
$$(1 - a^2)(1 - b) + (1 - b^2)(1 - c) + (1 - c^2)(1 - a) \ge 0 \tag{3}$$
$$\implies 3 + a^2b + b^2c + c^2a \ge a^2 + b^2 + c^2 + a + b + c \ge 2(a^3 + b^3 + c^3) \text{ (đpcm)}. \tag{4}$$

Dấu bằng xảy ra khi và chỉ khi có dấu bằng ở (3) và (4). Dấu bằng ở (3) $\iff$ có hai số bằng $1$, chẳng hạn $a = b = 1$; khi đó dấu bằng ở (4) khi $c^2 = c \iff c = 0$ hoặc $1$.

Vậy dấu bằng $\iff$ cả ba số bằng $1$ hoặc hai số bằng $1$, số còn lại bằng $0$.

**3)** Không mất tổng quát ta giả sử $a \ge b \ge c$.

- Nếu $c = 0$ thì $\dfrac{a}{bc + 1} + \dfrac{b}{ca + 1} + \dfrac{c}{ab + 1} = a + b \le 2$, dấu bằng khi và chỉ khi $a = b = 1$.
- Nếu $c > 0$ ta có $(1 - a)(1 - c) \ge 0 \implies 1 + ac \ge a + c$. Khi đó:
  $$\frac{b}{ca + 1} \le \frac{b}{a + c} \le \frac{b}{b + c}.$$
  Tương tự $\dfrac{c}{ab + 1} \le \dfrac{c}{a + b} \le \dfrac{c}{b + c}$.
  Mặt khác $\dfrac{a}{bc + 1} < a \le 1$. Suy ra:
  $$\frac{a}{bc + 1} + \frac{b}{ca + 1} + \frac{c}{ab + 1} < 1 + \frac{b + c}{b + c} = 2.$$

Tóm lại $\dfrac{a}{bc + 1} + \dfrac{b}{ca + 1} + \dfrac{c}{ab + 1} \le 2$. Dấu bằng xảy ra $\iff$ một số bằng $0$ và hai số kia bằng $1$.

*Nhận xét:* 1) Rất đông các bạn tham gia giải bài này, chứng minh đúng nhưng ít bạn nêu chính xác tất cả các trường hợp dấu bằng (đặc biệt ở câu 1). 2) Một số bạn nhầm khi giả thiết $a \le b \le c$ cho cả ba câu; thực ra vai trò $a, b, c$ chỉ bình đẳng ở câu 3. 3) Một số bạn có lời giải tương đối hoàn chỉnh gồm Phạm Văn Thành (Thanh Hóa), Nguyễn Anh Hoa (Nam Hà), Nguyễn Khuyên Lân (Thanh Hóa), Trần Nam Dũng (Nghệ An), Lê Xuân Trung (Thanh Hóa). *— Đặng Hùng Thắng*

## Bài T4/210

**Đề bài:** Cho đường tròn nội tiếp tam giác $ABC$, tiếp xúc với cạnh $AB$ tại điểm $D$. Chứng minh rằng điều kiện cần và đủ để tam giác $ABC$ vuông tại $C$ là: $CA \cdot CB = 2 \cdot DA \cdot DB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-01-t4-210.svg' | relative_url }}" alt="Hình vẽ bài T4/210 đường tròn nội tiếp tam giác ABC">
  <figcaption>Hình vẽ bài T4/210</figcaption>
</figure>

**Lời giải:**

Gọi $E, F$ lần lượt là tiếp điểm của $(O)$ với các cạnh $BC, AC$.

Đặt $BC = a$, $AC = b$, $AB = c$ và $2p$ là chu vi tam giác. Do $BD = BE$, $CF = CE$ nên $AD + AF = 2p - 2a$. Suy ra $AD = p - a$. Tương tự $BD = p - b$.

Ta có:
$$\begin{aligned}
CA \cdot CB = 2DA \cdot DB &\iff ab = 2(p - a)(p - b) \\
&\iff 2ab = (2p - 2a)(2p - 2b) \\
&\iff 2ab = (b + c - a)(a + c - b) \\
&\iff 2ab = c^2 - (a - b)^2 \\
&\iff c^2 = a^2 + b^2 \\
&\iff \triangle ABC \text{ vuông tại } C.
\end{aligned}$$

*Nhận xét:* Đông đảo học sinh THCS từ nhiều tỉnh thành (Minh Hải, Long An, TP Hồ Chí Minh, Đồng Nai, Gia Lai, Quảng Ngãi, Quảng Nam – Đà Nẵng, Bình Định, Thừa Thiên – Huế, Quảng Bình, Hà Tĩnh, Nghệ An, Thanh Hóa, Nam Hà, Thái Bình, Hà Bắc, Hải Hưng, Hải Phòng, Vĩnh Phú, Hà Nội...) đã giải tốt bài toán này. *— Vũ Kim Thủy*

## Bài T5/210

**Đề bài:** Trên hai đường thẳng $a$ và $b$ cắt nhau ở điểm $C$ có hai động tử (chẳng hạn, hai bộ hành) chuyển động thẳng đều nhưng với vận tốc khác nhau: $A$ có vận tốc $v_1$ trên $a$ và $B$ có vận tốc $v_2$ trên $b$ ($v_1 \ne v_2$). Biết rằng $A$ và $B$ không gặp nhau ở $C$. Chứng minh rằng ở bất cứ thời điểm nào, đường tròn ngoại tiếp tam giác $ABC$ luôn luôn đi qua một điểm cố định $O$ nào đó, khác $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-02-t5-210.svg' | relative_url }}" alt="Hình vẽ bài T5/210 hai đường tròn (ABC) và (A1B1C) cắt nhau tại điểm cố định O">
  <figcaption>Hình vẽ bài T5/210</figcaption>
</figure>

**Lời giải:**

Gọi $A$ và $B$ là hai vị trí xác định nào đó của hai động tử; chẳng hạn, đó là hai vị trí xuất phát, ứng với thời điểm $t_0 = 0$; $A_1$ và $B_1$ là hai vị trí tương ứng của $A$ và $B$ ở thời điểm $t = t_1$. Thế thì ta có:
$$\frac{BB_1}{AA_1} = \frac{v_2(t_1 - t_0)}{v_1(t_1 - t_0)} = \frac{v_2}{v_1} \text{ (không đổi)}.$$

Gọi $O$ là giao điểm thứ hai của hai đường tròn $v(ABC)$ và $v_1(A_1B_1C)$ *(xem hình vẽ)*; dễ dàng chứng minh rằng $\triangle OAA_1 \sim \triangle OBB_1$. Từ đó suy ra:
$$\begin{cases} \widehat{A_1OB_1} = \widehat{AOB} = \widehat{ACB} = \varphi, \\ \dfrac{OB_1}{OA_1} = \dfrac{OB}{OA} = \dfrac{BB_1}{AA_1} = \dfrac{v_2}{v_1}; \end{cases}$$
tức là:
$$\begin{cases} (\overrightarrow{OA}, \overrightarrow{OB}) = (\overrightarrow{CA}, \overrightarrow{CB}) = \varphi \text{ (không đổi)}, \qquad (1) \\ \dfrac{OB}{OA} = \dfrac{v_2}{v_1} \text{ (không đổi)}. \qquad\qquad\qquad\quad (2) \end{cases}$$

Suy ra $O$ cố định vì theo (1) và (2), $O$ là một trong hai giao điểm $O$ và $O'$ của hai đường tròn xác định: đường tròn $v(ABC)$ và đường tròn Apôlôniút $(\alpha)$, quỹ tích những điểm $M$ sao cho $\dfrac{MB}{MA} = \dfrac{v_2}{v_1}$. (Chú ý rằng nếu $(\overrightarrow{OA}, \overrightarrow{OB}) = (\overrightarrow{CA}, \overrightarrow{CB}) = \varphi$ thì $(\overrightarrow{O'A}, \overrightarrow{O'B}) = -(\overrightarrow{OA}, \overrightarrow{OB}) = -\varphi$ và do đó, giao điểm thứ hai $O'$ của hai đường tròn trên không thỏa mãn (1)). Ta được đ.p.c.m.

*Nhận xét:* 1) Số bạn tham gia giải bài này không nhiều, phản ánh sự lúng túng với dạng toán chứng minh sự tồn tại của một điểm cố định. 2) Một số bạn quy về chứng minh tâm các đường tròn thẳng hàng trên đường thẳng $\Delta$ cố định nhưng chứng minh quá phức tạp và thiếu chặt chẽ. 3) Các bạn có lời giải tốt gồm Đặng Anh Tuấn (Trần Phú, Hải Phòng — chỉ ra thêm $O$ là tâm phép vị tự – quay tỉ số $k = \dfrac{v_2}{v_1}$, góc quay $(CA, CB) = \varphi$ biến $a$ thành $b$), Đặng Thị Hải Hà, Nguyễn Bá Dũng (Hải Phòng), Nguyễn Anh Hoa (Nam Định), Nguyễn Tuấn Minh, Phùng Thanh Tùng (Thái Bình), Phạm Anh Tuấn, Lưu Văn Thịnh (Thanh Hóa). *— Nguyễn Đăng Phát*

## Bài T6/210

**Đề bài:** Tính tổng
$$\sum_{k=1}^{n} \frac{2^{k+1}\cos 2^k}{1 - \cos 2^{k+1}}.$$

**Lời giải** *(của đa số các bạn)*:

Gọi tổng cần tính là $S$. Khi đó:
$$\begin{aligned}
S &= \sum_{k=1}^{n} \frac{2^{k+1}\cos 2^k}{1 - \cos 2^{k+1}} = \sum_{k=1}^{n} \left(\frac{2^{k+1}(\cos 2^k + 1)}{1 - \cos 2^{k+1}} - \frac{2^{k+1}}{1 - \cos 2^{k+1}}\right) \\
  &= \sum_{k=1}^{n} \left(\frac{2^{k+1}(\cos 2^k + 1)}{1 - 2\cos^2 2^k + 1} - \frac{2^{k+1}}{1 - \cos 2^{k+1}}\right) \\
  &= \sum_{k=1}^{n} \left(\frac{2^k}{1 - \cos 2^k} - \frac{2^{k+1}}{1 - \cos 2^{k+1}}\right) = \frac{2}{1 - \cos 2} - \frac{2^{n+1}}{1 - \cos 2^{n+1}}.
\end{aligned}$$

*Nhận xét:* Các bạn gửi lời giải đến đều dùng cách phân tích mỗi số hạng thành hiệu hai số hạng liên tiếp của một dãy; rất nhiều bạn ở khắp các tỉnh thành (Phú Yên, Quảng Bình, Huế, Nghệ An, Quảng Trị, Quảng Nam – Đà Nẵng, Vĩnh Phú, Hải Phòng, Nam Hà, Minh Hải, Đắc Lắc, Hà Tây, Hải Hưng, Hà Nội, Hà Tĩnh, Quảng Ninh, Thanh Hóa, Khánh Hòa, Ninh Thuận...) đã giải đúng và ngắn gọn. *— Nguyễn Văn Mậu*

## Bài T7/210

**Đề bài:** Cho dãy số $\{u_n\}_{n=1}^{\infty}$ thỏa mãn điều kiện:
$$0 < u_n < 1 \quad \text{và} \quad u_{n+1}(1 - u_n) > \frac{1}{4} \quad \text{với mọi } n = 1, 2, 3, \dots$$
Tìm $\lim\limits_{n \to \infty} u_n$.

**Lời giải:**

Với mỗi $n = 1, 2, 3, \dots$ áp dụng bất đẳng thức Côsi cho $2$ số dương $1 - u_n$ và $u_{n+1}$ ta được:
$$u_{n+1} + (1 - u_n) \ge 2\sqrt{u_{n+1}(1 - u_n)} > 2 \cdot \frac{1}{2} = 1 \quad \forall n \in \mathbb{N}^*$$
$$\implies u_{n+1} > u_n \quad \forall n \in \mathbb{N}^* \implies \text{dãy } \{u_n\} \text{ là dãy tăng.}$$

Hơn nữa, theo giả thiết, $\{u_n\}$ là dãy bị chặn. Suy ra tồn tại $\lim\limits_{n \to \infty} u_n$.

Đặt $\lim\limits_{n \to \infty} u_n = u$. Từ giả thiết $u_{n+1}(1 - u_n) > \dfrac{1}{4}\;\; \forall n \in \mathbb{N}^*$ ta có:
$$\lim_{n \to \infty} u_{n+1}\left(1 - \lim_{n \to \infty} u_n\right) \ge \frac{1}{4}, \quad \text{hay } u(1 - u) \ge \frac{1}{4} \iff \left(u - \frac{1}{2}\right)^2 \le 0 \iff u = \frac{1}{2}.$$

Vậy $\lim\limits_{n \to \infty} u_n = \dfrac{1}{2}$.

*Nhận xét:* Rất nhiều bạn trên cả nước gửi lời giải đúng; chỉ có 3 bạn giải sai do ngộ nhận trong đánh giá giới hạn và 1 bạn quên chứng minh sự tồn tại của $\lim u_n$. *— Nguyễn Khắc Minh*

## Bài T8/210

**Đề bài:** Giả sử có một đường tròn được chia thành $35$ cung bằng nhau bởi $35$ điểm. Người ta tô tất cả các điểm đó bởi hai màu sao cho mỗi điểm chỉ được tô bằng một màu. Chứng minh rằng tồn tại $5$ điểm cùng màu và là các đỉnh của hai tam giác cân có chung đúng một đỉnh.

**Lời giải:**

Ta chứng minh bằng phản chứng. Giả sử không có $5$ điểm nào cùng màu là các đỉnh của hai tam giác cân có chung đúng một đỉnh (1).

Gọi hai màu đem tô là xanh và đỏ và giả sử có $N$ điểm xanh, ta có $(35 - N)$ điểm đỏ và số dây $X\text{–Đ}$ (kí hiệu $X\text{–Đ}$, $X\text{–}X$, $\text{Đ–Đ}$ lần lượt là các dây cung có một đầu xanh một đầu đỏ, hai đầu xanh, hai đầu đỏ) là $N(35 - N)$ (2).

Gọi mỗi trục nối tâm đường tròn với mỗi điểm xanh là trục xanh, với mỗi điểm đỏ là trục đỏ. Do (1) nên ứng với trục xanh $d$ có nhiều nhất một dây $X\text{–}X$ nhận $d$ làm trục đối xứng. Như vậy, còn lại $(N - 3)$ điểm xanh đều có điểm đối xứng qua $d$ là điểm đỏ, và có ít nhất $(N - 3)$ dây $X\text{–Đ}$ nhận $d$ làm trục đối xứng.

Do $35$ lẻ nên mỗi dây đều có một trục đối xứng hoặc xanh hoặc đỏ duy nhất, do đó ứng với $N$ trục xanh có ít nhất $N(N - 3)$ dây $X\text{–Đ}$ nhận trục xanh làm trục đối xứng. Tương tự, số dây $X\text{–Đ}$ nhận trục đỏ làm trục đối xứng ít nhất là $(35 - N)(35 - N - 3)$. Kết hợp với (2), ta có:
$$N(N - 3) + (35 - N)(32 - N) \le N(35 - N) \iff 3N^2 - 105N + 35 \cdot 32 \le 0. \tag{3}$$

Do hệ số của $N^2$ dương và $\Delta < 0$ nên tam thức ở vế trái của (3) luôn dương hay (3) không xảy ra. Vậy (1) không xảy ra và ta có đpcm.

*Nhận xét:* Có ít bạn gửi bài giải, trong đó 9 bài giải đúng; phần lớn không dùng phản chứng nên lời giải dài dòng. Bạn đọc có thể vận dụng lời giải trên để mở rộng bài toán cho $(2n + 1)$ điểm chia đường tròn, $(2k + 1)$ điểm cùng màu là các đỉnh của $k$ tam giác cân với $1$ đỉnh chung duy nhất sao cho $k \le \left[\dfrac{2n + 5}{8}\right]$. *— Đặng Viễn*

## Bài T9/210

**Đề bài:** Cho hai đường tròn $(O; R)$ và $(O'; R')$ với $R > R'$ cắt nhau tại hai điểm $A$ và $B$. Hai tiếp tuyến chung ngoài $MM'$ và $NN'$ ($M, N \in (O)$; $M', N' \in (O')$). Dây $MN$ cắt $OO'$ ở $C$; dây $M'N'$ cắt $OO'$ ở $D$. Chứng minh tứ giác $ACBD$ là hình thoi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-03-t9-210.svg' | relative_url }}" alt="Hình vẽ bài T9/210 hai đường tròn cắt nhau và tứ giác ACBD">
  <figcaption>Hình vẽ bài T9/210</figcaption>
</figure>

**Lời giải:**

Ta có $\dfrac{OM}{O'M'} = \dfrac{R}{R'} = \dfrac{ON}{O'N'}$; từ các tiếp tuyến $MM'$, $NN'$ ta lại có $OM \parallel O'M'$; $ON \parallel O'N'$ nên $\widehat{MON} = \widehat{M'O'N'}$. Suy ra $\triangle MOM' \sim \triangle NO'N'$ (hay $\triangle OMN \sim \triangle O'M'N'$), và ta có $\widehat{M_1} = \widehat{M'_1}$ (trong đó $\widehat{M_1} = \widehat{OMN}$, $\widehat{M'_1} = \widehat{O'M'N'}$).

Do đó, $\widehat{CMM'} + \widehat{MM'D} = (90^\circ - \widehat{M_1}) + (90^\circ + \widehat{M'_1}) = 180^\circ$, và $MN \parallel M'N'$; hay $MM'N'N$ là hình thang.

Gọi $I, K$ là các giao điểm của đường thẳng $AB$ tương ứng với $MM', NN'$, ta có $\overline{IM}^2 = \overline{IA} \cdot \overline{IB} = \overline{IM'}^2$ (tính chất của tiếp tuyến và cát tuyến kẻ từ $I$), nên $IM = IM'$ hay $I$ là trung điểm của $MM'$ (1). Tương tự, $K$ là trung điểm của $NN'$, suy ra $IK$ là đường trung bình của hình thang $MM'N'N$. Vậy $IK \parallel MN$ (2).

Gọi $H$ là giao điểm của $IK$ với $CD$, từ (1) và (2), ta có $H$ là trung điểm của $CD$. Hơn nữa $H$ là trung điểm của $AB$ (tính chất của dây chung và đường nối tâm (3)), nên $ACBD$ là hình bình hành. Từ (3), ta lại có $AB \perp CD$ nên $ACBD$ là hình thoi.

*Nhận xét:* Có 167 bài giải, tất cả đều giải đúng. Các bạn có lời giải tốt gồm Phan Mạnh Hà (Bắc Thái), Phan Duy Hùng (Quảng Bình), Mai Thanh Bình (Hà Nội). *— Đặng Viễn*

## Bài T10/210

**Đề bài:** Cho hình lăng trụ tứ giác $ABCD.A_1B_1C_1D_1$. Một mặt phẳng $(\alpha)$ thay đổi song song với hai đáy lăng trụ, cắt các đoạn thẳng $AB_1, BC_1, CD_1$ và $DA_1$ lần lượt ở các điểm $M, N, P$ và $Q$. Hãy xác định vị trí của mặt phẳng $(\alpha)$ sao cho tứ giác $MNPQ$ có diện tích nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-04-t10-210.svg' | relative_url }}" alt="Hình vẽ bài T10/210 lăng trụ tứ giác và thiết diện MNPQ">
  <figcaption>Hình vẽ bài T10/210</figcaption>
</figure>

**Lời giải** *(của Lê Minh Hiếu, lớp 11T, Lam Sơn, Thanh Hóa)*:

Giả sử $(\alpha)$ cắt các cạnh bên $AA_1, BB_1, CC_1$ và $DD_1$ ở $A', B', C'$ và $D'$ *(xem hình vẽ)*, thế thì ta có:
$$\frac{AA'}{AA_1} = \frac{BB'}{BB_1} = \frac{CC'}{CC_1} = \frac{DD'}{DD_1}.$$

Đặt $\dfrac{AA'}{AA_1} = x$ và $s(ABCD) = S$; thế thì $s(A'B'C'D') = S$.

Theo định lí Ta-lét ta có:
$$\frac{A'M}{A'B'} = \frac{AM}{AB_1} = \frac{AA'}{AA_1} = x; \qquad \frac{A'Q}{A'D'} = \frac{A_1Q}{A_1D} = \frac{A_1A'}{A_1A} = 1 - x.$$

Do đó ta được:
$$\frac{s(A'MQ)}{s(A'B'D')} = \frac{A'M}{A'B'} \cdot \frac{A'Q}{A'D'} = x(1 - x) \implies s(A'MQ) = x(1 - x)s(A'B'D'). \tag{1}$$

Chứng minh tương tự, ta có:
$$s(B'MN) = x(1 - x)s(B'A'C'), \tag{2}$$
$$s(C'NP) = x(1 - x)s(C'B'D'), \tag{3}$$
$$s(D'PQ) = x(1 - x)s(D'C'A'). \tag{4}$$

Từ (1), (2), (3) và (4), ta được:
$$\begin{aligned}
s(MNPQ) &= s(A'B'C'D') - s(A'MQ) - s(B'MN) - s(C'NP) - s(D'PQ) \\
        &= S - x(1 - x)\left[s(A'B'D') + s(B'A'C') + s(C'B'D') + s(D'C'A')\right] \\
        &= S - 2x(1 - x)S = S(1 - 2x + 2x^2) = S\left[\frac{1}{2} + 2\left(x - \frac{1}{2}\right)^2\right] \ge \frac{S}{2}.
\end{aligned}$$

Vậy $s(MNPQ)$ đạt min bằng $\dfrac{S}{2} \iff x = \dfrac{1}{2}$ hay $A'$ là trung điểm của $AA_1$, cũng tức là mặt phẳng $(\alpha)$ song song cách đều hai đáy của lăng trụ tứ giác đã cho.

*Nhận xét:* Nhiều bạn giải đúng nhưng nhìn chung còn rườm rà; lời giải của bạn Lê Minh Hiếu ngắn gọn, chặt chẽ và mạch lạc nhất. *— Nguyễn Đăng Phát*

## Bài L1/210

**Đề bài:**
- Với những vận tốc không đổi, anh $X$ đi theo đường tam giác kín $ABCA$, chị $Y$ đi theo đường tam giác kín $BCDB$, với $AB \parallel CD$, $\widehat{ABC} = \widehat{BCD} = 90^\circ$ và $AB = \dfrac{4}{3}BC$.
- Lúc $t_1$ anh $X$ ra đi từ $A$ và chị $Y$ ra đi từ $B$. Lúc $t_2$ anh $X$ đi qua $B$ và chị $Y$ đi qua $C$. Khoảng cách ngắn nhất giữa $2$ người trong khoảng thời gian $(t_2 - t_1)$ này là $960\text{ m}$.

1) Lúc $t_3$ anh $X$ đi qua $C$ thì chị $Y$ đi qua $D$. Tính khoảng cách ngắn nhất giữa $2$ người trong khoảng thời gian $(t_3 - t_2)$ này.
2) Tính khoảng cách ngắn nhất giữa $2$ người khi anh $X$ đi nốt đoạn $CA$ và chị $Y$ đi nốt đoạn $DB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-05-l1-210.svg' | relative_url }}" alt="Hình vẽ bài L1/210 hai đường tam giác ABCA và BCDB">
  <figcaption>Hình vẽ bài L1/210</figcaption>
</figure>

**Hướng dẫn giải:**

Dựa vào điều kiện đề bài (xét trong khoảng thời gian $t_3 - t_2$) suy ra:
$$\frac{BC}{CD} = \frac{v_X}{v_Y} = \frac{AB}{BC} = \frac{4}{3}.$$

Từ đó, nhận xét rằng quá trình diễn ra trong khoảng thời gian $(t_3 - t_2)$ đồng dạng với quá trình xảy ra trong khoảng thời gian $(t_2 - t_1)$ theo tỉ số $\dfrac{3}{4}$ (giá trị vận tốc vẫn như nhau). Gọi khoảng cách ngắn nhất giữa hai người trong khoảng thời gian $(t_3 - t_2)$ là $l_{\min}$, ta có:
$$\frac{l_{\min}}{960} = \frac{3}{4} \implies l_{\min} = 960 \cdot \frac{3}{4} = 720\text{ m}.$$

Xét $2$ tam giác $ABC$ và $BCD$ có $\dfrac{AB}{BC} = \dfrac{BC}{CD}$; $\widehat{ABC} = \widehat{BCD} = 1\text{v} \implies$ hai tam giác đồng dạng $\implies \widehat{DBC} = \widehat{CAB} \implies \widehat{CEB} = 1\text{v}$.
$$\implies \frac{CE}{DE} = \operatorname{tg}\widehat{CBD} = \operatorname{tg}\widehat{BCA} = \frac{AB}{BC} = \frac{v_X}{v_Y}.$$
Suy ra hai anh chị sẽ gặp nhau tại $E \implies$ khoảng cách ngắn nhất trong quá trình đó là $l'_{\min} = 0$.

*Nhận xét:* Nhiều em giải đúng và gọn bằng các tính chất hình học (đại diện từ Vĩnh Phú, Nghệ An, Thanh Hóa, Bình Định, Hải Phòng, Thái Bình, Quảng Ngãi, Hải Hưng).

## Bài L2/210

**Đề bài:** Có các thanh điện trở bằng nhau được lắp thành các cạnh của các hình như hình vẽ: H.1 do $4$ thanh tạo thành; H.2 do $6$ thanh tạo thành; H.3 do $8$ thanh tạo thành; H.4 do $12$ thanh tạo thành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-06-l2-210.svg' | relative_url }}" alt="Hình vẽ bài L2/210 bốn mạng điện trở H.1, H.2, H.3, H.4">
  <figcaption>Các mạng điện trở H.1, H.2, H.3 và H.4</figcaption>
</figure>

Giả sử lấy nguồn điện $U = 6\text{ V}$ nối vào hai điểm $A, B$ của H.1 thì người ta đo được dòng điện do nguồn phát ra là $2\text{ A}$. Hỏi nguồn điện trên sẽ phát dòng là bao nhiêu khi nối hai cực của nó vào các điểm $A, B$ của các hình còn lại?

*Ghi chú:* Câu hỏi này có thể mở rộng cho tất cả các cặp điểm còn lại từ H.1 đến H.4.

**Hướng dẫn giải:**

Trước hết tính điện trở một thanh căn cứ vào H.1 $\left(R_{\text{tm}} = \dfrac{U}{I} \text{ và } R_{\text{tm}} = \dfrac{3}{4}r\right)$. Sau đó với từng trường hợp cụ thể vẽ lại sơ đồ mạch điện (dựa vào tính đối xứng của mạch) và áp dụng công thức $I = \dfrac{U}{R_{\text{tm}}}$ suy ra kết quả muốn tìm.

Kết quả sẽ là:
$$r = 4\,\Omega; \qquad I_2 = 3\text{ A}; \qquad I_3 = \frac{45}{16}\text{ A}; \qquad I_4 = \frac{18}{7}\text{ A}.$$

*Nhận xét:* Nhiều bạn ở Vĩnh Long, Hà Nội, Vĩnh Phú, Long An, Phú Yên, Thừa Thiên – Huế, Nghệ An đã có lời giải đúng và gọn. *— MT*
