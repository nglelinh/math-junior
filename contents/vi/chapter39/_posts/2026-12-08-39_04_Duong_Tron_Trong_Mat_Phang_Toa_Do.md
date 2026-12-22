---
layout: post
title: "Phương trình đường tròn trong mặt phẳng toạ độ"
chapter: '39'
order: 4
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Phương trình chính tắc và phương trình khai triển của đường tròn tâm I(a; b) bán kính R, cùng cách viết phương trình tiếp tuyến."
---

Định nghĩa đường tròn tâm $I(a; b)$ bán kính $R$ là tập hợp các điểm $M(x; y)$ sao cho $IM = R$. Viết khoảng cách $IM = \sqrt{(x - a)^2 + (y - b)^2} = R$ rồi bình phương hai vế, ta có ngay **phương trình đường tròn** — công cụ đại số giúp giải gọn mọi bài toán về đường tròn và tiếp tuyến trên mặt phẳng $Oxy$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết phương trình đường tròn khi biết tâm $I(a; b)$ và bán kính $R$, hoặc biết đường kính $AB$, hoặc tiếp xúc một đường thẳng;
- nhận dạng điều kiện $a^2 + b^2 - c > 0$ và tìm tâm, bán kính từ phương trình khai triển $x^2 + y^2 - 2ax - 2by + c = 0$;
- viết **phương trình tiếp tuyến** của đường tròn tại một điểm $M_0$ cho trước hoặc thoả mãn điều kiện song song/vuông góc với đường thẳng khác.

</div>

## Bài toán mở đầu

Một trạm phát sóng di động đặt tại vị trí $I(1; 2)$ trên bản đồ toạ độ $Oxy$, phát sóng phủ kín một vùng hình tròn vừa chạm sát tới tuyến đường thẳng $\Delta: 3x - 4y + 15 = 0$ (đơn vị km). Để vẽ chính xác ranh giới vùng phủ sóng trên phần mềm bản đồ số, kĩ sư cần biểu diễn đường tròn đó bằng một phương trình đại số theo $x$ và $y$.

Làm sao biến tính chất "cách đều tâm $I$ một khoảng $R$" thành phương trình, và làm sao tìm bán kính $R$ khi chỉ biết đường tròn chạm sát đường thẳng $\Delta$?

**Câu hỏi:** Phương trình đường tròn có những dạng nào, điều kiện nào để một phương trình bậc hai thực sự là đường tròn, và tiếp tuyến tại một điểm được viết ra sao?

## Trực giác và Khám phá

Mọi điểm $M(x; y)$ nằm trên đường tròn tâm $I(a; b)$ bán kính $R$ đều có khoảng cách tới $I$ bằng đúng $R$:

$$IM = R \iff \sqrt{(x - a)^2 + (y - b)^2} = R \iff (x - a)^2 + (y - b)^2 = R^2.$$

Nếu bung hết bình phương ở vế trái ra, ta thu được $x^2 + y^2 - 2ax - 2by + (a^2 + b^2 - R^2) = 0$. Đặt $c = a^2 + b^2 - R^2$, phương trình mang dáng vẻ gọn nhẹ $x^2 + y^2 - 2ax - 2by + c = 0$. Nhưng hãy cẩn thận: khi thu gọn ngược lại thành $(x - a)^2 + (y - b)^2 = a^2 + b^2 - c$, vế phải chính là $R^2$ nên **bắt buộc phải dương** ($a^2 + b^2 - c > 0$)! Nếu vế phải âm, phương trình vô nghiệm và chẳng vẽ được điểm nào cả.

Còn về **tiếp tuyến** tại điểm $M_0(x_0; y_0)$ nằm trên đường tròn $(C)$: vì tiếp tuyến luôn vuông góc với bán kính $IM_0$ tại tiếp điểm $M_0$, nên bản thân vector bán kính $\overrightarrow{IM_0} = (x_0 - a; y_0 - b)$ chính là **vector pháp tuyến** của tiếp tuyến!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phương trình đường tròn).**

1. **Dạng chính tắc:** Đường tròn tâm $I(a; b)$, bán kính $R$ ($R > 0$) có phương trình:
   $$(x - a)^2 + (y - b)^2 = R^2.$$
2. **Dạng khai triển:** Phương trình $x^2 + y^2 - 2ax - 2by + c = 0$ là phương trình của một đường tròn khi và chỉ khi **$a^2 + b^2 - c > 0$**. Khi đó, đường tròn có tâm $I(a; b)$ và bán kính $R = \sqrt{a^2 + b^2 - c}$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter39/39_04_duong_tron_oxy.svg' | relative_url }}" alt="Đường tròn tâm I(a; b) bán kính R trong Oxy" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Phương trình tiếp tuyến của đường tròn).**

