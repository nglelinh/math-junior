---
layout: thtt_article
title: "Một tính chất đẹp của đa giác đều"
slug: "08-mot-tinh-chat-dep-cua-da-giac-deu"
section: "Chuyên đề hình học"
author: "Vũ Quốc Lương"
issue: 214
month: "4"
year: 1995
magazine_pages: "16, Bìa 3"
pages: "16, Bìa 3"
lang: vi
permalink: /thtt/214/08-mot-tinh-chat-dep-cua-da-giac-deu/
---

Các bạn trẻ thân mến! Chắc các bạn đã từng gặp bài toán khó sau:

**Bài toán mở đầu:** Cho tam giác đều $ABC$ cạnh $a$ nội tiếp đường tròn tâm $O$ bán kính $R$. $M$ là một điểm tùy ý thuộc đường tròn. Chứng minh rằng:
$$MA^2 + MB^2 + MC^2 = 2a^2. \tag{*}$$

**Chứng minh** *(xem hình 1)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-14-da-giac-deu-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác đều ABC nội tiếp đường tròn (O; R) và điểm M">
  <figcaption>Hình 1</figcaption>
</figure>

Tứ giác $ABMC$ là một tứ giác nội tiếp. Áp dụng định lí Ptôlêmê ta có:
$$MA \cdot BC = MB \cdot AC + MC \cdot AB \implies MA \cdot a = (MB + MC) \cdot a \implies MA = MB + MC$$
$$\implies MA^2 = MB^2 + MC^2 + 2MB \cdot MC.$$
Vậy:
$$MA^2 + MB^2 + MC^2 = 2(MB^2 + MC^2 + MB \cdot MC). \tag{1}$$

$\triangle BMC$ là tam giác có $\widehat{BMC} = 120^\circ$ nên ta có hệ thức:
$$MB^2 + MC^2 + MB \cdot MC = BC^2 = a^2. \tag{2}$$

Từ (1) và (2) $\implies MA^2 + MB^2 + MC^2 = 2a^2$ (đpcm).

Kết quả (*) là một kết quả hay và đẹp, do $a = R\sqrt{3}$, ta còn có thể viết (*) dưới dạng:
$$MA^2 + MB^2 + MC^2 = 6R^2. \tag{**}$$

Liệu kết quả (**) có thể mở rộng cho đa giác đều được không?

### Mở rộng cho đa giác đều chẵn cạnh

