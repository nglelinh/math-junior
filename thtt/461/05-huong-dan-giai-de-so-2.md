---
layout: thtt_article
title: "Hướng dẫn giải — Đề số 2"
slug: "05-huong-dan-giai-de-so-2"
section: "Thử sức trước kì thi"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 461
month: "11"
year: 2015
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/461/05-huong-dan-giai-de-so-2/
---

**Câu 1.**
a) Bạn đọc tự giải.

b) PT tiếp tuyến của đồ thị $(C)$ tại điểm $A(0; -1)$ là $y = 3x - 1$.

**Câu 2.**
a) Ta có

$$P = \frac{\cot\alpha \cdot \dfrac{1}{\sin^2\alpha}}{1 + 3\cot^3\alpha} = \frac{\cot\alpha(1 + \cot^2\alpha)}{1 + 3\cot^3\alpha} = \frac{2}{5}.$$

b) Giả sử $z = x + yi$ ($x, y \in \mathbb{R}$). Từ giả thiết có $|z - (3 - 4i)| = 1 \Rightarrow (x - 3)^2 + (y + 4)^2 = 1$. Tập hợp các điểm biểu diễn số phức $z$ đã cho là đường tròn có PT: $(x - 3)^2 + (y + 4)^2 = 1$.

**Câu 3.** ĐK: $0 < x \ne 1$; PT $\Leftrightarrow (x + 3)|x - 1| = 4x$ $(1)$.
- *Trường hợp 1:* $x > 1$. $(1) \Leftrightarrow x^2 - 2x - 3 = 0 \Leftrightarrow x = 3$.
- *Trường hợp 2:* $0 < x < 1$. $(1) \Leftrightarrow x^2 + 6x - 3 = 0 \Leftrightarrow x = 2\sqrt{3} - 3$.

Vậy tập nghiệm của $(1)$ là $T = \{3;\; 2\sqrt{3} - 3\}$.

**Câu 4.** Biến đổi vế trái của bất đẳng thức ta có

$$\begin{aligned}
VT &= \frac{x^2}{x^2 + a^2} - \frac{y^2}{a^2 + y^2} + a^2\left(\frac{1}{a^2 + y^2} - \frac{1}{x^2 + a^2}\right) \\
&= \frac{a^2(x^2 - y^2)}{(x^2 + a^2)(a^2 + y^2)} + a^2 \cdot \frac{x^2 - y^2}{(x^2 + a^2)(a^2 + y^2)} = \frac{2a^2(x - y)(x + y)}{(x^2 + a^2)(a^2 + y^2)}.
\end{aligned}$$

Do đó, BĐT cần chứng minh trở thành

$$\frac{2a^2(x - y)(x + y)}{(x^2 + a^2)(a^2 + y^2)} \ge 2 \cdot \frac{x - y}{x + y}.$$

- Nếu $x = y$ thì BĐT hiển nhiên đúng.
- Nếu $0 < x < y$ thì BĐT trên tương đương với

$$\frac{a^2(x + y)}{(x^2 + a^2)(a^2 + y^2)} \le \frac{1}{x + y} \Leftrightarrow a^2(x + y)^2 \le (x^2 + a^2)(a^2 + y^2) \Leftrightarrow (ax + ay)^2 \le (x^2 + a^2)(a^2 + y^2) \Leftrightarrow (xy - a^2)^2 \ge 0.$$

BĐT này đúng, suy ra đpcm.

**Câu 5.** Ta có $I = \displaystyle\int_0^2 (x - 2)\sqrt{\frac{x}{4 - x}}\,\mathrm{d}x = \int_0^2 (x - 2)\sqrt{\frac{2 - (2 - x)}{2 + (2 - x)}}\,\mathrm{d}x$.

Đặt $2 - x = 2\cos 2t$, với $t \in \left[0; \dfrac{\pi}{2}\right]$. Khi đó $\mathrm{d}x = 4\sin 2t\,\mathrm{d}t$. Khi $x = 0 \Rightarrow t = 0$; $x = 2 \Rightarrow t = \dfrac{\pi}{4}$.

