---
layout: thtt_article
title: "Hướng dẫn giải Đề số 4"
slug: "06-huong-dan-giai-de-so-4"
section: "Thử sức trước kì thi"
author: "Lê Xuân Đại (GV THPT chuyên Vĩnh Phúc)"
issue: 452
month: "02"
year: 2015
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/452/06-huong-dan-giai-de-so-4/
---

**Câu 1.** a) Bạn đọc tự giải.

b) Ta có $y' = mx^2 + 2(m - 2)x + m - 1$; $y' = 0 \Leftrightarrow mx^2 + 2(m - 2)x + m - 1 = 0$ $(*)$. Để $x_{\text{CĐ}} < x_{\text{CT}}$ thì $m > 0$. Hàm số có hai điểm cực trị $\Leftrightarrow$ PT $(*)$ có hai nghiệm phân biệt $\Leftrightarrow \Delta' = (m - 2)^2 - m(m - 1) > 0 \Leftrightarrow 4 - 3m > 0 \Leftrightarrow m < \dfrac{4}{3}$. Khi đó

$$x_1 = x_{\text{CĐ}} = \frac{2 - m - \sqrt{4 - 3m}}{m}; \qquad x_2 = x_{\text{CT}} = \frac{2 - m + \sqrt{4 - 3m}}{m}.$$

Ta có $x_1 < x_2 < 1 \Leftrightarrow \dfrac{2 - m + \sqrt{4 - 3m}}{m} < 1 \Leftrightarrow \sqrt{4 - 3m} < 2m - 2 \Leftrightarrow \begin{cases} 2m - 2 > 0 \\ 4 - 3m < (2m - 2)^2 \end{cases} \Leftrightarrow \begin{cases} m > 1 \\ 4m^2 - 5m > 0 \end{cases} \Leftrightarrow m > \dfrac{5}{4}$.

Đáp số: $\dfrac{5}{4} < m < \dfrac{4}{3}$.

**Câu 2.** $\text{PT} \Leftrightarrow 2\left(1 - \dfrac{3}{4}\sin^2 2x\right) - \dfrac{1}{2}\sin 2x = 0 \Leftrightarrow 3\sin^2 2x + \sin 2x - 4 = 0$. Đáp số: $x = \dfrac{\pi}{4} + k\pi \; (k \in \mathbb{Z})$.

**Câu 3.** Hàm số $f(x)$ liên tục trên đoạn $[0; 4]$ và có $f'(x) = \dfrac{2 - m\sqrt{x}}{2(1 + x)\sqrt{x}\cdot \sqrt{x + 1}}$. $f'(x) = 0 \Leftrightarrow \sqrt{x} = \dfrac{2}{m} \Leftrightarrow x = \dfrac{4}{m^2} \in (0; 4)$ (do $m > 1$). Từ bảng biến thiên suy ra $\max_{[0; 4]} f(x) = f\left(\dfrac{4}{m^2}\right) = \sqrt{m^2 + 4}$. Theo giả thiết $\sqrt{m^2 + 4} < 3 \Rightarrow m < \sqrt{5}$. Vậy $1 < m < \sqrt{5}$.

**Câu 4.** a) Ta có $\left(x^2 - \dfrac{2}{x}\right)^8 = \sum_{k=0}^8 C_8^k (x^2)^{8-k}\left(-\dfrac{2}{x}\right)^k = \sum_{k=0}^8 C_8^k (-2)^k x^{16-3k}$. Hệ số của $x^4$ ứng với $16 - 3k = 4 \Leftrightarrow k = 4$. Do đó hệ số cần tìm là $C_8^4 (-2)^4 = 1120$.

b) TH1: $1 \le a < b < c < d$: có $C_9^4$ số. TH2: $1 \le a < b < c = d$: có $C_9^3$ số. Vậy có tất cả $C_9^4 + C_9^3 = 210$ số thỏa mãn.

**Câu 5.** PT mặt phẳng $(ABC): x + y + z - 6 = 0$. Gọi $I(x; y; z)$ là tâm đường tròn ngoại tiếp $\triangle ABC$, ta có $\begin{cases} I \in (ABC) \\ IA = IB \\ IA = IC \end{cases} \Leftrightarrow \begin{cases} x + y + z - 6 = 0 \\ y = z \\ x = z \end{cases} \Leftrightarrow x = y = z = 2$. Vậy $I(2; 2; 2)$.

**Câu 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-06-cau-6.svg' | relative_url }}" alt="Hình vẽ Câu 6 — Đề số 4">
  <figcaption>Hình vẽ Câu 6</figcaption>
</figure>

Theo định lí côsin trong tam giác $ABC$ thì $AB = AC = a$. Ta có $CI^2 = AI^2 + AC^2 - 2AI \cdot AC \cdot \cos 120^\circ = \dfrac{7a^2}{4} \Rightarrow CI = \dfrac{a\sqrt{7}}{2}$. Do đó $AH^2 = \dfrac{2(AI^2 + AC^2) - CI^2}{4} = \dfrac{3a^2}{16} \Rightarrow AH = \dfrac{a\sqrt{3}}{4}$, suy ra $SH = AH \cdot \tan 60^\circ = \dfrac{3a}{4}$. Ta có $S_{ABC} = \dfrac{1}{2}AB \cdot AC \cdot \sin 120^\circ = \dfrac{a^2\sqrt{3}}{4}$. Suy ra $V_{S.ABC} = \dfrac{1}{3}SH \cdot S_{ABC} = \dfrac{a^3\sqrt{3}}{16}$.

