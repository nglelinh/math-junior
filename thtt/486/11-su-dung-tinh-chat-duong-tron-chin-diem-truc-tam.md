---
layout: thtt_article
title: "Sử dụng tính chất đường tròn chín điểm trực tâm để sáng tạo một số bài toán toạ độ phẳng"
slug: 11-su-dung-tinh-chat-duong-tron-chin-diem-truc-tam
section: "Diễn đàn dạy học toán"
author: "Võ Xuân Lam (GV THPT Lê Viết Thuật, TP. Vinh, Nghệ An)"
issue: 486
month: "12"
year: 2017
magazine_pages: "37-39, 46"
pages: [39, 40, 41, 48]
lang: vi
permalink: /thtt/486/11-su-dung-tinh-chat-duong-tron-chin-diem-truc-tam/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/photos/header-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Biểu trưng chuyên mục Diễn đàn dạy học toán">
  <figcaption>Diễn đàn dạy học toán</figcaption>
</figure>

Bài toán tọa độ trong mặt phẳng là một nội dung quan trọng dùng để phân loại đối tượng học sinh khá, giỏi trong các kỳ thi. Để giải quyết tốt dạng toán này, học sinh cần nắm vững các tính chất hình học phẳng kết hợp với phương pháp tọa độ. Bài viết này trao đổi việc thiết lập các bài toán đảo từ tính chất trực tâm và đường tròn ngoại tiếp tam giác để sáng tạo bài toán tọa độ phẳng.

**Bài toán gốc.** Trong mặt phẳng tọa độ cho $\triangle ABC$ có tọa độ các đỉnh $A, B, C$. Gọi $H$ là trực tâm $\triangle ABC$. Gọi $H_1, H_2, H_3$ lần lượt là điểm đối xứng với $H$ qua các cạnh $BC, CA, AB$; $A_1, B_1, C_1$ là các điểm đối xứng với $H$ qua các trung điểm của các cạnh $BC, CA, AB$. Tìm tọa độ các điểm $A_1, B_1, C_1, H_1, H_2, H_3$.

Khi lật ngược vấn đề (cho trước một số điểm trong 6 điểm trên để tìm phương trình đường tròn ngoại tiếp hoặc tọa độ các đỉnh của $\triangle ABC$), ta cần dùng đến tính chất của **đường tròn 9 điểm trực tâm**:

> Cho $\triangle ABC$ nội tiếp đường tròn $(C)$ tâm $I$, $H$ là trực tâm $\triangle ABC$. Gọi $H_1, H_2, H_3$ lần lượt là điểm đối xứng với $H$ qua các cạnh $BC, CA, AB$; $A_1, B_1, C_1$ là các điểm đối xứng với $H$ qua các trung điểm của các cạnh $BC, CA, AB$. Khi đó:
> 1) $9$ điểm $A, B, C, A_1, B_1, C_1, H_1, H_2, H_3$ cùng thuộc đường tròn $(I)$;
> 2) $A, A_1, I$ thẳng hàng (tương tự $B, B_1, I$ và $C, C_1, I$ thẳng hàng);
> 3) $BA_1 \perp A_1 B_1$; $BH_1 \perp H_1 B_1$;
> 4) $BA$ là tia phân giác của góc $\widehat{H_2 B H_3}$;
> 5) $IA \perp H_2 H_3$;
> 6) $H_2 H_3$ song song với tiếp tuyến của $(C)$ tại $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-17-truc-tam-h1-h2.svg' | relative_url }}" alt="Hình 1 và Hình 2: Đường tròn 9 điểm trực tâm và Bài toán đảo 1.1">
  <figcaption>Hình 1 (Đường tròn 9 điểm trực tâm) và Hình 2 (Bài toán đảo 1.1)</figcaption>
</figure>

## 1. Viết phương trình đường tròn ngoại tiếp $\triangle ABC$

**Bài toán đảo 1.1.** *Cho $\triangle ABC$ có trực tâm $H$. Gọi $H_1$ là điểm đối xứng của $H$ qua đường thẳng $BC$; gọi $B_1, C_1$ là các điểm đối xứng của $H$ qua các trung điểm của các cạnh $AC, AB$. Biết $H_1(1; -1)$, $B_1(5; 3)$, $C_1(-1; 3)$. Viết phương trình đường tròn ngoại tiếp $\triangle ABC$.*

