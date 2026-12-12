---
layout: thtt_article
title: "Thử sức trước kì thi — Hướng dẫn giải Đề số 9"
slug: 10-huong-dan-giai-de-so-9
section: "Thử sức trước kì thi"
author: "Lê Xuân Đại (GV THPT chuyên Vĩnh Phúc)"
issue: 468
month: "06"
year: 2016
magazine_pages: "28–30"
pages: [30, 31, 32]
lang: vi
permalink: /thtt/468/10-huong-dan-giai-de-so-9/
---

**Câu 1.** Bạn đọc tự giải.

**Câu 2.** Hệ số góc của tiếp tuyến tại điểm $M(x_0; y_0)$ thuộc đồ thị hàm số là

$$k = y'(x_0) = 3x_0^2 - 6x_0 + 1 = 3(x_0 - 1)^2 - 2 \ge -2.$$

Do đó $k$ nhỏ nhất tại điểm $x_0 = 1$. Khi đó PT tiếp tuyến cần tìm là $y = -2x$.

**Câu 3.**

a) Tập hợp các điểm $M$ biểu diễn $z$ là đường tròn tâm $I(1; -1)$, bán kính $R = 2$.

b) Các cột điện được dựng tại các điểm có khoảng cách $3000\text{ m},\; 3300\text{ m},\; \dots,\; 6000\text{ m}$. Như vậy các khoảng cách này lập thành một cấp số cộng có số hạng đầu là $3000$, số hạng cuối là $6000$ và công sai là $300$.

Số cột điện chính là số số hạng của cấp số. Gọi $n$ là số số hạng. Ta có

$$6000 = u_n = u_1 + (n - 1)d = 3000 + 300(n - 1) \Rightarrow n = 11.$$

Vậy có tất cả $11$ cột điện được dựng.

**Câu 4.** Đặt $t = \sqrt{x} \Rightarrow dx = 2t\,dt$, do đó $I = 2\displaystyle\int_0^{\frac{\pi}{2}} t\sin t\,dt$. Đặt $\begin{cases} u = t \\ dv = \sin t\,dt \end{cases} \Rightarrow \begin{cases} du = dt \\ v = -\cos t. \end{cases}$

Suy ra $I = -2t\cos t\Big|_0^{\frac{\pi}{2}} + 2\displaystyle\int_0^{\frac{\pi}{2}} \cos t\,dt = 2$.

**Câu 5.** $(P), (Q), (\alpha)$ lần lượt có VTPT $\vec{n}_P = (1; 1; -2),\; \vec{n}_Q = (2; -1; 1),\; \vec{n}_\alpha = (3; -1; 2)$.

Giao tuyến của $(P)$ và $(Q)$ đi qua điểm $A(0; -7; -3)$ và có VTCP $\vec{u} = [\vec{n}_P; \vec{n}_Q] = (-1; -5; -3)$.

Mặt phẳng cần tìm đi qua điểm $A$, có VTPT $\vec{n} = [\vec{n}_\alpha; \vec{u}] = (13; 7; -16)$ nên có PT: $13x + 7y - 16z + 1 = 0$.

**Câu 6.**

a) Ta có $\cos^2\alpha = 1 - \sin^2\alpha = 1 - \dfrac{1}{9} = \dfrac{8}{9}$. Mà $0 < \alpha < \dfrac{\pi}{2}$ nên $\cos\alpha = \dfrac{2\sqrt{2}}{3}$.

Do đó $P = 4\sin\alpha\cos\alpha + \cos\alpha = \dfrac{14\sqrt{2}}{9}$.

b) Số phần tử của không gian mẫu là $|\Omega| = C_{40}^{10}$.

Có $20$ tấm thẻ mang số lẻ, $4$ tấm thẻ mang số chẵn và chia hết cho $10$, $16$ tấm thẻ mang số chẵn và không chia hết cho $10$. Gọi $A$ là biến cố đã cho, suy ra $|\Omega_A| = C_{20}^5 \cdot C_{16}^4 \cdot C_4^1$.

Vậy xác suất của biến cố $A$ là

