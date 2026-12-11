---
layout: thtt_article
title: "Tiếp cận và khai thác một bài toán cực trị hình học từ những phương cách khác nhau"
slug: "07-tiep-can-va-khai-thac-mot-bai-toan-cuc-tri-hinh-hoc"
section: "Phương pháp giải toán"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 351
month: "09"
year: 2006
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/351/07-tiep-can-va-khai-thac-mot-bai-toan-cuc-tri-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

> Trong kì thi chọn HSG Quốc gia môn Toán, bảng A, năm học 1996 – 1997 có một bài toán hình học phẳng (Bài 1) mà đề bài và đáp án đã được giới thiệu trên tạp chí THTT số 248 tháng 2 năm 1998. Bài viết này giới thiệu với bạn đọc những **bài toán mới** khác đồng thời trao đổi với bạn đọc những suy nghĩ và kinh nghiệm xung quanh việc giải một bài toán, đặc biệt là những bài toán có ý tưởng hay và đẹp.

Trước hết, xin nhắc lại nội dung đề toán.

**Bài 1.** *Trong mặt phẳng cho đường tròn tâm $O$ bán kính $a$ và một điểm $P$ nằm trong đường tròn ($OP = d < a$). Trong các tứ giác lồi $ABCD$ nội tiếp đường tròn nói trên sao cho các đường chéo $AC$ và $BD$ vuông góc với nhau tại $P$, hãy xác định tứ giác có chu vi lớn nhất và tứ giác có chu vi nhỏ nhất. Tính các chu vi đó theo $a$ và $d$.*

## I. Giới thiệu hai lời giải (từ hai cách tiếp cận khác nhau) của bài toán

### A. Lời giải 1 *(Lời giải hình học)*

a) *(h. 1)* Kí hiệu $p$ là chu vi của tứ giác $ABCD$, ta có:

$$\begin{aligned}
p^2 &= \bigl[(AB + CD) + (BC + DA)\bigr]^2 \\
&= (AB^2 + CD^2) + (BC^2 + DA^2) + 2(AB \cdot CD + BC \cdot DA) + 2(AB \cdot AD + CB \cdot CD + BA \cdot BC + DA \cdot DC).
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/ppgt-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ giác nội tiếp ABCD có AC vuông góc BD tại P">
  <figcaption>Hình 1</figcaption>
</figure>

Vì tứ giác $ABCD$ nội tiếp đường tròn $(O; a)$ nên:

$$AP \cdot PC = BP \cdot PD = \mathscr{P}_{P/(O)} = a^2 - d^2 = b^2 \qquad (1)$$

$$AB \cdot CD + BC \cdot DA = AC \cdot BD \quad \text{(định lí Ptôlêmê)} \qquad (2)$$

Lại vì $AC \perp BD$ nên:

$$AB^2 + CD^2 = BC^2 + DA^2 = 4a^2 \qquad (3)$$

$$\frac{AB \cdot AD}{AP} = \frac{CB \cdot CD}{PC} = \frac{BA \cdot BC}{BP} = \frac{DA \cdot DC}{PD} = 2a \qquad (4)$$

$$AC^2 + BD^2 = 4(2a^2 - d^2) = 4(a^2 + b^2). \qquad (5)$$

Từ $(1), (2), (3), (4), (5)$ và $2AC \cdot BD = (AC + BD)^2 - (AC^2 + BD^2)$ ta được:

$$p^2 = (AC + BD)^2 + 4a(AC + BD) + 4(a^2 - b^2). \qquad (*)$$

b) Từ $(*)$ ta thấy $p$ đạt giá trị lớn nhất $p_M$ hay giá trị nhỏ nhất $p_m$ khi và chỉ khi tổng $AC + BD$ đạt giá trị $\max$ hay $\min$. Từ $(5)$ và hệ thức:

$$(AC + BD)^2 + (AC - BD)^2 = 2(AC^2 + BD^2) \qquad (6)$$

suy ra $AC + BD$ đạt giá trị $\max$ ($\min$) $\Leftrightarrow |AC - BD|$ đạt $\min$ ($\max$).

1) Từ $(6)$ ta được:

$$\max (AC + BD)^2 = 8(a^2 + b^2) \Leftrightarrow AC = BD = \sqrt{2(a^2 + b^2)}. \qquad (7)$$

