---
layout: thtt_article
title: "Xung quanh một bài toán quen thuộc"
slug: "04-xung-quanh-mot-bai-toan-quen-thuoc"
section: "Bạn đọc tìm tòi"
author: "Hoàng Ngọc Cảnh"
issue: 209
month: 11
year: 1994
magazine_pages: "9"
lang: vi
permalink: /thtt/209/04-xung-quanh-mot-bai-toan-quen-thuoc/
---

Ở SGK lớp 9 có bài toán: *Cho $\triangle ABC$ đều nội tiếp trong đường tròn tâm $O$. $M$ là điểm bất kì trên cung nhỏ $BC$, ta có:*

$$MA = MB + MC. \qquad (1)$$

Mọi người giải bài toán này một cách dễ dàng. Song sau khi giải bài toán này các bạn đã có suy nghĩ để phát triển bài toán. Sau đây tôi nêu ra một số suy nghĩ để khai thác bài toán. Gọi $a$ là cạnh của $\triangle ABC$, $D$ là giao của $AM$ và $BC$ (H.a).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-04-ha.svg' | relative_url }}" alt="Hình a: Tam giác đều ABC nội tiếp (O), M trên cung nhỏ BC, D là giao điểm AM và BC, B' trên MA với MB' = MB">
  <figcaption>Hình a</figcaption>
</figure>

Áp dụng hệ thức $(1)$ và chứng minh $\triangle MBD \sim \triangle MAC$, ta có kết quả:

$$\frac{1}{MD} = \frac{1}{MB} + \frac{1}{MC}. \qquad (2)$$

Hệ thức $(2)$ có ở một số sách toán.

Đi xa hơn tí nữa, chúng ta hãy nhớ đến bài toán:

*«Cho $\triangle ABC$ có các góc nhỏ hơn $120^\circ$. Dựng ra phía ngoài trên các cạnh của $\triangle ABC$ các tam giác đều $BCA_1$, $ACB_1$, $ABC_1$. Thế thì ta có $AA_1, BB_1, CC_1$ đồng quy tại một điểm $I$ nằm trong $\triangle ABC$; các tứ giác $AIBC_1$, $AICB_1$, $BICA_1$ nội tiếp được trong một đường tròn»* (xem H.b).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-04-hb.svg' | relative_url }}" alt="Hình b: Tam giác ABC với ba tam giác đều dựng ra ngoài BCA1, ACB1, ABC1 và điểm đồng quy I">
  <figcaption>Hình b</figcaption>
</figure>

Áp dụng hệ thức $(1)$ và kết quả của bài toán trên ta dễ dàng chứng minh các hệ thức:

$$IA + IB + IC = \frac{1}{2}(IA_1 + IB_1 + IC_1), \qquad (3)$$

$$\frac{1}{IA} + \frac{1}{IB} + \frac{1}{IC} = \frac{1}{2}\left(\frac{1}{IA_2} + \frac{1}{IB_2} + \frac{1}{IC_2}\right) \qquad (4)$$

($A_2, B_2, C_2$ là giao điểm của $AA_1, BB_1, CC_1$ với $BC, AC, AB$). *(Lưu ý: bản in tạp chí viết vế phải (4) là $\frac{1}{2}(IA_2 + IB_2 + IC_2)$ do lỗi in nghịch đảo.)*

Hơn nữa nghiên cứu bài toán trên ta còn có kết quả $IA + IB + IC$ đạt giá trị nhỏ nhất trong các tổng $I'A + I'B + I'C$, $I'$ nằm trong $\triangle ABC$. Vậy ta có kết quả với điểm $I'$ bất kì trong $\triangle ABC$ thì:

$$I'A + I'B + I'C \ge \frac{1}{3}(AA_1 + BB_1 + CC_1).$$

Vẫn sử dụng hệ thức $(1)$, ở (H.a) nếu ta đặt $B'$ trên $MA$ sao cho $MB' = MB$; áp dụng hệ thức trong tam giác $ABB'$ ta có $a^2 = B'B^2 + B'A^2 + BB' \cdot B'A$, hay:

$$2a^2 = 2(MB^2 + MC^2 + MB \cdot MC). \qquad (*)$$

Mặt khác bình phương $2$ vế của $(1)$ ta có:

$$MB^2 + MC^2 + 2MB \cdot MC = MA^2. \qquad (**)$$

Cộng hai vế của $(*)$ và $(**)$ ta có hệ thức:

$$MA^2 + MB^2 + MC^2 = 2a^2. \qquad (5)$$

Lại bình phương $2$ vế của $(*)$, mũ bậc bốn hai vế của $(1)$, áp dụng như cách trên ta lại có hệ thức:

$$MA^4 + MB^4 + MC^4 = 2a^4. \qquad (6)$$

(Các hệ thức $(5)$, $(6)$ áp dụng cho điểm $M$ bất kì trên $(O)$, hai hệ thức này cũng có trong một số sách chọn lọc, song cách chứng minh còn dài).

Quay lại bài toán ở (H.b) ta có các hệ thức sau:

$$IA^2 + IB^2 + IC^2 + \frac{1}{2}(IA_1^2 + IB_1^2 + IC_1^2) = a^2 + b^2 + c^2, \qquad (7)$$

$$IA^4 + IB^4 + IC^4 + \frac{1}{2}(IA_1^4 + IB_1^4 + IC_1^4) = a^4 + b^4 + c^4 \qquad (8)$$

(trong đó $a, b, c$ là cạnh của tam giác $ABC$).

### Một số bài toán đề nghị

Các bạn có thể tiếp tục khai thác và phát triển bài toán để có nhiều hệ thức và bài toán khác. Sau đây tôi nêu ra một số bài toán:

- **Bài 1.** Vẫn bài toán trên (H.a):
  a) Chứng minh hệ thức

$$MA^2 \cdot MB^2 + MB^2 \cdot MC^2 + MC^2 \cdot MA^2 = 2a^4.$$

  b) Tìm giá trị lớn nhất của tích $MA \cdot MB \cdot MC$, của tổng $MA + MB + MC$.

- **Bài 2.** Cho $\triangle ABC$ đều nội tiếp một đường tròn tâm $O$. Một đường tròn tâm $I$ thay đổi có bán kính không đổi $r$ luôn luôn tiếp xúc với đường tròn $(O)$. Gọi $x, y, z$ lần lượt là độ dài các tiếp tuyến kẻ từ $A, B, C$ đến đường tròn $(I; r)$. Tìm giá trị lớn nhất tích $xyz$, tổng $x + y + z$.

- **Bài 3.** Cho $\triangle ABC$ có $AB + AC = k$ không đổi. Dựng $\triangle BCD$ đều ($D$ khác phía với $A$ đối với cạnh $BC$). Tìm giá trị lớn nhất của $AD$.

*Hoàng Ngọc Cảnh*
