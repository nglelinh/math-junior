---
layout: thtt_article
title: "Khai thác một tính chất đường tròn nội tiếp của tam giác"
slug: 01-khai-thac-mot-tinh-chat-duong-tron-noi-tiep-cua-tam-giac
section: "Dành cho Trung học cơ sở"
author: "Lê Bá Hoàng (Phòng GD–ĐT Hồng Lĩnh, Hà Tĩnh)"
issue: 464
month: "02"
year: 2016
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/464/01-khai-thac-mot-tinh-chat-duong-tron-noi-tiep-cua-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Việc hình thành kỹ năng giải toán là rất khó, nhưng với môn hình học thì nhiều học sinh khi gặp một bài toán thường lúng túng không biết bắt đầu từ đâu, có học sinh còn né tránh. Đặc biệt là khả năng nhận ra các bài toán cùng dạng. Trong bài viết này chúng tôi muốn cùng bạn đọc tìm hiểu thêm về một ứng dụng của tính chất đường tròn nội tiếp tam giác.*

Đường tròn nội tiếp của tam giác tiếp xúc với các cạnh và có tâm là giao điểm của các đường phân giác trong. Giả sử $\triangle ABC$ có đường tròn tâm $O$ nội tiếp tam giác tiếp xúc với các cạnh $AB = c$, $BC = a$, $CA = b$ tại các điểm $K, M, N$ ta kí hiệu độ dài các đoạn thẳng như hình 1. Khi đó $K, M, N$ là hình chiếu của $O$ trên $AB, CB, CA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường tròn nội tiếp tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Theo tính chất tiếp tuyến ta có:

- $\begin{cases} AK = AN = \dfrac{b+c-a}{2} \\ BK = BM = \dfrac{a+c-b}{2} \\ CM = CN = \dfrac{a+b-c}{2} \end{cases}$ $(1)$
- $S_{ABC} = \dfrac{r(a+b+c)}{2}$ $(*)$ với $r$ là bán kính đường tròn nội tiếp của $\triangle ABC$.

Để hiểu thêm về ứng dụng của tính chất đơn giản trên ta xét một số thí dụ sau:

---

### Thí dụ 1
Cho tam giác $ABC$ có $BC = 14\text{ (cm)}$, $AC - AB = 2\text{ (cm)}$. Gọi $O$ là tâm đường tròn nội tiếp của tam giác, $M$ là hình chiếu vuông góc của $O$ trên $BC$. Tính độ dài các đoạn thẳng $BM, CM$.

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

Theo tính chất $(1)$ ta có

$$CM = \frac{BC + AC - AB}{2} = \frac{14 + 2}{2} = 8\text{ (cm)}.$$

Suy ra $BM = BC - CM = 14 - 8 = 6\text{ (cm)}$. $\square$

*Nhận xét.* Bài toán này tuy không khó nhưng nếu không chọn đúng hướng đi thì việc giải có thể gặp khó khăn. Ở đây ta nhận thấy trong $\triangle ABC$, $BC$ có độ dài đã biết, hiệu $AC - AB$ có độ dài đã biết, nên ta nghĩ ngay đến tính chất $(1)$.

---

### Thí dụ 2
Cho tam giác $ABC$ vuông tại $A$ có đường tròn nội tiếp tiếp xúc với cạnh huyền $BC$ tại $M$ và $BM = m$, $CM = n$ (với $m, n$ là độ dài đã biết). Tính diện tích của tam giác $ABC$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

Ta kí hiệu độ dài các cạnh như hình 3. Do $\triangle ABC$ vuông tại $A$ nên $S_{ABC} = \dfrac{bc}{2}$ và $a^2 - (b^2 + c^2) = 0$. Gọi $O$ là tâm đường tròn nội tiếp của $\triangle ABC$. Khi đó theo $(1)$ ta có:

$$mn = \left(\frac{a+b-c}{2}\right)\left(\frac{a+c-b}{2}\right) = \frac{1}{4}\left[a + (b-c)\right]\left[a - (b-c)\right]$$

$$= \frac{1}{4}\left[a^2 - (b-c)^2\right] = \frac{1}{4}\left[a^2 - (b^2 + c^2) + 2bc\right] = \frac{bc}{2} = S_{ABC}.$$

Vậy $S_{ABC} = m \cdot n$. $\square$

*Nhận xét.* Nếu giữ nguyên giả thiết ở thí dụ 2 và cho biết diện tích $\triangle ABC$ bằng $m \cdot n$ thì ta cũng sẽ chứng minh được $\triangle ABC$ vuông tại $A$.

---

### Thí dụ 3
Đường tròn tâm $O$ nội tiếp tam giác $ABC$ tiếp xúc với cạnh $AB$ tại $D$. Tính số đo của $\widehat{ACB}$ biết rằng $AC \cdot BC = 2AD \cdot BD$.

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $E$ và $F$ lần lượt là các tiếp điểm của đường tròn $(O)$ với các cạnh $BC, CA$. Ta có $AF = AD = x$; $BE = BD = y$. Theo $(1)$ ta có

$$\begin{cases} x = \dfrac{b+c-a}{2} \\ y = \dfrac{a+c-b}{2} \end{cases}$$

