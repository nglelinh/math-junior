---
layout: thtt_article
title: "Mở rộng công thức côsin"
slug: "05-mo-rong-cong-thuc-cosin"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Vũ Hoàng Thái"
issue: 118
month: "3–4"
year: 1981
magazine_pages: "15–16"
lang: vi
permalink: /thtt/118/05-mo-rong-cong-thuc-cosin/
---

Trong báo *Toán học và Tuổi trẻ* số 90 (tháng 3-1976) đã đăng bài «Công thức côsin», trong đó tôi đã chứng minh công thức côsin cho hình tứ diện. Trong bài đó, công thức côsin được chứng minh bằng hình học và có dùng đến công thức côsin của góc tam diện (hay công thức côsin của tam giác cầu).

Trong bài này tôi chứng minh lại công thức côsin cho hình tứ diện đó bằng đại số vectơ mà không dùng đến công thức côsin của góc tam diện.

Giả sử trong không gian ta có một hình tứ diện $A_0 A_1 A_2 A_3$ (hình 1), nếu ta đặt các vectơ

$$\overrightarrow{A_0 A_1} = \vec{a}_1, \qquad \overrightarrow{A_0 A_2} = \vec{a}_2, \qquad \overrightarrow{A_0 A_3} = \vec{a}_3,$$

thì các vectơ $\overrightarrow{A_1 A_2}, \overrightarrow{A_1 A_3}$ lần lượt sẽ là $\vec{a}_2 - \vec{a}_1$, $\vec{a}_3 - \vec{a}_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/118/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Tứ diện A0A1A2A3 với các vectơ cạnh a1, a2, a3">
  <figcaption>Hình 1</figcaption>
</figure>

Ta gọi $\vec{s}_0, \vec{s}_1, \vec{s}_2, \vec{s}_3$ lần lượt là các vectơ diện tích (các vectơ mà môđun của chúng tương ứng bằng các diện tích của các tam giác của tứ diện còn hướng của chúng được xác định bởi các tích vectơ trong các công thức $(1)$ sau đây) của các tam giác lần lượt đối diện với các đỉnh $A_0, A_1, A_2, A_3$.

Ta có:

$$\begin{cases}
\vec{s}_1 = \dfrac{1}{2}[\vec{a}_2, \vec{a}_3], \\
\vec{s}_2 = \dfrac{1}{2}[\vec{a}_3, \vec{a}_1], \\
\vec{s}_3 = \dfrac{1}{2}[\vec{a}_1, \vec{a}_2].
\end{cases} \tag{1}$$

Và:

$$\begin{aligned}
\vec{s}_0 &= \frac{1}{2}[(\vec{a}_2 - \vec{a}_1), (\vec{a}_3 - \vec{a}_1)] \\
&= \frac{1}{2}\left([\vec{a}_2, \vec{a}_3] - [\vec{a}_2, \vec{a}_1] - [\vec{a}_1, \vec{a}_3]\right) \\
&= \frac{1}{2}\left([\vec{a}_2, \vec{a}_3] + [\vec{a}_1, \vec{a}_2] + [\vec{a}_3, \vec{a}_1]\right). \tag{2}
\end{aligned}$$

Thay các công thức $(1)$ vào công thức $(2)$ ta có:

$$\vec{s}_0 = \vec{s}_1 + \vec{s}_2 + \vec{s}_3. \tag{3}$$

Bình phương hai vế công thức $(3)$ ta có:

$$s_0^2 = \sum_{i=1}^3 s_i^2 + 2\sum_{\substack{j=1,2;\; k=2,3 \\ j < k}} s_j s_k \cos(\vec{s}_j, \vec{s}_k). \tag{4}$$

Từ các công thức $(1)$ ta thấy rằng các vectơ $\vec{s}_1, \vec{s}_2, \vec{s}_3$ tạo thành một góc tam diện **bù với** góc tam diện tạo thành bởi các vectơ $\vec{a}_1, \vec{a}_2, \vec{a}_3$. Vì vậy nếu ký hiệu $(s_j, s_k)$ ($j = 1, 2;\; k = 2, 3;\; j < k$) là các góc phẳng của các nhị diện tạo thành bởi các tam giác có các diện tích $s_1, s_2, s_3$ thì các góc tạo thành bởi các cặp vectơ $(\vec{s}_j, \vec{s}_k)$ ($j = 1, 2;\; k = 2, 3;\; j < k$) sẽ bù với các góc phẳng của các góc nhị diện $(s_j, s_k)$, tức là:

