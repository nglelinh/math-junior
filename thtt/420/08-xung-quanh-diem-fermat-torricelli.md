---
layout: thtt_article
title: "Xung quanh điểm Fermat-Torricelli"
slug: "08-xung-quanh-diem-fermat-torricelli"
section: "Bạn đọc tìm tòi"
author: "Phạm Huy Hoàng (Lớp 11A1 Toán, THPT Chuyên KHTN, ĐHQG Hà Nội)"
issue: 420
month: "06"
year: 2012
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/420/08-xung-quanh-diem-fermat-torricelli/
---

## I. Mở đầu

Pierre de Fermat đã từng đưa ra bài toán sau:

**Bài toán 1** *(Bài toán Fermat).* *Tìm điểm trong một tam giác có góc lớn nhất không vượt quá $120^\circ$ sao cho tổng khoảng cách từ điểm đó đến ba đỉnh của tam giác là ngắn nhất.*

Nhà toán học, vật lí học Evangelista Torricelli đã chứng minh được bài toán này và phát biểu thành một định lí, thường gọi là định lí Torricelli dưới đây.

**Định lí 1** *(Định lí Torricelli).* *Nếu trong tam giác $ABC$ cho trước có góc lớn nhất không vượt quá $120^\circ$ dựng được điểm $F_+$ thỏa mãn tính chất $\widehat{AF_+B} = \widehat{BF_+C} = \widehat{CF_+A} = 120^\circ$ thì $F_+$ chính là điểm thỏa mãn bài toán Fermat đặt ra. Ta gọi điểm này là điểm Fermat - Torricelli, hay gọi gọn là điểm Fermat thứ nhất.*

Định lí này khá quen thuộc với bạn đọc, xin không chứng minh tại đây. Cách dựng điểm Torricelli hay điểm Fermat thứ nhất có liên quan với bài toán Napoleon sau đây.

**Bài toán 2** *(Bài toán Napoleon thứ nhất).* *Cho tam giác $ABC$. Về phía ngoài tam giác dựng ba tam giác đều $BCA', CAB', ABC'$. Khi đó tâm ba tam giác đều $BCA', CAB', ABC'$ tạo thành một tam giác đều và ba đường thẳng $AA', BB', CC'$ đồng quy tại điểm Fermat thứ nhất.*

Cùng với bài toán này dẫn đến bài toán Napoleon thứ hai.

**Bài toán 3** *(Bài toán Napoleon thứ hai).* *Cho tam giác $ABC$. Về phía trong tam giác dựng ba tam giác đều $BCA'', CAB'', ABC''$. Khi đó ba tam giác đều $BCA'', CAB'', ABC''$ tạo thành một tam giác đều và ba đường thẳng $AA'', BB'', CC''$ đồng quy tại điểm Fermat thứ hai, kí hiệu là $F_-$.*

Cả hai bài toán Napoleon đều khá quen thuộc với các bạn học sinh, xin không chứng minh tại đây. Để thuận tiện cho phần sau, ta kí hiệu tâm của ba tam giác đều $BCA', CAB', ABC'$ lần lượt là $T_a, T_b, T_c$ và tâm ba tam giác đều $BCA'', CAB'', ABC''$ lần lượt là $S_a, S_b, S_c$.

---

## II. Một số tính chất

**Tính chất 1.** *$F_+$ nằm trên đường tròn ngoại tiếp các tam giác $BCA', CAB', ABC'$.*

