---
layout: thtt_article
title: "Bài toán xác định tâm hình cầu ngoại tiếp khối đa diện & Đọc lại cho đúng"
slug: "04-bai-toan-xac-dinh-tam-hinh-cau-ngoai-tiep-khoi-da-dien"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Phan Cung Đức (GV trường chuyên KHTN, ĐHKHTN Hà Nội)"
issue: 405
month: "03"
year: 2011
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/405/04-bai-toan-xac-dinh-tam-hinh-cau-ngoai-tiep-khoi-da-dien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong cuốn *"Tuyển chọn theo chuyên đề chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học – Cao Đẳng môn Toán"*, tập 2, tác giả Phạm Thị Bạch Ngọc đã có bài giới thiệu bài toán hình cầu ngoại tiếp khối đa diện. Ở bài này, chúng tôi sẽ phân tích cách giải và đưa ra các thí dụ minh họa đối với từng trường hợp cụ thể của bài toán trên nhằm giúp các thí sinh giải quyết dễ dàng các bài tập về hình cầu ngoại tiếp.

### ❖ TRƯỜNG HỢP 1

Nếu các đỉnh của khối đa diện đều nhìn đoạn thẳng $AB$ dưới một góc $90^\circ$ (trừ các đỉnh trùng với $A$ hoặc $B$) thì nó nội tiếp trong mặt cầu $(S)$ có tâm $O$ là trung điểm đoạn thẳng $AB$ và bán kính $R = \dfrac{AB}{2}$.

**★ Thí dụ 1.** *Cho tứ diện $ABCD$ có bốn mặt là tam giác vuông và cạnh lớn nhất có độ dài bằng $2a$. Tính thể tích hình cầu ngoại tiếp của tứ diện đó.*

**Lời giải.** 1) Nếu mỗi đỉnh của tứ diện là đỉnh của một góc vuông, chẳng hạn như ở hình 1. Khi đó hai mặt cầu đường kính $BC$ và $AD$ đều ngoại tiếp tứ diện. Khả năng này không xảy ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ diện ABCD với mỗi đỉnh có một góc vuông">
  <figcaption>Hình 1</figcaption>
</figure>

2) Nếu có một đỉnh là đỉnh chung của ba góc vuông thì theo tính chất của tứ diện vuông, mặt đối diện với đỉnh đó phải là tam giác nhọn. Điều này trái với giả thiết.

3) Như vậy phải tồn tại một đỉnh là đỉnh chung của hai góc vuông. Không mất tính tổng quát giả sử $\widehat{BAC} = \widehat{CAD} = 90^\circ$, khi đó các góc vuông còn lại được sắp xếp như ở hình 2. Nếu $\widehat{ABD} = 90^\circ$ thì do $CA \perp (ABD)$ nên $BD \perp (ABC)$, suy ra $\widehat{DBC} = 90^\circ$. Hai góc vuông còn lại phải có đỉnh là $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tứ diện ABCD có hai góc vuông tại A và hai góc vuông tại B">
  <figcaption>Hình 2</figcaption>
</figure>

Từ đó ở trường hợp trên, dễ thấy $CD$ là cạnh lớn nhất. Các đỉnh $A, B$ đều nhìn đoạn $CD$ dưới một góc $90^\circ$, nên mặt cầu ngoại tiếp tứ diện là mặt cầu đường kính $CD$ với bán kính $R = \dfrac{CD}{2} = a$.

Suy ra $V_{\text{cầu}} = \dfrac{4}{3}\pi a^3$. $\square$

**★ Thí dụ 2.** *Cho hai đường thẳng $a, b$ chéo nhau có đường vuông góc chung là $AB$ ($A \in a, B \in b$). Gọi $(P)$ là mặt phẳng qua $A$ và vuông góc với $a$. Mặt phẳng $(Q)$ chuyển động song song với $(P)$ và cắt $a, b$ thứ tự tại $C, D$. Đường thẳng qua $D$, song song với $a$ cắt $(P)$ ở $E$. Chứng minh rằng khối đa diện $ABCDE$ có mặt cầu ngoại tiếp và mặt cầu này luôn chứa một đường tròn cố định.*

**Lời giải.** Vì $AB$ qua $A$ và vuông góc với $a$ nên $AB \subset (P)$. Ta thấy $ACDE$ là hình chữ nhật. Các đỉnh $B, C, E$ đều nhìn $AD$ dưới một góc $90^\circ$, nên khối đa diện $ABCDE$ nội tiếp được trong mặt cầu tâm $O$, đường kính $AD$, kí hiệu là $(S)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Khối đa diện ABCDE">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $M$ là trung điểm đoạn $AB$ thì điểm $M$ cố định, $d \equiv MO$ là đường trung bình của tam giác $ABD$ nên $d$ cố định, điểm $O \in d$ cố định khi $(Q)$ chuyển động song song với $(P)$. Suy ra $(S)$ đi qua hai điểm $A, B$ cố định và có tâm $O$ thuộc đường thẳng $d$ cố định. Gọi $(R)$ là mặt phẳng chứa $AB$ và vuông góc với $d$ thì $(R)$ cố định. Mặt phẳng $(R)$ cắt $(S)$ theo đường tròn $(\mathscr{C})$ cố định là đường tròn đường kính $AB$. $\square$

