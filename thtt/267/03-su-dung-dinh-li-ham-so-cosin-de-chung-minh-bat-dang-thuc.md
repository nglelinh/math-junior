---
layout: thtt_article
title: "Sử dụng định lí hàm số côsin để chứng minh bất đẳng thức"
slug: "03-su-dung-dinh-li-ham-so-cosin-de-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Nguyễn Đễ (Sở GD-ĐT Hải Phòng)"
issue: 267
month: "09"
year: 1999
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/267/03-su-dung-dinh-li-ham-so-cosin-de-chung-minh-bat-dang-thuc/
---

Để chứng minh bất đẳng thức (BĐT) có chứa biểu thức vô tỉ, ngoài các phương pháp biến đổi đại số lượng giác, có thể sử dụng *phương pháp hình học*. Xuất phát từ định lí (ĐL) hàm số côsin trong đó $a, b, c$ là các cạnh của $\triangle ABC$:
$$a = \sqrt{b^2 + c^2 - 2bc\cos A} \qquad (*)$$
ta rút ra nhận xét: Nếu các vế của BĐT đại số cần chứng minh chứa các biểu thức $(*)$ thì có thể xét tam giác với các cạnh thỏa mãn $(*)$ rồi chuyển BĐT cần chứng minh về BĐT hình học tương ứng. Nếu chứng minh được BĐT hình học này thì BĐT đại số là đúng.

Mặt khác, xuất phát từ bất đẳng thức hình học về độ dài các cạnh của tam giác, thay các cạnh bởi công thức $(*)$ ta được BĐT đại số có chứa biểu thức vô tỉ.

## Bài toán 1

Chứng minh bất đẳng thức sau với số thực $x$ bất kì:
$$\sqrt{9 + x^2 - 3x\sqrt{2}} + \sqrt{16 + x^2 - 4x\sqrt{2}} \ge 5 \qquad (1)$$

**Lời giải.** Để chứng minh BĐT $(1)$, ta xét các trường hợp sau:

1) *Trường hợp $x \le 0$.*

Ta có:
$$\sqrt{9 + x^2 - 3x\sqrt{2}} = \sqrt{9 + x^2 + 3|x|\sqrt{2}} \ge \sqrt{9} = 3$$
$$\sqrt{16 + x^2 - 4x\sqrt{2}} = \sqrt{16 + x^2 + 4|x|\sqrt{2}} \ge \sqrt{16} = 4.$$
Kí hiệu vế trái của $(1)$ là $M$, ta có $M \ge 7$. Vậy $(1)$ đúng.

2) *Trường hợp $x > 0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/cosin-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC vuông tại C với điểm D bên trong">
  <figcaption>Hình 1</figcaption>
</figure>

Ta xét $\triangle ACD$ (hình 1) với $AC = 3$, $CD = x$, $\angle ACD = \alpha = 45^\circ$. Theo định lí hàm số côsin ta có:
$$AD = \sqrt{9 + x^2 - 3x\sqrt{2}} \qquad (2)$$
Tương tự với $\triangle BCD$ có $BC = 4$, $CD = x$, $\angle BCD = \beta = 45^\circ$. Khi đó cũng theo định lí hàm số côsin ta có:
$$DB = \sqrt{16 + x^2 - 4x\sqrt{2}} \qquad (3)$$
Để ý rằng $\alpha + \beta = 90^\circ$, theo định lí Pitago ta có:
$$AB = \sqrt{AC^2 + BC^2} = 5 \qquad (4)$$
Từ $(2), (3), (4)$ ta có:
$$\sqrt{9 + x^2 - 3x\sqrt{2}} + \sqrt{16 + x^2 - 4x\sqrt{2}} = AD + DB \ge AB = 5.$$
Vậy $(1)$ đúng. Đẳng thức xảy ra khi điểm $D$ thuộc đoạn thẳng $AB$.

Trong chứng minh trên chú ý rằng: $3^2 + 4^2 = 5^2$, nghĩa là bộ ba số $3, 4, 5$ là bộ số Pitago. Nếu có các bộ ba các số Pitago khác, chẳng hạn $5, 12, 13$ hoặc $8, 15, 17$ thì ta có các BĐT tương tự với vế phải là số nguyên dương:
$$\sqrt{25 + x^2 - 5x\sqrt{2}} + \sqrt{144 + x^2 - 12x\sqrt{2}} \ge 13;$$
$$\sqrt{64 + x^2 - 8x\sqrt{2}} + \sqrt{225 + x^2 - 15x\sqrt{2}} \ge 17.$$

