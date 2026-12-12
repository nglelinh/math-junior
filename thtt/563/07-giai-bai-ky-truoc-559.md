---
layout: thtt_article
title: "Giải bài kỳ trước (Số 559)"
slug: "07-giai-bai-ky-truoc-559"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 563
month: 5
year: 2024
magazine_pages: "25–34"
pages: "25–34"
lang: vi
permalink: /thtt/563/07-giai-bai-ky-truoc-559/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/559
*Tìm tất cả các số nguyên tố $p, q$ sao cho $p^{q^2} + 1$ cũng là số nguyên tố.*

**Lời giải.** Với $p, q$ là các số nguyên tố thì $p \ge 2$ và $q \ge 2$, do đó $p^{q^2} + 1 > 4 + 1 = 5$. Do $p^{q^2} + 1 > 5$ nên số nguyên tố $p^{q^2} + 1$ là số lẻ, do đó $p^{q^2}$ là số chẵn, suy ra $p$ là số chẵn, mà $p$ là số nguyên tố nên $p = 2$.

Với $p = 2$ và $q = 2$ thì $p^{q^2} + 1 = 2^{2^2} + 1 = 16 + 1 = 17$ là số nguyên tố.

Với $p = 2$ và số nguyên tố $q \ge 3$ thì $q$ là số lẻ, suy ra $q^2 \ge 9$ cũng là số lẻ. Đặt $q^2 = 2m + 1$ với số nguyên $m > 3$. Từ đó:
$$2^{q^2} + 1 = 2^{2m+1} + 1 = 2 \cdot 4^m + 1.$$
Tích của hai số $(3k + 1)(3h + 1) = 3(kh + k + h) + 1$ với các số nguyên dương $k, h$ lại có dạng $3a + 1$ với số nguyên dương $a = kh + k + h$. Với số nguyên dương $m$ tùy ý thì số $4^m = (3 + 1)^m$ là tích của các số dạng $3a + 1$ nên lại có dạng $3b + 1$ với số nguyên dương $b > 1$. Từ đó:
$$2 \cdot 4^m + 1 = 2(3b + 1) + 1 = 3(2b + 1)$$
chia hết cho $3$ với thừa số $2b + 1 > 2$, suy ra $2 \cdot 4^m + 1$ là hợp số. Vậy chỉ có $p = 2$ và $q = 2$ thì $p^{q^2} + 1 = 17$ là số nguyên tố.

*Nhận xét:* Một vài bạn chứng minh được $2^{q^2} + 1$ chia hết cho $3$ nhưng quên chỉ ra rằng số đó phải lớn hơn $3$ thì mới là hợp số. *(Tuyên dương các bạn có lời giải đúng ở Vĩnh Phúc, Hà Nội, Nghệ An và Cộng hòa Áo.)* — **Nguyễn Việt Hải**

### Bài T2/559
*Cho tam giác $ABC$ có độ dài các đường cao vẽ từ $A, B, C$ lần lượt là $6\,\text{cm}, 7{,}5\,\text{cm}, 10\,\text{cm}$. Hãy tính chu vi tam giác $ABC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ Bài T2/559: Tam giác vuông ABC với các đường cao 6 cm, 7,5 cm, 10 cm">
</figure>

Từ công thức tính diện tích tam giác:
$$2S_{ABC} = 6 \times BC = 7{,}5 \times AC = 10 \times AB,$$
suy ra:
$$\frac{BC}{5} = \frac{AC}{4} = \frac{AB}{3} \Rightarrow \frac{BC^2}{5^2} = \frac{AC^2 + AB^2}{4^2 + 3^2} \Rightarrow BC^2 = AC^2 + AB^2.$$
Theo định lý Pythagore đảo ta có tam giác $ABC$ vuông tại $A$. Do đó $AB = 7{,}5\,\text{cm}$; $AC = 10\,\text{cm}$. Vì vậy $BC = \dfrac{2S_{ABC} }{6} = \dfrac{7{,}5 \times 10}{6} = 12{,}5\,(\text{cm})$.

Chu vi tam giác $ABC$ bằng: $7{,}5 + 10 + 12{,}5 = 30\,(\text{cm})$.

*Nhận xét:* Tất cả các bài gửi về đều trình bày tương tự cách giải trên. *(Tuyên dương các bạn ở Hà Nội, Vĩnh Phúc, Phú Thọ, Hải Phòng, TP. Hồ Chí Minh, Cộng hòa Áo.)* — **Hồ Hải**

### Bài T3/559
*Chứng minh rằng $P = \sqrt{1\sqrt{2\sqrt{3\sqrt{\dots\sqrt{n} } } } }$ luôn là số vô tỷ với mọi số tự nhiên $n$ lớn hơn $1$.*

**Lời giải.** Trước hết, ta chứng minh bổ đề sau: *Cho số tự nhiên $n$ thỏa mãn $\sqrt{n}$ là số hữu tỉ thì $n$ là số chính phương.*

