---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 422)"
slug: "10-giai-bai-ky-truoc-422"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 426
month: "12"
year: 2012
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/426/10-giai-bai-ky-truoc-422/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/photos/header-giaibaikytruoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/422

**Đề bài.** *Cho $A = 1 - \dfrac{1}{2} + \dfrac{1}{3} - \dfrac{1}{4} + \dots + \dfrac{1}{2011} - \dfrac{1}{2012}$ và $B = \dfrac{1}{1007} + \dfrac{1}{1008} + \dots + \dfrac{1}{2012}$. Tính $\left(\dfrac{A}{B}\right)^{2012}$.*

**Lời giải.** Ta biến đổi $B$ như sau:

$$\begin{aligned}
B &= \left(1 + \frac{1}{2} + \dots + \frac{1}{1006} + \frac{1}{1007} + \dots + \frac{1}{2012}\right) - \left(1 + \frac{1}{2} + \dots + \frac{1}{1006}\right) \\
&= \left(1 + \frac{1}{2} + \dots + \frac{1}{2012}\right) - 2\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2012}\right) \\
&= 1 - \frac{1}{2} + \frac{1}{3} - \dots + \frac{1}{2011} - \frac{1}{2012} = A.
\end{aligned}$$

Suy ra $\left(\dfrac{A}{B}\right)^{2012} = 1^{2012} = 1$. $\square$

*Nhận xét (Nguyễn Việt Hải).* Rất nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định trình bày đúng và gọn.

## Bài T2/422

**Đề bài.** *Cho đa thức $f(x)$ hệ số nguyên thỏa mãn $f(3)\cdot f(4) = 5$. Chứng minh đa thức $f(x) - 6$ không có nghiệm nguyên.*

**Lời giải.** Giả sử $f(x) - 6$ có nghiệm nguyên $a$, khi đó $f(x) - 6 = (x - a)Q(x)$ với $Q(x) \in \mathbb{Z}[x]$. Suy ra

$$f(3) = (3 - a)Q(3) + 6; \qquad f(4) = (4 - a)Q(4) + 6. \tag{1}$$

Thay vào $f(3)f(4) = 5$:

$$(3 - a)(4 - a)Q(3)Q(4) + 6(3 - a)Q(3) + 6(4 - a)Q(4) + 36 = 5. \tag{2}$$

Vì $3 - a$ và $4 - a$ là hai số nguyên liên tiếp nên $(3 - a)(4 - a)$ chẵn, dẫn đến vế trái của (2) chẵn trong khi vế phải bằng $5$ lẻ — vô lí. Vậy $f(x) - 6$ không có nghiệm nguyên. $\square$

*Nhận xét (Trần Hữu Nam).* Từ (1) cũng thấy ngay một trong hai số $3 - a, 4 - a$ chẵn nên $f(3)$ hoặc $f(4)$ chẵn, trái với $f(3)f(4) = 5$. Các bạn ở Thanh Hóa, Quảng Ngãi, TP. Hồ Chí Minh có lời giải chặt chẽ.

## Bài T3/422

**Đề bài.** *Tìm các số nguyên $a, b, c$ sao cho $2^a + 8b^2 - 3^c = 283$. $\quad (1)$*

**Lời giải.** Từ $2^a - 3^c = 283 - 8b^2 \in \mathbb{Z}$ suy ra $a, c \in \mathbb{N}$ (nếu một trong hai số âm thì hiệu không nguyên; nếu cả hai đều âm thì $|2^a - 3^c| < 1$ không thể bằng $283 - 8b^2$ vì $283 - 8b^2 \equiv 3 \pmod{8}$, khác $0$).

Viết lại (1) dưới dạng $2^a = 8(35 - b^2) + (3 + 3^c)$. Vì $3^c \equiv 1$ hoặc $3 \pmod{8}$ nên $2^a \equiv 4$ hoặc $6 \pmod{8}$. Kiểm tra các giá trị $a = 0, 1$ và $a \ge 3$ đều không thỏa mãn, do đó bắt buộc $a = 2$. Khi đó

$$8b^2 = 279 + 3^c.$$

