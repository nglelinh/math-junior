---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 53 & Đề bài toán 55"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-53"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Xá, Lê Mai & Đoàn Cát Nhơn"
issue: 533
month: 11
year: 2021
magazine_pages: "41–43"
pages: "41–43"
lang: vi
permalink: /thtt/533/10-nhieu-cach-giai-cho-mot-bai-toan-53/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 53

**Bài toán 53.** *Cho ba số thực dương $x, y, z$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{x^2 + y^2 + z^2}{xy + 2yz + zx}.$$

### Các hướng phân tích

**Phân tích 1.** Ta thấy vai trò của $y, z$ bình đẳng và khác vai trò của $x$, nên ta dự đoán $P$ đạt giá trị nhỏ nhất khi $y = z = tx\ (t > 0)$. Khi đó
$$P = \frac{x^2 + y^2 + z^2}{xy + 2yz + zx} = \frac{x^2(1 + 2t^2)}{x^2(2t^2 + 2t)} = \frac{2t^2 + 1}{2t^2 + 2t}.$$
Suy ra $(2t^2 + 2t)P = 2t^2 + 1 \Leftrightarrow (2P - 2)t^2 + 2Pt - 1 = 0\ (1)$.
Nếu $P = 1$ thì $(1)$ có nghiệm $t = \dfrac{1}{2}$. Nếu $P \ne 1$ thì $(1)$ có nghiệm khi $\Delta' = P^2 + 2P - 2 \ge 0 \Leftrightarrow P \ge \sqrt{3} - 1$ hoặc $P \le -\sqrt{3} - 1$. Nhưng $P > 0$ nên ta dự đoán $\min P = \sqrt{3} - 1$.

**Phân tích 2.** Giả sử $\min P = m$, tức là $\dfrac{x^2 + y^2 + z^2}{xy + 2yz + zx} \ge m\ (2),\ \forall x, y, z > 0$. Ta biến đổi:
$$(2) \Leftrightarrow x^2 + y^2 + z^2 - mxy - 2myz - mzx \ge 0 \Leftrightarrow \left(x - \frac{m}{2}(y + z)\right)^2 + \left(1 - \frac{m^2}{4}\right)y^2 - 2\left(m + \frac{m^2}{4}\right)yz + \left(1 - \frac{m^2}{4}\right)z^2 \ge 0.$$
Ta sẽ tìm $m$ để $\left(1 - \dfrac{m^2}{4}\right)y^2 - 2\left(m + \dfrac{m^2}{4}\right)yz + \left(1 - \dfrac{m^2}{4}\right)z^2$ trở thành bình phương của một biểu thức, muốn vậy chọn $m$ sao cho $m + \dfrac{m^2}{4} = 1 - \dfrac{m^2}{4} > 0 \Leftrightarrow m = -1 \pm \sqrt{3}$. Vì $P > 0$ nên $m > 0$, dự đoán $\min P = \sqrt{3} - 1$.

**Phân tích 3.** Áp dụng BĐT $a^2 + b^2 \ge 2ab,\ \forall a, b \in \mathbb{R}$, ta có:
$$2t(xy + 2yz + zx) = 2(tx)y + 2t \cdot 2yz + 2z(tx) \le (t^2 x^2 + y^2) + 2t(y^2 + z^2) + (z^2 + t^2 x^2) = 2t^2 x^2 + (2t + 1)y^2 + (2t + 1)z^2.$$
Chọn $t > 0$ sao cho $2t^2 = 2t + 1 \Leftrightarrow t = \dfrac{1 + \sqrt{3}}{2}$. Do đó $2t(xy + 2yz + zx) \le 2t^2(x^2 + y^2 + z^2)$, suy ra $P \ge \dfrac{1}{t} = \sqrt{3} - 1$.

