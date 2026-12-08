---
layout: post
title: "Phép tính và luỹ thừa với số mũ tự nhiên"
chapter: '01'
order: 2
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Tính chất bốn phép tính trong N, định nghĩa luỹ thừa và quy tắc nhân chia hai luỹ thừa cùng cơ số."
---

Một người gửi tin nhắn cho $2$ người bạn; mỗi người bạn đó lại gửi tiếp cho $2$ người khác, cứ như vậy qua $5$ lượt. Ở lượt thứ $5$ có bao nhiêu tin nhắn được gửi đi? Thay vì viết $2 \cdot 2 \cdot 2 \cdot 2 \cdot 2$ thật dài, toán học viết gọn thành $2^5$ — đó là **luỹ thừa**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- vận dụng tính chất giao hoán, kết hợp, phân phối để tính nhẩm, tính hợp lí;
- đọc, viết và tính giá trị một luỹ thừa với số mũ tự nhiên;
- nhân và chia hai luỹ thừa cùng cơ số.

</div>

## Bốn phép tính và tính chất tính nhanh

Trong tập $\mathbb{N}$, phép cộng và phép nhân đều có tính chất **giao hoán**, **kết hợp**, và phép nhân **phân phối** đối với phép cộng:

$$a \cdot (b + c) = a \cdot b + a \cdot c.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính hợp lí).**

1. $25 \cdot 37 \cdot 4 = (25 \cdot 4) \cdot 37 = 100 \cdot 37 = 3\,700$.
2. $48 \cdot 73 + 48 \cdot 27 = 48 \cdot (73 + 27) = 48 \cdot 100 = 4\,800$.
</div>

## Luỹ thừa với số mũ tự nhiên

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Luỹ thừa bậc $n$).** *Luỹ thừa bậc $n$ của cơ số $a$*, kí hiệu $a^n$, là tích của $n$ thừa số bằng nhau, mỗi thừa số bằng $a$:

$$a^n = \underbrace{a \cdot a \cdots a}_{n \text{ thừa số}} \qquad (n \in \mathbb{N}^*).$$

Quy ước: $a^1 = a$ và $a^0 = 1$ (với $a \ne 0$).
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Nhân và chia hai luỹ thừa cùng cơ số).** Với $a \ne 0$ và $m, n \in \mathbb{N}$:

- **Nhân hai luỹ thừa cùng cơ số:** $a^m \cdot a^n = a^{m + n}$ (giữ nguyên cơ số, cộng số mũ).
- **Chia hai luỹ thừa cùng cơ số:** $a^m : a^n = a^{m - n}$ với $m \ge n$ (giữ nguyên cơ số, trừ số mũ).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.** Nhiều bạn nhầm $2^3 = 2 \cdot 3 = 6$. Thực chất $2^3 = 2 \cdot 2 \cdot 2 = 8$. Tương tự, $3^2 = 3 \cdot 3 = 9$, không phải $6$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Viết kết quả dưới dạng một luỹ thừa:

- $3^4 \cdot 3^2 = 3^{4 + 2} = 3^6 = 729$.
- $5^7 : 5^4 = 5^{7 - 4} = 5^3 = 125$.
- $2^5$ tin nhắn ở đầu bài bằng $2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 32$ tin nhắn.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính $4^3$, $10^4$ và $2026^0$.

<details>
<summary>Đáp án</summary>

$4^3 = 4 \cdot 4 \cdot 4 = 64$; $10^4 = 10\,000$; $2026^0 = 1$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số tự nhiên $x$ biết $2^x = 64$.

<details>
<summary>Đáp án</summary>

Vì $64 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 2^6$ nên $x = 6$.

</details>

**Bài tập 3 (Vận dụng).** Một tế bào vi khuẩn cứ sau $20$ phút lại tự tách đôi thành $2$ tế bào mới. Ban đầu có $1$ tế bào. Sau $2$ giờ có tất cả bao nhiêu tế bào?

<details>
<summary>Đáp án</summary>

$2$ giờ $= 120$ phút, nên có $120 : 20 = 6$ lần tách đôi. Số tế bào sau $2$ giờ là $2^6 = 64$ (tế bào).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhóm các cặp số có tổng tròn trăm/nghìn hoặc $25 \cdot 4 = 100$, $125 \cdot 8 = 1000$ để tính nhanh.
- $a^n$ là tích $n$ thừa số $a$; $a^m \cdot a^n = a^{m+n}$ và $a^m : a^n = a^{m-n}$ ($a \ne 0, m \ge n$).
</div>
