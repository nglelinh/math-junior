---
layout: thtt_article
title: "Lượng giác hóa các bài toán Đại số và Hình học"
slug: "09-luong-giac-hoa-cac-bai-toan-dai-so-va-hinh-hoc"
section: "Phương pháp giải toán"
author: "Trịnh Đình Hải (GV THPT chuyên Hạ Long, Quảng Ninh)"
issue: 402
month: "12"
year: 2010
magazine_pages: "13–15, 29"
pages: "13–15, 29"
lang: vi
permalink: /thtt/402/09-luong-giac-hoa-cac-bai-toan-dai-so-va-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/photos/header-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Trong chương trình Toán lớp 10, học sinh đã được trang bị đầy đủ các công thức biến đổi lượng giác. Khai thác linh hoạt phương pháp lượng giác hóa vào các bài toán Đại số và Hình học thường đem lại những lời giải ngắn gọn, trong sáng và giàu bất ngờ.

### I. Lượng giác hóa bài toán Đại số

Các dấu hiệu đặt ẩn phụ lượng giác thường gặp:
1. Nếu $|x| \le k$ ($k > 0$) thì tồn tại $\varphi \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ sao cho $x = k\sin\varphi$, hoặc $\varphi \in [0; \pi]$ sao cho $x = k\cos\varphi$.
2. Nếu $a^2 x^2 + b^2 y^2 = c^2$ ($a, b, c > 0$) thì tồn tại $\varphi \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ sao cho $x = \dfrac{c}{a}\sin\varphi$, $y = \dfrac{c}{b}\cos\varphi$.
3. Nếu $t \in \mathbb{R}$ thì luôn tồn tại $\varphi \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$ sao cho $t = \tan\varphi$.

**Thí dụ 1.1.** *Cho $|x| \ge |y|$. Chứng minh rằng $|x + y| + |x - y| = |x + \sqrt{x^2 - y^2}| + |x - \sqrt{x^2 - y^2}|$ (1).*

**Lời giải.** Nếu $x = 0$ thì (1) hiển nhiên đúng. Nếu $x \ne 0$, chia hai vế cho $|x|$ và đặt $\dfrac{y}{x} = \cos\varphi$ ($\varphi \in [0; \pi]$), (1) trở thành $|1 + \cos\varphi| + |1 - \cos\varphi| = |1 + \sin\varphi| + |1 - \sin\varphi|$, luôn đúng vì cả hai vế đều bằng $2$. $\square$

**Thí dụ 1.2.** *Tìm $x \in (0{,}6; 1)$ là nghiệm của phương trình $6x + 8\sqrt{1 - x^2} = 5(\sqrt{1 + x} + \sqrt{1 - x})$.*

**Lời giải.** ĐK $|x| \le 1$. Đặt $x = \cos\varphi$ với $\varphi \in \left[0; \dfrac{\pi}{2}\right]$. PT trở thành

$$6\cos\varphi + 8\sin\varphi = 5\big(\sqrt{1 + \cos\varphi} + \sqrt{1 - \cos\varphi}\big) \Leftrightarrow 10(0{,}6\cos\varphi + 0{,}8\sin\varphi) = 5\sqrt{2}\left(\cos\frac{\varphi}{2} + \sin\frac{\varphi}{2}\right)$$

$$\Leftrightarrow \cos(\varphi_0 - \varphi) = \cos\left(\frac{\pi}{4} - \frac{\varphi}{2}\right) \qquad (\cos\varphi_0 = 0{,}6; \sin\varphi_0 = 0{,}8).$$

Vì $\cos\dfrac{\varphi_0}{2} = \sqrt{0{,}8} > \cos\dfrac{\pi}{4} \Rightarrow \dfrac{\varphi_0}{2} < \dfrac{\pi}{4}$ và $0 < \varphi_0 - \varphi < \dfrac{\pi}{2}$, suy ra $\varphi_0 - \varphi = \dfrac{\pi}{4} - \dfrac{\varphi}{2} \Rightarrow \varphi = 2\varphi_0 - \dfrac{\pi}{2}$. Vậy $x = \cos\varphi = \sin 2\varphi_0 = 0{,}96$. $\square$

**Thí dụ 1.3.** *Tìm giá trị lớn nhất và nhỏ nhất của $P = -\dfrac{x^2 - (x - 4y)^2}{x^2 + 4y^2}$.*

**Lời giải.** Với $y = 0$ thì $P = 0$. Với $y \ne 0$, chia tử và mẫu cho $4y^2$ rồi đặt $\dfrac{x}{2y} = \tan\varphi$ $\left(-\dfrac{\pi}{2} < \varphi < \dfrac{\pi}{2}\right)$:

$$P = -\frac{\tan^2\varphi - (\tan\varphi - 2)^2}{\tan^2\varphi + 1} = 2(\cos 2\varphi - \sin 2\varphi) + 2 = 2\sqrt{2}\cos\left(2\varphi + \frac{\pi}{4}\right) + 2.$$

Do đó $\min P = 2 - 2\sqrt{2}$ khi $\varphi = -\dfrac{\pi}{8}$ $\left(\dfrac{x}{2y} = -\sqrt{\dfrac{2 - \sqrt{2}}{2 + \sqrt{2}}}\right)$ và $\max P = 2 + 2\sqrt{2}$ khi $\varphi = \dfrac{3\pi}{8}$ $\left(\dfrac{x}{2y} = \sqrt{\dfrac{2 + \sqrt{2}}{2 - \sqrt{2}}}\right)$. $\square$

**Thí dụ 1.4.** *Giải hệ phương trình $\begin{cases} \dfrac{3x - y}{x - 3y} = x^2 \\ \dfrac{3y - z}{y - 3z} = y^2 \\ \dfrac{3z - x}{z - 3x} = z^2. \end{cases}$*

**Lời giải.** Rõ ràng $xyz \ne 0$. Viết lại hệ: $y = \dfrac{3x - x^3}{1 - 3x^2}$, $z = \dfrac{3y - y^3}{1 - 3y^2}$, $x = \dfrac{3z - z^3}{1 - 3z^2}$. Đặt $x = \tan\varphi$ với $\varphi \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right) \setminus \{0\}$, ta được $y = \tan 3\varphi$, $z = \tan 9\varphi$, $x = \tan 27\varphi \Rightarrow \tan 27\varphi = \tan\varphi \Leftrightarrow \varphi = \dfrac{k\pi}{26}$ ($k \in \{\pm 1, \pm 2, \dots, \pm 12\}$). Vậy nghiệm là $(x; y; z) = \left(\tan\dfrac{k\pi}{26}; \tan\dfrac{3k\pi}{26}; \tan\dfrac{9k\pi}{26}\right)$. $\square$

**Thí dụ 1.5.** *Cho $a_1, a_2, \dots, a_n \in [-2; 2]$ thỏa mãn $\displaystyle\sum_{i=1}^n a_i = 0$. Chứng minh rằng $\left|a_1^3 + a_2^3 + \dots + a_n^3\right| \le 2n$.*

**Lời giải.** Đặt $a_k = 2\cos b_k$. Từ $\cos 3b_k = 4\cos^3 b_k - 3\cos b_k$ suy ra $2\cos 3b_k = a_k^3 - 3a_k$. Cộng theo $k = 1, \dots, n$ ta có $\displaystyle\sum_{k=1}^n a_k^3 = 2\sum_{k=1}^n \cos 3b_k$. Vì $|\cos 3b_k| \le 1$ nên $\left|\displaystyle\sum_{k=1}^n a_k^3\right| \le 2n$. $\square$

---

### II. Lượng giác hóa bài toán Hình học

**Thí dụ 2.1.** *Trong $\triangle ABC$ có bán kính đường tròn nội tiếp $r$ và các đường tròn bàng tiếp $r_a, r_b, r_c$. Chứng minh rằng nếu $r + r_a + r_b + r_c = a + b + c$ thì $\triangle ABC$ vuông.*

**Lời giải.** Ta có $\dfrac{r}{p} = \tan\dfrac{A}{2}\tan\dfrac{B}{2}\tan\dfrac{C}{2}$, $\dfrac{r_a}{p} = \tan\dfrac{A}{2}$, $\dfrac{r_b}{p} = \tan\dfrac{B}{2}$, $\dfrac{r_c}{p} = \tan\dfrac{C}{2}$. Giả thiết trở thành

$$\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} + \tan\frac{A}{2}\tan\frac{B}{2}\tan\frac{C}{2} = 2 = 1 + \sum_{\text{cyc}}\tan\frac{A}{2}\tan\frac{B}{2}$$

$$\Leftrightarrow \left(1 - \tan\frac{A}{2}\right)\left(1 - \tan\frac{B}{2}\right)\left(1 - \tan\frac{C}{2}\right) = 0,$$

suy ra một trong ba góc $A, B, C$ bằng $90^\circ$. $\square$

**Thí dụ 2.2.** *Cho $\triangle ABC$ có các cạnh $a, b, c$ và diện tích $S$. Chứng minh:*
*1) $ab + bc + ca \ge 4\sqrt{3}S$.*
*2) $2(ab + bc + ca) \ge a^2 + b^2 + c^2 + 4\sqrt{3}S$.*

