---
layout: thtt_article
title: "Bậc của tham số và hình bao của họ đường y = f(x, m)"
slug: "08-bac-cua-tham-so-va-hinh-bao-cua-ho-duong"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Phạm Bảo"
issue: 219
month: "9"
year: 1995
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/219/08-bac-cua-tham-so-va-hinh-bao-cua-ho-duong/
---

Khi nghiên cứu hàm số đa thức $y = f(x, m)$ ta đã biết nếu bậc cao nhất của đối số $x$ là bậc nhất, đồ thị là một họ đường thẳng; bậc hai, đồ thị là một họ đường cong parabol; bậc ba, đồ thị là một họ đường cong bậc ba, v.v... Như vậy bậc của đối số $x$ quyết định dạng của đồ thị. Còn bậc của tham số $m$, nếu thay đổi nó có ý nghĩa gì đối với họ đồ thị?

Để trả lời cho câu hỏi này ta hãy nghiên cứu họ đường thẳng $y = f(x, m)$ và cũng chỉ cần nghiên cứu đối với họ đường thẳng; những họ đường cong khác cũng nghiên cứu tương tự.

---

## 1. Họ đường thẳng có tham số bậc nhất

Họ đường thẳng này có một trong hai dạng sau:
$$y = mx + a \quad \text{(I)} \qquad \text{hoặc} \qquad y = ax + m \quad \text{(II)}$$
($a$ là hằng số, $m$: tham số).

Khi $m$ thay đổi, họ (I) là một chùm đường thẳng quay quanh điểm $A(0, a)$ cố định; họ (II) là một dãy đường thẳng song song có cùng độ dốc $a$. Cả hai họ đường thẳng đều phủ kín mặt phẳng tọa độ. Nhờ tính chất này ta có thể giải được những bài toán chẳng hạn như:

### Bài toán 1

*Tìm những giá trị của $a$ sao cho ứng với mỗi giá trị đó của $a$, bất phương trình sau đây có nghiệm âm:*
$$3 - |x - a| > x^2. \tag{1}$$

**Giải:** Từ $(1)$ ta có $3 - x^2 > |x - a|$.

Vì vế phải không âm nên bất phương trình chỉ có nghiệm âm trong khoảng $-\sqrt{3} < x < 0$. Bằng đồ thị, vế trái của bất phương trình là một cung của parabol $y = 3 - x^2$ với $-\sqrt{3} < x < 0$. Vế phải $y = |x - a|$ là họ đường gấp khúc hình chữ «V» có đỉnh $(a, 0)$ chạy trên trục hoành. Nghiệm của bất phương trình là những giá trị của $x$ làm cho đường gấp khúc nằm phía dưới cung parabol.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-10-hinh-bao-h1.svg' | relative_url }}" alt="Đồ thị parabol y = 3 - x^2 và họ đường gấp khúc y = |x - a|">
  <figcaption>Hình 1</figcaption>
</figure>

Nhánh $y = x - a$ của đường gấp khúc nằm dưới parabol khi $a > -\dfrac{13}{4}$ (khi $a = -\dfrac{13}{4}$, $y = x - a$ tiếp xúc với $y = 3 - x^2$); nhánh $y = a - x$ của đường gấp khúc nằm phía dưới parabol khi $a < 3$.

Vậy đáp số của bài toán là $-\dfrac{13}{4} < a < 3$.

---

## 2. Họ đường thẳng có tham số bậc hai

Họ đường thẳng này có một trong hai dạng sau:
$$y = mx + m^2 \quad \text{(III)} \qquad \text{hoặc} \qquad y = m^2 x + m.$$

Ta cũng chỉ xét dạng (III). Với một cặp số $(x, y)$ ứng với tọa độ một điểm $M$ trong mặt phẳng tọa độ, phương trình (III):
$$m^2 + mx - y = 0$$
nếu có 2 nghiệm phân biệt $m_1, m_2$ ta có hai đường thẳng $d_1, d_2$ cùng đi qua $M$. Nếu (III) có nghiệm kép $m_1 = m_2$, hai đường thẳng $d_1, d_2$ cùng đi qua $M$ trùng nhau. Nếu (III) vô nghiệm, không có đường thẳng nào qua $M$.

Vậy các đường thẳng $d$ có đi qua $M$ hay không tùy thuộc vào dấu của biệt thức $\Delta = x^2 + 4y$. Khi $\Delta = 0$ ta có $y = -\dfrac{x^2}{4}$, đồ thị là parabol $P$. Parabol này chia mặt phẳng tọa độ thành hai miền:

