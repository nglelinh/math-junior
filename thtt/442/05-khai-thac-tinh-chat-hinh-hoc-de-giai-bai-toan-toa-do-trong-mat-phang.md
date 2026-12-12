---
layout: thtt_article
title: "Khai thác tính chất hình học để giải bài toán tọa độ trong mặt phẳng"
slug: "05-khai-thac-tinh-chat-hinh-hoc-de-giai-bai-toan-toa-do-trong-mat-phang"
section: "Chuẩn bị thi vào đại học"
author: "Cao Hải Vân (GV THPT Nguyễn Chí Thanh, Pleiku, Gia Lai)"
issue: 442
month: "04"
year: 2014
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/442/05-khai-thac-tinh-chat-hinh-hoc-de-giai-bai-toan-toa-do-trong-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Các bài toán tọa độ trong mặt phẳng trong những kì thi tuyển sinh vào Đại học và Cao đẳng, học sinh thường ưu tiên sử dụng các phép suy luận dựa trên những phép toán tọa độ, mà ít coi trọng đến việc khai thác các tính chất hình học đã có. Nếu biết sử dụng hợp lí các tính chất đó thì việc tìm ra lời giải bài toán sẽ trở nên đơn giản hơn rất nhiều. Chẳng hạn chúng ta xem hướng giải quyết vấn đề của học sinh mà ở đây chúng tôi tạm gọi là "lối suy nghĩ tự nhiên" thông qua bài toán sau:

**Đề bài.** *Trong mặt phẳng tọa độ $Oxy$, cho tam giác $ABC$ có đỉnh $B(-4; 1)$, trọng tâm $G(1; 1)$ và đường thẳng chứa phân giác trong của góc $BAC$ có phương trình $x - y - 1 = 0$. Tìm tọa độ đỉnh $A$.*

**Lời giải.** Gọi $N$ là trung điểm của $AC$. Khi đó $\overrightarrow{BG} = 2\overrightarrow{GN}$. Từ đó $N\left(\dfrac{7}{2}; 1\right)$. Vì $A$ thuộc đường thẳng $\Delta : x - y - 1 = 0$ nên $A(t; t - 1)$. Đường thẳng $\Delta$ có VTCP $\vec{u}(1; 1)$. Ta có $\Delta$ là đường phân giác trong của góc $BAC$ nên $|\cos(\overrightarrow{AB}, \vec{u})| = |\cos(\overrightarrow{AN}, \vec{u})|$. Từ đây ta được phương trình (PT):

$$\frac{|2 + 2t|}{\sqrt{(4 + t)^2 + (2 - t)^2}} = \frac{\left|\dfrac{11}{2} - 2t\right|}{\sqrt{\left(\dfrac{7}{2} - t\right)^2 + (2 - t)^2}}.$$

Phương trình sau cùng có thể giải được hoặc có thể không, song xét cho toàn bài giải thì việc lựa chọn phương pháp như trên lại quá cồng kềnh. Nếu như học sinh biết khai thác kết quả: *Với $B'$ là điểm đối xứng của $B$ qua đường phân giác trong góc $BAC$ thì $B'$ nằm trên $AC$* thì việc tìm ra lời giải là rất ngắn gọn. Tức là với giả thiết đã cho ta có thể tìm ra tọa độ $B'$, lập PT đường thẳng $AC$ cũng chính là đường thẳng $NB'$. Khi đó $A$ là giao điểm của đường phân giác và $NB'$.

Một bài toán có thể có nhiều cách giải khác nhau, tuy nhiên người học nếu biết huy động hết những kiến thức đã học một cách hợp lí thì lời giải có thể đơn giản hơn. Qua bài viết này chúng tôi muốn trao đổi với bạn đọc một hướng giải quyết các bài toán phương pháp tọa độ trong mặt phẳng bằng cách sử dụng những tính chất hình học phẳng đã được học. Sau đây là một số thí dụ cụ thể.

*Ghi chú.* Trong suốt bài viết, các bài toán đều được xét trong mặt phẳng tọa độ $Oxy$.

**Thí dụ 1.** *Cho tam giác $ABC$ có diện tích bằng $\dfrac{3}{2}$, hai đỉnh $A(2; -3)$, $B(3; -2)$, trọng tâm $G$ nằm trên đường thẳng $3x - y - 8 = 0$. Tìm tọa độ đỉnh $C$ của tam giác đó.*

Ta biết rằng nếu $G$ là trọng tâm tam giác $ABC$ thì $S_{GAB} = \dfrac{1}{3}S_{ABC}$. Nếu biết sử dụng tính chất này thì bài toán sẽ đơn giản hơn nhiều so với "cách giải tự nhiên".

**Lời giải.** Gọi tọa độ trọng tâm $G(t; 3t - 8)$. Ta có $AB = \sqrt{2}$ và PT đường thẳng $AB : x - y - 5 = 0$. Theo giả thiết $S_{GAB} = \dfrac{1}{3}S_{ABC} = \dfrac{1}{2}$

