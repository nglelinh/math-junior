---
layout: thtt_article
title: "Xác định các yếu tố của tam giác trong mặt phẳng tọa độ"
slug: "06-xac-dinh-cac-yeu-to-cua-tam-giac-trong-mat-phang-toa-do"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Phan Cung Đức (GV khối THPT chuyên, ĐHKHTN, ĐHQG Hà Nội)"
issue: 392
month: "02"
year: 2010
magazine_pages: "6–7, 10"
pages: "6–7, 10"
lang: vi
permalink: /thtt/392/06-xac-dinh-cac-yeu-to-cua-tam-giac-trong-mat-phang-toa-do/
---

Trong đề thi tuyển sinh vào các trường Đại học và Cao đẳng hiện nay luôn có một câu hình học trong mặt phẳng tọa độ. Một dạng bài thường gặp là tính tọa độ các đỉnh, viết phương trình các đường thẳng hoặc đường cong có liên quan đến một tam giác được xác định theo ba điều kiện cho trước. Chúng ta bắt đầu từ một thí dụ đơn giản. Sau đó thay đổi các giả thiết và kết luận, tạo ra các tình huống khác nhau để thu được nhiều dạng bài tập mới khó hơn, thích hợp với một đề thi.

### Thí dụ 1

*Trong mặt phẳng tọa độ $Oxy$ cho tam giác $ABC$ có $A(4; -1)$, $B(1; 5)$, $C(-4; -5)$. Viết phương trình các đường thẳng sau:*