Từ $AC \cdot BC = 2AD \cdot BD \Leftrightarrow ab = 2xy$, suy ra

$$ab = 2 \cdot \frac{(c+b-a)}{2} \cdot \frac{(a+c-b)}{2}$$

$$\Leftrightarrow 2ab = \left[c + (b-a)\right]\left[c - (b-a)\right] \Leftrightarrow 2ab = c^2 - (b-a)^2$$

$$\Leftrightarrow 2ab = c^2 - (a^2 + b^2) + 2ab$$

$$\Leftrightarrow c^2 - (a^2 + b^2) = 0 \Leftrightarrow c^2 = a^2 + b^2.$$

Vậy $\triangle ABC$ vuông tại $C$, suy ra $\widehat{ACB} = 90^\circ$. $\square$

---

### Thí dụ 4
Cho tam giác $ABC$ vuông tại $A$ và $AC > AB$. Gọi $O$ là trung điểm của $BC$ và $I$ là tâm đường tròn nội tiếp tam giác. Tính tỷ số $\dfrac{AB}{AC}$ biết rằng $\widehat{BIO} = 90^\circ$. *(Bài T5/367 TH&TT số 367, tháng 1 năm 2008).*

**Lời giải.** Gọi $E$ và $F$ lần lượt là các tiếp điểm của đường tròn $(I)$ với các cạnh $AC, AB$. Do $\triangle ABC$ vuông tại $A$ nên tứ giác $AFIE$ là hình vuông $\Rightarrow AE = AF = FI = IE = r$. Gọi $H$ là hình chiếu của $I$ trên $BC$, khi đó ta có $IH = r$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 4">
  <figcaption>Hình 5</figcaption>
</figure>

Đặt $BC = a$, $AB = b$, $AC = c$. Theo $(1)$ ta có

$$r = \frac{b+c-a}{2}; \quad m = \frac{a+b-c}{2}; \quad n = \frac{a+c-b}{2}.$$

Áp dụng hệ thức lượng trong tam giác vuông $IOB$ ta có: $IH^2 = OH \cdot HB = (OB - HB) \cdot HB$

$$\Leftrightarrow r^2 = \left(\frac{a}{2} - m\right)m \Leftrightarrow \left(\frac{b+c-a}{2}\right)^2 = \left[\frac{a}{2} - \left(\frac{a+b-c}{2}\right)\right] \cdot \left(\frac{a+b-c}{2}\right)$$

$$\Leftrightarrow (b+c-a)^2 = (c-b)(a+b-c)$$

$$\Leftrightarrow b^2 + c^2 + a^2 + 2bc - 2ab - 2ac = ac - ab + 2bc - (b^2 + c^2)$$

$$\Leftrightarrow 2a^2 - 2ab - 2ac = ac - ab - a^2 \Leftrightarrow a(3a - 3c - b) = 0$$

$$\Leftrightarrow (3a - 3c - b) = 0 \quad (\text{do } a > 0)$$

$$\Leftrightarrow 3a = 3c + b \Leftrightarrow 9a^2 = (3c + b)^2$$

$$\Leftrightarrow 9(b^2 + c^2) = 9c^2 + b^2 + 6bc \Leftrightarrow 8b^2 = 6bc$$

$$\Leftrightarrow \frac{b}{c} = \frac{3}{4} \text{ hay } \frac{AB}{AC} = \frac{3}{4}. \quad \square$$

---

### Thí dụ 5
Cho tam giác $ABC$ có hai trung tuyến $BM$ và $AN$ cắt nhau tại $G$. Chứng minh rằng các đường tròn nội tiếp tam giác $AGM$ và $BGN$ có bán kính bằng nhau thì tam giác $ABC$ cân tại đỉnh $C$.

**Lời giải.** Giả sử đường tròn nội tiếp các tam giác $AGM$ và $BGN$ tiếp xúc các cạnh của nó như hình 6 dưới đây. Gọi tâm các đường tròn là $O_1, O_2$ và $O_1K = O_2H = r$. Áp dụng tính chất tiếp tuyến có $\widehat{G_1} = \widehat{G_2}$; $\widehat{G_3} = \widehat{G_4}$, mà $\widehat{MGA} = \widehat{NGB}$, hay $\widehat{G_1} + \widehat{G_2} = \widehat{G_3} + \widehat{G_4} \Rightarrow \widehat{G_2} = \widehat{G_4}$. Từ đó suy ra $\triangle KGO_1 = \triangle HGO_2$ (g.c.g) $\Rightarrow GK = GH = x$.

Do $G$ là trọng tâm của $\triangle ABC$ nên diện tích hai tam giác $AGM$ và $BGN$ bằng nhau, các độ dài đoạn thẳng được đặt như ở hình 6:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 5">
  <figcaption>Hình 6</figcaption>
</figure>

$$S_{AGM} = S_{BGN} \Leftrightarrow r(a + b + x) = r(c + d + x)$$

$$\Leftrightarrow a + b = c + d \Leftrightarrow AM = BN \Leftrightarrow CB = CA$$

hay $\triangle ABC$ cân tại $C$. $\square$

