---
layout: post
title: "Ứng dụng hình học của tích phân"
chapter: '53'
order: 3
lang: vi
categories:
- chapter53
lesson_type: required
excerpt: "Công thức tính diện tích hình phẳng giới hạn bởi các đường cong, thể tích vật thể theo diện tích thiết diện S(x) và thể tích khối tròn xoay."
---

Không chỉ dừng lại ở các hình vuông, hình tròn hay hình nón có công thức sẵn, tích phân cho phép ta tính chính xác **diện tích của mọi hình phẳng cong bất kì** và **thể tích của những chiếc bình gốm hay khối tròn xoay** tạo thành khi quay một đường cong quanh trục hoành!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **diện tích hình phẳng** giới hạn bởi đồ thị $y = f(x)$, $y = g(x)$ và hai đường $x = a, x = b$: $S = \int_a^b \lvert f(x) - g(x) \rvert\,dx$;
- tính **thể tích vật thể** theo thiết diện $S(x)$: $V = \int_a^b S(x)\,dx$;
- tính **thể tích khối tròn xoay** khi quay hình phẳng quanh trục $Ox$: $V = \pi \int_a^b [f(x)]^2\,dx$.

</div>

## Diện tích hình phẳng và thể tích khối tròn xoay

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Diện tích và Thể tích bằng tích phân).**
1. **Diện tích hình phẳng** giới hạn bởi $y = f(x)$, $y = g(x)$ (liên tục trên $[a; b]$) và $x = a, x = b$:
   $$S = \int_a^b \lvert f(x) - g(x) \rvert\,dx.$$
2. **Thể tích vật thể** cắt bởi các mặt phẳng vuông góc trục $Ox$ có diện tích thiết diện $S(x)$ ($a \le x \le b$):
   $$V = \int_a^b S(x)\,dx.$$
3. **Thể tích khối tròn xoay** tạo thành khi quay hình phẳng giới hạn bởi $y = f(x), y = 0, x = a, x = b$ quanh trục $Ox$:
   $$V = \pi \int_a^b [f(x)]^2\,dx.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính diện tích hình phẳng giới hạn bởi parabol $y = x^2$ và đường thẳng $y = 2x$.

- Tìm hoành độ giao điểm: $x^2 = 2x \iff x = 0$ hoặc $x = 2$.
- Trên $[0; 2]$, $2x \ge x^2$, nên không cần đổi dấu:
  $$S = \int_0^2 \lvert x^2 - 2x \rvert\,dx = \int_0^2 (2x - x^2)\,dx = \left(x^2 - \dfrac{x^3}{3}\right)\Bigg|_0^2 = 4 - \dfrac{8}{3} = \dfrac{4}{3}.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính diện tích hình phẳng giới hạn bởi đồ thị $y = x^2$, trục hoành $y = 0$ và hai đường thẳng $x = 0, x = 3$.

<details>
<summary>Đáp án</summary>

$S = \int_0^3 x^2\,dx = \dfrac{x^3}{3}\Big|_0^3 = 9$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình phẳng giới hạn bởi $y = \sqrt{x}$, $y = 0$, $x = 0$, $x = 4$ quay quanh trục $Ox$. Tính thể tích khối tròn xoay thu được.

<details>
<summary>Đáp án</summary>

$V = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx = \pi \cdot \dfrac{x^2}{2}\Big|_0^4 = 8\pi$.

</details>

**Bài tập 3 (Vận dụng).** Dùng tích phân thể tích khối tròn xoay khi quay nửa đường tròn $y = \sqrt{R^2 - x^2}$ ($-R \le x \le R$) quanh trục $Ox$ để chứng minh lại công thức thể tích hình cầu $V = \dfrac{4}{3}\pi R^3$.

<details>
<summary>Đáp án</summary>

$V = \pi \int_{-R}^R (R^2 - x^2)\,dx = 2\pi \int_0^R (R^2 - x^2)\,dx = 2\pi \left(R^2 x - \dfrac{x^3}{3}\right)\Bigg|_0^R = 2\pi\left(R^3 - \dfrac{R^3}{3}\right) = \dfrac{4}{3}\pi R^3$!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Diện tích:** nhớ dấu trị tuyệt đối $\lvert f(x) - g(x) \rvert$ (tách cận tại các giao điểm bên trong $[a; b]$!).
- **Khối tròn xoay quanh $Ox$:** luôn có hệ số **$\pi$** phía trước và bình phương **$[f(x)]^2$** bên trong dấu tích phân!
</div>
