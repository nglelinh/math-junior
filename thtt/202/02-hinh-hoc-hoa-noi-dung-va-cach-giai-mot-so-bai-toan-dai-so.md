---
layout: thtt_article
title: "Hình học hóa nội dung và cách giải một số bài toán đại số"
slug: "02-hinh-hoc-hoa-noi-dung-va-cach-giai-mot-so-bai-toan-dai-so"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phạm Bảo"
issue: 202
month: "4"
year: 1994
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/202/02-hinh-hoc-hoa-noi-dung-va-cach-giai-mot-so-bai-toan-dai-so/
---

Trong hình học, các tính chất định lượng của một hình thường được thể hiện bằng các hệ thức. Chẳng hạn, như các công thức để tính cạnh và diện tích của một tam giác:
$$a^2 = b^2 + c^2 - 2bc\cos A,$$
$$S = \frac{1}{2}bc\sin A = \sqrt{p(p-a)(p-b)(p-c)}, \quad \text{v.v...}$$

Nếu sử dụng phương pháp tọa độ để nghiên cứu thì các khái niệm như điểm, đường thẳng, đường tròn, mặt phẳng, mặt cầu... đều được thể hiện bằng phương trình. Trong hệ tọa độ Đề-các của không gian hai chiều, một điểm được biểu diễn bằng một cặp số sắp thứ tự $(x, y)$, đường thẳng là một tập hợp điểm biểu diễn bởi một phương trình dạng $ax + by + c = 0$, đường tròn là một tập hợp điểm biểu diễn bởi một phương trình dạng $(x - a)^2 + (y - b)^2 = R^2$... Trong không gian 3 chiều, một điểm được biểu diễn bằng một bộ 3 số sắp thứ tự $(x, y, z)$. Đường thẳng là $\{(x, y, z)\}$ mà
$$\frac{x - x_0}{a} = \frac{y - y_0}{b} = \frac{z - z_0}{c},$$
mặt phẳng là $\{(x, y, z)\}$ mà $Ax + By + Cz + D = 0$ hoặc mặt cầu là $\{(x, y, z)\}$ mà $(x - x_0)^2 + (y - y_0)^2 + (z - z_0)^2 = R^2$.

Do đó, với một số bài toán đại số, tùy theo các dữ kiện nếu ta "liên tưởng" để nhận ra các đặc điểm hình học của nó, có thể ta sẽ tìm được những cách giải ngắn gọn, độc đáo. Sau đây là một số ví dụ.

### Ví dụ 1

*Cho $0 < x, y, z < 1$. Chứng minh bất đẳng thức:*
$$x(1 - y) + y(1 - z) + z(1 - x) < 1 \tag{2}$$

**Giải:** Mỗi tích ở vế trái của $(2)$ có thể xem là tích hai cạnh của một tam giác và vì sự như nhau nên ta hãy lấy một tam giác đều $ABC$ có cạnh bằng $1$. Trên các cạnh $AB, BC$ và $CA$ lần lượt lấy các điểm $M, N$ và $P$ sao cho $AM = x$, $BN = z$, $CP = y$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-02-hinh-hoc-hoa-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác đều ABC cạnh 1 với các điểm M, N, P trên ba cạnh">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có bất đẳng thức diện tích:
$$S_{\triangle AMP} + S_{\triangle MBN} + S_{\triangle NCP} < S_{\triangle ABC}$$
hay
$$\frac{1}{2}x(1 - y)\sin 60^\circ + \frac{1}{2}z(1 - x)\sin 60^\circ + \frac{1}{2}y(1 - z)\sin 60^\circ < \frac{1}{2}\cdot 1^2\sin 60^\circ.$$

Vậy $x(1 - y) + z(1 - x) + y(1 - z) < 1$.

### Ví dụ 2

*Chứng minh rằng với mọi giá trị của $x, y$ ta đều có:*
$$\sqrt{4\cos^2 x\cos^2 y + \sin^2(x - y)} + \sqrt{4\sin^2 x\sin^2 y + \sin^2(x - y)} \ge 2$$
*(Đề thi tuyển sinh vào đại học, số 45)*