Một cách tổng quát, với $a > 0, b > 0$ ta có bất đẳng thức sau với mọi $x \in \mathbb{R}$:
$$\sqrt{a^2 + x^2 - ax\sqrt{2}} + \sqrt{b^2 + x^2 - bx\sqrt{2}} \ge \sqrt{a^2 + b^2}.$$

Nếu lấy bộ số Pitago là $3, 4, 5$ và $\alpha = 30^\circ, \beta = 60^\circ$, tương tự trên ta có BĐT:
$$\sqrt{9 + x^2 - 3x\sqrt{3}} + \sqrt{16 + x^2 - 4x} \ge 5 \quad \text{với mọi } x \in \mathbb{R}.$$

Như vậy, với các số thực dương $a, b$ và các góc $\alpha, \beta$ dương thỏa mãn $\alpha + \beta = 90^\circ$ thì BĐT sau đúng với số thực $x$ bất kì:
$$\sqrt{a^2 + x^2 - 2ax\cos\alpha} + \sqrt{b^2 + x^2 - 2bx\cos\beta} \ge \sqrt{a^2 + b^2}.$$

Nếu thay đổi giả thiết, xét trường hợp $\alpha = \beta = 36^\circ$, $AB = BC$ ta có bài toán sau:

## Bài toán 2

Chứng minh BĐT sau với số thực $x$ bất kì:
$$\sqrt{6 + 2\sqrt{5} + 4x^2 - x(1 + \sqrt{5})^2} + \sqrt{4 + 4x^2 - 2x(1 + \sqrt{5})} \ge 1 + \sqrt{5}.$$

**Lời giải.** Xét hình 2 với $AC = 1$, $AB = BC$ và $\alpha = 36^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/cosin-h2.svg' | relative_url }}" alt="Hình 2 — Tam giác cân ABC với góc 72 độ và điểm D">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $\gamma = 18^\circ$ thì $5\gamma = 90^\circ$ nên $\sin 4\gamma = \cos\gamma$ và $\cos 2\gamma = \sin 3\gamma$. Từ đó có:
$$4\sin 2\gamma \cos 2\gamma = \cos\gamma \implies 4\sin\gamma\cos\gamma\sin 3\gamma = \cos\gamma \implies 4\sin\gamma\sin 3\gamma = 1$$
$$\implies 4\sin\gamma(3\sin\gamma - 4\sin^3\gamma) = 1 \implies 16\sin^4\gamma - 12\sin^2\gamma + 1 = 0.$$

Giải phương trình này ta được $\sin^2 18^\circ = \dfrac{3 - \sqrt{5}}{8}$ (giá trị $\dfrac{3 + \sqrt{5}}{8}$ bị loại vì $\sin^2 18^\circ < \sin^2 30^\circ = \dfrac{1}{4}$).

Từ đó $\cos 36^\circ = 1 - 2\sin^2 18^\circ = \dfrac{1 + \sqrt{5}}{4}$, suy ra $\cos 72^\circ = 2\cos^2 36^\circ - 1 = \dfrac{\sqrt{5} - 1}{4}$.

Áp dụng định lí hàm số côsin cho $\triangle ABC$ với $AC = 1$, $AB = BC = y$, $\angle BAC = \angle BCA = 72^\circ$ ta có:
$$y^2 = y^2 + 1 - 2y \cdot \frac{\sqrt{5} - 1}{4} \iff y = \frac{\sqrt{5} + 1}{2}.$$

Nếu kí hiệu $CD = x$, lại áp dụng ĐL hàm số côsin đối với các tam giác $BCD$ và $ACD$, được:
$$BD = \sqrt{\left(\frac{1 + \sqrt{5}}{2}\right)^2 + x^2 - 2x\left(\frac{\sqrt{5}+1}{2}\right)\left(\frac{\sqrt{5}+1}{4}\right)} = \frac{1}{2}\sqrt{6 + 2\sqrt{5} + 4x^2 - x(1 + \sqrt{5})^2}$$
$$AD = \sqrt{1 + x^2 - 2x\left(\frac{\sqrt{5}+1}{4}\right)} = \frac{1}{2}\sqrt{4 + 4x^2 - 2x(1 + \sqrt{5})}.$$

Dễ thấy $BD + AD \ge AB \implies$
$$\sqrt{6 + 2\sqrt{5} + 4x^2 - x(1 + \sqrt{5})^2} + \sqrt{4 + 4x^2 - 2x(1 + \sqrt{5})} \ge 1 + \sqrt{5}.$$

