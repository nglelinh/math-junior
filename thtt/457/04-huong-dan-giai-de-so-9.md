---
layout: thtt_article
title: "Hướng dẫn giải Đề số 9"
slug: "04-huong-dan-giai-de-so-9"
section: "Thử sức trước kì thi"
author: "Phạm Trọng Thư"
issue: 457
month: "07"
year: 2015
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/457/04-huong-dan-giai-de-so-9/
---

**Câu 1.** a) Bạn đọc tự giải.

b) Ta có $y' = 3mx^2 - 6mx$, $y' = 0 \Leftrightarrow \left[\begin{aligned} x &= 0 \\ x &= 2 \end{aligned}\right.$ ($\forall m \ne 0$).

Do $y'$ đổi dấu khi qua $x = 0$ và $x = 2$ nên đồ thị hàm số có 2 điểm cực trị.

- Với $x = 0$ thì $y = 3(m - 1)$; với $x = 2$ thì $y = -m - 3$.

Do vai trò của $A$ và $B$ như nhau, không mất tổng quát giả sử $A(0; 3m - 3)$, $B(2; -m - 3)$.

Ta có $2AB^2 - (OA^2 + OB^2) = 98$

$$\Leftrightarrow 9(m - 1)^2 + 4 + (m + 3)^2 - 2(4 + 16m^2) = -98$$

$$\Leftrightarrow 11m^2 + 6m - 56 = 0 \Leftrightarrow m = 2 \text{ hoặc } m = -\frac{28}{11}.$$

**Câu 2.** a) $T = 4030$.

b) Đặt $z = a + bi$ ($x, y \in \mathbb{R}$, ở đây $a, b \in \mathbb{R}$) $\Rightarrow \bar{z} = a - bi$. Ta có

$$|iz - 3| = |z - 2 - i| \Leftrightarrow |-b - 3 + ai| = |a - 2 + (b - 1)i| \Rightarrow a = -2b - 1 \Rightarrow z = (-2b - 1) + bi.$$

Ta có $|z| = \sqrt{5\left(b + \dfrac{2}{5}\right)^2 + \dfrac{1}{5}} \ge \dfrac{\sqrt{5}}{5}$.

Đẳng thức xảy ra khi $b = -\dfrac{2}{5}$.

Từ đó số phức cần tìm là $z = -\dfrac{1}{5} - \dfrac{2}{5}i$.

**Câu 3.** PT đã cho $\Leftrightarrow \sin 2x - \sqrt{3}\cos 2x = 2\cos x \Leftrightarrow \sin\left(2x - \dfrac{\pi}{3}\right) = \sin\left(\dfrac{\pi}{2} - x\right)$.

Từ đó suy ra nghiệm của PT đã cho là

$$x = \frac{5\pi}{18} + \frac{k2\pi}{3}, \quad x = \frac{5\pi}{6} + k2\pi \quad (k \in \mathbb{Z}).$$

**Câu 4.** PT thứ hai của hệ tương đương với $(2x - 1)^3 = (x - y)^3 \Rightarrow y = 1 - x$.

Thay $y = 1 - x$ vào PT thứ nhất của hệ được

$$25x + 9\sqrt{9x^2 - 4} = \frac{2}{x} + \frac{18x}{x^2 + 1} \tag{1}$$

Giải (1). ĐK: $|x| \ge \dfrac{2}{3}$.

- Với $x \ge \dfrac{2}{3}$, PT (1) tương đương với

$$25 + \frac{9\sqrt{9x^2 - 4}}{x} = \frac{2}{x^2} + \frac{18}{x^2 + 1} \tag{2}$$

Ta có $\begin{cases} \text{VT}(2) > 25 \;\left(\text{do } x \ge \dfrac{2}{3}\right) \\ \text{VP}(2) \le \dfrac{9}{2} + \dfrac{162}{13} < 25 \end{cases}$ nên PT (2) vô nghiệm, suy ra PT (1) vô nghiệm.

- Với $x \le -\dfrac{2}{3}$, PT (1) tương đương với

$$25 - 9\sqrt{9 - \frac{4}{x^2}} = \frac{2}{x^2} + \frac{18}{x^2 + 1} \tag{3}$$

Đặt $\dfrac{1}{x^2} = t$ $\left(0 < t \le \dfrac{9}{4}\right)$, PT (3) trở thành

$$9(1 - \sqrt{9 - 4t}) = 2t + \frac{18t}{1 + t} - 16$$

$$\Leftrightarrow \frac{36(t - 2)}{1 + \sqrt{9 - 4t}} = \frac{2(t - 2)(t + 4)}{1 + t} \Leftrightarrow (t - 2)\left(\frac{18}{1 + \sqrt{9 - 4t}} - \frac{t + 4}{1 + t}\right) = 0 \tag{4}$$