- **Miền I** là tập hợp những điểm $M$ ở phía trên parabol ứng với những giá trị của $x, y$ thỏa mãn bất đẳng thức $\Delta = x^2 + 4y > 0$. Tại mọi điểm trong miền này đều có thể kẻ được hai đường thẳng $d_1, d_2$ tiếp xúc với $P$.
- **Miền II** là tập hợp những điểm $M$ ở phía dưới $P$ ứng với những giá trị $x, y$ thỏa mãn $\Delta = x^2 + 4y < 0$. Tại mọi điểm trong miền này không thể kẻ được đường thẳng nào tiếp xúc với $P$.
- **Còn chính trên $P$** là tập hợp những điểm $M$ có tọa độ $(x, y)$ thỏa mãn phương trình $\Delta = x^2 + 4y = 0$. Tại mỗi điểm của $P$ có một đường thẳng duy nhất tiếp xúc với $P$ *(xem hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-11-hinh-bao-h2.svg' | relative_url }}" alt="Parabol hình bao P: y = -x^2/4 chia mặt phẳng thành hai miền (I) và (II)">
  <figcaption>Hình 2</figcaption>
</figure>

Trong trường hợp này người ta gọi $P$ là **hình bao** của họ đường thẳng $y = mx + m^2$. Suy rộng ra ta có định nghĩa:

> *Hình bao của họ đường $y = f(x, m)$ là đường mà tại mỗi điểm của nó đều tiếp xúc với ít nhất một đường của họ.*

Từ những hiểu biết này ta hãy giải các bài toán sau:

### Bài toán 2

*Cho họ đường thẳng phụ thuộc tham số $\alpha$:*
$$(x - 1)\cos\alpha + (y - 1)\sin\alpha - 4 = 0. \tag{2}$$
1. *Tìm tập hợp các điểm của mặt phẳng không thuộc bất cứ đường thẳng nào của họ.*
2. *Chứng minh rằng mọi đường thẳng của họ đều tiếp xúc với một đường tròn cố định.*

*(Đề số 141 câu IVa Đề thi tuyển sinh vào đại học)*

**Giải:** Phương trình $(2)$ thực chất là phương trình lượng giác dạng $A\sin\alpha + B\cos\alpha = C$. Phương trình này có hai nghiệm phân biệt khi $A^2 + B^2 > C^2$ và có một nghiệm kép khi $A^2 + B^2 = C^2$. Do đó hình bao của họ $(2)$ phải thỏa mãn phương trình:
$$(x - 1)^2 + (y - 1)^2 = 4^2.$$
Đây chính là phương trình đường tròn có tâm $I(1, 1)$, bán kính $R = 4$. Và cũng rõ ràng là mọi điểm của mặt phẳng nằm trong vòng tròn đều không có đường thẳng nào của họ đi qua.

### Bài toán 3

*Cho hàm số*
$$y = x^3 + 2(m - 1)x^2 + (m^2 - 4m + 1)x - 2(m^2 + 1). \tag{3}$$
*Có bao nhiêu đồ thị của họ hàm số $(3)$ đi qua $P(a, b)$?*

*(Đề thi vào đại học năm 1986)*

**Giải:** Với tham số $m$, phương trình $(3)$ là phương trình bậc hai:
$$(x - 2)m^2 + 2(x^2 - 2x)m + x(x - 1)^2 - y - 2 = 0. \tag{3'}$$

Tọa độ $(a, b)$ của $P$ có thể xem là $(x, y)$ của $(3')$. Số lượng đường cong đi qua $P$ là $0$, $1$ hoặc $2$ tùy thuộc vào biệt thức:
$$\Delta' = (x^2 - 2x)^2 - (x - 2)\bigl[x(x - 1)^2 - y - 2\bigr]$$
âm, bằng không hoặc dương. Ta biến đổi $\Delta'$ như sau:
$$\begin{aligned}
\Delta' &= \bigl[(x - 1)^2 - 1\bigr]^2 - (x^2 - 2x)(x - 1)^2 + (y + 2)(x - 2) \\
&= \bigl[(x - 1)^2 - 1\bigr]^2 - \bigl[(x - 1)^2 - 1\bigr](x - 1)^2 + (y + 2)(x - 2) \\
&= 1 - (x - 1)^2 + (y + 2)(x - 2) \\
&= (x - 2)(y + 2 - x).
\end{aligned}$$

Cho $\Delta' = 0$ ta được $x = 2$ và $y = x - 2$ là hai đường thẳng $D_1, D_2$. Hai đường thẳng này chia mặt phẳng thành bốn miền *(xem hình 3)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-12-hinh-bao-h3.svg' | relative_url }}" alt="Hai đường thẳng x = 2 và y = x - 2 chia mặt phẳng thành bốn miền cùng hai đường cong m = 1 và m = -1">
  <figcaption>Hình 3</figcaption>
</figure>

- Miền II và IV là tập hợp những điểm $M(x, y)$ thỏa mãn $\Delta' < 0$. Trong hai miền này không có đường cong nào đi qua.
- Miền I và III là tập hợp những điểm $M$ thỏa mãn $\Delta' > 0$. Tại mỗi điểm trong miền này luôn có 2 đường cong đi qua. Chẳng hạn tại $B(0, -4)$ phương trình $(3')$ là $-2m^2 + 2 = 0 \Rightarrow m = \pm 1$, ta có hai đường cong của phương trình:
$$y = x^3 - 2x - 4 \quad (m = 1), \qquad y = x^3 - 4x^2 + 6x - 4 \quad (m = -1).$$
- Những điểm trên đường thẳng $x = 2$ trừ điểm $A(2, 0)$ làm cho phương trình $(3')$ vô nghiệm đối với $m$: không có đường cong nào của họ đi qua.
- Tại điểm $A(2, 0)$ phương trình $(3')$ được nghiệm đúng với mọi $m$: mọi đường cong của họ đều đi qua $A$ hay điểm $A$ là điểm cố định của họ đường cong với mọi $m$.
- Những điểm nằm trên đường thẳng $y = x - 2$ là tập hợp những điểm thỏa mãn $\Delta' = 0$, qua đó chỉ có một đường cong độc nhất của họ $(3)$. Vậy đường thẳng $y = x - 2$ trừ điểm $A(2, 0)$ là hình bao của họ $(3)$. Bạn đọc có thể kiểm tra lại điều này chẳng hạn với điểm $E(3, 1)$ khi đó $m = -3$.

Vậy trong mặt phẳng tọa độ, tại mỗi điểm của miền I và III luôn có hai đồ thị đi qua; tại mỗi điểm của miền II và IV kể cả đường thẳng $x = 2$ trừ điểm $A$, không có đồ thị nào đi qua; tại những điểm trên đường thẳng $y = x - 2$ trừ điểm $A$ luôn chỉ có một đồ thị đi qua (và mọi đồ thị đều đi qua $A$).

---

## 3. Họ đường thẳng có tham số bậc ba

Họ đường thẳng này có các dạng sau đây:
$$y = mx + m^3; \qquad y = m^2 x + m^3; \qquad y = m^3 x + m.$$

Ta cũng chỉ cần xét dạng $y = mx + m^3$ (IV). Tương tự như trên, ứng với một cặp số $(x, y)$ tọa độ của $M(x, y)$, phương trình (IV):
$$m^3 + mx - y = 0$$
nếu có ba nghiệm phân biệt $m_1, m_2, m_3$ thì qua $M$ có thể kẻ được ba đường thẳng phân biệt. Nếu (IV) có hai nghiệm, trong đó ắt hẳn phải có nghiệm kép (bạn đọc tự suy luận lấy), qua $M$ có hai đường thẳng. Nếu (IV) có một nghiệm duy nhất, qua $M$ có một đường thẳng. Để tìm được hình bao của họ (IV) ta hãy tìm điều kiện để phương trình (IV) có nghiệm kép.

Theo định lí Bézout, nếu $\alpha$ là nghiệm kép của phương trình $f(x) = 0$ thì $f(x) = (x - \alpha)^2 Q(x)$. Do đó $\alpha$ cũng là nghiệm của phương trình:
$$f'(x) = 2(x - \alpha)Q(x) + (x - \alpha)^2 Q'(x) = 0.$$

Từ đó nếu $m$ là nghiệm kép của (IV) thì nó thỏa mãn hệ:
$$\begin{cases} m^3 + mx - y = 0 \\ 3m^2 + x = 0 \end{cases} \implies \begin{cases} x = -3m^2 \\ y = -2m^3. \end{cases}$$

Khử $m$ giữa tọa độ $x, y$ ta được:
$$27y^2 + 4x^3 = 0 \quad \text{với } x \le 0,$$
hay:
$$y = \pm \frac{2}{3\sqrt{3}}\sqrt{-x^3}. \tag{4}$$

Đây chính là phương trình hình bao của họ (IV). Bằng phương pháp khảo sát thông thường ta được đồ thị của $(4)$ là đường cong $(C)$ như ở hình 4.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-13-hinh-bao-h4.svg' | relative_url }}" alt="Đường cong hình bao (C): 27y^2 + 4x^3 = 0 chia mặt phẳng thành hai miền I và II">
  <figcaption>Hình 4</figcaption>
</figure>

Hình bao $(C)$ chia mặt phẳng thành hai miền:
- **Miền I** bên phải $(C)$ là tập hợp những điểm $M(x, y)$ thỏa mãn $4x^3 + 27y^2 > 0$; tại mỗi điểm trong miền này chỉ có một đường thẳng tiếp xúc với $(C)$.
- **Miền II** bên trái $(C)$ là tập hợp những điểm $M(x, y)$ thỏa mãn $4x^3 + 27y^2 < 0$; tại mỗi điểm trong miền này có thể kẻ được ba đường thẳng tiếp xúc với $(C)$ ứng với ba nghiệm $m_1, m_2, m_3$.
- **Còn chính trên $(C)$**, với mỗi $M(x, y)$ thỏa mãn $4x^3 + 27y^2 = 0$ (khác $O$) có thể kẻ được hai đường thẳng tiếp xúc với $(C)$ ứng với hai nghiệm $m_1$ và $m_2 = m_3$.

Từ sự nghiên cứu hình bao của họ đường thẳng (IV) ta được kết quả «thú vị» sau đây:

> Phương trình bậc ba $x^3 + px + q = 0$ (xem $p$ như $x$, $q$ như $-y$ trong phương trình IV) có nghiệm hay không tùy thuộc ở biệt thức $\delta = 4p^3 + 27q^2$:
> - Nếu $\delta > 0$: phương trình có 1 nghiệm duy nhất.
> - Nếu $\delta = 0$: phương trình có 2 nghiệm (1 đơn, 1 kép; riêng $p=q=0$ có nghiệm bội ba).
> - Nếu $\delta < 0$: phương trình có 3 nghiệm phân biệt.

### Bài toán 4

1. Tìm giá trị của $m$ để phương trình $\dfrac{x^3}{3} - m x - m = 0$ *(tức $\dfrac{x^3}{3} - m(x + 1) = 0$)* $(5)$ có 3 nghiệm khác nhau *(Đề thi đại học năm 1976)*.
2. Với giá trị nào của $m$ đồ thị hàm số $y = x^3 - 1 + m(x - 1)\;(6)$ tiếp xúc với trục hoành *(Đề thi đại học năm 1975)*?
3. Với giá trị nào của $k$ phương trình $kx^3 + (2 - k)x + 2 = 0\;(7)$ có một nghiệm duy nhất?

**Giải:**

1. Phương trình $(5)$ viết lại là $x^3 - 3mx - 3m = 0$. Để có 3 nghiệm phân biệt thì biệt thức:
$$\delta = 4p^3 + 27q^2 = 4(-3m)^3 + 27(-3m)^2 < 0$$
hay $m^2(9 - 4m) < 0 \Rightarrow m > \dfrac{9}{4}$.

2. Để đồ thị hàm số $(6)$ tiếp xúc với trục hoành thì phương trình $x^3 - 1 + m(x - 1) = 0$, hay $x^3 + mx - (m + 1) = 0$, phải có nghiệm kép; do đó biệt thức:
$$\delta = 4m^3 + 27(m + 1)^2 = 0.$$
Dễ thấy phương trình này có nghiệm $m = -3$ và $m = -\dfrac{3}{4}$.

3. Để phương trình $(7)$ có 1 nghiệm duy nhất ta xét:
   - a) Nếu $k = 0$, $(7)$ là $2x + 2 = 0$ có nghiệm duy nhất $x = -1$.
   - b) Nếu $k \ne 0$, $(7)$ viết lại là $x^3 + \left(\dfrac{2}{k} - 1\right)x + \dfrac{2}{k} = 0$. Để nó có nghiệm duy nhất thì biệt thức:
   $$\delta = 4\left(\frac{2}{k} - 1\right)^3 + 27\left(\frac{2}{k}\right)^2 > 0.$$
   Đặt $\dfrac{2}{k} = t$ ta được:
   $$4t^3 + 15t^2 + 12t - 4 = (4t - 1)(t + 2)^2 > 0.$$
   Do đó $t > \dfrac{1}{4}$ hay $\dfrac{2}{k} > \dfrac{1}{4} \Rightarrow 0 < k < 8$.

Vậy phương trình $(7)$ có nghiệm duy nhất khi $0 \le k < 8$.

---

## Một số bài tập áp dụng

1. Cho hàm số
$$y = \frac{(m - 2)x - (m^2 - 2m + 4)}{x - m}.$$
   - a) Chứng tỏ rằng đồ thị hàm số luôn tiếp xúc với hai đường thẳng cố định.
   - b) Tìm các điểm trên mặt phẳng mà đồ thị không đi qua dù $m$ lấy bất cứ giá trị nào.
   *(Đề số 57 – Đề thi tuyển sinh vào đại học)*

2. Xác định $m$ để phương trình $x^3 + mx^2 - 1 = 0$ có một nghiệm duy nhất. *(Hướng dẫn: đặt $t = x + \dfrac{m}{3}$.)*

3. Cho một góc vuông $xOy$. Một đường thẳng $D$ thay đổi cắt $Ox$ tại $A$, $Oy$ tại $B$ tạo thành tam giác $OAB$ có diện tích không đổi $S$. Chứng minh rằng các đường thẳng $D$ đó luôn tiếp xúc với một đường cong cố định.
