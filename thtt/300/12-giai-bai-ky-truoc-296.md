---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 296)"
slug: "12-giai-bai-ky-truoc-296"
section: "Giải bài kì trước"
author: "THTT"
issue: 300
month: "06"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/300/12-giai-bai-ky-truoc-296/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/296

**Đề bài.** Cho số nguyên $a > 32$. Chứng minh rằng tồn tại số tự nhiên $k$ thỏa mãn $a^{40} < k < a^{41}$ sao cho $k$ tận cùng bằng ít nhất $61$ chữ số $0$.

**Lời giải.** *(Theo Việt Hải)*

Số các số tự nhiên nằm giữa $a^{40}$ và $a^{41}$ là $m = a^{41} - a^{40} - 1$. Ta có:
$$m + 1 = a^{40}(a - 1) \ge 33^{40}\cdot 32 = (33^2)^{20}\cdot 32 = 1089^{20}\cdot 32.$$
Do $1089 > 1000 = 10^3$, suy ra:
$$m > 1089^{20}\cdot 30 > (10^3)^{20}\cdot 30 = 3\cdot 10^{61}.$$
Vì giữa $a^{40}$ và $a^{41}$ có hơn $3\cdot 10^{61}$ số tự nhiên liên tiếp, nên trong khoảng này tồn tại ít nhất $3$ số chia hết cho $10^{61}$, tức là tận cùng bằng ít nhất $61$ chữ số $0$.

*(Đông đảo bạn đọc THCS trên cả nước gửi lời giải đúng và gọn.)*

---

## Bài T2/296

**Đề bài.** Chứng minh rằng:
$$\frac{1}{6} < \frac{3 - \sqrt{6 + \sqrt{6 + \dots + \sqrt{6}}}}{3 - \sqrt{6 + \sqrt{6 + \dots + \sqrt{6}}}} < \frac{5}{27},$$
trong đó ở tử số có $n$ dấu căn và ở mẫu số có $n - 1$ dấu căn ($n \ge 2$).

**Lời giải.** *(Theo Nguyễn Viết Hoàng / Tố Nguyên)*

Đặt $a = \sqrt{6 + \sqrt{6 + \dots + \sqrt{6}}}$ ($n$ dấu căn). Khi đó biểu thức gồm $n - 1$ dấu căn ở mẫu số chính là $a^2 - 6$. Do đó giá trị vế giữa là:
$$A = \frac{3 - a}{3 - (a^2 - 6)} = \frac{3 - a}{9 - a^2} = \frac{1}{3 + a}.$$
Ta chứng minh $2{,}4 < a < 3$:
- Với $n = 1$: $\sqrt{6} < \sqrt{9} = 3$; quy nạp: nếu biểu thức $n - 1$ căn nhỏ hơn $3$ thì $a < \sqrt{6 + 3} = 3$.
- Mặt khác $a > \sqrt{6} > \sqrt{5{,}76} = 2{,}4$.

Suy ra $5{,}4 < 3 + a < 6$, do đó:
$$\frac{1}{6} < \frac{1}{3 + a} < \frac{1}{5{,}4} = \frac{5}{27}.$$

**Nhận xét.** Bạn Nguyễn Thế Tiên nêu tổng quát cho mọi số thực $k > 1$ (thay $6$ bằng $k(k - 1)$ và $3$ bằng $k$):
$$\frac{1}{2k} < \frac{k - \sqrt{k(k - 1) + \dots + \sqrt{k(k - 1)}}}{k - \sqrt{k(k - 1) + \dots + \sqrt{k(k - 1)}}} < \frac{2k - 1}{k(4k - 3)}.$$

---

## Bài T3/296

**Đề bài.** Gọi $x_0$ là một nghiệm thực của phương trình $x^5 - x^3 + x - 2 = 0$. Chứng minh rằng $\sqrt[6]{3} < x_0 < \sqrt[6]{4}$.

**Lời giải.** *(Theo Vũ Đình Hòa)*

Trước hết thấy $x_0 \ne 0$ và $x_0 \ne 1$. Từ $x_0^5 - x_0^3 + x_0 = 2$:
- Nếu $x_0 < 0$ thì vế trái $x_0(x_0^4 - x_0^2 + 1) < 0 < 2$, vô lí. Vậy $x_0 > 0$.
- Nhân hai vế phương trình với $x_0 + \dfrac{1}{x_0} > 0$:
$$x_0^6 + 1 = 2\left(x_0 + \frac{1}{x_0}\right).$$
Vì $x_0 > 0$ và $x_0 \ne 1$, theo bất đẳng thức Cô-si ta có $x_0 + \dfrac{1}{x_0} > 2$, suy ra $x_0^6 + 1 > 4 \Rightarrow x_0^6 > 3 \Rightarrow x_0 > \sqrt[6]{3}$.
- Chia hai vế phương trình cho $x_0^3 > 0$:
$$x_0^2 - 1 + \frac{1}{x_0^2} = \frac{2}{x_0^3} \Rightarrow \frac{2}{x_0^3} + 1 = x_0^2 + \frac{1}{x_0^2}.$$
Do $x_0 > 1$ nên $x_0^2 + \dfrac{1}{x_0^2} > 2$, suy ra $\dfrac{2}{x_0^3} > 1 \Rightarrow x_0^3 < 2 \Rightarrow x_0^6 < 4 \Rightarrow x_0 < \sqrt[6]{4}$.

