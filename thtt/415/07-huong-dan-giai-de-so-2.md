---
layout: thtt_article
title: "Hướng dẫn giải Đề số 2"
slug: "07-huong-dan-giai-de-so-2"
section: "Thử sức trước kì thi"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 415
month: "01"
year: 2012
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/415/07-huong-dan-giai-de-so-2/
---

**Câu I.**

1) Bạn đọc tự giải.

2) Điểm $M \in (C)$ nên $M(t; t^3 - 6t^2 + 9t - 2)$ với $t \ne 1$; $t \ne 3$. Hàm số có đồ thị $(C)$ nhận điểm cực tiểu $A(3; -2)$, điểm cực đại $B(1; 2)$.

Phương trình $AB: 2x + y - 4 = 0$.

Ta có:

$$S_{ABM} = \frac{1}{2} AB \cdot d(M, AB) = 6 \Leftrightarrow 6 = \frac{1}{2}\sqrt{2^2 + (-4)^2} \cdot \frac{|2t + t^3 - 6t^2 + 9t - 2 - 4|}{\sqrt{2^2 + 1^2}}$$

$$\Leftrightarrow |t^3 - 6t^2 + 11t - 6| = 6 \Leftrightarrow t = 0 \text{ hoặc } t = 4.$$

---

**Câu II.**

1) ĐK $x \ne -\dfrac{\pi}{4} + k\pi$, với $k \in \mathbb{Z}$ $(*)$.

Khi đó:

$$\frac{2\sin^2 x + 3\sqrt{2}\sin x - \sin 2x + 1}{(\sin x + \cos x)^2} = -1 \Leftrightarrow \frac{2\sin^2 x + 3\sqrt{2}\sin x - \sin 2x + 1}{1 + \sin 2x} = -1$$

$$\Leftrightarrow 2\sin^2 x + 3\sqrt{2}\sin x - \sin 2x + 1 = -1 - \sin 2x \Leftrightarrow 2\sin^2 x + 3\sqrt{2}\sin x + 2 = 0.$$

*Đáp số.* $x = \dfrac{5\pi}{3} + k2\pi$ với $k \in \mathbb{Z}$.

2) ĐK $x \ge 0$; $y \ge 0$ $(*)$. Hệ đã cho tương đương với:

$$\begin{cases} x + y + 2\sqrt{xy} = 4 & (1) \\ x + y + 6 + 2\sqrt{xy + 3(x + y) + 9} = 16 & (2) \end{cases}$$

Đặt $t = \sqrt{xy} \ge 0$. Từ (1) có $x + y = 4 - 2t$. Thay các kết quả đó vào (2) ta được:

$$\sqrt{t^2 - 6t + 21} = t + 3 \Leftrightarrow t = 1.$$

*Đáp số.* Hệ có nghiệm duy nhất $(x; y) = (1; 1)$.

---

**Câu III.**

1) Ta có:

$$I = \int_1^2 \frac{\left(1 - \dfrac{1}{x^2}\right)\mathrm{d}x}{\left(x + \dfrac{1}{x} - 1\right)\left(x + \dfrac{1}{x} + 3\right)}.$$

Đặt $t = x + \dfrac{1}{x} \Rightarrow \mathrm{d}t = \left(1 - \dfrac{1}{x^2}\right)\mathrm{d}x$. Khi đó:

$$I = \int_2^{\frac{5}{2}} \frac{\mathrm{d}t}{(t - 1)(t + 3)} = \frac{1}{4} \int_2^{\frac{5}{2}} \left(\frac{1}{t - 1} - \frac{1}{t + 3}\right)\mathrm{d}t = \frac{1}{4}\ln\frac{15}{11}.$$

2) ĐK $\begin{cases} 6 + x - x^2 \ge 0 \\ x > 0 \end{cases} \Leftrightarrow 0 < x \le 3$ $(*)$.

Khi đó BPT đã cho tương đương với:

$$(\sqrt{6 + x - x^2} + 1 - x)(x\log_2 x - 5) > 0. \qquad (1)$$

