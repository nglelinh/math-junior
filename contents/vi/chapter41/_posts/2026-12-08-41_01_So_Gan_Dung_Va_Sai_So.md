---
layout: post
title: "Số gần đúng và sai số"
chapter: '41'
order: 1
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Số gần đúng, sai số tuyệt đối, sai số tương đối, độ chính xác d và cách viết số quy tròn."
---

Diện tích hình tròn bán kính $R = 2\text{ cm}$ chính xác là $S = 4\pi\text{ cm}^2$. Nếu ta bấm máy tính lấy $S \approx 12{,}56\text{ cm}^2$, đây là **số gần đúng**. Để đánh giá phép đo hay tính toán có "tốt" hay không, ta cần đo **sai số tuyệt đối** và **sai số tương đối**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt số đúng $\overline{a}$ và số gần đúng $a$;
- tính **sai số tuyệt đối** $\Delta_a = \lvert \overline{a} - a \rvert$ và **sai số tương đối** $\delta_a = \dfrac{\Delta_a}{\lvert a \rvert}$;
- xác định số quy tròn của số gần đúng khi biết độ chính xác $d$ (viết dạng $a \pm d$).

</div>

## Sai số tuyệt đối và sai số tương đối

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Sai số).** Nếu $a$ là số gần đúng của số đúng $\overline{a}$:
- **Sai số tuyệt đối** của $a$ là $\Delta_a = \lvert \overline{a} - a \rvert$. Nếu $\Delta_a \le d$ thì ta nói $a$ có **độ chính xác $d$**, viết gọn $\overline{a} = a \pm d$.
- **Sai số tương đối** của $a$ là $\delta_a = \dfrac{\Delta_a}{\lvert a \rvert} \le \dfrac{d}{\lvert a \rvert}$ (thường viết theo phần trăm). Sai số tương đối càng nhỏ thì phép đo càng chính xác!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một phép đo chiều dài sân trường cho kết quả $50\text{ m} \pm 0{,}2\text{ m}$; một phép đo độ dày quyển sách cho $2\text{ cm} \pm 0{,}1\text{ cm}$. Phép đo nào chính xác hơn?

- Sai số tương đối đo sân trường: $\delta_1 \le \dfrac{0{,}2}{50} = 0{,}004 = 0{,}4\%$.
- Sai số tương đối đo quyển sách: $\delta_2 \le \dfrac{0{,}1}{2} = 0{,}05 = 5\%$.
Vì $0{,}4\% < 5\%$ nên phép đo sân trường **chính xác hơn** nhiều (dù sai số tuyệt đối $0{,}2\text{ m}$ lớn hơn $0{,}1\text{ cm}$)!
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Viết số quy tròn của số gần đúng $a = 3{,}14159$ biết độ chính xác $d = 0{,}005$.

<details>
<summary>Đáp án</summary>

Độ chính xác $d = 0{,}005$ ứng với hàng phần trăm $\implies$ số quy tròn là $3{,}14$.

</details>

**Bài tập 2 (Thông hiểu).** Nếu lấy $\pi \approx 3{,}14$ thay cho $\pi = 3{,}14159\ldots$ thì sai số tuyệt đối mắc phải nhỏ hơn $0{,}002$. Hãy ước lượng sai số tương đối (theo phần trăm).

<details>
<summary>Đáp án</summary>

$\delta \le \dfrac{0{,}002}{3{,}14} \approx 0{,}00064 \approx 0{,}064\%$.

</details>

**Bài tập 3 (Vận dụng).** Dân số một tỉnh được công bố là $1\,846\,520 \pm 500$ người. Hãy viết số quy tròn của số gần đúng $1\,846\,520$.

<details>
<summary>Đáp án</summary>

Vì độ chính xác $d = 500$ (chữ số $5$ ở hàng trăm), ta làm tròn đến hàng liền kề bên trái là **hàng nghìn**: $1\,847\,000$ người.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\Delta_a = \lvert \overline{a} - a \rvert \le d$ là sai số tuyệt đối; $\delta_a = \dfrac{\Delta_a}{\lvert a \rvert}$ là sai số tương đối (dùng để so sánh độ chính xác giữa hai phép đo khác cỡ).
</div>
