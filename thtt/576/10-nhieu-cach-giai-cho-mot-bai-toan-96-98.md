---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Giải bài toán 96 & Đề bài toán 98"
slug: "nhieu-cach-giai-cho-mot-bai-toan-96-98"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Bản (GV THCS Thanh Yên, Điện Biên), Như Hoàng (Hà Nội) & Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Bình Định)"
issue: 576
month: 6
year: 2025
magazine_pages: "42–44"
pages: "42–44"
lang: vi
permalink: /thtt/576/nhieu-cach-giai-cho-mot-bai-toan-96-98/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 96 (AMC 12A, 2020).** *Cho tam giác đều $ABC$ cạnh $a$. $P$ là một điểm nằm trong tam giác. Biết rằng $PA = 1$; $PB = \sqrt{3}$; $PC = 2$, tìm $a$.*

## Lời giải

### Cách 1. Sử dụng phép quay

Góc quay tâm $A$, góc quay $60^\circ$ ngược chiều kim đồng hồ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art10-fig01.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 96">
</figure>

Dựng tam giác đều $ACE$ và điểm $I$ như hình vẽ sao cho $\triangle API$ là tam giác đều. Dễ thấy $\triangle AIC = \triangle APB \Rightarrow IC = BP = \sqrt{3}$. Xét $\triangle PIC$ có $PI = 1$; $PC = 2$; $IC = PB = \sqrt{3} \Rightarrow \triangle PIC$ vuông tại $I$ và $\widehat{IPC} = 60^\circ \Rightarrow \widehat{APC} = 120^\circ$.

Áp dụng định lý côsin cho $\triangle APC$ ta được:

$$AC^2 = AP^2 + PC^2 - 2AP \cdot PC \cos 120^\circ = 1 + 4 + 2 \cdot 1 \cdot 2 \cdot \frac{1}{2} = 7 \Rightarrow AB = BC = AC = \sqrt{7}.$$

*Nhận xét.* Trong bài toán trên, điều đặc biệt là $AP = 1$; $PC = 2$; $PB = \sqrt{3}$ nên khi thực hiện phép quay tâm $A$, góc quay $60^\circ$ ngược chiều kim đồng hồ ta được $\triangle PIC$ là tam giác vuông, $\widehat{IPC} = 60^\circ \Rightarrow \widehat{APC} = 120^\circ$.

*Mở rộng:*
1) Trong trường hợp tổng quát $AP = m$; $BP = n$; $CP = t$ thì ta vẫn có thể sử dụng cách giải trên để giải, trong trường hợp này ta tính được diện tích các tam giác $\triangle API$, $\triangle CPI$, khi đó $\sin\widehat{API}$, $\sin\widehat{CPI}$, $\cos\widehat{CPI}$, $\cos\widehat{API}$ đều được xác định, nghĩa là

$$\cos\widehat{APC} = \cos(\widehat{API} + \widehat{CPI}) = \cos\widehat{API}\cos\widehat{CPI} - \sin\widehat{API}\sin\widehat{CPI}$$

đều được xác định, từ đó tính được $AC$ hoặc có thể sử dụng công thức Heron để tính $AC$.
2) Trong trường hợp thay giả thiết tam giác $ABC$ đều bởi đa giác đều và cho biết khoảng cách từ $P$ đến ba đỉnh liên tiếp của đa giác thì ta cũng có thể sử dụng cách giải trên để giải (góc quay bằng góc của đa giác đều) bằng cách tính $PN$, diện tích tứ giác $PENF$ từ đó tính được $EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art10-fig02.svg' | relative_url }}" alt="Mở rộng cho đa giác đều Cách 1">
</figure>

### Cách 2. Phương pháp diện tích

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art10-fig03.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 96">
</figure>

Gọi $P_1, P_2, P_3$ lần lượt là các điểm đối xứng của $P$ qua $BC, AC, AB$ khi đó dễ thấy các góc $\widehat{P_1BP_3} = 120^\circ = \widehat{P_2AP_3} = \widehat{P_1CP_2}$. Áp dụng định lí côsin cho $\triangle AP_2P_3$:

$$P_2P_3^2 = 1^2 + 1^2 - 2 \cdot 1 \cdot 1 \cdot \cos 120^\circ = 3 \Rightarrow P_2P_3 = \sqrt{3}.$$