- Với $0 < x \le 1$ ta thấy $x\log_2 x - 5 < 0$; $\sqrt{6 + x - x^2} + 1 - x > 0$ nên BPT (1) vô nghiệm.
- Với $1 < x \le 3$ thì $x\log_2 x - 5 \le 3\log_2 3 - 5 < 0$ nên $(1) \Leftrightarrow \sqrt{6 + x - x^2} + 1 - x < 0 \Leftrightarrow \sqrt{6 + x - x^2} < x - 1 \Leftrightarrow (x + 1)(2x - 5) > 0 \Leftrightarrow x > \dfrac{5}{2}$.

Vậy BPT có nghiệm $\dfrac{5}{2} < x \le 3$.

---

**Câu IV.** Gọi $K$ là trung điểm của $BC$. Ta có $SG \perp (ABC)$; $\widehat{SAG} = 60^\circ$, $AG = \dfrac{3a}{2}$. Từ đó $AK = \dfrac{9a}{4}$; $SG = \dfrac{3a\sqrt{3}}{2}$.

Trong tam giác $ABC$ đặt $AB = x$ thì $AC = 2x$; $BC = x\sqrt{3}$. Ta có $AK^2 = AB^2 + BK^2$ nên $x = \dfrac{9a\sqrt{7}}{14}$.

$$V_{S.ABC} = \frac{1}{3} SG \cdot S_{ABC} = \frac{243}{112}a^3 \text{ (đvtt).}$$

---

**Câu V.** Đặt $P = \dfrac{2}{\sqrt{xyz}} + \dfrac{27}{(2x + y)(2y + z)(2z + x)} = \dfrac{1}{\sqrt{xyz}} + \dfrac{1}{\sqrt{xyz}} + \dfrac{27}{(2x + y)(2y + z)(2z + x)}$.

Áp dụng BĐT Cauchy cho ba số $\dfrac{1}{\sqrt{xyz}}, \dfrac{1}{\sqrt{xyz}}, \dfrac{27}{(2x + y)(2y + z)(2z + x)}$ ta có:

$$\frac{1}{3}P \ge \frac{3}{\sqrt[3]{(2xz + yz)(2xy + xz)(2zy + xy)}}. \qquad (1)$$

Áp dụng BĐT Cauchy cho ba số $(2xz + yz)$, $(2xy + xz)$, $(2zy + xy)$ ta được:

$$\sqrt[3]{(2xz + yz)(2xy + xz)(2zy + xy)} \le \frac{(2xz + yz) + (2xy + xz) + (2zy + xy)}{3} \le 3. \qquad (2)$$

Từ (1) và (2) suy ra $P \ge 3$. Đẳng thức xảy ra khi $x = y = z = 1$.

---

**Câu VIa.**

1) Phương trình $BC: x + y - 10 = 0$. Do $B \in BC$ nên $B(b; 10 - b)$.

Từ $M$ là trung điểm của $BC$, tìm được $C(10 - b; b)$. $\overrightarrow{BH} = (1 - b; b - 7)$; $\overrightarrow{AC} = (11 - b; b - 1)$.

Ta có $\overrightarrow{BH} \perp \overrightarrow{AC} \Leftrightarrow \overrightarrow{BH} \cdot \overrightarrow{AC} = 0 \Leftrightarrow (1 - b)(11 - b) + (b - 7)(b - 1) \Leftrightarrow b = 1$; $b = 9$.
- Với $b = 1$ thì $B(1; 9)$, $C(9; 1)$.
- Với $b = 9$ thì $B(9; 1)$, $C(1; 9)$.

2) Từ giả thiết có $\overrightarrow{OA} = t\vec{u} = (0; t; t)$ với $t \ge 0$, $A(0; t; t)$. $\overrightarrow{BC} = (0; 1; -2)$, $\overrightarrow{BD} = (3; 1; -4)$, $\overrightarrow{BA} = (1; t; t - 2) \Rightarrow [\overrightarrow{BC}, \overrightarrow{BD}] = (-2; -6; -3)$, suy ra $[\overrightarrow{BC}, \overrightarrow{BD}]\overrightarrow{BA} = -9t + 4$.

