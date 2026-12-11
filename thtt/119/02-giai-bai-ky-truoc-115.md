---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 4/115 – Bài 10/115)"
slug: "02-giai-bai-ky-truoc-115"
section: "Giải bài kỳ trước"
issue: 119
month: "5–6"
year: 1981
magazine_pages: "4–7"
lang: vi
permalink: /thtt/119/02-giai-bai-ky-truoc-115/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 4/115

**Đề bài.** Cho $2n$ số tự nhiên liên tiếp $1, 2, \dots, 2n$ và dãy $a_1, a_2, \dots, a_{2n}$ là một hoán vị của nó có $a_1 = 1$. Chứng minh rằng tồn tại $i \ne j$ sao cho $a_i - i = a_j - j$.

**Lời giải.** Bạn *Nguyễn Văn Kỳ Châu* (Quảng Nam – Đà Nẵng) đưa ra một số phản ví dụ để chứng tỏ kết luận trong đầu bài là không đúng:

- Với $n = 3$: $a_1 = 1,\ a_2 = 4,\ a_3 = 6,\ a_4 = 5,\ a_5 = 3,\ a_6 = 2$.
- Với $n = 4$: $a_1 = 1,\ a_2 = 5,\ a_3 = 8,\ a_4 = 6,\ a_5 = 4,\ a_6 = 7,\ a_7 = 3,\ a_8 = 2$.
- Với $n = 5$: $a_1 = 1,\ a_2 = 6,\ a_3 = 10,\ a_4 = 7,\ a_5 = 3,\ a_6 = 8,\ a_7 = 4,\ a_8 = 9,\ a_9 = 5,\ a_{10} = 2$.

## Bài 5/115

**Đề bài.** Cho hệ phương trình:

$$\begin{cases}
ax_1^2 + bx_1 + c = x_2 \\
ax_2^2 + bx_2 + c = x_3 \\
ax_3^2 + bx_3 + c = x_4 \\
\dotfill \\
ax_{n-1}^2 + bx_{n-1} + c = x_n \\
ax_n^2 + bx_n + c = x_1
\end{cases}$$

với $a \ne 0$. Tìm điều kiện để hệ này vô nghiệm, có duy nhất nghiệm, có nhiều hơn một nghiệm.

**Lời giải.** Ký hiệu:

$$\begin{aligned}
x_2 - x_1 &= X_1 \\
x_3 - x_2 &= X_2 \\
&\dots \\
x_n - x_{n-1} &= X_{n-1} \\
x_1 - x_n &= X_n
\end{aligned}$$

thì ta có

$$X_1 + X_2 + \dots + X_n = 0 \qquad (1)$$

và hệ phương trình đã cho tương đương với hệ sau:

$$\begin{cases}
ax_1^2 + (b - 1)x_1 + c = X_1 \\
ax_2^2 + (b - 1)x_2 + c = X_2 \\
\dotfill \\
ax_{n-1}^2 + (b - 1)x_{n-1} + c = X_{n-1} \\
ax_n^2 + (b - 1)x_n + c = X_n.
\end{cases}$$

- Nếu $(b - 1)^2 - 4ac < 0$ thì các $X_i\ (i = 1, 2, \dots, n)$ luôn cùng dấu với $a$, do vậy không thể có đẳng thức $(1)$, trong trường hợp này hệ đã cho vô nghiệm.
- Nếu $(b - 1)^2 - 4ac = 0$ thì hệ đã cho có duy nhất nghiệm

$$x_1 = x_2 = \dots = x_n = \frac{1 - b}{2a},$$

vì các giá trị khác của $x_i$ sẽ làm cho $X_i$ cùng dấu với $a$, đẳng thức $(1)$ sẽ không có.

- Nếu $(b - 1)^2 - 4ac > 0$, hệ đã cho có ít nhất hai nghiệm:

$$x_i = \frac{1 - b + \sqrt{(b - 1)^2 - 4ac}}{2a} \qquad (i = 1, 2, \dots, n)$$

và

