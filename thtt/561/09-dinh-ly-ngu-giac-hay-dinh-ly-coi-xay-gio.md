---
layout: thtt_article
title: "Định lý \"Lầu ngũ giác\" hay định lý \"Cối xay gió\""
slug: "09-dinh-ly-ngu-giac-hay-dinh-ly-coi-xay-gio"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lục Đức Bình (TX. Quảng Trị), Nguyễn Hữu Cường (TP. Hồ Chí Minh)"
issue: 561
month: 3
year: 2024
magazine_pages: "39–42"
pages: "39–42"
lang: vi
permalink: /thtt/561/09-dinh-ly-ngu-giac-hay-dinh-ly-coi-xay-gio/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học phổ thông">
</figure>

Trong bài viết này chúng tôi xin giới thiệu một kết quả đẹp về ngũ giác đều mà chúng tôi tạm gọi là định lý "Lầu ngũ giác" hay định lý "Cối xay gió".

## Định lý

*Cho ngũ giác đều $A_1A_2A_3A_4A_5$ nội tiếp đường tròn $(O; R)$ có chu vi $P$, diện tích $S$ và điểm $I$ nằm trong ngũ giác. Gọi $I_1, I_2, I_3, I_4, I_5$ lần lượt là hình chiếu vuông góc của $I$ trên các cạnh $A_1A_2, A_2A_3, A_3A_4, A_4A_5, A_5A_1$ (các hình chiếu đều thuộc các cạnh tương ứng).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-09-0.svg' | relative_url }}" alt="Ngũ giác đều A1A2A3A4A5 và các tam giác cánh cối xay gió từ điểm I">
</figure>

*Khi đó:*

a) $A_1I_1 + A_2I_2 + A_3I_3 + A_4I_4 + A_5I_5 = A_2I_1 + A_3I_2 + A_4I_3 + A_5I_4 + A_1I_5 = \dfrac{P}{2}$;

b) $S_{IA_1I_1} + S_{IA_2I_2} + S_{IA_3I_3} + S_{IA_4I_4} + S_{IA_5I_5} = S_{IA_2I_1} + S_{IA_3I_2} + S_{IA_4I_3} + S_{IA_5I_4} + S_{IA_1I_5} = \dfrac{S}{2}$.

## Chứng minh

Gọi $H$ là hình chiếu của $I$ trên $A_1O$. Không mất tính tổng quát giả sử $A_1O < A_1H$.

### Câu a

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-09-1.svg' | relative_url }}" alt="Hình 1: Hình chiếu của I và H trên các cạnh ngũ giác đều">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $H_1, H_2, H_3, H_4, H_5$ lần lượt là hình chiếu của $H$ trên các cạnh $A_1A_2, A_2A_3, A_3A_4, A_4A_5, A_5A_1$ (Hình 1). Xét hiệu:
$$\begin{aligned}
(A_1I_1 + A_2I_2 + A_3I_3 + A_4I_4 + A_5I_5) &- (A_1H_1 + A_2H_2 + A_3H_3 + A_4H_4 + A_5H_5) \\
&= -I_1H_1 + I_2H_2 + I_3H_3 + I_4H_4 - I_5H_5. \quad (1)
\end{aligned}$$

Đặt $IH = x$, ta có:
- $\widehat{HII_1} = \widehat{HA_1A_2} = 54^\circ \Rightarrow I_1H_1 = x\sin 54^\circ$;
- $\widehat{HII_2} = \widehat{I_1II_2} - \widehat{HII_1} = 72^\circ - 54^\circ = 18^\circ \Rightarrow I_2H_2 = x\sin 18^\circ$;
- $I_3H_3 = x$;
- $\widehat{IHH_5} = 54^\circ \Rightarrow I_5H_5 = x\sin 54^\circ$;
- $\widehat{H_4HH_5} = 72^\circ \Rightarrow \widehat{IHH_4} = 18^\circ \Rightarrow I_4H_4 = x\sin 18^\circ$.

Suy ra vế trái của (1) bằng:
$$x(1 + 2\sin 18^\circ - 2\sin 54^\circ).$$

Vì $\sin 18^\circ = \dfrac{\sqrt{5} - 1}{4}$ và $\sin 54^\circ = \cos 36^\circ = \dfrac{\sqrt{5} + 1}{4}$, ta được:
$$1 + 2\cdot\frac{\sqrt{5} - 1}{4} - 2\cdot\frac{\sqrt{5} + 1}{4} = 0.$$