### ❖ TRƯỜNG HỢP 2

Khi xác định tâm hình cầu ngoại tiếp của các khối đa diện có đáy (như khối chóp, chóp cụt, lăng trụ, ...) mà không thỏa mãn trường hợp 1 thì phải dựng trục đường tròn ngoại tiếp đáy và mặt phẳng trung trực của cạnh bên. Tuy nhiên chúng ta không nên vội dựng mặt phẳng trung trực mà tùy theo từng dạng bài tập để đưa cách xác định tâm hình cầu ngoại tiếp ngắn gọn nhất. Dưới đây chúng ta phân tích một số dạng bài tập thường gặp trong các kì thi vào Đại học.

**DẠNG 1.** Như đã biết, hình chóp đều, hình chóp có các cạnh bên bằng nhau, hình chóp có các cạnh bên nghiêng đều trên đáy luôn có đường cao là trục đường tròn ngoại tiếp đáy. Do đó chúng có mặt cầu ngoại tiếp. Vì trục đường tròn ngoại tiếp đáy đồng phẳng với bất kì cạnh bên nào nên chúng ta chỉ việc chọn cạnh bên thuận lợi nhất ở hình vẽ để trong mặt phẳng tạo bởi cạnh bên đó và đường cao, tâm hình cầu ngoại tiếp là giao của đường trung trực của cạnh bên đó với đường cao của hình chóp.

**★ Thí dụ 3.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang với đáy lớn $AB = 2a$ và $BC = CD = DA = a$. Các cạnh bên của chóp nghiêng đều trên đáy góc $\alpha$. Tính thể tích hình cầu ngoại tiếp của hình chóp.*

**Lời giải.** Gọi $H$ là trung điểm cạnh $AB$ (h. 4) thì $HA = HB = HC = HD = a$, nên đường tròn $(H; a)$ ngoại tiếp đáy. Ta thấy $SH$ là trục đường tròn ngoại tiếp đáy. Do đó trong mặt phẳng $(SAH)$ đường trung trực của cạnh $SA$ cắt $SH$ tại $O$ thì $O$ là tâm hình cầu ngoại tiếp của hình chóp. Trong trường hợp này $O$ cũng chính là tâm đường tròn ngoại tiếp tam giác $SAB$. Gọi $R$ là bán kính hình cầu thì $R = OS$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/04-hinh-4.svg' | relative_url }}" alt="Hình 4 — Hình chóp S.ABCD đáy hình thang">
  <figcaption>Hình 4</figcaption>
</figure>

Ta thấy $SA = SB = \dfrac{a}{\cos \alpha}$. Từ đó dùng định lí sin đối với tam giác $SAB$, ta có

$$2R = \frac{a}{\sin\alpha \cos\alpha} \Leftrightarrow R = \frac{a}{\sin 2\alpha}.$$

Vậy $V_{\text{cầu}} = \dfrac{4}{3}\pi R^3 = \dfrac{4\pi}{3} \cdot \dfrac{a^3}{\sin^3 2\alpha}$. $\square$

**DẠNG 2.** Xét hình chóp có một cạnh bên vuông góc với đáy và đáy có trục đường tròn ngoại tiếp là $\Delta$. Khi đó $\Delta$ song song với cạnh bên đó và chúng tạo thành mặt phẳng $(P)$. Để xác định hình cầu ngoại tiếp của hình chóp thì trong $(P)$, tâm $O$ của hình cầu là giao của đường trung trực của cạnh bên đó và $\Delta$. Dễ dàng tính được bán kính $R$ của hình cầu theo định lí Pythagore.

**★ Thí dụ 4.** *Cho hình chóp $S.ABC$ có $AB = AC = a$, $\widehat{BAC} = 120^\circ$. Các mặt phẳng $(SAB)$ và $(SAC)$ cùng vuông góc với đáy và mặt phẳng $(SBC)$ tạo với đáy góc $\alpha$. Tính thể tích hình cầu ngoại tiếp của hình chóp.*

