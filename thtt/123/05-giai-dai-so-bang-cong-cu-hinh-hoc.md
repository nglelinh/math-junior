---
layout: thtt_article
title: "Giải đại số bằng công cụ hình học"
slug: "05-giai-dai-so-bang-cong-cu-hinh-hoc"
section: "Tìm hiểu sâu thêm"
author: "Nguyễn Phương Mai (lớp 11 chuyên toán, ĐHSP Vinh)"
issue: 123
month: "1–2"
year: 1982
magazine_pages: "12–14"
lang: vi
permalink: /thtt/123/05-giai-dai-so-bang-cong-cu-hinh-hoc/
---

Lâu nay trong quá trình học tập chúng ta rất hay dùng công cụ đại số để giải hình học, nhưng việc giải đại số bằng công cụ hình học thì còn ít. Học tập ở trường chúng tôi rất thích dùng công cụ hình học để giải đại số, bởi vì nhiều bài toán đại số mà chỉ đơn thuần dùng công cụ đại số để giải thì rất khó, nhưng khi đã chuyển nó sang dạng hình học thì rất đơn giản. Trong bài báo này tôi muốn giới thiệu với các bạn vài bài toán đại số và dùng hình học để giải.

## Bài 1

**Đề bài.** Chứng minh bất đẳng thức

$$\sqrt{c(a - c)} + \sqrt{c(b - c)} \leqslant \sqrt{ab}$$

*(bài thi vào đại học năm 1980).*

**Lời giải.** Ta dựng tam giác $ABC$ có $AB = \sqrt{a}$, $AC = \sqrt{b}$, đường cao $AH = \sqrt{c}$. Theo định lí Pi-ta-go ta có ngay

$$BH = \sqrt{a - c}, \qquad CH = \sqrt{b - c}.$$

Như vậy vế trái của bất đẳng thức cần chứng minh chính bằng hai lần tổng diện tích của hai tam giác $AHB$ và $AHC$, tức là bằng hai lần diện tích tam giác $ABC$. Mặt khác, hai lần diện tích tam giác $ABC$ không lớn hơn tích $AB \cdot AC = \sqrt{ab}$. Bất đẳng thức được chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-05-bai1.svg' | relative_url }}" alt="Hình vẽ Bài 1: Tam giác ABC có AB = căn a, AC = căn b, đường cao AH = căn c">
  <figcaption>Hình minh họa Bài 1</figcaption>
</figure>

## Bài 2

**Đề bài.** Tìm giá trị bé nhất của hàm số

$$y = \sqrt{x^2 - x + 1} + \sqrt{x^2 + x + 1}.$$

**Lời giải.** Ta biến đổi

