---
layout: post
title: "Giải tam giác và ứng dụng đo đạc"
chapter: '36'
order: 3
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Vận dụng định lí cosin và định lí sin giải tam giác thường và đo khoảng cách, chiều cao khi có vật cản."
---

Một ngọn núi nằm chắn giữa hai điểm $A$ và $B$, hoặc một toà tháp cao không tới chân được: không thể dựng tam giác vuông trực tiếp trên mặt đất, nhưng ta có thể lập một tam giác thường bất kì rồi dùng **định lí cosin** và **định lí sin** để tính chính xác khoảng cách mong muốn.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện **giải tam giác** tổng quát trong $3$ trường hợp (c.c.c, c.g.c, g.c.g);
- áp dụng lượng giác tam giác thường để đo khoảng cách vượt vật cản (hồ, núi, sông) và chiều cao công trình.

</div>

## Ứng dụng thực tế

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đo khoảng cách có vật cản).** Hai người đứng tại $A$ và $B$ ở hai bên một quả đồi. Từ vị trí quan sát $C$, người ta đo được $CA = 120\text{ m}$, $CB = 150\text{ m}$ và góc $\widehat{ACB} = 60^\circ$. Tính khoảng cách $AB$ xuyên qua đồi.

Áp dụng định lí cosin cho $\triangle ABC$:

$$AB^2 = CA^2 + CB^2 - 2 \cdot CA \cdot CB \cdot \cos 60^\circ = 120^2 + 150^2 - 2 \cdot 120 \cdot 150 \cdot \dfrac{1}{2} = 14\,400 + 22\,500 - 18\,000 = 18\,900.$$

Suy ra $AB = \sqrt{18\,900} \approx 137{,}5\text{ m}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đo chiều cao không tới được chân).** Để đo chiều cao $CD$ của một tháp cổ nằm trên đảo, người ta chọn hai điểm $A, B$ thẳng hàng với chân tháp $C$ trên bờ, cách nhau $AB = 50\text{ m}$. Từ $A$ nhìn đỉnh $D$ dưới góc nâng $30^\circ$, từ $B$ (gần tháp hơn) nhìn đỉnh $D$ dưới góc nâng $45^\circ$. Tính chiều cao $CD$.

- Xét $\triangle ABD$: $\widehat{DAB} = 30^\circ$, $\widehat{ABD} = 180^\circ - 45^\circ = 135^\circ \implies \widehat{ADB} = 180^\circ - 30^\circ - 135^\circ = 15^\circ$.
- Định lí sin trong $\triangle ABD$: $\dfrac{BD}{\sin 30^\circ} = \dfrac{AB}{\sin 15^\circ} \implies BD = \dfrac{50 \cdot \sin 30^\circ}{\sin 15^\circ} \approx 96{,}59\text{ m}$.
- Trong $\triangle BCD$ vuông tại $C$: $CD = BD \cdot \sin 45^\circ \approx 96{,}59 \cdot \dfrac{\sqrt{2}}{2} \approx 68{,}3\text{ m}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải tam giác $\triangle ABC$ biết $\widehat{A} = 60^\circ, \widehat{B} = 45^\circ$ và $b = 10$. Tính cạnh $a$ (làm tròn đến hàng phần trăm).

<details>
<summary>Đáp án</summary>

$\widehat{C} = 180^\circ - 60^\circ - 45^\circ = 75^\circ$.
Theo định lí sin: $\dfrac{a}{\sin 60^\circ} = \dfrac{10}{\sin 45^\circ} \implies a = \dfrac{10 \cdot \frac{\sqrt{3}}{2}}{\frac{\sqrt{2}}{2}} = 5\sqrt{6} \approx 12{,}25$.

</details>

**Bài tập 2 (Thông hiểu).** Hai chiếc tàu thuỷ cùng xuất phát từ cảng $O$ lúc $8$ giờ sáng. Tàu thứ nhất đi theo hướng thẳng với vận tốc $20\text{ hải lí/giờ}$, tàu thứ hai đi theo hướng lệch góc $60^\circ$ so với tàu thứ nhất với vận tốc $15\text{ hải lí/giờ}$. Hỏi lúc $10$ giờ sáng cùng ngày, hai tàu cách nhau bao xa?

<details>
<summary>Đáp án</summary>

Sau $2$ giờ: $OA = 40$ hải lí, $OB = 30$ hải lí, $\widehat{AOB} = 60^\circ$.
Định lí cosin: $AB = \sqrt{40^2 + 30^2 - 2 \cdot 40 \cdot 30 \cdot \cos 60^\circ} = \sqrt{1600 + 900 - 1200} = \sqrt{1300} \approx 36{,}06$ hải lí.

</details>

**Bài tập 3 (Vận dụng).** Một khu đất hình tam giác có các cạnh $100\text{ m}, 120\text{ m}, 140\text{ m}$. Tính diện tích khu đất đó (làm tròn đến $\text{m}^2$).

<details>
<summary>Đáp án</summary>

$p = \dfrac{100 + 120 + 140}{2} = 180\text{ m}$.
$S = \sqrt{180(180 - 100)(180 - 120)(180 - 140)} = \sqrt{180 \cdot 80 \cdot 60 \cdot 40} = \sqrt{34\,560\,000} \approx 5\,879\text{ m}^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Với bài toán đo đạc có $2$ điểm quan sát $A, B$: giải $\triangle ABD$ bằng định lí sin để tìm cạnh chung $BD$, rồi đưa về tam giác vuông tính chiều cao!
</div>