Thật vậy, đặt $\sqrt{n} = \dfrac{a}{b}$ với $a \in \mathbb{N}, b \in \mathbb{N}^*, (a, b) = 1$. Khi đó $n = \dfrac{a^2}{b^2}$, suy ra $a^2 \mathrel{\vdots} b^2$, nên $a \mathrel{\vdots} b$, mà $(a, b) = 1$ nên $b = 1$. Do đó $n = a^2$ hay $n$ là số chính phương (bổ đề được chứng minh).

Quay lại bài toán. Giả sử tồn tại số tự nhiên $n$ lớn hơn $1$ để $P$ là số hữu tỉ. Ta có:
$$P^{2^{n-1} } = 1^{2^{n-2} } \cdot 2^{2^{n-3} } \cdot 3^{2^{n-4} } \cdots (n - 1)\sqrt{n} \quad (1);$$
$$P^{2^{n-2} } = 1^{2^{n-3} } \cdot 2^{2^{n-4} } \cdot 3^{2^{n-5} } \cdots (n - 2)\sqrt{(n - 1)\sqrt{n} } \quad (2).$$
Từ (1) và do $P$ là số hữu tỉ, suy ra $\sqrt{n}$ là số hữu tỉ. Áp dụng bổ đề suy ra $n$ là số chính phương. Đặt $n = a^2$ ($a \in \mathbb{N}$). Từ (2) và do $P$ là số hữu tỉ, suy ra $\sqrt{(n - 1)\sqrt{n} } = \sqrt{(a^2 - 1)a}$ là số hữu tỉ. Áp dụng bổ đề suy ra $(a^2 - 1)a$ là số chính phương. Đặt $(a^2 - 1)a = b^2$ ($b \in \mathbb{N}$). Mà $(a^2 - 1)$ và $a$ nguyên tố cùng nhau, suy ra $(a^2 - 1)$ và $a$ đều là các số chính phương. Đặt $a^2 - 1 = c^2$ ($a > c$, $a$ và $c$ là các số tự nhiên), ta có $(a - c)(a + c) = 1$, suy ra $a - c = a + c = 1$, tìm được $a = 1$ và $c = 0$, dẫn đến $n = 1$ (mâu thuẫn với $n > 1$).

Vậy không tồn tại số tự nhiên $n > 1$ để $P$ là số hữu tỉ. Tức là $P$ là số vô tỉ với mọi số tự nhiên $n > 1$.

*Nhận xét:* Tuyên dương các bạn Nguyễn Thành Nam, Nguyễn Kim Thành (Hà Nội), Trần Duy Đức (Vĩnh Phúc). — **Phạm Thị Bạch Ngọc**

### Bài T4/559
*Cho $P$ là điểm nằm trong tam giác $ABC$. Các đường thẳng $AP, BP, CP$ cắt các cạnh $BC, CA, AB$ tương ứng tại $A', B', C'$. Tìm vị trí của điểm $P$ sao cho*
$$\frac{PA}{PA'} + \frac{PB}{PB'} + \frac{PC}{PC'} = 4\left(\frac{PA'}{PA} + \frac{PB'}{PB} + \frac{PC'}{PC}\right).$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ Bài T4/559: Điểm P trong tam giác ABC">
</figure>