- Với $c = 0$: $8b^2 = 280 \Rightarrow b^2 = 35$ (loại).
- Với $c = 1$: $8b^2 = 282 \Rightarrow b^2 = \dfrac{141}{4}$ (loại).
- Với $c = 2$: $8b^2 = 288 \Rightarrow b = \pm 6$ (nhận).
- Với $c \ge 3$: $279 + 3^c \vdots 9 \Rightarrow b \vdots 3$, đặt $b = 3d$ ($d \in \mathbb{Z}$) được $8d^2 = 31 + 3^{c-2}$. Vế trái chia $3$ dư $0$ hoặc $2$, còn vế phải chia $3$ dư $1$ (mâu thuẫn).

Vậy có đúng hai bộ số nguyên $(a; b; c)$ thỏa mãn là $(2; 6; 2)$ và $(2; -6; 2)$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc).* Nhiều bạn chỉ xét $a, b, c \in \mathbb{N}$ nên thiếu nghiệm. Tuyên dương các bạn ở Vĩnh Phúc, Hải Dương, Phú Thọ, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh.

## Bài T4/422

**Đề bài.** *Cho $\triangle ABC$ có $BC = a, CA = b, AB = c$, $\widehat{ABC} = 45^\circ$ và $\widehat{ACB} = 120^\circ$. Trên tia đối của tia $CB$ lấy $I$ sao cho $\widehat{AIB} = 75^\circ$. Tính $AI$ theo $a, b, c$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-10-t4-422.svg' | relative_url }}" alt="Hình vẽ Bài T4/422">
</figure>

Kẻ tia $IK$ sao cho $\widehat{CIK} = 60^\circ$ ($K \in AC$). Khi đó $\widehat{AIK} = 75^\circ - 60^\circ = 15^\circ$.

Trong $\triangle ABC$ có $\widehat{BAC} = 180^\circ - 45^\circ - 120^\circ = 15^\circ = \widehat{AIK}$. Vì $\widehat{ACB} = 120^\circ$ nên $\widehat{ACI} = 60^\circ$, kết hợp $\widehat{CIK} = 60^\circ$ suy ra $\triangle KIC$ đều, nên $\widehat{CKI} = 60^\circ$ và $KI = IC = CK$.

Suy ra $\widehat{AKI} = 120^\circ = \widehat{BCA}$, do đó $\triangle AKI \sim \triangle BCA$ (g.g), kéo theo

$$\frac{AI}{AB} = \frac{AK}{BC} = \frac{KI}{AC} = \frac{AK + KC}{BC + AC} = \frac{AC}{BC + AC} = \frac{b}{a + b}.$$

Vậy $AI = \dfrac{bc}{a + b}$. $\square$

*Nhận xét (Nguyễn Xuân Bình).* Nhờ hệ thức $\dfrac{2a}{\sqrt{6} - \sqrt{2}} = \dfrac{b}{\sqrt{2}} = \dfrac{c}{\sqrt{3}}$, các dạng đáp số tương đương như $\dfrac{3ab}{c}$ hay $\dfrac{2ac}{b}$ đều đúng. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Thanh Hóa, Nghệ An, Hà Nam, Quảng Ngãi, TP. Hồ Chí Minh giải tốt.

## Bài T5/422

**Đề bài.** *Điểm $K$ nằm trên cạnh $BC$ của $\triangle ABC$. Chứng minh $AK^2 = AB \cdot AC - KB \cdot KC$ khi và chỉ khi $AB = AC$ hoặc $\widehat{BAK} = \widehat{CAK}$.*