**Lời giải.**
1) Chia hai vế cho $2S$ và dùng $2S = ab\sin C$, BĐT trở thành $\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C} \ge 2\sqrt{3}$, đúng do $(\sum \sin A)(\sum \frac{1}{\sin A}) \ge 9$ và $\sum \sin A \le \dfrac{3\sqrt{3}}{2}$.
2) Chia hai vế cho $4S$ và dùng $\cot A + \cot B + \cot C = \dfrac{a^2 + b^2 + c^2}{4S}$, BĐT trở thành $\displaystyle\sum_{\text{cyc}}\left(\dfrac{1}{\sin A} - \cot A\right) \ge \sqrt{3} \Leftrightarrow \tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} \ge \sqrt{3}$, đúng vì $\left(\sum \tan\dfrac{A}{2}\right)^2 \ge 3\sum \tan\dfrac{A}{2}\tan\dfrac{B}{2} = 3$. Dấu bằng khi $\triangle ABC$ đều. $\square$

**Thí dụ 2.3.** *Lấy trên cạnh $BC$ của hình chữ nhật $ABCD$ điểm $K$ sao cho $BK = 4KC$, và trên $CD$ điểm $M$ sao cho $CM = 4MD$. Với tỉ số $\dfrac{AB}{BC}$ bằng bao nhiêu thì góc $\widehat{KAM}$ đạt giá trị lớn nhất?*

**Lời giải.** (Hình vẽ) Giả sử $AB : BC = 1 : x$, đặt $\alpha = \widehat{BAK}, \beta = \widehat{MAD}$. Ta cần tìm $x$ để $\alpha + \beta$ nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/09-hinh-vd23.svg' | relative_url }}" alt="Hình chữ nhật ABCD với các điểm K, M">
  <figcaption>Hình vẽ Thí dụ 2.3</figcaption>
</figure>

Ta có $\tan\alpha = \dfrac{4x}{5}$ và $\tan\beta = \dfrac{1}{5x}$, nên

$$\tan(\alpha + \beta) = \frac{\dfrac{4x}{5} + \dfrac{1}{5x}}{1 - \dfrac{4}{25}} \ge \frac{\dfrac{4}{5}}{\dfrac{21}{25}} = \frac{20}{21}.$$

Dấu bằng xảy ra khi $x = \dfrac{1}{2}$, tức $\dfrac{AB}{BC} = 2$. $\square$

### Bài tập

1. Giải phương trình $\dfrac{1}{x} + \dfrac{1}{\sqrt{1 - x^2}} = 2\left(1 + \dfrac{\sqrt{3}}{3}\right)$.
2. Giải các hệ phương trình: a) $\begin{cases} x\sqrt{1 - y^2} = \dfrac{1}{4} \\ y\sqrt{1 - x^2} = \dfrac{1}{4} \end{cases}$; b) $\begin{cases} 1 - y^2 = |x| \\ 1 - x^2 = |y|. \end{cases}$
3. Chứng minh các BĐT: a) $|1 + ab| \le \sqrt{a^2 + 1}\cdot\sqrt{b^2 + 1}$; b) $|a\sqrt{1 - b^2} + b\sqrt{1 - a^2}| \le 1$.
4. Tìm bộ ba $(x; y; z)$ thỏa mãn $3\left(x + \dfrac{1}{x}\right) = 4\left(y + \dfrac{1}{y}\right) = 5\left(z + \dfrac{1}{z}\right)$ và $xy + yz + zx = 1$.
5. Chứng minh với mọi $x, y \in \mathbb{R}$: $x^2 + (x - y)^2 \ge 4(x^2 + y^2)\sin^2\dfrac{\pi}{10}$.
6. Cho $\triangle ABC$ có $\widehat{BAC} = 40^\circ, \widehat{ABC} = 60^\circ$. Trên $AC, AB$ lấy $D, E$ sao cho $\widehat{CBD} = 40^\circ, \widehat{BCE} = 70^\circ$. Gọi $F = BD \cap CE$. Chứng minh $AF \perp BC$.
7. Cho $\triangle ABC$ không đều, $I$ và $O$ là tâm nội tiếp, ngoại tiếp. *(Ghi chú: đề in gốc có sai sót chữ $AF \perp BC$ lặp từ bài 6)*.
8. Cho tứ giác lồi $ABCD$ thỏa mãn $\widehat{DAB} = \widehat{ABC} = \widehat{BCD}$. Gọi $H, O$ là trực tâm và tâm ngoại tiếp $\triangle ABC$. Chứng minh $H, O, D$ thẳng hàng.
9. Cho $\triangle ABC$ có $R = 1$, bán kính nội tiếp $r$; $r_1$ là bán kính nội tiếp tam giác bàn đạp $A'B'C'$. Chứng minh $r_1 \le 1 - \dfrac{(1 + r)^2}{3}$.
