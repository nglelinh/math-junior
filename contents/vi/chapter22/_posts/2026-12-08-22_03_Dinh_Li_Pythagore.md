---
layout: post
title: "Định lí Pythagore"
chapter: '22'
order: 3
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Phát biểu và chứng minh định lí Pythagore thuận – đảo qua ghép hình diện tích và ứng dụng đo đạc."
---

Một chiếc thang dài $5\text{ m}$ đặt dựa vào tường sao cho chân thang cách chân tường $3\text{ m}$. Đầu thang chạm tường ở độ cao bao nhiêu mét? Bài toán đo đạc quen thuộc này dẫn thẳng tới một trong những kết quả nổi tiếng nhất của hình học: **định lí Pythagore**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thích được định lí Pythagore bằng cách ghép diện tích;
- tính độ dài một cạnh của tam giác vuông khi biết hai cạnh còn lại;
- dùng định lí Pythagore đảo để nhận biết tam giác vuông và giải bài toán thực tế.

</div>

## Định lí Pythagore thuận

Xếp bốn tam giác vuông giống hệt nhau có hai cạnh góc vuông $a$, $b$ và cạnh huyền $c$ vào trong một hình vuông lớn cạnh $a + b$. Phần trống ở giữa là một hình vuông cạnh $c$ (diện tích $c^2$). Khi trượt bốn tam giác đó để ghép thành hai hình chữ nhật $a \times b$, phần trống còn lại đúng bằng hai hình vuông cạnh $a$ và $b$ (tổng diện tích $a^2 + b^2$).

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Định lí Pythagore).** Trong một tam giác vuông, bình phương độ dài cạnh huyền bằng tổng các bình phương độ dài hai cạnh góc vuông:

$$c^2 = a^2 + b^2.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (theo diện tích).** Xét hình vuông lớn cạnh $a + b$ có diện tích $(a + b)^2$. Khi đặt bốn tam giác vuông $(a, b, c)$ ở bốn góc, phần ở giữa là tứ giác cạnh $c$ có các góc đều bằng $180^\circ - 90^\circ = 90^\circ$, nên là hình vuông diện tích $c^2$. Do đó:

$$(a + b)^2 = c^2 + 4 \cdot \frac{1}{2}ab = c^2 + 2ab.$$

Mà $(a + b)^2 = a^2 + 2ab + b^2$, suy ra $c^2 = a^2 + b^2$.
</div>

## Minh hoạ: Trượt ghép hình chứng minh Pythagore

Kéo thanh trượt **Trượt ghép hình** từ $0\%$ sang $100\%$ để quan sát phần diện tích màu vàng $c^2$ biến thành $a^2 + b^2$ mà không đổi tổng diện tích:

{% include interactive-frame.html path="interactives/chapter22/pythagoras-proof.html" title="Minh hoạ: Chứng minh định lí Pythagore bằng ghép hình" description="Điều chỉnh cạnh a, b và kéo thanh trượt ghép hình từ 0% đến 100%." height="450px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chiếc thang dựa tường).** Chiếc thang dài $c = 5\text{ m}$ là cạnh huyền, khoảng cách chân thang tới tường $a = 3\text{ m}$ là một cạnh góc vuông. Độ cao $b$ của đầu thang thoả mãn:

$$b^2 = c^2 - a^2 = 5^2 - 3^2 = 25 - 9 = 16 \implies b = 4\text{ m}.$$
</div>

## Định lí Pythagore đảo

Nếu biết độ dài ba cạnh của một tam giác, làm sao kiểm tra nhanh tam giác đó có vuông hay không?

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Định lí Pythagore đảo).** Nếu một tam giác có bình phương của một cạnh bằng tổng các bình phương của hai cạnh kia thì tam giác đó là tam giác vuông.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Bộ ba độ dài $(5, 12, 13)$ có tạo thành tam giác vuông không?

Ta kiểm tra: $5^2 + 12^2 = 25 + 144 = 169 = 13^2$. Vậy đây là tam giác vuông (cạnh huyền dài $13$). Trong thực tế xây dựng, thợ nề thường căng dây theo bộ ba $(3, 4, 5)$ hoặc $(60\text{ cm}, 80\text{ cm}, 100\text{ cm})$ để lấy góc vuông $90^\circ$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính cạnh huyền của tam giác vuông có hai cạnh góc vuông dài $6\text{ cm}$ và $8\text{ cm}$.

<details>
<summary>Đáp án</summary>

$$c = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10\text{ cm}.$$

</details>

**Bài tập 2 (Thông hiểu).** Tam giác có độ dài ba cạnh là $7\text{ cm}$, $9\text{ cm}$, $12\text{ cm}$ có phải tam giác vuông không?

<details>
<summary>Đáp án</summary>

Không, vì $7^2 + 9^2 = 49 + 81 = 130 \ne 144 = 12^2$.

</details>

**Bài tập 3 (Vận dụng).** Một màn hình tivi hình chữ nhật có chiều rộng $80\text{ cm}$ và chiều cao $60\text{ cm}$. Tính độ dài đường chéo màn hình theo đơn vị inch (biết $1\text{ inch} \approx 2{,}54\text{ cm}$, làm tròn đến hàng đơn vị).

<details>
<summary>Đáp án</summary>

Độ dài đường chéo theo $\text{cm}$ là $\sqrt{80^2 + 60^2} = \sqrt{10\,000} = 100\text{ cm}$.
Đổi sang inch: $100 : 2{,}54 \approx 39{,}37 \approx 39\text{ inch}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tam giác vuông cạnh huyền $c$, hai cạnh góc vuông $a, b$ thì $c^2 = a^2 + b^2$.
- Ngược lại, nếu $c^2 = a^2 + b^2$ thì tam giác đó vuông tại đỉnh đối diện cạnh $c$.
- Bộ ba số nguyên dương $(3, 4, 5)$, $(5, 12, 13)$, $(8, 15, 17)$ gọi là các bộ ba Pythagore.
</div>
