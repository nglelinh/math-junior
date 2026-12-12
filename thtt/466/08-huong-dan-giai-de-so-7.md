---
layout: thtt_article
title: "Hướng dẫn giải Đề số 7"
slug: 08-huong-dan-giai-de-so-7
section: "Thử sức trước kì thi"
author: "Đậu Xuân Nam (GV THPT Trần Phú, Tây Ninh)"
issue: 466
month: "04"
year: 2016
magazine_pages: "13–14, tiếp tr. 15"
pages: [15, 16, 17]
lang: vi
permalink: /thtt/466/08-huong-dan-giai-de-so-7/
---

**Câu 1.** Bạn đọc tự giải.

**Câu 2.** Đáp số: $m = 1$.

**Câu 3.** a) $w = (1 + 2i)(1 - i) = 3 + i \Rightarrow |w| = \sqrt{10}$.

Vì $z$ có phần thực phần ảo đối nhau nên $z = a - ai$ ($a \in \mathbb{R}$); $|z| = \sqrt{a^2 + a^2} = \sqrt{10} \Leftrightarrow a = \sqrt{5}$ hoặc $a = -\sqrt{5}$. Vậy $z = \sqrt{5} - \sqrt{5}i$ hoặc $z = -\sqrt{5} + \sqrt{5}i$.

b) $3^{x^2} \cdot 4^x = 1 \Leftrightarrow \log_3(3^{x^2} \cdot 4^x) = 0 \Leftrightarrow x^2 + x\log_3 4 = 0 \Leftrightarrow x = 0$ hoặc $x = -\log_3 4$.

**Câu 4.** a) Ta có

$$A = 2\sin 3x \cdot \cos x - \sin 4x = \sin 4x + \sin 2x - \sin 4x = \sin 2x = (\sin x + \cos x)^2 - 1 = \frac{-3}{4}.$$

b) Số phần tử của tập $S$ là: $C_8^2 = 28$.

Gọi $M$ là không gian mẫu, số phần tử của không gian mẫu là $n(M) = C_{28}^2 = 378$.

Gọi $A$ là biến cố: *"hai đoạn thẳng được chọn có ít nhất một đoạn thẳng là cạnh của $(H)$"*.

Biến cố đối của $A$ là $\overline{A}$: *"hai đoạn thẳng được chọn không có đoạn thẳng nào là cạnh của $(H)$"*.

Có $28 - 8 = 20$ đoạn thẳng không là cạnh của $(H)$ suy ra $n(\overline{A}) = C_{20}^2$. Vậy xác suất của biến cố $A$ là:

$$p(A) = 1 - p(\overline{A}) = 1 - \frac{C_{20}^2}{C_{28}^2} = \frac{94}{189}.$$

**Câu 5.** Ta có $I = \displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \sin x\,dx + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\cos x}{\sin^2 x}\,dx$.

$$I_1 = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \sin x\,dx = -\cos x\Big|_{\frac{\pi}{4}}^{\frac{\pi}{2}} = \frac{\sqrt{2}}{2}; \qquad I_2 = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\cos x}{\sin^2 x}\,dx,$$

đặt $t = \sin x \Rightarrow dt = \cos x\,dx$, thì

$$I_2 = \int_{\frac{\sqrt{2}}{2}}^1 \frac{dt}{t^2} = \frac{-1}{t}\Big|_{\frac{\sqrt{2}}{2}}^1 = -1 + \sqrt{2}.$$

Vậy $I = \dfrac{-2 + 3\sqrt{2}}{2}$.

**Câu 6.** Đường thẳng $d$ có VTCP: $\vec{u} = (2; 2; -1)$.

Gọi $(P)$ là mặt phẳng đi qua $M$ và vuông góc với $d$, khi đó mp$(P)$ nhận VTCP của $d$ là $\vec{u} = (2; 2; -1)$ làm VTPT. Từ đó PT $(P)$ là: $2x + 2y - z - 6 = 0$.

Vì $A$ thuộc $d$ nên $A(1 + 2t; -1 + 2t; -t)$;

$$OA = \sqrt{(1 + 2t)^2 + (-1 + 2t)^2 + t^2} = \sqrt{11} \Leftrightarrow t = 1 \text{ hoặc } t = -1.$$

Vậy $A(3; 1; -1)$ hoặc $A(-1; -3; 1)$.

**Câu 7.** *) Gọi $H$ là trung điểm $AB$, thì $SH \perp (ABC)$. Từ giả thiết ta có $SH = CH = \dfrac{AB\sqrt{3}}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-08-1-cau7-chop.svg' | relative_url }}" alt="Hình chóp S.ABC trong Câu 7 Đề số 7">
</figure>

