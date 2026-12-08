---
layout: post
title: "Chuyên đề: Hệ phương trình bậc nhất ba ẩn và ứng dụng"
chapter: '35'
order: 3
lang: vi
categories:
- chapter35
lesson_type: optional
excerpt: "Chuyên đề học tập Toán 10 (GDPT 2018): giải hệ phương trình bậc nhất ba ẩn bằng phương pháp khử Gauss và ứng dụng cân bằng phản ứng, tài chính."
---

Trong chuyên đề học tập Toán 10, ta mở rộng hệ hai ẩn quen thuộc lên **hệ ba phương trình bậc nhất ba ẩn** $(x; y; z)$. Kĩ thuật **khử Gauss** (biến đổi đưa hệ về dạng bậc thang tam giác) giải quyết gọn mọi hệ ba ẩn — và đây cũng chính là thuật toán cốt lõi của môn **Đại số tuyến tính**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài chuyên đề này, học sinh có thể:

- nhận biết hệ phương trình bậc nhất ba ẩn và dạng **hệ tam giác**;
- giải hệ ba ẩn bằng **phương pháp khử Gauss** (khử lần lượt một ẩn để đưa về hệ $2$ ẩn rồi thế ngược);
- ứng dụng hệ ba ẩn vào bài toán chia danh mục đầu tư, pha trộn dinh dưỡng hoặc cân bằng phương trình hoá học.

</div>

## Giải hệ ba ẩn bằng phương pháp khử Gauss

1. Chọn một phương trình đơn giản làm chuẩn (hệ số của $x$ bằng $1$ hoặc nhỏ nhất), khử ẩn $x$ khỏi hai phương trình còn lại để thu được một **hệ hai ẩn $(y; z)$**.
2. Giải hệ hai ẩn $(y; z)$ rồi thế ngược lại tìm $x$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải hệ ba ẩn:
$$\begin{cases} x + y + z = 6 & (1) \\ 2x - y + z = 3 & (2) \\ x + 2y - z = 2 & (3). \end{cases}$$

- Khử $x$ khỏi (2) và (3): lấy $(2) - 2\cdot(1)$ được $-3y - z = -9 \iff 3y + z = 9$; lấy $(3) - (1)$ được $y - 2z = -4$.
- Giải hệ hai ẩn: $\begin{cases} 3y + z = 9 \\ y - 2z = -4 \end{cases} \implies z = 9 - 3y \implies y - 2(9 - 3y) = -4 \implies 7y = 14 \implies y = 2$, $z = 3$.
- Thế vào (1): $x = 6 - 2 - 3 = 1$. Nghiệm duy nhất của hệ là $(1; 2; 3)$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải hệ tam giác: $\begin{cases} x + y - z = 4 \\ 2y + z = 7 \\ 3z = 9. \end{cases}$

<details>
<summary>Đáp án</summary>

Từ phương trình cuối: $z = 3$. Thế lên phương trình 2: $2y + 3 = 7 \implies y = 2$. Thế lên phương trình 1: $x + 2 - 3 = 4 \implies x = 5$. Nghiệm $(5; 2; 3)$.

</details>

**Bài tập 2 (Vận dụng).** Ba loại vé vào công viên có giá: Trẻ em $50$ nghìn, Sinh viên $80$ nghìn, Người lớn $100$ nghìn. Một đoàn $20$ người mua hết $1\,560$ nghìn đồng, biết số người lớn bằng tổng số trẻ em và sinh viên. Tìm số người mỗi loại.

<details>
<summary>Đáp án</summary>

Gọi số trẻ em, sinh viên, người lớn là $x, y, z$. Ta có:
$\begin{cases} x + y + z = 20 \\ 50x + 80y + 100z = 1560 \\ x + y - z = 0. \end{cases}$
Cộng (1) và (3): $2(x + y) = 20 \implies x + y = 10 \implies z = 10$.
Thế $z = 10$ vào (2): $50x + 80y = 560 \iff 5x + 8y = 56$. Kết hợp $x + y = 10 \implies 3y = 6 \implies y = 2, x = 8$.
Vậy đoàn có $8$ trẻ em, $2$ sinh viên và $10$ người lớn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Khử Gauss:** Khử $x$ ở $2$ phương trình $\to$ giải hệ $2$ ẩn $(y, z)$ $\to$ thế ngược tìm $x$.
</div>
