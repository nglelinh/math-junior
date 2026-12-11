---
layout: thtt_article
title: "Lời giải đề toán thi tuyển sinh Đại học và Cao đẳng năm 1985"
slug: "06-loi-giai-de-toan-thi-tuyen-sinh-dai-hoc-va-cao-dang-nam-1985"
section: "Các kỳ thi toán"
author: "Nguyễn Đình Trí"
issue: 146
month: "11–12"
year: 1985
magazine_pages: "14–16"
lang: vi
permalink: /thtt/146/06-loi-giai-de-toan-thi-tuyen-sinh-dai-hoc-va-cao-dang-nam-1985/
---

## Câu I

1) *Giải $\sqrt{x + 1} - \sqrt{4 - x} = 1$.*

2) *Tìm $m$ để cho hệ phương trình sau chỉ có một nghiệm*

$$\begin{cases}
y^2 = x^3 - 4x^2 + mx \\
x^2 = y^3 - 4y^2 + my.
\end{cases}$$

**Lời giải:**

**1)** Phương trình có nghĩa khi $-1 \le x \le 4$. Viết nó dưới dạng

$$\sqrt{x + 1} = 1 + \sqrt{4 - x}.$$

Cả hai vế đều không âm, nên bình phương hai vế ta được phương trình tương đương

$$\sqrt{4 - x} = x - 2 \Leftrightarrow \begin{cases} 4 - x = (x - 2)^2 \\ x - 2 \ge 0 \end{cases} \Leftrightarrow \begin{cases} x^2 - 3x = 0 \\ x \ge 2. \end{cases}$$

Kết hợp với điều kiện nêu trên, ta thấy phương trình đã cho có nghiệm là $x = 3$.

**2)** Hệ đã cho luôn luôn có nghiệm $x = y = 0$ mà ta gọi là nghiệm tầm thường, vì vậy ta phải tìm $m$ để cho hệ không có nghiệm nào khác nghiệm tầm thường.

Hệ đã cho không đổi khi ta hoán vị $x$ và $y$, do đó nếu hệ có một nghiệm là $(x, y)$ thì $(y, x)$ cũng là nghiệm của hệ. Giả sử hệ đã cho có một nghiệm duy nhất, ta phải có $x = y$. Thế vào hệ, ta được

$$x(x^2 - 5x + m) = 0 \Leftrightarrow \begin{cases} x = 0 \\ \text{hoặc } x^2 - 5x + m = 0, \end{cases}$$

nó có nghiệm duy nhất khi và chỉ khi phương trình $x^2 - 5x + m = 0$ vô nghiệm, tức là $\Delta = 25 - 4m < 0$ hay $m > 25/4$.

Ta sẽ kiểm tra lại rằng nếu $m > 25/4$, hệ đã cho không thể có nghiệm $(x, y)$ với $x \ne y$ được. Thật vậy, giả sử hệ có nghiệm như thế. Vì $m > 25/4$ nên tam thức $x^2 - 4x + m$ luôn dương, bởi lẽ biệt thức của nó bằng $4 - m < 4 - 25/4 = -9/4 < 0$. Do đó, vì $y^2 = x(x^2 - 4x + m)$, suy ra $x \ge 0$. Cũng vậy, $y \ge 0$. Nếu $x > y \ge 0$, thì vì $m > 25/4$, ta có $x^2 - 5x + m > 0 \Leftrightarrow x^2 - 4x + m > x$, do đó $y^2 = x(x^2 - 4x + m) > x \cdot x = x^2 > y^2$, điều này vô lý. Cũng vậy không thể xảy ra trường hợp $y > x \ge 0$ được.

Tóm lại hệ đã cho chỉ có một nghiệm tầm thường khi $m > 25/4$.

## Câu II

*Các góc của tam giác $ABC$ thỏa mãn hệ thức*

$$\frac{\sin B + \sin C}{\sin A} = \frac{\sin 2B + \sin 2C}{\sin 2A}.$$

1) *Chứng minh rằng $\cos B + \cos C = 1$.*

2) *Tính các góc $B, C$ biết tỉ số $b/c = k$, trong đó $b, c$ lần lượt là độ dài các cạnh đối diện với $B, C$.*

**Lời giải:**

**1)** Vì $A = \pi - (B + C)$ nên $2A = 2\pi - 2(B + C)$. Hệ thức đã cho tương đương với

$$\frac{2\sin\dfrac{B + C}{2}\cos\dfrac{B - C}{2}}{2\sin\dfrac{B + C}{2}\cos\dfrac{B + C}{2}} = \frac{2\sin(B + C)\cos(B - C)}{2\sin(B + C)\cos(B + C)}$$

$$\Leftrightarrow \frac{\cos\dfrac{B - C}{2}}{\cos\dfrac{B + C}{2}} = \frac{2\cos^2\dfrac{B - C}{2} - 1}{2\cos^2\dfrac{B + C}{2} - 1}$$

$$\Leftrightarrow \left(\cos\frac{B + C}{2} + \cos\frac{B - C}{2}\right)\left(2\cos\frac{B + C}{2}\cos\frac{B - C}{2} - 1\right) = 0.$$