**Lời giải.** *(Theo bạn Nguyễn Đức Thuận, 8A3, THCS Lâm Thao, Phú Thọ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-10-t5-422.svg' | relative_url }}" alt="Hình vẽ Bài T5/422">
</figure>

Kẻ đường cao $AH \perp BC$, xét trường hợp $H$ nằm giữa $B$ và $K$ (trường hợp $H$ nằm giữa $C$ và $K$ tương tự). Ta có $AB^2 = AH^2 + BH^2$, $AC^2 = AH^2 + CH^2$, $AK^2 = AH^2 + HK^2$.

Chú ý $\widehat{BAK} = \widehat{CAK} \Leftrightarrow \dfrac{AB}{AC} = \dfrac{BK}{CK} \Leftrightarrow AB \cdot CK - AC \cdot BK = 0$. Ta chứng minh

$$(AB - AC)(AB \cdot CK - AC \cdot BK) = 0 \Leftrightarrow AK^2 = AB \cdot AC - BK \cdot CK.$$

Thật vậy, vì $BK + CK = BC$:

$$\begin{aligned}
(AB - AC)(AB \cdot CK - AC \cdot BK) = 0 &\Leftrightarrow AB^2 \cdot CK + AC^2 \cdot BK = AB \cdot AC \cdot BC \\
&\Leftrightarrow (AH^2 + BH^2)CK + (AH^2 + CH^2)BK = AB \cdot AC \cdot BC \\
&\Leftrightarrow AH^2 \cdot BC + (BK - HK)^2 CK + (CK + HK)^2 BK = AB \cdot AC \cdot BC \\
&\Leftrightarrow AH^2 \cdot BC + HK^2 \cdot BC + BK \cdot CK \cdot BC = AB \cdot AC \cdot BC \\
&\Leftrightarrow AH^2 + HK^2 + BK \cdot CK = AB \cdot AC \Leftrightarrow AK^2 = AB \cdot AC - BK \cdot CK. \quad \square
\end{aligned}$$

*Nhận xét (Nguyễn Thị Thanh).* Các bạn ở Hải Dương, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh có lời giải tốt.

## Bài T6/422

**Đề bài.** *Cho $\triangle ABC$ không cân có $BC = a, CA = b, AB = c$. Gọi $(AA_1, AA_2)$, $(BB_1, BB_2)$, $(CC_1, CC_2)$ lần lượt là các đường trung tuyến và đường cao tương ứng với các đỉnh $A, B, C$. Chứng minh rằng*

$$\frac{a^2}{b^2 - c^2}\overrightarrow{A_1 A_2} + \frac{b^2}{c^2 - a^2}\overrightarrow{B_1 B_2} + \frac{c^2}{a^2 - b^2}\overrightarrow{C_1 C_2} = \vec{0}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-10-t6-422.svg' | relative_url }}" alt="Hình vẽ Bài T6/422">
</figure>

Vì $AA_2 \perp BC$ và $A_1$ là trung điểm $BC$, ta có

$$b^2 - c^2 = AC^2 - AB^2 = A_2 C^2 - A_2 B^2 = \bigl(\overline{A_2 C} + \overline{A_2 B}\bigr)\bigl(\overline{A_2 C} - \overline{A_2 B}\bigr) = \overline{BC}\cdot 2\overline{A_2 A_1}.$$

Do đó

$$\frac{a^2}{b^2 - c^2}\overrightarrow{A_1 A_2} = \frac{\overline{BC}}{2\overline{A_2 A_1}}\overrightarrow{A_1 A_2} = \frac{1}{2}\overrightarrow{CB}. \tag{1}$$

Tương tự $\dfrac{b^2}{c^2 - a^2}\overrightarrow{B_1 B_2} = \dfrac{1}{2}\overrightarrow{AC}$ (2) và $\dfrac{c^2}{a^2 - b^2}\overrightarrow{C_1 C_2} = \dfrac{1}{2}\overrightarrow{BA}$ (3). Cộng (1), (2), (3) vế theo vế suy ra tổng bằng $\dfrac{1}{2}(\overrightarrow{CB} + \overrightarrow{AC} + \overrightarrow{BA}) = \vec{0}$. $\square$

*Nhận xét (Hồ Quang Vinh).* Rất nhiều bạn trên cả nước giải đúng và gọn bài này.

## Bài T7/422

**Đề bài.** *Cho $a, b, c \in (0; 1)$ thỏa mãn $ab + bc + ca + a + b + c = 1 + abc$. Chứng minh rằng*

$$\frac{1 + a}{1 + a^2} + \frac{1 + b}{1 + b^2} + \frac{1 + c}{1 + c^2} \le \frac{3}{4}(3 + \sqrt{3}).$$

**Lời giải.** Điều kiện tương đương với $\dfrac{a + b}{1 - ab} = \dfrac{1 - c}{1 + c}$. Đặt $a = \tan\alpha$, $b = \tan\beta$, $c = \tan\gamma$ với $\alpha, \beta, \gamma \in \left(0; \dfrac{\pi}{4}\right)$, ta được $\tan(\alpha + \beta) = \tan\left(\dfrac{\pi}{4} - \gamma\right)$, suy ra $\alpha + \beta + \gamma = \dfrac{\pi}{4}$.

Khi đó

$$\begin{aligned}
\sum_{\text{cyc}} \frac{1 + a}{1 + a^2} &= \sum_{\text{cyc}} \cos\alpha(\cos\alpha + \sin\alpha) \\
&= \frac{1}{2}\bigl(\sin 2\alpha + \sin 2\beta + \sin 2\gamma + \cos 2\alpha + \cos 2\beta + \cos 2\gamma + 3\bigr).
\end{aligned}$$

Vì $4\alpha + 4\beta + 4\gamma = \pi$ nên $4\alpha, 4\beta, 4\gamma$ là ba góc một tam giác; áp dụng các bất đẳng thức lượng giác quen thuộc $\sin 2\alpha + \sin 2\beta + \sin 2\gamma \le \dfrac{3}{2}$ và $\cos 2\alpha + \cos 2\beta + \cos 2\gamma \le \dfrac{3\sqrt{3}}{2}$, ta thu được

$$\sum_{\text{cyc}} \frac{1 + a}{1 + a^2} \le \frac{1}{2}\left(\frac{3}{2} + \frac{3\sqrt{3}}{2} + 3\right) = \frac{3}{4}(3 + \sqrt{3}).$$

Đẳng thức xảy ra khi $\alpha = \beta = \gamma = \dfrac{\pi}{12}$, tức $a = b = c = 2 - \sqrt{3}$. $\square$

*Nhận xét (Nguyễn Thanh Hồng).* Các bạn ở Thái Bình, Vĩnh Phúc, Hà Tĩnh, Đồng Tháp, Đắk Lắk có lời giải tốt.

## Bài T8/422

**Đề bài.** *Cho tam giác nhọn $ABC$ có các góc đều lớn hơn $45^\circ$. Chứng minh*

$$\frac{2}{1 + \tan A} + \frac{2}{1 + \tan B} + \frac{2}{1 + \tan C} \le 3(\sqrt{3} - 1).$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Xét hàm số $f(x) = \dfrac{2}{1 + \tan x}$ trên $\left(\dfrac{\pi}{4}; \dfrac{\pi}{2}\right)$. Ta có

$$f'(x) = -\frac{2}{(\sin x + \cos x)^2} = -\frac{1}{\sin^2\left(x + \dfrac{\pi}{4}\right)}, \qquad f''(x) = \frac{2\cos\left(x + \dfrac{\pi}{4}\right)}{\sin^3\left(x + \dfrac{\pi}{4}\right)} < 0, \quad \forall x \in \left(\frac{\pi}{4}; \frac{\pi}{2}\right).$$

Vì đồ thị hàm số lồi lên trên $\left(\dfrac{\pi}{4}; \dfrac{\pi}{2}\right)$ nên tiếp tuyến tại $x = \dfrac{\pi}{3}$ nằm phía trên đồ thị:

$$\frac{2}{1 + \tan x} \le (-8 + 4\sqrt{3})\left(x - \frac{\pi}{3}\right) + \sqrt{3} - 1. \tag{1}$$

Áp dụng (1) cho $A, B, C \in \left(\dfrac{\pi}{4}; \dfrac{\pi}{2}\right)$ rồi cộng vế theo vế (với $A + B + C = \pi$) ta thu được

$$\frac{2}{1 + \tan A} + \frac{2}{1 + \tan B} + \frac{2}{1 + \tan C} \le 3(\sqrt{3} - 1).$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét (Nguyễn Anh Dũng).* Các bạn ở Hưng Yên, Vĩnh Phúc, Thái Bình, Nghệ An, Hà Tĩnh, Đồng Nai, Đồng Tháp có lời giải tốt.

## Bài T9/422

**Đề bài.** *Xét hai dãy số $(a_n)$ và $(b_n)$ xác định bởi $a_0 = 3, b_0 = -3$, và $a_n = 3a_{n-1} + 2b_{n-1}$, $b_n = 4a_{n-1} + 3b_{n-1}$ với $n \ge 1$. Tìm tất cả các số tự nhiên $n$ để $\displaystyle\prod_{k=0}^{n} (b_k^2 + 9)$ là số chính phương.*

**Lời giải.** Với mọi $n \ge 1$, tính trực tiếp:

$$2a_n^2 - b_n^2 = 2(3a_{n-1} + 2b_{n-1})^2 - (4a_{n-1} + 3b_{n-1})^2 = 2a_{n-1}^2 - b_{n-1}^2. \tag{1}$$

Vì $2a_0^2 - b_0^2 = 2\cdot 3^2 - (-3)^2 = 9$, suy ra $2a_n^2 - b_n^2 = 9 \Rightarrow b_n^2 + 9 = 2a_n^2$ với mọi $n \ge 0$ (và $a_n \in \mathbb{Z} \setminus \{0\}$). Do đó

$$\prod_{k=0}^{n} (b_k^2 + 9) = 2^{n+1}\left(\prod_{k=0}^{n} a_k\right)^2.$$

Biểu thức này là số chính phương khi và chỉ khi $n + 1 \vdots 2$, tức $n$ là số nguyên dương lẻ. $\square$

*Nhận xét (Nguyễn Minh Đức).* Các bạn ở Thái Bình, Thanh Hóa, Nghệ An có lời giải tốt.

## Bài T10/422

**Đề bài.** *Cho $n \in \mathbb{N}^*$. Có bao nhiêu xâu kí tự độ dài $n$: $a_1 a_2 \dots a_n$ với $a_i \in \{0, 1, \dots, 9\}$ mà chữ số $0$ xuất hiện chẵn lần ($0, 2, 4, \dots$)?*

**Lời giải.** Gọi $S(n)$ là số xâu độ dài $n$ thỏa mãn đề bài; rõ ràng $S(1) = 9$. Với $n \ge 2$:
- Nếu $a_1 = 0$: xâu $a_2 \dots a_n$ dài $n - 1$ phải chứa lẻ lần chữ số $0$, nên có $10^{n-1} - S(n - 1)$ cách chọn.
- Nếu $a_1 \in \{1, \dots, 9\}$: có $9$ cách chọn $a_1$ và $S(n - 1)$ cách chọn $a_2 \dots a_n$, nên có $9S(n - 1)$ cách chọn.

Do đó $S(n) = 10^{n-1} - S(n - 1) + 9S(n - 1) = 10^{n-1} + 8S(n - 1)$. Giải phương trình truy hồi với $S(1) = 9$ thu được

$$S(n) = 4 \cdot 8^{n-1} + 5 \cdot 10^{n-1} \quad (n \ge 1). \quad \square$$

*Nhận xét (Tạ Ngọc Trí).* Một số bạn tính trực tiếp theo nhị thức Newton cũng cho kết quả đúng. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Ngãi, Bình Định, Đồng Nai, Đắk Lắk giải đúng.

## Bài T11/422

**Đề bài.** *Cho dãy số thực $(u_n)$ xác định bởi $u_0 = a \in [0; 2)$ và $u_n = \dfrac{u_{n-1}^2 - 1}{n}$ với mọi $n \ge 1$. Tìm $\displaystyle\lim_{n \to +\infty} (u_n\sqrt{n})$.*

**Lời giải.** Ta chứng minh luôn tồn tại $k \in \mathbb{N}$ sao cho $u_k \in [-1; 1]$.
- Nếu $a \in [0; 1]$ thì chọn $k = 0$.
- Nếu $a \in (1; 2)$, giả sử trái lại $u_n \notin [-1; 1]$ với mọi $n \ge 0$; khi đó $u_n > 1$ với mọi $n \ge 0$. Với mỗi $k \ge 1$, ta có

$$\frac{k + 2 - u_k}{k + 1 - u_{k-1}} = \frac{k + 1 + u_{k-1}}{k} > \frac{k + 1}{k}.$$

Nhân vế theo vế cho $k = 1, \dots, n$ thu được

$$\frac{n + 2 - u_n}{2 - u_0} > \frac{(n + 1)(n + 2)}{2} \implies u_n < (n + 1)(n + 2)\left(\frac{1}{n + 1} - \frac{2 - u_0}{2}\right).$$

Với $n > \dfrac{u_0}{2 - u_0}$, vế phải âm trong khi $u_n > 1$, mâu thuẫn.

Vậy tồn tại $k$ để $u_k \in [-1; 1]$. Từ đó bằng quy nạp ta có $|u_n| \le \dfrac{1}{n}$ với mọi $n > k$, nên $|u_n\sqrt{n}| \le \dfrac{1}{\sqrt{n}} \to 0$. Vậy $\displaystyle\lim_{n \to +\infty} (u_n\sqrt{n}) = 0$. $\square$

*Nhận xét (Nguyễn Văn Mậu).* Các bạn ở Vĩnh Phúc, Hòa Bình, Hưng Yên, Nghệ An, Hà Tĩnh có lời giải đúng.

## Bài T12/422

**Đề bài.** *Cho $\triangle ABC$ nội tiếp đường tròn $(O)$ với các đường cao $AD, BE, CF$ và đường kính $AA'$. Các đường thẳng $A'B, A'C$ cắt $AC, AB$ lần lượt tại $M, N$; $P, Q \in EF$ sao cho $PB, QC \perp BC$. Đường thẳng qua $A$ vuông góc với $QN, PM$ lần lượt cắt $(O)$ tại $X, Y$. Tiếp tuyến của $(O)$ tại $X, Y$ cắt nhau tại $J$. Chứng minh $JA' \perp BC$.*

**Lời giải.** Gọi $S$ là trung điểm $AH$, $K = BC \cap HA'$, $L \in (O)$ sao cho $AL \parallel BC$, và kẻ $ST \parallel AL$. Kí hiệu $(B)$ là đường tròn điểm tâm $B$ bán kính $0$, và $(S)$ là đường tròn tâm $S$ bán kính $SA$ (đường kính $AH$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-10-t12-422.svg' | relative_url }}" alt="Hình vẽ Bài T12/422">
</figure>