$$P(A) = \frac{|\Omega_A|}{|\Omega|} = \frac{C_{20}^5 \cdot C_{16}^4 \cdot C_4^1}{C_{40}^{10}} = \frac{1680}{12617}.$$

**Câu 7.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/de9-cau-7.svg' | relative_url }}" alt="Hình vẽ Câu 7 — Hướng dẫn giải Đề số 9">
</figure>

- Gọi $M$ là trung điểm của $CD$, kẻ đường cao $OH$ của tam giác $SOM$, thì $OH = a,\; \widehat{OSM} = (OS, (SCD)) = 30^\circ$. Ta có

$$SO = \frac{OH}{\sin 30^\circ} = 2a,\quad OM = SO\tan 30^\circ = \frac{2a\sqrt{3}}{3} \Rightarrow AD = 2OM = \frac{4a\sqrt{3}}{3}.$$

Do đó

$$V_{S.ABCD} = \frac{1}{3}AD^2 \cdot SO = \frac{1}{3}\left(\frac{4a\sqrt{3}}{3}\right)^2 \cdot 2a = \frac{32a^3}{9}\text{ (đvtt)}.$$

- Vì $AD \parallel BC$ nên $AD \parallel (SCB)$, suy ra $d(AD, SC) = d(AD, (SCB)) = d(A, (SCB))$.

Mặt khác $\dfrac{d(A, (SCB))}{d(O, (SCB))} = \dfrac{CA}{CO} = 2$, suy ra $d(A, (SCB)) = 2a$. Vậy $d(AD, SC) = 2a$.

**Câu 8.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/de9-cau-8.svg' | relative_url }}" alt="Hình vẽ Câu 8 — Hướng dẫn giải Đề số 9">
</figure>

Gọi $I = AC \cap BD$, kẻ $BH \perp CD$.

Ta có $\tan\widehat{AID} = \tan(D_1 + C_1) = \dfrac{\tan D_1 + \tan C_1}{1 - \tan D_1 \tan C_1} = \dfrac{\frac{1}{2} + \frac{1}{3}}{1 - \frac{1}{2}\cdot\frac{1}{3}} = 1 \Rightarrow \widehat{AID} = 45^\circ$.

PT $AC$ có dạng: $a(x - 4) + b(y - 2) = 0 \Leftrightarrow ax + by - 4a - 2b = 0$ ($a^2 + b^2 > 0$).

Góc giữa $AC$ và $BD$ bằng $45^\circ$, nên

$$\cos 45^\circ = \frac{|a - 2b|}{\sqrt{a^2 + b^2}\cdot\sqrt{5}} \Leftrightarrow 3a^2 + 8ab - 3b^2 = 0.$$

Chọn $b = 1$ được $a = \dfrac{1}{3};\; a = -3$.

Từ đó $AC: x + 3y - 10 = 0$ hoặc $AC: 3x - y - 10 = 0$.

Gọi $E = BH \cap AC$, ta có $\dfrac{BE}{EH} = \dfrac{AB}{CH} = 2 \Rightarrow \dfrac{IA}{IE} = \dfrac{AD}{BE} = \dfrac{3}{2}$.

Ta có $S_{ABCD} = \dfrac{(2AD + 3AD)\cdot AD}{2} = 10 \Leftrightarrow AD = 2$. Từ đó tìm được $AI = \dfrac{4\sqrt{10}}{5}$.

- Nếu $AC: x + 3y - 10 = 0$, thì $I\!\left(\dfrac{17}{5}; \dfrac{11}{5}\right)$. Gọi $A(10 - 3t; t)$, từ $AI = \dfrac{4\sqrt{10}}{5}$ ta có

$$\left(10 - 3t - \frac{17}{5}\right)^2 + \left(t - \frac{11}{5}\right)^2 = \frac{32}{5} \Leftrightarrow t = 3;\; t = \frac{7}{5}.$$

Suy ra $A(1; 3);\; A\!\left(\dfrac{29}{5}; \dfrac{7}{5}\right)$. Do $x_A < 2 \Rightarrow A(1; 3)$.

- Nếu $AC: 3x - y - 10 = 0$, thì $I\!\left(\dfrac{21}{5}; \dfrac{13}{5}\right)$. Gọi $A(t; 3t - 10)$ thì từ $AI = \dfrac{4\sqrt{10}}{5}$ ta có