Ta có $\triangle SHC$ vuông cân tại $H$

$$\Rightarrow SC = CH\sqrt{2} = \frac{AB\sqrt{6}}{2} = \frac{a\sqrt{6}}{2} \Rightarrow AB = a.$$

Suy ra $SH = \dfrac{a\sqrt{3}}{2}$; $S_{ABC} = \dfrac{a^2\sqrt{3}}{4} \Rightarrow V_{S.ABC} = \dfrac{1}{3}SH \cdot S_{ABC} = \dfrac{a^3}{8}$ (đvtt).

*) Gọi $N$ là trung điểm $BC$ thì $SB \parallel (AMN)$.

$$d(SB, AM) = d(SB, (AMN)) = d(S, (AMN)) = \frac{3V_{S.AMN}}{S_{AMN}}; \qquad \frac{V_{S.AMN}}{V_{S.ACN}} = \frac{SM}{SC} = \frac{1}{2}$$

$$\Rightarrow V_{S.AMN} = \frac{1}{2}V_{S.ACN} = \frac{1}{2} \cdot \frac{1}{3}SH \cdot S_{ACN} = \frac{a^3}{32}.$$

Có $MN = \dfrac{SB}{2} = \dfrac{a}{2}$; $AN = \dfrac{a\sqrt{3}}{2}$; $AM = \sqrt{AC^2 - MC^2} = \sqrt{a^2 - \dfrac{6a^2}{16}} = \dfrac{a\sqrt{10}}{4}$.

Từ định lý côsin có

$$\cos\widehat{ANM} = \frac{\sqrt{3}}{4} \Rightarrow \sin\widehat{ANM} = \frac{\sqrt{13}}{4}; \qquad S_{AMN} = \frac{1}{2}NM \cdot NA \cdot \sin\widehat{ANM} = \frac{a^2\sqrt{39}}{32}.$$

Vậy $d(SB, AM) = \dfrac{3V_{S.AMN}}{S_{AMN}} = \dfrac{a\sqrt{39}}{13}$.

**Câu 8.** Ta có $B(3; 1)$. Từ $M$ là trung điểm $HD$ suy ra $2\overrightarrow{AM} = \overrightarrow{AH} + \overrightarrow{AD}$;

$$2\overrightarrow{BD} \cdot \overrightarrow{AM} = (\overrightarrow{BH} + \overrightarrow{HD})(\overrightarrow{AH} + \overrightarrow{AD}) = \overrightarrow{HD} \cdot \overrightarrow{AH} + \overrightarrow{BH} \cdot \overrightarrow{AD}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-08-2-cau8-tam-giac.svg' | relative_url }}" alt="Tam giác ABC trong Câu 8 Đề số 7">
</figure>

Mà $\overrightarrow{HD} \cdot \overrightarrow{AH} + \overrightarrow{BH} \cdot \overrightarrow{AD} = -\overrightarrow{HD} \cdot \overrightarrow{HA} + \overrightarrow{CH} \cdot \overrightarrow{DA}$

$$= -HD \cdot HA\cos\widehat{AHD} + HC \cdot AD\cos\widehat{HCD} = -HD^2 + AD \cdot CD = 0$$

$$\Rightarrow \overrightarrow{BD} \cdot \overrightarrow{AM} = 0 \Leftrightarrow BD \perp AM.$$

$AM$: $x - y + 2 = 0$, $A = AM \cap AB$ nên $A(2; 4)$; $D(a; 4 - a)$, $M$ là trung điểm $HD$ nên $H\left(\dfrac{3}{2} - a; \dfrac{3}{2} + a\right)$, $\overrightarrow{BH} = \left(-\dfrac{3}{2} - a; \dfrac{1}{2} + a\right)$; $\overrightarrow{AH} = \left(-\dfrac{1}{2} - a; -\dfrac{5}{2} + a\right)$, ta có

$$\overrightarrow{BH} \cdot \overrightarrow{AH} = \left(-\frac{3}{2} - a\right)\left(-\frac{1}{2} - a\right) + \left(\frac{1}{2} + a\right)\left(-\frac{5}{2} + a\right) = 0 \Leftrightarrow a = \frac{1}{2} \text{ hoặc } a = -\frac{1}{2}.$$

Với $a = \dfrac{1}{2}$ thì $H(1; 2)$, $D\left(\dfrac{1}{2}; \dfrac{7}{2}\right)$, $C(-1; 3)$.