Bất đẳng thức này đúng với mọi $x \in \mathbb{R}$, đẳng thức xảy ra khi điểm $D$ thuộc đoạn thẳng $AB$. Trong trường hợp tổng quát, với các số dương $a, b$, $x$ và các góc $\alpha, \beta$ dương sao cho $\alpha + \beta \le 90^\circ$, ta có bất đẳng thức:
$$\sqrt{a^2 + x^2 - 2ax\cos\alpha} + \sqrt{b^2 + x^2 - 2bx\cos\beta} \ge \sqrt{a^2 + b^2 - 2ab\cos(\alpha + \beta)}.$$

## Bài toán 3

Chứng minh rằng với bất kì $x, y \in \mathbb{R}$ ta có bất đẳng thức:
$$\sqrt{9 + x^2 - 3x\sqrt{3}} + \sqrt{x^2 + y^2 - xy\sqrt{3}} + \sqrt{16 + y^2 - 4y\sqrt{3}} \ge 5 \qquad (5)$$

**Giải.** Để ý rằng:
$$x^2 + y^2 - xy\sqrt{3} = \left(x - \frac{y\sqrt{3}}{2}\right)^2 + \frac{y^2}{4} \ge 0$$
$$y^2 + 16 - 4y\sqrt{3} = \left(y - 2\sqrt{3}\right)^2 + 4$$
$$9 + x^2 - 3x\sqrt{3} = \left(x - \frac{3\sqrt{3}}{2}\right)^2 + \frac{9}{4}.$$

Ta xét vế trái của BĐT $(5)$ trong các trường hợp sau:

1) Với $x \le 0 \le y$ có:
$$\sqrt{9 + x^2 + 3|x|\sqrt{3}} + 0 + \sqrt{\left(y - 2\sqrt{3}\right)^2 + 4} \ge \sqrt{9} + \sqrt{4} = 5.$$

2) Với $y \le 0 \le x$ có:
$$\sqrt{\left(x - \frac{3\sqrt{3}}{2}\right)^2 + \frac{9}{4}} + 0 + \sqrt{16 + y^2 + 4|y|\sqrt{3}} \ge \sqrt{\frac{9}{4}} + \sqrt{16} \ge 5{,}5 > 5.$$

3) Với $x \le 0, y \le 0$ có:
$$\sqrt{9 + x^2 + 3|x|\sqrt{3}} + 0 + \sqrt{16 + y^2 + 4|y|\sqrt{3}} \ge \sqrt{9} + \sqrt{16} = 7 > 5.$$

4) Với $x > 0, y > 0$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/cosin-h3.svg' | relative_url }}" alt="Hình 3 — Tam giác vuông ABC với góc C chia làm ba góc 30 độ">
  <figcaption>Hình 3</figcaption>
</figure>

Vẽ tam giác vuông $ABC$ có $AC = 3$, $BC = 4$, $\angle ACB = 90^\circ$. Chia góc $ACB$ thành 3 góc bằng nhau: $\angle ACK = \angle KCH = \angle HCB = 30^\circ$. Đặt $CK = x$, $CH = y$ (hình 3).

Áp dụng ĐL hàm số côsin đối với các tam giác $ACK, KCH, HCB$ ta có:
$$AK = \sqrt{9 + x^2 - 3x\sqrt{3}}, \qquad KH = \sqrt{x^2 + y^2 - xy\sqrt{3}},$$
$$BH = \sqrt{16 + y^2 - 4y\sqrt{3}}, \qquad AB = 5.$$

Từ các đẳng thức trên và $AK + KH + HB \ge AB = 5$, ta có bất đẳng thức cần chứng minh. Đẳng thức xảy ra khi các điểm $K, H$ thuộc đoạn thẳng $AB$.

Bây giờ nếu $\angle ACB = 135^\circ$ và $\angle ACK = \angle KCH = \angle HCB = 45^\circ$, $BC = 1$, $AC = \sqrt{2}$, ta có bất đẳng thức:
$$\sqrt{2 + x^2 - 2x} + \sqrt{x^2 + y^2 - xy\sqrt{2}} + \sqrt{y^2 + 1 - y\sqrt{2}} \ge \sqrt{5}.$$

Ba bài toán trên minh họa cho việc sử dụng ĐL hàm số côsin để chứng minh hoặc sáng tạo ra các BĐT từ trường hợp đơn giản (một tam giác) đến phức tạp (hai, ba tam giác kề nhau). Bằng cách tương tự chắc các bạn có thể phát hiện ra nhiều BĐT mới.