$$\Leftrightarrow \frac{1}{2}AB \cdot d(G; AB) = \frac{1}{2} \Leftrightarrow d(G; AB) = \frac{\sqrt{2}}{2} \Leftrightarrow \frac{|t - (3t - 8) - 5|}{\sqrt{2}} = \frac{\sqrt{2}}{2} \Leftrightarrow |3 - 2t| = 1 \Leftrightarrow t = 1 \text{ hoặc } t = 2.$$

- Với $t = 1$, ta có $G(1; -5)$, từ đó tìm được tọa độ trung điểm $I$ của $BC$ là $\left(\dfrac{1}{2}; -6\right)$. Do đó $C(-2; -10)$.
- Với $t = 2$, ta có $G(2; -2)$, tìm được tọa độ trung điểm $I$ của $BC$ là $\left(2; -\dfrac{3}{2}\right)$. Do đó $C(1; -1)$.

Vậy có hai điểm thỏa mãn yêu cầu bài toán là $C(-2; -10)$ và $C(1; -1)$. $\square$

**Thí dụ 2.** *Cho hình chữ nhật $ABCD$ có tâm $I\left(\dfrac{1}{2}; 0\right)$, phương trình đường thẳng $AB$ là $x - 2y + 2 = 0$ và $AB = 2AD$. Tìm tọa độ đỉnh $A$ biết rằng đỉnh $A$ có hoành độ âm.*

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-05-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 2">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $E, F$ lần lượt là trung điểm các cạnh $AB$ và $CD$. Từ giả thiết ta có $AEFD$ là hình vuông và $\cos\widehat{EAI} = \dfrac{2}{\sqrt{5}}$.

Gọi $\vec{n}(a; b)$ là VTPT của đường thẳng $AI$. Đường thẳng $AB$ có VTPT $\vec{n}'(1; -2)$. Từ đó $\cos\widehat{EAI} = |\cos(\vec{n}; \vec{n}')|$