**Giải:** Các căn thức trên gợi cho ta nghĩ ngay đến công thức độ dài của một đoạn thẳng. Trong mặt phẳng tọa độ $Oxy$ lấy các điểm $M(2\cos x\cos y,\, \sin(x - y))$ và $N(2\sin x\sin y,\, \sin(x - y))$; ta có:
$$OM = \sqrt{4\cos^2 x\cos^2 y + \sin^2(x - y)},$$
$$ON = \sqrt{4\sin^2 x\sin^2 y + \sin^2(x - y)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-03-hinh-hoc-hoa-h2.svg' | relative_url }}" alt="Hình 2 — Hình bình hành ONPM trong hệ trục tọa độ Oxy">
  <figcaption>Hình 2</figcaption>
</figure>

Dựng hình bình hành $ONPM$ (xem Hình 2). Ta có:
$$OM + ON = OM + PM \ge OP.$$

Cũng dễ thấy $P$ có tọa độ là $(2(\cos x\cos y + \sin x\sin y),\, 2\sin(x - y)) = (2\cos(x - y),\, 2\sin(x - y))$; do đó:
$$\sqrt{4\cos^2 x\cos^2 y + \sin^2(x - y)} + \sqrt{4\sin^2 x\sin^2 y + \sin^2(x - y)} \ge \sqrt{4\cos^2(x - y) + 4\sin^2(x - y)} = 2.$$

### Ví dụ 3

*Cho 3 số $x, y, z > 0$ thỏa mãn hệ thức:*
$$xyz(x + y + z) = 1 \tag{3}$$
*Tìm giá trị nhỏ nhất của $(x + y)(x + z)$.*

**Giải:** Hệ thức $(3)$ là tích của 4 số gợi cho ta "liên tưởng" đến công thức Hê-rông $S = \sqrt{p(p - a)(p - b)(p - c)}$. Nếu đặt $x = p - a$, $y = p - b$, $z = p - c$ thì $x + y + z = p$ và $S^2 = xyz(x + y + z) = 1$, suy ra $S = 1$.

Trên Hình 3, các số $x, y, z$ là độ dài các tiếp tuyến kẻ từ đỉnh của tam giác đến đường tròn nội tiếp. Cạnh $AB = x + y$, $AC = x + z$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-04-hinh-hoc-hoa-h3.svg' | relative_url }}" alt="Hình 3 — Tam giác ABC ngoại tiếp đường tròn tại K, E, F với các tiếp tuyến x, y, z">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có:
$$S_{\triangle ABC} = \frac{1}{2}AB\cdot AC\sin A \le \frac{1}{2}AB\cdot AC$$
nên
$$AB\cdot AC = (x + y)(x + z) \ge 2S_{\triangle ABC} = 2.$$

Vậy $\min\big[(x + y)(x + z)\big] = 2$ (đạt được khi $\triangle ABC$ vuông tại $A$).

### Ví dụ 4

*Tìm giá trị nhỏ nhất của:*
$$F = \sqrt{2x^2 - 2x + 1} + \sqrt{2x^2 + (\sqrt{3} + 1)x + 1} + \sqrt{2x^2 - (\sqrt{3} - 1)x + 1}$$

**Giải:** Tương tự như Ví dụ 2, ta viết lại:
$$F = \sqrt{x^2 + (x - 1)^2} + \sqrt{\left(x + \frac{1}{2}\right)^2 + \left(x + \frac{\sqrt{3}}{2}\right)^2} + \sqrt{\left(x + \frac{1}{2}\right)^2 + \left(x - \frac{\sqrt{3}}{2}\right)^2}.$$

Trong mặt phẳng tọa độ $Oxy$ lấy các điểm $M(x,\, y = x)$, $A(0,\, 1)$, $B\!\left(-\dfrac{\sqrt{3}}{2},\, -\dfrac{1}{2}\right)$, $C\!\left(\dfrac{\sqrt{3}}{2},\, -\dfrac{1}{2}\right)$; ta có:
$$F = MA + MB + MC.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-05-hinh-hoc-hoa-h4.svg' | relative_url }}" alt="Hình 4 — Tam giác đều ABC và điểm M(x, x) trên hệ trục Oxy">
  <figcaption>Hình 4</figcaption>
</figure>

Cũng dễ thấy tam giác $ABC$ đều và $F$ nhỏ nhất khi $M$ trùng với gốc $O$ (tâm của $\triangle ABC$), và $\min F = 3$ khi $x = 0$ (xem Hình 4).

### Ví dụ 5

*Chứng minh rằng nếu $x^2 + y^2 = u^2 + v^2 = 1 \;(5_1)$ và $xu + yv = 0 \;(5_2)$ thì $x^2 + u^2 = y^2 + v^2 = 1$ và $xy + uv = 0$.*

**Giải:** Trong mặt phẳng tọa độ $Oxy$, phương trình $x^2 + y^2 = 1$ là phương trình đường tròn có tâm $O(0, 0)$ bán kính bằng $1$. Nhưng đồng nhất mặt phẳng tọa độ $Oxy$ với mặt phẳng tọa độ $Ouv$ thì đường tròn đó cũng là đường tròn có phương trình là $u^2 + v^2 = 1$. Trên đường tròn đó lấy hai điểm $M(x, y)$, $N(u, v)$ và xét hai vectơ $\overrightarrow{OM}(x, y)$, $\overrightarrow{ON}(u, v)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-06-hinh-hoc-hoa-h5.svg' | relative_url }}" alt="Hình 5 — Đường tròn đơn vị với hai vectơ vuông góc OM và ON">
  <figcaption>Hình 5</figcaption>
</figure>

Từ $(5_2)$ cho ta $xu + yv = \overrightarrow{OM}\cdot\overrightarrow{ON} = 0$ nên $\overrightarrow{OM} \perp \overrightarrow{ON}$. Thành thử, nếu $M$ thuộc cung vuông $I$ thì $N$ hoặc nằm trong cung vuông $II$, hoặc nằm trong cung vuông $IV$. Nhưng dù trong cung vuông nào ta cũng có $|x| = |v|$ và nếu $x, v$ cùng dấu thì $u, y$ trái dấu ($|u| = |y|$), hoặc $x, v$ trái dấu thì $u, y$ cùng dấu.

Sau đó bình phương 2 vế các đẳng thức trên ta có:
$$\begin{cases} x^2 = v^2 \\ u^2 = y^2 \end{cases} \Rightarrow x^2 + u^2 = v^2 + y^2 = 1$$
và từ $xu + yv = 0$, nếu thay $u = -y, v = x$ (hoặc $u = y, v = -x$) ta có $xy + uv = 0$.

---

Từ các ví dụ trên ta nhận thấy các bài toán đó thực chất là những bài toán hình học nhưng được phát biểu bằng "ngôn ngữ đại số", nên khi giải phải cố nhận ra cái "hồn hình học" của nó để từ đó vận dụng các kiến thức hình học mà tìm ra những lời giải ngắn gọn, "tường minh".

### Một số đề toán để các bạn luyện tập

1. Tìm giá trị nhỏ nhất của hàm số:
   $$y = \sqrt{x^2 - x + 1} + \sqrt{x^2 - \sqrt{3}x + 1}.$$
   *Đáp số:* $y = 2$.

2. Cho $a + b + c = 2$ và $ax + by + cz = 6$, tìm giá trị nhỏ nhất của:
   $$P = \sqrt{16a^2 + a^2x^2} + \sqrt{16b^2 + b^2y^2} + \sqrt{16c^2 + c^2z^2}.$$
   *Đáp số:* $P = 10$.

3. Cho 3 số dương $x, y, z$ thỏa mãn hệ:
   $$\begin{cases} x^2 + xy + y^2 = a^2 \\ y^2 + yz + z^2 = b^2 \\ z^2 + zx + x^2 = c^2 \end{cases}$$
   Tính $xy + yz + zx$.
   *Đáp số:* $\dfrac{4}{\sqrt{3}}\,S_{\triangle ABC}$.

4. Giả sử $\rho(x, y) = \dfrac{|x - y|}{\sqrt{1 + x^2}\cdot\sqrt{1 + y^2}}$. Chứng minh rằng với mọi $a, b, c$ ta có:
   $$\rho(a, c) \le \rho(a, b) + \rho(b, c).$$

5. Chứng minh rằng với mọi $a, b, c, x, y, z$ ta có:
   $$ax + by + cz + \sqrt{(a^2 + b^2 + c^2)(x^2 + y^2 + z^2)} \ge \frac{2}{3}(a + b + c)(x + y + z).$$
   *Hướng dẫn:* Dùng tích vô hướng.