**Phân tích 4.** Với $0 < t < 1$, áp dụng BĐT Cauchy: $x^2 + 2ty^2 \ge 2\sqrt{2t}\,xy;\ x^2 + 2tz^2 \ge 2\sqrt{2t}\,xz;\ 2(1 - t)(y^2 + z^2) \ge 4(1 - t)yz$
$$\Rightarrow x^2 + y^2 + z^2 \ge \sqrt{2t}\,xy + 2(1 - t)yz + \sqrt{2t}\,zx \quad (3).$$
Chọn $t \in (0; 1)$ sao cho $\sqrt{2t} = 1 - t$ và được $t = 2 - \sqrt{3}$.

**Phân tích 5.** Rõ ràng $P$ là biểu thức thuần nhất đối với $x, y, z$. Do đó xét $x, y, z > 0$ thỏa mãn $xy + 2yz + zx = 1$, khi đó $P = x^2 + y^2 + z^2$. Đặt $t = y + z > 0 \Rightarrow 2yz = 1 - xt$. Vì $(y + z)^2 \ge 4yz \Rightarrow t^2 \ge 2 - 2xt \Rightarrow x \ge \dfrac{2 - t^2}{2t}$. Ta có:
$$P = x^2 + (y + z)^2 - 2yz = x^2 + t^2 - 1 + xt \ge \left(\frac{2 - t^2}{2t}\right)^2 + t^2 - 1 + \frac{2 - t^2}{2} = \frac{3}{4}t^2 + \frac{1}{t^2} - 1 \ge \sqrt{3} - 1.$$

### Các lời giải

**Lời giải 1.** Do $x, y, z > 0$, ta thấy $P = \dfrac{x^2 + y^2 + z^2}{xy + 2yz + zx} \ge \sqrt{3} - 1$ tương đương với
$$x^2 - (\sqrt{3} - 1)(y + z)x + \bigl(y^2 + z^2 - 2(\sqrt{3} - 1)yz\bigr) \ge 0.$$
Xét tam thức bậc hai ẩn $x$ (coi $y, z$ là tham số): $f(x) = x^2 - (\sqrt{3} - 1)(y + z)x + \bigl(y^2 + z^2 - 2(\sqrt{3} - 1)yz\bigr)$ có biệt thức
$$\Delta_x = (\sqrt{3} - 1)^2(y + z)^2 - 4\bigl(y^2 + z^2 - 2(\sqrt{3} - 1)yz\bigr) = -2\sqrt{3}(y - z)^2 \le 0, \quad \forall y, z > 0,$$
nên $f(x) \ge 0,\ \forall x \in \mathbb{R}$. Vì thế $P \ge \sqrt{3} - 1$ với mọi $x, y, z > 0$. Đẳng thức xảy ra khi $\begin{cases} y = z > 0 \\ x = \dfrac{1}{2}(\sqrt{3} - 1)(y + z) \end{cases} \Leftrightarrow y = z = \dfrac{x}{\sqrt{3} - 1} > 0$.

**Lời giải 2.** Với mọi số thực $x, y, z$ ta có:
$$\left(x - \frac{\sqrt{3} - 1}{2}(y + z)\right)^2 + \frac{\sqrt{3}}{2}(y - z)^2 \ge 0 \quad (4),\ \forall x, y, z \in \mathbb{R}$$
$$\Leftrightarrow x^2 - (\sqrt{3} - 1)(xy + xz) + \left(1 - \frac{\sqrt{3}}{2}\right)(y^2 + 2yz + z^2) + \frac{\sqrt{3}}{2}(y^2 - 2yz + z^2) \ge 0$$
$$\Leftrightarrow x^2 + y^2 + z^2 \ge (\sqrt{3} - 1)(xy + 2yz + zx) \quad (5),\ \forall x, y, z \in \mathbb{R}.$$
Với $x, y, z > 0$ thì từ $(5)$ ta có $P \ge \sqrt{3} - 1$. Đẳng thức xảy ra khi $y = z = \dfrac{x}{\sqrt{3} - 1} > 0$.

