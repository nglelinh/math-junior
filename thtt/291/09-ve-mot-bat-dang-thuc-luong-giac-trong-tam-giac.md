---
layout: thtt_article
title: "Về một bất đẳng thức lượng giác trong tam giác"
slug: "09-ve-mot-bat-dang-thuc-luong-giac-trong-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Trần Xuân Đáng (GV THPT Lê Hồng Phong, Nam Định), Vũ Thành Long (12A1, khối PTC Toán–Tin – ĐHSP Hà Nội)"
issue: 291
month: "09"
year: 2001
magazine_pages: "10–11, 5"
pages: "10–11, 5"
lang: vi
permalink: /thtt/291/09-ve-mot-bat-dang-thuc-luong-giac-trong-tam-giac/
---

> **LTS.** *Trong THTT 287 (5/2001) đã giới thiệu một số bất đẳng thức (BĐT) hình học do nhà toán học Jack Garfunkel nêu ra mà không ghi chứng minh, trong đó BĐT dưới đây được nhiều bạn đọc quan tâm.*

**Bài toán 1.** *Cho tam giác $ABC$. Chứng minh rằng:*
$$\cos\frac{A - B}{2} + \cos\frac{B - C}{2} + \cos\frac{C - A}{2} \ge \frac{2}{\sqrt{3}}(\sin A + \sin B + \sin C). \qquad (1)$$

Xin giới thiệu $2$ cách chứng minh BĐT này. Các bạn có thể tìm ra cách giải nào khác không?

### Cách 1 (của bạn Trần Xuân Đáng)

Không mất tính tổng quát, giả sử $A \le B \le C$. Khi đó $A \le \dfrac{\pi}{3}$. Bất đẳng thức $(1)$ tương đương với:
$$\cos\frac{B - C}{2} + 2\cos\frac{B - C}{4}\cos\frac{\pi - 3A}{4} - \frac{2}{\sqrt{3}}\sin A - \frac{4}{\sqrt{3}}\cos\frac{A}{2}\cos\frac{B - C}{2} \ge 0$$
$$\iff \left(1 - \frac{4}{\sqrt{3}}\cos\frac{A}{2}\right)\left(2\cos^2\frac{B - C}{4} - 1\right) + 2\cos\frac{B - C}{4}\cos\frac{\pi - 3A}{4} - \frac{2}{\sqrt{3}}\sin A \ge 0. \qquad (2)$$

Xét hàm số
$$f(x) = \left(1 - \frac{4}{\sqrt{3}}\cos\frac{A}{2}\right)(2x^2 - 1) + 2x\cos\frac{\pi - 3A}{4} - \frac{2}{\sqrt{3}}\sin A$$
với $x = \cos\dfrac{B - C}{4}$, $x \in \left(\dfrac{\sqrt{2}}{2}; 1\right]$.

Dễ dàng chứng minh được $f'(x) < 0$, $\forall x \in \left(\dfrac{\sqrt{2}}{2}; 1\right)$. Suy ra $f\left(\cos\dfrac{B - C}{4}\right) \ge f(1)$ với:
$$f(1) = 1 - \frac{4}{\sqrt{3}}\cos\frac{A}{2} + 2\cos\frac{\pi - 3A}{4} - \frac{2}{\sqrt{3}}\sin A.$$

Đặt $t = A \in \left(0; \dfrac{\pi}{3}\right]$. Xét hàm số
$$g(t) = 1 - \frac{4}{\sqrt{3}}\cos\frac{t}{2} + 2\cos\frac{\pi - 3t}{4} - \frac{2}{\sqrt{3}}\sin t.$$

Ta có:
$$\begin{aligned}
g'(t) &= -\frac{2}{\sqrt{3}}\cos t + \frac{2}{\sqrt{3}}\sin\frac{t}{2} + \frac{3}{2}\sin\frac{\pi - 3t}{4} \\
&= -\frac{2}{\sqrt{3}}\cos t + \frac{2}{\sqrt{3}}\sin\frac{t}{2} + \frac{3}{2}\sin\frac{\pi}{4}\cos\frac{3t}{4} - \frac{3}{2}\cos\frac{\pi}{4}\sin\frac{3t}{4}.
\end{aligned}$$