Với $a = -\dfrac{1}{2}$ thì $H(2; 1)$, $D\left(-\dfrac{1}{2}; \dfrac{9}{2}\right)$, $C(1; 1)$ loại, vì $A, C, D$ không thẳng hàng. Vậy $C(-1; 3)$.

**Câu 9.** ĐK: $x \ge 3$. PT đã cho tương đương với

$$(x - 4)(x^2 - 3x - 3) = (x - 3)(x - 2 + 5\sqrt{x - 3})\frac{x - 4}{\sqrt{x - 3} + 1}$$

$$\Leftrightarrow \left[\begin{array}{l} x = 4 \\ x^2 - 3x - 3 = \dfrac{(x - 3)(x - 2 + 5\sqrt{x - 3})}{\sqrt{x - 3} + 1} \qquad (1) \end{array}\right.$$

Ta có $x = 3$ không là nghiệm của PT $(1)$, do đó $x > 3 \Rightarrow x - 4 > -1$ và

$$(1) \Leftrightarrow \frac{(x - 4)^2 + 5(x - 4) + 1}{(x - 4) + 1} = \frac{(\sqrt{x - 3})^2 + 5\sqrt{x - 3} + 1}{\sqrt{x - 3} + 1} \qquad (2).$$

Xét hàm số $f(t) = \dfrac{t^2 + 5t + 1}{t + 1}$ trên $(-1; +\infty)$.

Ta có $f'(t) = \dfrac{t^2 + 2t + 4}{(t + 1)^2} > 0, \forall t \in (-1; +\infty)$ nên hàm số $f(t)$ đồng biến trên $(-1; +\infty)$.

Mà $(2)$ có dạng $f(x - 4) = f(\sqrt{x - 3}) \Leftrightarrow \sqrt{x - 3} = x - 4 \Leftrightarrow \begin{cases} x \ge 4 \\ x^2 - 9x + 19 = 0 \end{cases} \Leftrightarrow x = \dfrac{9 + \sqrt{5}}{2}$.

Vậy PT đã cho có hai nghiệm: $x = 4$; $x = \dfrac{9 + \sqrt{5}}{2}$.

**Câu 10.** Đặt $x = \sqrt{a}$, $y = \sqrt{b}$, $z = \sqrt{c}$ thì $x > 0, y > 0, z > 0$; $x^2 + y^2 + z^2 \le 2$, và

$$P = \frac{x^3}{x^2 + xy + y^2} + \frac{y^3}{y^2 + yz + z^2} + \frac{z^3}{z^2 + zx + x^2} + \frac{1}{27xyz}.$$

Ta chứng minh $\dfrac{x^3}{x^2 + xy + y^2} \ge \dfrac{2x - y}{3}$ $(*)$ đúng với mọi số dương $x, y$.

Thật vậy ta có

$$\frac{x^3}{x^2 + xy + y^2} \ge \frac{2x - y}{3} \Leftrightarrow 3x^3 \ge (2x - y)(x^2 + xy + y^2) \Leftrightarrow (x + y)(x - y)^2 \ge 0$$

đúng với mọi $x, y > 0$, đẳng thức xảy ra khi $x = y$. Tương tự

$$\frac{y^3}{y^2 + yz + z^2} \ge \frac{2y - z}{3}; \qquad \frac{z^3}{z^2 + zx + x^2} \ge \frac{2z - x}{3}.$$

Mặt khác $\dfrac{1}{27xyz} \ge \dfrac{1}{(x + y + z)^3}$, nên $P \ge \dfrac{x + y + z}{3} + \dfrac{1}{(x + y + z)^3}$. Ta có

$$(x + y + z)^2 \le 3(x^2 + y^2 + z^2) \le 6 \Rightarrow x + y + z \le \sqrt{6}.$$

Đặt $t = x + y + z \Rightarrow t \in (0; \sqrt{6}]$, khi đó $P \ge f(t) = \dfrac{t}{3} + \dfrac{1}{t^3}$, $t \in (0; \sqrt{6}]$;

$$f'(t) = \frac{1}{3} - \frac{3}{t^4},\ f'(t) = 0 \Leftrightarrow t = \sqrt{3} \text{ (do } t \in (0; \sqrt{6}]\text{)}.$$

Lập bảng biến thiên ta được $P \ge f(t) \ge f(\sqrt{3}) = \dfrac{\sqrt{3}}{3} + \dfrac{1}{3\sqrt{3}} = \dfrac{4\sqrt{3}}{9}$, $\forall t \in (0; \sqrt{6}]$.

Khi $a = b = c = \dfrac{1}{3}$ thì $P = \dfrac{4\sqrt{3}}{9}$, vậy $\min P = \dfrac{4\sqrt{3}}{9}$.
