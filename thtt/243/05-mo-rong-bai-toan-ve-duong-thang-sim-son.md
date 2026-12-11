---
layout: thtt_article
title: "Mở rộng bài toán về đường thẳng Sim Sơn"
slug: "05-mo-rong-bai-toan-ve-duong-thang-sim-son"
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Trịnh Bằng Giang (TP. Hồ Chí Minh)"
issue: 243
month: "09"
year: 1997
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/243/05-mo-rong-bai-toan-ve-duong-thang-sim-son/
---

Trong mặt phẳng xét điểm $M$ có hình chiếu vuông góc xuống các đường thẳng $BC, CA, AB$ lần lượt là $M_1, M_2, M_3$. Khi $M$ thuộc $(O, R)$ (đường tròn ngoại tiếp $\triangle ABC$) thì $M_1, M_2, M_3$ thẳng hàng và ngược lại. Người ta thường gọi đường thẳng chứa $M_1, M_2, M_3$ là *đường thẳng Simson*. Nếu $M$ không thuộc $(O, R)$ thì $M_1, M_2, M_3$ không thẳng hàng nữa, vậy liệu có thể tìm thấy đặc điểm gì của $M_1, M_2, M_3$ khi $MO = r$ không thay đổi, một kết quả như vậy (nếu có) sẽ là một sự mở rộng kết quả trên của Simson $\to$ ta bỏ qua sự thẳng hàng của $M_1, M_2, M_3$ (khi $OM = R$) mà tạm coi 3 điểm thẳng hàng tạo thành "một tam giác có diện tích bằng không". Cách nhìn này dẫn ta đến dự đoán khi $OM$ bằng hằng số thì $\operatorname{dt}\triangle M_1M_2M_3$ cũng là một hằng số?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-05-simson-1.svg' | relative_url }}" alt="Hình 1 — Đường thẳng Simson của điểm M thuộc đường tròn ngoại tiếp tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-05-simson-2.svg' | relative_url }}" alt="Hình 2 — Chiếu ON và OM xuống các cạnh tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $N, N'$ là giao điểm của đường thẳng $OM$ và $(O)$. Chiếu $ON$ xuống $BC$ thành $O_1N_1$, xuống $CA$ thành $O_2N_2$, xuống $AB$ thành $O_3N_3$. Đặt $\overrightarrow{OM} = x \cdot \overrightarrow{ON}$, suy ra:
$$\overrightarrow{O_iM_i} = x \cdot \overrightarrow{O_iN_i} \quad (i = 1, 2, 3)$$
$$\implies \overrightarrow{OM_i} = (1 - x)\overrightarrow{OO_i} + x\overrightarrow{ON_i}$$
$$\implies \overrightarrow{M_1M_2} = (1 - x)\overrightarrow{O_1O_2} + x\overrightarrow{N_1N_2} \quad \text{và} \quad \overrightarrow{M_1M_3} = (1 - x)\overrightarrow{O_1O_3} + x\overrightarrow{N_1N_3}.$$

Ký hiệu $[\vec{a}, \vec{b}]$ là tích ngoài $^{(*)}$ của 2 vectơ $\vec{a}, \vec{b}$ theo thứ tự đó. Ta có:
$$\begin{aligned}
[\overrightarrow{M_1M_2}, \overrightarrow{M_1M_3}] &= (1 - x)^2[\overrightarrow{O_1O_2}, \overrightarrow{O_1O_3}] + x(1 - x)[\overrightarrow{O_1O_2}, \overrightarrow{N_1N_3}] \\
&\quad + x(1 - x)[\overrightarrow{N_1N_2}, \overrightarrow{O_1O_3}] + x^2[\overrightarrow{N_1N_2}, \overrightarrow{N_1N_3}] \\
&= (1 - x)^2[\overrightarrow{O_1O_2}, \overrightarrow{O_1O_3}] + x(1 - x)\left([\overrightarrow{O_1O_2}, \overrightarrow{N_1N_3}] + [\overrightarrow{N_1N_2}, \overrightarrow{O_1O_3}]\right)
\end{aligned}$$
(vì $N \in (O, R)$ nên $N_1, N_2, N_3$ thẳng hàng, do đó $[\overrightarrow{N_1N_2}, \overrightarrow{N_1N_3}] = 0$).

