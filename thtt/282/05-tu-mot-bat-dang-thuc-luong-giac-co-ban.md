---
layout: thtt_article
title: "Từ một bất đẳng thức lượng giác cơ bản"
slug: "05-tu-mot-bat-dang-thuc-luong-giac-co-ban"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Phạm Đình Trường (K41, Toán – Tin, ĐHKHTN Hà Nội)"
issue: 282
month: "12"
year: 2000
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/282/05-tu-mot-bat-dang-thuc-luong-giac-co-ban/
---

Các bạn đều biết một bất đẳng thức quen thuộc: với mọi số thực $a, b, x$ ta có:
$$|a\sin x + b\cos x| \le \sqrt{a^2 + b^2} \qquad (1)$$
Trong bài báo này tôi muốn giới thiệu với các bạn một trong các phương pháp giải bài toán lượng giác dựa vào bất đẳng thức (1).

Trước hết bất đẳng thức (1) được phát biểu dưới dạng hai bất đẳng thức:
- a) $a\sin x + b\cos x \le \sqrt{a^2 + b^2}$ (2)
- b) $a\sin x + b\cos x \ge -\sqrt{a^2 + b^2}$ (3)

Dễ dàng thấy rằng:
- (2) trở thành đẳng thức $\iff \left[\begin{array}{l} b = 0,\; x = \dfrac{\pi}{2}\operatorname{sgn}(a)\ (a \ne 0) \\ a = b = 0\ (\forall x \in \mathbb{R}) \\ b \ne 0,\; \operatorname{tg}x = \dfrac{a}{b},\; a\sin x \ge 0. \end{array}\right.$
- (3) trở thành đẳng thức $\iff \left[\begin{array}{l} b = 0,\; a \ne 0,\; x = -\dfrac{\pi}{2}\operatorname{sgn}(a) \\ a = b = 0\ (\forall x \in \mathbb{R}) \\ b \ne 0,\; \operatorname{tg}x = \dfrac{a}{b},\; a\sin x \le 0, \end{array}\right.$

với kí hiệu $\operatorname{sgn}(a) = \begin{cases} 1 & \text{nếu } a > 0 \\ -1 & \text{nếu } a < 0. \end{cases}$

**Bài toán 1.** Cho $a, b, c$ là độ dài $3$ cạnh của một tam giác. Xét các số $x, y, z$ thỏa mãn điều kiện $x + y + z = \dfrac{\pi}{2}$. Tìm giá trị lớn nhất của biểu thức:
$$F(x, y, z) = \frac{\sin x}{a} + \frac{\sin y}{b} + \frac{\sin z}{c}.$$

Bài toán này đã được đề cập trên tạp chí THTT (T7/199), lời giải T7/199 ở THTT số 203 (5/1994). Ở lời giải đã sử dụng một phép biến đổi đưa hàm $F(x, y, z)$ về dạng:
$$\begin{aligned}
2abc F(x, y, z) &= 2bc\cos\left(\frac{\pi}{2} - x\right) + 2ca\cos\left(\frac{\pi}{2} - y\right) + 2ab\cos\left(\frac{\pi}{2} - z\right) \\
&= (a^2 + b^2 + c^2) - \left[a\sin\left(\frac{\pi}{2} - y\right) - b\sin\left(\frac{\pi}{2} - x\right)\right]^2 - \left[b\cos\left(\frac{\pi}{2} - x\right) + a\cos\left(\frac{\pi}{2} - y\right) - c\right]^2
\end{aligned}$$
rồi suy ra $F(x, y, z) \le \dfrac{a^2 + b^2 + c^2}{2abc}$. Lời giải này rất gọn và đơn giản nhưng không làm tôi hài lòng vì nó có vẻ không "tự nhiên" lắm. Sau đây là một lời giải khác của bài toán này có sử dụng BĐT (2).

*Lời giải.* Biến đổi $F(x, y, z)$ như sau:
$$\begin{aligned}
F(x, y, z) &= \frac{\sin x}{a} + \frac{\sin y}{b} + \frac{\cos(x + y)}{c} \\
&= \frac{\sin x}{a} + \frac{\sin y}{b} + \frac{\cos x \cos y - \sin x \sin y}{c} \\
&= \left[\left(\frac{1}{a} - \frac{\sin y}{c}\right)\sin x + \frac{\cos y}{c}\cos x\right] + \frac{\sin y}{b}.
\end{aligned}$$
Áp dụng bất đẳng thức (2) đối với $x$ ta được:
$$F(x, y, z) \le \sqrt{\left(\frac{1}{a} - \frac{\sin y}{c}\right)^2 + \left(\frac{\cos y}{c}\right)^2} + \frac{\sin y}{b} = \sqrt{\frac{1}{a^2} - 2\frac{\sin y}{ac} + \frac{1}{c^2}} + \frac{\sin y}{b} \qquad (4)$$
Đặt $M = \sqrt{\dfrac{1}{a^2} - 2\dfrac{\sin y}{ac} + \dfrac{1}{c^2}} + \dfrac{\sin y}{b}$:
$$\implies \left(M - \frac{\sin y}{b}\right)^2 = \frac{1}{a^2} + \frac{1}{c^2} - 2\frac{\sin y}{ac} \implies \frac{1}{b^2}\sin^2 y + 2\left(\frac{1}{ac} - \frac{M}{b}\right)\sin y + M^2 - \frac{1}{a^2} - \frac{1}{c^2} = 0.$$
Đây là một tam thức bậc hai đối với $\sin y$, vì vậy ta có $\Delta' \ge 0$:
$$\iff \left(\frac{1}{ac} - \frac{M}{b}\right)^2 - \frac{1}{b^2}\left(M^2 - \frac{1}{a^2} - \frac{1}{c^2}\right) \ge 0 \iff \frac{1}{a^2 c^2} + \frac{1}{a^2 b^2} + \frac{1}{b^2 c^2} \ge 2\frac{M}{abc} \iff M \le \frac{a^2 + b^2 + c^2}{2abc} \qquad (5)$$
Từ (4) và (5) ta nhận được $F(x, y, z) \le \dfrac{a^2 + b^2 + c^2}{2abc}$. Việc xác định khi nào xảy ra đẳng thức xin dành cho các bạn.

Vậy $\max F(x, y, z) = \dfrac{a^2 + b^2 + c^2}{2abc}$.

*Chú ý:* Có thể tìm $\max M$ dựa trên khảo sát sự biến thiên của $M$ trên $[-1, 1]$ với biến số $t = \sin y$.

**Bài toán 2.** $A, B, C$ là $3$ góc của một tam giác. Chứng minh rằng:
$$\cos A + \cos B + \cos C \le \frac{3}{2}.$$
Đây là bài toán quen thuộc với nhiều lời giải. Sau đây là một lời giải có sử dụng BĐT (2):

*Lời giải.* Ta có:
$$\begin{aligned}
\text{VT} &= \cos A + \cos B - \cos(A + B) = \cos A + \cos B - \cos A \cos B + \sin A \sin B \\
&= [(1 - \cos B)\cos A + \sin B \sin A] + \cos B \\
&\le \sqrt{(1 - \cos B)^2 + \sin^2 B} + \cos B = \sqrt{2 - 2\cos B} + \cos B \\
&= 2\sin\frac{B}{2} + \left(1 - 2\sin^2\frac{B}{2}\right) = \frac{3}{2} - 2\left(\sin\frac{B}{2} - \frac{1}{2}\right)^2 \le \frac{3}{2} = \text{VP}.
\end{aligned}$$
Đẳng thức xảy ra $\iff \triangle ABC$ đều.

**Bài toán 3.** Cho $\alpha, \beta, \lambda$ là $3$ số thực thỏa mãn $\alpha + \beta + \lambda = 2\pi$. Chứng minh rằng với mọi số thực $x, y, z$ ta có bất đẳng thức:
$$xy\cos\lambda + yz\cos\alpha + zx\cos\beta \ge -\frac{x^2 + y^2 + z^2}{2}.$$

*Lời giải.* Biến đổi:
$$\begin{aligned}
\text{VT} &= yz\cos\alpha + zx\cos\beta + xy\cos(\alpha + \beta) \\
&= [(yz + xy\cos\beta)\cos\alpha + (-xy\sin\beta)\sin\alpha] + zx\cos\beta \\
&\ge -\sqrt{(yz + xy\cos\beta)^2 + (-xy\sin\beta)^2} + zx\cos\beta \qquad \text{(áp dụng BĐT (3))} \\
&= zx\cos\beta - \sqrt{y^2(x^2 + z^2) + 2xy^2 z\cos\beta}.
\end{aligned}$$
Cũng giống như lời giải bài toán 1, đặt $M = zx\cos\beta - \sqrt{y^2(x^2 + z^2) + 2xy^2 z\cos\beta}$ rồi đưa về tam thức bậc hai đối với $\cos\beta$. Từ đó rút ra:
$$M \ge -\frac{x^2 + y^2 + z^2}{2}.$$
Các bạn tự xét lấy khi nào thì đẳng thức xảy ra.

## Bài tập tự luyện

Cuối cùng xin mời các bạn giải một số bài toán sau đây theo cách trình bày ở trên:

**Bài 1.** Cho $\triangle ABC$. Chứng minh rằng với mọi $n \in \mathbb{N}$ thì:
- a) $|\sin nA + \sin nB + \sin nC| \le \dfrac{3\sqrt{3}}{2}$.
- b) $\cos 2nA + \cos 2nB + \cos 2nC \ge -\dfrac{3}{2}$.
- c) $\cos(2n + 1)A + \cos(2n + 1)B + \cos(2n + 1)C \le \dfrac{3}{2}$.

