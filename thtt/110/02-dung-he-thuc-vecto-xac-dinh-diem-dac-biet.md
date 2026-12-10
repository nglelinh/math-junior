---
layout: thtt_article
title: "Dùng hệ thức véctơ để xác định các điểm đặc biệt trong tam giác và trong tứ diện"
slug: "02-dung-he-thuc-vecto-xac-dinh-diem-dac-biet"
section: "Bài viết chuyên đề"
category: "Bài viết chuyên đề"
author: "Nguyễn Công Quỳ (Đại học Sư phạm T.P. Hồ Chí Minh)"
issue: 110
month: 5
year: 1979
magazine_pages: "4–7"
pages: "Tr. 4–7"
lang: vi
permalink: /thtt/110/02-dung-he-thuc-vecto-xac-dinh-diem-dac-biet/
prev_url: /thtt/110/01-so-phuc-vecto-va-cac-phep-bien-hinh/
next_url: /thtt/110/03-giai-bai-ky-truoc-107/
---

Trong nhiều bài toán hình học phẳng cũng như không gian, phương pháp vectơ tỏ ra rất có hiệu lực. Để giúp các bạn có thể vận dụng được phương pháp đó, bài này sẽ nêu lên cách xác định bằng vectơ một số điểm đặc biệt như trọng tâm, tâm các đường tròn (hay mặt cầu) ngoại tiếp, nội tiếp, bàng tiếp... của tam giác (hay tứ diện).

## I. Bài toán trong mặt phẳng

Trước hết chúng ta bắt đầu bằng những bài toán trong mặt phẳng.

**1.** Xét bài toán sau đây: *Cho một điểm $M$ nằm trong một tam giác $A_1A_2A_3$. Hãy xác định các số thực $k_1, k_2$ và $k_3$ không đồng thời bằng $0$ sao cho*

$$\sum k_i \overrightarrow{MA_i} = \vec{0}$$

(ký hiệu $\sum$ ở đây và suốt trong mục I được hiểu là tổng $\sum_{i=1}^3$).

Trước hết ta thấy rằng nếu $(k_1, k_2, k_3)$ là một bộ số thực thỏa mãn hệ thức đã cho thì mọi bộ số thực $(\lambda k_1, \lambda k_2, \lambda k_3)$ trong đó $\lambda$ là một số thực khác $0$, đều thỏa mãn hệ thức đã cho. Vì vậy nghiệm của bài toán được xác định sai khác một thừa số khác $0$.

Để giải bài toán này, ta hãy gọi $B_i$ là giao điểm của đường nối $M$ và đỉnh $A_i$ với cạnh đối diện ($i = 1, 2, 3$); $s_1, s_2, s_3$ theo thứ tự là diện tích các tam giác $MA_2A_3$, $MA_3A_1$ và $MA_1A_2$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Tam giác A1A2A3 với điểm M bên trong, các giao điểm B1, B2, B3 và chân đường cao N2, N3">
  <figcaption>Hình 1</figcaption>
</figure>

Nếu $N_2$ và $N_3$ lần lượt là chân các đường vuông góc hạ từ $A_2$ và $A_3$ xuống $A_1B_1$ thì

$$\frac{\overline{B_1A_2}}{\overline{B_1A_3}} = -\frac{A_2N_2}{A_3N_3} = -\frac{\frac{1}{2}A_2N_2 \cdot MA_1}{\frac{1}{2}A_3N_3 \cdot MA_1} = -\frac{s_3}{s_2}.$$

Nếu $P$ là một điểm bất kỳ trong mặt phẳng thì hệ thức

$$\frac{\overline{B_1A_2}}{\overline{B_1A_3}} = -\frac{s_3}{s_2}$$

có thể viết thành $\dfrac{\overrightarrow{PA_2} - \overrightarrow{PB_1}}{\overrightarrow{PA_3} - \overrightarrow{PB_1}} = -\dfrac{s_3}{s_2}$, từ đó rút ra

$$(s_2 + s_3)\overrightarrow{PB_1} = s_2\overrightarrow{PA_2} + s_3\overrightarrow{PA_3}. \tag{1}$$

Ta hãy chọn $P$ là điểm chia đoạn $A_1B_1$ theo tỷ số $-\dfrac{s_2 + s_3}{s_1}$, tức là $\dfrac{\overline{PA_1}}{\overline{PB_1}} = -\dfrac{s_2 + s_3}{s_1}$ hay