Do đó $p_M = 2\bigl(a\sqrt{2} + \sqrt{a^2 + b^2}\bigr) \Leftrightarrow AC = BD = \sqrt{2(a^2 + b^2)}$ ($b^2 = a^2 - d^2$), khi đó tứ giác $ABCD$ là một hình thang cân nhận $OP$ làm trục đối xứng và cũng là trung trực chung của hai đáy $BC, AD$.

2) Cũng từ $(6)$ suy ra:

$$\min (AC + BD)^2 = 8(a^2 + b^2) - 4(a - b)^2 = 4(a + b)^2, \quad \text{hay } \min(AC + BD) = 2(a + b)$$

$$\Leftrightarrow \max|AC - BD| = 2(a - b) \Leftrightarrow \text{hoặc } AC = 2a, BD = 2b \text{ hoặc } BD = 2a, AC = 2b.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/ppgt-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tứ giác ABCD đạt chu vi nhỏ nhất">
  <figcaption>Hình 2</figcaption>
</figure>

Vậy $p$ đạt giá trị nhỏ nhất

$$p_m = 4\sqrt{a(a+b)}$$

khi và chỉ khi tứ giác $ABCD$ nhận đường chéo $AC = 2a$ làm trục đối xứng, trùng với đường kính đi qua $P$ của đường tròn $(O; a)$ *(h. 2)*.

### B. Lời giải 2 *(Lời giải đại số)*

1) Đặt $b = \sqrt{a^2 - d^2}$; $PA = x$; $PC = x'$; $PB = y$; $PD = y'$. Ta có:

$$p = p(x, x', y, y') = \sqrt{x^2 + y^2} + \sqrt{y^2 + x'^2} + \sqrt{x'^2 + y'^2} + \sqrt{y'^2 + x^2}. \qquad (**)$$

Các biến số $x, x', y, y'$ ràng buộc với nhau bởi các điều kiện:

$$\begin{cases}
a - \sqrt{a^2 - b^2} \le x, x', y, y' \le a + \sqrt{a^2 - b^2} & (1) \\
x \cdot x' = y \cdot y' = b^2 & (2) \\
x^2 + x'^2 + y^2 + y'^2 = 4a^2. & (3)
\end{cases}$$

Bài toán quy về tìm giá trị lớn nhất $p_M$ và giá trị nhỏ nhất $p_m$ của biểu thức đại số $p(x, x', y, y')$ của các biến $x, x', y, y'$ thỏa mãn các điều kiện $(1), (2)$ và $(3)$.

Từ điều kiện $(2)$ ta đưa được $p(x, x', y, y')$ về dạng sau:

$$p(x, x', y, y') = \sqrt{(x + y')^2 + (x' + y)^2} + \sqrt{(x + y)^2 + (x' + y')^2}. \qquad (4)$$

Bình phương hai vế của $(4)$ rồi sử dụng $(2)$ và $(3)$ ta được:

$$p^2 = (x + x' + y + y')^2 + 4a(x + x' + y + y') + 4(a^2 - b^2). \qquad (5)$$

Đặt $x + x' = X$; $y + y' = Y$ thì $p^2$ có dạng một tam thức bậc hai đối với $X + Y$:

$$p^2 = (X + Y)^2 + 4a(X + Y) + 4(a^2 - b^2) \qquad (6)$$

đồng thời từ $(2)$ và $(3)$ dễ dàng suy ra hệ thức sau giữa $X$ và $Y$:

$$X^2 + Y^2 = 4(a^2 + b^2). \qquad (7)$$

2) Vì $X > 0, Y > 0$ nên biểu thức $(6)$ của $p^2$ cho ta biết $p$ đạt giá trị lớn nhất $p_M$ hay giá trị nhỏ nhất $p_m$ khi và chỉ khi $X + Y$ đạt $\max$ hay $\min$. Mặt khác, từ $(7)$ và đồng nhất thức

$$(X + Y)^2 + (X - Y)^2 = 2(X^2 + Y^2) \qquad (8)$$

suy ra $X + Y$ đạt $\max$ ($\min$) $\Leftrightarrow |X - Y|$ đạt $\min$ ($\max$).

