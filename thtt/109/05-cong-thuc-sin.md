---
layout: thtt_article
title: "Công thức sin"
slug: "05-cong-thuc-sin"
section: "Tìm hiểu sâu thêm toán học phổ thông"
category: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Vũ Hoàng Thái"
issue: 109
month: 4
year: 1979
magazine_pages: "11–13"
pages: "Tr. 11–13"
lang: vi
permalink: /thtt/109/05-cong-thuc-sin/
prev_url: /thtt/109/04-de-ra-ky-nay-109/
next_url: /thtt/109/06-vai-van-de-ve-so-sanh-cac-so/
---

Ta đã biết trong hình học phẳng, nếu cho một tam giác $ABC$, gọi các cạnh đối diện với các đỉnh $A, B, C$ lần lượt là $a, b, c$ thì ta có công thức sau:

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}. \tag{1}$$

Nếu ta ký hiệu các góc $A, B, C$ lần lượt là $(b, c)$, $(a, c)$, $(a, b)$ thì ta có thể viết công thức (1) như sau:

$$\frac{a}{\sin(b, c)} = \frac{b}{\sin(a, c)} = \frac{c}{\sin(a, b)}. \tag{1'}$$

Đó là *công thức sin cho tam giác*. Công thức đó cho ta thấy *mối liên hệ giữa các cạnh và các góc trong một tam giác*.

Như vậy, một vấn đề được đặt ra là: trong hình học không gian hãy tìm mối liên hệ giữa các mặt và các góc nhị diện của một góc tam diện, cũng như mối liên hệ giữa các mặt và các góc của một tứ diện.

Trong không gian, cho một góc tam diện $Oa_1 a_2 a_3$ (hình 1). Gọi các mặt đối diện với các cạnh $a_1, a_2, a_3$ lần lượt là $(a_2, a_3)$, $(a_1, a_3)$, $(a_1, a_2)$ và các góc phẳng của các góc nhị diện có các cạnh $a_1, a_2, a_3$ lần lượt là $\alpha_1, \alpha_2, \alpha_3$ thì như đã biết, ta có công thức sau:

$$\cos(a_2, a_3) = \cos(a_1, a_2)\cos(a_1, a_3) + \sin(a_1, a_2)\sin(a_1, a_3)\cos\alpha_1. \tag{2}$$

Đó là *công thức côsin cho góc tam diện*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/109/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Góc tam diện Oa1a2a3">
  <figcaption>Hình 1</figcaption>
</figure>

Từ công thức (2) ta có:

$$\sin(a_1, a_2)\sin(a_1, a_3)\cos\alpha_1 = \cos(a_2, a_3) - \cos(a_1, a_2)\cos(a_1, a_3).$$

Bình phương hai vế ta có:

$$\sin^2(a_1, a_2)\sin^2(a_1, a_3)\cos^2\alpha_1 = \cos^2(a_2, a_3) + \cos^2(a_1, a_2)\cos^2(a_1, a_3) - 2\cos(a_1, a_2)\cos(a_1, a_3)\cos(a_2, a_3). \tag{3}$$

Thay $\cos^2\alpha_1 = 1 - \sin^2\alpha_1$, $\cos^2(a_1, a_2) = 1 - \sin^2(a_1, a_2)$, $\cos^2(a_1, a_3) = 1 - \sin^2(a_1, a_3)$, $\cos^2(a_2, a_3) = 1 - \sin^2(a_2, a_3)$ vào (3) ta có:

$$\sin^2(a_1, a_2)\sin^2(a_1, a_3)(1 - \sin^2\alpha_1) = 1 - \sin^2(a_2, a_3) + \left[1 - \sin^2(a_1, a_2)\right]\left[1 - \sin^2(a_1, a_3)\right] - 2\cos(a_1, a_2)\cos(a_1, a_3)\cos(a_2, a_3).$$

Từ đó ta có:

$$\sin^2(a_1, a_2)\sin^2(a_1, a_3)\sin^2\alpha_1 = \sin^2(a_1, a_2) + \sin^2(a_1, a_3) + \sin^2(a_2, a_3) + 2\cos(a_1, a_2)\cos(a_1, a_3)\cos(a_2, a_3) - 2.$$

Chia cả hai vế cho $\sin^2(a_1, a_2)\sin^2(a_1, a_3)\sin^2(a_2, a_3)$ ta có:

$$\frac{\sin^2\alpha_1}{\sin^2(a_2, a_3)} = \frac{\sin^2(a_1, a_2) + \sin^2(a_1, a_3) + \sin^2(a_2, a_3) + 2\cos(a_1, a_2)\cos(a_1, a_3)\cos(a_2, a_3) - 2}{\sin^2(a_1, a_2)\sin^2(a_1, a_3)\sin^2(a_2, a_3)}. \tag{4}$$

Ta thấy đẳng thức (4) đối xứng đối với các mặt $(a_1, a_2)$, $(a_1, a_3)$ và $(a_2, a_3)$ và vì vai trò bình đẳng giữa các góc $\alpha_1, \alpha_2, \alpha_3$, nên từ đó có thể suy ra công thức sau:

$$\frac{\sin\alpha_1}{\sin(a_2, a_3)} = \frac{\sin\alpha_2}{\sin(a_1, a_3)} = \frac{\sin\alpha_3}{\sin(a_1, a_2)}. \tag{5}$$

Ta gọi đó là *công thức sin cho góc tam diện*. Công thức đó cho ta thấy *mối liên hệ giữa các mặt và các góc nhị diện của một góc tam diện*.

Từ công thức đó ta dễ dàng đưa đến công thức xác định mối liên hệ giữa các cạnh và các góc của một tam giác cầu (tam giác vẽ trên mặt cầu, các cạnh của nó là các cung tròn của các đường tròn lớn của mặt cầu đó).

Giả sử ta có tam giác cầu $ABC$ thuộc mặt cầu tâm $O$ bán kính $R$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/109/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Tam giác cầu ABC trên mặt cầu tâm O bán kính R">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi các cạnh (tức các cung tròn) đối diện với các đỉnh $A, B, C$ lần lượt là $a, b, c$ và các góc $\alpha = \widehat{BOC}$, $\beta = \widehat{AOC}$, $\gamma = \widehat{AOB}$ thì ta có:

$$\alpha = \frac{a}{R}, \qquad \beta = \frac{b}{R}, \qquad \gamma = \frac{c}{R} \qquad (\alpha, \beta, \gamma \text{ đo bằng rađian}). \tag{6}$$

Còn các góc $A, B, C$ của tam giác cầu $ABC$ là các góc phẳng của các góc nhị diện lần lượt có cạnh là $OA, OB, OC$ của góc tam diện $OABC$ (đỉnh $O$).

Như vậy, áp dụng công thức (5) cho góc tam diện $OABC$ ta có:

$$\frac{\sin A}{\sin\alpha} = \frac{\sin B}{\sin\beta} = \frac{\sin C}{\sin\gamma}. \tag{7}$$

Thay (6) vào (7) ta có:

$$\frac{\sin A}{\sin(a/R)} = \frac{\sin B}{\sin(b/R)} = \frac{\sin C}{\sin(c/R)}. \tag{8}$$

Đó là *công thức sin cho tam giác cầu*. Công thức đó cho ta thấy *mối liên hệ giữa các cạnh và các góc của một tam giác cầu*.

Bây giờ ta tìm một công thức cho thấy mối liên hệ giữa các mặt và các góc của một hình tứ diện.

Giả sử trong không gian, cho hình tứ diện $A_0 A_1 A_2 A_3$. Gọi các cạnh đối diện với các cặp đỉnh $A_i, A_j$ là $a_{ij}$ (hoặc $a_{ji}$) và các góc phẳng của các góc nhị diện có các cạnh $A_i A_j$ là $\alpha_{ij}$ (hoặc $\alpha_{ji}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/109/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Tứ diện A0A1A2A3">
  <figcaption>Hình 3</figcaption>
</figure>

Áp dụng công thức (5) cho góc tam diện đỉnh $A_1$ ta có:

$$\frac{\sin\alpha_{13}}{\sin(a_{03}, a_{23})} = \frac{\sin\alpha_{12}}{\sin(a_{02}, a_{32})} = \frac{\sin\alpha_{02}}{\sin(a_{02}, a_{03})}. \tag{9}$$

Nhân lần lượt cả tử số và mẫu số của phân số thứ nhất với $a_{03}$ và $a_{23}$, phân số thứ hai với $a_{02}$ và $a_{23}$, phân số thứ ba với $a_{02}$ và $a_{03}$ và gọi $s_0, s_1, s_2, s_3$ lần lượt là các diện tích của các tam giác đối diện với các đỉnh $A_0, A_1, A_2, A_3$ của hình tứ diện thì từ (9) ta có:

$$\frac{s_3}{a_{30} a_{32} \sin\alpha_{31}} = \frac{s_2}{a_{20} a_{23} \sin\alpha_{21}} = \frac{s_0}{a_{02} a_{03} \sin\alpha_{01}}. \tag{9'}$$

Tương tự, áp dụng công thức (5) cho góc tam diện đỉnh $A_2$ ta có:

$$\frac{s_3}{a_{30} a_{31} \sin\alpha_{32}} = \frac{s_1}{a_{10} a_{13} \sin\alpha_{12}} = \frac{s_0}{a_{01} a_{03} \sin\alpha_{02}}. \tag{10}$$

Cũng áp dụng công thức (5) cho góc tam diện đỉnh $A_3$ ta có:

$$\frac{s_2}{a_{20} a_{21} \sin\alpha_{23}} = \frac{s_1}{a_{10} a_{12} \sin\alpha_{13}} = \frac{s_0}{a_{01} a_{02} \sin\alpha_{03}}. \tag{11}$$

Từ (9') và (10) ta có:

$$\frac{s_0^2}{a_{01} a_{02} a_{03} \sin\alpha_{01} \sin\alpha_{02}} = \frac{s_3^2}{a_{30} a_{31} a_{32} \sin\alpha_{31} \sin\alpha_{32}}.$$

Chia cả hai vế cho $\sin\alpha_{03}$ ta có:

$$\frac{s_0^2}{a_{01} a_{02} a_{03} \sin\alpha_{01} \sin\alpha_{02} \sin\alpha_{03}} = \frac{s_3^2}{a_{30} a_{31} a_{32} \sin\alpha_{30} \sin\alpha_{31} \sin\alpha_{32}}. \tag{12}$$

Tương tự, từ (9') và (11) ta có:

$$\frac{s_0^2}{a_{01} a_{02} a_{03} \sin\alpha_{01} \sin\alpha_{02} \sin\alpha_{03}} = \frac{s_2^2}{a_{20} a_{21} a_{23} \sin\alpha_{20} \sin\alpha_{21} \sin\alpha_{23}}. \tag{13}$$

Và cũng như vậy, từ (10) và (11) ta có:

$$\frac{s_0^2}{a_{01} a_{02} a_{03} \sin\alpha_{01} \sin\alpha_{02} \sin\alpha_{03}} = \frac{s_1^2}{a_{10} a_{12} a_{13} \sin\alpha_{10} \sin\alpha_{12} \sin\alpha_{13}}. \tag{14}$$

Từ các đẳng thức (12), (13) và (14) ta có:

$$\begin{aligned}
\frac{s_0^2}{a_{01} a_{02} a_{03} \sin\alpha_{01} \sin\alpha_{02} \sin\alpha_{03}} &= \frac{s_1^2}{a_{10} a_{12} a_{13} \sin\alpha_{10} \sin\alpha_{12} \sin\alpha_{13}} \\
&= \frac{s_2^2}{a_{20} a_{21} a_{23} \sin\alpha_{20} \sin\alpha_{21} \sin\alpha_{23}} \\
&= \frac{s_3^2}{a_{30} a_{31} a_{32} \sin\alpha_{30} \sin\alpha_{31} \sin\alpha_{32}}.
\end{aligned} \tag{15}$$

Ta có thể viết (15) như sau:

$$\frac{s_0^2}{\displaystyle\prod_{i=1,2,3} a_{0i}\sin\alpha_{0i}} = \frac{s_1^2}{\displaystyle\prod_{j=0,2,3} a_{1j}\sin\alpha_{1j}} = \frac{s_2^2}{\displaystyle\prod_{k=0,1,3} a_{2k}\sin\alpha_{2k}} = \frac{s_3^2}{\displaystyle\prod_{m=0,1,2} a_{3m}\sin\alpha_{3m}}.$$

Đó là *công thức sin cho hình tứ diện*. Công thức đó cho ta thấy *mối liên hệ giữa các mặt, các cạnh và các góc của một hình tứ diện*.
