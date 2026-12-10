---
layout: thtt_article
title: "Giải các bài Vật lý số 255 (L1/255 – L2/255)"
slug: "04-giai-bai-255-ly"
section: "Giải bài kì trước"
author: "Mai Anh"
issue: 259
month: 1
year: 1999
magazine_pages: "11"
lang: vi
permalink: /thtt/259/04-giai-bai-255-ly/
---

## Bài L1/255

*Vật có khối lượng $m$ gắn vào hai lò xo nằm ngang có độ giống như nhau, trượt theo mặt bàn nằm ngang (xem hình vẽ). Giả thiết hệ số ma sát $\mu$ giữa vật và mặt bàn không đổi. Kéo vật ra khỏi vị trí cân bằng khoảng $A$ rồi buông ra không vận tốc ban đầu.*

1) *Lập phương trình chuyển động của vật và tìm nghiệm của nó trong khoảng thời gian $0 < t < \pi\sqrt{\dfrac{m}{k}}$.*
2) *Xác định $A$ để sau $n$ lần vật đi qua vị trí cân bằng, biên độ dao động của nó không nhỏ thua $B$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-l1-255.svg' | relative_url }}" alt="Hệ vật khối lượng m gắn 2 lò xo k/2">
  <figcaption>Hình vẽ Bài L1/255: Vật khối lượng $m$ gắn hai lò xo độ cứng $k/2$ trên mặt phẳng ngang</figcaption>
</figure>

### Hướng dẫn giải

1) Xét theo phương ngang (phương chuyển động), vật chịu tác dụng của lực đàn hồi $F_{dh} = -kx$ và lực ma sát $F_{ms} = \mu P = \mu mg$. Áp dụng định luật II Niutơn, chọn gốc tọa độ trục $Ox$ tại vị trí cân bằng ta có:

$$x'' + \omega^2 x = \frac{\mu g}{k}\cdot k \quad \text{hay} \quad x'' + \omega^2 x = \mu g, \quad \text{với } \omega^2 = \frac{k}{m}.$$

Đặt $X = x - \dfrac{\mu mg}{k}$, ta có phương trình $X'' + \omega^2 X = 0$. Nghiệm của phương trình (trong khoảng thời gian $0 < t < \pi\sqrt{\dfrac{m}{k}}$) là:

$$X = A_1 \sin(\omega t + \varphi).$$

Từ điều kiện ban đầu suy ra $A_1 = A - \dfrac{\mu mg}{k}$, $\varphi = \dfrac{\pi}{2}$. Từ đó:

$$x = \left(A - \frac{\mu mg}{k}\right)\sin\left(\sqrt{\frac{k}{m}}\, t + \frac{\pi}{2}\right) + \frac{\mu mg}{k}.$$

2) Xét thời điểm $t = \dfrac{\pi}{\omega}$ (vật đến điểm biên bên trái), suy ra sau $\dfrac{1}{2}$ chu kì (nghĩa là sau một lần vật đi qua vị trí cân bằng) lực ma sát làm giảm biên độ dao động một lượng bằng $\dfrac{2\mu mg}{k}$.

Như vậy sau $n$ lần vật đi qua vị trí cân bằng, biên độ dao động là $A - n\dfrac{2\mu mg}{k}$. Theo đề bài phải có:

$$A - n\frac{2\mu mg}{k} \ge B \implies A \ge B + \frac{2n\mu mg}{k}.$$

**Nhận xét.** Khi biểu diễn kết quả cuối cùng, các biểu thức phải có dạng như trên mới là hoàn chỉnh. Các em có lời giải đầy đủ và đúng: *Phạm Tuấn Bình*, 12B$_1$, *Trần Quang Duân*, 11A$_2$, PTTH chuyên **Vĩnh Phúc**; *Hồ Khánh Nam*, 11 Lí, PTTH Phan Bội Châu, Vinh, **Nghệ An**; *Phạm Văn Tập*, 12A$_1$, PTTH Vĩnh Bảo, **Hải Phòng**.

<div class="thtt-author">MAI ANH</div>

## Bài L2/255

*Cho mạch điện như hình vẽ. Cho biết: $U_{AB}$ không đổi; $R_1 = 5\Omega$; $R_2 = 10\Omega$; $R_V = \infty$; $R_d \approx 0$. Ban đầu giá trị của $R_{b1}$ và $R_{b2}$ là $R_{b1} = 8\Omega$; $R_{b2} = 20\Omega$. Điều chỉnh $R_{b1}$ tăng dần. Hỏi phải điều chỉnh $R_{b2}$ như thế nào để số chỉ $V$ (cực dương tại $C$) luôn luôn không đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-l2-255.svg' | relative_url }}" alt="Mạch điện cầu với biến trở Rb1, Rb2 và vôn kế V">
  <figcaption>Hình vẽ Bài L2/255: Mạch cầu gồm $R_1, R_2$, biến trở $R_{b1}, R_{b2}$ và vôn kế $V$</figcaption>
</figure>

### Hướng dẫn giải

Vì $R_V = \infty$, mạch điện có hai nhánh song song. Ta có lúc đầu:

$$I_1 = \frac{U_{AB}}{R_1 + R_{b1}} = \frac{U_{AB}}{13}; \qquad I_2 = \frac{U_{AB}}{R_{b2} + R_2} = \frac{U_{AB}}{30}.$$

Suy ra:

$$U_{CD} = -I_1 R_1 + I_2 R_{b2} = \frac{11 U_{AB}}{39}. \tag{1}$$

Khi điều chỉnh $R_{b1}$ tăng dần, ta có $R_{b1} = 8 + x$ ($x > 0$) và $R_{b2} = 20 + y$ ($y$ có thể $> 0$ hoặc $< 0$), tính toán tương tự như trên suy ra:

$$U'_{CD} = \frac{U_{AB}(110 + 20x + 8y + xy)}{390 + 30x + 13y + xy}. \tag{2}$$

Vì $U_{CD}$ không đổi: $U_{CD} = U'_{CD}$, suy ra:

$$y = -\frac{450x}{28x + 169}.$$

Dễ dàng thấy rằng khi $x$ tăng thì $y$ giảm và khi $x \to \infty$ thì $y \to -16{,}07\,\Omega$, có nghĩa là khi $R_{b1}$ tăng dần từ $8\Omega$ đến rất lớn ($\infty$) thì $R_{b2}$ giảm dần từ $20\Omega$ về đến xấp xỉ $3{,}93\Omega$.

**Nhận xét.** Các em có lời giải đúng và đầy đủ: *Lê Huyền Đức*, 12A$_1$, PTTH Vũng Tàu, **Bà Rịa – Vũng Tàu**; *Vũ Quốc Huy*, 10CL, chuyên Hùng Vương, **Phú Thọ**; *Trần Hoài Nam, Hà Mạnh Hùng, Đào Nhật Tân, Phạm Danh Tuyên*, 12A$_1$, *Trần Việt Hưng, Đỗ Văn Tuấn*, 11A$_3$, PTTH chuyên **Vĩnh Phúc**; *Phạm Hồng Nam*, 9A, trường Trung Tâm, Sông Công, **Thái Nguyên**; *Lê Cường*, Bo11A, khối chuyên Lí, ĐHKHTN–ĐHQG **Hà Nội**; *Dương Tấn Khải*, 12A, Trung học chuyên **Trà Vinh**.

<div class="thtt-author">MAI ANH</div>
