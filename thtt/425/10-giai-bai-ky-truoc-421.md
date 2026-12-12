---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 421)"
slug: "10-giai-bai-ky-truoc-421"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 425
month: "11"
year: 2012
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/425/10-giai-bai-ky-truoc-421/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/photos/header-giaibaikytruoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/421

**Đề bài.** *Cho tổng gồm $2012$ số hạng*

$$S = \frac{1}{5} + \frac{2}{5^2} + \frac{3}{5^3} + \frac{4}{5^4} + \dots + \frac{2012}{5^{2012}}.$$

*Hãy so sánh $S$ với $\dfrac{1}{3}$.*

**Lời giải.** Với mọi $n \in \mathbb{N}^*$, ta tách được

$$\frac{n}{5^n} = \frac{4n + 1}{16 \cdot 5^{n-1}} - \frac{4n + 5}{16 \cdot 5^n}. \tag{1}$$

Cho $n$ chạy từ $1$ đến $2012$ trong (1) rồi cộng vế theo vế, tổng rút gọn thành

$$S = \left(\frac{5}{16} - \frac{9}{16 \cdot 5}\right) + \left(\frac{9}{16 \cdot 5} - \frac{13}{16 \cdot 5^2}\right) + \dots + \left(\frac{8049}{16 \cdot 5^{2011}} - \frac{8053}{16 \cdot 5^{2012}}\right) < \frac{5}{16} < \frac{1}{3}. \quad \square$$

*Nhận xét (Việt Hải).* Cách phổ biến khác là tính $4S = 5S - S = 1 + \dfrac{1}{5} + \dots + \dfrac{1}{5^{2011}} - \dfrac{2012}{5^{2012}}$, đặt $P = \dfrac{1}{5} + \dots + \dfrac{1}{5^{2011}}$ suy ra $4P = 1 - \dfrac{1}{5^{2011}}$, nên $4S < \dfrac{5}{4} \Rightarrow S < \dfrac{5}{16} < \dfrac{1}{3}$ (hoặc xét $3S = 5S - 2S < 1$). Nhiều bạn ở Vĩnh Phúc, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải tốt.

## Bài T2/421

**Đề bài.** *Cho $\triangle ABC$ có $\widehat{ABC} = 40^\circ$, $\widehat{ACB} = 30^\circ$. Dựng ra phía ngoài tam giác $\triangle ADC$ sao cho $\widehat{ACD} = \widehat{CAD} = 50^\circ$. Chứng minh $\triangle BAD$ cân.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-10-t2-421.svg' | relative_url }}" alt="Hình vẽ Bài T2/421">
</figure>

Hạ các đường cao $AE \perp BC$ ($E \in BC$) và $DH \perp AC$ ($H \in AC$).

Trong $\triangle AEC$ vuông tại $E$ có $\widehat{ACE} = 30^\circ$ nên

$$AE = \frac{1}{2}AC. \tag{1}$$

Vì $\triangle ADC$ cân tại $D$ có đường cao $DH$ nên $H$ là trung điểm $AC$, tức là

$$AH = HC = \frac{1}{2}AC. \tag{2}$$

Từ (1) và (2) suy ra $AE = AH$. Mặt khác $\widehat{BAE} = 50^\circ = \widehat{DAH}$, do đó hai tam giác vuông $\triangle ABE$ và $\triangle ADH$ bằng nhau, kéo theo $AB = AD$. Vậy $\triangle BAD$ cân tại $A$. $\square$

*Nhận xét (Nguyễn Xuân Bình).* Còn có cách lấy điểm $M \in BC$ sao cho $\widehat{CDM} = 20^\circ$, chứng minh $\triangle ADM$ đều và $\triangle ABM$ cân tại $A$, từ đó $AB = AD$. Nhiều bạn ở Phú Thọ, Hà Nam, Thanh Hóa, Hà Tĩnh, Quảng Ngãi có lời giải ngắn gọn.

## Bài T3/421

**Đề bài.** *Tìm các số tự nhiên $a, b, c$ với $c < 20$ thỏa mãn $a^2 + ab + b^2 = 70c$. $\quad (1)$*

**Lời giải.** Từ (1) ta có $a^2 + ab + b^2 \vdots 10$, suy ra $a^3 - b^3 = (a - b)(a^2 + ab + b^2) \vdots 10$. Vì $a^3$ và $b^3$ có cùng chữ số tận cùng nên $a$ và $b$ cũng có cùng chữ số tận cùng, tức $a - b \vdots 10$.

Khi đó $a^2 + ab + b^2 = (a - b)^2 + 3ab \vdots 10 \Rightarrow ab \vdots 10$, nên chữ số tận cùng của cả $a$ và $b$ đều là $0$. Đặt $a = 10x$, $b = 10y$ ($x, y \in \mathbb{N}$), thay vào (1) được