$$\begin{aligned}
I &= 4\int_0^{\frac{\pi}{4}} (-2\cos 2t)\frac{\sin t}{\cos t}\sin 2t\,\mathrm{d}t = 8\int_0^{\frac{\pi}{4}} \cos 2t \cdot (\cos 2t - 1)\,\mathrm{d}t \\
&= 4\int_0^{\frac{\pi}{4}} (1 + \cos 4t - 2\cos 2t)\,\mathrm{d}t = \left. 4\left(t + \frac{1}{4}\sin 4t - \sin 2t\right) \right|_0^{\frac{\pi}{4}} = \pi - 4.
\end{aligned}$$

**Câu 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-05-de2-c6.svg' | relative_url }}" alt="Hình vẽ Câu 6 Đề số 2">
</figure>

Gọi $I, J$ lần lượt là trung điểm của $AB$ và $CD$; kẻ $SH \perp IJ$. Ta có $SH \perp (ABCD)$; $IJ = a$; $SI = \dfrac{a\sqrt{3}}{2}$; $SJ = \dfrac{a\sqrt{11}}{2}$.

Theo định lý côsin $\cos\widehat{SIH} = \dfrac{\sqrt{3}}{3} \Rightarrow \sin\widehat{SIH} = \dfrac{\sqrt{6}}{3} \Rightarrow SH = \dfrac{a\sqrt{2}}{2}$. $V_{S.ABCD} = \dfrac{a^3\sqrt{2}}{6}$ (đvtt).

Giao tuyến của $(SAD)$ và $(SBC)$ là đường thẳng $d$ đi qua $S$ và song song với $AD$. Qua $H$ kẻ đường thẳng song song với $AB$ cắt các đường thẳng $AD, BC$ lần lượt tại $E$ và $F$. Góc giữa hai mặt phẳng $(SAD)$ và $(SBC)$ là $\widehat{ESF}$. Ta có $SE = \dfrac{a\sqrt{3}}{2}$ nên $\cos\widehat{ESF} = \dfrac{1}{3}$.

**Câu 7.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-05-de2-c7.svg' | relative_url }}" alt="Hình vẽ Câu 7 Đề số 2">
</figure>

Kẻ $AH \perp BC$ ($H \in BC$) thì $H(1; -3)$ và $HA = HD = 5$. Ta có $HB \cdot HC = HA^2 = HD^2$ $(1)$. Gọi $I = HD \cap EF$ thì $ID = IH$ $(2)$. Từ $(1), (2)$ có $\dfrac{IE}{ID} = \dfrac{HB}{HD} = \dfrac{HD}{HC} = \dfrac{ID}{IF} = \dfrac{IH}{IF}$. Do đó $\triangle EID \backsim \triangle HIF$ (c.g.c), vậy $\widehat{IED} = \widehat{IHF}$, hay tứ giác $DEHF$ nội tiếp được. Đường tròn ngoại tiếp $\triangle DEF$ đi qua $3$ điểm $D(4; 1),\; M(2; -1 + \sqrt{6}),\; H(1; -3)$ có PT là: $(C): x^2 + y^2 - 5x + 2y + 1 = 0$.

Gọi $B(x_0; -3) \Rightarrow E\left(\dfrac{x_0 + 4}{2}; -1\right)$. Vì $E \in (C)$ nên