*Hướng dẫn giải (h.2).* Đường tròn $(C)$ ngoại tiếp $\triangle ABC$ đi qua $H_1, B_1, C_1$. Giả sử $(C): x^2 + y^2 + ax + by + c = 0$. Thay tọa độ ba điểm vào ta có hệ:
$$\begin{cases} 1 + 1 + a - b + c = 0 \\ 25 + 9 + 5a + 3b + c = 0 \\ 1 + 9 - a + 3b + c = 0 \end{cases} \iff \begin{cases} a = -4 \\ b = -4 \\ c = -2. \end{cases}$$
Vậy $(C): x^2 + y^2 - 4x - 4y - 2 = 0$.

Tương tự, ta có thể sáng tạo các đề toán viết phương trình $(C)$ khi biết: $A$ và $H_1, H_2$; hoặc $A$ và $B_1, C_1$; hoặc $A$ và $B_1, H_3$; hoặc $A, B$ và $C_1$,...

**Bài toán đảo 1.2.** *Cho $\triangle ABC$ có trực tâm $H$. Gọi $A_1, B_1$ thứ tự là các điểm đối xứng của $H$ qua các trung điểm của $BC, AC$, biết $A_1(0; -3)$, $B_1(2; 2)$, đường thẳng $BC$ có phương trình $y + 1 = 0$. Viết phương trình đường tròn ngoại tiếp $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-18-truc-tam-h3-h4.svg' | relative_url }}" alt="Hình 3 và Hình 4: Bài toán đảo 1.2 và 1.3">
  <figcaption>Hình 3 (Bài toán đảo 1.2) và Hình 4 (Bài toán đảo 1.3)</figcaption>
</figure>

*Hướng dẫn giải (h.3).* Ta có $B_1 C \perp BC$ (vì $BB_1$ là đường kính của $(C)$) $\Rightarrow B_1 C$ có phương trình $x - 2 = 0 \Rightarrow C(2; -1)$. Đường tròn $(C)$ đi qua $A_1, B_1, C$, tìm được:
$$x^2 + y^2 + 3x - y - 12 = 0.$$

**Bài toán đảo 1.3.** *Cho $\triangle ABC$ có trực tâm $H(2; 2)$; các trung điểm của $BC, AC$ lần lượt là $M(2; 0)$, $N(4; 2)$; đường thẳng $AB$ đi qua điểm $K(2; 3)$. Viết phương trình đường tròn ngoại tiếp $\triangle ABC$.*

*Hướng dẫn giải (h.4).* Gọi $A_1, B_1$ lần lượt là đối xứng của $H$ qua $M, N$ thì $A_1(2; -2)$, $B_1(6; 2)$. Vì $AB \parallel MN$ nên $AB$ có phương trình $x - y + 1 = 0$. Gọi $H_3$ là đối xứng của $H$ qua $AB$, khi đó $HH_3: x + y - 4 = 0$, giao điểm $E$ của $HH_3$ và $AB$ là $E\left(\dfrac{3}{2}; \dfrac{5}{2}\right) \Rightarrow H_3(1; 3)$. Đường tròn $(C)$ đi qua $A_1, B_1, H_3$ có phương trình:
$$x^2 + y^2 - \frac{19}{3}x - \frac{5}{3}y + \frac{4}{3} = 0.$$

## 2. Tìm tọa độ các đỉnh tam giác từ điểm đối xứng của trực tâm

**Bài toán đảo 2.1.** *Cho $\triangle ABC$ có đỉnh $A(2; 4)$. Gọi $H$ là trực tâm $\triangle ABC$, $B_1, C_1$ thứ tự là các điểm đối xứng của $H$ qua các trung điểm các cạnh $AC, AB$. Biết tọa độ $B_1(4; 0)$; $C_1(0; 4)$. Tìm tọa độ các đỉnh $B, C$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-19-truc-tam-h5-h6.svg' | relative_url }}" alt="Hình 5 và Hình 6: Bài toán đảo 2.1 và 2.2">
  <figcaption>Hình 5 (Bài toán đảo 2.1) và Hình 6 (Bài toán đảo 2.2)</figcaption>
</figure>

*Định hướng giải (h.5).* Đường tròn $(C)$ đi qua $A, B_1, C_1$ có phương trình $x^2 + y^2 - 2x - 2y - 8 = 0 \Leftrightarrow (x - 1)^2 + (y - 1)^2 = 10 \Rightarrow$ tâm $I(1; 1)$. Vì $B$ đối xứng với $B_1$ qua $I$ nên $B(-2; 2)$, $C$ đối xứng với $C_1$ qua $I$ nên $C(2; -2)$.