Tương tự ta tính được $P_1P_2 = 2\sqrt{3}$; $P_1P_3 = 3$, suy ra $\triangle P_1P_3P_2$ vuông tại $P_3$. Dễ thấy $S_{BP_1CP_2AP_3} = 2S_{ABC}$ và:

$$\begin{aligned}
S_{BP_1CP_2AP_3} &= S_{P_1BP_3} + S_{P_2AP_3} + S_{P_1CP_2} + S_{P_1P_3P_2} \\
&= \frac{1}{2} \cdot 1 \cdot 1 \cdot \sin 120^\circ + \frac{1}{2} \cdot 2 \cdot 2 \cdot \sin 120^\circ + \frac{1}{2} \cdot \sqrt{3} \cdot \sqrt{3} \cdot \sin 120^\circ + \frac{1}{2}P_2P_3 \cdot P_1P_3 \\
&= \frac{1}{2} \cdot \frac{\sqrt{3}}{2} + 1 \cdot \sqrt{3} + \frac{3\sqrt{3}}{4} + \frac{1}{2} \cdot \sqrt{3} \cdot 3 = \frac{7\sqrt{3}}{2}.
\end{aligned}$$

Suy ra $S_{ABC} = \dfrac{7\sqrt{3}}{4} \Rightarrow AB = AC = BC = \sqrt{7} = s$.

*Nhận xét.* Trong trường hợp $AP, BP, CP$ là các số bất kì thì cách giải trên vẫn áp dụng được (các góc $\widehat{P_1BP_3}, \widehat{P_2AP_3}, \widehat{P_1CP_2}$ luôn bằng $120^\circ$, các đoạn thẳng $P_2P_3, P_1P_2, P_1P_3$ luôn được xác định, từ đó tính được $S_{P_1P_3P_2}$, $S_{BP_1CP_2AP_3}$ mà $S_{BP_1CP_2AP_3} = 2S_{ABC}$ từ đó tính được $s$).

### Cách 3. Phương pháp tọa độ

*(Ta giải bài toán trong trường hợp $PA, PB, PC$ là các số bất kì).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art10-fig04.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 96">
</figure>

Chọn hệ trục tọa độ như hình vẽ ($s = 2a$): $A(0; a\sqrt{3})$, $B(-a; 0)$, $C(a; 0)$, $P(x_0; y_0)$. Khi đó ta có:

$$\begin{cases}
PA^2 = x_0^2 + (y_0 - a\sqrt{3})^2 \\
PB^2 = y_0^2 + (x_0 + a)^2 \\
PC^2 = y_0^2 + (x_0 - a)^2
\end{cases} \Leftrightarrow \begin{cases}
x_0^2 + y_0^2 + 3a^2 - 2y_0a\sqrt{3} = PA^2 & (1) \\
y_0^2 + a^2 + x_0^2 + 2ax_0 = PB^2 & (2) \\
y_0^2 + x_0^2 - 2ax_0 + a^2 = PC^2 & (3).
\end{cases}$$

Từ $(1)$ và $(2)$ suy ra $2a^2 - 2a(y_0\sqrt{3} + x_0) = PA^2 - PB^2 = t_1 \Rightarrow y_0\sqrt{3} = \dfrac{2a^2 - t_1}{2a} - x_0$ (I).

Từ $(2)$ và $(3)$ suy ra $x_0 = \dfrac{PB^2 - PC^2}{4a} = \dfrac{t_2}{4a}$ (II).

Từ (I) và (II) suy ra $y_0\sqrt{3} = \dfrac{4a^2 - 2t_1 - t_2}{4a} \Rightarrow y_0 = \dfrac{4a^2 - 2t_1 - t_2}{4a\sqrt{3}}$. Cũng từ $(2)$ và $(3)$ suy ra $x_0^2 + y_0^2 = \dfrac{PB^2 + PC^2}{2} - a^2$.

Đặt $t_3 = \dfrac{PB^2 + PC^2}{2}$; $t = 2t_1 + t_2 = 2PA^2 - PB^2 - PC^2$, ta được:

$$\frac{3t_2^2}{3 \cdot 16a^2} + \frac{(4a^2 - t)^2}{3 \cdot 16a^2} = t_3 - a^2 \Leftrightarrow 16a^4 - 2a^2(t + t_3) + \frac{3t_2^2 + t^2}{4} = 0$$

$$\Leftrightarrow 16a^4 - 4k_1a^2 + (k_2 - k_3) = 0 \qquad (*),$$

