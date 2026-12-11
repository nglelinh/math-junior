---
layout: thtt_article
title: "Áp dụng một tính chất của hàm số liên tục để giải toán"
slug: "02-ap-dung-mot-tinh-chat-cua-ham-so-lien-tuc-de-giai-toan"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Đào Đình Hải"
issue: 101
month: "3–4"
year: 1978
magazine_pages: "3–4"
lang: vi
permalink: /thtt/101/02-ap-dung-mot-tinh-chat-cua-ham-so-lien-tuc-de-giai-toan/
---

Trong chương trình toán ở trường phổ thông không đề cập đến khái niệm hàm số liên tục; tuy nhiên đó là những hàm số rất quen biết đối với các bạn. Một hàm số là liên tục trong một khoảng nào đó, nếu trong khoảng đó đồ thị của nó là một đường liền nét. Định nghĩa chính xác khái niệm hàm số liên tục như sau:

> *«Hàm số $y = f(x)$ được gọi là liên tục trên $[a, b]$ thuộc miền xác định của nó, nếu $\lim\limits_{x \to x_0} f(x) = f(x_0)$ với mọi $x_0 \in [a, b]$.»*

Hàm số liên tục có một tính chất rất có hiệu lực để giải một số bài toán. Tính chất đó là:

> *«Nếu $f(x)$ liên tục trên $[a, b]$ và $f(a) \cdot f(b) < 0$, thì tồn tại ít nhất một điểm $x_0 \in (a, b)$ sao cho $f(x_0) = 0$.»*

Sau đây là vài ví dụ áp dụng tính chất nêu trên.

## Bài toán 1

**Đề bài.** Chứng minh rằng phương trình

$$64 x^6 - 96 x^4 + 36 x^2 - 3 = 0 \tag{1}$$

có nghiệm $x_0$ thỏa mãn điều kiện

$$\frac{\sqrt{2 + \sqrt{2 + \sqrt{2}}}}{2} < x_0 < \frac{\sqrt{2 + \sqrt{2 + \sqrt{3}}}}{2}.$$

*(Bài 9/98, Báo THvTT số 98)*

**Giải.** Đặt $y = 4x^2$ thì $(1)$ trở thành

$$y^3 - 6y^2 + 9y - 3 = 0 \tag{2}$$

và ta phải chứng minh $(2)$ có nghiệm $y_0$ trong khoảng

$$\left(2 + \sqrt{2 + \sqrt{2}},\; 2 + \sqrt{2 + \sqrt{3}}\right).$$

Lại đặt $z = y - 2$ thì $(2)$ trở thành

$$z^3 - 3z - 1 = 0 \tag{3}$$

và ta phải chứng minh $(3)$ có nghiệm $z_0$ thuộc khoảng

$$\left(\sqrt{2 + \sqrt{2}},\; \sqrt{2 + \sqrt{3}}\right).$$

Xét hàm số $f(z) = z^3 - 3z - 1$. $f(z)$ là hàm số liên tục trên $(-\infty, +\infty)$, do đó liên tục trên đoạn $\left[\sqrt{2 + \sqrt{2}},\; \sqrt{2 + \sqrt{3}}\right]$.

Do

$$\sqrt{2 + \sqrt{2}} < \sqrt{3{,}42} < 1{,}85 \qquad \text{và} \qquad \sqrt{2 + \sqrt{2}} > \sqrt{3{,}40} > 1{,}84,$$

nên

$$\begin{aligned}
f\left(\sqrt{2 + \sqrt{2}}\right) &= \left(\sqrt{2 + \sqrt{2}}\right)^3 - 3\sqrt{2 + \sqrt{2}} - 1 \\
&< (1{,}85)^3 - 3 \cdot 1{,}84 - 1 \\
&< 6{,}35 - 5{,}52 - 1 < 0.
\end{aligned}$$

Mặt khác do

$$\sqrt{2 + \sqrt{3}} < \sqrt{3{,}74} < 1{,}94 \qquad \text{và} \qquad \sqrt{2 + \sqrt{3}} > \sqrt{3{,}73} > 1{,}93,$$

nên

$$\begin{aligned}
f\left(\sqrt{2 + \sqrt{3}}\right) &= \left(\sqrt{2 + \sqrt{3}}\right)^3 - 3\sqrt{2 + \sqrt{3}} - 1 \\
&> (1{,}93)^3 - 3 \cdot 1{,}94 - 1 \\
&> 7{,}18 - 5{,}82 - 1 > 0.
\end{aligned}$$

Như vậy ta có $f\left(\sqrt{2 + \sqrt{2}}\right) \cdot f\left(\sqrt{2 + \sqrt{3}}\right) < 0$, nên áp dụng tính chất nêu trên của hàm số liên tục $f(z)$ ta có $f(z)$ phải có nghiệm $z_0$ thuộc khoảng $\left(\sqrt{2 + \sqrt{2}},\; \sqrt{2 + \sqrt{3}}\right)$ (đpcm).

## Bài toán 2

**Đề bài.** Chứng minh rằng nếu $\dfrac{a}{k} + \dfrac{b}{l} + \dfrac{c}{m} = 0$ với $k > l > m > 0$ và $km \le l^2$, thì tam thức bậc hai $f(x) = ax^2 + bx + c$ có nghiệm thuộc $(0, 1)$.

*(Bài 6/98 — Báo THvTT số 98)*

**Giải.** Nếu $a = 0$ thì tam thức trở thành nhị thức $bx + c$, có nghiệm $x_0 = -c/b = m/l$ (do $b/l + c/m = 0$). Vì $l > m > 0$, nên $0 < m/l < 1$, tức là nhị thức có nghiệm thuộc $(0, 1)$.

Nếu $a \ne 0$ thì ta có:

$$\begin{aligned}
f(0) \cdot f\left(\frac{l}{k}\right) &= c\left(a\frac{l^2}{k^2} + b\frac{l}{k} + c\right) \\
&= c\left[\frac{l^2}{k}\left(\frac{a}{k} + \frac{b}{l} + \frac{c}{m}\right) + c\left(1 - \frac{l^2}{km}\right)\right] \\
&= c^2\left(1 - \frac{l^2}{km}\right) \le 0 \qquad (\text{do } km \le l^2 \text{ và } c^2 \ge 0). \tag{1}
\end{aligned}$$

Nếu $c = 0$ thì tam thức trở thành nhị thức $ax^2 + bx$, có nghiệm $x_0 = -b/a = l/k$. Nếu $1 - l^2/km = 0$ mà $c \ne 0$ thì từ $(1)$: $c \cdot f(l/k) = f(0) \cdot f(l/k) = c^2(1 - l^2/km) = 0$, suy ra $f(l/k) = 0$, tức là tam thức cũng có nghiệm $x_0 = l/k$.

Từ giả thiết ta có $0 < l/k < 1$, tức là tam thức có nghiệm thuộc $(0, 1)$. $^{(*)}$

Nếu cả $c$ và $1 - l^2/mk$ đều khác $0$ thì $(1)$ trở thành $f(0) \cdot f(l/k) < 0$. Áp dụng tính chất nói trên của hàm số liên tục $f(x)$ ta có $f(x)$ phải có nghiệm $x_0$ thuộc khoảng $(0, l/k)$, tức là $x_0$ thuộc $(0, 1)$.

> **Chú thích của T.S. $^{(*)}$:** Với bài 6/98, ta hiểu đầu bài nói tam thức bậc hai với nghĩa là $a, b, c \ne 0$ (nếu không thì không còn là tam thức). Khi hiểu được như vậy thì mới đặt được điều kiện $k \ge l > m > 0$ (thay cho điều kiện $k > l > m > 0$). Rõ ràng khi $1 - l^2/km = 0$ thì phải có $k > l$, và như vậy vẫn có $0 < l/k < 1$.

---

Trên đây là hai ví dụ rất gần gũi đối với chúng ta, áp dụng một tính chất của hàm số liên tục. Trong công việc toán học và làm bài tập, chắc chắn rằng các bạn còn gặp nhiều bài toán có thể áp dụng tính chất đó để giải. Một điều thú vị là có bài toán ta không cần xác định cụ thể hàm số nhưng biết nó là hàm số liên tục ta vẫn có thể lợi dụng tính chất của nó. Dưới đây là một ví dụ.

## Bài toán 3

**Đề bài.** Hãy xét xem mệnh đề sau đây có đúng hay không: *«Nếu trong một tam giác mà tổng các khoảng cách từ tâm đường tròn ngoại tiếp đến ba cạnh bằng $3R/2$ ($R$ là bán kính đường tròn ngoại tiếp), thì tam giác đó là tam giác đều».* (Bài toán này báo *Toán học và Tuổi trẻ* đã hai lần đề cập đến và đó là bài toán trích trong một đề thi vào đại học).

**Giải.** Ta dùng phản ví dụ để bác bỏ mệnh đề nêu trên như sau:

Xét tam giác cân $ABC$ có góc $A \ge 90^\circ$ và bán kính đường tròn ngoại tiếp bằng $R$. Gọi khoảng cách từ tâm đường tròn ngoại tiếp $O$ của tam giác đến ba cạnh $BC, CA, AB$ tương ứng là $h_1, h_2, h_3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-02-h1.svg' | relative_url }}" alt="Đường tròn ngoại tiếp tam giác cân ABC với góc A lớn hơn hoặc bằng 90 độ và các khoảng cách h1, h2, h3">
  <figcaption>Tam giác cân $ABC$ ($\widehat{A} \ge 90^\circ$) nội tiếp đường tròn $(O, R)$ và các khoảng cách $h_1, h_2, h_3$</figcaption>
</figure>

Giữ nguyên đường tròn ngoại tiếp tam giác không đổi và cho tam giác biến đổi: $B, C$ tiến dần tới $A$ nhưng tam giác vẫn luôn luôn cân. Rõ ràng khi tam giác biến đổi thì $h_1, h_2, h_3$ tăng dần. Ta cũng có thể nói khi $h_1$ tăng dần thì $h_2$ và $h_3$ tăng dần. Và như vậy hàm số tổng $f(h_1) = h_1 + h_2(h_1) + h_3(h_1)$ không cần xác định cụ thể nó cũng dễ thấy nó là một hàm số liên tục. Từ đó suy ra hàm số

$$\varphi(h_1) = f(h_1) - \frac{3R}{2}$$

là hàm số liên tục. Ta có:

$$\begin{aligned}
\varphi(0) &= 0 + \frac{R\sqrt{2}}{2} + \frac{R\sqrt{2}}{2} - \frac{3R}{2} = \sqrt{2}R - \frac{3R}{2} = \frac{(2\sqrt{2} - 3)R}{2} < 0, \\
\varphi(R) &= R + R + R - \frac{3R}{2} = \frac{3R}{2} > 0.
\end{aligned}$$

Vì $\varphi(0) \cdot \varphi(R) < 0$, nên tồn tại một giá trị $h_1$ thuộc khoảng $(0, R)$ sao cho $\varphi(h_1) = 0$. Khi đó $h_1 + h_2 + h_3 = 3R/2$, nhưng tam giác không phải là đều.

Như vậy bài toán đã được giải quyết mà không cần chỉ ra thật cụ thể tam giác lấy làm phản ví dụ có giá trị các góc bằng bao nhiêu như các lần giải trước trên báo.