a) Ta có $\max(X + Y)^2 = 8(a^2 + b^2) \Leftrightarrow X = Y$. Từ đó giá trị lớn nhất của $X + Y$ là $2\sqrt{2(a^2 + b^2)} \Leftrightarrow X = Y = \sqrt{2(a^2 + b^2)}$. Sau đó thay giá trị lớn nhất của $X + Y$ vừa tìm được vào $(6)$ ta thu được giá trị lớn nhất $p_M$.

b) Từ ý nghĩa hình học của các kí hiệu $x, x', y, y'$ và $X = x + x'$; $Y = y + y'$ ta thấy ngay rằng:

$$\min(X, Y) = 2b \le X, Y \le 2a = \max(X, Y).$$

Suy ra giá trị lớn nhất của $(X - Y)^2$ là $|\max(X, Y) - \min(X, Y)|^2 = (2a - 2b)^2 = 4(a - b)^2$. Do đó:

$$\min(X + Y)^2 = 8(a^2 + b^2) - 4(a - b)^2 = 4(a + b)^2 \Leftrightarrow X = 2a, Y = 2b \text{ hoặc } X = 2b, Y = 2a.$$

Từ đó $\min(X + Y) = 2(a + b)$. Cuối cùng ta cũng thu được biểu thức $p_m$. Ý nghĩa hình học của đẳng thức điều kiện $X = Y = \sqrt{2(a^2 + b^2)}$ khi $p$ đạt giá trị lớn nhất $p_M$ và $X = 2a, Y = 2b$ (hoặc $X = 2b, Y = 2a$) khi $p$ đạt giá trị nhỏ nhất $p_m$ được chỉ ra ở lời giải 1.

### C. Nhận xét và lời bình *(về hai lời giải hình học và đại số của bài toán)*

- **Lời giải 1** mang sắc thái hình học rõ rệt. Để tính được chu vi $p$ của tứ giác nội tiếp $ABCD$ ta cần phải lấy tổng độ dài các cạnh của nó. Nhưng độ dài các cạnh lại liên quan đến độ dài hai đường chéo $AC$ và $BD$, bán kính $a$ của đường tròn ngoại tiếp $(O; a)$ cũng như đến khoảng cách $OP = d$ ($0 \le d < a$). Mối liên hệ này tất cả đều được thể hiện dưới dạng bình phương của độ dài đoạn thẳng và tích độ dài của hai đoạn thẳng. Chính vì vậy, để tính được $p$ ta cần thiết lập được biểu thức $p^2$. Cuối cùng thu được hệ thức $(*)$ biểu thị $p^2$ dưới dạng một tam thức bậc hai đối với biến $z = AC + BD$ là tổng độ dài hai đường chéo của tứ giác (lồi) thay đổi $ABCD$ được xét. Và bài toán ban đầu tìm giá trị lớn nhất $p_M$ và giá trị nhỏ nhất $p_m$ của $p$ được *quy về bài toán cực trị cơ bản*, đơn giản hơn nhiều, đó là tìm giá trị lớn nhất $z_M$ và giá trị nhỏ nhất $z_m$ của đại lượng biến thiên $z = AC + BD$.
- **Lời giải 2** *(lời giải đại số)* nhanh chóng thiết lập được biểu thức $(**)$ của $p$ trên cơ sở biểu thị trực tiếp độ dài các cạnh của tứ giác theo các độ dài thay đổi $x, x', y, y'$ của các đoạn thẳng có chung một đầu mút ở $P$. Tuy nhiên, chúng ta cũng vẫn phải thiết lập các hệ thức $(1), (2), (3)$ biểu thị mối liên hệ giữa các biến $x, x', y, y'$ từ hai tính chất hình học $(1)$ và $(3)$ của tứ giác $ABCD$ được xét. Sau đó bằng những phép biến đổi tương đương ta đưa được biểu thức $(**)$ của $p$ về biểu thức $(4)$ đơn giản hơn. Tuy nhiên, để khảo sát được sự biến thiên của $p$ qua biểu thức $(4)$ chúng ta vẫn phải đưa về việc khảo sát biểu thức $(6)$ của $p$ nhờ đại lượng bất biến ở biểu thức $(7)$ và đồng nhất thức $(8)$ rồi từ đó mà tìm được $p_M$ và $p_m$.

*(Kì sau đăng tiếp)*
