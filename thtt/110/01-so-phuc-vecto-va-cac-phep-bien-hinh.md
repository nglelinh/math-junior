---
layout: thtt_article
title: "Số phức, véctơ và các phép biến hình"
slug: "01-so-phuc-vecto-va-cac-phep-bien-hinh"
section: "Nói chuyện với các bạn trẻ yêu toán"
category: "Nói chuyện với các bạn trẻ yêu toán"
author: "Trần Thúc Trình"
issue: 110
month: 5
year: 1979
magazine_pages: "1–3"
pages: "Tr. 1–3"
lang: vi
permalink: /thtt/110/01-so-phuc-vecto-va-cac-phep-bien-hinh/
prev_url: /thtt/110/
next_url: /thtt/110/02-dung-he-thuc-vecto-xac-dinh-diem-dac-biet/
---

Trong bài nói chuyện với các bạn trẻ yêu toán «Tầm quan trọng của một cách nhìn» (Số 3–4 năm 1978), giáo sư Nguyễn Cảnh Toàn đã chỉ ra nhiều hướng suy nghĩ sâu sắc liên quan đến vectơ, số phức và các phép biến hình.

Chúng tôi muốn cụ thể hóa thêm mối liên hệ giữa ba loại đối tượng trên (số phức, vectơ và các phép biến hình) và vận dụng vào một số bài toán cụ thể để giúp các bạn tập dượt thêm.

**1.** Số phức $z = a + bi$ hay $z = r(\cos\varphi + i\sin\varphi)$ tương ứng với một điểm $Z$ trong mặt phẳng hay một vectơ $\overrightarrow{OZ}$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Biểu diễn số phức z = a + bi = r(cos φ + i sin φ) trong mặt phẳng phức">
  <figcaption>Hình 1</figcaption>
</figure>

Tổng hai số phức tương ứng với tổng hai vectơ.

Tích hai số phức $(z_1 \cdot z_2)$ tương ứng với phép quay $\overrightarrow{OZ_1}$ một góc $\varphi_2$, tiếp theo phép vị tự tâm $O$ tỷ số $r_2$:

$$z = z_1 \cdot z_2 = r_1 r_2 \left[\cos(\varphi_1 + \varphi_2) + i\sin(\varphi_1 + \varphi_2)\right].$$

Như vậy nhân số phức $z$ với $i$ ($i^2 + 1 = 0$) tương ứng với phép quay $\overrightarrow{OZ}$ quanh $O$ một góc $90^\circ$; nhân số phức $z$ với $\alpha$ ($\alpha^2 + \alpha + 1 = 0$) tương ứng với phép quay $\overrightarrow{OZ}$ quanh $O$ một góc $120^\circ$ (vì $\alpha = -1/2 + i\sqrt{3}/2 = \cos(2\pi/3) + i\sin(2\pi/3)$).

**2.** Trên cơ sở mối liên hệ vừa trình bày, chúng ta có thể tìm thấy một số quy tắc «dịch» sau đây:

**(a)** Đường tròn bán kính bằng $1$: $z\bar{z} = 1$.

Đường tròn bán kính bằng $r$: $z\bar{z} = r^2$.

**(b)** $\overrightarrow{AB}^2 = (a - b)(\bar{a} - \bar{b})$.

$$\overrightarrow{OA}^2 = a\bar{a}.$$

**(c)** Tam giác $ABC$ là đều: $a + \alpha b + \alpha^2 c = 0$ (nếu tam giác $ABC$ có hướng dương) hay $\alpha^2 a + \alpha b + c = 0$ (nếu tam giác $ABC$ có hướng âm), trong đó $\alpha^2 + \alpha + 1 = 0$.

**(d)** Diện tích tam giác $ABC$:

$$S_{(\triangle ABC)} = \frac{i}{4} \begin{vmatrix} a & \bar{a} & 1 \\ b & \bar{b} & 1 \\ c & \bar{c} & 1 \end{vmatrix}.$$

Đặc biệt nếu $A, B, C$ nằm trên đường tròn bán kính bằng $1$ thì

$$S_{(\triangle ABC)} = \frac{i}{4} \cdot \frac{(a - b)(b - c)(c - a)}{abc}.$$

**(đ)** Tam giác $ABC$ đồng dạng với tam giác $A_1B_1C_1$:

$$\frac{a - b}{a_1 - b_1} = \frac{b - c}{b_1 - c_1} = z \qquad (\text{$z$ là số phức}).$$

**(e)** $AB \parallel CD$ với $A, B, C, D$ nằm trên đường tròn $z\bar{z} = r^2$:

