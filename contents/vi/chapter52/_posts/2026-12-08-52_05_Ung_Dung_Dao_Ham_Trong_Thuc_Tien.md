---
layout: post
title: "Ứng dụng đạo hàm để giải quyết bài toán tối ưu thực tiễn"
chapter: '52'
order: 5
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Mô hình hoá bài toán tối ưu thực tế (cắt hộp thể tích lớn nhất, chi phí vật liệu nhỏ nhất, tối đa hoá lợi nhuận) bằng đạo hàm."
---

Một xưởng bao bì có tấm bìa hình vuông cạnh $12\text{ cm}$ muốn cắt $4$ góc vuông để gấp thành hộp không nắp sao cho đựng được **nhiều thể tích nhất**. Cắt góc quá nhỏ thì hộp thấp tè; cắt góc quá to thì đáy hộp bé xíu! Đạo hàm giúp ta tìm chính xác điểm cân bằng vàng $V'(x) = 0$ — nơi thể tích đạt đỉnh tối đa!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thiết lập **hàm mục tiêu** một biến $f(x)$ cùng **miền điều kiện thực tế** của $x$;
- sử dụng đạo hàm tìm giá trị lớn nhất / nhỏ nhất cho các bài toán hình học, kinh tế, vật lí và vận tải.

</div>

## Quy trình giải bài toán tối ưu bằng đạo hàm

1. **Đặt biến và điều kiện:** Chọn đại lượng điều khiển làm $x$ (ví dụ độ dài cạnh cắt góc, số sản phẩm, giá bán) và tìm miền giá trị hợp lí $(a; b)$ hoặc $[a; b]$.
2. **Lập hàm mục tiêu:** Biểu diễn đại lượng cần tối ưu (thể tích $V(x)$, chi phí $C(x)$, lợi nhuận $L(x)$) theo $x$.
3. **Tìm GTLN / GTNN:** Tính đạo hàm, lập bảng biến thiên trên miền điều kiện để kết luận giá trị tối ưu.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán gấp hộp kinh điển).** Từ tấm bìa vuông cạnh $12\text{ cm}$, cắt ở bốn góc bốn hình vuông cạnh $x$ ($\text{cm}$) rồi gấp lên thành hộp chữ nhật không nắp. Tìm $x$ để thể tích hộp lớn nhất.

- Điều kiện kích thước dương: $x > 0$ và $12 - 2x > 0 \implies x \in (0; 6)$.
- Chiều cao hộp là $x$, đáy là hình vuông cạnh $12 - 2x$, nên thể tích là:
  $$V(x) = x(12 - 2x)^2 = 4x^3 - 48x^2 + 144x.$$
- Đạo hàm: $V'(x) = 12x^2 - 96x + 144 = 12(x^2 - 8x + 12) = 0 \iff x = 2 \in (0; 6)$ (hoặc $x = 6$ loại).
- Lập bảng biến thiên trên $(0; 6)$: $V'(x) > 0$ trên $(0; 2)$ và $V'(x) < 0$ trên $(2; 6)$.
- Vậy thể tích lớn nhất đạt tại **$x = 2\text{ cm}$** với $V_{\max} = 2 \cdot 8^2 = 128\text{ cm}^3$.
</div>

## Minh hoạ: Cắt góc gấp hộp và đồ thị $V(x)$

Hãy kéo thanh trượt độ dài cạnh cắt góc $x$ để thấy hình dạng tấm bìa thay đổi đồng thời chấm đỏ chạy tới đỉnh $V_{\max} = 128\text{ cm}^3$ trên đồ thị:

{% include interactive-frame.html path="interactives/chapter52/box-optimizer.html" title="Minh hoạ: Tối ưu cắt góc bìa gấp hộp" description="Kéo cạnh cắt x để tìm thể tích lớn nhất của hộp chữ nhật không nắp." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Một mảnh vườn hình chữ nhật có chu vi $40\text{ m}$. Tìm chiều dài và chiều rộng để diện tích mảnh vườn lớn nhất.

<details>
<summary>Đáp án</summary>

Nửa chu vi $20\text{ m}$. Gọi chiều rộng là $x \in (0; 20)$, chiều dài là $20 - x$.
Diện tích $S(x) = x(20 - x) = 20x - x^2 \implies S'(x) = 20 - 2x = 0 \iff x = 10\text{ m}$.
Vậy diện tích lớn nhất bằng $100\text{ m}^2$ khi mảnh vườn là **hình vuông cạnh $10\text{ m}$**.

</details>

**Bài tập 2 (Thông hiểu).** Một công ty sản xuất $x$ sản phẩm mỗi ngày ($1 \le x \le 100$) với tổng chi phí $C(x) = x^2 + 20x + 400$ (nghìn đồng). Tìm $x$ để chi phí trung bình cho mỗi sản phẩm $\overline{C}(x) = \dfrac{C(x)}{x}$ là nhỏ nhất.

<details>
<summary>Đáp án</summary>

$\overline{C}(x) = x + 20 + \dfrac{400}{x}$ ($x \in [1; 100]$).
$\overline{C}'(x) = 1 - \dfrac{400}{x^2} = 0 \iff x = 20 \in [1; 100]$.
Tại $x = 20$: $\overline{C}(20) = 20 + 20 + 20 = 60$ nghìn đồng/sản phẩm (nhỏ nhất).

</details>

**Bài tập 3 (Vận dụng).** Một lon nước ngọt hình trụ có thể tích cố định $V = 250\pi\text{ cm}^3$. Tính bán kính đáy $R$ để diện tích toàn phần (tức lượng vỏ nhôm cần dùng) là nhỏ nhất.

<details>
<summary>Đáp án</summary>

Từ $\pi R^2 h = 250\pi \implies h = \dfrac{250}{R^2}$.
Diện tích toàn phần: $S(R) = 2\pi R^2 + 2\pi R \cdot \dfrac{250}{R^2} = 2\pi\left(R^2 + \dfrac{250}{R}\right)$ ($R > 0$).
$S'(R) = 2\pi\left(2R - \dfrac{250}{R^2}\right) = 0 \iff R^3 = 125 \iff R = 5\text{ cm}$ (lúc đó $h = 10\text{ cm} = 2R$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi bài toán tối ưu đều đi theo 3 bước: **Đặt ẩn + điều kiện $\to$ Lập hàm $f(x)$ $\to$ Giải $f'(x) = 0$ & bảng biến thiên**.
- Kết nối học sâu: Đây chính là nền tảng của **Bài toán tối ưu** trong khoá Giải tích và Tối ưu hoá!
</div>