$$\left(\frac{x_0 + 4}{2}\right)^2 - 5\left(\frac{x_0 + 4}{2}\right) = 0 \Leftrightarrow \left[\begin{aligned} x_0 &= -4 \\ x_0 &= 6. \end{aligned}\right.$$

- Với $x_0 = -4$ thì $B(-4; -3),\; C(6; -3)$.
- Với $x_0 = 6$ thì $B(6; -3),\; C(-4; -3)$.

**Câu 8.** Gọi $M(1 + 2t; 3 - 3t; 2t)$, $N(5 + 6t'; 4t'; -5 - 5t')$. Ta có $d(M; (P)) = 2 \Leftrightarrow |2t - 1| = 1 \Leftrightarrow t = 0;\; t = 1$.
- Với $t = 0 \Rightarrow M(1; 3; 0)$, $\overrightarrow{MN} = (6t' + 4; 4t' - 3; -5t' - 5)$. $\overrightarrow{MN} \perp \vec{n}_P \Leftrightarrow \overrightarrow{MN} \cdot \vec{n}_P = 0 \Rightarrow t' = 0 \Rightarrow N(5; 0; -5)$.
- Với $t = 1 \Rightarrow M(3; 0; 2),\; N(-1; -4; 0)$.

**Câu 9.** Không gian mẫu $\Omega$ là tập hợp các cách chia $8$ đội thành $2$ bảng. Số phần tử của không gian mẫu là $|\Omega| = C_8^4$. Gọi $A$ là biến cố *"hai đội Việt Nam và Thái Lan nằm ở $2$ bảng khác nhau"* thì $\overline{A}$ là biến cố *"hai đội Việt Nam và Thái Lan nằm cùng một bảng"*. Số kết quả thuận lợi cho biến cố $\overline{A}$ bằng $|\Omega_{\overline{A}}| = C_2^1 \cdot C_6^2$. Xác suất của biến cố $\overline{A}$ là $P(\overline{A}) = \dfrac{|\Omega_{\overline{A}}|}{|\Omega|} = \dfrac{C_2^1 \cdot C_6^2}{C_8^4}$. Xác suất cần tìm $P(A) = 1 - P(\overline{A}) = 1 - \dfrac{C_2^1 \cdot C_6^2}{C_8^4} = \dfrac{4}{7}$.

**Câu 10.** ĐK: $\begin{cases} |x| > 1 \\ |x| \ne \sqrt{2} \end{cases}$ $(*)$. Khi đó PT đã cho tương đương với

$$\frac{x(x^2 - 2)}{\sqrt{x^2 - 1}(\sqrt{x^2 - 1} - 1)} = a \Leftrightarrow \frac{x(\sqrt{x^2 - 1} + 1)}{\sqrt{x^2 - 1}} = a \Leftrightarrow x + \frac{x}{\sqrt{x^2 - 1}} = a \tag{1}$$

Từ $(1)$ suy ra $x > 0$, cùng với ĐK $(*)$ ta sẽ chỉ giải PT đã cho với $x > 1;\; x \ne \sqrt{2}$. Khi đó biến đổi $(1)$ về PT tương đương $\dfrac{1}{\frac{1}{x}} + \dfrac{1}{\sqrt{1 - \left(\frac{1}{x}\right)^2}} = a$.

Vì $x > 1;\; x \ne \sqrt{2} \Rightarrow 0 < \dfrac{1}{x} < 1;\; \dfrac{1}{x} \ne \dfrac{\sqrt{2}}{2}$, đặt $\dfrac{1}{x} = \cos\alpha$; $0 < \alpha < \dfrac{\pi}{2};\; \alpha \ne \dfrac{\pi}{4}$ ta được PT

$$\frac{1}{\cos\alpha} + \frac{1}{\sin\alpha} = a \Leftrightarrow \sin\alpha + \cos\alpha = a\sin\alpha\cos\alpha.$$

Đặt $\sin 2\alpha = t$ thì bài toán đã cho trở thành: Giải và biện luận PT $a^2 t^2 - 4t - 4 = 0$ $(2)$, với $0 < t < 1$ ($a > 0$). Đặt $f(t) = a^2 t^2 - 4t - 4 = 0$ có $\Delta' = 4 + 4a^2 > 0,\; \forall a$. Do đó $f(t) = a^2 t^2 - 4t - 4 = 0$ luôn có hai nghiệm phân biệt. Ta có $f(0) = -4;\; f(1) = a^2 - 8$.

- Nếu $a^2 - 8 \le 0 \Leftrightarrow 0 < a \le 2\sqrt{2}$ thì $(2)$ không có nghiệm trong khoảng $(0; 1)$, nên PT đã cho vô nghiệm.
- Nếu $a^2 - 8 > 0 \Leftrightarrow a > 2\sqrt{2}$ thì $(2)$ có một nghiệm $t = \dfrac{2 + 2\sqrt{1 + a^2}}{a^2} = t_0 \in (0; 1)$. Khi đó $\sin 2\alpha = t_0 \Leftrightarrow 2\sqrt{1 - \cos^2\alpha}\cdot\cos\alpha = t_0 \Leftrightarrow 4\cos^4\alpha - 4\cos^2\alpha + t_0^2 = 0 \Rightarrow x = \sqrt{\dfrac{2}{1 \pm \sqrt{1 - t_0^2}}}$.

*Kết luận:*
- Nếu $0 < a \le 2\sqrt{2}$ thì PT đã cho vô nghiệm.
- Nếu $a > 2\sqrt{2}$ thì PT đã cho có hai nghiệm là $x = \sqrt{\dfrac{2}{1 \pm \sqrt{1 - t_0^2}}}$ $\left(t_0 = \dfrac{2 + 2\sqrt{1 + a^2}}{a^2}\right)$.