- Ta có $\mathcal{P}_{M/(B)} = BM^2 = \overline{BE}\cdot \overline{BA} = \mathcal{P}_{M/(S)}$ (vì $\widehat{ABM} = 90^\circ, BE \perp AM$ và $\widehat{HEA} = 90^\circ$). $\quad (1)$
- Lại có $\widehat{PBF} = \widehat{FAH} = \widehat{FEH}$ (do $BP \parallel AH$ và $A, H, E, F$ đồng viên), nên $PB$ tiếp xúc với $(HEF)$, suy ra $PB^2 = \overline{PE}\cdot \overline{PF}$, tức $\mathcal{P}_{P/(B)} = \mathcal{P}_{P/(S)}$. $\quad (2)$

Từ (1) và (2) suy ra $MP$ là trục đẳng phương của $(B)$ và $(S)$, do đó $SB \perp MP$. Kết hợp $AY \perp MP$ suy ra $SB \parallel AY$; tương tự $SC \parallel AX$.

Mặt khác $A'BHC$ là hình bình hành nên $KA' = KH$; kết hợp $SA = SH$ suy ra $SK \parallel AA'$. Do $ST \parallel AL$, các chùm đường thẳng song song tương ứng cho tỉ số kép bằng nhau:

$$S(BCKT) = A(YXA'L). \tag{3}$$

Vì $KB = KC$ và $ST \parallel BC$ nên $S(BCKT) = -1$ (4). Từ (3) và (4) suy ra $A(YXA'L) = -1$, tức tứ giác $YA'XL$ điều hòa trên $(O)$. Do $JX, JY$ là hai tiếp tuyến tại $X, Y$ của $(O)$ nên $J, A', L$ thẳng hàng. Vì $AA'$ là đường kính nên $A'L \perp AL$, kéo theo $JA' \perp AL \parallel BC$, hay $JA' \perp BC$. $\square$

*Nhận xét (Nguyễn Minh Hà).* Bài toán khó; các bạn ở Nghệ An, Vĩnh Phúc, Hà Tĩnh, Hòa Bình, Nam Định, Đồng Nai có lời giải tốt.

## Bài L1/422

**Đề bài.** *Tính thời gian dao động âm truyền qua khoảng cách $l$ giữa hai điểm $A$ và $B$, biết nhiệt độ không khí biến đổi tuyến tính từ $T_1$ đến $T_2$ và vận tốc âm phụ thuộc nhiệt độ theo $v = \alpha\sqrt{T}$ ($\alpha$ là hằng số).*

**Lời giải.** Chọn trục $Ox$ dọc theo $AB$, gốc tại $A$. Tại tọa độ $x$, nhiệt độ là $T_x = T_1 + \dfrac{T_2 - T_1}{l}x$. Trong thời gian $\mathrm{d}t$, sóng truyền được $\mathrm{d}x = \alpha\sqrt{T_x}\,\mathrm{d}t$, suy ra

$$\int_0^t \alpha\,\mathrm{d}t = \int_0^l \frac{\mathrm{d}x}{\sqrt{T_1 + \dfrac{T_2 - T_1}{l}x}} \implies \alpha t = \frac{2l(\sqrt{T_2} - \sqrt{T_1})}{T_2 - T_1} = \frac{2l}{\sqrt{T_2} + \sqrt{T_1}}.$$

Vậy $t = \dfrac{2l}{\alpha(\sqrt{T_2} + \sqrt{T_1})}$. $\square$

*Nhận xét (Nguyễn Xuân Quang).* Các bạn ở Nam Định, Thái Bình, Nghệ An, Tiền Giang, Đồng Tháp giải đúng.

## Bài L2/422

**Đề bài.** *Một hệ gồm nhiều chất điểm tương tác theo cặp với lực $\vec{F}_{ij} = -\alpha m_i m_j \vec{r}_{ij}$ ($\alpha$ hằng số). Ban đầu mọi chất điểm đứng yên. Chứng minh chúng sẽ va chạm nhau sau một khoảng thời gian xác định.*

**Lời giải.** Chọn hệ quy chiếu gắn với khối tâm $G$ của hệ: $\displaystyle\sum_i m_i \vec{r}_i = \vec{0}$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-10-l2-422.svg' | relative_url }}" alt="Hình vẽ Bài L2/422 — Hệ chất điểm quy chiếu khối tâm G">
</figure>

Với $\vec{r}_{ij} = \vec{r}_j - \vec{r}_i$, tổng lực tác dụng lên chất điểm $m_j$ là

$$\vec{F}_j = \sum_i \vec{F}_{ij} = -\alpha m_j \sum_i m_i (\vec{r}_j - \vec{r}_i) = -\alpha M m_j \vec{r}_j,$$

trong đó $M = \displaystyle\sum_i m_i$. Phương trình chuyển động của $m_j$ trở thành $\vec{a}_j = -\alpha M \vec{r}_j$, tức $x'' + \omega^2 x = 0$ dọc theo phương $\vec{r}_j$, với $\omega = \sqrt{\alpha M}$.

Mọi chất điểm trong hệ đều dao động điều hòa quanh khối tâm $G$ với cùng chu kì $T = \dfrac{2\pi}{\sqrt{\alpha M}}$. Vì ban đầu đều đứng yên ở biên, tất cả chất điểm sẽ đồng thời đi qua vị trí cân bằng $G$ (va chạm nhau) sau khoảng thời gian $t = \dfrac{T}{4} = \dfrac{\pi}{2\sqrt{\alpha M}}$. $\square$

*Nhận xét (Nguyễn Văn Thuận).* Bài toán phức tạp nên kì này chưa có bạn nào giải đúng.
