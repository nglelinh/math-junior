---
layout: thtt_article
title: "Về một bất đẳng thức"
slug: "05-ve-mot-bat-dang-thuc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đức Thuần"
issue: 125
month: "5–6"
year: 1982
magazine_pages: "11–13"
lang: vi
permalink: /thtt/125/05-ve-mot-bat-dang-thuc/
---

Trong khi học bất đẳng thức ở trường phổ thông, ta gặp bài tập chứng minh bất đẳng thức sau đây:

$$(a^2 + b^2)(c^2 + d^2) \ge (ac + bd)^2 \tag{1}$$

(trong đó $a, b, c$ và $d$ là những số thực tùy ý).

Đó là bài tập mà nhiều bạn giải được dễ dàng. Đi từ vế thứ nhất, ta có:

$$\begin{aligned}
(a^2 + b^2)(c^2 + d^2) &= a^2 c^2 + b^2 d^2 + a^2 d^2 + b^2 c^2 \\
&= (ac + bd)^2 + (bc - ad)^2.
\end{aligned}$$

Vì bình phương $(bc - ad)^2$ không âm, nên nếu bỏ đi, thì từ đẳng thức trên, ta có bất đẳng thức $(1)$. Dấu bằng xảy ra khi và chỉ khi $bc - ad = 0$, nghĩa là hai cặp số $(a, b)$ và $(c, d)$ là tỉ lệ với nhau. Nếu $c \ne 0$ và $d \ne 0$ thì $a/c = b/d$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/125/figures/fig-05-h1.svg' | relative_url }}" alt="Chứng minh hình học bất đẳng thức Côsi trong không gian hai chiều">
</figure>

Sau đây là chứng minh hình học của $(1)$. Trên hình vẽ, độ dài của các đoạn thẳng $OA$, $OB$ và $AB$ được xác định bởi các đẳng thức sau:

$$OA = (a^2 + b^2)^{1/2}, \qquad OB = (c^2 + d^2)^{1/2}, \qquad AB = \left[(a - c)^2 + (b - d)^2\right]^{1/2}.$$

Ta ký hiệu góc giữa $OA$ và $OB$ là $\alpha$. Theo định lý cosin, ta có:

$$AB^2 = OA^2 + OB^2 - 2OA \cdot OB \cos\alpha.$$

Sau khi thay các giá trị của $OA, OB, AB$ và rút gọn, ta được:

$$\cos\alpha = \frac{ac + bd}{(a^2 + b^2)^{1/2} \times (c^2 + d^2)^{1/2}}.$$

Vì $|\cos\alpha| \le 1$ nên ta có $0 \le \cos^2\alpha \le 1$. Bình phương cả hai vế đẳng thức trên, ta được:

$$\cos^2\alpha = \frac{(ac + bd)^2}{(a^2 + b^2)(c^2 + d^2)} \le 1$$

và cuối cùng: $(a^2 + b^2)(c^2 + d^2) \ge (ac + bd)^2$.

Đẳng thức xảy ra khi và chỉ khi $\cos^2\alpha = 1$, tức là khi và chỉ khi $\alpha = 0$ hoặc $\alpha = \pi$, nói cách khác khi và chỉ khi các điểm $O, A$ và $B$ thẳng hàng. Do đó, cần phải xảy ra sự bằng nhau giữa các độ dốc của các đường thẳng $OA$ và $OB$, nếu $c \ne 0$ và $d \ne 0$ thì ta có: $a/c = b/d$.

Căn cứ vào sự giải thích hình học trong không gian hai chiều, nhiều người gọi $(1)$ là **dạng hai chiều của bất đẳng thức Côsi**. Ta có thể chuyển sang không gian thông thường hay là không gian ba chiều và ta cũng có **dạng ba chiều của bất đẳng thức Côsi**. Giả sử $P(a_1, a_2, a_3)$ và $Q(b_1, b_2, b_3)$ là $2$ điểm không trùng với gốc tọa độ $O(0, 0, 0)$. Khi đó cosin của góc giữa các đường thẳng $OP$ và $OQ$ sẽ được xác định bởi đẳng thức:

$$\cos\alpha = \frac{a_1 b_1 + a_2 b_2 + a_3 b_3}{(a_1^2 + a_2^2 + a_3^2)^{1/2} (b_1^2 + b_2^2 + b_3^2)^{1/2}}.$$

Đẳng thức trên được rút ra do ta vận dụng biểu thức độ dài đường chéo của hình hộp đứng qua các cạnh của nó.

Vì $0 \le \cos^2\alpha \le 1$, nên ta dễ dàng đưa đến dạng ba chiều của bất đẳng thức Côsi:

$$(a_1^2 + a_2^2 + a_3^2)(b_1^2 + b_2^2 + b_3^2) \ge (a_1 b_1 + a_2 b_2 + a_3 b_3)^2.$$

Đẳng thức xảy ra khi và chỉ khi ba điểm $O, P$ và $Q$ nằm trên đường thẳng nghĩa là $a_1/b_1 = a_2/b_2 = a_3/b_3$ (với $b_1, b_2, b_3 \ne 0$).

Sự tổng quát $(1)$ sang dạng $n$ chiều có quan hệ với phép tính tích phân đã được hai nhà toán học Bunhiacôpski và Svarxơ tìm ra một cách độc lập với nhau. Bất đẳng thức tổng quát của $(1)$ được gọi là **bất đẳng thức Côsi – Bunhiacôpski** hoặc **bất đẳng thức Côsi – Svarxơ**. Đó là bất đẳng thức có vai trò quan trọng trong Toán lý thuyết, Toán ứng dụng và trong Vật lý.