- **Tiếp tuyến tại điểm $M_0(x_0; y_0) \in (C)$:** Đi qua $M_0(x_0; y_0)$ và nhận $\overrightarrow{IM_0} = (x_0 - a; y_0 - b)$ làm VTPT:
  $$(x_0 - a)(x - x_0) + (y_0 - b)(y - y_0) = 0.$$
- **Điều kiện tiếp xúc tổng quát:** Đường thẳng $\Delta$ tiếp xúc với đường tròn $(C)$ tâm $I$, bán kính $R$ khi và chỉ khi $d(I, \Delta) = R$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Ba lỗi sai kinh điển khi làm bài đường tròn!**

1. **Quên đổi dấu hoặc quên chia $-2$ khi đọc tâm:** Từ $x^2 + y^2 + 6x - 8y = 0$, phải lấy hệ số của $x$ và $y$ **chia cho $-2$** để ra $a = -3, b = 4$, tức tâm $I(-3; 4)$ (nhiều bạn nhầm thành $(3; -4)$ hoặc $(-6; 8)$).
2. **Quên chia hệ số của $x^2$ và $y^2$ về $1$:** Nếu gặp $2x^2 + 2y^2 - 4x + 8y - 6 = 0$, phải **chia hai vế cho $2$** thành $x^2 + y^2 - 2x + 4y - 3 = 0$ rồi mới áp dụng công thức tìm $a, b, c$!
3. **Quên kiểm tra $M_0$ có nằm trên $(C)$ không trước khi viết tiếp tuyến:** Công thức $(x_0 - a)(x - x_0) + (y_0 - b)(y - y_0) = 0$ chỉ dùng được khi $M_0 \in (C)$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm tâm, bán kính và viết tiếp tuyến tại một điểm).** Tìm tâm và bán kính của đường tròn $(C): x^2 + y^2 - 4x + 6y - 3 = 0$, rồi viết phương trình tiếp tuyến của $(C)$ tại điểm $M(2; 1)$.

**Lời giải.**
- Chia hệ số trước $x, y$ cho $-2$: $a = \dfrac{-4}{-2} = 2$, $b = \dfrac{6}{-2} = -3$, và $c = -3$.
- Kiểm tra $a^2 + b^2 - c = 2^2 + (-3)^2 - (-3) = 4 + 9 + 3 = 16 > 0$.
  Vậy $(C)$ có tâm $I(2; -3)$ và bán kính $R = \sqrt{16} = 4$.
- Kiểm tra $M(2; 1)$: $(2 - 2)^2 + (1 + 3)^2 = 0 + 16 = 16 = R^2 \implies M(2; 1) \in (C)$.
- Tiếp tuyến tại $M(2; 1)$ nhận $\overrightarrow{IM} = (2 - 2;\; 1 - (-3)) = (0; 4)$ làm VTPT, nên có phương trình:
  $$0(x - 2) + 4(y - 1) = 0 \iff y - 1 = 0 \quad (\text{hay } y = 1).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm tra điều kiện tồn tại đường tròn).** Trong hai phương trình sau, phương trình nào là phương trình đường tròn? Nếu là đường tròn, hãy tìm tâm và bán kính.
1. $x^2 + y^2 - 6x + 2y + 1 = 0$;
2. $x^2 + y^2 - 2x + 4y + 8 = 0$.

**Lời giải.**
1. Ta có $a = 3$, $b = -1$, $c = 1$. Xét $a^2 + b^2 - c = 3^2 + (-1)^2 - 1 = 9 > 0$.
   Đây là phương trình đường tròn tâm $I(3; -1)$, bán kính $R = \sqrt{9} = 3$.
2. Ta có $a = 1$, $b = -2$, $c = 8$. Xét $a^2 + b^2 - c = 1^2 + (-2)^2 - 8 = -3 < 0$.
   Vì $a^2 + b^2 - c < 0$ nên đây **không phải** là phương trình đường tròn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đường tròn nhận $AB$ làm đường kính).** Viết phương trình đường tròn $(C)$ nhận đoạn thẳng $AB$ làm đường kính với $A(-1; 3)$ và $B(5; -5)$.

**Lời giải.**
- Tâm $I$ của đường tròn là trung điểm của đường kính $AB$:
  $$I\left(\frac{-1 + 5}{2};\; \frac{3 + (-5)}{2}\right) = (2; -1).$$