$$100(x^2 + xy + y^2) = 70c \Rightarrow 10(x^2 + xy + y^2) = 7c \Rightarrow 7c \vdots 10 \Rightarrow c \vdots 10.$$

Do $c \in \mathbb{N}$ và $c < 20$ nên $c \in \{0; 10\}$.

- Nếu $c = 0$: suy ra $a = b = 0$ (thỏa mãn).
- Nếu $c = 10$: ta có $x^2 + xy + y^2 = 7$. Suy ra $x^2 \le 7 \Rightarrow x \in \{0; 1; 2\}$. Thử trực tiếp được hai cặp $(x; y) = (1; 2)$ và $(2; 1)$, tương ứng $(a; b) = (10; 20)$ và $(20; 10)$.

Vậy các bộ $(a, b, c)$ thỏa mãn là $(0, 0, 0)$, $(10, 20, 10)$ và $(20, 10, 10)$. $\square$

*Nhận xét (Trần Hữu Nam).* Mấu chốt là chứng minh $c \vdots 10$. Các bạn ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, TP. Hồ Chí Minh có lời giải tốt.

## Bài T4/421

**Đề bài.** *Tìm giá trị lớn nhất của biểu thức*

$$P = \sqrt{1 - \frac{x}{y + z}} + \sqrt{1 - \frac{y}{z + x}} + \sqrt{1 - \frac{z}{x + y}},$$

*với $x, y, z$ là độ dài ba cạnh của một tam giác.*

**Lời giải.** Trước hết ta chứng minh hai bổ đề:

$$\sqrt{a} + \sqrt{b} + \sqrt{c} \le \sqrt{3(a + b + c)} \quad (a, b, c > 0), \tag{1}$$

$$\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y} \ge \frac{3}{2} \quad (x, y, z > 0). \tag{2}$$

Thật vậy:
- (1) tương đương với $(\sqrt{a} - \sqrt{b})^2 + (\sqrt{b} - \sqrt{c})^2 + (\sqrt{c} - \sqrt{a})^2 \ge 0$ (luôn đúng, dấu bằng khi $a = b = c$).
- (2) tương đương với

$$\left(\frac{x}{y + z} - \frac{1}{2}\right) + \left(\frac{y}{z + x} - \frac{1}{2}\right) + \left(\frac{z}{x + y} - \frac{1}{2}\right) \ge 0 \Leftrightarrow \frac{(x - y)^2}{(y + z)(z + x)} + \frac{(y - z)^2}{(z + x)(x + y)} + \frac{(z - x)^2}{(x + y)(y + z)} \ge 0$$

(luôn đúng, dấu bằng khi $x = y = z$).

Do $x, y, z$ là ba cạnh tam giác nên $1 - \dfrac{x}{y + z} > 0$, $1 - \dfrac{y}{z + x} > 0$, $1 - \dfrac{z}{x + y} > 0$. Áp dụng (1) và (2) ta được

$$P \le \sqrt{3\left(3 - \left(\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y}\right)\right)} \le \sqrt{3\left(3 - \frac{3}{2}\right)} = \frac{3\sqrt{2}}{2}.$$

Dấu bằng xảy ra khi $x = y = z$. Vậy $\max P = \dfrac{3\sqrt{2}}{2}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc).* Nhiều bạn tham gia giải bài này; tuy nhiên cần chứng minh các bất đẳng thức phụ thay vì áp dụng trực tiếp kiến thức vượt cấp THCS. Tuyên dương các bạn ở Phú Thọ, Nghệ An, Thanh Hóa, Hà Tĩnh, Vĩnh Phúc, Hải Dương.

## Bài T5/421

**Đề bài.** *Cho đường tròn $(O)$ và dây cung $BC$ cố định. Điểm $A$ di động trên đường thẳng $BC$ và nằm ngoài $(O)$. Từ $A$ kẻ hai tiếp tuyến $AM, AN$ tới $(O)$ ($M, N \in (O)$). Qua $B$ kẻ đường thẳng song song với $AM$ cắt $MN$ tại $E$. Chứng minh đường tròn ngoại tiếp $\triangle BEN$ luôn đi qua hai điểm cố định khi $A$ di động trên $BC$.*

**Lời giải.** *(Theo bạn Nguyễn Thúy Phượng, 9A, THCS Hành Phước, Nghĩa Hành, Quảng Ngãi)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-10-t5-421.svg' | relative_url }}" alt="Hình vẽ Bài T5/421">
</figure>

Xét trường hợp $C$ nằm giữa $A$ và $B$ (trường hợp $B$ nằm giữa $A$ và $C$ chứng minh tương tự). Gọi $H$ là trung điểm của dây $BC$ cố định, khi đó $H$ cố định và $\widehat{OHA} = 90^\circ$. Lại có $\widehat{OMA} = \widehat{ONA} = 90^\circ$ nên năm điểm $O, M, A, N, H$ cùng thuộc đường tròn đường kính $AO$.