$$ab = cd.$$

**(g)** $AB \perp CD$ với $A, B, C, D$ nằm trên đường tròn $z\bar{z} = r^2$:

$$ab + cd = 0.$$

**(h)** $S$ là hình chiếu của $M$ trên cát tuyến $AB$, trong đó $A$ và $B$ nằm trên đường tròn $z\bar{z} = r^2$:

$$s = (a + b - m - ab\bar{m})/2.$$

**(i)** $A, B, C$ cộng tuyến: $\dfrac{a - b}{b - c} = \dfrac{\bar{a} - \bar{b}}{\bar{b} - \bar{c}}$ hay $abc = \bar{a}\bar{b}\bar{c}$.

**(k)**

$$\cos(\overrightarrow{AB}, \overrightarrow{CD}) = \frac{(b - a)(\bar{d} - \bar{c}) + (\bar{b} - \bar{a})(d - c)}{2|b - a|\,|d - c|}.$$

Sau đây chúng tôi xin giải thích một vài quy tắc «dịch»:

*Quy tắc (d).* Trước tiên nhớ rằng trong phạm vi số thực, diện tích tam giác $ABC$ mà các đỉnh $A, B, C$ lần lượt có tọa độ $(x_1, y_1)$, $(x_2, y_2)$, $(x_3, y_3)$ được tính theo công thức:

$$S = \frac{1}{2} \begin{vmatrix} x_1 & y_1 & 1 \\ x_2 & y_2 & 1 \\ x_3 & y_3 & 1 \end{vmatrix}.$$

Bây giờ đặt $a = x_1 + iy_1$, $b = x_2 + iy_2$, $c = x_3 + iy_3$, trong đó các $x_k, y_k$ đều là số thực. Thế thì:

$$\begin{aligned}
\begin{vmatrix} a & \bar{a} & 1 \\ b & \bar{b} & 1 \\ c & \bar{c} & 1 \end{vmatrix}
&= \begin{vmatrix} x_1 + iy_1 & x_1 - iy_1 & 1 \\ x_2 + iy_2 & x_2 - iy_2 & 1 \\ x_3 + iy_3 & x_3 - iy_3 & 1 \end{vmatrix} \\
&= \begin{vmatrix} x_1 & x_1 - iy_1 & 1 \\ x_2 & x_2 - iy_2 & 1 \\ x_3 & x_3 - iy_3 & 1 \end{vmatrix} + \begin{vmatrix} iy_1 & x_1 - iy_1 & 1 \\ iy_2 & x_2 - iy_2 & 1 \\ iy_3 & x_3 - iy_3 & 1 \end{vmatrix} = A + B.
\end{aligned}$$

Trong $A$ nhân các phần tử của cột thứ nhất với $(-1)$ rồi cộng vào cột thứ hai; trong $B$ cộng các phần tử cột thứ nhất với các phần tử cột thứ hai ta sẽ có:

$$A + B = \begin{vmatrix} x_1 & -iy_1 & 1 \\ x_2 & -iy_2 & 1 \\ x_3 & -iy_3 & 1 \end{vmatrix} + \begin{vmatrix} iy_1 & x_1 & 1 \\ iy_2 & x_2 & 1 \\ iy_3 & x_3 & 1 \end{vmatrix} = -2i \begin{vmatrix} x_1 & y_1 & 1 \\ x_2 & y_2 & 1 \\ x_3 & y_3 & 1 \end{vmatrix} = -4iS.$$

Từ đó

$$S = \frac{i}{4} \begin{vmatrix} a & \bar{a} & 1 \\ b & \bar{b} & 1 \\ c & \bar{c} & 1 \end{vmatrix}.$$

*Quy tắc (i).* Đặt $a = x_1 + iy_1$, $b = x_2 + iy_2$, $c = x_3 + iy_3$, thế thì

$$\frac{a - b}{b - c} = \frac{\bar{a} - \bar{b}}{\bar{b} - \bar{c}}$$

biến thành

$$\frac{(x_1 - x_2) + i(y_1 - y_2)}{(x_2 - x_3) + i(y_2 - y_3)} = \frac{(x_1 - x_2) - i(y_1 - y_2)}{(x_2 - x_3) - i(y_2 - y_3)}.$$

Đặt $x_1 - x_2 = X$, $x_2 - x_3 = X'$, $y_1 - y_2 = Y$, $y_2 - y_3 = Y'$, ta sẽ có:

$$\frac{X + iY}{X' + iY'} = \frac{X - iY}{X' - iY'}$$

hay $XY' = YX'$, tức $\dfrac{X}{Y} = \dfrac{X'}{Y'}$, tức $A, B, C$ cộng tuyến.

