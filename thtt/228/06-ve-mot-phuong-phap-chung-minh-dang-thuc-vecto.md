---
layout: thtt_article
title: "Về một phương pháp chứng minh đẳng thức véctơ"
slug: "06-ve-mot-phuong-phap-chung-minh-dang-thuc-vecto"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Việt Hải (Hải Phòng)"
issue: 228
month: "06"
year: 1996
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/228/06-ve-mot-phuong-phap-chung-minh-dang-thuc-vecto/
---

Để chứng minh một đẳng thức véctơ ta thường dùng các biến đổi véctơ và sử dụng các đẳng thức véctơ cơ bản. Ở đây đưa ra 1 phương pháp chứng minh đẳng thức véctơ khá thuận lợi trong nhiều trường hợp: phương pháp sử dụng hình chiếu véctơ trên 1 trục.

## 1. Hình chiếu của một véctơ trên một trục

Trên mặt phẳng cho $\vec{a} = \overrightarrow{AB}$ và một trục $x$. Gọi $A', B'$ lần lượt là hình chiếu vuông góc của $A$ và $B$ trên $x$ (Hình 1). Ta gọi độ dài đại số $\overline{A'B'}$ là hình chiếu của $\vec{a} = \overrightarrow{AB}$ trên trục $x$, kí hiệu:
$$\overline{A'B'} = \operatorname{ch}_x(\vec{a}) = \operatorname{ch}_x(\overrightarrow{AB}).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-09-vecto-h1.svg' | relative_url }}" alt="Hình 1 — Hình chiếu của véctơ AB trên trục Ox">
  <figcaption>Hình 1 — Hình chiếu của véctơ AB trên trục Ox</figcaption>
</figure>

Với định nghĩa trên ta đưa ra 4 tính chất sau:

- **1.1.** $\operatorname{ch}_x(\vec{a}) = |\vec{a}|\cdot\cos\varphi$, trong đó $\varphi$ là góc tạo bởi $\vec{a}$ và chiều dương của trục $x$.
- **1.2.** $\operatorname{ch}_x(\vec{a} + \vec{b}) = \operatorname{ch}_x(\vec{a}) + \operatorname{ch}_x(\vec{b})$.
- **1.3.** $\forall k \in \mathbb{R}$, $\operatorname{ch}_x(k\vec{a}) = k\operatorname{ch}_x(\vec{a})$.
- **1.4.** $\vec{a} = \vec{b} \Leftrightarrow \operatorname{ch}_x(\vec{a}) = \operatorname{ch}_x(\vec{b})$ và $\operatorname{ch}_y(\vec{a}) = \operatorname{ch}_y(\vec{b})$, trong đó $x$ và $y$ là 2 trục không song song.

Chứng minh các tính chất 1.1, 1.2, 1.3 không có gì khó khăn. Ta chỉ nêu phép chứng minh 1.4:

- *Điều kiện cần:* hiển nhiên do áp dụng 1.1.
- *Điều kiện đủ:* Đặt $\vec{a} = \overrightarrow{AB}$, $\vec{b} = \overrightarrow{CD}$, giả sử:
$$\operatorname{ch}_x(\overrightarrow{AB}) = \overline{A_1 B_1}, \quad \operatorname{ch}_x(\overrightarrow{CD}) = \overline{C_1 D_1}, \quad \operatorname{ch}_y(\overrightarrow{AB}) = \overline{A_2 B_2}, \quad \operatorname{ch}_y(\overrightarrow{CD}) = \overline{C_2 D_2}.$$
Theo giả thiết $\overline{A_1 B_1} = \overline{C_1 D_1}$ và $\overline{A_2 B_2} = \overline{C_2 D_2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-10-vecto-h2.svg' | relative_url }}" alt="Hình 2 — Chứng minh tính chất 1.4 trên hai trục x, y không song song">
  <figcaption>Hình 2 — Chứng minh tính chất 1.4</figcaption>
</figure>

Gọi $E$ là giao của $AA_2$ và $BB_1$, $F$ là giao của $CC_2$ và $DD_1$ (Hình 2). Bằng cách xét 2 tam giác vuông bằng nhau ta suy ra $EA \parallel FC$, $EA = FC$, vậy $EACF$ là hình bình hành $\Rightarrow \overrightarrow{AC} = \overrightarrow{EF}$.

Tương tự $EBDF$ là hình bình hành $\Rightarrow \overrightarrow{BD} = \overrightarrow{EF}$.

Đẳng thức $\overrightarrow{AC} = \overrightarrow{BD}$ chứng tỏ $\overrightarrow{AB} = \overrightarrow{CD}$, hay $\vec{a} = \vec{b}$.

---

## 2. Áp dụng

Các bài toán sau đây đều có thể giải được không cần dùng chiếu véctơ. Bạn đọc có thể so sánh cách giải ở đây và các cách giải đã biết, đặc biệt 2 ví dụ 3 và 4 nếu không dùng chiếu véctơ, cách giải sẽ khó khăn.

### Ví dụ 1
*Cho $H$ và $O$ là trực tâm và tâm đường tròn ngoại tiếp $\triangle ABC$. Chứng minh rằng:*
$$\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-11-vecto-h3.svg' | relative_url }}" alt="Hình 3 — Trực tâm H và tâm ngoại tiếp O của tam giác ABC">
  <figcaption>Hình 3 — Minh họa Ví dụ 1</figcaption>
</figure>

**Giải.**
- Chọn đường thẳng $BC$ là trục, chiều của trục $BC$ là chiều của $\overrightarrow{BC}$ (Hình 3). Gọi $M$ là trung điểm $BC$. Ta có:
$$\begin{aligned}
\operatorname{ch}_{BC}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}) &= \operatorname{ch}_{BC}(\overrightarrow{OA}) + \operatorname{ch}_{BC}(\overrightarrow{OB} + \overrightarrow{OC}) \\
&= \operatorname{ch}_{BC}(\overrightarrow{OA}) + \operatorname{ch}_{BC}(2\overrightarrow{OM}) = \operatorname{ch}_{BC}(\overrightarrow{OA}) + 0 = \operatorname{ch}_{BC}(\overrightarrow{OH}).
\end{aligned}$$
- Tương tự với $AB$ là trục thì $\operatorname{ch}_{AB}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}) = \operatorname{ch}_{AB}(\overrightarrow{OH})$.

Theo 1.4 ta có đẳng thức $(1)$.

---

### Ví dụ 2 *(xem bài tập 3, 4 ôn tập cuối năm, HH10)*
*Cần và đủ để điểm $I$ là tâm đường tròn nội tiếp $\triangle ABC$ là:*
$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-12-vecto-h4.svg' | relative_url }}" alt="Hình 4 — Tâm nội tiếp I và hình chiếu trên trục x vuông góc với IA">
  <figcaption>Hình 4 — Minh họa Ví dụ 2</figcaption>
</figure>