Kí hiệu $S_{XYZ}$ là diện tích của tam giác $XYZ$. Đặt $x, y, z$ lần lượt là diện tích các tam giác $PBC, PCA, PAB$ ($x, y, z$ dương). Ta có:
$$\frac{PA}{PA'} = \frac{S_{PAB} }{S_{PA'B} } = \frac{S_{PAC} }{S_{PA'C} } = \frac{y + z}{x}.$$
Tương tự, $\dfrac{PB}{PB'} = \dfrac{z + x}{y}$; $\dfrac{PC}{PC'} = \dfrac{x + y}{z}$. Từ đó, yêu cầu bài toán trở thành: Tìm vị trí của điểm $P$ để
$$\frac{y + z}{x} + \frac{z + x}{y} + \frac{x + y}{z} = 4\left(\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y}\right)$$
$$\Leftrightarrow x\left(\frac{1}{y} + \frac{1}{z} - \frac{4}{y + z}\right) + y\left(\frac{1}{z} + \frac{1}{x} - \frac{4}{z + x}\right) + z\left(\frac{1}{x} + \frac{1}{y} - \frac{4}{x + y}\right) = 0$$
$$\Leftrightarrow \frac{x(y - z)^2}{yz(y + z)} + \frac{y(z - x)^2}{zx(z + x)} + \frac{z(x - y)^2}{xy(x + y)} = 0.$$
Đẳng thức sau cùng xảy ra khi và chỉ khi $x = y = z$, tức $P$ phải là trọng tâm tam giác $ABC$.

*Nhận xét:* Chỉ có bạn Lê Tuấn Hiệp (8C, THCS Đoàn Thị Điểm, Hưng Yên) cho lời giải đúng. — **Nguyễn Thanh Hồng**

### Bài T5/559
*Giải phương trình $3(2x^2 + 1) = 5\sqrt{8x^3 + 1}$.*

**Lời giải.** Điều kiện: $8x^3 + 1 \ge 0 \Leftrightarrow x \ge -\dfrac{1}{2}$. Phương trình tương đương với:
$$9(2x^2 + 1)^2 = 25(8x^3 + 1) \Leftrightarrow 9(4x^4 + 4x^2 + 1) = 200x^3 + 25$$
$$\Leftrightarrow 9x^4 - 50x^3 + 9x^2 - 4 = 0 \Leftrightarrow 9(x^4 - 5x^3 - 2x^2) - (5x^3 - 27x^2 + 4) = 0$$
$$\Leftrightarrow (x^2 - 5x - 2)(9x^2 - 5x + 2) = 0 \Leftrightarrow \left[\begin{array}{l} x^2 - 5x - 2 = 0 \\ 9x^2 - 5x + 2 = 0 \end{array}\right.$$
- Với $x^2 - 5x - 2 = 0 \Leftrightarrow x = \dfrac{5 \pm \sqrt{33} }{2} > -\dfrac{1}{2}$ (thỏa mãn điều kiện).
- Với $9x^2 - 5x + 2 = 0$: $\Delta = -47 < 0$, phương trình vô nghiệm.

Vậy phương trình đã cho có tập nghiệm là $\left\{\dfrac{5 - \sqrt{33} }{2};\, \dfrac{5 + \sqrt{33} }{2}\right\}$.

*Nhận xét:* Có thể giải bằng đặt $u = \sqrt{2x + 1},\ v = \sqrt{4x^2 - 2x + 1}$ ($u, v \ge 0$), khi đó $u^2 + v^2 = 4x^2 + 2 \Rightarrow \dfrac{3}{2}(u^2 + v^2) = 5uv \Leftrightarrow (3u - v)(u - 3v) = 0$. *(Tuyên dương các bạn có lời giải tốt ở Sóc Trăng, Phú Thọ, Hà Tĩnh, Hà Nội, Nghệ An, TP. Hồ Chí Minh, Thanh Hóa.)* — **Nguyễn Anh Dũng**

### Bài T6/559
*Cho $4$ số thực $a, b, c, m$ thỏa mãn $(2m^2 + m + 2024)a + (m^2 + m + 2023)b + (3m^2 + m + 2025)c = 0$ (1) và hàm số $f(x) = ax^2 + bx + c$. Chứng minh rằng phương trình $f(x) = 0$ luôn có nghiệm.*

**Lời giải.** Ta có $m^2 + m + 2023 < 2m^2 + m + 2024 < 3m^2 + m + 2025, \forall m \in \mathbb{R}$, suy ra:
$$1 < \alpha_1 = \frac{2m^2 + m + 2024}{m^2 + m + 2023} < \alpha_2 = \frac{3m^2 + m + 2025}{m^2 + m + 2023}$$
và $1 - \alpha_1\alpha_2 < 0$. Do đó:
$$(1) \Leftrightarrow \alpha_1 a + b + \alpha_2 c = 0 \Leftrightarrow \alpha_1^2 a + \alpha_1 b + \alpha_1\alpha_2 c = 0 \Leftrightarrow \alpha_1^2 a + \alpha_1 b = -\alpha_1\alpha_2 c.$$
Hàm số $f(x) = ax^2 + bx + c$ liên tục trên $\mathbb{R}$ và có $f(0) = c$; $f(\alpha_1) = \alpha_1^2 a + \alpha_1 b + c = (1 - \alpha_1\alpha_2)c$. Suy ra $f(0)f(\alpha_1) = (1 - \alpha_1\alpha_2)c^2 \le 0 \Rightarrow$ phương trình $f(x) = 0$ luôn có nghiệm trên đoạn $[0; \alpha_1]$.

*Nhận xét:* Tuyên dương các bạn Nguyễn Kim Thành (Hà Nội), Ngô Văn Trường (Nghệ An), Phạm Thị Mỹ Hạnh (Quảng Bình), Đỗ Hoàng Thiên Phú (TP. Hồ Chí Minh). — **Tạ Duy Phượng**

### Bài T7/559
*Cho $a, b, c \in [0; 3]$ thỏa mãn $a + b + c = 4$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{13}{9}a^2 + b^2 + 3c^2 - 2b - 23c - 10$.*

**Lời giải.** Từ giả thiết suy ra $b = 4 - c - a$. Thay vào biểu thức $P$, ta được:
$$P = \frac{13}{9}a^2 + (4 - c - a)^2 + 3c^2 - 2(4 - c - a) - 23c - 10 = \frac{1}{9}\big[22a(a - 3) + 12a + 18ac + 36c^2 - 261c - 18\big].$$
Vì $0 \le a \le 3$ nên $a(a - 3) \le 0,\ 12a \le 36,\ 18ac \le 54c$. Suy ra:
$$P \le \frac{1}{9}(36c^2 - 207c + 18) = c(4c - 23) + 2 \le 2 \quad \left(\text{vì } 0 \le c \le 3 < \frac{23}{4}\right).$$
Dấu bằng xảy ra khi và chỉ khi $a = 3, c = 0, b = 1$. Vậy giá trị lớn nhất của $P$ là $2$.

*Nhận xét:* Tuyên dương hai bạn Phạm Thị Mỹ Hạnh (Quảng Bình) và Nguyễn Gia Văn (TP. Hồ Chí Minh). — **Nguyễn Tiến Lâm**

### Bài T8/559
*Cho hình chóp $S.ABC$. Mặt phẳng $(\alpha)$ đi qua trọng tâm $G$ của tam giác $ABC$ lần lượt cắt các tia $SA, SB, SC$ tại $A', B', C'$. Chứng minh rằng $V_{S.A'B'C'} \ge V_{S.ABC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ Bài T8/559: Hình chóp S.ABC và mặt phẳng qua trọng tâm G">
</figure>

Từ giả thiết $G$ là trọng tâm tam giác $ABC$ ta có:
$$3\overrightarrow{SG} = \overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC} = \frac{SA}{SA'}\overrightarrow{SA'} + \frac{SB}{SB'}\overrightarrow{SB'} + \frac{SC}{SC'}\overrightarrow{SC'} \quad (1).$$
Vì $A', B', C', G$ đồng phẳng nên tồn tại $x, y, z \in \mathbb{R}$ ($x^2 + y^2 + z^2 \neq 0$) sao cho $\overrightarrow{SG} = x\overrightarrow{SA'} + y\overrightarrow{SB'} + z\overrightarrow{SC'}$ và $x + y + z = 1$ (2). Từ (1) và (2) suy ra:
$$\left(3x - \frac{SA}{SA'}\right)\overrightarrow{SA'} + \left(3y - \frac{SB}{SB'}\right)\overrightarrow{SB'} + \left(3z - \frac{SC}{SC'}\right)\overrightarrow{SC'} = \vec{0}$$
$$\Rightarrow \frac{SA}{SA'} = 3x;\ \frac{SB}{SB'} = 3y;\ \frac{SC}{SC'} = 3z \Rightarrow \frac{SA}{SA'} + \frac{SB}{SB'} + \frac{SC}{SC'} = 3(x + y + z) = 3.$$
Áp dụng bất đẳng thức Cauchy cho ba số dương ta được:
$$\frac{V_{S.ABC} }{V_{S.A'B'C'} } = \frac{SA}{SA'}\cdot\frac{SB}{SB'}\cdot\frac{SC}{SC'} \le \left(\frac{\dfrac{SA}{SA'} + \dfrac{SB}{SB'} + \dfrac{SC}{SC'} }{3}\right)^3 = 1 \Rightarrow V_{S.ABC} \le V_{S.A'B'C'}.$$
Đẳng thức xảy ra khi $A \equiv A', B \equiv B', C \equiv C'$.

*Nhận xét:* Tuyên dương hai bạn Ngô Văn Trường (Nghệ An) và Phạm Thị Mỹ Hạnh (Quảng Bình). — **Hồ Quang Vinh**

### Bài T9/559
*Hãy tìm cặp số thực dương $(x_0; y_0)$ sao cho $x_0$ là số thực dương nhỏ nhất và $(x_0; y_0)$ là nghiệm của phương trình*
$$\frac{1}{2x^3} + \frac{1}{2y^4} = \frac{1}{(3y)^2} + \frac{1}{81} \quad (*).$$

**Lời giải. Cách 1.** Giả sử $(x_0; y_0)$ là cặp số dương thỏa mãn (*). Áp dụng BĐT Cauchy ta có:
$$\frac{1}{y_0^4} + \frac{1}{3^4} \ge 2\sqrt{\frac{1}{y_0^4}\cdot\frac{1}{3^4} } = \frac{2}{(3y_0)^2} \quad (1); \qquad \frac{1}{x_0^3} + \frac{1}{3^3} + \frac{1}{3^3} \ge 3\sqrt[3]{\frac{1}{x_0^3}\cdot\frac{1}{3^3}\cdot\frac{1}{3^3} } = \frac{1}{3x_0} \quad (2).$$
Cộng theo vế (1) và (2) ta có:
$$\frac{1}{x_0^3} + \frac{1}{y_0^4} + \frac{7}{81} \ge \frac{1}{3x_0} + \frac{2}{(3y_0)^2} \Leftrightarrow \frac{1}{2x_0^3} + \frac{1}{2y_0^4} - \frac{1}{(3y_0)^2} + \frac{7}{2 \cdot 81} \ge \frac{1}{6x_0}$$
$$\Leftrightarrow \frac{1}{81} + \frac{7}{162} \ge \frac{1}{6x_0} \Leftrightarrow \frac{1}{18} \ge \frac{1}{6x_0} \Leftrightarrow x_0 \ge 3.$$
Dấu "=" xảy ra khi $x_0 = y_0 = 3$ (thỏa mãn (*)). Vậy cặp số dương cần tìm là $(x_0; y_0) = (3; 3)$.

**Cách 2.** Từ (*), ta có:
$$\frac{1}{x_0} = \sqrt[3]{-\left(\frac{1}{y_0^2}\right)^2 + \frac{2}{9}\cdot\frac{1}{y_0^2} + \frac{2}{81} } = \sqrt[3]{-\left(\frac{1}{y_0^2} - \frac{1}{9}\right)^2 + \frac{3}{81} } \le \sqrt[3]{\frac{3}{81} } = \frac{1}{3} \Leftrightarrow x_0 \ge 3.$$
Dấu "=" khi $y_0 = 3 \Rightarrow (x_0; y_0) = (3; 3)$.

*Nhận xét:* Tuyên dương các bạn Ngô Văn Trường (Nghệ An), Nguyễn Kim Thành (Hà Nội), Đỗ Đình Thiên Phú (TP. Hồ Chí Minh), Phạm Thị Mỹ Hạnh (Quảng Bình). — **Trần Hữu Nam**

### Bài T10/559
*Tìm tất cả các số nguyên dương $n$ sao cho tồn tại duy nhất hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(2023) = -1$ và $f(xy) \ge f(y) + y^n f(x)$ (1) với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** Ta xét hai trường hợp theo tính chẵn, lẻ của $n$:
- **Khi $n$ chẵn:** $f_1(t) \equiv -1$ hiển nhiên thỏa mãn bài toán, và hàm $f_2(t) = -\dfrac{t^n - 1}{2023^n - 1}, \forall t \in \mathbb{R}$ cũng thỏa mãn. Vi phạm tính duy nhất nên loại.
- **Khi $n$ lẻ:** Trong (1) thay $y$ bởi $-y$ ta có $f(-xy) \ge f(-y) - y^n f(x), \forall x, y \in \mathbb{R}$ (2). Từ (1) và (2) suy ra $f(xy) + f(-xy) \ge f(y) + f(-y), \forall x, y \in \mathbb{R}$ (3).
  Trong (3) lần lượt cho $y = 1$ và $x = \dfrac{1}{y}$ ($y \neq 0$) ta được $f(x) + f(-x) = c = f(1) + f(-1), \forall x \in \mathbb{R} \setminus \{0\}$ (6).
  Từ (6) có $f(-xy) = c - f(xy)$, thay vào (2) ta có $f(xy) \le f(y) + y^n f(x), \forall x, y \in \mathbb{R} \setminus \{0\}$ (7).
  Từ (1) và (7) cho ta đẳng thức $f(xy) = f(y) + y^n f(x)$ (8) và $f(yx) = f(x) + x^n f(y)$ (9) với mọi $x, y \in \mathbb{R} \setminus \{0\}$.
  Từ (8) suy ra $c = f(xy) + f(-xy) = 2f(y) + cy^n \Rightarrow f(y) = \dfrac{c}{2}(1 - y^n)$ (hoặc từ (8) và (9) suy ra $f(x)(1 - y^n) = f(y)(1 - x^n) \Rightarrow f(x) = a(1 - x^n)$ với $a \in \mathbb{R}, \forall x \in \mathbb{R} \setminus \{0, 1\}$, và $f(1) = 0$).
  Trong (1) cho $x = 0, \forall y \neq 0, 1$: $f(0) \ge a(1 - y^n) + y^n f(0) \Leftrightarrow (1 - y^n)(f(0) - a) \ge 0 \Leftrightarrow f(0) = a$.
  Vậy $f(x) = a(1 - x^n), \forall x \in \mathbb{R}$. Vì $f(2023) = -1$ nên $a = \dfrac{1}{2023^n - 1}$.

*Kết luận:* Mọi số nguyên dương $n$ lẻ thỏa mãn các điều kiện bài ra. *(Tuyên dương bạn Phạm Thị Mỹ Hạnh, Quảng Bình.)* — **Nguyễn Văn Mậu**

### Bài T11/559
*Cho số thực $a$ và dãy số $(x_n)$ được xác định bởi:*
$$\begin{cases} x_1 = a \\ (n + 2024)x_{n+1} = n\log_3(x_n^2 + 2) + 2024, \quad n \in \mathbb{N}^*. \end{cases}$$
*Xác định $a$ để dãy số $(x_n)$ có giới hạn hữu hạn và tính giới hạn đó.*

**Lời giải** *(Dựa trên lời giải của bạn Phạm Thị Mỹ Hạnh, 12 Toán 2, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*.

Ta có $x_{n+1} - x_n = \dfrac{n}{n + 2024}\log_3(x_n^2 + 2) + \dfrac{2024}{n + 2024} - x_n$. Xét hàm số $f_n(x) = \dfrac{n}{n + 2024}\log_3(x^2 + 2) + \dfrac{2024}{n + 2024} - x$. Ta có:
$$f_n'(x) = \frac{n}{n + 2024}\cdot\frac{2x}{(x^2 + 2)\ln 3} - 1 \le \frac{1}{\sqrt{2}\ln 3} - 1 < 0, \quad \forall x \in \mathbb{R}.$$
Do đó $f_n(x)$ nghịch biến trên $\mathbb{R}$.
- **Xét $a = \pm 1$:** suy ra $x_n = 1$ với mọi $n \ge 2$, vậy $\lim x_n = 1$.
- **Xét $\lvert a \rvert > 1$:** bằng quy nạp ta chứng minh $x_n > 1, \forall n \ge 2$:
  $$x_{n+1} = \frac{n}{n + 2024}\log_3(x_n^2 + 2) + \frac{2024}{n + 2024} > \frac{n}{n + 2024}\log_3 3 + \frac{2024}{n + 2024} = 1.$$
  Do đó với mọi $n \ge 2$ thì $f_n(x_n) < f_n(1) = 0 \Rightarrow x_{n+1} < x_n$. Dãy $(x_n)$ giảm từ $n \ge 2$ và bị chặn dưới bởi $1$ nên có giới hạn hữu hạn $\lim x_n = L$. Chuyển qua giới hạn được $L = \log_3(L^2 + 2)$ (1). Xét $g(x) = \log_3(x^2 + 2) - x$ có $g'(x) = \dfrac{2x}{(x^2 + 2)\ln 3} - 1 < \dfrac{1}{\sqrt{2}\ln 3} - 1 < 0, \forall x$, nên $g(x)$ nghịch biến trên $\mathbb{R}$. Vì $g(1) = 0$ nên $L = 1$.
- **Xét $\lvert a \rvert < 1$:** tương tự, dãy $(x_n)$ tăng từ $n \ge 2$ và bị chặn trên bởi $1$, nên cũng có giới hạn $L = 1$.

*Kết luận:* $\lim x_n = 1$ với mọi $a \in \mathbb{R}$. — **Đặng Hùng Thắng**

### Bài T12/559
*Cho tam giác không đều $ABC$. $I_a, I_b, I_c$ theo thứ tự là tâm đường tròn bàng tiếp các góc $A, B, C$ của tam giác $ABC$. $J_a, J_b, J_c$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $I_aBC, I_bCA, I_cAB$. Chứng minh rằng đường thẳng Euler của các tam giác $I_aJ_bJ_c, I_bJ_cJ_a, I_cJ_aJ_b$ đồng quy.*

**Lời giải.** Ta cần hai bổ đề:

**Bổ đề 1.** *Cho tam giác nhọn $ABC$, $I$ là tâm đường tròn nội tiếp. $D, E, F$ theo thứ tự là hình chiếu vuông góc của $A, B, C$ trên $BC, CA, AB$. $X, Y, Z$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $AEF, BFD, CDE$. Khi đó:*
1) *Các tứ giác $BCZY, CAXZ, ABYX$ nội tiếp.*
2) *$I$ là trực tâm của tam giác $XYZ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-4.svg' | relative_url }}" alt="Hình vẽ Bổ đề 1 Bài T12/559">
  <figcaption>Minh họa Bổ đề 1</figcaption>
</figure>

*Chứng minh.*
1) Dễ thấy $\triangle DBF, \triangle DEC$ đồng dạng (ngược hướng) với $\triangle ABC$, do đó chúng đồng dạng cùng hướng với nhau. Chú ý $Y, Z$ là tâm nội tiếp $\triangle DBF, \triangle DEC$ nên $\triangle DBY \sim \triangle DEZ$ (cùng hướng), suy ra $\triangle DBE \sim \triangle DYZ$ (cùng hướng). Vậy:
$$(YB, YZ) - (CB, CZ) \equiv (YB, YD) + (YD, YZ) - (CB, CZ) \equiv \frac{\pi}{2} + (FB, FY) + (BD, BE) - (FD, FY)$$
$$\equiv \frac{\pi}{2} + (FB, FD) + (BD, BE) \equiv \frac{\pi}{2} + (CE, CD) + (BD, BE) \equiv \frac{\pi}{2} + (CE, BE) \equiv \frac{\pi}{2} + \frac{\pi}{2} \equiv 0 \pmod{\pi}.$$
Do đó $BCYZ$ nội tiếp. Tương tự $CAXZ, ABYX$ nội tiếp.

2) Dễ thấy $(A, X, I), (B, Y, I), (C, Z, I)$ thẳng hàng. Từ các tứ giác nội tiếp suy ra:
$$(XI, YZ) \equiv (XA, XY) + (YX, YB) + (YB, YZ) \equiv (BA, BY) + (AX, AB) + (CB, CZ)$$
$$\equiv \frac{1}{2}(\overrightarrow{BA}, \overrightarrow{BC}) + \frac{1}{2}(\overrightarrow{AC}, \overrightarrow{AB}) + \frac{1}{2}(\overrightarrow{CB}, \overrightarrow{CA}) \equiv \frac{1}{2}(\overrightarrow{AC}, \overrightarrow{CA}) \equiv \frac{\pi}{2} \pmod{\pi}.$$
Do đó $XI \perp YZ$. Tương tự $YI \perp ZX$, vậy $I$ là trực tâm $\triangle XYZ$.

**Bổ đề 2.** *Cho tam giác $ABC$ với $H, G$ theo thứ tự là trực tâm và trọng tâm. $D$ là giao điểm của $AH$ và $BC$. $X$ là điểm bất kì thuộc $AH$ và khác $A, H$. $P$ là giao điểm của $HG$ và đường thẳng Euler của tam giác $XBC$. Khi đó $\dfrac{\overline{PG} }{\overline{PH} } = -\dfrac{1}{3}\cdot\dfrac{\overline{DX} }{\overline{DH} }$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-5.svg' | relative_url }}" alt="Hình vẽ Bổ đề 2 Bài T12/559">
  <figcaption>Minh họa Bổ đề 2</figcaption>
</figure>

*Chứng minh.* Gọi $(O)$ là đường tròn ngoại tiếp $\triangle ABC$; $K$ là giao điểm thứ hai của $AH$ và $(O)$; $M$ là trung điểm $BC$; $H', G'$ theo thứ tự là trực tâm và trọng tâm của $\triangle XBC$. Dễ thấy $K$ đối xứng với $H$ qua $BC$; $H', G', P$ thẳng hàng. Ta có $\overline{DA}\cdot\overline{DH} = -\overline{DA}\cdot\overline{DK} = -\overline{DB}\cdot\overline{DC}$, và tương tự $\overline{DX}\cdot\overline{DH'} = -\overline{DB}\cdot\overline{DC}$. Vậy $\overline{DH'} = \overline{DA}\cdot\dfrac{\overline{DH} }{\overline{DX} }$, do đó:
$$\overline{HH'} = \overline{DH'} - \overline{DH} = (\overline{DA} - \overline{DX})\frac{\overline{DH} }{\overline{DX} } = -\frac{\overline{DH} }{\overline{DX} }\cdot\overline{AX} \quad (1).$$
Dễ thấy $GG' \parallel AH$ và $\dfrac{\overline{GG'} }{\overline{AX} } = \dfrac{\overline{MG} }{\overline{MA} } = \dfrac{1}{3}$ (2). Từ (1) và (2) suy ra:
$$\frac{\overline{PG} }{\overline{PH} } = \frac{\overline{GG'} }{\overline{HH'} } = -\frac{1}{3}\cdot\frac{\overline{DX} }{\overline{DH} }.$$

**Trở lại giải bài toán T12/559.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-6.svg' | relative_url }}" alt="Hình vẽ giải bài toán T12/559">
</figure>

Gọi $H, G$ theo thứ tự là trực tâm, trọng tâm của tam giác $J_aJ_bJ_c$; $H_a, H_b, H_c$ theo thứ tự là hình chiếu của $H$ trên $I_bI_c, I_cI_a, I_aI_b$. Dễ thấy $A, B, C$ theo thứ tự là hình chiếu của $I_a, I_b, I_c$ trên $I_bI_c, I_cI_a, I_aI_b$.

Theo bổ đề 1, các tứ giác $I_bI_cJ_cJ_b, I_cI_aJ_aJ_c, I_aI_bJ_bJ_a$ nội tiếp và các bộ bốn điểm $(I_a, J_a, H, H_a)$, $(I_b, J_b, H, H_b)$, $(I_c, J_c, H, H_c)$ thẳng hàng. Do đó:
$$\begin{cases} \overline{HI_a}\cdot\overline{HJ_a} = \overline{HI_b}\cdot\overline{HJ_b} = \overline{HI_c}\cdot\overline{HJ_c} \\ \overline{HH_a}\cdot\overline{HJ_a} = \overline{HH_b}\cdot\overline{HJ_b} = \overline{HH_c}\cdot\overline{HJ_c}. \end{cases}$$
Chia vế với vế hai dãy đẳng thức trên ta có $\dfrac{\overline{HI_a} }{\overline{HH_a} } = \dfrac{\overline{HI_b} }{\overline{HH_b} } = \dfrac{\overline{HI_c} }{\overline{HH_c} }$, suy ra $\dfrac{\overline{H_aI_a} }{\overline{H_aH} } = \dfrac{\overline{H_bI_b} }{\overline{H_bH} } = \dfrac{\overline{H_cI_c} }{\overline{H_cH} } = k$.

Lấy $P$ thuộc $HG$ sao cho $\dfrac{\overline{PG} }{\overline{PH} } = -\dfrac{k}{3}$. Áp dụng bổ đề 2 cho tam giác $J_aJ_bJ_c$ và điểm $I_a$, suy ra đường thẳng Euler của tam giác $I_aJ_bJ_c$ đi qua $P$. Tương tự, đường thẳng Euler của các tam giác $I_bJ_cJ_a, I_cJ_aJ_b$ cũng đi qua $P$ (đpcm).

*Nhận xét:* Bài toán này khó, không bạn nào giải đúng bài này. — **Nguyễn Minh Hà**

### Bài L1/559
*Trên mặt thoáng của một chất lỏng, một mũi nhọn $O$ chạm vào mặt thoáng dao động điều hòa với tần số $f$, tạo thành sóng trên mặt thoáng với bước sóng $\lambda = 3\,\text{cm}$. Xét hai phương truyền sóng $Ox$ và $Oy$ vuông góc với nhau. Gọi $A$ là điểm thuộc $Ox$ cách $O$ một khoảng $48\,\text{cm}$ và $B$ thuộc $Oy$ cách $O$ là $36\,\text{cm}$. Tính số điểm dao động cùng pha với nguồn $O$ trên đoạn $AB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-7.svg' | relative_url }}" alt="Hình vẽ Bài L1/559: Sóng tròn tâm O cắt đoạn AB">
</figure>

Theo đề bài $OA = 16\lambda,\ OB = 12\lambda$. Hạ $OH$ vuông góc với $AB$, áp dụng hệ thức lượng trong tam giác vuông $OAB$ ta có:
$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} \Rightarrow OH = 9{,}6\lambda.$$
Các điểm dao động cùng pha với $O$ cách $O$ một số nguyên lần $\lambda$. Ta vẽ các vòng tròn tâm $O$ bán kính bằng một số nguyên lần $\lambda$. Để các vòng tròn này cắt $AB$ thì bán kính bắt đầu từ $10\lambda, 11\lambda, 12\lambda, 13\lambda, 14\lambda, 15\lambda, 16\lambda$.