**Lời giải 3.** Áp dụng BĐT $a^2 + b^2 \ge 2ab,\ \forall a, b \in \mathbb{R}$, ta có:
$$\begin{aligned}
(1 + \sqrt{3})(xy + 2yz + zx) &= 2\left(\frac{1 + \sqrt{3}}{2}x\right)y + (1 + \sqrt{3}) \cdot 2yz + 2z\left(\frac{1 + \sqrt{3}}{2}x\right) \\
&\le \left(\frac{2 + \sqrt{3}}{2}x^2 + y^2\right) + (1 + \sqrt{3})(y^2 + z^2) + \left(z^2 + \frac{2 + \sqrt{3}}{2}x^2\right) \\
&= (2 + \sqrt{3})(x^2 + y^2 + z^2).
\end{aligned}$$
Như vậy $P \ge \dfrac{1 + \sqrt{3}}{2 + \sqrt{3}} = \sqrt{3} - 1$. Đẳng thức xảy ra khi $\dfrac{2 + \sqrt{3}}{2}x^2 = y^2 = z^2,\ x, y, z > 0 \Leftrightarrow y = z = \dfrac{x}{\sqrt{3} - 1} > 0$.

**Lời giải 4.** Áp dụng BĐT Cauchy:
$$\begin{aligned}
x^2 + 2(2 - \sqrt{3})y^2 &\ge 2\sqrt{2(2 - \sqrt{3})}\,xy, \\
x^2 + 2(2 - \sqrt{3})z^2 &\ge 2\sqrt{2(2 - \sqrt{3})}\,xz, \\
2(\sqrt{3} - 1)(y^2 + z^2) &\ge 4(\sqrt{3} - 1)yz.
\end{aligned}$$
Cộng vế với vế và chia cho $2$: $x^2 + y^2 + z^2 \ge (\sqrt{3} - 1)(xy + 2yz + zx) \Rightarrow P \ge \sqrt{3} - 1$. Đẳng thức xảy ra khi $y = z = \dfrac{x}{\sqrt{3} - 1} > 0$.

**Lời giải 5.** Rõ ràng $P$ là biểu thức thuần nhất đối với $x, y, z$. Xét $x, y, z > 0$ thỏa mãn $xy + 2yz + zx = 1$, khi đó $P = x^2 + y^2 + z^2$. Đặt $t = y + z > 0 \Rightarrow 2yz = 1 - xt$. Vì $(y + z)^2 \ge 4yz \Rightarrow t^2 \ge 2 - 2xt \Rightarrow x \ge \dfrac{2 - t^2}{2t}$. Ta có:
$$P = x^2 + (y + z)^2 - 2yz = x^2 + t^2 - 1 + xt \ge \left(\frac{2 - t^2}{2t}\right)^2 + t^2 - 1 + \frac{2 - t^2}{2} = \frac{3}{4}t^2 + \frac{1}{t^2} - 1 \ge \sqrt{3} - 1.$$
Đẳng thức xảy ra khi $\begin{cases} x = \dfrac{2 - t^2}{2t} \\ y = z = \dfrac{t}{2} \\ t = \sqrt[4]{\dfrac{4}{3}} \end{cases} \Leftrightarrow y = z = \dfrac{x}{\sqrt{3} - 1} = \dfrac{1}{2}\sqrt[4]{\dfrac{4}{3}}$. Vì $P$ thuần nhất nên với mọi $x, y, z > 0$, $\min P = \sqrt{3} - 1$ đạt được khi $y = z = \dfrac{x}{\sqrt{3} - 1} > 0$.

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*

**Nhận xét.** Kỳ này Tạp chí TH&TT xin hoan nghênh hai bạn: *Nguyễn Hùng Cường* (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) và *Trương Quang An* (phường Chánh Lộ, TX. Quảng Ngãi, Quảng Ngãi) cũng đóng góp một số cách giải tương tự như các cách trong bài viết của bạn Nguyễn Văn Xá. — *Lê Mai (Hà Nội)*

## Đề bài toán 55

*Mời các bạn gửi lời giải BÀI TOÁN 55 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.12.2021.*

**Bài toán 55.** Giải phương trình
$$4x^2 - 6x - 1 + x\sqrt{2x^2 + 6x + 1} = 0.$$

*Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*