$$\Leftrightarrow \frac{|a - 2b|}{\sqrt{5}\sqrt{a^2 + b^2}} = \frac{2}{\sqrt{5}} \Leftrightarrow 3a^2 + 4ab = 0 \Leftrightarrow \left[\begin{array}{l} a = 0 \\ 3a + 4b = 0. \end{array}\right.$$

- *Trường hợp 1.* $a = 0$, ta có phương trình $AI : y = 0$. Tọa độ $A$ là nghiệm của hệ phương trình $\begin{cases} y = 0 \\ x - 2y + 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -2 \\ y = 0. \end{cases}$ Vậy $A(-2; 0)$.
- *Trường hợp 2.* $3a + 4b = 0$, ta có phương trình $AI : 4x - 3y - 2 = 0$. Tọa độ $A$ là nghiệm của hệ phương trình $\begin{cases} 4x - 3y - 2 = 0 \\ x - 2y + 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = 2. \end{cases}$ Trường hợp này không thỏa mãn vì điểm $A$ có hoành độ âm.

Vậy đỉnh $A(-2; 0)$. $\square$

**Thí dụ 3.** *Cho đường tròn $(C) : (x - 2)^2 + y^2 = \dfrac{4}{5}$ và hai đường thẳng $\Delta_1 : x - y = 0$; $\Delta_2 : x - 7y = 0$. Xác định tọa độ tâm $K$ đường tròn $(C')$ tiếp xúc với các đường thẳng $\Delta_1; \Delta_2$ và tâm $K$ thuộc đường tròn $(C)$.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-05-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 3">
  <figcaption>Hình 2</figcaption>
</figure>

Rõ ràng hai đường thẳng $\Delta_1; \Delta_2$ cắt nhau tại gốc tọa độ $O(0; 0)$. Gọi $A$ và $B$ lần lượt là hai tiếp điểm của $(C')$ với $\Delta_1; \Delta_2$. Ta có tam giác $OAB$ cân tại $O$ và $K$ thuộc đường phân giác của góc $\widehat{AOB}$. Mặt khác ta lại có phương trình đường phân giác của góc $\widehat{AOB}$ là

$$\frac{x - y}{\sqrt{2}} = \pm\frac{x - 7y}{\sqrt{50}} \Leftrightarrow \left[\begin{array}{l} 2x + y = 0 \\ x - 2y = 0. \end{array}\right.$$

Vì $K$ thuộc đường tròn $(C)$ nên tọa độ $K$ là nghiệm của các hệ phương trình

$$\begin{cases} 2x + y = 0 \\ (x - 2)^2 + y^2 = \dfrac{4}{5} \end{cases} \text{ (I)} \qquad \begin{cases} x - 2y = 0 \\ (x - 2)^2 + y^2 = \dfrac{4}{5}. \end{cases} \text{ (II)}$$

Ta có hệ PT(I) vô nghiệm, còn hệ (II) có nghiệm $(x; y)$ là $\left(\dfrac{8}{5}; \dfrac{4}{5}\right)$. Vậy tọa độ điểm $K$ cần tìm là $\left(\dfrac{8}{5}; \dfrac{4}{5}\right)$. $\square$

**Thí dụ 4.** *Cho hai đường thẳng $\Delta_1 : \sqrt{3}x + y = 0$ và $\Delta_2 : \sqrt{3}x - y = 0$. Gọi $(T)$ là đường tròn tiếp xúc với $\Delta_1$ tại $A$, cắt $\Delta_2$ tại hai điểm $B$ và $C$ sao cho tam giác $ABC$ vuông tại $B$. Viết phương trình của đường tròn $(T)$, biết rằng tam giác $ABC$ có diện tích bằng $\dfrac{\sqrt{3}}{2}$ và điểm $A$ có hoành độ dương.*

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/figures/fig-05-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 4">
  <figcaption>Hình 3</figcaption>
</figure>

Giả sử đường tròn $(T)$ có tâm $I$. Do tam giác $ABC$ vuông tại $B$ nên $(T)$ có bán kính $R = AI = \dfrac{AC}{2}$. Kiểm tra được $\Delta_1$ cắt $\Delta_2$ tại gốc tọa độ $O$ và $\Delta_1$ hợp với $\Delta_2$ một góc $60^\circ$. Do đó tam giác $ABI$ đều. Vì tam giác $ABC$ có diện tích bằng $\dfrac{\sqrt{3}}{2}$, nên tam giác $ABI$ có diện tích bằng $\dfrac{\sqrt{3}}{4}$. Do đó $R^2 \dfrac{\sqrt{3}}{4} = \dfrac{\sqrt{3}}{4}$, suy ra $R = 1$.

Giả sử $A(t; -\sqrt{3}t)$ ($t > 0$). Ta có khoảng cách từ $A$ đến $\Delta_2$:

$$d(A, \Delta_2) = AB \Leftrightarrow \frac{|\sqrt{3}t + \sqrt{3}t|}{2} = 1 \Leftrightarrow |\sqrt{3}t| = 1 \Rightarrow t = \frac{1}{\sqrt{3}} \quad (\text{vì } t > 0).$$

Vậy $A\left(\dfrac{1}{\sqrt{3}}; -1\right)$. Phương trình đường thẳng $\Delta$ đi qua $A$ và vuông góc với $\Delta_1$:

$$\left(x - \frac{1}{\sqrt{3}}\right) - \sqrt{3}(y + 1) = 0 \Leftrightarrow \sqrt{3}x - 3y - 4 = 0.$$

Khi đó tọa độ $C$ là nghiệm của hệ phương trình

$$\begin{cases} \sqrt{3}x - y = 0 \\ \sqrt{3}x - 3y - 4 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -\dfrac{2}{\sqrt{3}} \\ y = -2. \end{cases}$$

Vậy $I\left(-\dfrac{1}{2\sqrt{3}}; -\dfrac{3}{2}\right)$. Từ đó suy ra phương trình đường tròn $(T)$ là

$$\left(x + \frac{1}{2\sqrt{3}}\right)^2 + \left(y + \frac{3}{2}\right)^2 = 1. \ \square$$

## Bài tập

1. Cho điểm $P(3; 0)$ và hai đường thẳng $d_1 : 2x - y - 2 = 0$ và $d_2 : x + y + 3 = 0$. Gọi $d$ là đường thẳng qua $P$ và cắt $d_1, d_2$ lần lượt tại $A$ và $B$. Viết phương trình đường thẳng $d$ biết rằng $PA = PB$.
2. Cho hai đường thẳng có phương trình: $d_1 : x - y - 1 = 0$, $d_2 : 3x - y + 1 = 0$ và điểm $M(1; 2)$. Viết phương trình đường thẳng $d$ đi qua $M$, cắt $d_1$ và $d_2$ lần lượt tại các điểm $M_1, M_2$ và thỏa mãn một trong các điều kiện sau: a) $MM_1 = MM_2$; b) $MM_1 = 2MM_2$.
3. Viết phương trình đường thẳng chứa ba cạnh của tam giác $ABC$ biết đỉnh $C(4; 3)$, đường phân giác trong và trung tuyến kẻ từ một đỉnh của tam giác lần lượt có phương trình là $x + 2y - 5 = 0$ và $4x + 13y - 10 = 0$.
4. Cho đường tròn $(C)$ có phương trình $x^2 + y^2 - 2x - 6y + 6 = 0$ và điểm $M(-3; 1)$. Gọi $T_1$ và $T_2$ là các tiếp điểm của các tiếp tuyến kẻ từ $M$ đến $(C)$. Viết phương trình đường thẳng $T_1 T_2$.
5. Cho elip $(E)$ có phương trình $\dfrac{x^2}{25} + \dfrac{y^2}{16} = 1$. Tìm trên $(E)$ các điểm $M$ sao cho $MF_1 = 4MF_2$, trong đó $F_1, F_2$ là các tiêu điểm của $(E)$.