**Bài toán đảo 2.2.** *Cho $\triangle ABC$ có trực tâm $H(1; 1)$. Gọi $M, N$ lần lượt là trung điểm các cạnh $BC, CA$. Cho $M\left(\dfrac{5}{2}; -1\right)$, $N\left(\dfrac{7}{2}; \dfrac{3}{2}\right)$ và đường tròn $(C)$ ngoại tiếp $\triangle ABC$ đi qua $K(-1; 2)$. Tìm tọa độ các đỉnh của $\triangle ABC$.*

*Định hướng giải (h.6).* Đối xứng của $H$ qua $M, N$ lần lượt là $A_1(4; -3)$ và $B_1(6; 2)$. Đường tròn $(C)$ qua $K, A_1, B_1$ có phương trình $x^2 + y^2 - 5x - y - 8 = 0 \Leftrightarrow \left(x - \dfrac{5}{2}\right)^2 + \left(y - \dfrac{1}{2}\right)^2 = \dfrac{58}{4} \Rightarrow$ tâm $I\left(\dfrac{5}{2}; \dfrac{1}{2}\right)$. Suy ra $B(-1; -1)$ (đối xứng $B_1$ qua $I$) và $A(1; 4)$ (đối xứng $A_1$ qua $I$). Đường thẳng $BC \perp AH$ nên $BC: y + 1 = 0$. Giao $BC$ với $(C)$ cho $C(6; -1)$ (loại $C'(-1; -1) \equiv B$).

**Bài toán đảo 2.3.** *Cho $\triangle ABC$ có trực tâm $H(2; -1)$ có đường tròn ngoại tiếp $(C)$. Gọi $H_1, H_2$ là các giao điểm của các đường thẳng $AH, BH$ với $(C)$. Biết $H_1(2; -5)$; $H_2\left(\dfrac{118}{29}; -\dfrac{5}{29}\right)$. Tìm tọa độ các đỉnh của $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-20-truc-tam-h7-h8.svg' | relative_url }}" alt="Hình 7 và Hình 8: Bài toán đảo 2.3 và 3.1">
  <figcaption>Hình 7 (Bài toán đảo 2.3) và Hình 8 (Bài toán đảo 3.1)</figcaption>
</figure>

*Định hướng giải (h.7).* $BC$ là trung trực của $HH_1 \Rightarrow BC: y + 3 = 0$. $AC$ là trung trực của $HH_2 \Rightarrow AC: 5x + 2y - 14 = 0$. Giao $AC$ và $BC$ là $C(4; -3)$. Đường tròn $(C)$ qua $C, H_1, H_2$ có phương trình $x^2 + y^2 - x + 3y - 12 = 0$. Giao $(C)$ với $AC$ cho $A(2; 2)$; giao $(C)$ với $BC$ cho $B(-3; -3)$.

## 3. Một số bài toán đảo sử dụng tính chất phân giác và tiếp tuyến

**Bài toán đảo 3.1.** *Cho $\triangle ABC$ nhọn có đỉnh $A(1; 4)$; $B(1; -3)$ và nội tiếp đường tròn $(C)$. Gọi $H$ là trực tâm $\triangle ABC$; $H_2, H_3$ lần lượt là các điểm đối xứng của $H$ qua các đường thẳng $AC, AB$; biết $H_2 H_3$ có phương trình $3x - 7y - 4 = 0$ và tâm $I$ của $(C)$ thuộc đường thẳng $d: x + y - 3 = 0$.*
1) *Viết phương trình tiếp tuyến của $(C)$ tại $A$.*
2) *Tìm tọa độ các điểm $H_2, H_3$.*
3) *Viết phương trình đường phân giác trong góc $\widehat{H_2 C H_3}$.*

*Định hướng giải (h.8).*
1) Tiếp tuyến $At \parallel H_2 H_3$ nên $At: 3x - 7y + 25 = 0$.
2) $AI \perp At \Rightarrow AI: 7x + 3y - 19 = 0$. Giao $AI$ với $d$ cho tâm $I\left(\dfrac{5}{2}; \dfrac{1}{2}\right)$, do đó $(C): \left(x - \dfrac{5}{2}\right)^2 + \left(y - \dfrac{1}{2}\right)^2 = \dfrac{58}{4}$. Giao $(C)$ với $H_2 H_3$ cho $H_2(6; 2)$ và $H_3(-1; -1)$ (vì $\triangle ABC$ nhọn nên $B$ và $H_2$ nằm khác phía đối với $AI$).
3) Đường phân giác trong $\widehat{H_2 C H_3}$ chính là đường thẳng $AC$; mà $AC \perp BH_2$ nên $AC: x + y - 5 = 0$.