**Giải.**
- *Điều kiện cần:* Giả sử $I$ là tâm đường tròn nội tiếp $\triangle ABC$ (Hình 4). Lấy trục $x$ là đường thẳng vuông góc với $IA$ tại $A$, có chiều như hình vẽ. Hạ $BB_1, CC_1$ vuông góc với $x$. Ta có:
$$\operatorname{ch}_x(a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC}) = 0 + \operatorname{ch}_x(b\overrightarrow{IB} + c\overrightarrow{IC}) = b\overline{AB_1} + c\overline{AC_1}.$$
Gọi $A_1$ là giao của $AI$ và $BC$, ta có nhận xét: $\overline{AB_1}$ và $\overline{AC_1}$ ngược hướng và $AB_1 : AC_1 = A_1 B : A_1 C = c : b$ (theo tính chất của đường phân giác $AA_1$). Bởi vậy:
$$b\overline{AB_1} + c\overline{AC_1} = 0 \Rightarrow \operatorname{ch}_x(a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC}) = 0 = \operatorname{ch}_x(\vec{0}).$$
Tương tự, gọi $y$ là trục vuông góc với $IB$ tại $B$ thì $\operatorname{ch}_y(a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC}) = \operatorname{ch}_y(\vec{0})$. Theo 1.4 ta có đẳng thức $(2)$.
- *Điều kiện đủ:* Giả sử có điểm $I$ thỏa mãn $(2)$. Gọi $I_1$ là tâm đường tròn nội tiếp $\triangle ABC$. Theo điều kiện cần, $I_1$ phải thỏa mãn:
$$a\overrightarrow{I_1 A} + b\overrightarrow{I_1 B} + c\overrightarrow{I_1 C} = \vec{0}. \tag{2'}$$
Từ $(2)$ và $(2')$ có:
$$\vec{0} = a(\overrightarrow{AI} - \overrightarrow{AI_1}) + b(\overrightarrow{BI} - \overrightarrow{BI_1}) + c(\overrightarrow{CI} - \overrightarrow{CI_1}) \Leftrightarrow (a + b + c)\overrightarrow{I_1 I} = \vec{0} \Leftrightarrow \overrightarrow{I_1 I} = \vec{0},$$
tức là $I$ trùng với $I_1$.

---

### Ví dụ 3
*Gọi $(O, R)$ và $(I, r)$ là các đường tròn ngoại tiếp và nội tiếp $\triangle ABC$. $D, E, F$ lần lượt là tiếp điểm của $(I, r)$ với $BC, CA, AB$. Gọi $K$ là trọng tâm $\triangle DEF$. Chứng minh rằng:*
$$\overrightarrow{OI} = \frac{3R}{r}\overrightarrow{IK}. \tag{3}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-13-vecto-h5.svg' | relative_url }}" alt="Hình 5 — Đường tròn ngoại tiếp (O, R) và nội tiếp (I, r) của tam giác ABC">
  <figcaption>Hình 5 — Minh họa Ví dụ 3</figcaption>
</figure>

**Giải.** Để ý rằng:
$$(3) \Leftrightarrow \overrightarrow{OI} = \frac{3R}{r}\cdot\frac{1}{3}(\overrightarrow{ID} + \overrightarrow{IE} + \overrightarrow{IF}) = \frac{R}{r}(\overrightarrow{ID} + \overrightarrow{IE} + \overrightarrow{IF}).$$

Lấy $BC$ là trục với chiều là chiều của $\overrightarrow{BC}$, kẻ $OM \perp BC$, gọi $\beta = \widehat{ABC}$, $\gamma = \widehat{ACB}$ (Hình 5). Ta có:
$$\operatorname{ch}_{BC}(\overrightarrow{OI}) = \operatorname{ch}_{BC}(\overrightarrow{BI} - \overrightarrow{BO}) = \overline{BD} - \overline{BM} = \frac{a + c - b}{2} - \frac{a}{2} = \frac{c - b}{2}.$$

Mặt khác:
$$\operatorname{ch}_{BC}(\overrightarrow{ID} + \overrightarrow{IE} + \overrightarrow{IF}) = 0 + \operatorname{ch}_{BC}(\overrightarrow{IE}) + \operatorname{ch}_{BC}(\overrightarrow{IF}) = r\cos(90^\circ - \gamma) + r\cos(90^\circ + \beta)$$
(đó là vì $\overrightarrow{IE}, \overrightarrow{IF}$ là 2 véctơ có độ dài $r$, tạo với chiều dương của trục $BC$ các góc $90^\circ - \gamma$ và $90^\circ + \beta$).

Sau đó áp dụng định lí sin vào $\triangle ABC$ ta có:
$$\operatorname{ch}_{BC}(\overrightarrow{IE}) + \operatorname{ch}_{BC}(\overrightarrow{IF}) = r(\sin\gamma - \sin\beta) = \frac{r}{2R}(c - b).$$

Như vậy:
$$\operatorname{ch}_{BC}(\overrightarrow{OI}) = \frac{c - b}{2} = \operatorname{ch}_{BC}\left(\frac{R}{r}(\overrightarrow{ID} + \overrightarrow{IE} + \overrightarrow{IF})\right).$$

Cũng tương tự như vậy khi chọn $AC$ là trục và ta suy ra $(3)$.

---

### Ví dụ 4
*Cho $a, b, c$ là 3 cạnh $\triangle ABC$, $M$ và $O$ là trọng tâm và tâm đường tròn ngoại tiếp $\triangle ABC$, còn $S = S_{\triangle ABC}$. Gọi $\vec{n}_1, \vec{n}_2, \vec{n}_3$ là các véctơ đơn vị lần lượt vuông góc với $BC, CA, AB$, cùng chiều với các véctơ $\overrightarrow{ID}, \overrightarrow{IE}, \overrightarrow{IF}$ trong ví dụ 3. Chứng minh rằng:*
$$a^3\vec{n}_1 + b^3\vec{n}_2 + c^3\vec{n}_3 = 12S\cdot\overrightarrow{MO}. \tag{4}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-14-vecto-h6.svg' | relative_url }}" alt="Hình 6 — Trọng tâm M, tâm ngoại tiếp O và các véctơ pháp tuyến đơn vị n1, n2, n3">
  <figcaption>Hình 6 — Minh họa Ví dụ 4</figcaption>
</figure>

**Giải.** Tương tự ví dụ 3: hạ $AK \perp BC$, gọi $N$ là trung điểm $BC$. Vì $\overrightarrow{OM} = \dfrac{1}{3}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})$ nên:
$$\begin{aligned}
\operatorname{ch}_{BC}(\overrightarrow{MO}) &= \frac{1}{3}\left[\operatorname{ch}_{BC}(\overrightarrow{AO}) - \operatorname{ch}_{BC}(\overrightarrow{OB} + \overrightarrow{OC})\right] = \frac{1}{3}\operatorname{ch}_{BC}(\overrightarrow{AO}) \\
&= \frac{1}{3}\operatorname{ch}_{BC}(\overrightarrow{BO} - \overrightarrow{BA}) = \frac{1}{3}(\overline{BN} - \overline{BK}) = \frac{1}{6}(\overline{KC} - \overline{BK}) = \frac{1}{6}\cdot\frac{b^2 - c^2}{a}
\end{aligned}$$
(theo định lí Pitago).