**Chứng minh.** Thật vậy, giả sử đường tròn $(ABC')$ cắt đường tròn $(CAB')$ tại $F'$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm Fermat thứ nhất F+">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó $\widehat{CF'A} = 180^\circ - \widehat{AB'C} = 120^\circ$. Tương tự $\widehat{AF'B} = 120^\circ$. Khi đó ta có $\widehat{BF'C} = 120^\circ$ suy ra $F' \in (BCA')$ và $F' \equiv F_+. \quad \blacksquare$

Chứng minh tương tự ta thu được

**Tính chất 2.** *Điểm Fermat thứ hai là tâm đẳng phương của ba đường tròn $(ABC''), (BCA''), (CAB'')$.*

**Tính chất 3.** *Điểm Fermat thứ nhất nằm trên đường tròn ngoại tiếp tam giác $S_a S_b S_c$.*

**Chứng minh.** *(h. 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Đường tròn ngoại tiếp tam giác SaSbSc đi qua F+">
  <figcaption>Hình 2</figcaption>
</figure>

Sử dụng tính chất của góc nội tiếp cho các tứ giác $AF_+ S_b C$ và $F_+ B C S_a$ ta có

$$\widehat{S_a F_+ S_b} = \widehat{S_a F_+ C} + \widehat{C F_+ S_b} = \widehat{S_a BC} + \widehat{S_b AC} = 30^\circ + 30^\circ = 60^\circ.$$

Do đó $\widehat{S_a F_+ S_b} = 60^\circ = \widehat{S_a S_c S_b}$ nên $F_+$ nằm trên đường tròn $(S_a S_b S_c). \quad \blacksquare$

Chứng minh tương tự ta có

**Tính chất 4.** *Điểm Fermat thứ hai $F_-$ nằm trên đường tròn $(T_a T_b T_c)$ (h. 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Điểm Fermat thứ hai F- nằm trên (TaTbTc)">
  <figcaption>Hình 3</figcaption>
</figure>

**Tính chất 5.** *Tâm của hai tam giác đều $T_a T_b T_c$ và $S_a S_b S_c$ trùng với trọng tâm $G$ của tam giác $ABC$.*

**Chứng minh.** Gọi $M$ là trung điểm $BC$ (h. 4). Ta có $F_+$ nằm trên $AA'$, theo tính chất 1 thì $AF_+$ là trục đẳng phương của hai đường tròn $(ABC')$ và $(ACB')$, nên $T_b T_c \perp AA'$. Theo tính chất của trọng tâm tam giác ta có (chú ý $T_a$ là trọng tâm của tam giác $BCA'$)

$$\frac{MG}{MA} = \frac{1}{3} = \frac{MT_a}{MA'}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/08-hinh-4.svg' | relative_url }}" alt="Hình 4 — Trọng tâm G là tâm tam giác đều TaTbTc">
  <figcaption>Hình 4</figcaption>
</figure>

Theo định lí Thales đảo ta có $T_a G \parallel AA'$, hay $T_a G \perp T_b T_c$. Tương tự $T_b G \perp T_c T_a$, $T_c G \perp T_a T_b$, hay $G$ là tâm tam giác đều $T_a T_b T_c$. Tương tự, ta thu được $G$ cũng là tâm tam giác đều $S_a S_b S_c. \quad \blacksquare$

Từ các tính chất trên đây ta đi đến một định lí nổi tiếng trong hình học Euclid, do nhà hình học June A. Lester nêu ra vào năm 1996.

---

**Định lí 2** *(Định lí Lester).* *Trong tam giác $ABC$, hai điểm Fermat $F_+$ và $F_-$, tâm đường tròn ngoại tiếp $O$, tâm đường tròn Euler $N$ cùng nằm trên một đường tròn.*

**Chứng minh.** *(Theo Nikolai Ivanov Beluhov).* Để chứng minh định lí ta cần một số kết quả sau:

**Bổ đề 2.1.** *Tâm $N$ đường tròn Euler của tam giác $ABC$ chia đoạn $OG$ theo tỉ lệ $\overline{NO} : \overline{NG} = 2 : 1$.* Bổ đề này khá quen thuộc, bạn đọc tự chứng minh.

**Bổ đề 2.2.** *Cho tam giác $ABC$. Gọi $T$ là giao điểm của tiếp tuyến tại $A$ của đường tròn $(ABC)$ với $BC$. Khi đó ta có $\dfrac{TC}{TB} = \left(\dfrac{AC}{AB}\right)^2$.*

*Chứng minh.* Ta thấy $\triangle TAC \backsim \triangle TBA$, vì vậy

$$\frac{TC}{TB} = \frac{TC}{TA}\cdot\frac{TA}{TB} = \frac{AC}{AB}\cdot\frac{AC}{AB} = \left(\frac{AC}{AB}\right)^2 \quad (\text{đpcm}). \quad \blacksquare$$

**Bổ đề 2.3.** *Cho tam giác $ABC$. $P$ là điểm đối xứng của $B$ qua $AC$, $Q$ là điểm đối xứng của $C$ qua $AB$. Kẻ tiếp tuyến tại $A$ của đường tròn $(APQ)$ cắt $PQ$ tại $T$. Khi đó điểm đối xứng với $T$ qua $A$ nằm trên $BC$.*

*Chứng minh.* *(h. 5).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/08-hinh-5.svg' | relative_url }}" alt="Hình 5 — Chứng minh Bổ đề 2.3">
  <figcaption>Hình 5</figcaption>
</figure>

Lấy $B', C'$ lần lượt đối xứng với $B, C$ qua $A$. Ta có tam giác $AB'P$ cân tại $A$ và

$$\widehat{B'AP} = 180^\circ - \widehat{B'AC'} - \widehat{PAC} = 180^\circ - 2\widehat{BAC}.$$

Do đó $\widehat{AB'P} = \widehat{APB'} = \widehat{BAC}$, nên $B'P \parallel AC$. Tương tự $C'Q \parallel AB$, suy ra $B'P$ và $C'Q$ luôn cắt nhau. Gọi giao điểm của chúng là $A'$, dễ dàng chứng minh được $\triangle A'B'C' = \triangle ABC$. Ngoài ra $\triangle AB'P \backsim \triangle AC'Q$. Dễ thấy $B' \in [A'P]$, $C' \in [A'Q]$ và $T$ nằm ngoài đoạn $PQ$.

Bổ đề 2.3 được chứng minh nếu ta chỉ ra $T, B', C'$ thẳng hàng. Sử dụng định lí Menelaus cho tam giác $A'PQ$ ta thấy

$$T, B', C' \text{ thẳng hàng} \Leftrightarrow \frac{\overline{B'P}}{\overline{B'A'}}\cdot\frac{\overline{C'A'}}{\overline{C'Q}}\cdot\frac{\overline{TQ}}{\overline{TP}} = 1$$

$$\Leftrightarrow \frac{B'P}{B'A'}\cdot\frac{C'A'}{C'Q}\cdot\frac{TQ}{TP} = 1 \quad (B' \in [A'P], C' \in [A'Q], T \notin [PQ])$$

$$\Leftrightarrow \frac{B'P}{C'Q}\cdot\frac{C'A'}{B'A'}\cdot\frac{TQ}{TP} = 1$$

$$\Leftrightarrow \frac{AP}{AQ}\cdot\frac{AB}{AC}\cdot\frac{AQ^2}{AP^2} = 1 \quad (\text{theo bổ đề 2.2 và do } \triangle ABC = \triangle A'B'C')$$

$$\Leftrightarrow \frac{AB}{AC}\cdot\frac{AB}{AC}\cdot\frac{AC^2}{AB^2} = 1 \quad (\text{hệ thức đúng}) \quad (\text{đpcm}). \quad \blacksquare$$

**Trở lại Định lí 2** *(h. 6).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/08-hinh-6.svg' | relative_url }}" alt="Hình 6 — Chứng minh Định lí Lester">
  <figcaption>Hình 6</figcaption>
</figure>

Theo tính chất 1, $F_+$ nằm trên đường tròn tâm $T_a$ bán kính $T_a B$; theo tính chất 3, $F_+$ nằm trên $(S_a S_b S_c)$ nên $F_+ S_a$ là trục đẳng phương của hai đường tròn $(S_a S_b S_c)$ và $(T_a; T_a B)$. Vì $G$ là tâm đường tròn $(S_a S_b S_c)$ (tính chất 5) nên $F_+$ và $S_a$ đối xứng nhau qua $G T_a$. Tương tự ta có $F_-$ và $T_a$ đối xứng nhau qua $G S_a$.

Xét tam giác $G S_a T_a$ có $F_+$ và $F_-$ lần lượt đối xứng với $S_a, T_a$ qua $G T_a, G S_a$. Gọi $Q$ là giao điểm của tiếp tuyến tại $G$ của đường tròn $(G F_+ F_-)$ với $F_+ F_-$ và $O'$ đối xứng với $Q$ qua $G$. Từ bổ đề 2.3 ta thấy $O' \in T_a S_a$.

Tương tự ta có $O' \in T_b S_b$, $O' \in T_c S_c$. Dễ thấy $T_a S_a, T_b S_b, T_c S_c$ là các đường trung trực của $BC, CA, AB$ nên $O'$ chính là tâm đường tròn ngoại tiếp tam giác $ABC$, suy ra $O \equiv O'$ và $O$ đối xứng với $Q$ qua $G$.

Từ bổ đề 2.1, ta có $\overline{NO} : \overline{NG} = 2 : 1$, mà $G$ là trung điểm $OQ$, nên $N$ là trung điểm đoạn $QG$. Do đó

$$\overline{QF_+} \cdot \overline{QF_-} = \overline{QG}^2 = 2\overline{QN}\cdot\frac{1}{2}\overline{QO} = \overline{QN}\cdot\overline{QO}.$$

Suy ra $F_+, F_-, O, N$ cùng nằm trên một đường tròn. Định lí 2 được chứng minh hoàn toàn. $\blacksquare$