Vậy $\sqrt[6]{3} < x_0 < \sqrt[6]{4}$.

**Nhận xét.** Phương trình có thể phân tích thành $(x^2 - x + 1)(x^3 + x^2 - x - 2) = 0$, nên $x_0$ cũng là nghiệm thực duy nhất của $x^3 + x^2 - x - 2 = 0$.

---

## Bài T4/296

**Đề bài.** Cho $a, b, c$ là độ dài ba cạnh của một tam giác và $n > 1$ là số nguyên. Chứng minh rằng:
$$a^n b(a - b) + b^n c(b - c) + c^n a(c - a) \ge 0.$$

**Lời giải.** *(Theo Hồ Quang Vinh)*

Ta chứng minh bất đẳng thức bằng quy nạp theo $n \ge 2$.

- **Bước cơ sở ($n = 2$):** Đặt $2x = b + c - a$, $2y = c + a - b$, $2z = a + b - c$ với $x, y, z > 0$, khi đó $a = y + z$, $b = z + x$, $c = x + y$. Khai triển và thu gọn vế trái:
$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) = 2xyz\left(\frac{x^2}{y} + \frac{y^2}{z} + \frac{z^2}{x} - x - y - z\right).$$
Theo bất đẳng thức Cô-si:
$$\frac{x^2}{y} + y \ge 2x, \quad \frac{y^2}{z} + z \ge 2y, \quad \frac{z^2}{x} + x \ge 2z.$$
Cộng ba bất đẳng thức này suy ra $\dfrac{x^2}{y} + \dfrac{y^2}{z} + \dfrac{z^2}{x} \ge x + y + z$, do đó vế trái không âm.

- **Bước quy nạp:** Giả sử bất đẳng thức đúng với $n \ge 2$, tức là $a^n b(a - b) + b^n c(b - c) + c^n a(c - a) \ge 0$. Do tính hoán vị vòng quanh của $a, b, c$, không mất tính tổng quát giả sử $c \le b \le a$ (hoặc $b$ nằm giữa $a$ và $c$; trường hợp $a \le b \le c$ chứng minh tương tự khi đảo chiều bất đẳng thức trung gian). Từ giả thiết quy nạp ta có:
$$b^n c(b - c) \ge -a^n b(a - b) - c^n a(c - a).$$
Nhân hai vế với $b > 0$ rồi cộng thêm $a^{n+1}b(a - b) + c^{n+1}a(c - a)$, ta được:
$$a^{n+1}b(a - b) + b^{n+1}c(b - c) + c^{n+1}a(c - a) \ge a^n b(a - b)^2 + c^n a(c - a)(c - b).$$
Vì $c \le b \le a$ nên $(c - a)(c - b) \ge 0$ và $(a - b)^2 \ge 0$, suy ra vế phải không âm.

Theo nguyên lí quy nạp, bất đẳng thức đúng với mọi số nguyên $n > 1$. Dấu bằng xảy ra khi và chỉ khi $a = b = c$ (tam giác đều).

---

## Bài T5/296

**Đề bài.** Cho tam giác $ABC$, $M$ là trung điểm của cạnh $BC$. Tia phân giác ngoài của góc $A$ cắt đường thẳng $BC$ tại $D$. Đường tròn ngoại tiếp tam giác $ADM$ cắt các đường thẳng $AB, AC$ lần lượt tại $E$ và $F$ ($E, F$ khác $A$). Gọi $N$ là trung điểm của $EF$. Chứng minh rằng $MN \parallel AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/t5-296.svg' | relative_url }}" alt="Hình vẽ lời giải bài T5/296">
  <figcaption>Minh họa lời giải bài T5/296</figcaption>
</figure>

**Lời giải.** *(Theo Vũ Kim Thủy)*

Lấy điểm $K$ đối xứng với $F$ qua $M$. Vì $M$ là trung điểm của cả $BC$ và $FK$ nên tứ giác $FBKC$ là hình bình hành, suy ra $FC \parallel BK$.