$$x_i = \frac{1 - b - \sqrt{(b - 1)^2 - 4ac}}{2a} \qquad (i = 1, 2, \dots, n).$$

## Bài 6/115

**Đề bài.** Chứng minh rằng

$$\sum_{k=0}^{[(n-1)/2]} C_{n-k-1}^k = \frac{1}{\sqrt{5}} \left\{ \left(\frac{1+\sqrt{5}}{2}\right)^n - \left(\frac{1-\sqrt{5}}{2}\right)^n \right\}$$

ở đó ký hiệu $[x]$ là phần nguyên của $x$.

**Lời giải** *(của Nguyễn Văn Kỳ Châu, Quảng Nam – Đà Nẵng)*, chứng minh bằng qui nạp.

Dễ thấy với $n = 1$ thì đẳng thức cần chứng minh đúng.

Với $n = 2$ thì vế trái bằng $C_1^0 = 1$, vế phải bằng

$$\frac{1}{\sqrt{5}} \left\{ \left(\frac{1+\sqrt{5}}{2}\right)^2 - \left(\frac{1-\sqrt{5}}{2}\right)^2 \right\} = \frac{1}{\sqrt{5}} \cdot \frac{2\sqrt{5}}{2} = 1,$$

đẳng thức là đúng.

Giả sử đẳng thức cần chứng minh đúng với $n = l$ và $n = l + 1$, ta chứng minh nó cũng đúng với $n = l + 2$.

Để ý rằng:

$$\begin{aligned}
&\frac{1}{\sqrt{5}}\left\{\left(\frac{1+\sqrt{5}}{2}\right)^l - \left(\frac{1-\sqrt{5}}{2}\right)^l\right\} + \frac{1}{\sqrt{5}}\left\{\left(\frac{1+\sqrt{5}}{2}\right)^{l+1} - \left(\frac{1-\sqrt{5}}{2}\right)^{l+1}\right\} \\
&= \frac{1}{\sqrt{5}}\left\{\left(\frac{1+\sqrt{5}}{2}\right)^l \cdot \frac{1 + 2\sqrt{5} + 5}{4} - \left(\frac{1-\sqrt{5}}{2}\right)^l \cdot \frac{1 - 2\sqrt{5} + 5}{4}\right\} \\
&= \frac{1}{\sqrt{5}}\left\{\left(\frac{1+\sqrt{5}}{2}\right)^{l+2} - \left(\frac{1-\sqrt{5}}{2}\right)^{l+2}\right\}.
\end{aligned}$$

Vậy để chứng minh đẳng thức đúng với $n = l + 2$, ta chỉ việc chứng minh:

$$\sum_{k=0}^{[(l+2-1)/2]} C_{(l+2)-k-1}^k = \sum_{k=0}^{[(l+1-1)/2]} C_{(l+1)-k-1}^k + \sum_{k=0}^{[(l-1)/2]} C_{l-k-1}^k \qquad (1)$$

- Với $l = 2m$, đẳng thức $(1)$ trở thành:

$$\sum_{k=0}^{m} C_{2m-k+1}^k = \sum_{k=0}^{m} C_{2m-k}^k + \sum_{k=0}^{m-1} C_{2m-k-1}^k.$$

Ta có:

$$\begin{aligned}
\sum_{k=0}^{m} C_{2m-k+1}^k &= 1 + \sum_{k=1}^{m} C_{2m-k+1}^k \\
&= 1 + \sum_{k=1}^{m} C_{2m-k}^k + \sum_{k=1}^{m} C_{2m-k}^{k-1} \\
&= 1 + \sum_{k=1}^{m} C_{2m-k}^k + \sum_{k=0}^{m-1} C_{2m-k-1}^k \\
&= \sum_{k=0}^{m} C_{2m-k}^k + \sum_{k=0}^{m-1} C_{2m-k-1}^k,
\end{aligned}$$

$(1)$ được nghiệm đúng.

- Với $l = 2m + 1$, đẳng thức $(1)$ trở thành:

$$\sum_{k=0}^{m+1} C_{2m-k+2}^k = \sum_{k=0}^{m} C_{2m-k+1}^k + \sum_{k=0}^{m} C_{2m-k}^k$$