$$s_1\overrightarrow{PA_1} + (s_2 + s_3)\overrightarrow{PB_1} = \vec{0}.$$

Hệ thức này cùng với $(1)$ cho ta $s_1\overrightarrow{PA_1} + s_2\overrightarrow{PA_2} + s_3\overrightarrow{PA_3} = \vec{0}$ hay

$$\sum s_i\overrightarrow{PA_i} = \vec{0}. \tag{2}$$

Như vậy, điểm $P$ xác định bởi hệ thức $(2)$ nằm trên đường thẳng $A_1B_1$.

Để ý rằng trong hệ thức $(2)$, các chỉ số $1, 2, 3$ có vai trò như nhau, nên bằng cách tương tự ta cũng chứng minh được điểm $P$ xác định bởi hệ thức $(2)$ cũng nằm trên các đường thẳng $A_2B_2$ và $A_3B_3$. Nói cách khác điểm $P$ xác định như vậy chính là điểm $M$ đã cho.

Như vậy là ta đã chứng minh được rằng $k_i$ tỷ lệ với $s_i$ ($i = 1, 2, 3$), và *với mọi điểm $M$ nằm trong tam giác $A_1A_2A_3$ ta có hệ thức*

$$\sum s_i\overrightarrow{MA_i} = \vec{0}. \tag{I}$$

Nếu $O$ là một điểm tùy ý trong mặt phẳng thì hệ thức trên có thể viết thành $\sum s_i(\overrightarrow{OA_i} - \overrightarrow{OM}) = \vec{0}$ từ đó rút ra $\overrightarrow{OM} = \dfrac{\sum s_i\overrightarrow{OA_i}}{\sum s_i} = \dfrac{\sum s_i\overrightarrow{OA_i}}{S}$ với $S$ là diện tích tam giác $A_1A_2A_3$. Để cho gọn ta sẽ quy ước ký hiệu theo vectơ bán kính tức là viết $\overrightarrow{OM} = \vec{M}$, $\overrightarrow{OA_i} = \vec{A}_i$. Như vậy hệ thức trên có thể viết thành