Do $AD$ là phân giác ngoài của góc $A$ và tứ giác $AEMF$ nội tiếp đường tròn $(ADM)$, ta có $ME = MF$ (hai dây căng các cung bằng nhau ứng với các góc nội tiếp bằng nhau tại $A$).

Từ $FC \parallel BK$ suy ra $\widehat{BKM} = \widehat{MFA}$. Mặt khác, do $A, E, M, F$ đồng viên, $\widehat{MFA} = \widehat{AEM} = \widehat{BEM}$. Vậy $\widehat{BKM} = \widehat{BEM}$, suy ra tứ giác $BMKE$ nội tiếp.

Từ tứ giác $BMKE$ nội tiếp và $AEMF$ nội tiếp, ta thu được:
$$\widehat{BEK} = \widehat{BMK} = \widehat{FMD} = \widehat{FAD} = \widehat{DAE}.$$
Do hai góc ở vị trí so le trong (hoặc đồng vị tùy vị trí điểm) bằng nhau, suy ra $EK \parallel AD$.

Trong tam giác $FEK$, $M$ là trung điểm $FK$ và $N$ là trung điểm $EF$ nên $MN$ là đường trung bình, suy ra $MN \parallel EK$. Kết hợp với $EK \parallel AD$ ta có $MN \parallel AD$ (đpcm).

---

## Bài T6/296

**Đề bài.** Gọi $p_k$ là số nguyên tố thứ $k$ ($p_1 = 2, p_2 = 3, p_3 = 5, \dots$). Chứng minh rằng với mọi số nguyên dương $n$, phương trình:
$$2nx^2 + 9n(p_{n+1} + p_{n+2})x + 1945n^3 = 2001x^3$$
luôn có nghiệm dương không nhỏ hơn $n$.

**Lời giải.** *(Theo Nguyễn Văn Tiến / Đặng Hùng Thắng)*

Trước hết ta chứng minh $p_{n+1} + p_{n+2} \ge 6n$ với mọi $n \ge 1$:
- Với $n = 1$: $p_2 + p_3 = 3 + 5 = 8 \ge 6$.
- Với $n = 2$: $p_3 + p_4 = 5 + 7 = 12 \ge 12$.
- Với $k \ge 2$, xét $3$ số nguyên tố lẻ liên tiếp $p_{k+1} < p_{k+2} < p_{k+3}$ (đều lớn hơn $3$). Hiệu $p_{k+3} - p_{k+1}$ là số chẵn; nếu $p_{k+3} - p_{k+1} = 4$ thì $p_{k+1}, p_{k+1} + 2, p_{k+1} + 4$ là $3$ số lẻ liên tiếp nên chắc chắn có một số chia hết cho $3$, vô lí vì cả ba đều là số nguyên tố lớn hơn $3$. Do đó $p_{k+3} - p_{k+1} \ge 6$.
- Suy ra $(p_{k+2} + p_{k+3}) - (p_{k+1} + p_{k+2}) = p_{k+3} - p_{k+1} \ge 6$. Bằng quy nạp, $p_{n+1} + p_{n+2} \ge 6n$ với mọi $n \ge 1$.

Xét hàm số liên tục trên $\mathbb{R}$:
$$f(x) = 2001x^3 - 2nx^2 - 9n(p_{n+1} + p_{n+2})x - 1945n^3.$$
Tại $x = n$, ta có:
$$f(n) = (2001 - 2 - 1945)n^3 - 9n^2(p_{n+1} + p_{n+2}) = 54n^3 - 9n^2(p_{n+1} + p_{n+2}) = 9n^2\big(6n - (p_{n+1} + p_{n+2})\big) \le 0.$$
Mặt khác $\lim_{x \to +\infty} f(x) = +\infty$, nên tồn tại $b > n$ sao cho $f(b) > 0$. Vì $f$ liên tục trên $[n, b]$ và $f(n) \le 0 < f(b)$, phương trình $f(x) = 0$ luôn có ít nhất một nghiệm $x_0 \in [n, b)$, tức là nghiệm dương không nhỏ hơn $n$.

---

## Bài T7/296

**Đề bài.** Cho góc $\alpha \in \left(0, \dfrac{\pi}{2}\right)$ và dãy số $(u_n)$ xác định bởi $u_1 > 0$ và:
$$u_{n+1} = u_n \sin^2\alpha + \frac{2002\cos^2\alpha}{u_n^{\operatorname{tg}^2\alpha}} \quad (n = 1, 2, \dots).$$
Chứng minh rằng dãy số $(u_n)$ có giới hạn hữu hạn và tìm giới hạn đó.

**Lời giải.** *(Theo Nguyễn Minh Đức)*