Vì $\cos\dfrac{B + C}{2} + \cos\dfrac{B - C}{2} = 2\cos\dfrac{B}{2}\cos\dfrac{C}{2} \ne 0$ nên hệ thức trên tương đương với

$$2\cos\frac{B + C}{2}\cos\frac{B - C}{2} = 1 \Leftrightarrow \cos B + \cos C = 1.$$

**2)** Vì $k = b/c = \sin B / \sin C$, nên ta phải giải hệ

$$\begin{cases}
\cos B + \cos C = 1 & (1) \\
\sin B = k\sin C & (2)
\end{cases}$$

với $k > 0$. Nếu $k = 1$ thì $\sin B = \sin C \Rightarrow \widehat{B} = \widehat{C} \Rightarrow 2\cos B = 1 \Rightarrow \cos B = 1/2 \Rightarrow B = C = \pi/3$. Giả sử $k \ne 1$. Vì vai trò của $b$ và $c$ là đối xứng, ta có thể giả thiết $b > c$, tức là $k > 1$. Vì $0 < B, C < \pi$, nên $\sin B$ và $\sin C$ đều dương, do đó (2) $\Leftrightarrow 1 - \cos^2 B = k^2(1 - \cos^2 C)$. Thế (1) vào, ta được

$$(k^2 - 1)t^2 + 2t - k^2 = 0 \tag{3}$$

trong đó $t = \cos C$. Do (1) ta có

$$0 < t < 1. \tag{4}$$

Vì $k > 1$ nên phương trình (3) có các hệ số đầu và cuối trái dấu, do đó nó luôn luôn có hai nghiệm trái dấu. Gọi vế trái của phương trình (3) là $f(t)$, ta có $f(1) = 1$, cùng dấu với hệ số đầu, do đó $1$ nằm ngoài khoảng hai nghiệm, vì vậy phương trình (3) luôn có 1 nghiệm $t_1 < 0$ và một nghiệm $t_2 \in (0, 1)$. Gọi $\alpha$ là góc nhọn mà $\cos\alpha = t_2$, ta có $\widehat{C} = \alpha$. Gọi $\beta$ là góc nhọn mà $\cos\beta = 1 - t_2$, ta có $\widehat{B} = \beta$.

## Câu III

1) *Tìm $m$ để cho hàm số $y = \dfrac{x^3}{3} + (m - 2)x^2 + (5m + 4)x + m^2 + 1$ đạt cực trị tại hai điểm $x_1, x_2$ thỏa mãn điều kiện $x_1 < -1 < x_2$.*

2) *Tìm $m$ để cho hàm số $y = 2mx - 2\cos^2 x - m\sin x\cos x + \dfrac{1}{4}\cos^2 2x$ luôn luôn đồng biến.*

**Lời giải:**

**1)** $y$ được xác định với mọi $x$. Ta có

$$y' = x^2 + 2(m - 2)x + 5m + 4.$$

Cần tìm $m$ để $y'(x) = 0$ tại hai điểm $x_1, x_2$ thỏa mãn $x_1 < -1 < x_2$.

Vì hệ số đầu của $y'$ là dương nên ta phải có $y'(-1) < 0 \Leftrightarrow 3m + 9 < 0 \Leftrightarrow m < -3$.

**2)** $y = 2mx - \cos 2x - \frac{m}{2}\sin 2x + \frac{1}{8}\cos 4x - \frac{7}{8}$ được xác định với mọi $x$.

$$y' = 2m + 2\sin 2x - m\cos 2x - \frac{1}{2}\sin 4x = (m + \sin 2x)(2 - \cos 2x).$$

Cần tìm $m$ để $y' \ge 0$ với mọi $x$. Vì $2 - \cos 2x > 0$ nên chỉ cần tìm $m$ để $m + \sin 2x \ge 0$ với mọi $x$. Muốn vậy $m \ge 1$.

## Câu IV (*)

*Cho hình tứ diện $ABCD$.*

1) *Chứng minh rằng nếu chân $H$ của đường cao của hình tứ diện xuất phát từ $A$ trùng với trực tâm của tam giác $BCD$ và nếu $AB \perp AC$ thì $AC \perp AD$ và $AD \perp AB$.*

2) *Giả sử $BC = CD = DB$, $AB = AC = AD$. Gọi $H$ là chân của đường cao của hình tứ diện xuất phát từ $A$, $J$ là chân của đường vuông góc hạ từ $H$ lên $AD$. Đặt $AH = h$, $HJ = d$. Tính thể tích của hình tứ diện theo $d, h$.*

3) *Chứng minh rằng nếu hai mặt $ABC$ và $ABD$ có diện tích bằng nhau thì đường vuông góc chung của $AB$ và $CD$ đi qua điểm giữa của $CD$.*

*(Ghi chú: Thí sinh khối B, D và cao đẳng không phải làm phần 3) câu IV và câu V.)*

**Lời giải:**