$$\vec{M} = \frac{\sum s_i\vec{A}_i}{S}. \tag{I'}$$

**2.** Trường hợp điểm $M$ nằm ngoài tam giác $A_1A_2A_3$, bằng đường lối tương tự trên ta dễ dàng đi tới kết quả sau đây. Nếu ta đánh số các miền của mặt phẳng như ở hình 2 thì trong trường hợp $M$ thuộc miền $\alpha_1$ hoặc $\alpha'_1$ thì hệ thức $(\text{I})$ được thay thế bởi:

$$-s_1\overrightarrow{MA_1} + s_2\overrightarrow{MA_2} + s_3\overrightarrow{MA_3} = \vec{0},$$

còn $(\text{I'})$ thì được thay thế bởi các hệ thức

$$\vec{M} = \frac{-s_1\vec{A}_1 + s_2\vec{A}_2 + s_3\vec{A}_3}{S} \quad \text{nếu } M \in \alpha_1,$$

hoặc

$$\vec{M} = \frac{s_1\vec{A}_1 - s_2\vec{A}_2 - s_3\vec{A}_3}{S} \quad \text{nếu } M \in \alpha'_1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Bảy miền mặt phẳng xác định bởi các đường thẳng chứa ba cạnh tam giác A1A2A3">
  <figcaption>Hình 2</figcaption>
</figure>

Trường hợp $M$ nằm trong các miền khác cũng được giải quyết tương tự. Còn nếu $M$ nằm trên một hoặc hai trong những đường thẳng $A_2A_3, A_3A_1, A_1A_2$ thì các hệ thức $(\text{I})$ và $(\text{I'})$ vẫn đúng. Lúc đó sẽ có một hoặc hai trong những số $s_i$ bằng $0$.

**3.** Bây giờ ta hãy vận dụng các kết quả đã thu được để xác định các điểm đặc biệt trong tam giác.

**a)** Nếu điểm $M$ trùng với trọng tâm $G$ của tam giác $A_1A_2A_3$ thì rõ ràng $s_1 = s_2 = s_3$ và ta thu được các kết quả quen thuộc

$$\sum \overrightarrow{GA_i} = \vec{0} \quad \text{và} \quad \vec{G} = \frac{\sum \vec{A}_i}{3}.$$

**b)** Nếu điểm $M$ trùng với tâm $I$ của đường tròn nội tiếp tam giác $A_1A_2A_3$ thì $\dfrac{s_1}{a_1} = \dfrac{s_2}{a_2} = \dfrac{s_3}{a_3} = \dfrac{r}{2}$ trong đó $a_1 = A_2A_3$, $a_2 = A_3A_1$, $a_3 = A_1A_2$ và $r$ là bán kính đường tròn nội tiếp. Hệ thức $(\text{I})$ trở thành

$$\sum a_i\overrightarrow{IA_i} = \vec{0}. \tag{3}$$

Để ý đến các hệ thức $a_1h_1 = a_2h_2 = a_3h_3$ ($h_i$ là đường cao hạ từ $A_i$) và $\dfrac{a_1}{\sin A_1} = \dfrac{a_2}{\sin A_2} = \dfrac{a_3}{\sin A_3}$, từ hệ thức $(3)$ ta suy ra

$$\sum h_i^{-1}\overrightarrow{IA_i} = \vec{0},$$

$$\sum \sin A_i\,\overrightarrow{IA_i} = \vec{0}.$$

Từ đó suy ra các hệ thức

$$\vec{I} = \frac{\sum a_i\vec{A}_i}{2p}$$

(trong đó $p$ là nửa chu vi của tam giác),

$$\vec{I} = \frac{h_2h_3\vec{A}_1 + h_3h_1\vec{A}_2 + h_1h_2\vec{A}_3}{h_2h_3 + h_3h_1 + h_1h_2},$$

$$\vec{I} = \frac{\sum \sin A_i\,\vec{A}_i}{\sum \sin A_i} = \frac{\sum \sin A_i\,\vec{A}_i}{4\prod \cos(A_i/2)}$$

(với $\prod = \prod_{i=1}^3$ là ký hiệu tích).

**c)** Nếu điểm $M$ trùng với tâm $I_1$ của đường tròn bàng tiếp tam giác $A_1A_2A_3$ nằm trong góc $\widehat{A_2A_1A_3}$ thì ta thu được các hệ thức

$$-a_1\overrightarrow{I_1A_1} + a_2\overrightarrow{I_1A_2} + a_3\overrightarrow{I_1A_3} = \vec{0},$$

$$-h_1^{-1}\overrightarrow{I_1A_1} + h_2^{-1}\overrightarrow{I_1A_2} + h_3^{-1}\overrightarrow{I_1A_3} = \vec{0},$$

$$-\sin A_1\,\overrightarrow{I_1A_1} + \sin A_2\,\overrightarrow{I_1A_2} + \sin A_3\,\overrightarrow{I_1A_3} = \vec{0},$$

$$\vec{I}_1 = \frac{-a_1\vec{A}_1 + a_2\vec{A}_2 + a_3\vec{A}_3}{2(p - a_1)},$$

$$\vec{I}_1 = \frac{-h_2h_3\vec{A}_1 + h_3h_1\vec{A}_2 + h_1h_2\vec{A}_3}{-h_2h_3 + h_3h_1 + h_1h_2},$$

$$\vec{I}_1 = \frac{-\sin A_1\,\vec{A}_1 + \sin A_2\,\vec{A}_2 + \sin A_3\,\vec{A}_3}{-\sin A_1 + \sin A_2 + \sin A_3} = \frac{-\sin A_1\,\vec{A}_1 + \sin A_2\,\vec{A}_2 + \sin A_3\,\vec{A}_3}{4\cos(A_1/2)\sin(A_2/2)\sin(A_3/2)}.$$

**d)** Nếu điểm $M$ trùng với tâm $O$ của đường tròn ngoại tiếp tam giác $A_1A_2A_3$ (hình 3) thì

$$\frac{s_1}{\sin\widehat{A_2OA_3}} = \frac{s_2}{\sin\widehat{A_3OA_1}} = \frac{s_3}{\sin\widehat{A_1OA_2}}$$

hay

$$\frac{s_1}{\sin 2A_1} = \frac{s_2}{\sin 2A_2} = \frac{s_3}{\sin 2A_3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3: Tâm O của đường tròn ngoại tiếp tam giác A1A2A3">
  <figcaption>Hình 3</figcaption>
</figure>

Vì vậy các hệ thức $(\text{I})$ và $(\text{I'})$ lần lượt cho ta

$$\sum \sin 2A_i\,\overrightarrow{OA_i} = \vec{0}$$

và

$$\vec{O} = \frac{\sum \sin 2A_i\,\vec{A}_i}{\sum \sin 2A_i} = \frac{\sum \sin 2A_i\,\vec{A}_i}{4\prod \sin A_i}.$$

Chúng ta có thể kiểm nghiệm lại rằng các hệ thức này đúng với mọi vị trí của tâm $O$ (ở trong, ở ngoài hay ở trên biên của tam giác), tức là đúng cho mọi tam giác (có toàn góc nhọn, có góc tù hay góc vuông).

**e)** Trường hợp điểm $M$ trùng với trực tâm của tam giác xin dành cho các bạn nghiên cứu.

## II. Mở rộng vào hình học không gian

Bây giờ ta hãy mở rộng các kết quả trên vào hình học không gian.

**1.** Trước hết xét bài toán: *Cho một điểm $M$ nằm trong tứ diện $A_1A_2A_3A_4$. Hãy xác định các số thực $k_1, k_2, k_3$ và $k_4$ không đồng thời bằng $0$ sao cho*

$$\sum k_i\overrightarrow{MA_i} = \vec{0}$$

(ký hiệu $\sum$ ở đây về sau sẽ được hiểu là tổng $\sum_{i=1}^4$).

Cũng như ở mục trên, ta nhận xét rằng nghiệm của bài toán được xác định sai khác một thừa số khác $0$.

Để giải bài toán này ta hãy gọi $v_1, v_2, v_3$, và $v_4$ theo thứ tự là thể tích các tứ diện $MA_2A_3A_4$, $MA_3A_4A_1$, $MA_4A_1A_2$ và $MA_1A_2A_3$.

Giả sử đường thẳng nối $M$ với đỉnh $A_i$ cắt mặt đối diện tại $B_i$ ($i = 1, 2, 3, 4$).

Ta ký hiệu $s_1, s_2, s_3$ lần lượt là diện tích các tam giác $B_4A_2A_3$, $B_4A_3A_1$ và $B_4A_1A_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4: Tứ diện A1A2A3A4 với điểm M bên trong và hình chiếu B4 lên mặt đáy A1A2A3">
  <figcaption>Hình 4</figcaption>
</figure>

Trước hết ta hãy chứng minh rằng $\dfrac{s_1}{s_2} = \dfrac{v_1}{v_2}$. Thật vậy, với ký hiệu $V$ là thể tích ta có:

$$\begin{aligned}
\frac{s_1}{s_2} &= \frac{V(A_4B_4A_3A_2)}{V(A_4B_4A_3A_1)} = \frac{V(MB_4A_3A_2)}{V(MB_4A_3A_1)} \\
&= \frac{V(A_4B_4A_3A_2) - V(MB_4A_3A_2)}{V(A_4B_4A_3A_1) - V(MB_4A_3A_1)} = \frac{v_1}{v_2}.
\end{aligned}$$

Tương tự ta cũng chứng minh được $\dfrac{s_2}{s_3} = \dfrac{v_2}{v_3}$. Từ đó có

$$\frac{s_1}{v_1} = \frac{s_2}{v_2} = \frac{s_3}{v_3}. \tag{4}$$

Từ hệ thức $(\text{I'})$ ở mục I ta có

$$\vec{B}_4 = \frac{s_1\vec{A}_1 + s_2\vec{A}_2 + s_3\vec{A}_3}{s_1 + s_2 + s_3}. \tag{5}$$

Từ các hệ thức $(4)$ và $(5)$ ta suy ra

$$\vec{B}_4 = \frac{v_1\vec{A}_1 + v_2\vec{A}_2 + v_3\vec{A}_3}{v_1 + v_2 + v_3},$$

từ đó có

$$(v_1 + v_2 + v_3)\vec{B}_4 = v_1\vec{A}_1 + v_2\vec{A}_2 + v_3\vec{A}_3,$$

tức là

$$(v_1 + v_2 + v_3)\overrightarrow{PB_4} = v_1\overrightarrow{PA_1} + v_2\overrightarrow{PA_2} + v_3\overrightarrow{PA_3} \tag{6}$$

trong đó $P$ là một điểm tùy ý trong không gian.

Nếu ta chọn $P$ là điểm chia đoạn thẳng $A_4B_4$ theo tỷ số $-\dfrac{v_1 + v_2 + v_3}{v_4}$, tức là $\dfrac{\overline{PA_4}}{\overline{PB_4}} = -\dfrac{v_1 + v_2 + v_3}{v_4}$ thì ta sẽ có $v_4\overrightarrow{PA_4} + (v_1 + v_2 + v_3)\overrightarrow{PB_4} = \vec{0}$, hay kết hợp với $(6)$:

$$v_1\overrightarrow{PA_1} + v_2\overrightarrow{PA_2} + v_3\overrightarrow{PA_3} + v_4\overrightarrow{PA_4} = \vec{0}. \tag{7}$$

Như vậy tức là: nếu điểm $P$ thỏa mãn hệ thức $(7)$ thì nó nằm trên đường thẳng $A_4B_4$. Nhận xét rằng các chỉ số $1, 2, 3, 4$ tham gia vào hệ thức $(7)$ với vai trò ngang nhau nên bằng cách tương tự trên ta cũng chứng minh được rằng điểm $P$ xác định bởi hệ thức $(7)$ nằm trên các đường thẳng $A_1B_1, A_2B_2, A_3B_3$. Nói cách khác điểm $P$ chính là điểm $M$ đã cho.

Như vậy ta đã thấy rằng $k_i$ tỷ lệ với $v_i$ ($i = 1, 2, 3, 4$), và *với mọi điểm $M$ nằm trong tứ diện $A_1A_2A_3A_4$ ta có hệ thức*

$$\sum v_i\overrightarrow{MA_i} = \vec{0}. \tag{II}$$

Cũng với cách ký hiệu vectơ bán kính như ở mục trên: $\overrightarrow{OM} = \vec{M}$, $\overrightarrow{OA_i} = \vec{A}_i$, ta đưa được $(\text{II})$ về một hệ thức tương đương

$$\vec{M} = \frac{\sum v_i\vec{A}_i}{V} \tag{II'}$$

với $V$ là thể tích tứ diện $A_1A_2A_3A_4$.

**2.** Trường hợp điểm $M$ nằm ngoài tứ diện xin dành cho các bạn nghiên cứu. Nói chung ta thu được những hệ thức tương tự $(\text{II})$ và $(\text{II'})$ trong đó một vài số $v_i$ được thay bởi $-v_i$.

**3.** Ta hãy vận dụng các kết quả trên vào các điểm đặc biệt của tứ diện.

**a)** Nếu $M$ trùng với trọng tâm $G$ của tứ diện thì $v_1 = v_2 = v_3 = v_4$ và ta đi tới những hệ thức quen thuộc:

$$\sum \overrightarrow{GA_i} = \vec{0} \quad \text{và} \quad \vec{G} = \frac{\sum \vec{A}_i}{4}.$$

**b)** Nếu $M$ trùng với tâm $I$ của mặt cầu nội tiếp tứ diện thì ta có $\dfrac{v_1}{S_1} = \dfrac{v_2}{S_2} = \dfrac{v_3}{S_3} = \dfrac{v_4}{S_4}$ (với $S_i$ là diện tích mặt đối diện với đỉnh $A_i$) và $S_1h_1 = S_2h_2 = S_3h_3 = S_4h_4$ (với $h_i$ là đường cao hạ từ đỉnh $A_i$).

Từ đó các hệ thức $(\text{II})$ và $(\text{II'})$ sẽ cho

$$\sum S_i\overrightarrow{IA_i} = \vec{0}, \qquad \sum h_i^{-1}\overrightarrow{IA_i} = \vec{0},$$

$$\vec{I} = \frac{\sum S_i\vec{A}_i}{S}$$

($S$ là diện tích toàn phần của tứ diện),

$$\vec{I} = \frac{\sum h_i^{-1}\vec{A}_i}{\sum h_i^{-1}}.$$

Chúng ta có thể tiếp tục áp dụng các hệ thức $(\text{II})$ và $(\text{II'})$ cho các trường hợp điểm $M$ trùng với tâm các mặt cầu bàng tiếp, ngoại tiếp... của tứ diện như đã khảo sát ở mục trên để thu được các kết quả khác.
