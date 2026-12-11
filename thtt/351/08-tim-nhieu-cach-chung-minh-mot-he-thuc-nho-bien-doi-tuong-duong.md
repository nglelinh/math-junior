---
layout: thtt_article
title: "Tìm nhiều cách chứng minh một hệ thức nhờ biến đổi tương đương"
slug: "08-tim-nhieu-cach-chung-minh-mot-he-thuc-nho-bien-doi-tuong-duong"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 351
month: "09"
year: 2006
magazine_pages: "12–14, tiếp 31"
pages: "12–14, tiếp 31"
lang: vi
permalink: /thtt/351/08-tim-nhieu-cach-chung-minh-mot-he-thuc-nho-bien-doi-tuong-duong/
---

> Từ một hệ thức nếu khéo sử dụng các phép biến đổi ta có thể nhận được nhiều hệ thức tương đương, mà mỗi hệ thức đó có một dạng riêng sẽ gợi cho ta tìm ra cách chứng minh tương ứng. Nếu ta chứng minh được một trong các hệ thức này thì suy ra được tất cả các hệ thức tương đương với nó. Như vậy, không những ta tìm được nhiều cách chứng minh hệ thức ban đầu mà còn có cách nhìn toàn diện hơn, hệ thống hơn về các hệ thức khác nhau về hình thức nhưng thống nhất với nhau về mối quan hệ toán học. Điều này được minh họa qua việc xét cách chứng minh một số hệ thức trong tam giác dưới đây.

Cho tam giác $ABC$ với $AB = c$, $BC = a$, $CA = b$, $a + b + c = 2p$. Gọi $S, R, r$ theo thứ tự là diện tích, bán kính đường tròn ngoại tiếp, bán kính đường tròn nội tiếp tam giác $ABC$. Gọi $r_a, r_b, r_c$ là bán kính đường tròn bàng tiếp tam giác $ABC$ tương ứng với các góc $CAB, ABC, BCA$. Đặt $\widehat{CAB} = 2\alpha$, $\widehat{ABC} = 2\beta$, $\widehat{BCA} = 2\gamma$.

Trong bài này sẽ sử dụng một số hệ thức quen biết sau:

$$S = pr = \frac{abc}{4R} = \sqrt{p(p-a)(p-b)(p-c)}. \qquad (\text{I})$$

Từ đó có $pr^2 = (p-a)(p-b)(p-c)$ \qquad $(\text{II})$.

Khai triển vế phải của $(\text{II})$ rồi thay $abc = 4Rrp$ vào và rút gọn được:

$$ab + bc + ca - p^2 = 4Rr + r^2. \qquad (\text{III})$$

Ta cũng biết:

$$\tan\alpha = \frac{r}{p-a} = \frac{r_a}{p}, \qquad \tan\beta = \frac{r}{p-b} = \frac{r_b}{p}, \qquad \tan\gamma = \frac{r}{p-c} = \frac{r_c}{p}. \qquad (\text{IV})$$

### Bài toán

*Chứng minh rằng trong tam giác $ABC$ có hệ thức*

$$\frac{1}{p-a} + \frac{1}{p-b} + \frac{1}{p-c} = \frac{4R + r}{pr}. \qquad (1)$$

#### Chứng minh *(Cách 1)*

Đặt $T = \dfrac{1}{p-a} + \dfrac{1}{p-b} + \dfrac{1}{p-c}$. Ta có:

$$\frac{1}{p-a} + \frac{1}{p-b} = \frac{2p - a - b}{(p-a)(p-b)} = \frac{c}{(p-a)(p-b)}.$$

Tương tự có $\dfrac{1}{p-a} + \dfrac{1}{p-c} = \dfrac{b}{(p-a)(p-c)}$; $\dfrac{1}{p-b} + \dfrac{1}{p-c} = \dfrac{a}{(p-b)(p-c)}$. Từ đó:

$$\begin{aligned}
2T &= \frac{c}{(p-a)(p-b)} + \frac{b}{(p-a)(p-c)} + \frac{a}{(p-b)(p-c)} \\
&= \frac{c(p-c) + b(p-b) + a(p-a)}{(p-a)(p-b)(p-c)} = \frac{2p^2 - (a^2 + b^2 + c^2)}{pr^2} \\
&= \frac{2p^2 - (a+b+c)^2 + 2(ab + bc + ca)}{pr^2} = \frac{2(ab + bc + ca) - 2p^2}{pr^2}.
\end{aligned}$$

Thay hệ thức $(\text{III})$ vào phân thức cuối cùng nêu trên ta có điều phải chứng minh. $\square$

---

Biến đổi tương đương hệ thức $(1)$ được $\dfrac{pr}{p-a} + \dfrac{pr}{p-b} + \dfrac{pr}{p-c} = 4R + r$. Áp dụng hệ thức $(\text{IV})$ ta chuyển việc chứng minh hệ thức $(1)$ đến chứng minh hệ thức sau:

$$r_a + r_b + r_c = 4R + r. \qquad (2)$$

#### Chứng minh *(Cách 2)*

Sử dụng hệ thức $(\text{I})$ và $(\text{IV})$ có:

$$r_a = \frac{pr}{p-a} = \frac{S^2}{S(p-a)} = \frac{p(p-b)(p-c)}{S}.$$

Tương tự $r_b = \dfrac{p(p-a)(p-c)}{S}$, $r_c = \dfrac{p(p-a)(p-b)}{S}$, $r = \dfrac{(p-a)(p-b)(p-c)}{S}$. Từ đó:

$$\begin{aligned}
S\bigl((r_a + r_b) + (r_c - r)\bigr) &= p(p-c)(p-a+p-b) + (p-a)(p-b)\bigl(p - (p-c)\bigr) \\
&= c\bigl(p(p-c) + (p-a)(p-b)\bigr) \\
&= c\bigl(2p^2 - p(a+b+c) + ab\bigr) = cab = 4RS.
\end{aligned}$$

Giản ước $S$ ở vế đầu và vế cuối của dãy đẳng thức ta được $(2)$. $\square$

---

Lại biến đổi tương đương hệ thức $(1)$ theo cách khác được:

$$\frac{4R + r}{r} = \frac{p}{p-a} + \frac{p}{p-b} + \frac{p}{p-c} = \left(\frac{a}{p-a} + 1\right) + \left(\frac{b}{p-b} + 1\right) + \left(\frac{c}{p-c} + 1\right).$$

Từ đó ta chuyển việc chứng minh hệ thức $(1)$ về chứng minh hệ thức:

$$\frac{a}{p-a} + \frac{b}{p-b} + \frac{c}{p-c} = \frac{4R}{r} - 2. \qquad (3)$$

#### Chứng minh *(Cách 3)*

Gọi $O_1, O_2, O_3$ là tâm đường tròn bàng tiếp tam giác $ABC$ tương ứng với các góc $CAB, ABC, BCA$ *(xem hình vẽ)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/nhieu-cach-giai-hinh-1.svg' | relative_url }}" alt="Tam giác ABC và ba tâm đường tròn bàng tiếp O1, O2, O3">
  <figcaption>Tam giác $ABC$ và ba tâm đường tròn bàng tiếp $O_1, O_2, O_3$</figcaption>
</figure>

Từ $(\text{I})$ và $(\text{IV})$ có $\dfrac{aS}{p-a} = \dfrac{apr}{p-a} = ar_a = 2S_{O_1BC}$. Tương tự có $\dfrac{bS}{p-b} = 2S_{O_2AC}$, $\dfrac{cS}{p-c} = 2S_{O_3AB}$.