Các đường tròn bán kính $10\lambda, 11\lambda, 12\lambda$ cắt đoạn $AB$ tại $2$ điểm, còn các đường tròn bán kính $13\lambda, 14\lambda, 15\lambda, 16\lambda$ chỉ cắt đoạn $AB$ tại $1$ điểm. Nên tổng số điểm dao động cùng pha với $O$ trên $AB$ là $3 \cdot 2 + 4 = 10$ điểm.

*Nhận xét:* Chúc mừng các bạn Hoàng Ngọc Gia Huy (Thừa Thiên Huế), Phạm Xuân Khánh (Đồng Nai), Huỳnh Trịnh Vĩnh Phúc (TP. Hồ Chí Minh), Đỗ Thị Thanh Thảo (Quảng Bình). — **Đinh Thị Thái Quỳnh**

### Bài L2/559
*Cho mạch điện xoay chiều $R, L, C$ mắc nối tiếp theo thứ tự đó (cuộn cảm thuần). Điện dung $C$ có thể thay đổi được. Điều chỉnh $C$ để điện áp ở hai đầu tụ điện $C$ là lớn nhất. Khi đó điện áp hiệu dụng ở hai đầu điện trở $R$ là $100\sqrt{2}\,\text{V}$. Khi điện áp tức thời ở hai đầu đoạn mạch là $100\sqrt{2}\,\text{V}$ thì điện áp tức thời giữa hai đầu đoạn mạch chứa điện trở và cuộn cảm là $100\sqrt{6}\,\text{V}$. Tính giá trị điện áp hiệu dụng ở hai đầu đoạn mạch $AB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/figures/fig-07-8.svg' | relative_url }}" alt="Giản đồ vectơ Bài L2/559">
</figure>

