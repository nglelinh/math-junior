---
layout: thtt_article
title: "Khai thác sâu một bài toán thi đại học"
slug: "04-khai-thac-sau-mot-bai-toan-thi-dai-hoc"
section: "Diễn đàn dạy học toán"
author: "Lý Chí Hưởng (Trường THPT Dương Quảng Hàm, Văn Giang, Hưng Yên)"
issue: 562
month: 4
year: 2024
magazine_pages: "13–16"
pages: "13–16"
lang: vi
permalink: /thtt/562/04-khai-thac-sau-mot-bai-toan-thi-dai-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Chương trình giáo dục phổ thông 2018 môn Toán nhấn mạnh phát triển năng lực tư duy sáng tạo toán học cho học sinh. Trong bài viết này, chúng tôi khai thác một bài toán thi tuyển sinh đại học (khối B năm 2007) qua nhiều cách giải khác nhau và mở rộng thành lớp bài toán phong phú.

## Bài toán 1

*Trong mặt phẳng tọa độ $Oxy$ cho hai đường thẳng $d: x + y - 2 = 0$, $d': x + y - 8 = 0$ và điểm $A(2; 2)$. Tìm trên $d$ điểm $B$ và trên $d'$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-1.svg' | relative_url }}" alt="Minh họa Bài toán 1: Tam giác ABC vuông cân tại A">
</figure>

**Cách 1.** Gọi $B(b; 2 - b) \in d$ và $C(c; 8 - c) \in d'$. Điều kiện $AB = AC$ và $\overrightarrow{AB}\cdot\overrightarrow{AC} = 0$ dẫn tới hệ:
$$\begin{cases} (b - 2)^2 + b^2 = (c - 2)^2 + (6 - c)^2 \\ (b - 2)(c - 2) - b(6 - c) = 0 \end{cases} \Leftrightarrow \begin{cases} (b - 1)^2 - (c - 4)^2 = 3 \\ bc - 4b - c + 2 = 0. \end{cases}$$

- *Hướng 1 (Đặt ẩn phụ):* Đặt $x = b - 1, y = c - 4$, hệ trở thành $\begin{cases} x^2 - y^2 = 3 \\ xy = 2. \end{cases}$
- *Hướng 2 (Số phức):* Ghép phần thực và phần ảo thu được $(b + ci)^2 - 2(1 + 4i)(b + ci) - 18 + 4i = 0 \Leftrightarrow b + ci = 3 + 5i$ hoặc $b + ci = -1 + 3i$.

Ta được $(B, C) = (3; -1), (5; 3)$ hoặc $B(-1; 3), C(3; 5)$.

**Cách 2 (Hình chiếu trên $d, d'$).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-2.svg' | relative_url }}" alt="Cách 2: Hạ hình chiếu H, K từ A xuống d và d'">
</figure>

Gọi $H(1; 1)$ và $K(4; 4)$ là hình chiếu của $A$ trên $d, d'$ (giao điểm với đường thẳng $x - y = 0$). Do $\triangle AHB = \triangle CKA$ nên $AK = BH$ và $CK = AH$, suy ra:
$$\begin{cases} (b - 1)^2 = 4 \\ (c - 4)^2 = 1. \end{cases}$$
Giải và thử lại thu được kết quả như trên.

**Cách 3 (Phép quay tâm $A$, góc $\pm 90^\circ$).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-3.svg' | relative_url }}" alt="Cách 3: Phép quay tâm A góc 90 độ biến d' thành d''">
</figure>