và chứng minh tương tự trường hợp trên.

## Bài 7/115

**Đề bài.** Cho tam giác $ABC$ có các góc đều nhọn. Các đường cao $AA', BB', CC'$ của tam giác gặp nhau ở $H$. Gọi $S_A, S_B, S_C$ là diện tích các tam giác $AB'C', BC'A', CA'B'$. Chứng minh hệ thức:

$$AH^2 : BH^2 : CH^2 = S_A : S_B : S_C.$$

Kết quả xảy ra thế nào nếu $A$ vuông? $A$ tù?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-02-bai7-115.svg' | relative_url }}" alt="Hình vẽ Bài 7/115: Tam giác nhọn ABC với các đường cao AA', BB', CC' đồng quy tại H">
  <figcaption>Hình vẽ Bài 7/115</figcaption>
</figure>

**Lời giải** *(của nhiều bạn)*.

Dễ thấy rằng các tam giác $AB'H$ và $BA'H$ đồng dạng với nhau, suy ra:

$$AH^2 : BH^2 = AB'^2 : BA'^2 \qquad (1)$$

Tương tự ta có:

$$BH^2 : CH^2 = BC'^2 : CB'^2 \qquad (2)$$

Mặt khác, dễ chứng minh được các tam giác $AB'C'$, $A'BC'$, $A'B'C$ đồng dạng với nhau, suy ra:

$$AB'^2 : BA'^2 = S_A : S_B \qquad (3)$$

$$BC'^2 : CB'^2 = S_B : S_C \qquad (4)$$

Từ $(1), (2), (3), (4)$, ta có:

$$AH^2 : BH^2 : CH^2 = S_A : S_B : S_C \qquad (\text{đ.p.c.m}).$$

- Nếu $A$ vuông, ta có $S_A : S_B : S_C = 0 : BA^2 : CA^2$, hệ thức vẫn đúng.
- Nếu $A$ tù: Dùng ký hiệu như trong trường hợp $A$ nhọn, và gọi diện tích tam giác $HC'B'$ là $S_H$. Giả sử $S_H = \alpha S_A$, $BA = p\,BH$, $CA = q\,CH$. Đối với tam giác $HBC$ có $3$ góc nhọn ta đã có:

$$S_H : S_B = AH^2 : BA^2, \qquad S_H : S_C = AH^2 : CA^2$$

hay

$$\alpha S_A : S_B = AH^2 : (p\,BH)^2, \qquad \alpha S_A : S_C = AH^2 : (q\,CH)^2.$$

Nếu kết luận vẫn đúng thì $\alpha = 1/p^2$ và $\alpha = 1/q^2$, tức là $p = q$.

Vậy trong trường hợp $A$ tù thì nói chung kết luận không đúng.

## Bài 8/115

**Đề bài.** Tam giác $ABC$ nội tiếp trong đường tròn tâm $O$; $H$ là trực tâm của tam giác. Gọi $H_1, H_2, H_3$ lần lượt là các điểm đối xứng của $H$ qua $BC, CA$ và $AB$. Từ $H_1, H_2, H_3$ kẻ các đường thẳng theo thứ tự song song với $OA, OB, OC$. Chứng minh rằng các đường thẳng đó đồng qui.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-02-bai8-115.svg' | relative_url }}" alt="Hình vẽ Bài 8/115: Tam giác ABC, trực tâm H và các điểm đối xứng H1, H2, H3">
  <figcaption>Hình vẽ Bài 8/115</figcaption>
</figure>

**Lời giải** *(của nhiều bạn)*.

