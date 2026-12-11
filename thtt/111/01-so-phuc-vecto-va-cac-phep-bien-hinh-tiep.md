---
layout: thtt_article
title: "Số phức, véctơ và các phép biến hình (Tiếp theo kỳ trước)"
slug: "01-so-phuc-vecto-va-cac-phep-bien-hinh-tiep"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Trần Thúc Trình"
issue: 111
month: "11–12"
year: 1979
magazine_pages: "1–3"
lang: vi
permalink: /thtt/111/01-so-phuc-vecto-va-cac-phep-bien-hinh-tiep/
---

Sau đây là hướng dẫn giải các bài toán đã đề nghị.

**Bài số 1.** Theo giả thiết ta có (xem quy ước):

$$\begin{aligned}
a_1 + \alpha b_1 + \alpha^2 c_1 &= 0 && (1) \\
c_2 + \alpha a_2 + \alpha^2 b_2 &= 0 && (2) \\
b_3 + \alpha c_3 + \alpha^2 a_3 &= 0 && (3) \\
a_1 + \alpha a_2 + \alpha^2 a_3 &= 0 && (4)
\end{aligned}$$

Lấy (1) cộng với (2) với (3) rồi trừ đi (4) ta được:

$$(c_2 + b_3) + \alpha(b_1 + c_3) + \alpha^2(c_1 + b_2) = 0.$$

Vì $p = (c_1 + b_2)/2$, $q = (c_2 + b_3)/2$, $r = (c_3 + b_1)/2$, nên $q + \alpha r + \alpha^2 p = 0$.

---

**Bài số 2.** Theo giả thiết ta có:

$$\begin{aligned}
a_1 + \alpha b_1 + \alpha^2 c_1 &= 0 && (1) \\
c_2 + \alpha a_2 + \alpha^2 b_2 &= 0 && (2) \\
b_3 + \alpha c_3 + \alpha^2 a_3 &= 0 && (3) \\
a_1 + \alpha a_2 + \alpha^2 a_3 &= 0 && (4) \\
b_3 + \alpha b_1 + \alpha^2 b_2 &= 0 && (5)
\end{aligned}$$

Lấy (1) cộng với (2) với (3) và chú ý đến (4), (5) sẽ có ngay:

$$c_2 + \alpha c_3 + \alpha^2 c_1 = 0.$$

---

**Bài số 3.**

a) Theo giả thiết ta có:

$$\begin{aligned}
a + \alpha b_1 + \alpha^2 c &= 0 && (1) \\
b + \alpha c + \alpha^2 a_1 &= 0 && (2) \\
c_1 + \alpha a + \alpha^2 b &= 0 && (3)
\end{aligned}$$

Mặt khác $c_0 = (a + b + c_1)/3$, $a_0 = (b + c + a_1)/3$, $b_0 = (c + a + b_1)/3$. Bây giờ xét biểu thức:

$$\begin{aligned}
3(c_0 + \alpha b_0 + \alpha^2 a_0) &= a + b + c_1 + \alpha c + \alpha a + \alpha b_1 + \alpha^2 b + \alpha^2 c + \alpha^2 a_1 \\
&= (a + \alpha b_1 + \alpha^2 c) + (b + \alpha c + \alpha^2 a_1) + (c_1 + \alpha a + \alpha^2 b) = 0
\end{aligned}$$

nhờ các đẳng thức (1), (2), (3).

Vậy $c_0 + \alpha b_0 + \alpha^2 a_0 = 0$.

b) Ta có:

$$\begin{aligned}
a' &= \frac{1}{2}\left[a + (b + c + a_1)/3\right] = \frac{1}{6}(3a + b + c - \alpha^2 c - \alpha b), \\
b' &= \frac{1}{2}\left[b + (c + a + b_1)/3\right] = \frac{1}{6}(3b + c + a - \alpha^2 a - \alpha c), \\
c' &= \frac{1}{2}\left[c + (a + b + c_1)/3\right] = \frac{1}{6}(3c + a + b - \alpha^2 b - \alpha a).
\end{aligned}$$

Vậy:

$$\begin{aligned}
6(a' + \alpha b' + \alpha^2 c') &= 3a + b + c - \alpha^2 c - \alpha b + 3\alpha b + \alpha c + \alpha a - a - \alpha^2 c \\
&\quad + 3\alpha^2 c + \alpha^2 a + \alpha^2 b - \alpha b - a \\
&= a(1 + \alpha + \alpha^2) + b(1 + \alpha + \alpha^2) + c(1 + \alpha + \alpha^2) = 0.
\end{aligned}$$

Vậy tam giác $A'B'C'$ là đều và ngược hướng với hướng ba tam giác đã dựng.

---

**Bài số 4.** Giả sử các tam giác $A_0B_0C$, $B_0C_0A$, $C_0A_0B$ là đều và cùng hướng dương. Như vậy:

$$\begin{aligned}
a + \alpha b_0 + \alpha^2 c_0 &= 0 && (1) \\
b + \alpha c_0 + \alpha^2 a_0 &= 0 && (2) \\
c + \alpha a_0 + \alpha^2 b_0 &= 0 && (3)
\end{aligned}$$

Khử $c_0$ từ (1) và (2) sẽ có:

$$a - \alpha b + \alpha b_0 - a_0 = 0 \qquad (4)$$

Nhân (4) với $(-\alpha)$ rồi cộng với (3) sẽ được:

$$2\alpha a_0 = \alpha a - \alpha^2 b - c \qquad (5)$$

Dựng tam giác đều $CA'B$ tức có:

$$c + \alpha a' + \alpha^2 b = 0 \qquad (6)$$

Từ (5) và (6) sẽ có $a_0 = (a + a')/2$.

Tương tự, dựng các tam giác đều $AB'C$, $BC'A$ sẽ có $b_0 = (b + b')/2$, $c_0 = (c + c')/2$.

---

**Bài số 5.** Trước tiên xét tam giác $ABC$ có đỉnh trên đường tròn $z\bar{z} = 1$. Gọi $A_1, B_1, C_1$ lần lượt là hình chiếu của $M$ lên $BC, CA, AB$. Do (h) nên:

$$\begin{aligned}
a_1 &= (b + c + m - bc\bar{m})/2, \\
b_1 &= (c + a + m - ca\bar{m})/2, \\
c_1 &= (a + b + m - ab\bar{m})/2.
\end{aligned}$$

Lại do (a) nên:

$$\begin{aligned}
S_0 &= \frac{i}{4} \begin{vmatrix}
\dfrac{b + c + m - bc\bar{m}}{2} & \dfrac{\dfrac{1}{b} + \dfrac{1}{c} + \bar{m} - \dfrac{m}{bc}}{2} & 1 \\[10pt]
\dfrac{c + a + m - ca\bar{m}}{2} & \dfrac{\dfrac{1}{c} + \dfrac{1}{a} + \bar{m} - \dfrac{m}{ca}}{2} & 1 \\[10pt]
\dfrac{a + b + m - ab\bar{m}}{2} & \dfrac{\dfrac{1}{a} + \dfrac{1}{b} + \bar{m} - \dfrac{m}{ab}}{2} & 1
\end{vmatrix} \\[8pt]
&= \frac{i}{16abc} \begin{vmatrix}
b + c + m - bc\bar{m} & (b + c + \bar{m}bc - m)a & 1 \\
c + a + m - ca\bar{m} & (c + a + \bar{m}ca - m)b & 1 \\
a + b + m - ab\bar{m} & (a + b + \bar{m}ab - m)c & 1
\end{vmatrix} \\[8pt]
&= \frac{i}{16abc}(a - b)(b - c)(c - a)(1 - m\bar{m}).
\end{aligned}$$

Nhưng $S_{(\triangle ABC)} = S = \dfrac{i}{4}\dfrac{(a - b)(b - c)(c - a)}{abc}$ (xem (d)), do đó:

$$S_0 = (S/4)(1 - OM^2) \qquad \text{(xem (b)).}$$

Bây giờ nếu bán kính đường tròn ngoại tiếp của tam giác $ABC$ là $R$ thì:

$$S_0 = (S/4)(1 - OM^2/R^2).$$

$S_0, S$ không đổi nên $OM^2$ không đổi. Vậy $M$ nói chung chạy trên đường tròn đồng tâm với đường tròn ngoại tiếp tam giác đã cho.

- Nếu $S_0 = S/4$ thì $OM = 0$, $M \equiv O$.
- Nếu $S_0 > S/4$ thì $OM^2 < 0$, $M$ chạy trên đường tròn ảo.
- Nếu $S_0 < S/4$ thì $OM^2 > 0$, $M$ chạy trên đường tròn thực. Đặc biệt nếu $S_0 = 0$ thì $OM^2 = R^2$.

---

**Bài số 6.** Gọi $x_1, x_2, x_3$ là các số phức ứng với các đỉnh của tam giác đã cho và $y_1, y_2, y_3$ là các đỉnh của các tam giác đều ở phía ngoài với các tâm tương ứng là $a_1, a_2, a_3$. Thế thì:

$$y_1 + \alpha x_3 + \alpha^2 x_2 = 0 \quad \text{hay} \quad y_1 = -\alpha(x_3 + \alpha x_2).$$

Tương tự:

$$y_2 = -\alpha(x_1 + \alpha x_3), \qquad y_3 = -\alpha(x_2 + \alpha x_1).$$

Do $3a_1 = x_3 + x_2 + y_1 = (1 - \alpha)(x_3 - \alpha^2 x_2)$ và tương tự nên:

$$\left.\begin{aligned}
a_1 &= (1 - \alpha)(x_3 - \alpha^2 x_2)/3 \\
a_2 &= (1 - \alpha)(x_1 - \alpha^2 x_3)/3 \\
a_3 &= (1 - \alpha)(x_2 - \alpha^2 x_1)/3
\end{aligned}\right\} \qquad (1)$$

Nếu gọi $z_1, z_2, z_3$ là các đỉnh của các tam giác đều ở phía trong với các tâm tương ứng là $b_1, b_2, b_3$ thì ta sẽ có:

$$\begin{aligned}
z_1 &= -\alpha(x_2 + \alpha x_3), \\
z_2 &= -\alpha(x_3 + \alpha x_1), \\
z_3 &= -\alpha(x_1 + \alpha x_2),
\end{aligned}$$

và

$$\left.\begin{aligned}
b_1 &= (1 - \alpha)(x_2 - \alpha^2 x_3)/3 \\
b_2 &= (1 - \alpha)(x_3 - \alpha^2 x_1)/3 \\
b_3 &= (1 - \alpha)(x_1 - \alpha^2 x_2)/3
\end{aligned}\right\} \qquad (2)$$