trong đó $k_1 = PA^2 + PB^2 + PC^2$; $k_2 = PA^4 + PB^4 + PC^4$; $k_3 = PA^2PB^2 + PB^2PC^2 + PC^2PA^2$ và cạnh của tam giác là $2a = s$.

Đặt $v = a^2$, khi đó $16v^2 - 4k_1v + (k_2 - k_3) = 0$ có:

$$\Delta'_{(v)} = 4k_1^2 - 16(k_2 - k_3) = 24(PA^2PB^2 + PB^2PC^2 + PC^2PA^2) - 12(PA^4 + PB^4 + PC^4) \ge 0$$

(dễ thấy $PA, PB, PC$ thỏa mãn là độ dài ba cạnh của một tam giác và $4k_1^2 \ge \Delta'_{(v)}$)

$$\Rightarrow v_{1,2} = \frac{2k_1 \pm \sqrt{\Delta'_{(v)}}}{16} > 0 \Rightarrow a_{1,2} = \sqrt{v} = \frac{\sqrt{2k_1 \pm \sqrt{\Delta'_{(v)}}}}{4}.$$

Thay số vào ta được $a_1 = \dfrac{\sqrt{7}}{2}$; $a_2 = \dfrac{1}{2} \Rightarrow s = \sqrt{7}$.

**Một vài lưu ý:**
- Vì phương trình $(*)$ luôn có $2$ nghiệm dương nên có hai vị trí của $P$ (nằm trong tam giác và nằm ngoài tam giác), do vậy cần dựa vào giả thiết để tìm ra nghiệm thỏa mãn ($PA, PB, PC$ luôn nhỏ hơn cạnh của tam giác).
- Mở rộng bài toán ban đầu:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art10-fig05.svg' | relative_url }}" alt="Mở rộng cho bát giác đều trong hệ tọa độ Oxy">
</figure>

1) Nếu thay tam giác đều $ABC$ bằng một đa giác đều thì chỉ cần cho biết khoảng cách từ $P$ tới $3$ đỉnh bất kỳ của đa giác là có thể tìm được cạnh của đa giác đều đó.
2) Trong trường hợp $P$ là điểm bất kì nằm trong đa giác đều và cho biết khoảng cách từ nó đến $3$ đỉnh không liên tiếp của đa giác thì việc áp dụng hai cách giải 1, 2 trở nên khó khăn và khi đó việc sử dụng phương pháp tọa độ trở nên tối ưu hơn!

## BÀI TẬP TỰ LUYỆN

**Bài toán 1.** $M$ là một điểm nằm trong hình vuông $ABCD$, biết $MA = 3$; $MB = 4$; $MC = 5$. Tính độ dài đoạn thẳng $MD$, độ dài cạnh của hình vuông $ABCD$, nêu cách dựng hình?

**Bài toán 2.** $M$ là một điểm nằm trong đa giác đều $A_1A_2A_3\dots A_n$, biết $MA_1 = x$; $MA_5 = y$; $MA_{11} = z$. Tính khoảng cách từ $M$ đến các đỉnh còn lại và độ dài cạnh của đa giác đều ban đầu; nêu cách dựng hình.

**Bài toán 3.** Có hay không một đa giác đều $n$ cạnh ($n \in \mathbb{N}^*$, $n \ge 3$) sao cho tồn tại một điểm $M$ thuộc miền trong của đa giác đó và khoảng cách từ $M$ đến các đỉnh của nó đều là các số nguyên dương?

*Nguyễn Văn Bản (GV THCS Thanh Yên, Điện Biên)*

*Nhận xét.* Kỳ này bạn Nguyễn Hùng Cường (Nhơn Mỹ, An Nhơn, Bình Định) đóng góp một cách giải tương tự cách 3; bạn Hoàng Minh Dũng (Đồng Hới, Quảng Bình) đóng góp thêm một cách giải bằng định lí côsin và vẽ thêm hình phụ. Xin hoan nghênh hai bạn.

*Như Hoàng (Hà Nội)*

---

## BÀI TOÁN 98

*Mời các bạn gửi lời giải BÀI TOÁN 98 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/7/2025.*

**BÀI TOÁN 98.** *Cho tam giác $ABC$ với $BC = a$, $CA = b$, $AB = c$ thỏa mãn $\dfrac{\cos B}{c} = \dfrac{\cos C}{b} = \dfrac{\sin A}{a}$. Tính số đo của góc $A$.*

*Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Bình Định)*