**Lời giải.** Gọi $E$ là điểm đối xứng với $A$ qua $BC$ (h. 5). Vì $AB = AC = a$ và $\widehat{BAC} = 120^\circ$ nên đường tròn $(E; a)$ ngoại tiếp đáy $ABC$. Từ giả thiết có $SA \perp (ABC)$. Suy ra đường thẳng $\Delta$ qua $E$, song song với $SA$ là trục đường tròn ngoại tiếp tam giác $ABC$. Trong mp $(P)$ chứa $SA$ và $\Delta$, tâm $O$ hình cầu ngoại tiếp của hình chóp là giao đường trung trực của $SA$ với $\Delta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/04-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hình chóp S.ABC có SA vuông góc với đáy">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $D$ là trung điểm cạnh $BC$ thì $BC \perp (SAD) \Rightarrow \alpha = \widehat{SDA} \Rightarrow SA = \dfrac{a}{2}\tan\alpha \Rightarrow OE = \dfrac{a}{4}\tan\alpha$. Do đó

$$R^2 = OB^2 = OE^2 + EB^2 = \frac{a^2}{16}\tan^2\alpha + a^2 = \frac{a^2}{16}(\tan^2\alpha + 16).$$

Vậy

$$V_{\text{cầu}} = \frac{4}{3}\pi \left(\frac{a}{4}\right)^3 \left(\sqrt{\tan^2\alpha + 16}\right)^3 = \frac{\pi a^3}{48}\left(\tan^2\alpha + 16\right)^{\frac{3}{2}}. \quad \square$$

**DẠNG 3.** Xét hình chóp với đáy có trục đường tròn ngoại tiếp là đường thẳng $\Delta$, nhưng $\Delta$ không đồng phẳng với bất kì cạnh bên nào. Cũng đừng vội dựng mặt phẳng trung trực của một cạnh bên mà hãy bình tĩnh quan sát các mặt bên. Nếu xác định được trục đường tròn ngoại tiếp của một mặt bên thì giao điểm của nó với $\Delta$ chính là tâm hình cầu ngoại tiếp hình chóp phải tìm.

**★ Thí dụ 5.** *Cho tứ diện đều $ABCD$ có cạnh bằng $a$. Gọi $A_1, D_1$ là tâm các mặt $(BCD), (ABC)$. Tính thể tích hình cầu ngoại tiếp tứ diện $D_1A_1CD$.*

**Lời giải.** Gọi $I$ là điểm đối xứng của $A_1$ qua $CD$, $E$ là trung điểm cạnh $CD$ (h. 6). Xét hình chóp $D_1.A_1CD$ có đáy là tam giác $A_1CD$ với $A_1C = A_1D = \dfrac{a\sqrt{3}}{3}$ và $\widehat{CA_1D} = 120^\circ$. Suy ra đường tròn $\left(I; \dfrac{a\sqrt{3}}{3}\right)$ ngoại tiếp tam giác $A_1CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/04-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tứ diện đều ABCD và tứ diện D1A1CD">
  <figcaption>Hình 6</figcaption>
</figure>

Đường thẳng $\Delta$ qua $I$ song song với $AA_1$ là trục đường tròn ngoại tiếp tam giác $A_1CD$ và thuộc mp $(ABE)$. Xét mặt bên $(D_1CD)$ có $\widehat{CD_1D} = 90^\circ$ và do $AB \perp CD_1$ và $AB \perp DD_1$ nên $AB \perp (D_1CD)$. Vậy đường thẳng $\Delta_1$ qua $E$ song song với $AB$ là trục đường tròn ngoại tiếp tam giác $D_1CD$. Do đó $\Delta_1 \cap \Delta = O$ là tâm hình cầu ngoại tiếp tứ diện $D_1A_1CD$. Ta thấy

$$IO = EI \tan\widehat{OEI} = \frac{a\sqrt{3}}{6} \cdot \frac{AA_1}{BA_1} = \frac{a\sqrt{6}}{6}.$$

Suy ra $R^2 = OC^2 = IO^2 + IC^2 = \dfrac{a^2}{6} + \dfrac{a^2}{3} = \dfrac{a^2}{2} \Rightarrow R = \dfrac{a\sqrt{2}}{2}$. Vậy $V_{\text{cầu}} = \dfrac{4}{3}\pi R^3 = \dfrac{\sqrt{2}}{3}\pi a^3$. $\square$

### ❖ TRƯỜNG HỢP 3

Để xác định tâm hình cầu ngoại tiếp tứ diện $ABCD$ ta có thể sử dụng thêm phương pháp *hai mặt phẳng trung trực*: Gọi $(P_1), (P_2)$ là hai mặt phẳng trung trực của một cặp cạnh đối diện, chẳng hạn $AB$ và $CD$. Xác định giao tuyến $\Delta$ của $(P_1)$ và $(P_2)$. Trên đường thẳng $\Delta$ ta tìm điểm $O$ để $OB = OC$ thì $O$ là tâm hình cầu ngoại tiếp của tứ diện.