$$\left(t - \frac{21}{5}\right)^2 + \left(3t - 10 - \frac{13}{5}\right)^2 = \frac{32}{5} \Leftrightarrow t = 5;\; t = \frac{17}{5}$$

(không thỏa mãn $x_A = t < 2$). Vậy $A(1; 3)$.

**Câu 9.** Hệ đã cho tương đương với

$$\begin{cases} (x^2 - x)(3x + y) = 2m \\ (x^2 - x) + (3x + y) = 6 - m. \end{cases}$$

Đặt $x^2 - x = a,\; a \ge -\dfrac{1}{4};\; 3x + y = b$, ta có

$$\begin{cases} ab = 2m \\ a + b = 6 - m \end{cases} \Leftrightarrow \begin{cases} a(6 - m - a) = 2m \\ b = 6 - m - a \end{cases} \Leftrightarrow \begin{cases} \dfrac{6a - a^2}{a + 2} = m & (1) \\ b = 6 - m - a. \end{cases}$$

Hệ đã cho có nghiệm $\Leftrightarrow$ $(1)$ có nghiệm thỏa mãn $a \ge -\dfrac{1}{4}$.

Xét hàm số $f(a) = \dfrac{6a - a^2}{a + 2};\; a \ge -\dfrac{1}{4}$. Ta có $f'(a) = -\dfrac{a^2 + 4a - 12}{(a + 2)^2}$.

Với $a \ge -\dfrac{1}{4}$ thì $f'(a) = 0 \Leftrightarrow a = 2$.

Bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/de9-cau-9-bbt.svg' | relative_url }}" alt="Bảng biến thiên Câu 9 — Hướng dẫn giải Đề số 9">
</figure>

Suy ra giá trị cần tìm của $m$ là $m \le 2$.

**Câu 10.** Không mất tính tổng quát, có thể giả sử $x \ge y \ge z$. Đặt $u = y - z;\; v = x - z$ và $k = \dfrac{1}{12}$.

- Ta chứng minh BĐT:

$$\sqrt{x + ku^2} + \sqrt{y + kv^2} \le \sqrt{2(x + y) + k(u + v)^2}. \quad (1)$$

Thật vậy,

$$(1) \Leftrightarrow 2\sqrt{(x + ku^2)(y + kv^2)} \le x + y + 2kuv$$

$$\Leftrightarrow 4(x + ku^2)(y + kv^2) \le (x + y)^2 + 4k^2u^2v^2 + 4kuv(x + y)$$

$$\Leftrightarrow (x - y)^2 + 4k(u - v)(xv - yu) \ge 0$$

$$\Leftrightarrow (x - y)^2\left[1 - 4k(x + y - z)\right] \ge 0.$$

Rõ ràng với $x + y + z = 1$ và $k = \dfrac{1}{12}$ thì $1 - 4k(x + y - z) \ge 0$, nên $(1)$ đúng.

- Áp dụng $(1)$ ta được:

$$P \le \sqrt{2(x + y) + \frac{1}{12}(x + y - 2z)^2} + \sqrt{z + \frac{1}{12}(x - y)^2}$$

$$= \sqrt{2(1 - z) + \frac{1}{12}(1 - 3z)^2} + \sqrt{z + \frac{1}{12}(x - y)^2}.$$

Ta có $x \ge y \ge z$ và $x + y + z = 1$ nên $0 \le z \le \dfrac{1}{3}$ và $0 \le x - y \le 1 - 3z$. Do đó

$$P \le \sqrt{2(1 - z) + \frac{1}{12}(1 - 3z)^2} + \sqrt{z + \frac{1}{12}(1 - 3z)^2}$$

$$= \sqrt{\frac{(3z - 5)^2}{12}} + \sqrt{\frac{(3z + 1)^2}{12}} = \frac{5 - 3z + 3z + 1}{2\sqrt{3}} = \sqrt{3}.$$

Khi $x = y = z = \dfrac{1}{3}$ thì $P = \sqrt{3}$. Vậy $\max P = \sqrt{3}$.