Vậy:

$$-4i S_{(T_1)} = \begin{vmatrix} a_1 & \bar{a}_1 & 1 \\ a_2 & \bar{a}_2 & 1 \\ a_3 & \bar{a}_3 & 1 \end{vmatrix} \quad \text{và} \quad -4i S_{(T_2)} = \begin{vmatrix} b_1 & \bar{b}_1 & 1 \\ b_2 & \bar{b}_2 & 1 \\ b_3 & \bar{b}_3 & 1 \end{vmatrix}.$$

Chú ý đến (1) và (2) sẽ có:

$$-4i\left[S_{(T_1)} - S_{(T_2)}\right] = \begin{vmatrix} x_1 & \bar{x}_1 & 1 \\ x_2 & \bar{x}_2 & 1 \\ x_3 & \bar{x}_3 & 1 \end{vmatrix} = -4iS.$$

Vậy $S = S_{(T_1)} - S_{(T_2)}$.

---

**Bài số 7.** Bố trí hình vuông như trong hình 2. Gọi $P_8$ là điểm giữa của $AN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Hình vuông ABCD nội tiếp đường tròn đơn vị với các đỉnh A(1), B(i), C(-1), D(-i) và hình vuông MNKL">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có:

$$\begin{aligned}
n - \alpha i + \alpha^2 &= 0 \quad \text{nên} \quad n = \alpha i - \alpha^2, \\
l + \alpha i - \alpha^2 &= 0 \quad \text{nên} \quad l = \alpha^2 - \alpha i, \\
m - \alpha - \alpha^2 i &= 0 \quad \text{nên} \quad m = \alpha + \alpha^2 i.
\end{aligned}$$

Từ đó:

$$\begin{aligned}
x &= (l + m)/2 = (\alpha + \alpha^2 - \alpha i + \alpha^2 i)/2 = (\sqrt{3} - 1)/2; \\
p_8 &= (a + n)/2 = (1 + \alpha i - \alpha^2)/2 = \left[(3 - \sqrt{3}) + i(\sqrt{3} - 1)\right]/4.
\end{aligned}$$

Chú ý rằng $\alpha = (-1 + i\sqrt{3})/2$. Do đó:

$$x\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right) = \frac{\sqrt{3} - 1}{2}\left(\frac{\sqrt{3}}{2} + \frac{i}{2}\right) = \left[(3 - \sqrt{3}) + i(\sqrt{3} - 1)\right]/4.$$

Nói cách khác:

$$Q_O^{\pi/6}(X) = P_8,$$