Chọn $x = -1$ thì $M \in (O, R) \implies [\overrightarrow{M_1M_2}, \overrightarrow{M_1M_3}] = 0$. Thay vào đẳng thức trên ta có:
$$[\overrightarrow{O_1O_2}, \overrightarrow{N_1N_3}] + [\overrightarrow{N_1N_2}, \overrightarrow{O_1O_3}] = 2[\overrightarrow{O_1O_2}, \overrightarrow{O_1O_3}].$$

Thay trở lại ta thu được:
$$[\overrightarrow{M_1M_2}, \overrightarrow{M_1M_3}] = (1 - x^2)[\overrightarrow{O_1O_2}, \overrightarrow{O_1O_3}]$$
$$\implies \operatorname{dt}\triangle M_1M_2M_3 = |1 - x^2| \cdot \operatorname{dt}\triangle O_1O_2O_3 = |1 - x^2| \cdot \frac{\operatorname{dt}\triangle ABC}{4}.$$

Đặt $m = \operatorname{dt}\triangle M_1M_2M_3$, $S = \operatorname{dt}\triangle ABC$ ta có:
$$|1 - x^2| = \frac{4m}{S} \iff x^2 = 1 + \frac{4m}{S} \;\lor\; x^2 = 1 - \frac{4m}{S} \quad (**).$$

Từ $(**)$ ta thu được kết quả sau đây: Tập tất cả các điểm $M$ sao cho $\operatorname{dt}\triangle M_1M_2M_3 = m = \text{hằng số không âm}$, là:
1. Đường tròn $(O, R)$ khi $m = 0$;
2. Hai đường tròn đồng tâm $\left(O, R\sqrt{1 + \dfrac{4m}{S}}\right)$ và $\left(O, R\sqrt{1 - \dfrac{4m}{S}}\right)$ khi $0 < m < \dfrac{S}{4}$;
3. Một điểm $O$ và đường tròn $\left(O, R\sqrt{1 + \dfrac{4m}{S}}\right)$ khi $m = \dfrac{S}{4}$;
4. Đường tròn $\left(O, R\sqrt{1 + \dfrac{4m}{S}}\right)$ khi $m > \dfrac{S}{4}$.

Tóm lại bằng một "cách nhìn mới" về sự thẳng hàng, ta đã thu được một kết quả rất lý thú và là sự tổng quát cho kết quả về đường thẳng Simson. Cuối cùng xin nêu một bài tập để các bạn tự giải:

**Bài tập.** Hãy tìm điểm $M$ bên trong tam giác $ABC$ (kể cả trên biên) sao cho $\operatorname{dt}\triangle EFG$ là lớn nhất trong đó $E, F, G$ lần lượt là hình chiếu của $M$ xuống các đường thẳng $BC, CA, AB$.

---

**Ghi chú $^{(*)}$:** Tích ngoài của 2 vectơ theo thứ tự là một dạng song tuyến tính phản xứng tức là giá trị của nó đổi dấu (không đổi giá trị tuyệt đối) khi ta hoán vị hai vectơ. Với $\vec{x}, \vec{y}$ là các vectơ tùy ý, kí hiệu tích ngoài của $\vec{x}, \vec{y}$ là $[\vec{x}, \vec{y}]$ thỏa mãn:
- $[\vec{x}, \vec{y} + \vec{z}] = [\vec{x}, \vec{y}] + [\vec{x}, \vec{z}]$
- $[\vec{x} + \vec{z}, \vec{y}] = [\vec{x}, \vec{y}] + [\vec{z}, \vec{y}]$
- $[\alpha\vec{x}, \vec{y}] = [\vec{x}, \alpha\vec{y}] = \alpha[\vec{x}, \vec{y}]$
- $[\vec{x}, \vec{y}] = -[\vec{y}, \vec{x}]$.

Nếu chỉ chú ý tới giá trị tuyệt đối thì $|[\vec{x}, \vec{y}]|$ bằng diện tích hình bình hành nhận 2 vectơ $\vec{x}, \vec{y}$ làm cạnh, đó là ý nghĩa hình học của tích ngoài, người ta còn gọi tích ngoài là tích lệch hay tích thay dấu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-05-tich-ngoai.svg' | relative_url }}" alt="Ý nghĩa hình học của tích ngoài hai vectơ x và y">
  <figcaption>Diện tích hình bình hành nhận hai vectơ $\vec{x}, \vec{y}$ làm cạnh</figcaption>
</figure>