**1)** Vì $H$ là trực tâm của tam giác $BCD$ nên $BH \perp CD$. Nhưng $CD \perp AH$, nên $CD \perp (ABH)$, do đó $CD \perp AB$. Theo giả thiết, $AB \perp AC$, nên $AB \perp (ACD)$, do đó $AB \perp AD$. Tương tự $AC \perp AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-09-tuyen-sinh-1985-cau-4-2.svg' | relative_url }}" alt="Hình minh họa Câu IV phần 2">
  <figcaption>Hình minh họa Câu IV phần 2</figcaption>
</figure>

**2)** Vì $BC = CD = DB$, $AB = AC = AD$, nên $H$ là tâm vòng tròn ngoại tiếp tam giác đều $BCD$. Trong tam giác vuông $AHD$, kẻ đường cao $HJ$, ta có $AD \cdot HJ = DH \cdot AH$.

Nhưng $AD = \sqrt{AH^2 + HD^2} = \sqrt{h^2 + HD^2}$, nên

$$d\sqrt{h^2 + HD^2} = HD \cdot h \Rightarrow HD^2 = \frac{d^2 h^2}{h^2 - d^2} \Rightarrow HD = \frac{dh}{\sqrt{h^2 - d^2}}.$$

Vì $DH = BC \cdot \dfrac{\sqrt{3}}{3}$ nên $BC = DH\sqrt{3} = \dfrac{dh\sqrt{3}}{\sqrt{h^2 - d^2}}$, suy ra

$$V = \frac{1}{3} \cdot \frac{BC^2\sqrt{3}}{4} \cdot h = \frac{\sqrt{3}\, d^2 h^3}{4(h^2 - d^2)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-10-tuyen-sinh-1985-cau-4-3.svg' | relative_url }}" alt="Hình minh họa Câu IV phần 3">
  <figcaption>Hình minh họa Câu IV phần 3</figcaption>
</figure>

**3)** Hai tam giác $CAB, DAB$ có chung đáy $AB$, có diện tích bằng nhau, nên các đường cao $CK, DL$ bằng nhau. Chiếu hình vẽ lên mặt phẳng $R$ vuông góc với $AB$, mặt phẳng ấy song song với $CK, DL$ và với đường vuông góc chung $IJ$, do đó các hình chiếu của $A, B, J, K, L$ trùng nhau. Góc vuông $\widehat{CIJ}$ chiếu xuống thành góc vuông $\widehat{C'I'J'}$. Vì $CK = DL$ nên $C'K' = D'L'$. Tam giác cân $A'C'D'$ có đường cao $A'I'$ trùng với đường trung tuyến, nên $C'I' = I'D'$, do đó $CI = ID$.

## Câu V

*Chứng minh rằng nếu trong một hình tứ diện chỉ có một cạnh có độ dài lớn hơn $1$ thì thể tích của nó không lớn hơn $1/8$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-11-tuyen-sinh-1985-cau-5.svg' | relative_url }}" alt="Hình minh họa Câu V">
  <figcaption>Hình minh họa Câu V</figcaption>
</figure>

**Lời giải:** Giả sử $AB > 1$. Các cạnh của hai tam giác $ACD, BCD$ đều $\le 1$. Kẻ $AF \perp CD$, $BK \perp CD$, $AH \perp (BCD)$. Đặt $CD = x$, gọi $M$ là điểm giữa của $CD$. Trong tam giác $ACD$, ta có:

$$AC^2 + AD^2 = \frac{1}{2}CD^2 + 2AM^2.$$

Vì $AC \le 1$, $AD \le 1$ nên

$$\frac{x^2}{2} + 2AM^2 \le 2 \Rightarrow AM^2 \le 1 - \frac{x^2}{4} \Rightarrow AM \le \sqrt{1 - \frac{x^2}{4}}.$$

Từ các tam giác vuông $AFM, AFH$, ta có:

$$AH \le AF \le AM \le \sqrt{1 - \frac{x^2}{4}}.$$

Tương tự $BK \le \sqrt{1 - \dfrac{x^2}{4}}$, do đó nếu gọi $V$ là thể tích hình tứ diện $ABCD$, ta có

$$V = \frac{1}{3} \operatorname{dt}(BCD) \cdot AH \le \frac{1}{3} \cdot \frac{x}{2} \cdot \sqrt{1 - \frac{x^2}{4}} \cdot \sqrt{1 - \frac{x^2}{4}} = \frac{x(4 - x^2)}{24}.$$

Đặt $h(x) = \dfrac{x(4 - x^2)}{24} = \dfrac{4x - x^3}{24}$. Hãy tìm giá trị lớn nhất của $h(x)$ với $0 \le x \le 1$. $h(x)$ xác định với mọi $x$, $h'(x) = \dfrac{4 - 3x^2}{24} > 0$ với $0 \le x \le 1$, vậy $h(x)$ đồng biến với $0 \le x \le 1$, do đó $h(x) \le h(1) = \dfrac{3}{24} = \dfrac{1}{8}$. Do đó $V \le \dfrac{1}{8}$.