**★ Thí dụ 6.** *Cho tứ diện $ABCD$ có $AB = 2a$, $CD = 2b$, khoảng cách giữa $AB$ và $CD$ bằng $h$, trọng tâm $G$ của tứ diện thuộc đường vuông góc chung của $AB$ và $CD$, $(O; R)$ là hình cầu ngoại tiếp tứ diện. Chứng minh rằng $R \ge \dfrac{1}{2}\sqrt{h^2 + (a + b)^2}$.*

**Lời giải.** (h. 7). Gọi $MN$ là đường vuông góc chung của $AB$ và $CD$ ($M \in AB, N \in CD$). Vì $G \in MN$ nên $A, B_1, N$ thẳng hàng với $B_1$ trọng tâm tam giác $ACD$, nên $N$ là trung điểm $CD$. Tương tự $M$ là trung điểm $AB$, do đó $MN$ là giao tuyến của hai mặt phẳng trung trực của $AB$ và $CD$. Suy ra $O \in MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/04-hinh-7.svg' | relative_url }}" alt="Hình 7 — Tứ diện ABCD với đoạn vuông góc chung MN">
  <figcaption>Hình 7</figcaption>
</figure>

Xác định $O$ từ điều kiện $OA = OC$. Định hướng $MN$ theo chiều $\overrightarrow{MN}$ và đặt $\overline{MO} = x$ thì $\overline{ON} = \overline{MN} - \overline{MO} = h - x$. Suy ra

$$R^2 = OA^2 = OC^2 = x^2 + a^2 = (h - x)^2 + b^2 \Leftrightarrow x = \frac{h^2 + b^2 - a^2}{2h}.$$

Do đó

$$R^2 = a^2 + \frac{1}{4h^2}(h^2 + b^2 - a^2)^2 \Leftrightarrow 4R^2h^2 = h^4 + 2(a^2 + b^2)h^2 + (a^2 - b^2)^2$$

$$\ge h^4 + (a + b)^2 h^2 + (a^2 - b^2)^2 \ge h^4 + (a + b)^2 h^2.$$

Đẳng thức xảy ra khi và chỉ khi $a = b$. Do đó $4R^2 \ge h^2 + (a + b)^2$ (đpcm). $\square$

### BÀI TẬP

1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông với đáy lớn $AB = 2a$, đường cao $AD = CD = a$. $SA$ vuông góc với đáy và $(SBC)$ tạo với đáy góc $\alpha$. $E$ là trung điểm cạnh $AB$. Tính thể tích hình cầu ngoại tiếp các hình chóp $S.ADCE$, $S.ABC$ và $S.BCE$.
2. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$. $SH$ vuông góc với đáy, trong đó $H$ là trung điểm cạnh $AB$. Tính thể tích hình cầu ngoại tiếp của hình chóp trong hai trường hợp:
   a) Hình chóp có ba mặt bên là tam giác vuông.
   b) Hình chóp có cạnh $SC$ tạo với đáy và mặt $(SAB)$ những góc bằng nhau.

### Đọc lại cho đúng

- Ở số 403, trang 6, đề bài tính tích phân ở thí dụ 5 không có nghĩa. Xin chỉnh lại:

  Tính tích phân $I = \displaystyle\int_{\sqrt{2} - \frac{3}{2}}^{\frac{1}{2}} \frac{\mathrm{d}x}{(2x + 3)(\sqrt{4x^2 + 12x + 5})}$ *(HD. Đặt $t = \sqrt{4x^2 + 12x + 5}$. Đáp số. $I = \dfrac{\pi}{48}$)*.

- Ở số 404, trang 6, lời giải thí dụ 2 không chính xác. Xin giải lại thí dụ 2 như sau:

  Ta có $A = \dfrac{x\sqrt{x} + (1 - x)\sqrt{1 - x}}{\sqrt{x(1 - x)}} \ge 2\left(x\sqrt{x} + (1 - x)\sqrt{1 - x}\right), \; \forall x \in (0; 1)$.

  Xét hàm số $f(x) = x\sqrt{x} + (1 - x)\sqrt{1 - x}$, với $x \in (0; 1)$ có $f'(x) = \dfrac{3}{2}(\sqrt{x} - \sqrt{1 - x})$. $f'(x) = 0 \Leftrightarrow x = \dfrac{1}{2}$. Lập bảng biến thiên hàm số $f(x)$ trên $(0; 1)$ ta thấy $\min f(x) = \dfrac{\sqrt{2}}{2}$.

  Từ đó $\min A = \sqrt{2}$ đạt được khi $x = y = \dfrac{1}{2}$.

  Thành thật xin lỗi bạn đọc. — *THTT*