hay $X, P_8$ là hai đỉnh liên tiếp của hình $12$ cạnh đều.

Nếu gọi $P_7, P_6, \dots, P_1$ theo thứ tự là điểm giữa của $DM, DN, \dots, AK$ thì tương tự:

$$Q_O^{\pi/6}(P_8) = P_7, \qquad Q_O^{\pi/6}(P_7) = Y, \dots$$

---

**Bài số 8.** Gọi $x$ là số phức ứng với $O$, thế thì $3x = a + b + c$. Do tam giác $OAP$ là đều nên:

$$p + \alpha\frac{a + b + c}{3} + \alpha^2 b = 0 \qquad (1)$$

Cũng vậy, do tam giác $OAR$ là đều nên:

$$q + \alpha b + \alpha^2\frac{a + b + c}{3} = 0 \qquad (2)$$

Từ (1) và (2) ta được:

$$\begin{aligned}
p &= -\alpha\frac{a + b + c}{3} - \alpha^2 b && (3) \\
q &= -\alpha b - \alpha^2\frac{a + b + c}{3} && (4)
\end{aligned}$$

Từ (3) và (4) ta có:

$$b + c + p + q = 4x \qquad (5)$$

Vậy $p_1 + q_2 = 2x$, $p_2 + q_1 = 2x$, tức hai góc $P_1OQ_1$ và $P_2OQ_2$ có chung đường phân giác.

---

**Bài số 9.** Xét $z\bar{z} = R^2$. Theo (e) và (g) ta có:

$$a_1a_2 = \varepsilon_{12} b_1b_2, \quad b_2b_3 = \varepsilon_{23} a_2a_3, \quad a_3a_4 = \varepsilon_{34} b_3b_4, \dots, \quad a_{2n-1}a_{2n} = \varepsilon_{2n-1, 2n} b_{2n-1}b_{2n},$$

trong đó $\varepsilon_{i, i+1} = \pm 1$ ($i = 1, 2, \dots, 2n - 1$) tùy theo trường hợp kẻ dây song song hay vuông góc. Nhân vế với vế các đẳng thức trên, sẽ có:

$$a_1a_{2n} = \varepsilon_{12}\varepsilon_{23}\cdots\varepsilon_{2n-1, 2n}\, b_1b_{2n},$$

tức $a_1a_{2n} = \varepsilon b_1b_{2n}$ ($\varepsilon = \pm 1$).

---

**Bài số 10.** *(Chứng minh bằng phương pháp phản chứng, hình 3).*

Giả sử $A(z)$ nằm ngoài đa giác lồi $C_1C_2\dots C_n$. Thế thì đa giác nằm về một phía đối với đường thẳng $(l)$ qua $A$. Gọi $A_j$ là điểm thỏa mãn $\overrightarrow{OA_j} = \overrightarrow{OA} - \overrightarrow{OC_j}$. Vậy $A_j$ nằm về một phía đối với $(l')$ qua $O$ song song với $(l)$.

Đặt $z_j = z - c_j$ ứng với điểm $A_j$. Gọi $z'_j = 1/z_j = 1/(z - c_j)$ ứng với điểm $A'_j$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3: Đa giác lồi C1C2...Cn và điểm A(z) nằm ngoài cùng các đường thẳng (l), (l'), (l'')">
  <figcaption>Hình 3</figcaption>
</figure>

Vậy $A_j$ biến thành $A'_j$ sao cho tia $OA'_j$ đối xứng với tia $OA_j$ qua $Ox$. Vậy các điểm $A'_j$ nằm về một phía đối với đường thẳng $(l'')$ đối xứng của $(l')$ qua $Ox$. Trên $(l'')$ lấy điểm $z_0$:

$$z_0 = \cos\theta_0 + i\sin\theta_0,$$

sau đó thực hiện phép chia $z''_j = z'_j / z_0$, có điểm tương ứng là $A''_j$ (ảnh của $A'_j$ qua phép $Q_O^{-\theta_0}$, tức là ảnh của $(l'')$ qua phép biến hình nói trên trùng với $Ox$), như vậy, các phần tử ảo của $z''_j$ có những hệ số cùng dấu.

Tóm lại:

$$z''_1 + \dots + z''_n = (z'_1 + \dots + z'_n) \cdot 1/z_0 \neq 0,$$

tức $z'_1 + \dots + z'_n = 1/(z - c_1) + \dots + 1/(z - c_n) \neq 0$, mâu thuẫn với giả thiết.