Đặt $f(u) = u\sin^2\alpha + \dfrac{2002\cos^2\alpha}{u^{\operatorname{tg}^2\alpha}}$ với $u > 0$. Đạo hàm của $f$ là:
$$f'(u) = \sin^2\alpha - 2002\cos^2\alpha\cdot \operatorname{tg}^2\alpha \cdot u^{-\operatorname{tg}^2\alpha - 1} = \sin^2\alpha\left(1 - 2002\,u^{-1/\cos^2\alpha}\right).$$
Do đó $f'(u) = 0 \iff u = 2002^{\cos^2\alpha} = L$. Ta có $f'(u) < 0$ trên $(0, L)$ và $f'(u) > 0$ trên $(L, +\infty)$, nên $f(u)$ đạt giá trị nhỏ nhất tại $u = L$ với:
$$f(L) = L\sin^2\alpha + 2002\cos^2\alpha\cdot 2002^{-\sin^2\alpha} = 2002^{\cos^2\alpha}(\sin^2\alpha + \cos^2\alpha) = L.$$
Suy ra $u_n = f(u_{n-1}) \ge L$ với mọi $n \ge 2$.

Mặt khác, với mọi $u \ge L$:
$$u - f(u) = u\cos^2\alpha - \frac{2002\cos^2\alpha}{u^{\operatorname{tg}^2\alpha}} = \cos^2\alpha \cdot u^{-\operatorname{tg}^2\alpha}\left(u^{1/\cos^2\alpha} - 2002\right) \ge 0.$$
Vì vậy $u_{n+1} = f(u_n) \le u_n$ với mọi $n \ge 2$. Dãy $(u_n)_{n \ge 2}$ giảm và bị chặn dưới bởi $L$ nên hội tụ về một giới hạn $a \ge L$. Chuyển qua giới hạn trong hệ thức truy hồi ta được $a = f(a) \iff a = L$.

Vậy $\lim_{n \to \infty} u_n = 2002^{\cos^2\alpha}$.

---

## Bài T8/296

**Đề bài.** Cho các số nguyên dương $k < n$. Chứng minh rằng:
$$\frac{(n + 1)^{n+1}}{(k + 1)^{k+1}(n - k + 1)^{n-k+1}} < \frac{n!}{k!(n - k)!} < \frac{n^n}{k^k(n - k + 1)^{n-k}}.$$

**Lời giải.** *(Theo Nguyễn Văn Mậu)*

Xét hai dãy quen thuộc $x_m = \left(1 + \dfrac{1}{m}\right)^m$ (tăng ngặt) và $y_m = \left(1 + \dfrac{1}{m}\right)^{m+1}$ (giảm ngặt), dễ dàng kiểm chứng bằng bất đẳng thức Cô-si.

1. Chứng minh vế phải (với $k > 1$): Theo tính tăng của $x_m$, tích các số hạng tương ứng cho:
$$\frac{n^n}{n!} = \prod_{j=1}^{n-1}\left(1 + \frac{1}{j}\right)^j,$$
nhờ so sánh $\dfrac{k^k}{k!}\cdot \dfrac{(n - k + 1)^{n-k}}{(n - k)!}$ với $\dfrac{n^n}{n!}$ bằng quy nạp theo $n > k > 1$, ta được:
$$\frac{n!}{k!(n - k)!} < \frac{n^n}{k^k(n - k + 1)^{n-k}}. \tag{1}$$

2. Chứng minh vế trái: Sử dụng tính giảm của $y_m = \left(1 + \dfrac{1}{m}\right)^{m+1}$, với mọi $1 \le k < n$ ta có:
$$\frac{(k + 1)^{k+1}}{k!}\cdot \frac{(n - k + 1)^{n-k+1}}{(n - k)!} > \frac{(n + 1)^{n+1}}{n!} \Rightarrow \frac{n!}{k!(n - k)!} > \frac{(n + 1)^{n+1}}{(k + 1)^{k+1}(n - k + 1)^{n-k+1}}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

**Nhận xét.**
1. Từ chứng minh trên ta thấy bất đẳng thức $(1)$ đúng với $k > 1$ và mọi $n > k$. Trường hợp $k = 1, n = 2$ thì $(1)$ không đúng (vế trái bằng $2$, vế phải bằng $2$).
2. Nhiều bạn giải đúng bằng quy nạp kết hợp tính đơn điệu của hai dãy $\{x_n\}$ và $\{y_n\}$. *(Các học sinh có lời giải tốt đến từ Hòa Bình, Phú Thọ, Bắc Ninh, Đồng Tháp, Đồng Nai, Vĩnh Phúc, Phú Yên, Hà Nội, Hải Dương, Bình Định, Bến Tre, Tp. Hồ Chí Minh, Nam Định, Quảng Trị, Nghệ An, Thanh Hóa.)*

---

## Bài T9/296

