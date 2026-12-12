---
layout: thtt_article
title: "Ứng dụng của phép quay vectơ"
slug: "09-ung-dung-cua-phep-quay-vecto"
section: "Diễn đàn dạy học toán"
author: "Hà Văn Thắng (GV THPT Ngô Sỹ Liên, Bắc Giang)"
issue: 423
month: "09"
year: 2012
magazine_pages: "14–15, tiếp tr. 30"
pages: "14–15, 30"
lang: vi
permalink: /thtt/423/09-ung-dung-cua-phep-quay-vecto/
---

## I – Lí thuyết

- **Định nghĩa.** Trong mặt phẳng tọa độ $Oxy$ định hướng, cho vectơ $\overrightarrow{AB}(x; y)$ khác vectơ $\vec{0}$ và góc lượng giác $\alpha$. Ta nói vectơ $\overrightarrow{AB}$ quay quanh điểm đầu $A$ một góc $\alpha$ tạo thành vectơ $\overrightarrow{AB'}(x'; y')$ nếu $AB = AB'$ và góc lượng giác $(AB, AB') = \alpha$.
- **Tính chất:**
  $$\begin{cases} x' = x\cos\alpha - y\sin\alpha \\ y' = x\sin\alpha + y\cos\alpha. \end{cases}$$

**Chứng minh.** Đặt $\begin{cases} \overrightarrow{OM} = \overrightarrow{AB}(x; y) \\ \overrightarrow{OM'} = \overrightarrow{AB'}(x'; y') \end{cases}$ thì $OM = OM' = r \; (r > 0)$, góc $(OM, OM') = \alpha$ và đặt góc $(Ox; OM) = \varphi$, $\overrightarrow{OM}(x; y)$ suy ra $\begin{cases} x = r\cos\varphi \\ y = r\sin\varphi. \end{cases}$

Theo hệ thức Chasles, ta có $(Ox; OM') = (Ox; OM) + (OM; OM') = \varphi + \alpha$. Từ đó suy ra

$$\begin{cases} x' = r\cos(\varphi + \alpha) \\ y' = r\sin(\varphi + \alpha) \end{cases} \Leftrightarrow \begin{cases} x' = r\cos\varphi\cos\alpha - r\sin\varphi\sin\alpha \\ y' = r\sin\varphi\cos\alpha + r\cos\varphi\sin\alpha \end{cases} \Leftrightarrow \begin{cases} x' = x\cos\alpha - y\sin\alpha \\ y' = x\sin\alpha + y\cos\alpha. \end{cases} \quad \blacksquare$$

- **Hệ quả.** Cho tam giác $ABC$ với $\overrightarrow{AB}(x_0; y_0) \ne \vec{0}$.
  a) Điều kiện cần và đủ để tam giác $ABC$ vuông cân tại $A$ là $\overrightarrow{AC}(y_0; -x_0)$ hoặc $\overrightarrow{AC}(-y_0; x_0)$.
  b) Điều kiện cần và đủ để tam giác $ABC$ đều là
     $$\overrightarrow{AC}\!\left(\frac{x_0}{2} - \frac{\sqrt{3}y_0}{2}; \frac{\sqrt{3}x_0}{2} + \frac{y_0}{2}\right) \quad \text{hoặc} \quad \overrightarrow{AC}\!\left(\frac{x_0}{2} + \frac{\sqrt{3}y_0}{2}; -\frac{\sqrt{3}x_0}{2} + \frac{y_0}{2}\right).$$

## II – Vận dụng

**Thí dụ 1** *(Khối D – 2011).* *Trong mặt phẳng $Oxy$, cho điểm $A(1; 0)$ và đường tròn $(C): x^2 + y^2 - 2x + 4y - 5 = 0$. Viết phương trình đường thẳng $\Delta$ cắt $(C)$ tại hai điểm $M, N$ sao cho tam giác $AMN$ vuông cân tại $A$.*

**Lời giải.** Do vai trò của $M, N$ như nhau nên ta có thể giả sử góc lượng giác $(AM, AN) = 90^\circ$.

Gọi $M(x_0; y_0) \in (C) \Rightarrow x_0^2 + y_0^2 - 2x_0 + 4y_0 - 5 = 0 \quad (1)$.

Theo Tính chất ta có $\overrightarrow{AM}(x_0 - 1; y_0) \Rightarrow \overrightarrow{AN}(-y_0; x_0 - 1) \Rightarrow N(1 - y_0; x_0 - 1)$.

Mà $N \in (C)$ nên

$$(1 - y_0)^2 + (x_0 - 1)^2 - 2(1 - y_0) + 4(x_0 - 1) - 5 = 0 \Leftrightarrow x_0^2 + y_0^2 + 2x_0 - 9 = 0. \tag{2}$$

Từ (1) và (2) ta có hệ phương trình