Vì $BE \parallel AM$ nên $\widehat{NMA} = \widehat{NEB}$. Mặt khác $\widehat{NHA} = \widehat{NMA}$ (cùng chắn cung $AN$), suy ra $\widehat{NHA} = \widehat{NEB}$. Do đó tứ giác $BHNE$ nội tiếp, nghĩa là đường tròn ngoại tiếp $\triangle BEN$ luôn đi qua hai điểm cố định $B$ và $H$. $\square$

*Nhận xét (Nguyễn Thị Thanh).* Ngoài bạn Phượng, các bạn ở Phú Thọ, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh có lời giải tốt.

## Bài T6/421

**Đề bài.** *Cho $\dfrac{1}{3} < x \le \dfrac{1}{2}$ và $y \ge 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = x^2 + y^2 + \frac{x^2 y^2}{\bigl((4x - 1)y - x\bigr)^2}.$$

**Lời giải.** Đặt $a = \dfrac{1}{x}$ và $b = \dfrac{1}{y}$, khi đó $2 \le a < 3$ và $0 < b \le 1$. Biểu thức trở thành

$$P = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{(4 - a - b)^2}.$$

Áp dụng bất đẳng thức AM-GM cho hai số dương liên tiếp ta có

$$P \ge \frac{1}{a^2} + \frac{2}{b(4 - a - b)} \ge \frac{1}{a^2} + \frac{1}{(4 - a)^2} + \frac{7}{(4 - a)^2} \ge \frac{2}{a(4 - a)} + \frac{7}{(4 - a)^2} \ge \frac{9}{4}$$

(do $2 \le a < 3 \Rightarrow 0 < 4 - a \le 2$ và $a(4 - a) \le 4$).

Đẳng thức xảy ra khi và chỉ khi $a = 2, b = 1$, tức $x = \dfrac{1}{2}, y = 1$. Vậy $\min P = \dfrac{9}{4}$. $\square$

*Nhận xét (Nguyễn Thanh Hồng).* Có thể coi $P$ là hàm theo $x$ với tham số $y$ và dùng đạo hàm để khảo sát trên $\left(\dfrac{1}{3}; \dfrac{1}{2}\right]$. Các bạn ở Hải Dương, Bắc Ninh, Thái Bình, Nam Định, Hà Nội, Thanh Hóa, Hà Tĩnh, Nghệ An, Bến Tre có lời giải tốt.

## Bài T7/421

**Đề bài.** *Cho dãy số thực dương $(a_n)$ ($n = 0, 1, \dots$) thỏa mãn $a_0 = 1$, $a_m < a_n$ với mọi $m < n$, đồng thời $a_n = \sqrt{a_{n+1} a_{n-1}} + 1$ và $4\sqrt{a_n} = a_{n+1} - a_{n-1}$ với mọi $n \in \mathbb{N}^*$. Tính tổng $T = a_0 + a_1 + a_2 + \dots + a_{2012}$.*

**Lời giải.** Ta có $1 = a_0 < a_1 < a_2 < \dots$ và với $n = 1$:

$$\begin{cases} a_1 = \sqrt{a_2} + 1 & (1) \\ 4\sqrt{a_1} = a_2 - 1 & (2). \end{cases}$$

Từ (1) suy ra $\sqrt{a_2} = a_1 - 1$, thay vào (2) được $4\sqrt{a_1} = (a_1 - 1)^2 - 1 \Leftrightarrow a_1^2 - 2a_1 - 4\sqrt{a_1} = 0$.

Đặt $t = \sqrt{a_1} > 1$, ta có $t^4 - 2t^2 - 4t = 0 \Leftrightarrow t^3 - 2t - 4 = 0 \Leftrightarrow (t - 2)(t^2 + 2t + 2) = 0$.

Vì $t^2 + 2t + 2 = (t + 1)^2 + 1 > 0$ nên $t = 2 \Rightarrow a_1 = 4 \Rightarrow a_2 = 9$.

Bằng quy nạp, giả sử $a_{k-1} = k^2$ và $a_k = (k + 1)^2$ ($k \ge 1$). Từ $4\sqrt{a_k} = a_{k+1} - a_{k-1}$ ta rút ra $4(k + 1) = a_{k+1} - k^2 \Rightarrow a_{k+1} = (k + 2)^2$. Vậy $a_n = (n + 1)^2$ với mọi $n \ge 0$.

Do đó

$$T = 1^2 + 2^2 + \dots + 2013^2 = \frac{2013 \cdot 2014 \cdot 4027}{6} = 2\,721\,031\,819. \quad \square$$