**Bất đẳng thức Côsi – Svarxơ có dạng:**

$$(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) \ge (a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2.$$

*Chứng minh:* Xét tam thức $f(x) = Ax^2 + 2Bx + C$ trong đó:

$$A = a_1^2 + a_2^2 + \dots + a_n^2 = \sum_{i=1}^{n} a_i^2, \qquad B = a_1 b_1 + a_2 b_2 + \dots + a_n b_n = \sum_{i=1}^{n} a_i b_i, \qquad C = b_1^2 + b_2^2 + \dots + b_n^2 = \sum_{i=1}^{n} b_i^2.$$

Như vậy $f(x) = \sum_{i=1}^{n} (a_i x + b_i)^2 \ge 0$ với mọi $x$. Do đó, ta có $\Delta' = B^2 - AC \le 0$ hay $B^2 \le AC$ (đpcm).

Dấu bằng xảy ra khi và chỉ khi $(a_i x + b_i)$ bằng nhau cả (cùng bằng $0$), nghĩa là khi $a_i/b_i = k$ ($b_i \ne 0$).

Sau đây, ta giải một vài bài tập vận dụng bất đẳng thức Côsi – Svarxơ.

### Bài tập 1

Tìm giá trị bé nhất của $S = x^2 + y^2 + z^2$ với $P = ax + by + cz = \text{const}$ ($a, b, c \ne 0$).

Theo bất đẳng thức Côsi – Svarxơ thì:

$$(x^2 + y^2 + z^2)(a^2 + b^2 + c^2) \ge (ax + by + cz)^2$$

$$S = x^2 + y^2 + z^2 \ge \frac{P^2}{a^2 + b^2 + c^2}.$$

Khi dấu bằng xảy ra thì có $\min S$, tức là khi $x = ka, y = kb, z = kc$, có nghĩa là:

$$x = \frac{aP}{a^2 + b^2 + c^2}, \qquad y = \frac{bP}{a^2 + b^2 + c^2} \qquad \text{và} \qquad z = \frac{cP}{a^2 + b^2 + c^2}.$$

### Bài tập 2

Giải phương trình

$$\sqrt{\frac{3}{4} + \sin^2\frac{x}{2}} + \sqrt{\frac{1}{4} + \cos^2\frac{x}{2}} = 2.$$

Ở đây $a_1$ là số hạng thứ nhất của vế trái, $a_2$ là số hạng thứ hai của vế trái, $b_1 = 1$ và $b_2 = 1$. Vậy theo bất đẳng thức Côsi – Svarxơ, ta có:

$$\left[\left(\frac{3}{4} + \sin^2\frac{x}{2}\right) + \left(\frac{1}{4} + \cos^2\frac{x}{2}\right)\right](1 + 1) \ge \left(\sqrt{\frac{3}{4} + \sin^2\frac{x}{2}} + \sqrt{\frac{1}{4} + \cos^2\frac{x}{2}}\right)^2.$$

Do đó ta có:

$$2 \ge \sqrt{\frac{3}{4} + \sin^2\frac{x}{2}} + \sqrt{\frac{1}{4} + \cos^2\frac{x}{2}}.$$

Nếu dấu bằng xảy ra được thì phương trình đã cho mới có nghiệm. *(Tiện đây, xin chú ý rằng, ta cần thận trọng để xét xem dấu bằng trong các bất đẳng thức suy rộng có thể xảy ra được không).* Ở đây, dấu bằng xảy ra khi $\sqrt{\frac{3}{4} + \sin^2(x/2)} = k \cdot 1$ và $\sqrt{\frac{1}{4} + \cos^2(x/2)} = k \cdot 1$.

Như vậy:

$$\frac{3}{4} + \sin^2\frac{x}{2} = \frac{1}{4} + \cos^2\frac{x}{2} \iff \cos x = \frac{1}{2} \iff x = \pm\frac{\pi}{3} + 2k\pi \quad (k \text{ nguyên}).$$

### Bài tập 3

Cho $\sum_{i=1}^{n} c_i = 1$. Tìm $\min \sum_{i=1}^{n} d_i^2 c_i^2$ trong đó $c_i, d_i$ là những số dương.

*(Bài toán trên là một bài toán trong lý thuyết xác suất thống kê, khi cần chỉnh lý kết quả đo một đại lượng $n$ lần.)*

Theo bất đẳng thức Côsi – Svarxơ, ta có:

$$\left(\sum_{i=1}^{n} d_i^2 c_i^2\right) \left(\sum_{i=1}^{n} \frac{1}{d_i^2}\right) \ge \left(\sum_{i=1}^{n} d_i c_i \cdot \frac{1}{d_i}\right)^2 = 1.$$

Nếu dấu bằng xảy ra được thì $\sum_{i=1}^{n} d_i^2 c_i^2$ đạt giá trị bé nhất:

$$\min \sum_{i=1}^{n} d_i^2 c_i^2 = \frac{1}{\displaystyle\sum_{i=1}^{n} \frac{1}{d_i^2}}.$$

Ở đây, dấu bằng xảy ra khi $d_i c_i = \dfrac{k}{d_i}$, tức là $c_i = \dfrac{k}{d_i^2}$. Ta phải tìm số $k$ sao cho $\sum_{i=1}^{n} c_i = 1$. Vậy:

$$k \cdot \sum_{i=1}^{n} \frac{1}{d_i^2} = 1 \implies k = \frac{1}{\displaystyle\sum_{i=1}^{n} \frac{1}{d_i^2}}.$$
