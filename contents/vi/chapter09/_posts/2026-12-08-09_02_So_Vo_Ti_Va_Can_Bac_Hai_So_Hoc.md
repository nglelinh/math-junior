---
layout: post
title: "Số vô tỉ và căn bậc hai số học"
chapter: '09'
order: 2
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Khái niệm căn bậc hai số học, sự tồn tại của số thập phân vô hạn không tuần hoàn (số vô tỉ) và cách tính gần đúng."
---

Một hình vuông có diện tích $9\text{ cm}^2$ thì cạnh bằng $3\text{ cm}$. Nhưng nếu hình vuông có diện tích $2\text{ cm}^2$, cạnh của nó có độ dài là một con số nằm giữa $1{,}414$ và $1{,}415$ nhưng không bao giờ viết hết được thành phân số $\dfrac{a}{b}$! Đó chính là **số vô tỉ** đầu tiên mà loài người phát hiện ra.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **số vô tỉ** là số thập phân vô hạn **không** tuần hoàn;
- nắm vững định nghĩa và kí hiệu **căn bậc hai số học** ($\sqrt{a}$) của một số không âm $a \ge 0$;
- tính đúng căn bậc hai số học của các số chính phương và ước lượng giá trị căn bậc hai bằng máy tính.

</div>

## Số vô tỉ

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số vô tỉ).** **Số vô tỉ** là số viết được dưới dạng số thập phân vô hạn **không tuần hoàn**. Tập hợp các số vô tỉ kí hiệu là $\mathbb{I}$.
</div>

Ví dụ nổi tiếng nhất của số vô tỉ là $\sqrt{2} = 1{,}41421356\ldots$ và số $\pi = 3{,}14159265\ldots$ (tỉ số giữa chu vi và đường kính đường tròn). Chúng không thể biểu diễn dưới dạng $\dfrac{a}{b}$ với $a, b \in \mathbb{Z}$.

## Căn bậc hai số học

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Căn bậc hai số học).** **Căn bậc hai số học** của một số không âm $a$ ($a \ge 0$) là số $x$ **không âm** sao cho $x^2 = a$. Kí hiệu là $\sqrt{a}$.

$$\sqrt{a} = x \iff \begin{cases} x \ge 0, \\ x^2 = a. \end{cases}$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Chú ý quan trọng.** Với $a > 0$, có hai số bình phương lên bằng $a$ (ví dụ $5^2 = 25$ và $(-5)^2 = 25$), nhưng kí hiệu **$\sqrt{25}$ chỉ nhận giá trị không âm** là $5$, không phải $-5$! Và số âm không có căn bậc hai trong tập số thực.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
- $\sqrt{49} = 7$ (vì $7 \ge 0$ và $7^2 = 49$).
- $\sqrt{0{,}09} = 0{,}3$ (vì $0{,}3 \ge 0$ và $0{,}3^2 = 0{,}09$).
- $\sqrt{(-6)^2} = \sqrt{36} = 6$.
</div>

## Minh hoạ: Phóng to trục số quanh $\sqrt{2}$

Hãy bấm "Phóng to $\times 10$" nhiều lần để thấy $\sqrt{2}$ luôn bị kẹp giữa hai số thập phân ngày càng sát nhau nhưng dãy chữ số không bao giờ dừng hay lặp lại:

{% include interactive-frame.html path="interactives/chapter09/sqrt-zoom.html" title="Minh hoạ: Phóng to trục số quanh căn bậc hai" description="Phóng to liên tiếp 10 lần để quan sát bản chất vô hạn không tuần hoàn của số vô tỉ." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính: $\sqrt{64}$; $\;\sqrt{144}$; $\;\sqrt{0{,}01}$; $\;\sqrt{\dfrac{9}{25}}$.

<details>
<summary>Đáp án</summary>

$\sqrt{64} = 8$; $\;\sqrt{144} = 12$; $\;\sqrt{0{,}01} = 0{,}1$; $\;\sqrt{\dfrac{9}{25}} = \dfrac{3}{5}$.

</details>

**Bài tập 2 (Thông hiểu).** Không dùng máy tính, hãy so sánh $\sqrt{17}$ và $4$.

<details>
<summary>Đáp án</summary>

Vì $4 = \sqrt{16}$ và $17 > 16$ nên $\sqrt{17} > \sqrt{16} = 4$.

</details>

**Bài tập 3 (Vận dụng).** Một mảnh đất hình vuông có diện tích $196\text{ m}^2$. Người ta muốn rào xung quanh mảnh đất đó, hỏi cần bao nhiêu mét hàng rào?

<details>
<summary>Đáp án</summary>

Độ dài cạnh hình vuông là $a = \sqrt{196} = 14\text{ m}$.
Chu vi mảnh đất (chiều dài hàng rào) là $4 \cdot 14 = 56\text{ m}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Số vô tỉ là số thập phân vô hạn **không tuần hoàn** (như $\sqrt{2}, \pi$).
- $\sqrt{a}$ ($a \ge 0$) là số **không âm** duy nhất có bình phương bằng $a$.
</div>