Giả sử $AH$ cắt $BC$ tại $K$. Gọi $A', H', I'$ lần lượt là hình chiếu của $A, H, I$ trên $BC$. Ta có $\dfrac{d(A; (SBC))}{d(H; (SBC))} = \dfrac{AK}{HK} = \dfrac{AA'}{HH'} = 4 \Rightarrow d(A; (SBC)) = 4d(H; (SBC))$. Gọi $E$ là hình chiếu của $H$ trên $SH'$ thì $HE \perp (SBC) \Rightarrow d(H; (SBC)) = HE$. $HH' = \dfrac{1}{4}AA' = \dfrac{a}{8}$ và từ $\dfrac{1}{HE^2} = \dfrac{1}{HS^2} + \dfrac{1}{HH'^2}$, suy ra $HE = \dfrac{3a}{4\sqrt{37}}$. Vậy $d(A; (SBC)) = 4HE = \dfrac{3a\sqrt{37}}{37}$.

**Câu 7.** $(C)$ có tâm $I(1; 2)$, bán kính $R = 3$. Ta có $IM = \sqrt{2} < R$ nên $M$ nằm trong đường tròn $(C)$. Gọi $H$ là hình chiếu của $I$ trên $AB$ và đặt $IH = t$, $0 < t \le \sqrt{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-06-cau-7.svg' | relative_url }}" alt="Hình vẽ Câu 7 — Đề số 4">
  <figcaption>Hình vẽ Câu 7</figcaption>
</figure>

Ta có $S_{IAB} = \dfrac{1}{2}IH \cdot AB = t\sqrt{9 - t^2}$. Xét hàm số $f(t) = t\sqrt{9 - t^2}; \; 0 < t \le \sqrt{2}$, có $f'(t) = \dfrac{9 - 2t^2}{\sqrt{9 - t^2}} > 0, \forall t \in (0; \sqrt{2}]$, suy ra $f(t) \le f(\sqrt{2})$. Vậy $S_{IAB}$ lớn nhất khi $d(I; \Delta) = t = \sqrt{2}$, lúc đó $H \equiv M$. Khi đó $\Delta$ nhận $\overrightarrow{IM}$ là VTPT, suy ra $\Delta: x + y - 5 = 0$.

**Câu 8.** Nếu $x, y$ cùng dương thì $\dfrac{x^2 + 1}{y} + \dfrac{y^2 + 1}{x} \ge \dfrac{2x}{y} + \dfrac{2y}{x} \ge 4 > \dfrac{10}{3}$. Từ PT (2) thì $x, y$ không thể cùng âm. Do đó $x, y$ trái dấu. PT (1) $\Leftrightarrow (x + y + 1)(2x^2 + y^2 - 4xy) = 0$. Vì $x, y$ trái dấu nên $2x^2 + y^2 - 4xy > 0$, suy ra $x + y + 1 = 0$. Khi đó (2) $\Leftrightarrow \dfrac{x^3 + y^3 - 1}{xy} = \dfrac{10}{3} \Leftrightarrow 3(x^3 + y^3) - 3 = 10xy \Leftrightarrow xy = -6$. Hệ có hai nghiệm $(x; y)$ là $(2; -3); (-3; 2)$.

**Câu 9.** Không mất tính tổng quát, giả sử $0 \le a < b < c$. Đặt $x = b - a; y = c - b$ thì $x > 0, y > 0$. Ta có:

$$P = \left[a^2 + (a + x)^2 + (a + x + y)^2\right]\left[\frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{(x + y)^2}\right]$$

$$\ge \left[x^2 + (x + y)^2\right]\left[\frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{(x + y)^2}\right] = (2x^2 + 2xy + y^2)\frac{(x^2 + xy + y^2)^2}{x^2 y^2 (x + y)^2}. \tag{1}$$

Đẳng thức trong (1) xảy ra $\Leftrightarrow a = 0$. Đặt $t = \left(\dfrac{x}{y}\right)^2 + \dfrac{x}{y}, t > 0$, ta thấy $P \ge \dfrac{(2t + 1)(t + 1)^2}{t^2}$. Xét hàm số $f(t) = \dfrac{(2t + 1)(t + 1)^2}{t^2}, t \in (0; +\infty)$, ta có $f'(t) = 0 \Leftrightarrow t = \dfrac{1 + \sqrt{5}}{2}$. Lập bảng biến thiên ta được $f(t) \ge f\left(\dfrac{1 + \sqrt{5}}{2}\right) = \dfrac{11 + 5\sqrt{5}}{2}$. Đẳng thức xảy ra khi $a = 0$ và $\dfrac{x}{y} = \dfrac{-1 + \sqrt{3 + 2\sqrt{5}}}{2}$. Vậy $\min P = \dfrac{11 + 5\sqrt{5}}{2}$.