---

### Thí dụ 6
Cho tam giác $ABC$ có hai trung tuyến $CM$ và $BN$ cắt nhau tại $G$. Chứng minh rằng $ABC$ cân tại đỉnh $A$ nếu $AM + MG = AN + GN$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hinh-7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 6">
  <figcaption>Hình 7</figcaption>
</figure>

Đặt $AB = 2a$, $AC = 2b$, khi đó $AM = BM = a$, $AN = CN = b$. Gọi $O_1$ và $O_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $AMG$ và $ANG$, và các đường tròn này tiếp xúc với các cạnh của nó như hình 7. Do $G$ là trọng tâm của tam giác $ABC$ nên suy ra diện tích các tam giác $AMG$ và $ANG$ bằng nhau nên theo $(*)$ ta có

$$r_1 \cdot (AM + GM + AG) = r_2 \cdot (AN + GN + AG)$$

mà theo giả thiết $AM + MG = AN + GN$ suy ra $r_1 = r_2$.

Mặt khác ta có:

$$MK = ML = x = \frac{AM + GM - AG}{2} = \frac{AN + GN - AG}{2} = PN = NQ = y.$$

Do đó $\triangle LO_1M = \triangle QO_2N$ (c.g.c)

$$\Rightarrow \widehat{O_1ML} = \widehat{O_2NQ} \Rightarrow 2\widehat{O_1ML} = 2\widehat{O_2NQ}, \text{ hay } \widehat{AMC} = \widehat{ANB}$$

$$\Rightarrow \triangle AMC \sim \triangle ANB \text{ (g.g)} \Rightarrow \frac{AM}{AN} = \frac{AC}{AB}$$

hay $\dfrac{a}{b} = \dfrac{2b}{2a} = \dfrac{b}{a} \Rightarrow a^2 = b^2 \Rightarrow a = b \Rightarrow 2a = 2b \Rightarrow AB = AC$ nên $\triangle ABC$ cân tại $A$. $\square$

*Nhận xét.* Từ giả thiết bài ra: chu vi và diện tích của hai tam giác $AMG$ và $ANG$ bằng nhau nên ta nghĩ ngay đến việc vẽ thêm đường tròn nội tiếp hai tam giác này. Do vậy cách giải bài toán này dễ dàng nhận ra. Bài toán có thể thay điều kiện $AM + MG = AN + GN$ bởi bán kính đường tròn nội tiếp các tam giác $AMG$ và $ANG$ bằng nhau.

---

Trên đây là một số thí dụ mà chúng tôi đã sử dụng công thức khá quen thuộc để áp dụng vào giải một số bài toán hình học. Qua bài viết này tôi muốn các bạn học sinh hãy *"đừng ngại khi giải bài hình học"*, bài toán khó *"thường"* xuất phát từ những bài toán cơ bản, những bài toán gốc, từ những tính chất quen thuộc, mong các bạn sẽ học chắc và tốt kiến thức hình học. Mời các bạn giải các bài tập sau:

### Bài tập

1. Cho tam giác $ABC$ có tâm đường tròn nội tiếp tiếp xúc với cạnh $BC$ ở $M$. Chứng minh rằng tam giác $ABC$ vuông nếu diện tích của nó bằng $BM \cdot CM$.
2. Tính diện tích của tam giác vuông biết một cạnh góc vuông bằng $12\text{ cm}$, tỷ số giữa bán kính đường tròn nội tiếp và ngoại tiếp tam giác đó bằng $2:5$.
3. Cho tam giác $ABC$ vuông tại $A$, $AB = 10\text{ cm}$. Tính độ dài các cạnh $AC, BC$ biết rằng số đo của chu vi tam giác $ABC$ bằng số đo diện tích của nó.
4. Cho tam giác $ABC$, đường cao $AH$. Gọi $(O, r)$, $(O_1, r_1)$, $(O_2, r_2)$ theo thứ tự là các đường tròn nội tiếp các tam giác $ABC, ABH, ACH$.
   a) Chứng minh rằng $r + r_1 + r_2 = AH$.
   b) Chứng minh rằng $r_1^2 + r_2^2 = r^2$.
   c) Tính độ dài $O_1O_2$ biết $AB = 3\text{ cm}$, $AC = 4\text{ cm}$.
5. Bán kính của đường tròn nội tiếp của một tam giác bằng $2\text{ cm}$, tiếp điểm trên một cạnh chia cạnh đó thành hai đoạn thẳng có độ dài là $4\text{ cm}$ và $6\text{ cm}$. Tính độ dài các cạnh còn lại của tam giác đó.
6. Gọi $r$ và $R$ theo thứ tự là các bán kính của các đường tròn nội tiếp và ngoại tiếp của một tam giác vuông có diện tích là $S$. Chứng minh rằng: $R + r \ge \sqrt{2S}$.
7. Cho tam giác $ABC$ có đường tròn nội tiếp tâm $O$ tiếp xúc với cạnh $BC$ ở $D$. Gọi $M$ là trung điểm của $BC$, $N$ là trung điểm của $AD$. Chứng minh rằng ba điểm $M, O, N$ thẳng hàng.