$$y = \sqrt{\left(x - \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2} + \sqrt{\left(x + \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2}.$$

Trong hệ trục tọa độ $xOy$ ta lấy các điểm $A(-1/2,\; \sqrt{3}/2)$, $B(1/2,\; \sqrt{3}/2)$, $M(x,\; 0)$, thì ta có

$$y = BM + AM.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-05-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2: Điểm A(-1/2, căn 3 / 2), B(1/2, căn 3 / 2) và M(x, 0) trên trục Ox">
  <figcaption>Hình minh họa Bài 2</figcaption>
</figure>

Bài toán của ta trở thành bài toán hình học: Cho tam giác $ABM$ có các đỉnh $A$ và $B$ cố định, còn đỉnh $M$ chạy trên đường thẳng song song với cạnh $AB$. Tìm vị trí của $M$ để chu vi tam giác $ABM$ nhỏ nhất. Bài toán này rất đơn giản, chu vi tam giác $AMB$ đạt nhỏ nhất khi tam giác $MAB$ cân $\Rightarrow x = 0 \Rightarrow y_{\min} = 2$.

## Bài 3

**Đề bài.** Cho $a, b, c, d$ là các số thực sao cho

$$\begin{aligned}
a^2 + b^2 &= 1, \tag{1} \\
c + d &= 3. \tag{2}
\end{aligned}$$

Chứng minh bất đẳng thức

$$ac + bd + cd \leqslant \frac{9 + 6\sqrt{2}}{4}.$$

**Lời giải.** Đây là bài toán nếu giải bằng đại số thì khó, bởi vì vế trái bất đẳng thức không đối xứng và vế phải là số phức tạp. Bây giờ ta giải bằng hình học.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-05-bai3.svg' | relative_url }}" alt="Hình vẽ Bài 3: Đường tròn tâm O bán kính 1 và đường thẳng x + y = 3, khoảng cách ngắn nhất AB">
  <figcaption>Hình minh họa Bài 3</figcaption>
</figure>

Quĩ tích những điểm $M(a, b)$ thỏa mãn $(1)$ là đường tròn tâm $O$ bán kính $1$.

Quĩ tích những điểm $N(c, d)$ thỏa mãn $(2)$ là đường thẳng $y = -x + 3$.

Mặt khác bất đẳng thức đã cho tương đương với

$$\begin{aligned}
\frac{20 - 11 + 6\sqrt{2}}{4} &\geqslant ac + bd + cd \\
\iff 10 - 2(ac + bd + cd) &\geqslant \frac{11 - 6\sqrt{2}}{2}. \tag{3}
\end{aligned}$$

Thay $a^2 + b^2 = 1$ và $9 - 2cd = c^2 + d^2$ vào $(3)$ ta có:

$$\begin{aligned}
a^2 + b^2 + c^2 + d^2 - 2ac - 2bd &\geqslant \frac{(3 - \sqrt{2})^2}{2} \\
\iff (a - c)^2 + (b - d)^2 &\geqslant \frac{(3 - \sqrt{2})^2}{2} \\
\iff \sqrt{(a - c)^2 + (b - d)^2} &\geqslant \frac{3 - \sqrt{2}}{\sqrt{2}}.
\end{aligned}$$

Vế trái của bất đẳng thức là đoạn $MN$ với $M$ thuộc đường tròn, $N$ thuộc đường thẳng. Vế phải là đoạn $AB$. Ta luôn có $MN \geqslant AB$, suy ra điều phải chứng minh.

## Bài 4

**Đề bài.** Giải hệ phương trình

$$\begin{cases}
x = \sqrt{y^2 - a^2} + \sqrt{z^2 - a^2} \\
y = \sqrt{z^2 - b^2} + \sqrt{x^2 - b^2} \\
z = \sqrt{x^2 - c^2} + \sqrt{y^2 - c^2}.
\end{cases}$$

**Lời giải.** Cho $a, b, c$ lớn hơn không và $\frac{1}{a} + \frac{1}{b} > \frac{1}{c}$, $\frac{1}{b} + \frac{1}{c} > \frac{1}{a}$, $\frac{1}{c} + \frac{1}{a} > \frac{1}{b}$. Dựng tam giác $ABC$ có $AC = y$, $BC = z$, đường cao hạ từ $C$ bằng $a$. Theo phương trình $(1)$, ta có $AB = x$. Dựng tam giác $A_1B_1C_1$ có $A_1B_1 = x$, $C_1B_1 = z$, đường cao hạ từ $B_1$ bằng $b$. Theo phương trình $(2)$, ta có $A_1C_1 = y$. Dựng tam giác $A_2B_2C_2$ có $A_2B_2 = x$, $C_2A_2 = y$, đường cao hạ từ $A_2$ bằng $c$. Theo phương trình $(3)$ thì $B_2C_2$ bằng $z$.

Các tam giác $ABC, A_1B_1C_1, A_2B_2C_2$ bằng nhau nên chúng có diện tích bằng nhau

$$ax = by = cz = 2S \tag{*}$$

($S$ là diện tích mỗi tam giác).

Ba tam giác nói trên được ghép lại thành tam giác $ABC$ có các cạnh $x, y, z$ và các đường cao tương ứng với các cạnh đó là $a, b, c$. Ta tính các cạnh của tam giác theo $a, b, c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-05-bai4.svg' | relative_url }}" alt="Hình vẽ Bài 4: Tam giác ABC có các cạnh x, y, z và ba đường cao tương ứng a, b, c">
  <figcaption>Hình minh họa Bài 4</figcaption>
</figure>

Theo công thức Hêrông, ta có

$$S = \sqrt{p(p - x)(p - y)(p - z)}.$$

Mà $p = \dfrac{x + y + z}{2} = S\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$ do $(*)$, nên

$$\begin{aligned}
S &= S^2 \sqrt{\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)\left(\frac{1}{b} + \frac{1}{c} - \frac{1}{a}\right)\left(\frac{1}{c} + \frac{1}{a} - \frac{1}{b}\right)\left(\frac{1}{a} + \frac{1}{b} - \frac{1}{c}\right)} \\
\Rightarrow S &= \frac{1}{\sqrt{\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)\left(\dfrac{1}{b} + \dfrac{1}{c} - \dfrac{1}{a}\right)\left(\dfrac{1}{c} + \dfrac{1}{a} - \dfrac{1}{b}\right)\left(\dfrac{1}{a} + \dfrac{1}{b} - \dfrac{1}{c}\right)}}.
\end{aligned}$$