Ta thử kiểm tra với hình vuông $A_1A_2A_3A_4$ nội tiếp đường tròn tâm $O$ bán kính $R$ *(xem hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-15-da-giac-deu-h2.svg' | relative_url }}" alt="Hình 2 — Hình vuông A1A2A3A4 nội tiếp đường tròn (O; R)">
  <figcaption>Hình 2</figcaption>
</figure>

Do $\widehat{A_1MA_3} = 1\text{v} \implies MA_1^2 + MA_3^2 = A_1A_3^2 = 4R^2$. Tương tự $MA_2^2 + MA_4^2 = A_2A_4^2 = 4R^2$.

Vậy $MA_1^2 + MA_2^2 + MA_3^2 + MA_4^2 = 8R^2$. Như vậy tổng $MA_1^2 + MA_2^2 + MA_3^2 + MA_4^2$ cũng là một hằng số không phụ thuộc vị trí điểm $M$ trên $(O; R)$.

Kết quả này khích lệ ta tin tưởng rằng (**) cũng đúng cho đa giác đều tổng quát. Hơn nữa phép chứng minh cho hình vuông hoàn toàn có thể áp dụng cho đa giác đều có số cạnh chẵn $2n$. Thật vậy: xét đa giác đều $A_1A_2\dots A_{2n}$ nội tiếp $(O; R)$. Do các cặp đỉnh đối diện $A_i, A_{i+n}$ chính là đường kính của đường tròn $(O; R)$ nên $\forall M \in (O; R)$ ta có:
$$MA_i^2 + MA_{i+n}^2 = A_iA_{i+n}^2 = (2R)^2 = 4R^2 \implies \sum_{i=1}^{2n} MA_i^2 = n \cdot 4R^2 = 4nR^2 = k.$$

Phân tích kĩ hơn nữa ta thấy, cũng không cần $M$ phải nằm trên $(O; R)$ mà chỉ cần $M$ nằm trên một đường tròn $(O; r)$ thì ta cũng có kết quả $\sum\limits_{i=1}^{2n} MA_i^2$ là một hằng số. Thật vậy: xét đa giác đều $A_1A_2\dots A_{2n}$ nội tiếp $(O; R)$, $M$ là một điểm tùy ý thuộc $(O; r)$. Ta có *(xem hình 3)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/214/figures/fig-16-da-giac-deu-h3.svg' | relative_url }}" alt="Hình 3 — Đa giác đều 2n cạnh nội tiếp (O; R) và điểm M trên (O; r)">
  <figcaption>Hình 3</figcaption>
</figure>

$$MA_i^2 + MA_{i+n}^2 = 2MO^2 + \frac{A_iA_{i+n}^2}{2} = 2r^2 + \frac{(2R)^2}{2} = 2(r^2 + R^2).$$
Do đó:
$$\sum_{i=1}^{2n} MA_i^2 = n \cdot 2(r^2 + R^2) = 2n(r^2 + R^2).$$

### Chuyển sang đa giác đều có số cạnh tùy ý

Từ kết quả trên, ta có thể chuyển sang chứng minh được cho đa giác đều có số cạnh tùy ý nhờ một phép dựng hình khéo léo sau: xét đa giác đều $n$ cạnh $B_1B_2\dots B_n$ nội tiếp $(O; R')$. Dựng đa giác đều $2n$ cạnh $A_1A_2\dots A_{2n}$ nhận $B_1, B_2, \dots, B_n$ là các trung điểm của cạnh: $A_1A_2, A_3A_4, \dots, A_{2n-1}A_{2n}$.

Gọi $OA_i = R$ và $A_1A_2 = A_3A_4 = \dots = A_{2n-1}A_{2n} = a$.

$\forall M \in (O; r)$ ta có chẳng hạn đối với đỉnh $B_m$ *(xem hình 3)*:
$$MA_i^2 + MA_{i+1}^2 = 2MB_m^2 + \frac{A_iA_{i+1}^2}{2} \implies \sum_{i=1}^{2n} MA_i^2 = 2\sum_{m=1}^{n} MB_m^2 + \frac{n \cdot a^2}{2}$$
$$\implies 2n(r^2 + R^2) = 2\sum_{m=1}^{n} MB_m^2 + \frac{n \cdot a^2}{2}.$$

Dễ thấy $(B_mA_{i+1})^2 = \dfrac{a^2}{4} = R^2 - R'^2$, nên:
$$2n(r^2 + R^2) = 2\sum_{m=1}^{n} MB_m^2 + 2n(R^2 - R'^2) \implies \sum_{m=1}^{n} MB_m^2 = n(r^2 + R'^2)$$
($R'$ là bán kính vòng tròn ngoại tiếp $B_1B_2\dots B_n$).

Vậy ta có kết quả (**) được tổng quát thành:

**Định lý:** Cho đa giác đều $A_1A_2\dots A_n$ nội tiếp đường tròn $(O; R)$. $M$ là một điểm tùy ý thuộc đường tròn tâm $O$ bán kính $r$. Ta luôn có $\sum\limits_{i=1}^{n} MA_i^2$ là một hằng số không phụ thuộc vị trí của $M$ và hằng số đó là:
$$\sum_{i=1}^{n} MA_i^2 = k = n(R^2 + r^2).$$

Các bạn thấy đấy. Từ một bài toán hay ban đầu, bằng tinh thần mạnh dạn đào sâu suy nghĩ, ta thu được các kết quả đẹp biết bao. Các bạn có thể mạnh dạn tổng quát hơn nữa: Tính chất (**) có phải chỉ có ở đa giác đều không, hay còn những đa giác không đều mà vẫn có tính chất (**)? Xin quay trở lại vấn đề đó trong một bài báo khác.

### Bài tập áp dụng

Bây giờ các bạn hãy áp dụng định lý trên để giải quyết hai bài toán sau:

1) Cho tam giác đều $ABC$ nội tiếp $(O; R)$. $M$ là một điểm tùy ý thuộc $(O; R)$. Chứng minh rằng: $MA^4 + MB^4 + MC^4$ là một hằng số.
2) Cho đa giác đều $A_1A_2\dots A_n$. Tìm điểm $M$ sao cho $\sum\limits_{i=1}^{n} MA_i^2$ là nhỏ nhất.