Dễ thấy $\widehat{O_1AC} + \widehat{O_2AC} = \dfrac{180^\circ}{2} = 90^\circ$ nên $O_1A \perp O_2A$. Tương tự có $O_1A \perp O_3A$ và $O_1A \perp O_2O_3$, $O_2B \perp O_1O_3$, $O_3C \perp O_1O_2$.

Ta cũng có $\widehat{CO_2A} = \widehat{CIO_1} = \widehat{CAI} + \widehat{ACI} = \alpha + \gamma = \widehat{CBO_1}$. Từ đó có $\triangle O_1O_2O_3 \sim \triangle O_1BC$ nên $\dfrac{O_2O_3}{a} = \dfrac{AO_1}{r_a}$. Ta có:

$$2S_{O_1O_2O_3} = O_2O_3 \cdot AO_1 = \frac{O_2O_3}{AO_1} \cdot AO_1^2 = \frac{a}{r_a} \cdot AO_1^2.$$

Chú ý rằng $AO_1 = \dfrac{AP}{\cos\alpha} = \dfrac{p}{\cos\alpha}$ và $r_a = p\tan\alpha$ *(theo $\text{(IV)}$)* nên:

$$2S_{O_1O_2O_3} = \frac{ap^2}{p\tan\alpha \cos^2\alpha} = \frac{p \cdot 2R\sin 2\alpha}{\sin\alpha \cos\alpha} = 4Rp. \qquad (\text{V})$$

Mặt khác sử dụng $(\text{I}), (\text{IV})$ có:

$$2S_{O_1O_2O_3} = S + S_{O_1BC} + S_{O_2AC} + S_{O_3AB} = S + \frac{a}{2}r_a + \frac{b}{2}r_b + \frac{c}{2}r_c = \frac{S}{2}\left(2 + \frac{a}{p-a} + \frac{b}{p-b} + \frac{c}{p-c}\right). \qquad (\text{VI})$$

Từ $(\text{V}), (\text{VI})$ và $S = pr$ suy ra hệ thức $(3)$. $\square$

---

Ta lại biến đổi hệ thức $(1)$ tương đương với $\dfrac{r}{p-a} + \dfrac{r}{p-b} + \dfrac{r}{p-c} = \dfrac{4R+r}{p}$. Sử dụng $(\text{IV})$ ta chuyển việc chứng minh hệ thức $(1)$ về chứng minh hệ thức:

$$\tan\alpha + \tan\beta + \tan\gamma = \frac{4R + r}{p}. \qquad (4)$$

#### Chứng minh *(Cách 4)*

Sử dụng $(\text{IV})$ ta có:

$$p = (p-a) + a = \frac{r}{\tan\alpha} + 2R\sin 2\alpha.$$

Áp dụng công thức lượng giác của góc chia đôi với $\tan\alpha = t$ ta có $p = \dfrac{r}{t} + \dfrac{4Rt}{1+t^2}$. Quy đồng mẫu số rồi viết trong dạng phương trình đối với $t$ ta được:

$$pt^3 - (4R + r)t^2 + pt - r = 0. \qquad (\text{VII})$$

Như vậy $t = \tan\alpha$ là nghiệm của phương trình bậc ba $(\text{VII})$. Tương tự như thế $\tan\beta, \tan\gamma$ cũng là nghiệm của phương trình bậc ba $(\text{VII})$. Áp dụng định lí Viète cho tổng ba nghiệm của phương trình bậc ba $(\text{VII})$ ta có hệ thức $(4)$. $\square$

Trong bài tập 1 dưới đây hướng dẫn cách chứng minh hệ thức $(4)$ (coi là cách (5)) bằng các phép biến đổi lượng giác. Với mỗi hệ thức $(1), (2), (3), (4)$ ta có cách chứng minh tương ứng nhưng vì các hệ thức này tương đương với nhau nên nếu xuất phát từ một trong năm cách chứng minh đã nêu thì đi theo mũi tên trong sơ đồ dưới ta chứng minh được hệ thức $(1)$ và cả các hệ thức $(2), (3), (4)$. Cũng dễ dàng thấy nếu sử dụng $(\text{IV})$ có thể biến đổi hệ thức $(2)$ tương đương với hệ thức $(4)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/nhieu-cach-giai-so-do.svg' | relative_url }}" alt="Sơ đồ liên hệ giữa các hệ thức và cách chứng minh">
  <figcaption>Sơ đồ liên hệ giữa các hệ thức và cách chứng minh</figcaption>