**Đề bài.** Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn tâm $O$. Một đường thẳng $d$ đi qua điểm $O$ lần lượt tạo với các đường thẳng $OA, OB, OC$ các góc nhọn $\alpha, \beta, \gamma$. Chứng minh rằng giá trị của biểu thức
$$\sin 4A \sin^2\alpha + \sin 4B \sin^2\beta + \sin 4C \sin^2\gamma$$
là không đổi khi đường thẳng $d$ quay quanh điểm $O$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/t9-296.svg' | relative_url }}" alt="Hình vẽ lời giải bài T9/296">
  <figcaption>Minh họa góc định hướng trong bài T9/296</figcaption>
</figure>

**Lời giải.** *(Dựa theo lời giải của bạn Đỗ Hoàng Huy, 10T1, THPT chuyên Lương Văn Tụy, Ninh Bình — Bình luận: Nguyễn Minh Hà)*

Lấy điểm $M \in d$ ($M \ne O$). Đặt các góc định hướng giữa hai vectơ:
$$(\overrightarrow{OM}, \overrightarrow{OA}) = x, \quad (\overrightarrow{OM}, \overrightarrow{OB}) = y, \quad (\overrightarrow{OM}, \overrightarrow{OC}) = z.$$
Ta thấy:
$$4A \equiv 2(\overrightarrow{OB}, \overrightarrow{OC}) \equiv 2\big((\overrightarrow{OM}, \overrightarrow{OC}) - (\overrightarrow{OM}, \overrightarrow{OB})\big) \equiv 2(z - y) \pmod{2\pi}.$$
Tương tự: $4B \equiv 2(x - z) \pmod{2\pi}$ và $4C \equiv 2(y - x) \pmod{2\pi}$.

Từ đó ta có:
$$\begin{aligned}
\sin 4A\sin^2\alpha + \sin 4B\sin^2\beta + \sin 4C\sin^2\gamma
&= \sin 2(z - y)\sin^2 x + \sin 2(x - z)\sin^2 y + \sin 2(y - x)\sin^2 z \\
&= \frac{1}{2}\big(\sin 2(z - y)(1 - \cos 2x) + \sin 2(x - z)(1 - \cos 2y) + \sin 2(y - x)(1 - \cos 2z)\big) \\
&= \frac{1}{2}\big(\sin 2(z - y) + \sin 2(x - z) + \sin 2(y - x)\big) \\
&\quad - \frac{1}{2}\big(\sin 2(z - y)\cos 2x + \sin 2(x - z)\cos 2y + \sin 2(y - x)\cos 2z\big). \tag{1}
\end{aligned}$$
Biến đổi tổng thứ hai bằng công thức tích thành tổng:
$$\begin{aligned}
&\sin 2(z - y)\cos 2x + \sin 2(x - z)\cos 2y + \sin 2(y - x)\cos 2z \\
&= \frac{1}{2}\big(\sin 2(z - y + x) + \sin 2(z - y - x) + \sin 2(x - z + y) + \sin 2(x - z - y) \\
&\qquad + \sin 2(y - x + z) + \sin 2(y - x - z)\big) \\
&= \frac{1}{2}\big[\big(\sin 2(z - y + x) + \sin 2(y - x - z)\big) + \big(\sin 2(z - y - x) + \sin 2(x - z + y)\big) \\
&\qquad + \big(\sin 2(x - z - y) + \sin 2(y - x + z)\big)\big] = 0. \tag{2}
\end{aligned}$$
Từ $(1)$ và $(2)$ suy ra:
$$\sin 4A\sin^2\alpha + \sin 4B\sin^2\beta + \sin 4C\sin^2\gamma = \frac{1}{2}(\sin 4A + \sin 4B + \sin 4C) = 2\sin A\sin B\sin C \text{ (không đổi)}.$$

**Nhận xét.**
1. Bài toán có dạng tổng quát đẹp hơn: *Cho tam giác $ABC$ và điểm $O$ khác $A, B, C$. Với mọi điểm $M \ne O$, giá trị biểu thức*
$$\sin 2(\overrightarrow{OB}, \overrightarrow{OC})\sin^2(\overrightarrow{OA}, \overrightarrow{OM}) + \sin 2(\overrightarrow{OC}, \overrightarrow{OA})\sin^2(\overrightarrow{OB}, \overrightarrow{OM}) + \sin 2(\overrightarrow{OA}, \overrightarrow{OB})\sin^2(\overrightarrow{OC}, \overrightarrow{OM})$$
*không phụ thuộc vào vị trí của $M$* (không cần $\triangle ABC$ nhọn và $O$ không cần là tâm ngoại tiếp).
2. Nhờ bài toán tổng quát trên, ta giải ngay được hai bài toán sau:
   - *Bài toán 1.* Cho tam giác đều $ABC$ tâm $O$, đường thẳng $d$ đi qua $O$. Gọi $A', B', C'$ là hình chiếu của $A, B, C$ trên $d$. Chứng minh $AA'^2 + BB'^2 + CC'^2$ không đổi khi $d$ quay quanh $O$.
   - *Bài toán 2.* Cho tam giác nhọn $ABC$ trực tâm $H$, đường thẳng $d$ đi qua $H$. Gọi $A', B', C'$ là hình chiếu của $A, B, C$ trên $d$. Chứng minh $AA'^2\operatorname{tg} A + BB'^2\operatorname{tg} B + CC'^2\operatorname{tg} C = 2S(ABC)$.