Ta có $V_{ABCD} = \dfrac{1}{6}\left|[\overrightarrow{BC}, \overrightarrow{BD}]\overrightarrow{BA}\right| \Leftrightarrow \dfrac{5}{6} = \dfrac{1}{6}|-9t + 4| \Leftrightarrow t = 1$ hoặc $t = -\dfrac{1}{9}$.
- Với $t = -\dfrac{1}{9} < 0$ (loại).
- Với $t = 1$ ta tìm được $A(0; 1; 1)$.

Mặt cầu cần lập có phương trình là:

$$(S): x^2 + y^2 + z^2 - \frac{7}{5}x + \frac{29}{5}y + \frac{7}{5}z - \frac{46}{5} = 0.$$

---

**Câu VIb.**

1) Kiểm tra được điểm $M$ nằm trong đường tròn $(C)$. Khi đó:

$$\mathcal{P}_{M/(C)} = \overline{MA} \cdot \overline{MB} = -MA \cdot MB = IM^2 - R^2 = -3.$$

Suy ra $MA \cdot MB = 3$. Theo BĐT Cauchy ta có:

$$AB = AM + MB \ge 2\sqrt{MA \cdot MB} = 2\sqrt{3}.$$

Đẳng thức xảy ra khi $M$ là trung điểm của đoạn $AB$. $\Delta$ là đường thẳng qua $M(2; 1)$ nhận $\overrightarrow{IM} = (1; -1)$ là vectơ pháp tuyến. Vậy phương trình đường thẳng cần lập là $\Delta: x - y - 1 = 0$.

2) Đường thẳng $d$ có VTCP là $\overrightarrow{u_d} = (2; -1; -3)$; mặt phẳng $(P)$ có VTPT là $\overrightarrow{n_P} = (7; 9; 2)$.

Gọi $M$ là giao điểm của đường thẳng $d$ và mặt phẳng $(P)$ và $H$ là hình chiếu của $M$ trên $\Delta$ thì $M(4; -1; -6)$. Đường thẳng $\Delta$ có VTCP:

$$\overrightarrow{u_\Delta} = \frac{1}{25}[\overrightarrow{n_P}, \overrightarrow{u_d}] = (1; -1; 1).$$

$MH$ đi qua điểm $M(4; -1; -6)$ nhận $[\overrightarrow{u_\Delta}, \overrightarrow{n_P}] = (-11; 5; 16)$ là VTCP nên có PT:

$$\begin{cases} x = 4 - 11t \\ y = -1 + 5t \\ z = -6 + 16t \end{cases} \Rightarrow H(4 - 11t; -1 + 5t; -6 + 16t).$$

Ta thấy $\Delta, d$ là hai đường thẳng chéo nhau và có khoảng cách bằng $\dfrac{1}{\sqrt{42}}$ nên:

$$\frac{\left|[\overrightarrow{u_\Delta}, \overrightarrow{u_d}]\overrightarrow{MH}\right|}{\left|[\overrightarrow{u_\Delta}, \overrightarrow{u_d}]\right|} = \frac{3}{\sqrt{42}} \Leftrightarrow \frac{|3t|}{\sqrt{42}} = \frac{3}{\sqrt{42}} \Leftrightarrow t = 1 \text{ hoặc } t = -1.$$

Có hai đường thẳng thỏa mãn đầu bài là:

$$\Delta_1: \begin{cases} x = -7 + t \\ y = 4 - t \\ z = 10 + t \end{cases} (t \in \mathbb{R}); \qquad \Delta_2: \begin{cases} x = 15 + t' \\ y = -6 - t' \\ z = -22 + t' \end{cases} (t' \in \mathbb{R}).$$

---

> **Sách mới:** Tạp chí THTT phát hành cuốn *Đóng tập Toán học và Tuổi trẻ năm 2011* (gồm tất cả 12 số trong năm và số Đặc san Số 1, đóng tập bìa cứng, giá bán lẻ: 126.000 đồng).