1. *Đường cao $AD$ ($D \in BC$).*
2. *Các đường trung tuyến $BB_1, CC_1$ ($B_1 \in AC, C_1 \in AB$).*
3. *Các đường phân giác $BB_2, CC_2$ ($B_2 \in AC, C_2 \in AB$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/06-hinh-1.svg' | relative_url }}" alt="Tam giác ABC với đường cao AD, trung tuyến BB1, CC1 và phân giác BB2">
  <figcaption>Minh họa tam giác $ABC$ trong Thí dụ 1</figcaption>
</figure>

**Lời giải.**

1. Vì $AD$ đi qua $A(4; -1)$, vuông góc với $\overrightarrow{BC} = (-5; -10)$ nên có vectơ pháp tuyến $\vec{n} = (1; 2)$. Do đó PT $AD : x + 2y - 2 = 0$.
2. Do $B_1$ là trung điểm cạnh $AC$ nên $B_1(0; -3)$. Suy ra PT $BB_1 : 8x - y - 3 = 0$. Tương tự $C_1\left(\dfrac{5}{2}; 2\right)$ và PT $CC_1 : 14x - 13y - 9 = 0$.
3. Ta viết PT các đường phân giác bằng cách tính tọa độ các điểm $B_2, C_2$. Ta luôn có $\dfrac{B_2 A}{B_2 C} = \dfrac{BA}{BC} = \dfrac{3}{5}$ (với $BA = 3\sqrt{5}$, $BC = 5\sqrt{5}$, nên $\overrightarrow{AB_2} = \dfrac{3}{8}\overrightarrow{AC}$). Giả sử $B_2(x; y)$, lúc đó ta có hệ PT:

$$\begin{cases} x - 4 = -3 \\ y + 1 = -\dfrac{3}{2} \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = -\dfrac{5}{2} \end{cases} \Rightarrow B_2\left(1; -\frac{5}{2}\right).$$

Vậy PT đường $BB_2$ là $x - 1 = 0$. Tương tự vì $\overrightarrow{AC_2} = \dfrac{4}{9}\overrightarrow{AB} \Rightarrow C_2\left(\dfrac{8}{3}; \dfrac{5}{3}\right)$. Suy ra PT đường $CC_2 : x - y - 1 = 0$. $\blacksquare$

### Thí dụ 2

*Trên mặt phẳng tọa độ $Oxy$ cho tam giác $ABC$ có $A(4; -1)$ và phương trình hai đường trung tuyến $BB_1 : 8x - y - 3 = 0$, $CC_1 : 14x - 13y - 9 = 0$. Tính tọa độ các đỉnh $B, C$.*

**Lời giải.** Để chuẩn bị cho các thí dụ được phát triển ở phần sau, chúng tôi trình bày hai cách giải của thí dụ này.

**Cách 1** *(Có sử dụng trọng tâm $G$ của $\triangle ABC$)*. Đặt $G(x; y)$ thì:

$$\begin{cases} 8x - y = 3 \\ 14x - 13y = 9 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{1}{3} \\ y = -\dfrac{1}{3} \end{cases} \Rightarrow G\left(\frac{1}{3}; -\frac{1}{3}\right).$$

Gọi $A'$ là điểm đối xứng của $A$ qua $G$ thì dễ dàng tính được $A'\left(-\dfrac{10}{3}; \dfrac{1}{3}\right)$. Khi đó $A'B \parallel CC_1$ nên PT $A'B$ là $14x - 13y + 51 = 0$. Giả sử $B(x; y)$ ta có hệ PT:

$$\begin{cases} 8x - y = 3 \\ 14x - 13y = -51 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 5 \end{cases} \Rightarrow B(1; 5).$$

Tương tự từ $A'C \parallel BB_1$ tính được $C(-4; -5)$.

**Cách 2.** Đặt $B(x; y)$ và $C_1(x_1; y_1)$ thì $8x - y - 3 = 0$ và $14x_1 - 13y_1 - 9 = 0$. Vì $C_1$ là trung điểm cạnh $AB$ nên $x + 4 = 2x_1$, $y - 1 = 2y_1$. Tọa độ $B$ là nghiệm của hệ PT:

$$\begin{cases} 8x - y = 3 \\ 14x - 13y = -51 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 5 \end{cases} \Rightarrow B(1; 5).$$

Tính toán tương tự ta thu được $C(-4; -5)$. $\blacksquare$

### Thí dụ 3

*Trên mặt phẳng tọa độ $Oxy$ cho $\triangle ABC$ có $A(4; -1)$ và phương trình hai đường phân giác $BB_2 : x - 1 = 0$, $CC_2 : x - y - 1 = 0$. Tính tọa độ các đỉnh $B, C$.*

**Lời giải.** Theo tính chất của đường phân giác, các điểm đối xứng của $A$ qua $BB_2$ và $CC_2$ đều thuộc $BC$. Gọi $D_1$ là điểm đối xứng của $A$ qua $CC_2$ thì đường thẳng $AD_1$ qua $A(4; -1)$ và vuông góc với $CC_2$ nên có vectơ pháp tuyến $\vec{n} = (1; 1)$. Vậy PT $AD_1 : x + y - 3 = 0$. Nếu $AD_1$ cắt $CC_2$ tại $H_1$ thì tọa độ $H_1$ là nghiệm của hệ PT $\begin{cases} x - y = 1 \\ x + y = 3 \end{cases} \Rightarrow H_1(2; 1)$. Vì $H_1$ là trung điểm $AD_1$ nên $D_1(0; 3)$.

Tương tự nếu $D_2(x; y)$ là điểm đối xứng của $A$ qua $BB_2$ thì $D_2(-2; -1)$. Suy ra PT đường $BC$ là PT đường $D_1 D_2$: $\dfrac{x - 0}{-2} = \dfrac{y - 3}{-1 - 3} \Leftrightarrow 2x - y + 3 = 0$.

Tọa độ của $B$ là nghiệm của hệ PT $\begin{cases} x - 1 = 0 \\ 2x - y = -3 \end{cases} \Rightarrow B(1; 5)$. Tọa độ $C$ là nghiệm của hệ PT $\begin{cases} x - y = 1 \\ 2x - y = -3 \end{cases} \Rightarrow C(-4; -5)$. $\blacksquare$

### Thí dụ 4

*Trên mặt phẳng tọa độ $Oxy$ cho $\triangle ABC$ có $C(-4; -5)$ và phương trình đường cao $AD : x + 2y - 2 = 0$, đường trung tuyến $BB_1 : 8x - y - 3 = 0$. Tính tọa độ các đỉnh $A, B$.*

**Lời giải.** Đường thẳng $CB$ qua $C(-4; -5)$ và vuông góc với $AD$ nên có vectơ pháp tuyến $\vec{n} = (2; -1) \Rightarrow$ PT $CB : 2x - y + 3 = 0$. Tọa độ $B$ là nghiệm của hệ PT $\begin{cases} 2x - y = -3 \\ 8x - y = 3 \end{cases} \Rightarrow B(1; 5)$.

Giả sử $A(x; y)$ và $B_1(x_1; y_1)$ thì $x + 2y - 2 = 0$ và $8x_1 - y_1 - 3 = 0$. Mặt khác $x - 4 = 2x_1$, $y - 5 = 2y_1 \Rightarrow 8x - y - 33 = 0$. Tọa độ $A$ là nghiệm của hệ PT $\begin{cases} x + 2y = 2 \\ 8x - y = 33 \end{cases} \Rightarrow A(4; -1)$. $\blacksquare$

### Thí dụ 5

*Trên mặt phẳng tọa độ $Oxy$ cho $\triangle ABC$ có $B(1; 5)$ và phương trình đường cao $AD : x + 2y - 2 = 0$, đường phân giác $CC_2 : x - y - 1 = 0$. Tính tọa độ các đỉnh $A, C$.*

**Lời giải.** Vì $BC$ qua $B(1; 5)$ và vuông góc với $AD$ nên có vectơ pháp tuyến $\vec{n} = (2; -1) \Rightarrow$ PT $BC : 2x - y + 3 = 0$. Vậy tọa độ $C$ là nghiệm của hệ PT $\begin{cases} x - y = 1 \\ 2x - y = -3 \end{cases} \Rightarrow C(-4; -5)$.

Gọi $B'$ là điểm đối xứng của $B$ qua $CC_2$ thì $BB'$ có vectơ pháp tuyến là $\vec{m} = (1; 1)$ nên PT $BB'$ là $x + y - 6 = 0$. Nếu $BB'$ cắt $CC_2$ tại $K(x; y)$ thì $\begin{cases} x + y = 6 \\ x - y = 1 \end{cases} \Rightarrow K\left(\dfrac{7}{2}; \dfrac{5}{2}\right) \Rightarrow B'(6; 0)$. Do đó PT đường $AC$ là PT $B'C : x - 2y - 6 = 0$. Tọa độ $A$ là nghiệm của hệ $\begin{cases} x + 2y = 2 \\ x - 2y = 6 \end{cases} \Rightarrow A(4; -1)$. $\blacksquare$

### Thí dụ 6

*Trên mặt phẳng tọa độ $Oxy$ cho $\triangle ABC$ có $A(4; -1)$ và phương trình đường trung tuyến $BB_1 : 8x - y - 3 = 0$, phương trình đường phân giác $CC_2 : x - y - 1 = 0$. Tính tọa độ các đỉnh $B, C$.*

**Lời giải.** Theo Thí dụ 2, nếu cho $A$ và trung tuyến $BB_1$ ta tính được $C(-4; -5)$. Theo Thí dụ 3, cho $A$ và phân giác $CC_2$ tính được $B(1; 5)$. $\blacksquare$

### Thí dụ 7

*Trên mặt phẳng tọa độ $Oxy$ cho $\triangle ABC$ có $A(4; -1)$ và phương trình trung tuyến $BB_1 : 8x - y - 3 = 0$, phương trình đường phân giác $BB_2 : x - 1 = 0$. Tính tọa độ các đỉnh $B, C$.*

**Lời giải.** Tọa độ $B$ là nghiệm của hệ PT $\begin{cases} x - 1 = 0 \\ 8x - y - 3 = 0 \end{cases} \Rightarrow B(1; 5)$.

Theo Thí dụ 3, $D_2(-2; -1)$ là điểm đối xứng của $A$ qua $BB_2$ nên PT đường $BC : 2x - y + 3 = 0$. Gọi $C(x; y)$ và $B_1(x_1; y_1)$ thì $2x - y + 3 = 0$ và $8x_1 - y_1 - 3 = 0$. Mặt khác $x + 4 = 2x_1$, $y - 1 = 2y_1$ nên $8x - y + 27 = 0$. Tọa độ $C$ là nghiệm của hệ $\begin{cases} 2x - y = -3 \\ 8x - y = -27 \end{cases} \Rightarrow C(-4; -5)$. $\blacksquare$

### Thí dụ 8

*Trên mặt phẳng tọa độ $Oxy$ cho $\triangle ABC$ có $B(1; 5)$ và phương trình đường cao $AD : x + 2y - 2 = 0$, đường trung tuyến $AA_1 : 2x + 11y + 3 = 0$. Tính tọa độ các đỉnh $A, C$.*

**Lời giải.** Tọa độ $A$ là nghiệm của hệ PT $\begin{cases} x + 2y = 2 \\ 2x + 11y = -3 \end{cases} \Rightarrow A(4; -1)$.

Đường thẳng $BC$ theo Thí dụ 5 có phương trình $2x - y + 3 = 0$. Tọa độ điểm $A_1$ (trung điểm đoạn $BC$) là nghiệm của hệ PT $\begin{cases} 2x - y = -3 \\ 2x + 11y = -3 \end{cases} \Rightarrow A_1\left(-\dfrac{3}{2}; 0\right) \Rightarrow C(-4; -5)$. $\blacksquare$

### Bài tập

1. Trong mặt phẳng tọa độ $Oxy$, lập phương trình các cạnh của tam giác $ABC$ biết $A(1; 3)$ và hai đường trung tuyến lần lượt có phương trình $x - 2y + 1 = 0$; $y - 1 = 0$.
2. Cho tam giác $ABC$ có đỉnh $A(2; 2)$ và hai đường cao lần lượt có phương trình $9x - 3y - 4 = 0$; $x + y - 2 = 0$. Lập phương trình các cạnh của tam giác đó.
3. Lập phương trình cạnh $BC$ của tam giác $ABC$ biết $A(2; -1)$ và các đường phân giác trong của các góc $B$ và $C$ lần lượt có phương trình $x - 2y + 1 = 0$; $x + y + 3 = 0$.