3. Ngoài Đỗ Hoàng Huy, các bạn ở Lâm Đồng, Nghệ An, Đà Nẵng, Hòa Bình, Hải Dương, Hà Nam, Quảng Trị, Hà Tây, Hà Nội có lời giải tương đối tốt.

---

## Bài T10/296

**Đề bài.** Cho tứ diện gần đều $ABCD$ (nghĩa là $BC = DA$, $CA = DB$, $AB = DC$). Chứng minh rằng nếu $M$ là một điểm tùy ý nằm trong tứ diện thì:
$$MA + MB + MC + MD \ge 3(MA' + MB' + MC' + MD'), \tag{*}$$
trong đó $A', B', C', D'$ lần lượt là hình chiếu của $M$ trên các mặt $BCD, CDA, DAB, ABC$.

**Lời giải.** *(Theo Nguyễn Đăng Phất)*

Đổi kí hiệu $A, B, C, D$ thành $A_1, A_2, A_3, A_4$ và $A', B', C', D'$ thành $A'_1, A'_2, A'_3, A'_4$. Bất đẳng thức $(*)$ trở thành:
$$\sum_{i=1}^{4} MA_i \ge 3\sum_{i=1}^{4} MA'_i \quad (\forall M \in \text{miền tứ diện } [A_1A_2A_3A_4]).$$
Vì tứ diện $A_1A_2A_3A_4$ gần đều nên bốn mặt là bốn tam giác bằng nhau, do đó có diện tích bằng nhau. Từ công thức thể tích ta suy ra:
- Các đường cao $A_iH_i$ bằng nhau, đặt $A_iH_i = h$ ($i = 1, 2, 3, 4$). \tag{1}
- Tổng khoảng cách từ mọi điểm $M$ nằm trong tứ diện đến bốn mặt là không đổi:
$$\sum_{i=1}^{4} MA'_i = h. \tag{2}$$