**Bài 2.** Cho $3$ góc $A, B, C$ thỏa mãn hệ thức $A + B + C = \dfrac{(2k + 1)\pi}{2}$ ($k \in \mathbb{Z}$). Chứng minh rằng với mọi số thực $x, y, z$ ta có bất đẳng thức:
$$(x^2 + y^2 + z^2)\sqrt{3} \ge 2xy\cos C + 2yz\cos A + 2zx\cos B.$$

**Bài 3.** Cho $\triangle A'B'C'$ cố định và một tam giác $ABC$ tùy ý (di động). Tìm giá trị lớn nhất của biểu thức:
$$M = \frac{\cos A}{\sin A'} + \frac{\cos B}{\sin B'} + \frac{\cos C}{\sin C'}.$$
*(Đáp số: $M_{\max} = \operatorname{cotg}A' + \operatorname{cotg}B' + \operatorname{cotg}C'$)*

**Bài 4.** Cho $3$ góc $A, B, C$ thỏa mãn $A + B + C = k\pi$ ($k \in \mathbb{Z}$). Chứng minh rằng với mọi số thực $x, y, z$ ta có bất đẳng thức:
$$x^2 + y^2 + z^2 \ge (-1)^{k-1}(2xy\cos C + 2yz\cos A + 2zx\cos B).$$

Ngoài ra còn có rất nhiều bài toán khác nữa cùng dạng này. Mong được trao đổi cùng các bạn.