$$(\vec{s}_j, \vec{s}_k) + (s_j, s_k) = \pi \qquad (j = 1, 2;\; k = 2, 3;\; j < k). \tag{5}$$

Từ các công thức $(4)$ và $(5)$ ta có:

$$s_0^2 = \sum_{i=1}^3 s_i^2 - 2\sum_{\substack{j=1,2;\; k=2,3 \\ j < k}} s_j s_k \cos(s_j, s_k) \tag{6}$$

hoặc:

$$s_0^2 = s_1^2 + s_2^2 + s_3^2 - 2\left[s_1 s_2 \cos(s_1, s_2) + s_1 s_3 \cos(s_1, s_3) + s_2 s_3 \cos(s_2, s_3)\right]. \tag{6'}$$

Ta gọi đó là **công thức côsin cho hình tứ diện**.

Nếu tứ diện $A_0 A_1 A_2 A_3$ là một tứ diện vuông, và $A_0$ là đỉnh góc vuông của tứ diện đó thì công thức $(6')$ khi đó có dạng sau:

$$s_0^2 = s_1^2 + s_2^2 + s_3^2.$$

Ta gọi đó là **công thức Pitago cho hình tứ diện vuông**.

### Chú thích

Ký hiệu $[\vec{a}_1, \vec{a}_2]$ là **tích vectơ** (tích có hướng) của hai vectơ $\vec{a}_1$ và $\vec{a}_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/118/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Tích vectơ có hướng của hai vectơ a1 và a2">
  <figcaption>Hình 2</figcaption>
</figure>

Tích vectơ của hai vectơ $\vec{a}_1$ và $\vec{a}_2$ là một vectơ $\vec{s}$ (chú ý thứ tự của $\vec{a}_1$ và $\vec{a}_2$):

$$\vec{s} = [\vec{a}_1, \vec{a}_2]$$

mà môđun của vectơ $\vec{s}$ (ký hiệu $|\vec{s}| = s$) bằng diện tích của hình bình hành mà hai cạnh của nó là hai vectơ $\vec{a}_1$ và $\vec{a}_2$; còn hướng của vectơ $\vec{s}$ vuông góc với mặt phẳng xác định bởi $\vec{a}_1$ và $\vec{a}_2$ và chiều của $\vec{s}$ được xác định theo chiều tiến của cái vặn nút chai khi xoay từ vectơ $\vec{a}_1$ đến $\vec{a}_2$ (hình 2). Nếu thay đổi thứ tự giữa $\vec{a}_1$ và $\vec{a}_2$ thì chiều của vectơ $\vec{s}$ sẽ đổi ngược lại, tức là:

$$[\vec{a}_2, \vec{a}_1] = -[\vec{a}_1, \vec{a}_2] = -\vec{s}.$$

Như vậy nếu gọi $\alpha$ là góc giữa hai vectơ $\vec{a}_1$ và $\vec{a}_2$ thì ta có:

$$|\vec{s}| = |\vec{a}_1| \cdot |\vec{a}_2| \sin\alpha \qquad \text{hay} \qquad s = a_1 a_2 \sin(\vec{a}_1, \vec{a}_2).$$

Tích vectơ của một vectơ với một vectơ tổng:

$$\vec{s} = [\vec{a}, (\vec{a}_1 + \vec{a}_2)] = [\vec{a}, \vec{a}_1] + [\vec{a}, \vec{a}_2].$$

Tích vectơ của hai vectơ tổng:

$$\vec{v} = [(\vec{a}_1 - \vec{a}_2), (\vec{b}_1 - \vec{b}_2)] = [\vec{a}_1, \vec{b}_1] - [\vec{a}_1, \vec{b}_2] - [\vec{a}_2, \vec{b}_1] + [\vec{a}_2, \vec{b}_2].$$