- Bán kính $R = IA = \sqrt{(2 - (-1))^2 + (-1 - 3)^2} = \sqrt{3^2 + (-4)^2} = 5$.
- Phương trình đường tròn $(C)$ là:
  $$(x - 2)^2 + (y + 1)^2 = 25.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Viết phương trình tiếp tuyến song song với một đường thẳng).** Cho đường tròn $(C): (x - 1)^2 + (y + 2)^2 = 25$. Viết phương trình tiếp tuyến $\Delta$ của $(C)$ biết $\Delta$ song song với đường thẳng $d: 3x + 4y - 1 = 0$.

**Lời giải.**
- Đường tròn $(C)$ có tâm $I(1; -2)$ và bán kính $R = 5$.
- Vì $\Delta \parallel d$ nên $\Delta$ có dạng $3x + 4y + c = 0$ (với $c \ne -1$).
- Đường thẳng $\Delta$ tiếp xúc với $(C)$ khi và chỉ khi $d(I, \Delta) = R$:
  $$\frac{\lvert 3 \cdot 1 + 4 \cdot (-2) + c \rvert}{\sqrt{3^2 + 4^2}} = 5 \iff \frac{\lvert c - 5 \rvert}{5} = 5 \iff \lvert c - 5 \rvert = 25.$$
- Suy ra $c - 5 = 25 \implies c = 30$ hoặc $c - 5 = -25 \implies c = -20$ (cả hai đều khác $-1$, nhận).
- Vậy có hai tiếp tuyến thoả mãn: $\Delta_1: 3x + 4y + 30 = 0$ và $\Delta_2: 3x + 4y - 20 = 0$.
</div>

## Ứng dụng

- **Vùng phủ sóng viễn thông và ra-đa:** Như bài toán mở đầu, trạm thu phát sóng hoặc ra-đa đặt tại $(a; b)$ với tầm phủ $R$ được mô hình hoá bằng đường tròn $(x - a)^2 + (y - b)^2 = R^2$. Bất kì thiết bị nào ở toạ độ $(x_0; y_0)$ có $(x_0 - a)^2 + (y_0 - b)^2 \le R^2$ đều nằm trong vùng phủ sóng.
- **Gia công chi tiết tròn và quỹ đạo cánh tay rô-bốt:** Máy cắt CNC dùng phương trình đường tròn để nội suy cung tròn chính xác từng milimét; còn thanh trượt tiếp tuyến tại $M_0$ giúp xác định hướng văng ra của vật chuyển động tròn khi đứt dây (theo phương tiếp tuyến vuông góc với bán kính).
- **Xử lí ảnh (Nhận dạng hình tròn):** Thuật toán biến đổi Hough tìm các đường tròn trong ảnh chụp y tế hay biển báo giao thông dựa trực tiếp trên bộ ba tham số $(a, b, R)$ của phương trình $(x - a)^2 + (y - b)^2 = R^2$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Tìm tâm $I$ và bán kính $R$ của đường tròn $(C): x^2 + y^2 - 8x + 10y + 16 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

- Chia hệ số trước $x, y$ cho $-2$: $a = 4$, $b = -5$, $c = 16$.
- Tâm $I(4; -5)$, bán kính $R = \sqrt{4^2 + (-5)^2 - 16} = \sqrt{16 + 25 - 16} = \sqrt{25} = 5$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa đường tròn ngoại tiếp tam giác vuông ABC]({{ site.baseurl }}/public/images/chapter39/ex_39_04_circumcircle_right.svg)

Tìm tất cả các giá trị nguyên của tham số $m$ sao cho phương trình $x^2 + y^2 - 2mx + 4y + 5m = 0$ là phương trình của một đường tròn.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $a = m$, $b = -2$, $c = 5m$. Điều kiện để là phương trình đường tròn là:
$$a^2 + b^2 - c > 0 \iff m^2 + (-2)^2 - 5m > 0 \iff m^2 - 5m + 4 > 0 \iff (m - 1)(m - 4) > 0.$$
Suy ra $m < 1$ hoặc $m > 4$. Vì $m \in \mathbb{Z}$ nên $m \in \mathbb{Z} \setminus \{1, 2, 3, 4\}$.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa khoảng cách ngắn nhất và dài nhất tới đường tròn]({{ site.baseurl }}/public/images/chapter39/ex_39_04_min_max_dist.svg)

Viết phương trình đường tròn $(C)$ đi qua ba điểm $A(1; 2)$, $B(5; 2)$, $C(1; -2)$ bằng cách sử dụng phương trình khai triển (hoặc tìm tâm ngoại tiếp).

<details markdown="1">
<summary>Đáp án</summary>