Biến đổi lượng giác có sử dụng công thức nhân đôi, nhân ba ta được:
$$g'(t) = \left(\sin\frac{t}{4} + \cos\frac{t}{4}\right)\left(2\sin\frac{t}{2} - 1\right)\left[\frac{2}{\sqrt{3}}\left(\sin\frac{t}{4} + \cos\frac{t}{4}\right) - \frac{3\sqrt{2}}{4}\right].$$

Với $t \in \left(0; \dfrac{\pi}{3}\right)$ thì $0 < \dfrac{t}{4} < \dfrac{\pi}{12}$ nên
$$\cos\frac{t}{4} > \cos\frac{\pi}{12} = \sqrt{\frac{1 + \cos\dfrac{\pi}{6}}{2}} = \frac{\sqrt{3} + 1}{2\sqrt{2}}.$$
Từ đó và từ $0 < \sin\dfrac{t}{2} < \dfrac{1}{2}$ suy ra $g'(t) < 0$, $\forall t \in \left(0; \dfrac{\pi}{3}\right)$. Như vậy $g(t) \ge g\left(\dfrac{\pi}{3}\right) = 0$, $\forall t \in \left(0; \dfrac{\pi}{3}\right]$.

Suy ra $f(1) = g(t) \ge 0 \implies f(x) \ge 0$, vậy bất đẳng thức $(2)$ đúng. Suy ra bất đẳng thức $(1)$ đúng.

Bằng cách tương tự, bạn đọc có thể tìm được lời giải của các bài toán sau cũng được đặt ra bởi Jack Garfunkel.

**Bài toán 2.** *Cho tam giác $ABC$ nhọn. Hãy khẳng định hoặc phủ định các bất đẳng thức sau:*
1) $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \ge \dfrac{4}{3}\left(1 + \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}\right)$.
2) $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2} \ge \dfrac{4}{\sqrt{3}}\left(1 + \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}\right)$.

**Bài toán 3.** *Cho tam giác $ABC$. Chứng minh rằng:*
$$\tan^2\frac{A}{2} + \tan^2\frac{B}{2} + \tan^2\frac{C}{2} + 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \ge 2.$$

### Cách 2 (của bạn Vũ Thành Long)

Đặt $A_1 = \dfrac{B + C}{2}$, $B_1 = \dfrac{C + A}{2}$, $C_1 = \dfrac{A + B}{2}$ thì $A_1, B_1, C_1$ là các góc nhọn thỏa mãn $A_1 + B_1 + C_1 = A + B + C$.

- Biến đổi vế phải của $(1)$ có sử dụng các đẳng thức lượng giác quen thuộc:
$$\begin{aligned}
\frac{2}{\sqrt{3}}(\sin A + \sin B + \sin C) &= \frac{8}{\sqrt{3}}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \\
&= \frac{8}{\sqrt{3}}\sin\frac{B + C}{2}\sin\frac{C + A}{2}\sin\frac{A + B}{2} \\
&= \frac{8}{\sqrt{3}}\sin A_1 \sin B_1 \sin C_1. \qquad (3)
\end{aligned}$$

- Biến đổi vế trái của $(1)$:
$$\begin{aligned}
\cos A_1 + \cos\frac{B - C}{2} &= \cos\frac{B + C}{2} + \cos\frac{B - C}{2} \\
&= 2\cos\frac{B}{2}\cos\frac{C}{2} = 2\sin\frac{C + A}{2}\sin\frac{A + B}{2} \\
&= 2\sin B_1 \sin C_1. \qquad (4)
\end{aligned}$$

Lúc đó từ $(3)$ và $(4)$ cùng các đẳng thức tương tự $(4)$ ta chuyển bài toán 1 về bài toán 4 tương đương.

**Bài toán 4.** *Cho tam giác nhọn $A_1B_1C_1$, chứng minh rằng:*
$$2(\sin A_1\sin B_1 + \sin B_1\sin C_1 + \sin C_1\sin A_1) \ge \cos A_1 + \cos B_1 + \cos C_1 + \frac{8}{\sqrt{3}}\sin A_1\sin B_1\sin C_1. \qquad (5)$$