Với $0 < t \le \dfrac{9}{4}$ có $\dfrac{18}{1 + \sqrt{9 - 4t}} > \dfrac{18}{4}$ và $\dfrac{t + 4}{1 + t} = 1 + \dfrac{3}{1 + t} < 4 < \dfrac{18}{4}$ nên $\dfrac{18}{1 + \sqrt{9 - 4t}} - \dfrac{t + 4}{1 + t} > 0$.

Do đó (4) $\Leftrightarrow t = 2$. Suy ra $x = -\dfrac{\sqrt{2}}{2} < 0$. Từ đó HPT đã cho có nghiệm $(x; y)$ là $\left(-\dfrac{\sqrt{2}}{2}; \dfrac{2 + \sqrt{2}}{2}\right)$.

**Câu 5.** Ta có $I = \displaystyle\int_{-\frac{1}{2}}^{0} (x - 2)e^x\,\mathrm{d}x + \int_{-\frac{1}{2}}^{0} \frac{\mathrm{d}x}{(x + 1)\sqrt{3 + 2x - x^2}}$.

- Tính $I_1 = \displaystyle\int_{-\frac{1}{2}}^{0} (x - 2)e^x\,\mathrm{d}x$. Đặt $\begin{cases} u = x - 2 \\ \mathrm{d}v = e^x\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \mathrm{d}x \\ v = e^x. \end{cases}$

$$\Rightarrow I_1 = (x - 2)e^x\Big|_{-\frac{1}{2}}^{0} - \int_{-\frac{1}{2}}^{0} e^x\,\mathrm{d}x = \left(-2 + \frac{5}{2\sqrt{e}}\right) - e^x\Big|_{-\frac{1}{2}}^{0} = -3 + \frac{7}{2\sqrt{e}}.$$

- Tính $I_2 = \displaystyle\int_{-\frac{1}{2}}^{0} \frac{\mathrm{d}x}{(x + 1)\sqrt{3 + 2x - x^2}} = \int_{-\frac{1}{2}}^{0} \frac{\mathrm{d}x}{(x + 1)^2\sqrt{\dfrac{3 - x}{x + 1}}}$.

Đặt $t = \sqrt{\dfrac{3 - x}{x + 1}}$, từ đó $I_2 = -\dfrac{1}{2}\displaystyle\int_{\sqrt{7}}^{\sqrt{3}} \mathrm{d}t = \frac{1}{2}(\sqrt{7} - \sqrt{3})$.

Vậy $I = -3 + \dfrac{1}{2}\left(\dfrac{7}{\sqrt{e}} + \sqrt{7} - \sqrt{3}\right)$.

**Câu 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-04-c6.svg' | relative_url }}" alt="Hình vẽ Câu 6 — Hướng dẫn giải Đề số 9">
  <figcaption>Hình vẽ Câu 6</figcaption>
</figure>

- Kẻ $SH \perp AC$ ($H \in AC$). Do $(SAC) \perp (ABC)$ nên $SH \perp (ABC)$.

Ta có $SH = SA \cdot \sin\widehat{SAC} = 2a\sqrt{3} \cdot \dfrac{1}{2} = a\sqrt{3}$.

Vậy $V_{S.ABC} = \dfrac{1}{3}S_{ABC} \cdot SH = \dfrac{1}{6}AB \cdot AC \cdot SH = \dfrac{1}{6} \cdot 3a \cdot 4a \cdot a\sqrt{3} = 2a^3\sqrt{3}$.

- Kẻ $HD \perp BC$ ($D \in BC$), $HK \perp SD$ ($K \in SD$). Khi đó $HK = d(H; (SBC))$. Vì $AH = SA \cdot \cos\widehat{SAC} = 2a\sqrt{3} \cdot \dfrac{\sqrt{3}}{2} = 3a$, nên $AC = 4HC \Rightarrow d(A; (SBC)) = 4d(H; (SBC)) = 4HK$.

Ta có $\dfrac{HD}{HC} = \dfrac{AB}{BC} \Rightarrow HD = \dfrac{3a}{5}$.

Từ đó

$$d(A; (SBC)) = 4HK = \frac{4SH \cdot HD}{\sqrt{SH^2 + HD^2}} = \frac{4a\sqrt{3} \cdot \dfrac{3a}{5}}{\sqrt{3a^2 + \dfrac{9a^2}{25}}} = \frac{6a\sqrt{7}}{7}.$$

**Câu 7.** Đường tròn $(C)$ có tâm $I(2; 2)$ và bán kính $R = \sqrt{5}$, $A \in (\Delta) \Rightarrow A(a; -a - 1)$.

Đặt $IA = x$ ($x > 0$), $\widehat{BAC} = 2\alpha$ thì $\sin\alpha = \dfrac{IB}{IA} = \dfrac{\sqrt{5}}{x}$, $\cos\alpha = \dfrac{AB}{IA} = \dfrac{\sqrt{x^2 - 5}}{x}$ (với $x > \sqrt{5}$).