*Nhận xét (Nguyễn Anh Dũng).* Cũng có thể trực tiếp từ hệ điều kiện suy ra $a_{n+1} = (\sqrt{a_n} + 1)^2$. Nhiều bạn ở Thái Nguyên, Thái Bình, Hà Tĩnh, Đồng Tháp, Đắk Lắk, Cần Thơ, Long An, Quảng Ngãi, Bến Tre, Cà Mau có lời giải tốt.

## Bài T8/421

**Đề bài.** *Cho hình lăng trụ $ABC.A'B'C'$ có đáy là tam giác đều cạnh $a$, các cạnh bên đều bằng $a$. Gọi $I$ là trung điểm của $AB$ và biết $B'I \perp (ABC)$. Tính khoảng cách từ $B'$ đến mặt phẳng $(ACC'A')$ theo $a$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-10-t8-421.svg' | relative_url }}" alt="Hình vẽ Bài T8/421">
</figure>

Gọi $H$ là trung điểm $A'B'$, $K'$ là trung điểm $A'C'$, và $K$ là trung điểm $A'K'$.

Khi đó $AH \parallel B'I$, suy ra $AH \perp (A'B'C') \Rightarrow AH \perp A'C'$. Lại có $HK \perp A'C'$ nên $A'C' \perp (AHK) \Rightarrow A'C' \perp AK$.

Ta tính được $AH = B'I = \sqrt{BB'^2 - BI^2} = \dfrac{a\sqrt{3}}{2}$ và trong tam giác đều $A'B'C'$ thì $HK = \dfrac{a\sqrt{3}}{4}$. Xét tam giác vuông $AHK$:

$$AK = \sqrt{AH^2 + HK^2} = \frac{a\sqrt{15}}{4}.$$

Từ đó diện tích hình bình hành $ACC'A'$ là

$$S_{ACC'A'} = AK \cdot A'C' = \frac{a^2\sqrt{15}}{4}. \tag{1}$$

Mặt khác, thể tích khối chóp $B'.ACC'A'$ là

$$V_{B'.ACC'A'} = V_{ABC.A'B'C'} - V_{B'.ABC} = \frac{2}{3} B'I \cdot S_{ABC} = \frac{2}{3} \cdot \frac{a\sqrt{3}}{2} \cdot \frac{a^2\sqrt{3}}{4} = \frac{a^3}{4}. \tag{2}$$

Từ (1) và (2) thu được

$$d\bigl(B', (ACC'A')\bigr) = \frac{3V_{B'.ACC'A'}}{S_{ACC'A'}} = \frac{a\sqrt{15}}{5}. \quad \square$$

*Nhận xét (Hồ Quang Vinh).* Nhiều bạn ở Hà Nội, Vĩnh Phúc, Hòa Bình, Hà Nam, Hải Dương, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định, Đồng Tháp, Đắk Lắk, Đồng Nai có lời giải ngắn gọn và đúng đáp số.

## Bài T9/421

**Đề bài.** *Tìm tất cả các đa thức $P(x)$ hệ số thực thỏa mãn*

$$P^2(x) - 1 = 4P(x^2 - 4x + 1).$$

**Lời giải.** Nếu $\deg P = 0$, tức $P(x) \equiv a$, thì $a^2 - 4a - 1 = 0 \Leftrightarrow a = 2 \pm \sqrt{5}$. Ta chứng minh $P(x) \equiv 2 - \sqrt{5}$ và $P(x) \equiv 2 + \sqrt{5}$ là tất cả các nghiệm.

Giả sử ngược lại tồn tại đa thức $P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n$ ($a_0 \ne 0$, $n \ge 1$) thỏa mãn phương trình:

$$(a_0 x^n + a_1 x^{n-1} + \dots + a_n)^2 - 1 = 4\bigl(a_0(x^2 - 4x + 1)^n + a_1(x^2 - 4x + 1)^{n-1} + \dots + a_n\bigr).$$

Đồng nhất hệ số theo lũy thừa giảm dần của $x$:
- Hệ số của $x^{2n}$: $a_0^2 = 4a_0 \Rightarrow a_0 = 4 \in \mathbb{Q}$.
- Hệ số của $x^{2n-1}$: $2a_0 a_1 = -4C_n^1 a_0 \Rightarrow a_1 \in \mathbb{Q}$.
- Bằng quy nạp theo $i = 1, 2, \dots, n$, hệ số của $x^{2n-i}$ cho dạng $2a_0 a_i + A = B$ với $A, B \in \mathbb{Q}$, suy ra $a_i \in \mathbb{Q}$ với mọi $i$.

Như vậy $P(x) \in \mathbb{Q}[x]$. Chọn số thực $d$ là nghiệm của phương trình $x = x^2 - 4x + 1$, chẳng hạn $d = \dfrac{5 + \sqrt{21}}{2}$. Vì $P(x) \in \mathbb{Q}[x]$ nên $P(d) = u + v\sqrt{21}$ với $u, v \in \mathbb{Q}$.