**Bài toán đảo 3.2.** *Cho $\triangle ABC$ nội tiếp đường tròn $(C)$. Gọi $H$ là trực tâm $\triangle ABC$; $N, M$ lần lượt là các điểm đối xứng của $H$ qua đường thẳng $AB, BC$; biết $M$ thuộc đường thẳng $d: 5x + 5y - 16 = 0$, $N(1; -1)$. Cho tiếp tuyến $Bt$ của $(C)$ tại $B$ có phương trình $3x + y + 2 = 0$. Viết phương trình đường tròn $(C)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-21-truc-tam-h9-h10.svg' | relative_url }}" alt="Hình 9 và Hình 10: Bài toán đảo 3.2 và 3.3">
  <figcaption>Hình 9 (Bài toán đảo 3.2) và Hình 10 (Bài toán đảo 3.3)</figcaption>
</figure>

*Định hướng giải (h.9).* Ta có $M, N \in (C)$ và $MN \parallel Bt \Rightarrow MN: 3x + y - 2 = 0$. Giao $d$ và $MN$ cho $M\left(-\dfrac{3}{5}; \dfrac{19}{5}\right)$. Đường thẳng $BI$ là trung trực của $MN$, đi qua trung điểm $K\left(\dfrac{1}{5}; \dfrac{7}{5}\right)$ nên $BI: x - 3y + 4 = 0$. Giao $BI$ và $Bt$ cho $B(-1; 1)$. Lấy $I(3a - 4; a) \in BI$, từ $IB = IN$ suy ra $I(2; 2)$. Vậy $(C): (x - 2)^2 + (y - 2)^2 = 10$.

**Bài toán đảo 3.3.** *Cho $\triangle ABC$ nội tiếp đường tròn $(C)$. Gọi $H$ là trực tâm $\triangle ABC$; $H_2, H_3$ lần lượt là các điểm đối xứng của $H$ qua đường thẳng $AC, AB$. Phân giác trong góc $\widehat{H_2 C H_3}$ là đường thẳng có phương trình $x + y + 2 = 0$. Biết $H_2(1; 3)$; tiếp tuyến của $(C)$ tại $A$ có phương trình $x - 3y + 10 = 0$. Tìm tọa độ các đỉnh $\triangle ABC$.*

*Định hướng giải (h.10).* Phân giác trong $\widehat{H_2 C H_3}$ chính là cạnh $AC \Rightarrow A$ là giao của $AC$ và tiếp tuyến $At \Rightarrow A(-4; 2)$. Đường thẳng $AI \perp At$ có phương trình $3x + y + 10 = 0$. Vì $H_3$ đối xứng với $H_2$ qua $AI$ nên $H_3\left(-\dfrac{43}{5}; -\dfrac{1}{5}\right)$. Đường tròn $(C)$ qua $A, H_2, H_3$ có phương trình:
$$\left(x - \frac{5}{2}\right)^2 + \left(y + \frac{35}{2}\right)^2 = \frac{845}{2}.$$
Giao $(C)$ với $AC: x + y + 2 = 0$ cho $C(22; -24)$. Đường thẳng $BH_2 \perp AC$ có phương trình $x - y + 2 = 0$, giao với $(C)$ cho $B(-18; -16)$.

## Bài tập

1. Cho $\triangle ABC$ nhọn có trực tâm $H$. Đường thẳng $BC$ có phương trình $y + 1 = 0$. Gọi $A_1, B_1$ lần lượt là các điểm đối xứng của $H$ qua các trung điểm của các cạnh $BC, AC$. Biết $A_1(0; -3)$, $B_1(2; 2)$, viết phương trình cạnh $AC$.
2. Cho $\triangle ABC$ có trực tâm $H(-1; 2)$ nội tiếp đường tròn $(C)$. Cho trung điểm của $BC$ là $M\left(\dfrac{1}{2}; -1\right)$. Gọi $H_2$ là giao điểm của đường thẳng $BH$ với $(C)$, phương trình $AH_2$ là $y - 4 = 0$. Tìm tọa độ các đỉnh $\triangle ABC$ biết $B$ có hoành độ âm.
3. Cho $\triangle ABC$ nội tiếp đường tròn $(C)$. Gọi $H$ là trực tâm $\triangle ABC$; $H_2$ là điểm đối xứng của $H$ qua đường thẳng $AC$. Biết $H(-2; 1)$; $H_2(1; 4)$ và tiếp tuyến $Ct$ của $(C)$ tại $C$ có phương trình $7x - 3y - 24 = 0$. Tìm tọa độ các đỉnh của $\triangle ABC$.