Ta có $S_{ABC} = 8 \Leftrightarrow \dfrac{1}{2}AB \cdot AC \cdot \sin 2\alpha = 8 \Leftrightarrow AB \cdot AC \sin\alpha \cdot \cos\alpha = 8$. Suy ra

$$\frac{(x^2 - 5)\sqrt{5(x^2 - 5)}}{x^2} = 8 \Rightarrow 5(x^2 - 5)^3 = 64x^4$$

$$\Leftrightarrow 5x^6 - 139x^4 + 375x^2 - 625 = 0 \Leftrightarrow (x^2 - 25)(5x^4 - 14x^2 + 25) = 0 \Rightarrow x = \pm 5.$$

Đối chiếu với ĐK $x > \sqrt{5}$ ta chọn $x = 5$.

Từ đó $IA = 5 \Leftrightarrow (a - 2)^2 + (-a - 3)^2 = 25 \Leftrightarrow a^2 + a - 6 = 0 \Leftrightarrow a = 2 \text{ hoặc } a = -3$.

Với $a = 2$ thì $A(2; -3)$; với $a = -3$ thì $A(-3; 2)$.

**Câu 8.** - Mặt cầu $(S)$ có tâm $I(1; -3; -2)$ và bán kính $R = 6$. Vì $d(I, (\alpha)) = 4 < R$ suy ra đpcm.

- Gọi $H$ và $r$ lần lượt là tâm và bán kính của đường tròn giao tuyến, ta thấy $H$ là hình chiếu vuông góc của $I$ trên $(\alpha)$. Ta có

$$IH = d(I, (\alpha)) = 4, \quad r = \sqrt{R^2 - IH^2} = 2\sqrt{5}.$$

Tọa độ điểm $H$ là nghiệm của HPT

$$\begin{cases} x = 1 + 2t;\; y = -3 - 2t;\; z = -2 - t \\ 2x - 2y - z + 2 = 0 \end{cases} \Rightarrow t = -\frac{4}{3} \Rightarrow H\left(-\frac{5}{3}; -\frac{1}{3}; -\frac{2}{3}\right).$$

**Câu 9.** Số hạng không chứa $x$ là $C_{12}^4(-1)^4 2^4 = 7920$.

**Câu 10.** - Đặt $M = \sqrt{4x^2 + \dfrac{1}{x^2}} + \sqrt{4y^2 + \dfrac{1}{y^2}}$. Ta có

$$\begin{aligned}
M &\ge \frac{1}{\sqrt{5}}\left(2x + \frac{2}{x}\right) + \frac{1}{\sqrt{5}}\left(2y + \frac{2}{y}\right) = \frac{2}{\sqrt{5}}\left(x + y + \frac{1}{x} + \frac{1}{y}\right) \quad (\text{Theo BĐT Bunyakovsky}) \\
&\ge \frac{4}{\sqrt{5}}\left(\sqrt{xy} + \frac{1}{\sqrt{xy}}\right) = \frac{4}{\sqrt{5}}\left(4\sqrt{xy} + \frac{1}{\sqrt{xy}} - 3\sqrt{xy}\right) \\
&\ge \frac{4}{\sqrt{5}}\left(2\sqrt{4\sqrt{xy} \cdot \frac{1}{\sqrt{xy}}} - \frac{3}{2}\right) = 2\sqrt{5} \quad (\text{do giả thiết}).
\end{aligned}$$

Suy ra $M \ge 2\sqrt{5}$ (1).

- Đặt $N = \dfrac{x}{x^2 + 1} + \dfrac{y}{y^2 + 1}$. Ta có

$$N = \frac{x}{\left(x^2 + \dfrac{1}{4}\right) + \dfrac{3}{4}} + \frac{y}{\left(y^2 + \dfrac{1}{4}\right) + \dfrac{3}{4}} \le \frac{x}{x + \dfrac{3}{4}} + \frac{y}{y + \dfrac{3}{4}} = \frac{4x}{4x + 3} + \frac{4y}{4y + 3}.$$

Hơn nữa:

$$\frac{4x}{4x + 3} + \frac{4y}{4y + 3} = 2 - 3\left(\frac{1}{4x + 3} + \frac{1}{4y + 3}\right) \le 2 - 3 \cdot \frac{4}{4x + 4y + 6} \le 2 - 3 \cdot \frac{4}{10} = \frac{4}{5}.$$

Do đó $-N \ge -\dfrac{4}{5}$ (2). Từ (1) và (2) suy ra $P \ge 2\sqrt{5} - \dfrac{4}{5}$.

Khi $x = y = \dfrac{1}{2}$ thì $P = 2\sqrt{5} - \dfrac{4}{5}$. Vậy $\min P = 2\sqrt{5} - \dfrac{4}{5}$.

*PHẠM TRỌNG THƯ (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)*
