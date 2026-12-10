---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp: Được điểm 10! & Khi nào diện tích lớn nhất?"
slug: "14-sai-lam-o-dau-khi-nao-dien-tich-lon-nhat"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 501
month: 3
year: 2019
magazine_pages: "47"
lang: vi
permalink: /thtt/501/14-sai-lam-o-dau-khi-nao-dien-tich-lon-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Được điểm 10!
*(Đề đăng trên TH&TT số 497, tháng 11 năm 2018)*

**Phân tích.** Bạn *Mỹ Linh* đã phạm hai sai lầm là: Thứ nhất, khi đặt $t = \dfrac{x}{y}$, $t \in \mathbb{R}$ là chưa đúng mà điều kiện của $t$ là $t < -\sqrt{3}$ hoặc $t > \sqrt{3}$. Thứ hai, chưa kiểm tra có $x, y$ để $P = -6, P = 3$ hay không mà đã kết luận.

**Lời giải đúng.** Với $x^2 - 3y^2 = 1$, ta có:
$$P = \frac{3y^2 + 12xy + x^2 + 1}{2xy + 2x^2 - 1} = \frac{3y^2 + 12xy + x^2 + x^2 - 3y^2}{2xy + 2x^2 - (x^2 - 3y^2)} = \frac{2x^2 + 12xy}{x^2 + 2xy + 3y^2}.$$
Với $y = 0$, ta có $P = 2$.

Với $y \ne 0$ thì $P = \dfrac{2\left(\dfrac{x}{y}\right)^2 + 12\dfrac{x}{y}}{\left(\dfrac{x}{y}\right)^2 + 2\dfrac{x}{y} + 3}$.

Đặt $t = \dfrac{x}{y}$, do $x^2 - 3y^2 = 1 \iff x^2 = 3y^2 + 1 > 3y^2 \Rightarrow t^2 > 3 \iff \left[\begin{array}{l} t < -\sqrt{3} \\ t > \sqrt{3}. \end{array}\right.$

Khi đó $P = \dfrac{2t^2 + 12t}{t^2 + 2t + 3}$. Xét hàm số $f(t) = \dfrac{2t^2 + 12t}{t^2 + 2t + 3}$ trên $\mathbb{R} \setminus [-\sqrt{3}; \sqrt{3}]$. Ta có:
$$f'(t) = \frac{-8t^2 + 12t + 36}{(t^2 + 2t + 3)^2}, \qquad f'(t) = 0 \iff -8t^2 + 12t + 36 = 0 \iff t = \frac{-3}{2}, t = 3.$$

**Bảng biến thiên:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-14-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t)">
</figure>

Ta thấy $-\dfrac{3 + 5\sqrt{3}}{2} < f(t) \le 3$ với mọi $t \in \mathbb{R} \setminus [-\sqrt{3}; \sqrt{3}]$. Suy ra $\max f(t) = f(3) = 3$ và $f(t)$ không có giá trị nhỏ nhất trên $\mathbb{R} \setminus [-\sqrt{3}; \sqrt{3}]$.

Mà $P = f(t) \Rightarrow \max P = 3$ khi $x = \pm\dfrac{3}{\sqrt{6}}, y = \pm\dfrac{1}{\sqrt{6}}$ và $P$ không có giá trị nhỏ nhất. Chọn đáp án C.

*KIHIVI*

---

### Khi nào diện tích lớn nhất?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/ill-khi-nao-dien-tich-lon-nhat.webp' | relative_url }}" alt="Minh họa bài toán Khi nào diện tích lớn nhất">
</figure>

Trong giờ học Toán, Thầy giáo cho học sinh làm bài toán:

**Bài toán.** *Trong mặt phẳng tọa độ $Oxy$ cho các điểm $I(1; 3)$, $M(2; 5)$, $A(2; 2)$. Gọi $(C)$ là đường tròn tâm $I$ bán kính $IM$. Viết phương trình đường thẳng $\Delta$ đi qua $A$ và cắt $(C)$ tại $P, Q$ sao cho $\triangle IPQ$ có diện tích lớn nhất.*

Sau một lúc suy nghĩ, bạn *Phong* xung phong lên bảng làm, lời giải của bạn *Phong* như sau:

> Ta có: $R = IM = \sqrt{5} > IA = \sqrt{2}$. Diện tích $\triangle IPQ$ là:
> $$S = \frac{1}{2}IP \cdot IQ \sin\widehat{PIQ} = \frac{1}{2}R \cdot R\sin\widehat{PIQ} = \frac{5}{2}\sin\widehat{PIQ} \le \frac{5}{2}.$$
> $S = \dfrac{5}{2}$ khi $\sin\widehat{PIQ} = 1$ hay khi $IP \perp IQ$, khi đó $\triangle PIQ$ vuông cân tại $I$. Gọi $H$ là trung điểm của $PQ$ thì $IH = d(I, \Delta) = R\sin 45^\circ = \sqrt{\dfrac{5}{2}}$. Vậy đường thẳng $\Delta$ cần tìm đi qua $A$ và cách điểm $I$ một khoảng bằng $\sqrt{\dfrac{5}{2}}$. Gọi phương trình của $\Delta$ là $a(x - 2) + b(y - 2) = 0$ ($a^2 + b^2 \ne 0$). Ta có:
> $$d(I, \Delta) = \frac{|a(1 - 2) + b(3 - 2)|}{\sqrt{a^2 + b^2}} = \sqrt{\frac{5}{2}} \iff 2(a - b)^2 = 5(a^2 + b^2) \iff 3a^2 + 4ab + 3b^2 = 0$$
> $$\iff a^2 + b^2 + 2(a + b)^2 = 0.$$
> Phương trình này vô nghiệm. Vậy không có đường thẳng nào $\Delta$ thỏa mãn bài toán.

*Theo bạn, bạn Phong làm có đúng không, nếu không lời giải của bạn thế nào?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