Kí hiệu các cạnh của $\triangle A_1B_1C_1$ là $a, b, c$. Gọi $S, R$ và $r$ lần lượt là diện tích, bán kính đường tròn ngoại tiếp và nội tiếp của $\triangle A_1B_1C_1$. Nhân hai vế của $(5)$ với $2R^2$, áp dụng định lí hàm số sin và các công thức:
$$S = 2R^2\sin A\sin B\sin C, \qquad \cos A + \cos B + \cos C = 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = 1 + \frac{r}{R}$$
thì bài toán 4 tương đương với bài toán 5:

**Bài toán 5.** *Cho tam giác nhọn $A_1B_1C_1$, chứng minh rằng:*
$$ab + bc + ca \ge 2R^2 + 2Rr + \frac{8S}{\sqrt{3}}. \qquad (6)$$

*Giải.* Để chứng minh $(6)$ ta sử dụng các công thức đã biết sau:
$$2(ab + bc + ca) = a^2 + b^2 + c^2 + 4r(r + 4R) \qquad (7)$$
$$R \ge 2r \qquad (8)$$
$$9R^2 \ge a^2 + b^2 + c^2 \qquad (9)$$
$$a^2 + b^2 + c^2 \ge 4(R + r)^2 \quad \text{nếu } \triangle ABC \text{ nhọn} \qquad (10)$$
Đẳng thức xảy ra ở mỗi BĐT $(8)$, $(9)$, $(10)$ khi tam giác là đều.

Từ $(7)$ và $(10)$ suy ra:
$$ab + bc + ca \ge 2R^2 + 12Rr + 4r^2. \qquad (11)$$
Nếu chứng minh được:
$$2R^2 + 12Rr + 4r^2 \ge 2R^2 + 2Rr + \frac{8S}{\sqrt{3}} \qquad (12)$$
thì từ $(11)$, $(12)$ suy ra $(6)$ đúng. Ta có:
$$(12) \iff 10Rr + 4r^2 \ge \frac{8pr}{\sqrt{3}} \iff 5R + 2r \ge \frac{4p}{\sqrt{3}}. \qquad (13)$$

Ta đi chứng minh $(13)$ có sử dụng $(7)$, $(8)$, $(9)$ như sau:
$$\begin{aligned}
16p^2 &= 4(a^2 + b^2 + c^2 + 2ab + 2bc + 2ca) \\
&= 4\left[2(a^2 + b^2 + c^2) + 2(ab + bc + ca) - (a^2 + b^2 + c^2)\right] \\
&\le 4\left[18R^2 + 4r(r + 4R)\right] \\
&= 3(25R^2 + 20Rr + 4r^2) - (3R^2 - 4Rr - 4r^2) \\
&= 3(5R + 2r)^2 - (R - 2r)(3R + 2r) \\
&\le 3(5R + 2r)^2.
\end{aligned}$$
Từ đó suy ra $(13)$ đúng $\implies (12)$ đúng $\implies (6)$ đúng.

### Các bài toán mở rộng

Phương pháp chuyển việc xét tam giác $ABC$ sang xét tam giác $A_1B_1C_1$ có ba góc nhọn có thể áp dụng để giải nhiều bài toán khác, chẳng hạn như các bài toán sau.

**Bài toán 6.** *Cho tam giác $ABC$ với các đường phân giác trong $AA', BB', CC'$. Chứng minh rằng:*
$$A'B' + B'C' + C'A' \ge 3\sqrt{3}\,r.$$

**Bài toán 7.** *Cho tam giác $ABC$ với $I$ là tâm đường tròn nội tiếp. $IA, IB, IC$ cắt đường tròn ngoại tiếp $\triangle ABC$ lần nữa tại các điểm $A_1, B_1, C_1$ tương ứng. Chứng minh rằng:*
$$IA_1 + IB_1 + IC_1 \ge 2R + \frac{IA + IB + IC}{3}.$$