</figure>

### Bài tập

Mời các bạn làm các bài tập sau có liên quan đến các hệ thức trên và cách chứng minh chúng.

**Bài 1.** Sử dụng các phép biến đổi lượng giác để chứng minh các hệ thức sau:

a) $\dfrac{4R}{p} = \dfrac{8R}{2R(\sin 2\alpha + \sin 2\beta + \sin 2\gamma)} = \dfrac{1}{\cos\alpha \cos\beta \cos\gamma}$;

b) $\dfrac{r}{p} = \tan\alpha \tan\beta \tan\gamma$.

Từ đó suy ra hệ thức $(4)$ (cách (5)).

**Bài 2.** Chứng minh rằng $\dfrac{1}{p-a}, \dfrac{1}{p-b}, \dfrac{1}{p-c}$ là ba nghiệm của phương trình bậc ba

$$pr^2x^3 - (4R+r)rx^2 + px - 1 = 0.$$

Từ đó suy ra hệ thức $(1)$.  
*Hướng dẫn:* $\dfrac{4R}{p - (p-a)} = \dfrac{4R}{a} = \dfrac{4R}{2R\sin 2\alpha} = \tan\alpha + \cot\alpha = \dfrac{r}{p-a} + \dfrac{p-a}{r}$, đặt $x = \dfrac{1}{p-a}$ rồi quy đồng mẫu số.

**Bài 3.** Chứng minh các hệ thức sau:

a) $p\tan\alpha = \dfrac{(p-b)(p-c)}{r}$;

b) $p(\tan\alpha + \tan\beta) = 4R\cos^2\gamma$;

c) $\cos 2\alpha + \cos 2\beta + \cos 2\gamma = 1 + 4\sin\alpha \sin\beta \sin\gamma = 1 + \dfrac{r}{R}$;

d) $2p(\tan\alpha + \tan\beta + \tan\gamma) = 6R + 2R(\cos 2\alpha + \cos 2\beta + \cos 2\gamma)$.

Từ đó suy ra hệ thức $(4)$.

**Bài 4.** Gọi $O_1, O_2, O_3$ theo thứ tự là tâm đường tròn bàng tiếp tam giác $ABC$ tương ứng với các góc $CAB, ABC, BCA$. Hãy dựa vào bài tập 3b và $S_{O_1O_2O_3} = S_{CO_1O_3} + S_{CO_2O_3}$ để chứng minh $S_{O_1O_2O_3} = 2Rp$ $(\text{V})$. Từ đó suy ra hệ thức $(3)$.

**Bài 5.** a) Chứng minh rằng hệ thức $(3)$ tương đương với mỗi hệ thức $(5), (6)$ sau:

$$\frac{a^2}{p-a} + \frac{b^2}{p-b} + \frac{c^2}{p-c} = 4p\left(\frac{R}{r} - 1\right) \qquad (5)$$

$$a^2\tan\alpha + b^2\tan\beta + c^2\tan\gamma = 4p(R - r). \qquad (6)$$

b) Hãy chứng minh hệ thức $(5)$ bằng cách quy đồng mẫu số và dựa vào khai triển công thức Heron theo $a, b, c$ thành $16S^2 = 2(a^2b^2 + b^2c^2 + c^2a^2) - (a^4 + b^4 + c^4)$.  
*Hướng dẫn:* a) Đặt $\dfrac{a^2}{p-a} + a = \dfrac{pa}{p-a}$.