Thế nhưng từ phương trình ban đầu ta có $P^2(d) - 1 = 4P(d) \Rightarrow P(d) = 2 \pm \sqrt{5}$, mâu thuẫn với $P(d) = u + v\sqrt{21}$ ($u, v \in \mathbb{Q}$).

Vậy chỉ có hai đa thức hằng thỏa mãn là $P(x) \equiv 2 - \sqrt{5}$ và $P(x) \equiv 2 + \sqrt{5}$. $\square$

*Nhận xét (Nguyễn Minh Đức).* Ba bạn có lời giải đúng: Hoàng Đỗ Kiên (Vĩnh Phúc), Nguyễn Hải Linh Chi (Thái Bình), Lê Nhật Thăng (Phú Yên).

## Bài T10/421

**Đề bài.** *Tìm $\alpha, \beta$ sao cho giá trị lớn nhất của hàm số $y = |\cos x + \alpha\cos 2x + \beta\cos 3x|$ $(1)$ đạt giá trị nhỏ nhất.*

**Lời giải.** Hàm số tuần hoàn chu kì $2\pi$ và liên tục trên $[0; 2\pi]$ nên đạt giá trị lớn nhất trên đoạn này. Xét $x = \dfrac{\pi}{6}$ và $x = \dfrac{5\pi}{6}$:

$$\max y \ge y\left(\frac{\pi}{6}\right) = \left|\frac{\sqrt{3}}{2} + \frac{\alpha}{2}\right| > \frac{\sqrt{3}}{2} \text{ khi } \alpha > 0, \qquad \max y \ge y\left(\frac{5\pi}{6}\right) = \left|-\frac{\sqrt{3}}{2} + \frac{\alpha}{2}\right| > \frac{\sqrt{3}}{2} \text{ khi } \alpha < 0.$$

Hơn nữa, với mọi $\alpha, \beta$:

$$\max y \ge \frac{1}{2}\left(\left|\frac{\sqrt{3}}{2} + \frac{\alpha}{2}\right| + \left|\frac{\sqrt{3}}{2} - \frac{\alpha}{2}\right|\right) \ge \frac{\sqrt{3}}{2} \implies \min_{\alpha,\beta} \max y \ge \frac{\sqrt{3}}{2}. \tag{2}$$

Điều kiện cần để $\min\max y = \dfrac{\sqrt{3}}{2}$ là $\alpha = 0$. Khi $\alpha = 0$, nếu $\beta \ge -\dfrac{1}{9}$ hoặc $\beta \le -2$ thì $y(0) = |1 + \beta| > \dfrac{\sqrt{3}}{2}$, nên chỉ cần xét $-2 < \beta < -\dfrac{1}{9}$. Khi đó $\dfrac{7}{24} < \dfrac{3\beta - 1}{12\beta} < 1$. Chọn $x_0 \in \left(0; \dfrac{\pi}{2}\right)$ sao cho $\cos x_0 = \sqrt{\dfrac{3\beta - 1}{12\beta}}$ thì

$$\max y \ge \frac{1}{2}\bigl(y(x_0) + y(\pi - x_0)\bigr) = \frac{2 - 6\beta}{3}\sqrt{\frac{3\beta - 1}{12\beta}} = g(\beta).$$

Khảo sát $g(\beta)$ trên $\left(-2; -\dfrac{1}{9}\right)$ bằng đạo hàm thấy hàm đạt cực tiểu duy nhất tại $\beta = -\dfrac{1}{6}$ với $g\left(-\dfrac{1}{6}\right) = \dfrac{\sqrt{3}}{2}$.

Với $\alpha = 0, \beta = -\dfrac{1}{6}$, ta có $y_1 = \left|\cos x - \dfrac{1}{6}\cos 3x\right|$ nên

$$y_1^2 = \frac{\cos^2 x}{36}(9 - 4\cos^2 x)^2 = \frac{1}{36 \cdot 8}(8\cos^2 x)(9 - 4\cos^2 x)^2 \le \frac{1}{36 \cdot 8}\left(\frac{8\cos^2 x + 2(9 - 4\cos^2 x)}{3}\right)^3 = \frac{3}{4}.$$

Suy ra $\max y_1 = \dfrac{\sqrt{3}}{2}$ (đạt tại $\cos^2 x = \dfrac{3}{4}$, tức $x = \pm\dfrac{\pi}{6} + 2k\pi$). Vậy $\alpha = 0, \beta = -\dfrac{1}{6}$ là cặp duy nhất cần tìm. $\square$

*Nhận xét (Nguyễn Văn Mậu).* Bài toán min-max hai tham biến khó nên chưa có bạn nào chứng minh trọn vẹn tính duy nhất của cặp $(\alpha; \beta) = \left(0; -\dfrac{1}{6}\right)$.

## Bài T11/421