$$\begin{cases} x_0^2 + y_0^2 - 2x_0 + 4y_0 - 5 = 0 \\ x_0^2 + y_0^2 + 2x_0 - 9 = 0 \end{cases} \Leftrightarrow \begin{cases} x_0 - y_0 - 1 = 0 \\ x_0^2 + y_0^2 + 2x_0 - 9 = 0 \end{cases} \Leftrightarrow \left[\begin{aligned} &x_0 = 2; \; y_0 = 1 \\ &x_0 = -2; \; y_0 = -3. \end{aligned}\right.$$

- Nếu $x_0 = 2, y_0 = 1$ thì $M(2; 1), N(0; 1)$. Từ đó phương trình $\Delta: y = 1$.
- Nếu $x_0 = -2, y_0 = -3$ thì $M(-2; -3), N(4; -3)$. Từ đó phương trình $\Delta: y = -3$.

Vậy $\Delta$ có phương trình $y = 1$ hoặc $y = -3$. $\blacksquare$

---

**Thí dụ 2** *(Khối B – 2007).* *Trong mặt phẳng $Oxy$, cho $A(2; 2)$ và hai đường thẳng $\Delta_1: x + y - 2 = 0$; $\Delta_2: x + y - 8 = 0$. Tìm tọa độ của hai điểm $B, C$ lần lượt thuộc $\Delta_1, \Delta_2$ sao cho tam giác $ABC$ vuông cân tại $A$.*

**Lời giải.** Giả sử $B(x_0; y_0)$. Do $B \in \Delta_1$ nên

$$x_0 + y_0 - 2 = 0. \tag{1}$$

Ta có $\overrightarrow{AB}(x_0 - 2; y_0 - 2)$. Theo hệ quả, điều kiện cần và đủ để tam giác $ABC$ vuông cân tại $A$ là $\overrightarrow{AC}(y_0 - 2; 2 - x_0)$ hoặc $\overrightarrow{AC}(2 - y_0; x_0 - 2)$. Tức là $C(y_0; 4 - x_0)$ hoặc $C(4 - y_0; x_0)$.

- Nếu $C(y_0; 4 - x_0)$, mà $C \in \Delta_2$ thì $y_0 + 4 - x_0 - 8 = 0 \Leftrightarrow -x_0 + y_0 - 4 = 0 \quad (2)$. Từ (1) và (2) suy ra $x_0 = -1; y_0 = 3$. Do đó $B(-1; 3), C(3; 5)$.
- Nếu $C(4 - y_0; x_0)$, mà $C \in \Delta_2$ thì $4 - y_0 + x_0 - 8 = 0 \Leftrightarrow x_0 - y_0 - 4 = 0 \quad (3)$. Từ (1) và (3) suy ra $x_0 = 3; y_0 = -1$. Do đó $B(3; -1), C(5; 3)$.

Vậy $B(-1; 3)$ và $C(3; 5)$ hoặc $B(3; -1)$ và $C(5; 3)$. $\blacksquare$

---

**Thí dụ 3** *(Khối D – 2009).* *Trong mặt phẳng $Oxy$, cho đường tròn $(C): (x-1)^2 + y^2 = 1$. Gọi $I$ là tâm của đường tròn $(C)$. Xác định tọa độ của điểm $M$ thuộc $(C)$ sao cho $\widehat{IMO} = 30^\circ$.*

**Lời giải.** Đường tròn $(C)$ có tâm $I(1; 0)$, bán kính bằng $1$. Dễ thấy điểm $O$ thuộc đường tròn $(C)$. Tam giác $OIM$ cân tại $I$ nên $\widehat{IMO} = 30^\circ \Leftrightarrow \widehat{MIO} = 120^\circ$. Do $\overrightarrow{IO}(-1; 0)$ nên

$$\overrightarrow{IM}(-\cos 120^\circ; -\sin 120^\circ) = \left(\frac{1}{2}; -\frac{\sqrt{3}}{2}\right) \quad \text{hoặc} \quad \overrightarrow{IM}\big(-\cos(-120^\circ); -\sin(-120^\circ)\big) = \left(\frac{1}{2}; \frac{\sqrt{3}}{2}\right).$$

Suy ra $M\!\left(\dfrac{3}{2}; -\dfrac{\sqrt{3}}{2}\right)$ hoặc $M\!\left(\dfrac{3}{2}; \dfrac{\sqrt{3}}{2}\right)$. $\blacksquare$

---

**Thí dụ 4.** *Trong mặt phẳng $Oxy$, cho đường tròn $(C): x^2 + y^2 - 6x - 2y + 6 = 0$ và đường thẳng $d: x - y = 0$. Tìm tọa độ của hai điểm $A, B$ thuộc $d$ và hai điểm $E, D$ thuộc $(C)$ sao cho tứ giác $ABED$ là hình vuông.*

**Lời giải.** Ta có $(C): (x-3)^2 + (y-1)^2 = 4$. Do $A, B$ thuộc $d$ nên $A(a; a), B(b; b) \; (a \ne b)$, suy ra $\overrightarrow{AB}(b-a; b-a)$.

Do vai trò của $A, B$ như nhau nên không mất tính tổng quát ta giả sử $\overrightarrow{AB}$ quay $90^\circ$ trở thành $\overrightarrow{AD}$.

Từ đó suy ra $\overrightarrow{BE} = \overrightarrow{AD}(a-b; b-a)$. Do đó $D(2a - b; b)$; $E(a; 2b - a)$.

Mà $D, E$ thuộc đường tròn $(C)$ nên ta có

$$\begin{cases} (2a - b - 3)^2 + (b - 1)^2 = 4 \\ (a - 3)^2 + (2b - a - 1)^2 = 4 \end{cases} \Leftrightarrow \begin{cases} a + b = 4 \\ (a - 3)^2 + (2b - a - 1)^2 = 4 \end{cases} \Leftrightarrow \left[\begin{aligned} &a = 3; \; b = 1 \\ &a = \frac{9}{5}; \; b = \frac{11}{5}. \end{aligned}\right.$$

Vậy $A(3; 3), B(1; 1), E(3; -1), D(5; 1)$ *(bản in gốc ghi $D(7; 1)$ do nhầm hệ số $-2$ thay vì $-3$)* hoặc $A\!\left(\dfrac{9}{5}; \dfrac{9}{5}\right), B\!\left(\dfrac{11}{5}; \dfrac{11}{5}\right), E\!\left(\dfrac{9}{5}; \dfrac{13}{5}\right), D\!\left(\dfrac{7}{5}; \dfrac{11}{5}\right)$. $\blacksquare$

---

**Thí dụ 5.** *Trong mặt phẳng $Oxy$, cho điểm $A(1; 1)$. Tìm điểm $B$ thuộc đường thẳng $d: y = 3$ và điểm $C$ thuộc trục hoành sao cho tam giác $ABC$ đều.*

**Lời giải.** Do điểm $B$ thuộc đường thẳng $(d)$ nên ta giả sử $B(x_0; 3) \Rightarrow \overrightarrow{AB}(x_0 - 1; 2)$.

Mặt khác, theo hệ quả điều kiện cần và đủ để tam giác $ABC$ đều là

$$\overrightarrow{AC}\!\left(\frac{x_0 - 1}{2} - \sqrt{3}; \frac{\sqrt{3}(x_0 - 1)}{2} + 1\right) \quad \text{hoặc} \quad \overrightarrow{AC}\!\left(\frac{x_0 - 1}{2} + \sqrt{3}; -\frac{\sqrt{3}(x_0 - 1)}{2} + 1\right).$$

Suy ra

$$C\!\left(\frac{x_0 + 1}{2} - \sqrt{3}; \frac{\sqrt{3}(x_0 - 1)}{2} + 2\right) \quad \text{hoặc} \quad C\!\left(\frac{x_0 + 1}{2} + \sqrt{3}; -\frac{\sqrt{3}(x_0 - 1)}{2} + 2\right).$$

- Với $C\!\left(\dfrac{x_0 + 1}{2} - \sqrt{3}; \dfrac{\sqrt{3}(x_0 - 1)}{2} + 2\right)$ thì do $C \in Ox$ nên $\dfrac{\sqrt{3}(x_0 - 1)}{2} + 2 = 0 \Leftrightarrow x_0 = \dfrac{-4}{\sqrt{3}} + 1$.
  Từ đó $B\!\left(\dfrac{-4}{\sqrt{3}} + 1; 3\right)$, $C\!\left(1 - \dfrac{5}{\sqrt{3}}; 0\right)$.
- Với $C\!\left(\dfrac{x_0 + 1}{2} + \sqrt{3}; -\dfrac{\sqrt{3}(x_0 - 1)}{2} + 2\right)$ thì do $C \in Ox$ nên $-\dfrac{\sqrt{3}(x_0 - 1)}{2} + 2 = 0 \Leftrightarrow x_0 = \dfrac{4}{\sqrt{3}} + 1$.
  Từ đó $B\!\left(\dfrac{4}{\sqrt{3}} + 1; 3\right)$, $C\!\left(1 + \dfrac{5}{\sqrt{3}}; 0\right)$. $\blacksquare$

---

**Thí dụ 6.** *Trong hệ trục tọa độ $Oxy$, cho hình thoi $ABCD$ có tâm $I(1; 0)$ và $AC = 2BD$. Hai điểm $A, B$ lần lượt thuộc hai đường thẳng $d_1: x - 2y - 3 = 0$ và $d_2: x + y + 3 = 0$. Tìm tọa độ các điểm $A, B, C, D$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-08-quay-vecto-vd6.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6 — Hình thoi ABCD">
  <figcaption>Hình vẽ Thí dụ 6</figcaption>
</figure>

**Lời giải.** Gọi $E$ là trung điểm của $AI$. Khi đó ta có tam giác $BEI$ vuông cân tại $I$. Giả sử $B(x_0; y_0)$. Do $B$ thuộc $d_2$ nên

$$x_0 + y_0 + 3 = 0. \tag{1}$$

Ta có $\overrightarrow{IB}(x_0 - 1; y_0)$. Theo hệ quả, điều kiện cần và đủ để tam giác $BEI$ vuông cân tại $I$ là $\overrightarrow{IE}(-y_0; x_0 - 1)$ hoặc $\overrightarrow{IE}(y_0; 1 - x_0)$.

- Với $\overrightarrow{IE}(-y_0; x_0 - 1)$ thì $\overrightarrow{IA}(-2y_0; 2x_0 - 2)$, suy ra $A(1 - 2y_0; 2x_0 - 2)$. Do $A \in d_1$ nên
  $$1 - 2y_0 - 2(2x_0 - 2) - 3 = 0 \Leftrightarrow -2x_0 - y_0 + 1 = 0. \tag{2}$$
  Từ (1) và (2) tìm được $x_0 = 4; y_0 = -7$. Do đó $A(15; 6); B(4; -7); C(-13; -6); D(-2; 7)$.
- Với $\overrightarrow{IE}(y_0; 1 - x_0)$ thì $\overrightarrow{IA}(2y_0; 2 - 2x_0)$, suy ra $A(1 + 2y_0; 2 - 2x_0)$. Do $A \in d_1$ nên
  $$1 + 2y_0 - 2(2 - 2x_0) - 3 = 0 \Leftrightarrow 2x_0 + y_0 - 3 = 0. \tag{3}$$
  Từ (1) và (3) tìm được $x_0 = 6, y_0 = -9$. Do đó $A(-17; -10), B(6; -9), C(19; 10), D(-4; 9)$. $\blacksquare$

## Bài tập

**Bài 1** *(Khối A – 2005).* Cho hai đường thẳng $d_1: x - y = 0$ và $d_2: 2x + y - 1 = 0$. Tìm tọa độ các đỉnh của hình vuông $ABCD$, biết rằng $A, C$ lần lượt thuộc $d_1, d_2$ và $B, D$ thuộc trục hoành.

**Bài 2.** Cho điểm $A(1; 2)$, $H(4; -1)$ là chân đường cao hạ từ đỉnh $A$ của tam giác $ABC$. Tìm tọa độ của hai đỉnh $B, C$, biết rằng $\tan B = 2$ và góc $\widehat{BAC} = 45^\circ$.

**Bài 3.** Cho đường thẳng $d: x - y = 0$ và đường tròn $(C): x^2 + y^2 + 4x + 2y - 4 = 0$. Tìm tọa độ các đỉnh của hình vuông $ABCD$, biết rằng $A, C$ thuộc trục tung và hai điểm $B, D$ lần lượt thuộc $d$ và $(C)$.

**Bài 4.** Cho hai đường thẳng $d_1: x - y - 1 = 0$; $d_2: x - y - 5 = 0$ và điểm $A(2; 0)$. Tìm tọa độ của hai điểm $B, C$ lần lượt thuộc hai đường thẳng $d_1, d_2$ sao cho tam giác $ABC$ vuông tại $A$ và góc $\widehat{ABC} = 30^\circ$.

**Bài 5.** Cho hai đường thẳng $d_1: x + y - 2 = 0$; $d_2: 2x - y - 3 = 0$ và điểm $A(1; -2)$. Tìm tọa độ của hai điểm $B, C$ lần lượt thuộc hai đường thẳng $d_1, d_2$ trong các trường hợp sau:
a) Tam giác $ABC$ vuông cân tại $A$;
b) Tam giác $ABC$ vuông cân tại $B$;
c) Tam giác $ABC$ có $\widehat{BAC} = 45^\circ$ và $AB = 2AC$.

**Bài 6** *(Khối B – 2002).* Cho hình chữ nhật $ABCD$ có tâm $I\!\left(\dfrac{1}{2}; 0\right)$, phương trình $(AB): x - 2y + 2 = 0$ và $AB = 2AD$. Tìm tọa độ các đỉnh $A, B, C, D$; biết rằng $A$ có hoành độ âm.

**Bài 7** *(Khối B – 2003).* Cho tam giác $ABC$ vuông cân tại $A$, $M(1; -1)$ là trung điểm của $BC$. Điểm $G\!\left(\dfrac{2}{3}; 0\right)$ là trọng tâm của tam giác $ABC$. Tìm tọa độ của các điểm $A, B, C$.