Gọi $A', B', C'$ là chân các đường cao hạ từ các đỉnh $A, B, C$ tương ứng. Nối $C'B'$ và dựng tiếp tuyến $Ax$ của đường tròn tâm $O$. Ta có $\widehat{xAC} = \widehat{C'B'A}$ vì cùng bằng $\widehat{ABC}$. Vậy $C'B' \parallel Ax$. Đường thẳng kẻ từ $H_1$ song song với $OA$ vuông góc với $Ax$ nên cũng vuông góc với $C'B'$. Nhưng $C'B' \parallel H_2H_3$ nên đường thẳng nói trên vuông góc với $H_2H_3$. Bằng chứng minh tương tự, ta đi đến kết luận là các đường thẳng ta xét là các đường cao của tam giác $H_1H_2H_3$ nên đồng qui.

## Bài 9/115

**Đề bài.** Trong một góc tam diện $Oabc$ các đường phân giác của các góc phẳng $aOb$ và $aOc$ vuông góc với nhau. Hãy tính góc nhị diện tạo bởi mặt phẳng $bOc$ và mặt phẳng chứa các đường phân giác nói trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-02-bai9-115.svg' | relative_url }}" alt="Hình vẽ Bài 9/115: Hệ trục tọa độ Oxyz và góc tam diện Oabc">
  <figcaption>Hình vẽ Bài 9/115</figcaption>
</figure>

**Lời giải.** Chọn hệ trục tọa độ vuông góc $Oxyz$ sao cho các trục $Ox, Oy$ là các đường phân giác của các góc phẳng $aOb$ và $aOc$. Trên các cạnh $Oa, Ob, Oc$ ta lần lượt lấy các đoạn bằng nhau $OA, OB, OC$. Nếu $A$ có tọa độ $(a_1, a_2, a_3)$ thì tọa độ của $B$ là $(a_1, -a_2, -a_3)$ (vì $A$ và $B$ đối xứng nhau qua trục $Ox$) và tọa độ của $C$ là $(-a_1, a_2, -a_3)$ (vì $A$ và $C$ đối xứng nhau qua trục $Oy$). Như vậy ta thấy $B$ và $C$ đối xứng nhau qua trục $Oz$, suy ra $Oz$ nằm trong mặt phẳng $bOc$. Vậy mặt phẳng $bOc$ vuông góc với mặt phẳng $xOy$, tức là nhị diện ta xét là nhị diện vuông.

## Bài 10/115

**Đề bài.** Trên mặt phẳng có $6$ người $A, B, C, X, Y, Z$ chuyển động thẳng đều với những vận tốc không đổi. Biết rằng:

- $A$ gặp $C, Y$ cùng một lúc;
- $C$ gặp $B, X$ cùng một lúc;
- $B$ gặp $A, Z$ cùng một lúc;
- $A$ gặp $X$ đúng giữa đoạn đường $A$ gặp $B, C$;
- $B$ gặp $Y$ đúng giữa đoạn đường $B$ gặp $C, A$;
- $C$ gặp $Z$ đúng giữa đoạn đường $C$ gặp $A, B$.

Chứng minh rằng $X, Y, Z$ gặp nhau cùng một lúc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-02-bai10-115.svg' | relative_url }}" alt="Hình vẽ Bài 10/115: Tam giác MNP và ba đường trung tuyến x, y, z đồng quy">
  <figcaption>Hình vẽ Bài 10/115</figcaption>
</figure>

**Lời giải.** Trên mặt phẳng của $A, B, C, X, Y, Z$ ta lập hệ trục tọa độ hai chiều $Ox, Oy$. Lấy trục thời gian $Ot$ vuông góc với mặt phẳng $(xOy)$. Các đường thẳng $a, b, c, x, y, z$ trong hệ trục ba chiều biểu diễn chuyển động của các người đang xét. Sự cắt nhau của các đường thẳng đó biểu thị sự gặp nhau cùng một lúc của các người tương ứng.

Gọi $M, N, P$ lần lượt là giao của $(a, b, z)$, $(b, c, x)$, $(c, a, y)$; mặt phẳng $(MNP)$ chứa tất cả các đường $a, b, c, x, y, z$. Từ ba điều kiện cuối ở đầu bài suy ra $x, y, z$ chứa các đường trung tuyến của tam giác $MNP$, do đó $x, y, z$ cắt nhau tại một điểm. Vậy $X, Y, Z$ gặp nhau cùng một lúc.