Các quy tắc còn lại các bạn tự tìm lấy.

**3.** Bây giờ chúng ta hãy tập vận dụng các quy tắc trên trong một số bài tập cụ thể.

**Bài số 1** *(5 tam giác đều).* Cho ba tam giác đều $A_iB_iC_i$ cùng hướng ($i = 1, 2, 3$) sao cho tam giác $A_1A_2A_3$ cũng là đều và cùng hướng. Chứng minh rằng các điểm giữa $P, Q, R$ lần lượt của $C_1B_2, C_2B_3, C_3B_1$ cũng là tam giác đều cùng hướng.

**Bài số 2** *(6 tam giác đều).* Cho hai tam giác đều $A_1A_2A_3$, $B_1B_2B_3$ cùng hướng. Trên $A_iB_i$ dựng những tam giác đều $A_iB_iC_i$ cùng hướng. Chứng minh rằng tam giác $C_1C_2C_3$ cũng là tam giác đều và cùng hướng.

**Bài số 3.** Trên các cạnh $BC, CA, AB$ của tam giác bất kỳ dựng những tam giác đều cùng hướng $BCA_1, CAB_1, ABC_1$. Chứng minh rằng:

a) Các tâm $A_0, B_0, C_0$ của những tam giác đều vừa dựng được là đỉnh của một tam giác đều ngược hướng.

b) Các điểm giữa $A', B', C'$ của $AA_0, BB_0, CC_0$ là đỉnh của một tam giác đều và ngược hướng với hướng ba tam giác đã dựng.

**Bài số 4** *(3 tam giác đều).* Cho tam giác $ABC$. Dựng tam giác $A_0B_0C_0$ sao cho những tam giác $A_0C_0C$, $B_0C_0A$, $C_0A_0B$ là đều và cùng hướng.

**Bài số 5.** Trong tam giác $ABC$ cho trước, hãy tìm quỹ tích những điểm $M$ sao cho hình chiếu của $M$ lên ba cạnh của tam giác đó là đỉnh của một tam giác có diện tích $S_0$ không đổi.

**Bài số 6.** Cho tam giác bất kỳ. Trên các cạnh và về phía ngoài của tam giác đó dựng các tam giác đều. Chứng minh tâm các tam giác vừa dựng tạo thành một tam giác đều $T_1$. Bây giờ dựng trên các cạnh và về phía trong các tam giác đều, gọi tam giác có đỉnh là tâm các tam giác vừa dựng là $T_2$. Chứng minh rằng hiệu các diện tích của $T_1$ và $T_2$ bằng diện tích của tam giác đã cho.

**Bài số 7** *(Bài thi toán quốc tế lần thứ 19 năm 1977 do Hà Lan đề nghị).* Cho hình vuông $ABCD$. Dựng về phía trong hình vuông đó tam giác đều có cạnh bằng cạnh hình vuông: $ABK, BCL, CDM, DAN$. Chứng minh rằng điểm giữa của bốn đoạn thẳng $KL, LM, MN, NK$ cùng 8 điểm giữa các đoạn $AK, BK, BL, CL, CM, DM, DN$ và $AN$ là đỉnh của một hình 12 cạnh đều.

**Bài số 8.** Cho tam giác $ABC$ và trọng tâm $O$. Dựng tam giác đều $OAP$ và $OAQ$. Gọi $P_1$ và $Q_1$ là điểm giữa của $CP$ và $CQ$; $(D)$ là đường phân giác của góc $\widehat{P_1OQ_1}$. Chứng minh rằng nếu $P_2, Q_2$ lần lượt là điểm giữa của $BP$ và $BQ$ thì $(D)$ cũng là đường phân giác của góc $\widehat{P_2OQ_2}$.

**Bài số 9.** Một đa giác $2n$ cạnh $A_1A_2\dots A_{2n}$ nội tiếp trong một đường tròn. Từ điểm $B_1$ bất kỳ trên đường tròn đó kẻ $B_1B_2 \parallel$ (hay $\perp$) với $A_1A_2$; sau đó kẻ $B_2B_3 \parallel$ (hay $\perp$) với $A_2A_3$ và tiếp tục như vậy mãi. Chứng minh rằng $B_{2n}B_1 \parallel$ (hay $\perp$) với $A_{2n}A_1$.

**Bài số 10.** Chứng minh rằng nếu có

$$\sum_{j=1}^{n} \frac{1}{z - c_j} = 0,$$

trong đó $c_j$ là đỉnh của $n$-giác lồi thì $z$ nằm trong đa giác đó.