Dựng $d''$ là ảnh của $d'$ qua phép quay tâm $A$ góc $\pm 90^\circ$, tức $d'' \perp d'$ và tiếp xúc với đường tròn tâm $A$ bán kính $R = d(A, d') = 2\sqrt{2}$. Phương trình $d''$ có dạng $x - y + c = 0$ với $\dfrac{\lvert 2 - 2 + c \rvert}{\sqrt{2} } = 2\sqrt{2} \Leftrightarrow c = \pm 4$.
- Với $d'': x - y + 4 = 0$: $B = d \cap d'' = (-1; 3) \Rightarrow C(3; 5)$.
- Với $d'': x - y - 4 = 0$: $B = d \cap d'' = (3; -1) \Rightarrow C(5; 3)$.

**Cách 4 (Kẻ đường thẳng song song trục hoành qua $A$).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-4.svg' | relative_url }}" alt="Cách 4: Chiếu B, C lên đường thẳng y = 2 qua A">
</figure>

Qua $A$ kẻ đường thẳng $y = 2 \parallel Ox$. Gọi $H(b; 2), K(c; 2)$ là hình chiếu của $B, C$ trên đường thẳng $y = 2$. Khi đó $\triangle AHB = \triangle CKA$, suy ra:
$$\begin{cases} AK = BH \\ CK = AH \end{cases} \Leftrightarrow \begin{cases} (c - 2)^2 = b^2 \\ (c - 6)^2 = (b - 2)^2. \end{cases}$$
Hệ dễ dàng giải ra và thử lại. Đặc biệt, cách 4 vẫn áp dụng hiệu quả khi $d, d'$ cắt nhau hoặc là đường cong!

## Bài toán 2

*Trong mặt phẳng tọa độ $Oxy$ cho đường thẳng $d: x - y = 0$ và điểm $A(2; 1)$. Tìm trên $d$ điểm $B$ và trên trục hoành điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-5.svg' | relative_url }}" alt="Minh họa Bài toán 2: Chiếu B, C lên đường thẳng y = 1 qua A">
</figure>

*Lời giải (theo Cách 4).* Qua $A$ kẻ đường thẳng $y = 1 \parallel Ox$. Gọi $H(b; 1), K(c; 1)$ là hình chiếu của $B(b; b)$ và $C(c; 0)$ lên $y = 1$. Từ $\triangle AHB = \triangle CKA$ ta có:
$$\begin{cases} AK = BH \\ CK = AH \end{cases} \Leftrightarrow \begin{cases} (c - 2)^2 = (b - 1)^2 \\ 1 = (b - 2)^2. \end{cases}$$
Giải hệ này và thử lại điều kiện vuông góc tìm được ngay $(B, C)$.

## Bài toán 3

*Cho điểm $A(2; 1)$, tìm trên hai nhánh đồ thị hàm số $y = \dfrac{2x + 1}{x - 1}$ các điểm $B, C$ sao cho tam giác $ABC$ vuông cân tại $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-6.svg' | relative_url }}" alt="Minh họa Bài toán 3: Tam giác ABC vuông cân tại A trên đồ thị hàm phân thức">
</figure>

*Lời giải.* Qua $A$ kẻ đường thẳng $y = 1 \parallel Ox$. Gọi $H(b; 1), K(c; 1)$ là hình chiếu của $B\left(b; \dfrac{2b + 1}{b - 1}\right)$ và $C\left(c; \dfrac{2c + 1}{c - 1}\right)$ trên $y = 1$. Từ $\triangle AHB = \triangle CKA$ ta có:
$$\begin{cases} (c - 2)^2 = \left(\dfrac{b + 2}{b - 1}\right)^2 \\[6pt] \left(\dfrac{c + 2}{c - 1}\right)^2 = (b - 2)^2. \end{cases}$$
Giải hệ với điều kiện $b > 1, c < 1$ tìm được hai điểm là $(2; 5)$ và $(-2; 1)$.

## Bài tập tham khảo

1. Cho $d: x + y + 1 = 0$, $d': x + y + 5 = 0$, $A(1; 1)$. Tìm $B \in d, C \in d'$ để $\triangle ABC$ vuông cân tại $A$.
2. Cho $d: 2x + y + 1 = 0$, $d': 2x + y + 5 = 0$, $A(2; 1)$. Tìm $B \in d, C \in d'$ để $\triangle ABC$ vuông cân tại $A$.
3. Cho $d: x + y + 1 = 0$, $d': x + y + 5 = 0$, $A(2; 3)$. Tìm $B \in d, C \in d'$ để $\triangle ABC$ đều.
4. Cho $d: 2x + y + 1 = 0$, $d': x + y + 5 = 0$, $A(1; 2)$. Tìm $B \in d, C \in d'$ để $\triangle ABC$ vuông cân tại $A$.
5. Cho $d: x + y + 1 = 0$, $d': x - 2y + 5 = 0$, $A(3; 1)$. Tìm $B \in d, C \in d'$ để $\triangle ABC$ vuông cân tại $A$.
6. Cho $(H): y = \dfrac{x - 1}{x + 1}$, $d: x + y - 5 = 0$, $A(2; 2)$. Tìm $B \in d, C \in (H)$ để $\triangle ABC$ vuông cân tại $A$.
7. Cho $(H): y = \dfrac{2x - 1}{x + 1}$, $d: x + y - 5 = 0$, $A(2; 1)$. Tìm $B \in d, C \in (H)$ để $\triangle ABC$ vuông cân tại $A$.
8. Cho $(H): y = \dfrac{2x - 1}{x - 1}$, $d: x - y + 1 = 0$, $A(2; 1)$. Tìm $B \in d, C \in (H)$ để $\triangle ABC$ vuông cân tại $A$.
9. Cho $(H): y = \dfrac{x - 1}{x + 1}$, $d: x + y - 5 = 0$, $A(2; 2)$. Tìm $B \in d, C \in (H)$ để $\triangle ABC$ vuông cân tại $A$.
10. Cho $d: 2x + y - 1 = 0$, parabol $(P): y = x^2$, $A(1; 2)$. Tìm $B \in d, C \in (P)$ để $\triangle ABC$ vuông cân tại $A$.