Ta tìm được: $x = 2S/a$, $y = 2S/b$, $z = 2S/c$, $S$ được tính bằng công thức trên.

## Bài 5

**Đề bài.** Cho $p, q$ là các số thực sao cho phương trình $x^2 + px + q = 0$ có hai nghiệm thực có trị tuyệt đối không vượt quá $1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

$$P = p^2(p^2 + 2q^2 - 3) + q^2(q^2 - 3).$$

**Lời giải.** Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^2 + px + q = 0$. Theo giả thiết, ta có $|x_1| \leqslant 1$, $|x_2| \leqslant 1$. Vậy

$$-1 \leqslant \frac{x_1 + x_2}{2} = -\frac{p}{2} \leqslant 1,$$

và $f(1) \geqslant 0$, $f(-1) \geqslant 0$.

Vì phương trình có hai nghiệm thực, nên $\Delta \geqslant 0$. Hệ điều kiện được viết lại là

$$\begin{cases}
p^2 - 4q \geqslant 0 \\
-2 \leqslant p \leqslant 2 \\
1 + p + q \geqslant 0 \\
1 - p + q \geqslant 0.
\end{cases}$$

Ta biểu diễn miền nghiệm của hệ trên mặt phẳng $pOq$. Phần mặt phẳng bị gạch kể cả biên là miền nghiệm của hệ.

Ta có thể viết

$$P = (p^2 + q^2)^2 - 3(p^2 + q^2).$$

Đặt $u = p^2 + q^2$. Đây là phương trình đường tròn có tâm là $O$ và bán kính biến thiên trên miền nghiệm của hệ trên. Nhìn trên đồ thị ta thấy $u_{\max}$ khi đường tròn đi qua hai điểm $(-2, 1)$ và $(2, 1) \Rightarrow \sqrt{u} = \sqrt{5} \Rightarrow u = 5$, và $u_{\min}$ khi $u = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-05-bai5-mien.svg' | relative_url }}" alt="Hình vẽ Bài 5a: Miền nghiệm của hệ bất phương trình trên mặt phẳng pOq">
  <figcaption>Miền nghiệm trên mặt phẳng $pOq$</figcaption>
</figure>

Ta cần tìm giá trị lớn nhất và giá trị nhỏ nhất của $P = u^2 - 3u$ với $0 \leqslant u \leqslant 5$. Ta vẽ đồ thị của hàm số $P = u^2 - 3u$ trên đoạn $[0, 5]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/123/figures/fig-05-bai5-dothi.svg' | relative_url }}" alt="Hình vẽ Bài 5b: Đồ thị hàm số P = u^2 - 3u trên đoạn [0, 5]">
  <figcaption>Đồ thị hàm số $P = u^2 - 3u$ trên $[0, 5]$</figcaption>
</figure>

Nhìn vào đồ thị, ta thấy giá trị lớn nhất của $P$ bằng $10$ và giá trị nhỏ nhất của $P$ bằng $-2{,}25$.

Do khuôn khổ bài báo, tôi chỉ xin trình bày mấy bài toán nhỏ vậy thôi. Mong các bạn trong quá trình học hãy làm quen với phương pháp này, chắc chắn rằng các bạn sẽ thu được nhiều điều thú vị và bổ ích.

## Bài tập tự luyện

Bây giờ xin tặng các bạn hai bài toán:

**1.** Cho $a, b, c, d$ là các số sao cho

$$|a - b| + |a + b| = 2, \qquad c + d = 3.$$

Chứng minh rằng

$$11 - |a^2 - b^2| - 2(cd + ac + bd) \geqslant \frac{1}{2}.$$

**2.** Khảo sát số nghiệm của hệ phương trình theo $a$:

$$\begin{cases}
x^2 - y^2 = 0 \\
(x - a)^2 + y^2 = 1.
\end{cases}$$