Vậy $A_1I_1 + A_2I_2 + A_3I_3 + A_4I_4 + A_5I_5 = A_1H_1 + A_2H_2 + A_3H_3 + A_4H_4 + A_5H_5$ (2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-09-2.svg' | relative_url }}" alt="Hình 2: Hình chiếu của tâm O và điểm H trên các cạnh ngũ giác đều">
  <figcaption>Hình 2</figcaption>
</figure>

Tiếp theo gọi $O_1, O_2, O_3, O_4, O_5$ lần lượt là hình chiếu của $O$ trên các cạnh $A_1A_2, A_2A_3, A_3A_4, A_4A_5, A_5A_1$ (Hình 2). Do tính đối xứng qua trục $A_1O$:
$$(A_1H_1 + A_2H_2 + A_3H_3 + A_4H_4 + A_5H_5) - (A_1O_1 + A_2O_2 + A_3O_3 + A_4O_4 + A_5O_5) = (O_1H_1 - O_5H_5) + (O_2H_2 - O_4H_4) = 0.$$

Suy ra $A_1H_1 + A_2H_2 + A_3H_3 + A_4H_4 + A_5H_5 = A_1O_1 + A_2O_2 + A_3O_3 + A_4O_4 + A_5O_5 = \dfrac{P}{2}$ (3). Từ (2) và (3) có điều phải chứng minh.

### Câu b

Đặt $OH = y$ (Hình 3). Trước hết ta có $\widehat{OHF} = 18^\circ \Rightarrow OF = y\sin 18^\circ$, $OK = R\cos 36^\circ$, nên $HH_2 = FK = R\cos 36^\circ - y\sin 18^\circ$. Tương tự $\triangle EIH = \triangle DHI \Rightarrow EI = DH$, $I_1H_1 = I_5H_5 = x\cos 36^\circ$, suy ra:
$$II_1 + II_5 = HH_1 + HH_5 = 2HH_1, \qquad II_2 + II_4 = HH_2 + HH_4 = 2HH_2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-09-3.svg' | relative_url }}" alt="Hình 3: Các đoạn vuông góc từ O, H, I đến cạnh ngũ giác">
  <figcaption>Hình 3</figcaption>
</figure>

Tiếp theo (Hình 4), phân tích hiệu diện tích các tam giác:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-09-4.svg' | relative_url }}" alt="Hình 4: So sánh diện tích tam giác đỉnh I và đỉnh H">
  <figcaption>Hình 4</figcaption>
</figure>

$$\begin{aligned}
S_{IA_1I_1} - S_{HA_1H_1} &= S_{A_1HI} - S_{HII_1H_1}, \\
S_{IA_2I_2} - S_{HA_2H_2} &= S_{A_2HI} + S_{HII_2H_2}, \\
S_{IA_3I_3} - S_{HA_3H_3} &= -S_{A_3HI} + S_{HII_3H_3}, \\
S_{IA_4I_4} - S_{HA_4H_4} &= -S_{A_4HI} + S_{HII_4H_4}, \\
S_{IA_5I_5} - S_{HA_5H_5} &= S_{A_5HI} - S_{HII_5H_5}.
\end{aligned}$$

Tính tổng các diện tích hình thang vuông:
$$\begin{aligned}
-S_{HII_1H_1} - S_{HII_5H_5} &= -2I_1H_1 \cdot HH_1 = -2x\cos^2 36^\circ (R + y), \\
S_{HII_2H_2} + S_{HII_4H_4} &= 2x\sin 18^\circ (R\cos 36^\circ - y\sin 18^\circ), \\
S_{HII_3H_3} &= x(R\cos 36^\circ - y).
\end{aligned}$$

Cộng lại và thay $\cos 36^\circ = \dfrac{\sqrt{5} + 1}{4}$, $\sin 18^\circ = \dfrac{\sqrt{5} - 1}{4}$:
$$-S_{HII_1H_1} - S_{HII_5H_5} + S_{HII_2H_2} + S_{HII_4H_4} + S_{HII_3H_3} = -\frac{5xy}{2}. \quad (6)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-09-5.svg' | relative_url }}" alt="Hình 5: Tổng diện tích các tam giác A_k HI">
  <figcaption>Hình 5</figcaption>
</figure>

Mặt khác (Hình 5):
$$S_{A_1IH} = \frac{1}{2}x(R + y),\quad S_{A_2IH} + S_{A_5IH} = x(R\cos 72^\circ + y),\quad -S_{A_3HI} - S_{A_4HI} = -x(R\cos 36^\circ - y).$$

Cộng lại ta được:
$$S_{A_1IH} + S_{A_2IH} + S_{A_5IH} - S_{A_3HI} - S_{A_4HI} = \frac{5xy}{2} + xR\left(\frac{1}{2} + \sin 18^\circ - \cos 36^\circ\right) = \frac{5xy}{2}. \quad (7)$$

Cộng (6) và (7) suy ra:
$$S_{IA_1I_1} + S_{IA_2I_2} + S_{IA_3I_3} + S_{IA_4I_4} + S_{IA_5I_5} = S_{HA_1H_1} + S_{HA_2H_2} + S_{HA_3H_3} + S_{HA_4H_4} + S_{HA_5H_5}. \quad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-09-6.svg' | relative_url }}" alt="Hình 6: Tính đối xứng qua trục A1H3 chia đôi diện tích ngũ giác">
  <figcaption>Hình 6</figcaption>
</figure>

Cuối cùng (Hình 6), vì $A_1H_3$ là trục đối xứng của ngũ giác đều $A_1A_2A_3A_4A_5$ nên $S_{HA_1H_1} = S_{HA_1H_5}$, $S_{HA_2H_2} = S_{HA_5H_4}$, $S_{HA_3H_3} = S_{HA_4H_3}$, $S_{HA_4H_4} = S_{HA_3H_2}$, $S_{HA_5H_5} = S_{HA_2H_1}$. Do đó:
$$S_{HA_1H_1} + S_{HA_2H_2} + S_{HA_3H_3} + S_{HA_4H_4} + S_{HA_5H_5} = \frac{S}{2}. \quad (**)$$

Từ (*) và (**) suy ra điều phải chứng minh.