Mặt khác (xem ví dụ 3):
$$\operatorname{ch}_{BC}(a^3\vec{n}_1 + b^3\vec{n}_2 + c^3\vec{n}_3) = \operatorname{ch}_{BC}(b^3\vec{n}_2 + c^3\vec{n}_3) = b^3\sin\gamma - c^3\sin\beta = \frac{b^3 c - c^3 b}{2R}.$$

Do $S_{\triangle ABC} = \dfrac{abc}{4R}$ nên ta có:
$$\frac{b^3 c - c^3 b}{2R} = \frac{abc}{R}\cdot\frac{b^2 - c^2}{2a} = 4S\cdot\frac{b^2 - c^2}{2a} = \frac{2S(b^2 - c^2)}{a}.$$

Như vậy $\operatorname{ch}_{BC}(a^3\vec{n}_1 + b^3\vec{n}_2 + c^3\vec{n}_3) = \operatorname{ch}_{BC}(12S\overrightarrow{MO}) = \dfrac{2S(b^2 - c^2)}{a}$.

Hoàn toàn tương tự khi lấy $AB$ làm trục và ta suy ra điều phải chứng minh.

---

### Bài tập tự luyện và sáng tạo

Để áp dụng được phương pháp trên, bạn đọc hãy tự chứng minh đẳng thức sau:
$$(\sin 2A)\overrightarrow{OA} + (\sin 2B)\overrightarrow{OB} + (\sin 2C)\overrightarrow{OC} = \vec{0}, \tag{5}$$
trong đó $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$.

Đến đây bạn đọc cũng tự thấy: từ một đẳng thức véctơ đã biết, bằng phép chiếu trên trục thích hợp ta sẽ được các đẳng thức tương ứng. Nói cách khác ta có thể sáng tạo ra những bài toán mới. Chẳng hạn khi ta chứng minh được $(5)$ bằng các phương pháp khác, ta sẽ có các đẳng thức sau:
$$(b^2 - c^2)\sin 2A = a^2(\sin 2C - \sin 2B), \tag{5.1}$$
$$(c^2 - a^2)\sin 2B = b^2(\sin 2A - \sin 2C), \tag{5.2}$$
$$(a^2 - b^2)\sin 2C = c^2(\sin 2B - \sin 2A). \tag{5.3}$$