Mặt khác, theo bất đẳng thức tam giác và quan hệ đường vuông góc – đường xiên:
$$A_iM + MA'_i \ge A_iA'_i \ge A_iH_i = h \quad (i = 1, 2, 3, 4). \tag{3}$$
Cộng $(3)$ theo $i = 1, 2, 3, 4$ ta được:
$$\sum_{i=1}^{4}(MA_i + MA'_i) \ge 4h \Rightarrow \sum_{i=1}^{4} MA_i \ge 4h - \sum_{i=1}^{4} MA'_i. \tag{4}$$
Kết hợp $(2)$ và $(4)$ ta thu được $\sum_{i=1}^4 MA_i \ge 3h = 3\sum_{i=1}^4 MA'_i$, chính là $(*)$.

**Điều kiện dấu bằng:** Đẳng thức ở $(*)$ xảy ra khi và chỉ khi $M \in A_iH_i$ với mọi $i = 1, 2, 3, 4$, nghĩa là bốn đường cao đồng quy và $M$ trùng với trực tâm $H$ của tứ diện. Khi đó tứ diện gần đều $A_1A_2A_3A_4$ đồng thời là tứ diện trực tâm, nên:
$$A_2A_3^2 + A_1A_4^2 = A_3A_1^2 + A_2A_4^2 = A_1A_2^2 + A_3A_4^2.$$
Kết hợp với giả thiết tứ diện gần đều suy ra $A_2A_3 = A_1A_4 = A_3A_1 = A_2A_4 = A_1A_2 = A_3A_4$, tức là **tứ diện đều**, và điểm $M$ trùng với trọng tâm $G$, trực tâm $H$ và tâm $O$ của các mặt cầu nội, ngoại tiếp tứ diện đều.

**Nhận xét.** Bất đẳng thức $(*)$ còn có thể suy ra nhanh từ ba kết quả: (i) trong tứ diện gần đều $ABCD$, $MA + MB + MC + MD \ge OA + OB + OC + OD = 4R$; (ii) với mọi tứ diện, $R \ge 3r$ (dấu bằng khi và chỉ khi tứ diện đều); (iii) trong tứ diện gần đều, $\sum MA'_i = h = 4r$. *(Các bạn có lời giải tốt đến từ Hà Nội, Hải Dương, Phú Thọ, Thái Nguyên, Nam Định, Ninh Bình, Thanh Hóa, Nghệ An, Quảng Trị, Bình Định, Phú Yên, Lâm Đồng, Bình Thuận, Tp. Hồ Chí Minh, Bà Rịa – Vũng Tàu.)*

---

## Bài L1/296

**Đề bài.** Cho mạch điện như hình vẽ: $u_{AB} = 250\sqrt{2}\sin 100\pi t\text{ (V)}$, $C = 20\,\mu\text{F}$, cuộn dây thuần cảm. Khi $K_1, K_2$ đều đóng, ampe kế $A_1$ chỉ $1{,}57\,\text{A}$. Khi $K_1, K_2$ đều mở, ampe kế $A_2$ chỉ $1{,}57\,\text{A}$. Bỏ qua điện trở của dây nối, các khóa $K_1, K_2$ và các ampe kế. Tìm $R, L$. Viết biểu thức dòng điện mạch chính khi $K_1, K_2$ đều đóng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/l1-296-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L1/296">
  <figcaption>Sơ đồ mạch điện bài L1/296</figcaption>
</figure>

**Lời giải.** *(Theo Mai Anh)*

- Khi $K_1, K_2$ đều đóng, ta có $u_{AB} \equiv u_{AN}$ và giản đồ vectơ như hình vẽ dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/l1-296-vector.svg' | relative_url }}" alt="Giản đồ vectơ bài L1/296">
  <figcaption>Giản đồ vectơ khi $K_1, K_2$ đều đóng</figcaption>
</figure>

Ta có:
$$I_R = \frac{U_R}{R}, \quad I_L = \frac{U_R}{Z_L}, \quad \cos\alpha = \frac{I_L}{I} = \frac{U_R}{I Z_L}, \quad \sin\alpha = \frac{I_R}{I} = \frac{U_R}{I R}, \quad U_C = I Z_C.$$
Từ $\vec{U} = \vec{U}_C + \vec{U}_R$ suy ra:
$$U = \sqrt{(U_C\sin\alpha)^2 + (U_C\cos\alpha - U_R)^2} = U_R\sqrt{\frac{Z_C^2}{R^2} + \left(\frac{Z_C}{Z_L} - 1\right)^2}$$
$$\Rightarrow \frac{U_R}{R} = \frac{U}{\sqrt{R^2\left(\dfrac{Z_C}{Z_L} - 1\right)^2 + Z_C^2}}. \tag{1}$$
Theo đề bài $I_R = \dfrac{U_R}{R} = 1{,}57\,\text{A}$. Mặt khác $Z_C = \dfrac{1}{\omega C} = \dfrac{1}{100\pi\cdot 20\cdot 10^{-6}} = \dfrac{500}{\pi}\,\Omega$, nên:
$$\frac{U}{Z_C} = \frac{250}{500/\pi} = \frac{\pi}{2} \approx 1{,}57\,\text{A} = \frac{U_R}{R}.$$
So sánh với $(1)$ suy ra $Z_L = Z_C = \dfrac{500}{\pi}\,\Omega \Rightarrow L = \dfrac{Z_L}{\omega} = \dfrac{5}{\pi^2} \approx 0{,}51\,\text{H}$.

- Khi $K_1, K_2$ đều mở, vì $Z_L = Z_C$ (cộng hưởng) nên ampe kế $A_2$ chỉ:
$$I = \frac{U}{R} = 1{,}57\,\text{A} \Rightarrow R = \frac{250}{1{,}57} \approx 159\,\Omega.$$

- Khi $K_1, K_2$ đều đóng, từ $Z_C = Z_L = R$ suy ra $I_R = I_L \Rightarrow \alpha = \dfrac{\pi}{4}$ và $I = I_R\sqrt{2}$. Hơn nữa:
$$U_R = I_R R = 250\,\text{V}, \quad U_C = I Z_C = \sqrt{2}\,I_R Z_C = 250\sqrt{2}\,\text{V},$$
mà $U = 250\,\text{V}$ nên $U_C^2 = U_R^2 + U^2 \Rightarrow \vec{U} \perp \vec{U}_R$, tức là $\vec{U}$ trễ pha góc $\alpha = \dfrac{\pi}{4}$ so với $\vec{I}$. Do đó biểu thức dòng điện mạch chính là:
$$i = (1{,}57\sqrt{2})\sqrt{2}\sin\left(100\pi t + \frac{\pi}{4}\right) = 3{,}14\sin\left(100\pi t + \frac{\pi}{4}\right)\text{ (A)}.$$

*(Các em có lời giải đúng và gọn đến từ Bắc Giang, Nghệ An, Bắc Ninh, Thanh Hóa, Vĩnh Phúc, Yên Bái.)*

---

## Bài L2/296

**Đề bài.** Cho hệ hai thấu kính đồng trục $L_1, L_2$ với $BC = 1\,\text{m}$. Vật sáng $MN$ vuông góc với trục chính của hệ. Thấu kính $L$ đặt tại $A$ có thể thay thế hệ $(L_1, L_2)$ sao cho với bất kì vị trí nào của $MN$ đặt trước $L$ đều cho độ phóng đại như của hệ. Đặt $MN$ tại $A$:
- $L_1, L_2$ vẫn ở $B, C$; sau đó đảo vị trí cho nhau ta được ảnh qua hệ sau khi đảo bằng $4$ lần ảnh qua hệ khi chưa đảo. Hai ảnh ngược chiều nhau.
- Chỉ dùng $L_2$ đặt tại $B$ thì cho ảnh của $MN$ tại $C$.

Tìm $f, f_1, f_2$ và $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/l2-296.svg' | relative_url }}" alt="Sơ đồ hệ hai thấu kính bài L2/296">
  <figcaption>Sơ đồ hệ hai thấu kính đồng trục $L_1, L_2$</figcaption>
</figure>

**Lời giải.** *(Theo Mai Anh)*

Ta có các sơ đồ tạo ảnh:
$$MN \xrightarrow[d,\; d']{L} M'N' \quad \text{và} \quad MN \xrightarrow[d_1,\; d'_1]{L_1} M_1N_1 \xrightarrow[d_2,\; d'_2]{L_2} M_2N_2.$$

Khi đặt $MN$ tại $A$ ta có $d = d' = 0 \Rightarrow M'N' \equiv MN \equiv L \Rightarrow k = 1$. \tag{1}

Theo đề bài, chỉ dùng $L_2$ đặt tại $B$ cho ảnh ở $C$; ảnh này cũng chính là ảnh của $MN$ qua hệ $(L_1, L_2)$ sau khi đảo vị trí $L_1, L_2$ cho nhau (vì ảnh qua $L_2$ nằm đúng tại quang tâm $C$ của $L_1$). Độ phóng đại khi đó là:
$$k_1 = -\frac{BC}{AB} = -\frac{100}{AB}. \tag{2}$$

Mặt khác, độ phóng đại qua hệ $(L_1, L_2)$ là:
$$k' = \frac{f_1}{f_1 - d_1}\cdot \frac{f_2}{f_2 - d_2}. \tag{3}$$

Theo giả thiết $k' = k = 1$ và $k_1 = -4k'$, suy ra:
$$-\frac{100}{AB} = -4\cdot 1 \Rightarrow AB = 25\,\text{cm},$$
và từ công thức thấu kính đối với $L_2$ đặt tại $B$:
$$f_2 = \frac{AB\cdot BC}{AB + BC} = \frac{25\cdot 100}{25 + 100} = 20\,\text{cm}.$$

Hơn nữa, khi $MN$ tại $A$ ta có $d_1 = d + AB = 25\,\text{cm}$ và $d_2 = BC - d'_1 = 100 - \dfrac{25f_1}{25 - f_1}$. Thay vào $(3)$:
$$k' = \frac{20f_1}{2000 - 105f_1} = 1 \Rightarrow f_1 = 16\,\text{cm}.$$

Cuối cùng, với vị trí bất kì của $MN$ trước $L$ (cách $A$ một đoạn $d$), ta có $d_1 = d + 25$ nên:
$$d_2 = BC - d'_1 = 100 - \frac{16(d + 25)}{d + 25 - 16} = \frac{84d + 500}{d + 9}.$$
Do $k = k'$ với mọi $d$:
$$\frac{f}{f - d} = \frac{f_1}{f_1 - d_1}\cdot \frac{f_2}{f_2 - d_2} = \frac{320}{64d - 320} = \frac{-5}{-5 - d} \Rightarrow f = -5\,\text{cm}.$$

Vậy $AB = 25\,\text{cm}$, $f_1 = 16\,\text{cm}$, $f_2 = 20\,\text{cm}$, $f = -5\,\text{cm}$.

*(Các em có lời giải đúng và gọn đến từ Yên Bái, Quảng Ngãi, Hà Tĩnh, Vĩnh Phúc, Hải Dương, Nghệ An, Bắc Ninh, Thanh Hóa, Bắc Giang, Quảng Bình.)*

---

> **Nhắn tin:** Các bạn được nhận tặng phẩm trên báo THTT từ tháng 5 năm 2002 hãy gửi địa chỉ mới nhất về Tòa soạn để tiện liên hệ. — *THTT*