**Đề bài.** *Cho tam giác $ABC$ có độ dài ba cạnh là $a, b, c$, diện tích $S$ và nửa chu vi $p$. Chứng minh bất đẳng thức*

$$\frac{1}{a^2(p - a)^2} + \frac{1}{b^2(p - b)^2} + \frac{1}{c^2(p - c)^2} \ge \frac{9}{4S^2}.$$

**Lời giải.** *(Theo các bạn Nguyễn Hữu Cường – Nghệ An, Nguyễn Văn Khánh – Bắc Ninh, Hoàng Đỗ Kiên – Vĩnh Phúc)*

Theo công thức Heron, $S^2 = p(p - a)(p - b)(p - c)$. Đặt $m = p - a$, $n = p - b$, $k = p - c$ ($m, n, k > 0$). Khi đó $a = n + k$, $b = k + m$, $c = m + n$, $p = m + n + k$, và bất đẳng thức cần chứng minh viết thành

$$\frac{1}{(mn + km)^2} + \frac{1}{(nk + mn)^2} + \frac{1}{(km + kn)^2} \ge \frac{9}{4mnk(m + n + k)}.$$

Đặt $x = mn$, $y = nk$, $z = km$ ($x, y, z > 0$), bất đẳng thức trở thành bất đẳng thức quen thuộc (Iran 1996):

$$\frac{1}{(x + y)^2} + \frac{1}{(y + z)^2} + \frac{1}{(z + x)^2} \ge \frac{9}{4(xy + yz + zx)}. \tag{*}$$

Không mất tính tổng quát giả sử $x \ge y \ge z > 0$. Trước hết ta chứng minh

$$\frac{1}{(x + y)^2} + \frac{1}{(y + z)^2} + \frac{1}{(z + x)^2} \ge \frac{1}{4xy} + \frac{2}{(y + z)(z + x)}. \tag{1}$$

Thật vậy, (1) tương đương với

$$\frac{(x - y)^2}{(y + z)^2 (z + x)^2} \ge \frac{(x - y)^2}{4xy(x + y)^2},$$

đúng vì $4xy \ge 4y^2 \ge (y + z)^2$ và $(x + y)^2 \ge (x + z)^2$.

Từ (1), ta chỉ cần chứng minh

$$(xy + yz + zx)\left(\frac{1}{4xy} + \frac{2}{(y + z)(z + x)}\right) \ge \frac{9}{4}. \tag{2}$$

Do $\dfrac{xy + yz + zx}{4xy} = \dfrac{1}{4} + \dfrac{z(x + y)}{4xy}$ và $\dfrac{2(xy + yz + zx)}{(y + z)(z + x)} = 2 - \dfrac{2z^2}{(y + z)(z + x)}$, bất đẳng thức (2) tương đương với

$$\frac{z(x + y)}{4xy} \ge \frac{2z^2}{(y + z)(z + x)} \Leftrightarrow (x + y)(y + z)(z + x) \ge 8xyz \Leftrightarrow z(x - y)^2 + x(y - z)^2 + y(z - x)^2 \ge 0$$

(luôn đúng). Vậy ta có đpcm. $\square$

*Nhận xét (Tạ Ngọc Trí).* Rất nhiều bạn ở khắp các tỉnh thành giải đúng bài này (đa số đưa về $(*)$ rồi dùng bất đẳng thức Schur).

## Bài T12/421

**Đề bài.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$ với $BC > CA > AB$. Trên $(O)$ lấy sáu điểm phân biệt $M, N, P, Q, R, S$ (khác $A, B, C$) sao cho $QB = BC = CR$, $SC = CA = AM$ và $NA = AB = BP$. Gọi $I_A, I_B, I_C$ lần lượt là tâm đường tròn nội tiếp các tam giác $APS, BNR$ và $CMQ$. Chứng minh rằng $\triangle I_A I_B I_C \sim \triangle ABC$.*

**Lời giải.** Ta sử dụng hai bổ đề về góc định hướng:
- *Bổ đề 1:* $\triangle ABC$ và $\triangle A'B'C'$ đồng dạng cùng hướng $\Leftrightarrow (BA, BC) \equiv (B'A', B'C') \pmod{\pi}$ và $(CA, CB) \equiv (C'A', C'B') \pmod{\pi}$ $\Leftrightarrow \dfrac{AB}{AC} = \dfrac{A'B'}{A'C'}$ và $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv (\overrightarrow{A'B'}, \overrightarrow{A'C'}) \pmod{2\pi}$.
- *Bổ đề 2:* $\triangle ABC$ và $\triangle A'B'C'$ đồng dạng ngược hướng $\Leftrightarrow (BA, BC) \equiv -(B'A', B'C') \pmod{\pi}$ và $(CA, CB) \equiv -(C'A', C'B') \pmod{\pi}$ $\Leftrightarrow \dfrac{AB}{AC} = \dfrac{A'B'}{A'C'}$ và $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv -(\overrightarrow{A'B'}, \overrightarrow{A'C'}) \pmod{2\pi}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-10-t12-421.svg' | relative_url }}" alt="Hình vẽ Bài T12/421">
</figure>