Gọi phương trình đường tròn có dạng $x^2 + y^2 - 2ax - 2by + c = 0$. Thay toạ độ $A, B, C$ vào ta có hệ:
- $A(1; 2)$: $1 + 4 - 2a - 4b + c = 0 \implies -2a - 4b + c = -5$
- $B(5; 2)$: $25 + 4 - 10a - 4b + c = 0 \implies -10a - 4b + c = -29$
- $C(1; -2)$: $1 + 4 - 2a + 4b + c = 0 \implies -2a + 4b + c = -5$

Trừ phương trình (1) cho (3): $-8b = 0 \implies b = 0$.
Trừ phương trình (1) cho (2): $8a = 24 \implies a = 3$.
Thay vào (1): $-6 + c = -5 \implies c = 1$.
Kiểm tra: $a^2 + b^2 - c = 9 + 0 - 1 = 8 > 0$.
Vậy $(C): x^2 + y^2 - 6x + 1 = 0$, hay $(x - 3)^2 + y^2 = 8$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi viết phương trình đường tròn $(C)$ đi qua ba điểm $A(1; 2), B(5; 2), C(1; -2)$ như ở Bậc 3, một bạn giải hệ $3$ ẩn $a, b, c$ như trên, còn bạn khác nhận xét ngay $\overrightarrow{AB} = (4; 0)$ và $\overrightarrow{AC} = (0; -4)$ vuông góc với nhau nên $\triangle ABC$ vuông tại $A$, từ đó lấy trung điểm $BC$ làm tâm. So sánh hai cách làm này về tốc độ và điều kiện áp dụng.

<details markdown="1">
<summary>Đáp án</summary>

- **Cách giải hệ $3$ ẩn $(a, b, c)$** mang tính tổng quát, áp dụng được cho **mọi** bộ ba điểm không thẳng hàng.
- **Cách kiểm tra tam giác vuông** chỉ áp dụng được khi tam giác tình cờ vuông, nhưng nếu phát hiện ra (nhờ $\overrightarrow{AB}\cdot\overrightarrow{AC} = 0$) thì giải nhanh gấp nhiều lần: tâm $I$ là trung điểm $BC(3; 0)$, bán kính $R = \dfrac{BC}{2} = \dfrac{\sqrt{16+16}}{2} = 2\sqrt{2} \implies (x - 3)^2 + y^2 = 8$.

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa điều kiện tiếp xúc giữa đường tròn và đường thẳng]({{ site.baseurl }}/public/images/chapter39/ex_39_04_tangent_line.svg)

Cho đường tròn $(C): (x - 2)^2 + (y + 1)^2 = 9$ và điểm $A(6; 2)$ nằm bên ngoài đường tròn. Nếu nối một điểm $M$ chạy khắp đường tròn $(C)$ tới $A$, đoạn thẳng $AM$ đạt **độ dài nhỏ nhất** và **độ dài lớn nhất** bằng bao nhiêu, và điểm $M$ nằm ở vị trí nào trên đường nối tâm $IA$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết phương trình đường tròn tâm $I(-2; 3)$ và đi qua điểm $A(1; 7)$.

<details markdown="1">
<summary>Đáp án</summary>

Bán kính $R = IA = \sqrt{(1 - (-2))^2 + (7 - 3)^2} = \sqrt{9 + 16} = 5$.
Phương trình đường tròn: $(x + 2)^2 + (y - 3)^2 = 25$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm tâm và bán kính đường tròn $x^2 + y^2 + 6x - 8y = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$a = -3$, $b = 4$, $c = 0$. Tâm $I(-3; 4)$, bán kính $R = \sqrt{(-3)^2 + 4^2 - 0} = 5$.

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình đường tròn có tâm $I(1; 2)$ và tiếp xúc với đường thẳng $\Delta: 3x - 4y + 15 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Vì đường tròn tiếp xúc $\Delta$ nên bán kính $R = d(I, \Delta) = \dfrac{\lvert 3 \cdot 1 - 4 \cdot 2 + 15 \rvert}{\sqrt{3^2 + (-4)^2}} = \dfrac{10}{5} = 2$.
Phương trình đường tròn: $(x - 1)^2 + (y - 2)^2 = 4$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Dạng chính tắc:** $(x - a)^2 + (y - b)^2 = R^2$ với tâm $I(a; b)$, bán kính $R$.
- **Dạng khai triển:** $x^2 + y^2 - 2ax - 2by + c = 0$ là đường tròn $\iff a^2 + b^2 - c > 0$; khi đó tâm $I(a; b)$ và $R = \sqrt{a^2 + b^2 - c}$.
- **Tiếp tuyến tại $M_0(x_0; y_0) \in (C)$:** $(x_0 - a)(x - x_0) + (y_0 - b)(y - y_0) = 0$.

</div>