$U_{C\max}$ tương đương với $u_{RL}$ vuông góc với $u$. Từ giản đồ vectơ ta suy ra:
$$\begin{cases} \left(\dfrac{u_{RL} }{U_{RL}\sqrt{2} }\right)^2 + \left(\dfrac{u}{U\sqrt{2} }\right)^2 = 1 \\ \dfrac{1}{U_{RL}^2} + \dfrac{1}{U^2} = \dfrac{1}{U_R^2} \end{cases} \Rightarrow \begin{cases} \left(\dfrac{100\sqrt{6} }{U_{RL}\sqrt{2} }\right)^2 + \left(\dfrac{100\sqrt{2} }{U\sqrt{2} }\right)^2 = 1 \\ \dfrac{1}{U_{RL}^2} + \dfrac{1}{U^2} = \dfrac{1}{100^2 \cdot 2} \end{cases} \Rightarrow U = 200\,\text{V}.$$

*Nhận xét:* Do lỗi đánh máy trong đề gốc, điện áp tức thời giữa hai đầu đoạn mạch chứa điện trở và cuộn cảm phải là $100\sqrt{6}\,\text{V}$. Hoan nghênh bạn Phạm Xuân Khánh (11A2, THPT Tam Phước, Đồng Nai) đã phát hiện và giải đúng. — **Nguyễn Xuân Quang**