Kí hiệu $(XYZ)$ là đường tròn đi qua ba điểm $X, Y, Z$.

Vì $QB = BC = CR$ nên $B, C, Q, R$ là bốn đỉnh hình thang cân đáy $BC, QR$, suy ra

$$RB = CQ. \tag{1}$$

Vì $MA = CA$, $MO = CO$ và $NA = BA$, $NO = BO$ nên $OA$ là trung trực chung của $MC$ và $NB$, suy ra $MN = BC = BQ = CR$. Do đó:
- $B, M, N, Q$ là bốn đỉnh hình thang cân đáy $BM, NQ$ $\quad (2)$
- $C, M, N, R$ là bốn đỉnh hình thang cân đáy $CN, MR$. $\quad (3)$

Từ đó:

$$(RB, RN) \equiv (QB, QN) \equiv (NQ, NM) \equiv (CQ, CM) \pmod{\pi}, \tag{4}$$

$$(BR, BN) \equiv (CR, CN) \equiv (NC, NM) \equiv (QC, QM) \pmod{\pi}. \tag{5}$$

Từ (1), (4) và (5), theo Bổ đề 1 suy ra $\triangle RBN$ và $\triangle CQM$ bằng nhau cùng hướng (6). Phép quay tâm $O$ biến $\triangle RBN$ thành $\triangle CQM$ biến $I_B$ thành $I_C$ và $B$ thành $Q$, nên $\dfrac{OI_B}{OI_C} = \dfrac{OB}{OQ} = \dfrac{OB}{OC}$ và (vì $\triangle BQC$ cân tại $B$):

$$(\overrightarrow{OI_B}, \overrightarrow{OI_C}) \equiv (\overrightarrow{OB}, \overrightarrow{OQ}) \equiv -(\overrightarrow{OB}, \overrightarrow{OC}) \pmod{2\pi}.$$

Theo Bổ đề 2, $\triangle OI_B I_C$ đồng dạng ngược hướng với $\triangle OBC$ (7). Tương tự, $\triangle OI_A I_C$ đồng dạng ngược hướng với $\triangle OAC$ (8). Từ (7) và (8) suy ra:

$$\frac{I_C I_B}{I_C I_A} = \frac{I_C I_B}{I_C O} \cdot \frac{I_C O}{I_C I_A} = \frac{CB}{CO} \cdot \frac{CO}{CA} = \frac{CB}{CA},$$

$$(\overrightarrow{I_C I_B}, \overrightarrow{I_C I_A}) \equiv (\overrightarrow{I_C I_B}, \overrightarrow{I_C O}) + (\overrightarrow{I_C O}, \overrightarrow{I_C I_A}) \equiv -(\overrightarrow{CB}, \overrightarrow{CO}) - (\overrightarrow{CO}, \overrightarrow{CA}) \equiv -(\overrightarrow{CB}, \overrightarrow{CA}) \pmod{2\pi}.$$

Áp dụng Bổ đề 2 lần nữa, ta kết luận $\triangle I_A I_B I_C$ đồng dạng (ngược hướng) với $\triangle ABC$. $\square$

*Nhận xét (Nguyễn Minh Hà).* Bài toán đòi hỏi kĩ năng dùng góc định hướng để chứng minh không phụ thuộc hình vẽ. Các bạn ở Vĩnh Phúc, Thái Bình, Hưng Yên, Hòa Bình, Nghệ An, Quảng Ngãi, Đồng Tháp, Đồng Nai, Bến Tre, Long An, Đắk Lắk có lời giải tốt.

## Bài L1/421

**Đề bài.** *Ba chất lỏng trong suốt có chiết suất lần lượt là $n_1 = 1{,}45$; $n_2 = 1{,}4$; $n_3 = 1{,}35$ (hình vẽ). Đặt vật sáng $A$ trong chất lỏng thứ nhất (dưới cùng) cách mặt $I'$ là $I'A = d_1 = 29\text{ cm}$; lớp thứ hai dày $l_2 = 7\text{ cm}$, lớp thứ ba dày $l_3 = 8{,}1\text{ cm}$. Đặt mắt trong không khí ($n_4 = 1$) nhìn thẳng đứng xuống sẽ thấy ảnh $D$ của vật $A$ cách mặt trên cùng $L'$ bao nhiêu xentimét?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-10-l1-421.svg' | relative_url }}" alt="Hình vẽ Bài L1/421 — Ba lớp chất lỏng">
</figure>

**Lời giải.** Áp dụng công thức lưỡng chất phẳng liên tiếp:
- Qua mặt phân cách $n_1 - n_2$, vật $A$ cho ảnh $B$ cách mặt $I'$ một khoảng $d'_1$:

$$\frac{n_1}{d_1} + \frac{n_2}{d'_1} = 0 \implies d'_1 = -\frac{n_2}{n_1}d_1 = -\frac{1{,}4}{1{,}45}\cdot 29 = -28\text{ cm}.$$

- $B$ trở thành vật qua mặt phân cách $n_2 - n_3$, cho ảnh $C$ cách mặt $K'$ một khoảng $d'_2$:

$$d'_2 = -\frac{n_3}{n_2}(l_2 - d'_1) = -\frac{1{,}35}{1{,}4}(7 + 28) = -33{,}75\text{ cm}.$$

- $C$ trở thành vật qua mặt phân cách $n_3 - n_4$, cho ảnh $D$ cách mặt trên cùng $L'$ một khoảng $d'_3$:

$$d'_3 = -\frac{n_4}{n_3}(l_3 - d'_2) = -\frac{1}{1{,}35}(8{,}1 + 33{,}75) = -31\text{ cm}.$$

Vậy ảnh cuối cùng $D$ là ảnh ảo, nằm cách mặt trên cùng $L'$ một khoảng $31\text{ cm}$. $\square$

*Nhận xét (Nguyễn Xuân Quang).* Các bạn ở Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Đồng Tháp có lời giải đúng.

## Bài L2/421

**Đề bài.** *Một con lắc đơn có chu kì dao động $T = 2\text{ s}$ ở nơi có $g = 9{,}8\text{ m/s}^2$ và ở $0^\circ\text{C}$. Dây treo có khối lượng không đáng kể, hệ số nở dài $\alpha = 2 \cdot 10^{-5}\text{ K}^{-1}$.*

*a) Tính chiều dài $l_0$ ở $0^\circ\text{C}$ và chu kì ở $20^\circ\text{C}$.*

*b) Để con lắc ở $20^\circ\text{C}$ vẫn có chu kì $2\text{ s}$, tích điện $q = 10^{-9}\text{ C}$ cho quả cầu rồi đặt trong điện trường đều nằm ngang, song song với mặt phẳng dao động. Biết $m = 1\text{ g}$, lấy $\pi^2 = 10$. Tính cường độ điện trường $E$.*

**Lời giải.**

a) Từ $T_0 = 2\pi\sqrt{\dfrac{l_0}{g}}$ suy ra $l_0 = \dfrac{gT_0^2}{4\pi^2} = \dfrac{9{,}8 \cdot 2^2}{4 \cdot 10} = 0{,}98\text{ m}$.

Ở $20^\circ\text{C}$ ($\Delta t = 20^\circ\text{C}$), ta có

$$T_{20} = T_0\sqrt{1 + \alpha\Delta t} = 2\sqrt{1 + 2 \cdot 10^{-5} \cdot 20} \approx 2{,}0004\text{ s}.$$

b) Ở vị trí cân bằng, quả cầu chịu trọng lực $\vec{P} = m\vec{g}$, lực tĩnh điện $\vec{F} = q\vec{E}$ và lực căng dây $\vec{T}$ với $\vec{P} + \vec{F} + \vec{T} = \vec{0}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/figures/fig-10-l2-421.svg' | relative_url }}" alt="Hình vẽ Bài L2/421 — Con lắc đơn trong điện trường đều">
</figure>

Đặt $\vec{P}' = \vec{P} + \vec{F}$, do $\vec{P} \perp \vec{F}$ nên $P'^2 = P^2 + F^2 \Rightarrow g' = g\sqrt{1 + \dfrac{q^2 E^2}{m^2 g^2}}$.

Vì $F = qE \ll P$ nên $\dfrac{q^2 E^2}{m^2 g^2} \ll 1$, ta dùng xấp xỉ $\dfrac{g'}{g} \approx 1 + \dfrac{q^2 E^2}{2m^2 g^2}$.

Để $T'_{20} = T_0$ thì $\dfrac{l_{20}}{l_0} = \dfrac{g'}{g} \Leftrightarrow 1 + \alpha\Delta t = 1 + \dfrac{q^2 E^2}{2m^2 g^2}$. Từ đó:

$$E = \frac{mg}{q}\sqrt{2\alpha\Delta t} = \frac{10^{-3} \cdot 9{,}8}{10^{-9}}\sqrt{2 \cdot 2 \cdot 10^{-5} \cdot 20} \approx 2{,}77 \cdot 10^5\text{ V/m}. \quad \square$$

*Nhận xét (Nguyễn Văn Thuận).* Nhiều bạn ở Tiền Giang, Bắc Ninh, Nghệ An, Thái Bình, Nam Định, Hưng Yên, Hà Nội, Thái Nguyên, Đồng Tháp, Thanh Hóa có lời giải ngắn gọn và tốt.
